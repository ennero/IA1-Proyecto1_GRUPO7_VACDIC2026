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
import logging
import os
import re
import threading
import unicodedata
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from .portadas import ORIGINALES, PORTADAS, archivo, sugerir

# Predicados cuyos hechos edita el módulo administrativo, con su aridad.
PREDICADOS_EDITABLES = (
    ("caso", 4), ("paciente", 6), ("alergia", 2), ("enfermedad_cronica", 2),
    ("tratamiento_actual", 2), ("candidata", 2), ("evidencia", 4),
    ("resultado_prueba", 3), ("inicio_evidencia", 3), ("dias_evolucion", 2),
    ("antecedente", 3), ("declaracion", 5),
    ("medicamento", 4), ("indicacion", 2), ("contraindicacion", 2),
    ("interaccion", 2), ("edad_minima", 2), ("dosis_referencia", 2),
    ("dosis_mg_kg", 3),
    ("enfermedad", 2), ("sintoma_cardinal", 2), ("evidencia_relacionada", 2),
    ("criterio_minimo", 3), ("factor_riesgo", 2), ("evolucion", 3),
    ("exclusion", 3), ("complicacion", 2),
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

# Predicados que cuelgan de una enfermedad (el primer argumento es su id).
_PREDICADOS_DE_ENFERMEDAD = (
    "enfermedad", "sintoma_cardinal", "evidencia_relacionada", "criterio_minimo",
    "factor_riesgo", "evolucion", "exclusion", "complicacion",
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
    ("declaraciones", "declaraciones del paciente", 5),
)

# Límites para que una carga errónea o abusiva no degrade la base de conocimiento.
MAX_CASOS = 30
MAX_MEDICAMENTOS = 200
MAX_POR_SECCION = 60
MAX_ELEMENTOS_LISTA = 40
MAX_ENFERMEDADES = 60
ESTADOS_EXCLUSION = ("presente", "ausente")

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


def _identificador_desde_texto(texto):
    """``'Dengue grave con signos'`` -> ``dengue_grave_con_signos`` (ASCII, snake_case)."""
    ascii_ = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
    ident = re.sub(r"[^a-z0-9]+", "_", ascii_.lower()).strip("_")[:50].strip("_")
    if not ident or not ident[0].isalpha():
        ident = "c_" + ident if ident else ""
    return ident


def _termino(valor):
    """Texto Prolog de un valor: número tal cual, texto como átomo entre comillas."""
    if isinstance(valor, bool):
        raise TypeError("Booleano no soportado")
    if isinstance(valor, (list, tuple)):
        return "[" + ", ".join(_termino(v) for v in valor) + "]"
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

    nombre = "Archivo local (data/)"

    def ultima_modificacion(self):
        if not os.path.exists(self.ruta):
            return None
        return datetime.fromtimestamp(os.path.getmtime(self.ruta), timezone.utc).isoformat(
            timespec="seconds"
        )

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

    nombre = "PostgreSQL"

    def cargar(self):
        with self._pool.connection() as con:
            fila = con.execute("SELECT hechos FROM admin_hechos WHERE id = 1").fetchone()
        return json.loads(fila["hechos"]) if fila else None

    def ultima_modificacion(self):
        with self._pool.connection() as con:
            fila = con.execute("SELECT actualizado FROM admin_hechos WHERE id = 1").fetchone()
        return fila["actualizado"].isoformat(timespec="seconds") if fila else None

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

    nombre = "Memoria (sin persistencia)"

    def __init__(self):
        self.datos = None

    def ultima_modificacion(self):
        return None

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
    def __init__(self, prolog, almacen, consultas, ruta_exportacion="/tmp/logic-detective-casos"):
        self._prolog = prolog
        self._almacen = almacen
        self._portadas = {}
        self._consultas = consultas
        self._ruta_exportacion = Path(ruta_exportacion)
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
        with self._lock:
            if datos:
                self._aplicar(datos)
            self._exportar_casos(self._instantanea())
        return bool(datos)

    def _aplicar(self, datos):
        """Reemplaza en Prolog los hechos editables por los de una instantánea."""
        # Las instantáneas anteriores podían repetir la ilustración predeterminada.
        self._portadas = {}
        pendientes = []
        for caso_id, titulo, *_ in datos.get("caso", []):
            clave = datos.get("_portadas", {}).get(caso_id)
            if clave in PORTADAS and clave not in self._portadas.values():
                self._portadas[caso_id] = clave
            elif caso_id not in ORIGINALES:
                pendientes.append((caso_id, titulo))
        for caso_id, titulo in pendientes:
            self._portadas[caso_id] = sugerir(titulo, set(self._portadas.values()))
        for predicado, aridad in PREDICADOS_EDITABLES:
            filas = datos.get(predicado)
            if filas is None:
                continue
            self._borrar(predicado, aridad)
            if filas:
                hechos = ", ".join(_hecho(predicado, *fila) for fila in filas)
                self._ejecutar(f"maplist(assertz, [{hechos}])")

    def _instantanea(self):
        datos = {
            predicado: self._filas(predicado, aridad)
            for predicado, aridad in PREDICADOS_EDITABLES
        }
        datos["_portadas"] = self._portadas.copy()
        return datos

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
        datos = self._instantanea()
        try:
            self._almacen.guardar(datos)
        except Exception as exc:  # noqa: BLE001 - se informa al administrador
            raise ErrorAdmin(
                "No se pudo guardar el cambio de forma persistente; no se aplicó "
                f"({type(exc).__name__}). Inténtalo de nuevo.",
                500,
            ) from exc
        self._exportar_casos(datos)

    def _exportar_casos(self, datos):
        """Materializa los hechos por expediente desde la instantánea activa."""
        carpeta = self._ruta_exportacion
        try:
            carpeta.mkdir(mode=0o700, exist_ok=True)
            textos = dict(datos.get("texto", []))
            vigentes = set()
            for caso_id, *_ in datos["caso"]:
                if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", caso_id):
                    continue
                destino = carpeta / f"{caso_id}.pl"
                vigentes.add(destino)
                lineas = [":- encoding(utf8)."]
                claves = set()
                for predicado in _PREDICADOS_DE_CASO:
                    for fila in datos.get(predicado, []):
                        if fila[0] == caso_id:
                            lineas.append(_hecho(predicado, *fila) + ".")
                            claves.update(v for v in fila if isinstance(v, str) and v in textos)
                lineas.extend(_hecho("texto", clave, textos[clave]) + "." for clave in sorted(claves))
                contenido = "\n".join(lineas) + "\n"
                if destino.exists() and destino.read_text(encoding="utf-8") == contenido:
                    continue
                with NamedTemporaryFile(mode="w", encoding="utf-8", dir=carpeta, delete=False) as archivo:
                    temporal = Path(archivo.name)
                    try:
                        archivo.write(contenido)
                        archivo.close()
                        temporal.replace(destino)
                    finally:
                        temporal.unlink(missing_ok=True)
            for viejo in carpeta.glob("*.pl"):
                if viejo not in vigentes:
                    viejo.unlink()
            logging.getLogger(__name__).info("Exportados %d expedientes Prolog en %s", len(vigentes), carpeta)
        except OSError:
            logging.getLogger(__name__).exception("No se pudieron exportar los expedientes Prolog")

    # -- Consultas generales --------------------------------------------------

    def enfermedades(self):
        filas = self._filas("enfermedad", 2)
        return sorted(
            ({"enfermedad": f[0], "nombre": f[1]} for f in filas),
            key=lambda e: e["nombre"],
        )

    def _ids_enfermedades(self):
        return {f[0] for f in self._filas("enfermedad", 2)}

    def resumen(self):
        return construir_resumen(self)

    def detalle_base(self):
        return construir_detalle_base(self)

    def base_conocimiento(self):
        """Hechos cargados, tal como los exporta ``listar_base/2`` de Prolog."""
        self._disponible()
        resultado = {}
        for tipo in TIPOS_BASE:
            filas = self._prolog.consultar(f"listar_base({tipo}, Lista)")
            resultado[tipo] = list(filas[0]["Lista"]) if filas else []
        return resultado

    # -- Enfermedades ---------------------------------------------------------

    def listar_enfermedades(self):
        """Enfermedades con un resumen; ``enfermedad`` y ``nombre`` sirven de selector."""
        self._disponible()
        cardinales = _agrupar(self._filas("sintoma_cardinal", 2))
        candidatas = _agrupar(self._filas("candidata", 2), 1)
        indicadas = _agrupar(self._filas("indicacion", 2), 1)
        return sorted(
            (
                {
                    "enfermedad": f[0],
                    "nombre": f[1],
                    "sintomas_cardinales": len(cardinales.get(f[0], [])),
                    "medicamentos": len(indicadas.get(f[0], [])),
                    "casos": len(candidatas.get(f[0], [])),
                }
                for f in self._filas("enfermedad", 2)
            ),
            key=lambda e: e["nombre"],
        )

    def _exigir_enfermedad(self, enfermedad_id):
        self._disponible()
        _id(enfermedad_id, "enfermedad")
        if not self._filas("enfermedad", 2, (enfermedad_id,)):
            raise ErrorAdmin(f"La enfermedad '{enfermedad_id}' no existe.", 404)

    def obtener_enfermedad(self, enfermedad_id):
        self._exigir_enfermedad(enfermedad_id)
        textos = self._textos()
        nombre = self._filas("enfermedad", 2, (enfermedad_id,))[0][1]
        criterio = self._filas("criterio_minimo", 3, (enfermedad_id,))
        evolucion = self._filas("evolucion", 3, (enfermedad_id,))
        datos = {
            "enfermedad": enfermedad_id,
            "nombre": nombre,
            "sintomas_cardinales": [f[1] for f in self._filas("sintoma_cardinal", 2, (enfermedad_id,))],
            "evidencias_relacionadas": [
                f[1] for f in self._filas("evidencia_relacionada", 2, (enfermedad_id,))
            ],
            "criterio_minimo": (
                {"evidencias": list(criterio[0][1]), "minimo": criterio[0][2]} if criterio else None
            ),
            "factores_riesgo": [f[1] for f in self._filas("factor_riesgo", 2, (enfermedad_id,))],
            "evolucion": (
                {"dia_min": evolucion[0][1], "dia_max": evolucion[0][2]} if evolucion else None
            ),
            "exclusiones": [
                {"evidencia": f[1], "estado": f[2]}
                for f in self._filas("exclusion", 3, (enfermedad_id,))
            ],
            "complicaciones": [
                {"id": f[1], "texto": textos.get(f[1]) or f[1].replace("_", " ")}
                for f in self._filas("complicacion", 2, (enfermedad_id,))
            ],
            "medicamentos": [f[0] for f in self._filas("indicacion", 2) if f[1] == enfermedad_id],
        }
        datos["advertencias"] = self._advertencias_enfermedad(datos)
        return datos

    def _advertencias_enfermedad(self, datos):
        """Avisos que explican por qué una enfermedad podría no activarse.

        Las exclusiones no cuentan: una exclusión que ningún caso tiene es lo normal
        (la enfermedad sigue activa hasta que alguien registre esa evidencia).
        """
        en_casos = {f[1] for f in self._filas("evidencia", 4)}
        antecedentes = {f[1] for f in self._filas("antecedente", 3)}
        usadas = (
            set(datos["sintomas_cardinales"]) | set(datos["evidencias_relacionadas"])
            | set((datos["criterio_minimo"] or {}).get("evidencias", []))
        )
        avisos = []
        sin_caso = sorted(usadas - en_casos)
        if sin_caso:
            avisos.append(
                "Estas evidencias no aparecen en ningún caso, así que no se activarán hasta "
                "agregarlas a uno: " + ", ".join(sin_caso) + "."
            )
        sin_antecedente = sorted(set(datos["factores_riesgo"]) - antecedentes
                                 - {f[1] for f in self._filas("enfermedad_cronica", 2)})
        if sin_antecedente:
            avisos.append(
                "Estos factores de riesgo no aparecen en ningún caso: "
                + ", ".join(sin_antecedente) + "."
            )
        if not any(f[1] == datos["enfermedad"] for f in self._filas("candidata", 2)):
            avisos.append("No es candidata de ningún caso: agrégala desde la pantalla de casos.")
        if not datos["medicamentos"]:
            avisos.append("Ningún medicamento la indica: ante este diagnóstico se referirá al médico.")
        return avisos

    def _datos_enfermedad(self, datos):
        nombre = _texto(datos.get("nombre"), "nombre", maximo=120)
        cardinales = _lista_ids(datos.get("sintomas_cardinales"), "sintomas_cardinales")
        if not cardinales:
            raise ErrorAdmin("Indica al menos un síntoma cardinal.")
        relacionadas = _lista_ids(datos.get("evidencias_relacionadas"), "evidencias_relacionadas")
        criterio = datos.get("criterio_minimo")
        if not isinstance(criterio, dict):
            raise ErrorAdmin("Falta 'criterio_minimo' con 'evidencias' y 'minimo'.")
        evidencias_criterio = _lista_ids(criterio.get("evidencias"), "criterio_minimo.evidencias")
        if not evidencias_criterio:
            raise ErrorAdmin("El criterio mínimo necesita al menos una evidencia.")
        minimo = _numero(criterio.get("minimo"), "criterio_minimo.minimo", 1, len(evidencias_criterio))
        evolucion = datos.get("evolucion")
        if not isinstance(evolucion, dict):
            raise ErrorAdmin("Falta 'evolucion' con 'dia_min' y 'dia_max'.")
        dia_min = _numero(evolucion.get("dia_min"), "evolucion.dia_min", 0, 365)
        dia_max = _numero(evolucion.get("dia_max"), "evolucion.dia_max", 0, 365)
        if dia_min > dia_max:
            raise ErrorAdmin("'evolucion.dia_min' no puede superar a 'evolucion.dia_max'.")
        factores = _lista_ids(datos.get("factores_riesgo"), "factores_riesgo")

        exclusiones = []
        crudas = datos.get("exclusiones") or []
        if not isinstance(crudas, list) or len(crudas) > MAX_ELEMENTOS_LISTA:
            raise ErrorAdmin("'exclusiones' debe ser una lista de hasta "
                             f"{MAX_ELEMENTOS_LISTA} elementos.")
        for item in crudas:
            if not isinstance(item, dict):
                raise ErrorAdmin("Cada exclusión necesita 'evidencia' y 'estado'.")
            par = (
                _id(item.get("evidencia"), "exclusiones.evidencia"),
                _opcion(item.get("estado"), "exclusiones.estado", ESTADOS_EXCLUSION),
            )
            if par not in exclusiones:
                exclusiones.append(par)

        complicaciones = []
        crudas = datos.get("complicaciones") or []
        if not isinstance(crudas, list) or len(crudas) > MAX_ELEMENTOS_LISTA:
            raise ErrorAdmin("'complicaciones' debe ser una lista de hasta "
                             f"{MAX_ELEMENTOS_LISTA} elementos.")
        for item in crudas:
            if isinstance(item, str):
                item = {"texto": item}
            if not isinstance(item, dict):
                raise ErrorAdmin("Cada complicación necesita 'texto'.")
            texto = _texto(item.get("texto"), "complicaciones.texto", maximo=200)
            ident = item.get("id") or _identificador_desde_texto(texto)
            ident = _id(ident, "complicaciones.id")
            if ident not in [c[0] for c in complicaciones]:
                complicaciones.append((ident, texto))

        medicamentos = _lista_ids(datos.get("medicamentos"), "medicamentos")
        existentes = {f[0] for f in self._filas("medicamento", 4)}
        faltan = [m for m in medicamentos if m not in existentes]
        if faltan:
            raise ErrorAdmin("Medicamentos que no existen: " + ", ".join(faltan))

        # Las cardinales y las del criterio mínimo también son evidencias relacionadas.
        relacionadas = list(dict.fromkeys(cardinales + evidencias_criterio + relacionadas))
        return (nombre, cardinales, relacionadas, evidencias_criterio, minimo,
                dia_min, dia_max, factores, exclusiones, complicaciones, medicamentos)

    def _escribir_enfermedad(self, enfermedad_id, valores):
        (nombre, cardinales, relacionadas, evidencias_criterio, minimo, dia_min, dia_max,
         factores, exclusiones, complicaciones, medicamentos) = valores
        for predicado in _PREDICADOS_DE_ENFERMEDAD:
            self._borrar(predicado, dict(PREDICADOS_EDITABLES)[predicado], enfermedad_id)
        self._ejecutar(f"retractall(indicacion(_, {_termino(enfermedad_id)}))")
        self._agregar("enfermedad", enfermedad_id, nombre)
        self._fijar_texto(enfermedad_id, nombre)
        for evidencia in cardinales:
            self._agregar("sintoma_cardinal", enfermedad_id, evidencia)
        for evidencia in relacionadas:
            self._agregar("evidencia_relacionada", enfermedad_id, evidencia)
        self._agregar("criterio_minimo", enfermedad_id, evidencias_criterio, minimo)
        for factor in factores:
            self._agregar("factor_riesgo", enfermedad_id, factor)
        self._agregar("evolucion", enfermedad_id, dia_min, dia_max)
        for evidencia, estado in exclusiones:
            self._agregar("exclusion", enfermedad_id, evidencia, estado)
        for ident, texto in complicaciones:
            self._agregar("complicacion", enfermedad_id, ident)
            self._fijar_texto(ident, texto)
        for med_id in medicamentos:
            self._agregar("indicacion", med_id, enfermedad_id)

    def crear_enfermedad(self, datos):
        self._disponible()
        enfermedad_id = _id(datos.get("enfermedad"), "enfermedad")
        valores = self._datos_enfermedad(datos)
        with self._transaccion():
            if self._filas("enfermedad", 2, (enfermedad_id,)):
                raise ErrorAdmin(f"La enfermedad '{enfermedad_id}' ya existe.", 409)
            if len(self._filas("enfermedad", 2)) >= MAX_ENFERMEDADES:
                raise ErrorAdmin(f"Se alcanzó el máximo de {MAX_ENFERMEDADES} enfermedades.", 409)
            self._escribir_enfermedad(enfermedad_id, valores)
        return self.obtener_enfermedad(enfermedad_id)

    def actualizar_enfermedad(self, enfermedad_id, datos):
        self._exigir_enfermedad(enfermedad_id)
        valores = self._datos_enfermedad(datos)
        with self._transaccion():
            self._escribir_enfermedad(enfermedad_id, valores)
        return self.obtener_enfermedad(enfermedad_id)

    def eliminar_enfermedad(self, enfermedad_id):
        self._exigir_enfermedad(enfermedad_id)
        casos = [f[0] for f in self._filas("candidata", 2) if f[1] == enfermedad_id]
        if casos:
            raise ErrorAdmin(
                "La enfermedad es candidata de estos casos; quítala de ellos primero: "
                + ", ".join(casos) + ".",
                409,
            )
        with self._transaccion():
            for predicado in _PREDICADOS_DE_ENFERMEDAD:
                self._borrar(predicado, dict(PREDICADOS_EDITABLES)[predicado], enfermedad_id)
            self._ejecutar(f"retractall(indicacion(_, {_termino(enfermedad_id)}))")
        return {"enfermedad": enfermedad_id}

    def ids_conocidos(self):
        """Ids de evidencias y antecedentes que ya existen y qué enfermedades los usan.

        Sirve para sugerir ids al escribir un caso: reutilizar un id conocido es
        lo que hace que el dato influya en el diagnóstico.
        """
        self._disponible()
        textos = self._textos()
        nombres = {f[0]: f[1] for f in self._filas("enfermedad", 2)}
        usan_evidencia, usan_factor = {}, {}

        def anotar(destino, identificador, enfermedad):
            destino.setdefault(identificador, set()).add(nombres.get(enfermedad, enfermedad))

        for enfermedad, evidencia in self._filas("sintoma_cardinal", 2):
            anotar(usan_evidencia, evidencia, enfermedad)
        for enfermedad, evidencia in self._filas("evidencia_relacionada", 2):
            anotar(usan_evidencia, evidencia, enfermedad)
        for enfermedad, evidencias, _minimo in self._filas("criterio_minimo", 3):
            for evidencia in evidencias:
                anotar(usan_evidencia, evidencia, enfermedad)
        for enfermedad, evidencia, _estado in self._filas("exclusion", 3):
            anotar(usan_evidencia, evidencia, enfermedad)
        for enfermedad, factor in self._filas("factor_riesgo", 2):
            anotar(usan_factor, factor, enfermedad)

        tipos_ev, tipos_ant = {}, {}
        for f in self._filas("evidencia", 4):
            tipos_ev.setdefault(f[1], f[2])
        for f in self._filas("antecedente", 3):
            tipos_ant.setdefault(f[1], f[2])

        def armar(identificadores, usan, tipos=None):
            return sorted(
                (
                    {
                        "id": i,
                        "nombre": textos.get(i) or i.replace("_", " "),
                        "usada_por": sorted(usan.get(i, [])),
                        "tipo": (tipos or {}).get(i),
                    }
                    for i in identificadores
                ),
                key=lambda e: e["nombre"].lower(),
            )

        usan_complicacion = {}
        for enfermedad, complicacion in self._filas("complicacion", 2):
            anotar(usan_complicacion, complicacion, enfermedad)

        medicamentos = self._filas("medicamento", 4)
        familias = {m[3] for m in medicamentos}
        principios = {m[2] for m in medicamentos}

        def valores(*predicados):
            return {f[1] for predicado in predicados for f in self._filas(predicado, 2)}

        return {
            "familia": sorted(familias),
            "principio_activo": sorted(principios),
            "alergias": sorted(familias | principios | valores("alergia")),
            "condiciones": sorted(valores("contraindicacion", "enfermedad_cronica") | set(nombres)),
            "sustancias": sorted(principios | valores("interaccion", "tratamiento_actual")),
            "declaraciones": armar({f[1] for f in self._filas("declaracion", 5)}, {}),
            "evidencias": armar(set(tipos_ev) | set(usan_evidencia), usan_evidencia, tipos_ev),
            "antecedentes": armar(set(tipos_ant) | set(usan_factor), usan_factor, tipos_ant),
            "complicaciones": armar(set(usan_complicacion), usan_complicacion),
        }

    # -- Casos ----------------------------------------------------------------

    def _caso_existe(self, caso_id):
        return bool(self._filas("caso", 4, (caso_id,)))

    def _exigir_caso(self, caso_id):
        self._disponible()
        _id(caso_id, "caso_id")
        if not self._caso_existe(caso_id):
            raise ErrorAdmin(f"El caso '{caso_id}' no existe.", 404)

    def registros_por_caso(self, seccion):
        """Lee cada predicado una vez para todo el listado, incluso con muchos casos."""
        self._disponible()
        lectores = {
            "evidencias": self.listar_evidencias,
            "antecedentes": self.listar_antecedentes,
            "declaraciones": self.listar_declaraciones,
        }
        if seccion not in lectores:
            raise ErrorAdmin("Sección desconocida.", 404)
        filas = lectores[seccion](None, validar=False)
        grupos = {}
        for fila in filas:
            grupos.setdefault(fila.pop("caso_id"), []).append(fila)
        return [
            {"caso_id": caso, "titulo": titulo, "filas": grupos.get(caso, [])}
            for caso, titulo, _, _ in self._filas("caso", 4)
        ]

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
                    "faltantes": self.requisitos_pendientes(caso_id),
                }
            )
        return casos

    def _conteos_minimos(self, caso_id):
        return {
            "candidatas": len(self._filas("candidata", 2, (caso_id,))),
            "evidencias": len(self._filas("evidencia", 4, (caso_id,))),
            "antecedentes": len(self._filas("antecedente", 3, (caso_id,))),
            "declaraciones": sum(
                fila[2] == "paciente" for fila in self._filas("declaracion", 5, (caso_id,))
            ),
        }

    def requisitos_pendientes(self, caso_id, cantidades=None):
        """Mínimos del enunciado que el caso todavía no cumple."""
        if cantidades is None:
            cantidades = self._conteos_minimos(caso_id)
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
            "portada": self.portada(caso_id),
            "paciente": self.obtener_paciente(caso_id, validar=False),
            "candidatas": self.listar_candidatas(caso_id, validar=False),
            "evidencias": self.listar_evidencias(caso_id, validar=False),
            "antecedentes": self.listar_antecedentes(caso_id, validar=False),
            "declaraciones": self.listar_declaraciones(caso_id, validar=False),
            "faltantes": self.requisitos_pendientes(caso_id),
        }

    def portada(self, caso_id):
        with self._lock:
            return self._portadas.get(caso_id, caso_id if caso_id in ORIGINALES else "20")

    def archivo_portada(self, caso_id):
        return archivo(self.portada(caso_id))

    def sugerir_portada(self, titulo, caso_id=None):
        with self._lock:
            usadas = {v for k, v in self._portadas.items() if k != caso_id}
            return {"id": sugerir(titulo, usadas), "usadas": sorted(usadas)}

    def _guardar_portada(self, caso_id, datos):
        if "portada" not in datos and (caso_id in self._portadas or caso_id in ORIGINALES):
            return
        propuesta = self.sugerir_portada(datos["titulo"], caso_id)
        clave = datos.get("portada", "auto")
        if clave == "auto":
            clave = propuesta["id"]
        opciones = list(PORTADAS)
        if caso_id in ORIGINALES:
            opciones.append(caso_id)
        if clave in propuesta["usadas"]:
            raise ErrorAdmin("Otro caso ya utiliza esa portada. Elige otra ilustración.", 409)
        self._portadas[caso_id] = _opcion(clave, "portada", opciones)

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
            self._guardar_portada(caso_id, datos)
            self._escribir_caso(caso_id, titulo, motivo, dificultad, dias)
        return self.obtener_caso(caso_id)

    def actualizar_caso(self, caso_id, datos):
        self._exigir_caso(caso_id)
        titulo, motivo, dificultad, dias = self._datos_caso(datos, caso_id)
        with self._transaccion():
            self._guardar_portada(caso_id, datos)
            self._escribir_caso(caso_id, titulo, motivo, dificultad, dias)
        return self.obtener_caso(caso_id)

    def eliminar_caso(self, caso_id):
        self._exigir_caso(caso_id)
        if self._consultas.por_caso(caso_id):
            raise ErrorAdmin(
                "El caso tiene una consulta registrada y no se puede eliminar.", 409
            )
        with self._transaccion():
            self._portadas.pop(caso_id, None)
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
        fijos = (caso_id,) if caso_id is not None else ()
        textos = self._textos()
        dias = {(f[0], f[1]): f[2] for f in self._filas("inicio_evidencia", 3, fijos)}
        resultados = {(f[0], f[1]): f[2] for f in self._filas("resultado_prueba", 3, fijos)}
        return [
            {
                **({"caso_id": f[0]} if not fijos else {}),
                "evidencia_id": f[1],
                "tipo": f[2],
                "estado": f[3],
                "dia": dias.get((f[0], f[1])),
                "resultado": resultados.get((f[0], f[1])),
                "texto": textos.get(f[1]),
            }
            for f in self._filas("evidencia", 4, fijos)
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
        fijos = (caso_id,) if caso_id is not None else ()
        textos = self._textos()
        return [
            {
                **({"caso_id": f[0]} if not fijos else {}),
                "antecedente_id": f[1], "tipo": f[2], "texto": textos.get(f[1]),
            }
            for f in self._filas("antecedente", 3, fijos)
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
        fijos = (caso_id,) if caso_id is not None else ()
        textos = self._textos()
        return [
            {
                **({"caso_id": f[0]} if not fijos else {}),
                "declaracion_id": f[1],
                "emisor": f[2],
                "sobre": f[3],
                "valor": f[4],
                "texto": textos.get(f[1]),
            }
            for f in self._filas("declaracion", 5, fijos)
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


# --- Panel de control ------------------------------------------------------------

def _porcentaje(cantidad, minimo):
    return min(100, round(100 * cantidad / minimo)) if minimo else 100


def _resumen_casos(admin, estados):
    casos = []
    for caso_id, titulo, _motivo, dificultad in admin._filas("caso", 4):
        conteos = admin._conteos_minimos(caso_id)
        tiene_paciente = bool(admin._filas("paciente", 6, (caso_id,)))
        partes = [100 if tiene_paciente else 0] + [
            _porcentaje(conteos[clave], minimo) for clave, _e, minimo in _MINIMOS
        ]
        casos.append(
            {
                "caso_id": caso_id,
                "titulo": titulo,
                "dificultad": dificultad,
                "paciente": tiene_paciente,
                "conteos": conteos,
                "minimos": {clave: minimo for clave, _e, minimo in _MINIMOS},
                "cumplimiento": round(sum(partes) / len(partes)),
                "faltantes": admin.requisitos_pendientes(caso_id, conteos),
                "consulta": estados.get(caso_id, "sin_iniciar"),
            }
        )
    return casos


def construir_resumen(admin):
    """Indicadores del panel de control: solo lectura, sin efectos secundarios."""
    admin._disponible()
    consultas = admin._consultas.listar()
    estados = {c["caso_id"]: c["estado"] for c in consultas}
    nombres = {f[0]: f[1] for f in admin._filas("caso", 4)}

    casos = _resumen_casos(admin, estados)

    medicamentos = admin._filas("medicamento", 4)
    indicaciones = admin._filas("indicacion", 2)
    por_enfermedad = Counter(f[1] for f in indicaciones)
    con_indicacion = {f[0] for f in indicaciones}
    familias = Counter(f[3] for f in medicamentos)
    enfermedades = [
        {"enfermedad": f[0], "nombre": f[1], "medicamentos": por_enfermedad.get(f[0], 0)}
        for f in admin._filas("enfermedad", 2)
    ]
    enfermedades.sort(key=lambda e: (-e["medicamentos"], e["nombre"]))
    sin_indicacion = [f[0] for f in medicamentos if f[0] not in con_indicacion]

    acciones = Counter()
    actividad = []
    for consulta in consultas:
        for entrada in admin._consultas.bitacora(consulta["consulta_id"]):
            acciones[entrada["accion"]] += 1
            actividad.append(
                {
                    "fecha_hora": entrada["fecha_hora"],
                    "consulta_id": consulta["consulta_id"],
                    "caso": nombres.get(consulta["caso_id"], consulta["caso_id"]),
                    "accion": entrada["accion"],
                    "detalle": entrada["detalle"],
                }
            )
    actividad.sort(key=lambda a: a["fecha_hora"] or "", reverse=True)

    completadas = sum(1 for c in consultas if c["estado"] == "completada")
    iniciadas = len(consultas) - completadas

    almacen = admin._almacen
    sistema = {
        "prolog": admin._prolog.ready,
        "persistencia": getattr(almacen, "nombre", type(almacen).__name__),
        "ultima_edicion": almacen.ultima_modificacion()
        if hasattr(almacen, "ultima_modificacion") else None,
    }

    alertas = []
    incompletos = [c for c in casos if c["faltantes"]]
    if incompletos:
        alertas.append(
            {
                "nivel": "aviso",
                "texto": f"{len(incompletos)} caso(s) no cumplen los mínimos del enunciado: "
                + ", ".join(c["titulo"] for c in incompletos),
                "enlace": "/admin/casos",
            }
        )
    if sin_indicacion:
        alertas.append(
            {
                "nivel": "aviso",
                "texto": f"{len(sin_indicacion)} medicamento(s) sin ninguna indicación: "
                + ", ".join(sin_indicacion[:5]) + ("…" if len(sin_indicacion) > 5 else ""),
                "enlace": "/admin/medicamentos",
            }
        )
    sin_cobertura = [e["nombre"] for e in enfermedades if e["medicamentos"] == 0]
    if sin_cobertura:
        alertas.append(
            {
                "nivel": "info",
                "texto": "Enfermedades sin medicamento indicado (se referirá al médico): "
                + ", ".join(sin_cobertura),
                "enlace": "/admin/base-conocimiento",
            }
        )
    if not sistema["prolog"]:
        alertas.append({"nivel": "critico", "texto": "Prolog no está disponible.", "enlace": None})
    if sistema["persistencia"].startswith("Archivo") and os.environ.get("DYNO"):
        alertas.append(
            {
                "nivel": "critico",
                "texto": "Producción sin PostgreSQL: los cambios se perderán al reiniciar el dyno.",
                "enlace": None,
            }
        )

    return {
        "sistema": sistema,
        "totales": {
            "casos": len(casos),
            "medicamentos": len(medicamentos),
            "enfermedades": len(enfermedades),
            "reglas": len(admin._filas("regla", 2)),
            "alarmas": len(admin._filas("sintoma_alarma", 1)),
            "evidencias": sum(c["conteos"]["evidencias"] for c in casos),
            "consultas": len(consultas),
            "acciones": sum(acciones.values()),
        },
        "cumplimiento_global": round(sum(c["cumplimiento"] for c in casos) / len(casos))
        if casos else 0,
        "casos": casos,
        "familias": [{"familia": f, "cantidad": n} for f, n in familias.most_common()],
        "enfermedades": enfermedades,
        "medicamentos_sin_indicacion": sin_indicacion,
        "consultas": {
            "sin_iniciar": sum(1 for c in casos if c["consulta"] == "sin_iniciar"),
            "iniciadas": iniciadas,
            "completadas": completadas,
        },
        "acciones": [{"accion": a, "cantidad": n} for a, n in acciones.most_common(8)],
        "actividad": actividad[:8],
        "alertas": alertas,
    }


# --- Vista detallada de la base de conocimiento -------------------------------------

def _agrupar(filas, indice=0):
    """``{clave: [fila, ...]}`` agrupando por el argumento ``indice``."""
    grupos = {}
    for fila in filas:
        grupos.setdefault(fila[indice], []).append(fila)
    return grupos


def construir_detalle_base(admin):
    """Cada elemento de ``listar_base/2`` con su nombre legible y sus datos.

    Los identificadores y su orden salen de ``listar_base/2``; el resto se lee
    de los hechos para que la vista sea explicable sin abrir los archivos.
    """
    ids = admin.base_conocimiento()
    textos = admin._textos()

    def nombre(identificador):
        return textos.get(identificador) or str(identificador).replace("_", " ")

    def nombres(lista):
        return ", ".join(nombre(i) for i in lista) or "—"

    enfermedades = {f[0]: f[1] for f in admin._filas("enfermedad", 2)}
    cardinales = _agrupar(admin._filas("sintoma_cardinal", 2))
    relacionadas = _agrupar(admin._filas("evidencia_relacionada", 2))
    criterios = {f[0]: f for f in admin._filas("criterio_minimo", 3)}
    riesgos = _agrupar(admin._filas("factor_riesgo", 2))
    evoluciones = {f[0]: f for f in admin._filas("evolucion", 3)}
    exclusiones = _agrupar(admin._filas("exclusion", 3))
    complicaciones = _agrupar(admin._filas("complicacion", 2))
    candidatas = _agrupar(admin._filas("candidata", 2), 1)
    indicadas = _agrupar(admin._filas("indicacion", 2), 1)
    med_nombres = {f[0]: f[1] for f in admin._filas("medicamento", 4)}

    casos_filas = {f[0]: f for f in admin._filas("caso", 4)}
    pacientes = {f[0]: f for f in admin._filas("paciente", 6)}
    ev_por_caso = _agrupar(admin._filas("evidencia", 4))
    ant_por_caso = _agrupar(admin._filas("antecedente", 3))
    decl_por_caso = _agrupar(admin._filas("declaracion", 5))
    cand_por_caso = _agrupar(admin._filas("candidata", 2))
    ev_en_casos = _agrupar(admin._filas("evidencia", 4), 1)
    ant_en_casos = _agrupar(admin._filas("antecedente", 3), 1)

    detalle = {tipo: [] for tipo in TIPOS_BASE}

    for caso_id in ids["casos"]:
        _, titulo, motivo, dificultad = casos_filas.get(caso_id, (caso_id, caso_id, "", ""))
        paciente = pacientes.get(caso_id)
        detalle["casos"].append({
            "id": caso_id, "nombre": titulo, "resumen": motivo,
            "etiquetas": [dificultad] if dificultad else [],
            "datos": [
                ["Paciente", f"{paciente[1]}, {paciente[2]} años, {paciente[3]} kg" if paciente else "Sin registrar"],
                ["Candidatas", nombres([f[1] for f in cand_por_caso.get(caso_id, [])])],
                ["Evidencias", str(len(ev_por_caso.get(caso_id, [])))],
                ["Antecedentes", str(len(ant_por_caso.get(caso_id, [])))],
                ["Declaraciones", str(len(decl_por_caso.get(caso_id, [])))],
            ],
        })

    for enf_id in ids["enfermedades"]:
        criterio = criterios.get(enf_id)
        evolucion = evoluciones.get(enf_id)
        datos = [
            ["Síntomas cardinales", nombres([f[1] for f in cardinales.get(enf_id, [])])],
            ["Criterio mínimo", f"{criterio[2]} de {len(criterio[1])} evidencias" if criterio else "—"],
            ["Evolución típica", f"{evolucion[1]} a {evolucion[2]} días" if evolucion else "—"],
            ["Factores de riesgo", nombres([f[1] for f in riesgos.get(enf_id, [])])],
            ["Se descarta con", ", ".join(
                f"{nombre(f[1])} ({f[2]})" for f in exclusiones.get(enf_id, [])) or "—"],
            ["Complicaciones", nombres([f[1] for f in complicaciones.get(enf_id, [])])],
            ["Medicamentos indicados", ", ".join(
                med_nombres.get(f[0], f[0]) for f in indicadas.get(enf_id, [])) or "Ninguno (se refiere al médico)"],
        ]
        en_casos = [casos_filas[f[0]][1] for f in candidatas.get(enf_id, []) if f[0] in casos_filas]
        detalle["enfermedades"].append({
            "id": enf_id, "nombre": enfermedades.get(enf_id, nombre(enf_id)),
            "resumen": f"{len(relacionadas.get(enf_id, []))} evidencias relacionadas",
            "etiquetas": [f"Candidata en {len(en_casos)} caso(s)"] if en_casos else ["Sin caso"],
            "datos": datos,
        })

    meds = {f[0]: f for f in admin._filas("medicamento", 4)}
    contra = _agrupar(admin._filas("contraindicacion", 2))
    inter = _agrupar(admin._filas("interaccion", 2))
    indic_med = _agrupar(admin._filas("indicacion", 2))
    edades = {f[0]: f[1] for f in admin._filas("edad_minima", 2)}
    dosis = {f[0]: f[1] for f in admin._filas("dosis_referencia", 2)}
    for med_id in ids["medicamentos"]:
        _, nom, principio, familia = meds.get(med_id, (med_id, med_id, "", ""))
        detalle["medicamentos"].append({
            "id": med_id, "nombre": nom, "resumen": f"Principio activo: {nombre(principio)}",
            "etiquetas": [str(familia).replace("_", " ")] if familia else [],
            "datos": [
                ["Indicado para", nombres([f[1] for f in indic_med.get(med_id, [])])],
                ["Contraindicado en", nombres([f[1] for f in contra.get(med_id, [])])],
                ["Interacciones", nombres([f[1] for f in inter.get(med_id, [])])],
                ["Edad mínima", f"{edades[med_id]} años" if med_id in edades else "—"],
                ["Dosis de referencia", dosis.get(med_id, "—")],
            ],
        })

    ev_ids_tipo = {f[1]: f[2] for filas in ev_por_caso.values() for f in filas}
    for ev_id in ids["evidencias"]:
        usos = ev_en_casos.get(ev_id, [])
        detalle["evidencias"].append({
            "id": ev_id, "nombre": nombre(ev_id),
            "resumen": "Usada en " + (", ".join(casos_filas[f[0]][1] for f in usos if f[0] in casos_filas) or "ningún caso"),
            "etiquetas": [ev_ids_tipo[ev_id]] if ev_id in ev_ids_tipo else [],
            "datos": [["Aparece en", f"{len(usos)} caso(s)"]],
        })

    for ant_id in ids["antecedentes"]:
        usos = ant_en_casos.get(ant_id, [])
        detalle["antecedentes"].append({
            "id": ant_id, "nombre": nombre(ant_id),
            "resumen": "Usado en " + (", ".join(casos_filas[f[0]][1] for f in usos if f[0] in casos_filas) or "ningún caso"),
            "etiquetas": sorted({f[2] for f in usos}),
            "datos": [["Aparece en", f"{len(usos)} caso(s)"]],
        })

    descripciones = {f[0]: f[1] for f in admin._filas("regla", 2)}
    for regla_id in ids["reglas"]:
        detalle["reglas"].append({
            "id": regla_id, "nombre": descripciones.get(regla_id, regla_id),
            "resumen": "", "etiquetas": [], "datos": [],
        })

    for alarma_id in ids["alarmas"]:
        detalle["alarmas"].append({
            "id": alarma_id, "nombre": nombre(alarma_id),
            "resumen": "Si está presente, el sistema recomienda referir al paciente a un médico.",
            "etiquetas": ["alarma"], "datos": [],
        })

    return detalle
