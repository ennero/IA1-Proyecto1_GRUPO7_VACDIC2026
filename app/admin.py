"""
Módulo administrativo (T1.6).

Mantiene los hechos editables de la base de conocimiento (casos clínicos y
catálogo de medicamentos) sobre el mismo servicio PySwip que usa el módulo de
consulta. Aquí solo se validan y se escriben datos: ninguna deducción clínica
se programa en Python.

Persistencia: después de cada cambio se guarda una instantánea de los
predicados editables (PostgreSQL con ``DATABASE_URL``; archivo en ``data/`` si
no la hay). Al arrancar, la instantánea se vuelve a cargar en Prolog.
"""

import json
import os
import re
import threading
from contextlib import contextmanager

# Predicados cuyos hechos edita el módulo administrativo, con su aridad.
PREDICADOS_EDITABLES = (
    ("caso", 4), ("paciente", 6), ("alergia", 2), ("enfermedad_cronica", 2),
    ("tratamiento_actual", 2), ("candidata", 2), ("evidencia", 4),
    ("resultado_prueba", 3), ("inicio_evidencia", 3), ("dias_evolucion", 2),
    ("antecedente", 3), ("declaracion", 5),
    ("medicamento", 4), ("indicacion", 2), ("contraindicacion", 2),
    ("interaccion", 2), ("edad_minima", 2), ("dosis_referencia", 2),
    ("dosis_mg_kg", 3),
    ("texto", 2),
)

# Predicados que cuelgan de un caso (el primer argumento es el caso_id).
_PREDICADOS_DE_CASO = (
    "caso", "paciente", "alergia", "enfermedad_cronica", "tratamiento_actual",
    "candidata", "evidencia", "resultado_prueba", "inicio_evidencia",
    "dias_evolucion", "antecedente", "declaracion",
)

# Predicados que cuelgan de un medicamento (el primer argumento es el med_id).
_PREDICADOS_DE_MEDICAMENTO = (
    "medicamento", "indicacion", "contraindicacion", "interaccion",
    "edad_minima", "dosis_referencia", "dosis_mg_kg",
)

DIFICULTADES = ("basico", "intermedio", "avanzado")
TIPOS_EVIDENCIA = ("sintoma", "signo", "prueba")
ESTADOS_EVIDENCIA = ("presente", "ausente")
TIPOS_ANTECEDENTE = ("viaje", "exposicion", "alimento", "contacto", "cronico", "otro")
EMISORES = ("paciente", "familiar")
VALORES_DECLARACION = ("si", "no")
SEXOS = ("f", "m")
EMBARAZOS = ("si", "no", "no_aplica")
TIPOS_BASE = (
    "casos", "enfermedades", "medicamentos", "reglas", "alarmas",
    "evidencias", "antecedentes",
)

# Mínimos del enunciado por caso: (clave, etiqueta, cantidad)
_MINIMOS = (
    ("candidatas", "enfermedades candidatas", 4),
    ("evidencias", "evidencias", 10),
    ("antecedentes", "antecedentes o factores de riesgo", 5),
    ("declaraciones", "declaraciones", 5),
)

# Límites para que una carga errónea o abusiva no degrade la base de conocimiento.
MAX_CASOS = 30
MAX_MEDICAMENTOS = 200
MAX_POR_SECCION = 60
MAX_ELEMENTOS_LISTA = 40

_ID = re.compile(r"^[a-z][a-z0-9_]{0,59}$")


class ErrorAdmin(Exception):
    """Error de validación o de estado, con el código HTTP que corresponde."""

    def __init__(self, mensaje, codigo=400):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.codigo = codigo


# --- Validación y conversión a términos de Prolog ---------------------------

def _id(valor, campo):
    if not isinstance(valor, str) or not _ID.match(valor):
        raise ErrorAdmin(
            f"'{campo}' debe ser un identificador en minúsculas, sin tildes ni "
            "espacios (letras, números y guion bajo; empieza con letra)."
        )
    return valor


def _texto(valor, campo, requerido=True, maximo=400):
    if valor is None or (isinstance(valor, str) and not valor.strip()):
        if requerido:
            raise ErrorAdmin(f"Falta '{campo}'.")
        return None
    if not isinstance(valor, str):
        raise ErrorAdmin(f"'{campo}' debe ser texto.")
    valor = valor.strip()
    if len(valor) > maximo:
        raise ErrorAdmin(f"'{campo}' no puede superar {maximo} caracteres.")
    if any(ord(c) < 32 for c in valor):
        raise ErrorAdmin(f"'{campo}' contiene caracteres no permitidos.")
    return valor


def _opcion(valor, campo, opciones):
    if valor not in opciones:
        raise ErrorAdmin(f"'{campo}' debe ser uno de: {', '.join(opciones)}.")
    return valor


def _numero(valor, campo, minimo, maximo, entero=True, requerido=True):
    if valor is None or valor == "":
        if requerido:
            raise ErrorAdmin(f"Falta '{campo}'.")
        return None
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErrorAdmin(f"'{campo}' debe ser un número.")
    if entero and valor != int(valor):
        raise ErrorAdmin(f"'{campo}' debe ser un número entero.")
    if not minimo <= valor <= maximo:
        raise ErrorAdmin(f"'{campo}' debe estar entre {minimo} y {maximo}.")
    return int(valor) if entero else valor


def _lista_ids(valor, campo):
    if valor is None:
        return []
    if not isinstance(valor, list):
        raise ErrorAdmin(f"'{campo}' debe ser una lista de identificadores.")
    if len(valor) > MAX_ELEMENTOS_LISTA:
        raise ErrorAdmin(f"'{campo}' admite como máximo {MAX_ELEMENTOS_LISTA} elementos.")
    resultado = []
    for elemento in valor:
        elemento = _id(elemento, campo)
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado


def _termino(valor):
    """Texto Prolog de un valor: número tal cual, texto como átomo entre comillas."""
    if isinstance(valor, bool):
        raise TypeError("Booleano no soportado")
    if isinstance(valor, (int, float)):
        return repr(valor)
    cuerpo = (
        str(valor)
        .replace("\\", "\\\\")
        .replace("'", "\\'")
        .replace("\n", "\\n")
    )
    return f"'{cuerpo}'"


def _hecho(predicado, *argumentos):
    return f"{predicado}({', '.join(_termino(a) for a in argumentos)})"


def _patron(predicado, aridad, fijos=()):
    """``pred(fijo1, V1, V2)`` con variables ``V<i>`` en los argumentos libres."""
    partes = [_termino(f) for f in fijos]
    partes += [f"V{i}" for i in range(len(fijos), aridad)]
    return f"{predicado}({', '.join(partes)})"


# --- Almacenes de la instantánea --------------------------------------------

class AlmacenArchivo:
    """Instantánea en un archivo JSON dentro de ``data/``."""

    def __init__(self, ruta):
        self.ruta = ruta

    def cargar(self):
        if not os.path.exists(self.ruta):
            return None
        with open(self.ruta, encoding="utf-8") as archivo:
            return json.load(archivo)

    def guardar(self, datos):
        os.makedirs(os.path.dirname(self.ruta) or ".", exist_ok=True)
        temporal = self.ruta + ".tmp"
        with open(temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False)
        os.replace(temporal, self.ruta)


class AlmacenPostgres:
    """Instantánea en una fila de Heroku Postgres / PostgreSQL de Compose."""

    def __init__(self, database_url):
        from psycopg.rows import dict_row
        from psycopg_pool import ConnectionPool

        from .persistencia import _normalizar_url

        self._pool = ConnectionPool(
            _normalizar_url(database_url),
            min_size=1,
            max_size=2,
            kwargs={"row_factory": dict_row},
            open=True,
        )
        with self._pool.connection() as con:
            con.execute(
                "CREATE TABLE IF NOT EXISTS admin_hechos ("
                "id INTEGER PRIMARY KEY CHECK (id = 1), "
                "hechos TEXT NOT NULL, "
                "actualizado TIMESTAMPTZ NOT NULL DEFAULT now())"
            )

    def cargar(self):
        with self._pool.connection() as con:
            fila = con.execute("SELECT hechos FROM admin_hechos WHERE id = 1").fetchone()
        return json.loads(fila["hechos"]) if fila else None

    def guardar(self, datos):
        with self._pool.connection() as con:
            con.execute(
                "INSERT INTO admin_hechos (id, hechos) VALUES (1, %s) "
                "ON CONFLICT (id) DO UPDATE SET hechos = EXCLUDED.hechos, "
                "actualizado = now()",
                (json.dumps(datos, ensure_ascii=False),),
            )


class AlmacenMemoria:
    """Sin persistencia: solo para pruebas unitarias."""

    def __init__(self):
        self.datos = None

    def cargar(self):
        return self.datos

    def guardar(self, datos):
        self.datos = datos


def crear_almacen(database_url, ruta_archivo):
    if database_url:
        return AlmacenPostgres(database_url)
    return AlmacenArchivo(ruta_archivo)


# --- Servicio ----------------------------------------------------------------

class Admin:
    def __init__(self, prolog, almacen, consultas):
        self._prolog = prolog
        self._almacen = almacen
        self._consultas = consultas
        self._lock = threading.RLock()

    # -- Acceso a Prolog ------------------------------------------------------

    def _filas(self, predicado, aridad, fijos=()):
        """Filas ``[arg0, arg1, ...]`` de un predicado, con los primeros fijos."""
        consulta = _patron(predicado, aridad, fijos)
        resultado = []
        for fila in self._prolog.consultar(consulta):
            resultado.append(
                list(fijos) + [fila[f"V{i}"] for i in range(len(fijos), aridad)]
            )
        return resultado

    def _ejecutar(self, objetivo):
        self._prolog.consultar(objetivo)

    def _agregar(self, predicado, *argumentos):
        self._ejecutar(f"assertz({_hecho(predicado, *argumentos)})")

    def _borrar(self, predicado, aridad, *fijos):
        """Elimina los hechos que empiezan con los argumentos fijos dados."""
        partes = [_termino(f) for f in fijos] + ["_"] * (aridad - len(fijos))
        self._ejecutar(f"retractall({predicado}({', '.join(partes)}))")

    def _fijar_texto(self, identificador, texto):
        if texto:
            self._borrar("texto", 2, identificador)
            self._agregar("texto", identificador, texto)

    def _disponible(self):
        if not self._prolog.ready:
            raise ErrorAdmin("La base de conocimiento no está disponible.", 503)

    # -- Persistencia ---------------------------------------------------------

    def restaurar(self):
        """Vuelve a cargar en Prolog la última instantánea guardada, si existe."""
        if not self._prolog.ready:
            return False
        datos = self._almacen.cargar()
        if not datos:
            return False
        with self._lock:
            self._aplicar(datos)
        return True

    def _aplicar(self, datos):
        """Reemplaza en Prolog los hechos editables por los de una instantánea."""
        for predicado, aridad in PREDICADOS_EDITABLES:
            filas = datos.get(predicado)
            if filas is None:
                continue
            self._borrar(predicado, aridad)
            if filas:
                hechos = ", ".join(_hecho(predicado, *fila) for fila in filas)
                self._ejecutar(f"maplist(assertz, [{hechos}])")

    def _instantanea(self):
        return {
            predicado: self._filas(predicado, aridad)
            for predicado, aridad in PREDICADOS_EDITABLES
        }

    @contextmanager
    def _transaccion(self):
        """Aplica un cambio de forma atómica.

        Si algo falla a mitad del cambio, o no se puede guardar, Prolog vuelve
        al estado anterior: nunca queda un caso o un medicamento a medias.
        """
        with self._lock:
            antes = self._instantanea()
            try:
                yield
                self._guardar_instantanea()
            except BaseException:
                self._aplicar(antes)
                raise

    def _guardar_instantanea(self):
        try:
            self._almacen.guardar(self._instantanea())
        except Exception as exc:  # noqa: BLE001 - se informa al administrador
            raise ErrorAdmin(
                "No se pudo guardar el cambio de forma persistente; no se aplicó "
                f"({type(exc).__name__}). Inténtalo de nuevo.",
                500,
            ) from exc

    # -- Consultas generales --------------------------------------------------

    def enfermedades(self):
        filas = self._filas("enfermedad", 2)
        return sorted(
            ({"enfermedad": f[0], "nombre": f[1]} for f in filas),
            key=lambda e: e["nombre"],
        )

    def _ids_enfermedades(self):
        return {f[0] for f in self._filas("enfermedad", 2)}

    def base_conocimiento(self):
        """Hechos cargados, tal como los exporta ``listar_base/2`` de Prolog."""
        self._disponible()
        resultado = {}
        for tipo in TIPOS_BASE:
            filas = self._prolog.consultar(f"listar_base({tipo}, Lista)")
            resultado[tipo] = list(filas[0]["Lista"]) if filas else []
        return resultado

    # -- Casos ----------------------------------------------------------------

    def _caso_existe(self, caso_id):
        return bool(self._filas("caso", 4, (caso_id,)))

    def _exigir_caso(self, caso_id):
        self._disponible()
        _id(caso_id, "caso_id")
        if not self._caso_existe(caso_id):
            raise ErrorAdmin(f"El caso '{caso_id}' no existe.", 404)

    def listar_casos(self):
        self._disponible()
        casos = []
        for caso_id, titulo, motivo, dificultad in self._filas("caso", 4):
            casos.append(
                {
                    "caso_id": caso_id,
                    "titulo": titulo,
                    "motivo": motivo,
                    "dificultad": dificultad,
                    "faltantes": self._faltantes(caso_id),
                }
            )
        return casos

    def _faltantes(self, caso_id):
        """Mínimos del enunciado que el caso todavía no cumple."""
        cantidades = {
            "candidatas": len(self._filas("candidata", 2, (caso_id,))),
            "evidencias": len(self._filas("evidencia", 4, (caso_id,))),
            "antecedentes": len(self._filas("antecedente", 3, (caso_id,))),
            "declaraciones": len(self._filas("declaracion", 5, (caso_id,))),
        }
        faltantes = []
        if not self._filas("paciente", 6, (caso_id,)):
            faltantes.append("datos del paciente")
        for clave, etiqueta, minimo in _MINIMOS:
            if cantidades[clave] < minimo:
                faltantes.append(f"{minimo} {etiqueta} (hay {cantidades[clave]})")
        return faltantes

    def obtener_caso(self, caso_id):
        self._exigir_caso(caso_id)
        _, titulo, motivo, dificultad = self._filas("caso", 4, (caso_id,))[0]
        dias = self._filas("dias_evolucion", 2, (caso_id,))
        return {
            "caso_id": caso_id,
            "titulo": titulo,
            "motivo": motivo,
            "dificultad": dificultad,
            "dias_evolucion": dias[0][1] if dias else None,
            "paciente": self.obtener_paciente(caso_id, validar=False),
            "candidatas": self.listar_candidatas(caso_id, validar=False),
            "evidencias": self.listar_evidencias(caso_id, validar=False),
            "antecedentes": self.listar_antecedentes(caso_id, validar=False),
            "declaraciones": self.listar_declaraciones(caso_id, validar=False),
            "faltantes": self._faltantes(caso_id),
        }

    def _datos_caso(self, datos, caso_id):
        titulo = _texto(datos.get("titulo"), "titulo", maximo=120)
        motivo = _texto(datos.get("motivo"), "motivo", maximo=300)
        dificultad = _opcion(datos.get("dificultad", "basico"), "dificultad", DIFICULTADES)
        dias = _numero(datos.get("dias_evolucion"), "dias_evolucion", 0, 365, requerido=False)
        return titulo, motivo, dificultad, dias

    def _escribir_caso(self, caso_id, titulo, motivo, dificultad, dias):
        self._borrar("caso", 4, caso_id)
        self._agregar("caso", caso_id, titulo, motivo, dificultad)
        self._borrar("dias_evolucion", 2, caso_id)
        if dias is not None:
            self._agregar("dias_evolucion", caso_id, dias)

    def crear_caso(self, datos):
        self._disponible()
        caso_id = _id(datos.get("caso_id"), "caso_id")
        titulo, motivo, dificultad, dias = self._datos_caso(datos, caso_id)
        with self._transaccion():
            if self._caso_existe(caso_id):
                raise ErrorAdmin(f"El caso '{caso_id}' ya existe.", 409)
            if len(self._filas("caso", 4)) >= MAX_CASOS:
                raise ErrorAdmin(f"Se alcanzó el máximo de {MAX_CASOS} casos.", 409)
            self._escribir_caso(caso_id, titulo, motivo, dificultad, dias)
        return self.obtener_caso(caso_id)

    def actualizar_caso(self, caso_id, datos):
        self._exigir_caso(caso_id)
        titulo, motivo, dificultad, dias = self._datos_caso(datos, caso_id)
        with self._transaccion():
            self._escribir_caso(caso_id, titulo, motivo, dificultad, dias)
        return self.obtener_caso(caso_id)

    def eliminar_caso(self, caso_id):
        self._exigir_caso(caso_id)
        if self._consultas.por_caso(caso_id):
            raise ErrorAdmin(
                "El caso tiene una consulta registrada y no se puede eliminar.", 409
            )
        with self._transaccion():
            for predicado, aridad in PREDICADOS_EDITABLES:
                if predicado in _PREDICADOS_DE_CASO:
                    self._borrar(predicado, aridad, caso_id)
        return {"caso_id": caso_id}

    # -- Paciente -------------------------------------------------------------

    def obtener_paciente(self, caso_id, validar=True):
        if validar:
            self._exigir_caso(caso_id)
        filas = self._filas("paciente", 6, (caso_id,))
        if not filas:
            return None
        _, nombre, edad, peso, sexo, embarazo = filas[0]
        return {
            "nombre": nombre,
            "edad": edad,
            "peso_kg": peso,
            "sexo": sexo,
            "embarazo": embarazo,
            "alergias": [f[1] for f in self._filas("alergia", 2, (caso_id,))],
            "enfermedades_cronicas": [
                f[1] for f in self._filas("enfermedad_cronica", 2, (caso_id,))
            ],
            "tratamientos_actuales": [
                f[1] for f in self._filas("tratamiento_actual", 2, (caso_id,))
            ],
        }

    def guardar_paciente(self, caso_id, datos):
        self._exigir_caso(caso_id)
        nombre = _texto(datos.get("nombre"), "nombre", maximo=120)
        edad = _numero(datos.get("edad"), "edad", 0, 120)
        peso = _numero(datos.get("peso_kg"), "peso_kg", 1, 400, entero=False)
        sexo = _opcion(datos.get("sexo"), "sexo", SEXOS)
        embarazo = _opcion(datos.get("embarazo", "no_aplica"), "embarazo", EMBARAZOS)
        if sexo == "m" and embarazo != "no_aplica":
            raise ErrorAdmin("Un paciente de sexo masculino lleva embarazo 'no_aplica'.")
        alergias = _lista_ids(datos.get("alergias"), "alergias")
        cronicas = _lista_ids(datos.get("enfermedades_cronicas"), "enfermedades_cronicas")
        tratamientos = _lista_ids(datos.get("tratamientos_actuales"), "tratamientos_actuales")
        with self._transaccion():
            self._borrar("paciente", 6, caso_id)
            self._agregar("paciente", caso_id, nombre, edad, peso, sexo, embarazo)
            for predicado, valores in (
                ("alergia", alergias),
                ("enfermedad_cronica", cronicas),
                ("tratamiento_actual", tratamientos),
            ):
                self._borrar(predicado, 2, caso_id)
                for valor in valores:
                    self._agregar(predicado, caso_id, valor)
        return self.obtener_paciente(caso_id, validar=False)

    # -- Candidatas -----------------------------------------------------------

    def listar_candidatas(self, caso_id, validar=True):
        if validar:
            self._exigir_caso(caso_id)
        nombres = {f[0]: f[1] for f in self._filas("enfermedad", 2)}
        return [
            {"enfermedad": f[1], "nombre": nombres.get(f[1], f[1])}
            for f in self._filas("candidata", 2, (caso_id,))
        ]

    def agregar_candidata(self, caso_id, datos):
        self._exigir_caso(caso_id)
        enfermedad = _id(datos.get("enfermedad"), "enfermedad")
        if enfermedad not in self._ids_enfermedades():
            raise ErrorAdmin(
                f"La enfermedad '{enfermedad}' no está en la base de conocimiento.", 404
            )
        with self._transaccion():
            if self._filas("candidata", 2, (caso_id, enfermedad)):
                raise ErrorAdmin("La enfermedad ya es candidata de este caso.", 409)
            self._agregar("candidata", caso_id, enfermedad)
        return self.listar_candidatas(caso_id, validar=False)

    def eliminar_candidata(self, caso_id, enfermedad):
        self._exigir_caso(caso_id)
        enfermedad = _id(enfermedad, "enfermedad")
        with self._transaccion():
            if not self._filas("candidata", 2, (caso_id, enfermedad)):
                raise ErrorAdmin("La enfermedad no es candidata de este caso.", 404)
            self._borrar("candidata", 2, caso_id, enfermedad)
        return self.listar_candidatas(caso_id, validar=False)

    # -- Evidencias -----------------------------------------------------------

    def _exigir_cupo(self, predicado, aridad, caso_id, nombre):
        if len(self._filas(predicado, aridad, (caso_id,))) >= MAX_POR_SECCION:
            raise ErrorAdmin(
                f"El caso ya tiene el máximo de {MAX_POR_SECCION} {nombre}.", 409
            )

    def _textos(self):
        return {f[0]: f[1] for f in self._filas("texto", 2)}

    def listar_evidencias(self, caso_id, validar=True):
        if validar:
            self._exigir_caso(caso_id)
        textos = self._textos()
        dias = {f[1]: f[2] for f in self._filas("inicio_evidencia", 3, (caso_id,))}
        resultados = {f[1]: f[2] for f in self._filas("resultado_prueba", 3, (caso_id,))}
        return [
            {
                "evidencia_id": f[1],
                "tipo": f[2],
                "estado": f[3],
                "dia": dias.get(f[1]),
                "resultado": resultados.get(f[1]),
                "texto": textos.get(f[1]),
            }
            for f in self._filas("evidencia", 4, (caso_id,))
        ]

    def _datos_evidencia(self, caso_id, datos):
        tipo = _opcion(datos.get("tipo"), "tipo", TIPOS_EVIDENCIA)
        estado = _opcion(datos.get("estado", "presente"), "estado", ESTADOS_EVIDENCIA)
        dia = _numero(datos.get("dia"), "dia", 1, 365, requerido=False)
        evolucion = self._filas("dias_evolucion", 2, (caso_id,))
        if dia is not None and evolucion and dia > evolucion[0][1]:
            raise ErrorAdmin(
                f"'dia' ({dia}) no puede superar los días de evolución del caso "
                f"({evolucion[0][1]})."
            )
        resultado = _texto(
            datos.get("resultado"), "resultado", requerido=(tipo == "prueba"), maximo=400
        )
        texto = _texto(datos.get("texto"), "texto", requerido=False, maximo=200)
        return tipo, estado, dia, resultado, texto

    def _escribir_evidencia(self, caso_id, evidencia_id, tipo, estado, dia, resultado, texto):
        self._borrar("evidencia", 4, caso_id, evidencia_id)
        self._agregar("evidencia", caso_id, evidencia_id, tipo, estado)
        self._borrar("inicio_evidencia", 3, caso_id, evidencia_id)
        if dia is not None:
            self._agregar("inicio_evidencia", caso_id, evidencia_id, dia)
        self._borrar("resultado_prueba", 3, caso_id, evidencia_id)
        if tipo == "prueba" and resultado:
            self._agregar("resultado_prueba", caso_id, evidencia_id, resultado)
        self._fijar_texto(evidencia_id, texto)

    def agregar_evidencia(self, caso_id, datos):
        self._exigir_caso(caso_id)
        evidencia_id = _id(datos.get("evidencia_id"), "evidencia_id")
        valores = self._datos_evidencia(caso_id, datos)
        with self._transaccion():
            if self._filas("evidencia", 4, (caso_id, evidencia_id)):
                raise ErrorAdmin("La evidencia ya existe en este caso.", 409)
            self._exigir_cupo("evidencia", 4, caso_id, "evidencias")
            self._escribir_evidencia(caso_id, evidencia_id, *valores)
        return self.listar_evidencias(caso_id, validar=False)

    def actualizar_evidencia(self, caso_id, evidencia_id, datos):
        self._exigir_caso(caso_id)
        evidencia_id = _id(evidencia_id, "evidencia_id")
        valores = self._datos_evidencia(caso_id, datos)
        with self._transaccion():
            if not self._filas("evidencia", 4, (caso_id, evidencia_id)):
                raise ErrorAdmin("La evidencia no existe en este caso.", 404)
            self._escribir_evidencia(caso_id, evidencia_id, *valores)
        return self.listar_evidencias(caso_id, validar=False)

    def _referenciada(self, caso_id, identificador):
        return [
            f[1] for f in self._filas("declaracion", 5, (caso_id,)) if f[3] == identificador
        ]

    def eliminar_evidencia(self, caso_id, evidencia_id):
        self._exigir_caso(caso_id)
        evidencia_id = _id(evidencia_id, "evidencia_id")
        with self._transaccion():
            if not self._filas("evidencia", 4, (caso_id, evidencia_id)):
                raise ErrorAdmin("La evidencia no existe en este caso.", 404)
            citadas = self._referenciada(caso_id, evidencia_id)
            if citadas:
                raise ErrorAdmin(
                    "La evidencia la cita la declaración " + ", ".join(citadas)
                    + ". Elimina primero esa declaración.",
                    409,
                )
            for predicado, aridad in (
                ("evidencia", 4), ("inicio_evidencia", 3), ("resultado_prueba", 3),
            ):
                self._borrar(predicado, aridad, caso_id, evidencia_id)
        return self.listar_evidencias(caso_id, validar=False)

    # -- Antecedentes ---------------------------------------------------------

    def listar_antecedentes(self, caso_id, validar=True):
        if validar:
            self._exigir_caso(caso_id)
        textos = self._textos()
        return [
            {"antecedente_id": f[1], "tipo": f[2], "texto": textos.get(f[1])}
            for f in self._filas("antecedente", 3, (caso_id,))
        ]

    def _escribir_antecedente(self, caso_id, antecedente_id, tipo, texto):
        self._borrar("antecedente", 3, caso_id, antecedente_id)
        self._agregar("antecedente", caso_id, antecedente_id, tipo)
        self._fijar_texto(antecedente_id, texto)

    def agregar_antecedente(self, caso_id, datos):
        self._exigir_caso(caso_id)
        antecedente_id = _id(datos.get("antecedente_id"), "antecedente_id")
        tipo = _opcion(datos.get("tipo"), "tipo", TIPOS_ANTECEDENTE)
        texto = _texto(datos.get("texto"), "texto", requerido=False, maximo=200)
        with self._transaccion():
            if self._filas("antecedente", 3, (caso_id, antecedente_id)):
                raise ErrorAdmin("El antecedente ya existe en este caso.", 409)
            self._exigir_cupo("antecedente", 3, caso_id, "antecedentes")
            self._escribir_antecedente(caso_id, antecedente_id, tipo, texto)
        return self.listar_antecedentes(caso_id, validar=False)

    def actualizar_antecedente(self, caso_id, antecedente_id, datos):
        self._exigir_caso(caso_id)
        antecedente_id = _id(antecedente_id, "antecedente_id")
        tipo = _opcion(datos.get("tipo"), "tipo", TIPOS_ANTECEDENTE)
        texto = _texto(datos.get("texto"), "texto", requerido=False, maximo=200)
        with self._transaccion():
            if not self._filas("antecedente", 3, (caso_id, antecedente_id)):
                raise ErrorAdmin("El antecedente no existe en este caso.", 404)
            self._escribir_antecedente(caso_id, antecedente_id, tipo, texto)
        return self.listar_antecedentes(caso_id, validar=False)

    def eliminar_antecedente(self, caso_id, antecedente_id):
        self._exigir_caso(caso_id)
        antecedente_id = _id(antecedente_id, "antecedente_id")
        with self._transaccion():
            if not self._filas("antecedente", 3, (caso_id, antecedente_id)):
                raise ErrorAdmin("El antecedente no existe en este caso.", 404)
            citadas = self._referenciada(caso_id, antecedente_id)
            if citadas:
                raise ErrorAdmin(
                    "El antecedente lo cita la declaración " + ", ".join(citadas)
                    + ". Elimina primero esa declaración.",
                    409,
                )
            self._borrar("antecedente", 3, caso_id, antecedente_id)
        return self.listar_antecedentes(caso_id, validar=False)

    # -- Declaraciones --------------------------------------------------------

    def listar_declaraciones(self, caso_id, validar=True):
        if validar:
            self._exigir_caso(caso_id)
        textos = self._textos()
        return [
            {
                "declaracion_id": f[1],
                "emisor": f[2],
                "sobre": f[3],
                "valor": f[4],
                "texto": textos.get(f[1]),
            }
            for f in self._filas("declaracion", 5, (caso_id,))
        ]

    def _datos_declaracion(self, caso_id, datos):
        emisor = _opcion(datos.get("emisor"), "emisor", EMISORES)
        sobre = _id(datos.get("sobre"), "sobre")
        valor = _opcion(datos.get("valor"), "valor", VALORES_DECLARACION)
        texto = _texto(datos.get("texto"), "texto", requerido=False, maximo=300)
        existe = self._filas("evidencia", 4, (caso_id, sobre)) or self._filas(
            "antecedente", 3, (caso_id, sobre)
        )
        if not existe:
            raise ErrorAdmin(
                f"'sobre' debe ser una evidencia o un antecedente de este caso; "
                f"'{sobre}' no lo es."
            )
        return emisor, sobre, valor, texto

    def _escribir_declaracion(self, caso_id, declaracion_id, emisor, sobre, valor, texto):
        self._borrar("declaracion", 5, caso_id, declaracion_id)
        self._agregar("declaracion", caso_id, declaracion_id, emisor, sobre, valor)
        self._fijar_texto(declaracion_id, texto)

    def agregar_declaracion(self, caso_id, datos):
        self._exigir_caso(caso_id)
        declaracion_id = _id(datos.get("declaracion_id"), "declaracion_id")
        valores = self._datos_declaracion(caso_id, datos)
        with self._transaccion():
            if self._filas("declaracion", 5, (caso_id, declaracion_id)):
                raise ErrorAdmin("La declaración ya existe en este caso.", 409)
            self._exigir_cupo("declaracion", 5, caso_id, "declaraciones")
            self._escribir_declaracion(caso_id, declaracion_id, *valores)
        return self.listar_declaraciones(caso_id, validar=False)

    def actualizar_declaracion(self, caso_id, declaracion_id, datos):
        self._exigir_caso(caso_id)
        declaracion_id = _id(declaracion_id, "declaracion_id")
        valores = self._datos_declaracion(caso_id, datos)
        with self._transaccion():
            if not self._filas("declaracion", 5, (caso_id, declaracion_id)):
                raise ErrorAdmin("La declaración no existe en este caso.", 404)
            self._escribir_declaracion(caso_id, declaracion_id, *valores)
        return self.listar_declaraciones(caso_id, validar=False)

    def eliminar_declaracion(self, caso_id, declaracion_id):
        self._exigir_caso(caso_id)
        declaracion_id = _id(declaracion_id, "declaracion_id")
        with self._transaccion():
            if not self._filas("declaracion", 5, (caso_id, declaracion_id)):
                raise ErrorAdmin("La declaración no existe en este caso.", 404)
            self._borrar("declaracion", 5, caso_id, declaracion_id)
        return self.listar_declaraciones(caso_id, validar=False)

    # -- Medicamentos ---------------------------------------------------------

    def _medicamento(self, fila):
        med_id, nombre, principio, familia = fila
        dosis_kg = self._filas("dosis_mg_kg", 3, (med_id,))
        edad = self._filas("edad_minima", 2, (med_id,))
        dosis = self._filas("dosis_referencia", 2, (med_id,))
        return {
            "med_id": med_id,
            "nombre": nombre,
            "principio_activo": principio,
            "familia": familia,
            "indicaciones": [f[1] for f in self._filas("indicacion", 2, (med_id,))],
            "contraindicaciones": [
                f[1] for f in self._filas("contraindicacion", 2, (med_id,))
            ],
            "interacciones": [f[1] for f in self._filas("interaccion", 2, (med_id,))],
            "edad_minima": edad[0][1] if edad else None,
            "dosis_referencia": dosis[0][1] if dosis else None,
            "dosis_mg_kg": (
                {"mg_por_kg": dosis_kg[0][1], "maximo_mg": dosis_kg[0][2]}
                if dosis_kg else None
            ),
        }

    def listar_medicamentos(self):
        self._disponible()
        return [self._medicamento(f) for f in self._filas("medicamento", 4)]

    def obtener_medicamento(self, med_id):
        self._disponible()
        _id(med_id, "med_id")
        filas = self._filas("medicamento", 4, (med_id,))
        if not filas:
            raise ErrorAdmin(f"El medicamento '{med_id}' no existe.", 404)
        return self._medicamento(filas[0])

    def _datos_medicamento(self, datos):
        nombre = _texto(datos.get("nombre"), "nombre", maximo=120)
        principio = _id(datos.get("principio_activo"), "principio_activo")
        familia = _id(datos.get("familia"), "familia")
        indicaciones = _lista_ids(datos.get("indicaciones"), "indicaciones")
        conocidas = self._ids_enfermedades()
        desconocidas = [i for i in indicaciones if i not in conocidas]
        if desconocidas:
            raise ErrorAdmin(
                "Indicaciones con enfermedades que no existen: " + ", ".join(desconocidas)
            )
        contra = _lista_ids(datos.get("contraindicaciones"), "contraindicaciones")
        interacciones = _lista_ids(datos.get("interacciones"), "interacciones")
        edad = _numero(datos.get("edad_minima"), "edad_minima", 0, 120, requerido=False)
        dosis = _texto(datos.get("dosis_referencia"), "dosis_referencia", requerido=False)
        dosis_kg = datos.get("dosis_mg_kg")
        if dosis_kg in (None, {}):
            dosis_kg = None
        elif isinstance(dosis_kg, dict):
            dosis_kg = (
                _numero(dosis_kg.get("mg_por_kg"), "mg_por_kg", 0.1, 1000, entero=False),
                _numero(dosis_kg.get("maximo_mg"), "maximo_mg", 1, 100000, entero=False),
            )
        else:
            raise ErrorAdmin("'dosis_mg_kg' debe tener 'mg_por_kg' y 'maximo_mg'.")
        return nombre, principio, familia, indicaciones, contra, interacciones, edad, dosis, dosis_kg

    def _escribir_medicamento(self, med_id, valores):
        nombre, principio, familia, indicaciones, contra, interacciones, edad, dosis, dosis_kg = valores
        for predicado in _PREDICADOS_DE_MEDICAMENTO:
            self._borrar(predicado, dict(PREDICADOS_EDITABLES)[predicado], med_id)
        self._agregar("medicamento", med_id, nombre, principio, familia)
        for enfermedad in indicaciones:
            self._agregar("indicacion", med_id, enfermedad)
        for condicion in contra:
            self._agregar("contraindicacion", med_id, condicion)
        for sustancia in interacciones:
            self._agregar("interaccion", med_id, sustancia)
        if edad is not None:
            self._agregar("edad_minima", med_id, edad)
        if dosis:
            self._agregar("dosis_referencia", med_id, dosis)
        if dosis_kg:
            self._agregar("dosis_mg_kg", med_id, *dosis_kg)

    def crear_medicamento(self, datos):
        self._disponible()
        med_id = _id(datos.get("med_id"), "med_id")
        valores = self._datos_medicamento(datos)
        with self._transaccion():
            if self._filas("medicamento", 4, (med_id,)):
                raise ErrorAdmin(f"El medicamento '{med_id}' ya existe.", 409)
            if len(self._filas("medicamento", 4)) >= MAX_MEDICAMENTOS:
                raise ErrorAdmin(f"Se alcanzó el máximo de {MAX_MEDICAMENTOS} medicamentos.", 409)
            self._escribir_medicamento(med_id, valores)
        return self.obtener_medicamento(med_id)

    def actualizar_medicamento(self, med_id, datos):
        self.obtener_medicamento(med_id)
        valores = self._datos_medicamento(datos)
        with self._transaccion():
            self._escribir_medicamento(med_id, valores)
        return self.obtener_medicamento(med_id)

    def eliminar_medicamento(self, med_id):
        self.obtener_medicamento(med_id)
        with self._transaccion():
            for predicado in _PREDICADOS_DE_MEDICAMENTO:
                self._borrar(predicado, dict(PREDICADOS_EDITABLES)[predicado], med_id)
        return {"med_id": med_id}
