"""
Sirve la API y la interfaz desde un solo servicio y mantiene un único punto de
acceso a Prolog (PySwip), reutilizable por el módulo de consulta  y el
módulo administrativo.
"""

import logging

from flask import Flask

from .config import Config
from .consultas import RepositorioConsultas
from .prolog_service import PrologService


def _crear_repositorio(database_url):
    """Repositorio de consultas: PostgreSQL si hay DATABASE_URL, si no en memoria."""
    if database_url:
        try:
            from .persistencia import RepositorioConsultasPostgres

            return RepositorioConsultasPostgres(database_url)
        except Exception as exc:  # BD no disponible: se degrada a memoria
            logging.getLogger(__name__).warning(
                "No se pudo usar PostgreSQL (%s); se usa el almacén en memoria.", exc
            )
    return RepositorioConsultas()


def create_app(config_override=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    # Servicio único de Prolog. Se crea una sola vez por proceso; las consultas
    # se serializan dentro del propio servicio (PySwip es de un solo hilo).
    app.extensions["prolog"] = PrologService(app.config["PROLOG_MAIN"])

    # Almacén de consultas y bitácora (I3). Con DATABASE_URL persiste en
    # PostgreSQL (T3.5); si no hay base de datos o no se puede conectar, usa el
    # respaldo en memoria. Ambos comparten la misma interfaz.
    app.extensions["consultas"] = _crear_repositorio(app.config.get("DATABASE_URL"))

    from .blueprints.core import bp as core_bp
    from .blueprints.consulta import bp as consulta_bp

    app.register_blueprint(core_bp)
    app.register_blueprint(consulta_bp)

    return app
