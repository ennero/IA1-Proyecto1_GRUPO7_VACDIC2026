"""
Almacén de las consultas del módulo de consulta 

"""

import threading
from datetime import datetime, timezone


def _ahora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class RepositorioConsultas:
    def __init__(self):
        self._lock = threading.Lock()
        self._consultas = {}
        self._siguiente_id = 1

    def crear(self, caso_id):
        """Inicia una consulta sobre un caso y devuelve su identificador."""
        with self._lock:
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
        """Marca la consulta como completada (lo usará T3.4 al emitir diagnóstico)."""
        with self._lock:
            consulta = self._consultas.get(consulta_id)
            if consulta is None:
                return None
            consulta["estado"] = "completada"
            consulta["diagnostico_usuario"] = diagnostico_usuario
            consulta["completada_en"] = _ahora()
            return dict(consulta)
