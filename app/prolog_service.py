"""
Servicio de consulta Prolog (PySwip) para la aplicación Flask.
"""

import os
import threading


class PrologService:
    def __init__(self, main_file):
        self.main_file = main_file
        self._lock = threading.Lock()
        self._prolog = None
        self.ready = False
        self.error = None
        self._iniciar()

    def _iniciar(self):
        try:
            from pyswip import Prolog
        except Exception as exc:  # PySwip o libswipl no disponibles
            self.error = f"PySwip no disponible: {exc}"
            return

        self._prolog = Prolog()

        if not os.path.exists(self.main_file):
            self.error = f"Aún no existe {self.main_file}."
            return

        try:
            with self._lock:
                self._prolog.consult(self.main_file.replace("\\", "/"))
            self.ready = True
            self.error = None
        except Exception as exc:
            self.error = f"No se pudo cargar {self.main_file}: {exc}"

    def consultar(self, objetivo, maxresultados=-1):
        """Ejecuta una consulta Prolog y devuelve una lista de diccionarios.

        Serializa el acceso (un solo hilo sobre Prolog) y normaliza los valores a
        tipos simples de Python (texto, números, listas) para que la respuesta
        JSON sea directa.
        """
        if self._prolog is None:
            raise RuntimeError(self.error or "Prolog no está disponible.")
        with self._lock:
            filas = list(self._prolog.query(objetivo, maxresult=maxresultados))
        return [
            {clave: _normalizar(valor) for clave, valor in fila.items()}
            for fila in filas
        ]


def _normalizar(valor):
    if isinstance(valor, bytes):
        return valor.decode("utf-8", "replace")
    if isinstance(valor, list):
        return [_normalizar(elemento) for elemento in valor]
    return valor
