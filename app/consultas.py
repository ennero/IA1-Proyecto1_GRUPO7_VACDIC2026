"""
Almacén en memoria de las consultas y la bitácora del módulo de consulta.

Es el respaldo cuando no hay base de datos . El estado en memoria se reinicia al recrear el proceso.
"""

import threading
from datetime import datetime, timezone


def _ahora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class RepositorioConsultas:
    def __init__(self):
        self._lock = threading.Lock()
        self._consultas = {}
        self._bitacora = []
        self._siguiente_id = 1

    def _nueva(self, caso_id):
        """Crea el registro de una consulta (requiere tener el lock tomado)."""
        consulta_id = self._siguiente_id
        self._siguiente_id += 1
        self._consultas[consulta_id] = {
            "consulta_id": consulta_id,
            "caso_id": caso_id,
            "estado": "iniciada",
            "diagnostico_usuario": None,
            "iniciada_en": _ahora(),
            "completada_en": None,
        }
        return consulta_id

    def crear(self, caso_id):
        """Inicia una consulta sobre un caso y devuelve su identificador."""
        with self._lock:
            return self._nueva(caso_id)

    def crear_si_no_existe(self, caso_id):
        """Devuelve (consulta_id, creada) de forma atómica: una consulta por caso.

        Si el caso ya tiene una consulta, retoma la existente (creada=False); si
        no, crea una nueva (creada=True). Búsqueda y creación bajo un mismo lock
        para que dos solicitudes simultáneas no dupliquen la consulta.
        """
        with self._lock:
            for consulta in self._consultas.values():
                if consulta["caso_id"] == caso_id:
                    return consulta["consulta_id"], False
            return self._nueva(caso_id), True

    def obtener(self, consulta_id):
        with self._lock:
            consulta = self._consultas.get(consulta_id)
            return dict(consulta) if consulta else None

    def listar(self):
        with self._lock:
            return [dict(consulta) for consulta in self._consultas.values()]

    def por_caso(self, caso_id):
        """Consulta más reciente de un caso (para retomarla en vez de duplicar)."""
        with self._lock:
            encontrada = None
            for consulta in self._consultas.values():
                if consulta["caso_id"] == caso_id:
                    encontrada = consulta
            return dict(encontrada) if encontrada else None

    def marcar_completada(self, consulta_id, diagnostico_usuario):
        """Marca la consulta como completada al emitir el diagnóstico (T3.4)."""
        with self._lock:
            consulta = self._consultas.get(consulta_id)
            if consulta is None:
                return None
            consulta["estado"] = "completada"
            consulta["diagnostico_usuario"] = diagnostico_usuario
            consulta["completada_en"] = _ahora()
            return dict(consulta)

    # --- Bitácora (T3.5) ---------------------------------------------------

    def registrar(self, consulta_id, accion, detalle=None):
        """Añade una entrada a la bitácora de la consulta (fecha, acción, detalle)."""
        with self._lock:
            if consulta_id not in self._consultas:
                return
            self._bitacora.append(
                {
                    "consulta_id": consulta_id,
                    "fecha_hora": _ahora(),
                    "accion": accion,
                    "detalle": detalle,
                }
            )

    def bitacora(self, consulta_id):
        """Entradas de la bitácora de una consulta, en orden cronológico."""
        with self._lock:
            return [
                dict(entrada)
                for entrada in self._bitacora
                if entrada["consulta_id"] == consulta_id
            ]
