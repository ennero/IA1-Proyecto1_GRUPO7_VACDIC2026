"""
Sirve la API y la interfaz desde un solo servicio y mantiene un único punto de
acceso a Prolog (PySwip), reutilizable por el módulo de consulta  y el
módulo administrativo.
"""

from flask import Flask

from .config import Config
from .consultas import RepositorioConsultas
from .prolog_service import PrologService


def create_app(config_override=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    # Servicio único de Prolog. Se crea una sola vez por proceso; las consultas
    # se serializan dentro del propio servicio (PySwip es de un solo hilo).
    app.extensions["prolog"] = PrologService(app.config["PROLOG_MAIN"])

    # Almacén de consultas del módulo de consulta (I3). En memoria por ahora;
    # T3.5 lo sustituye por persistencia durable sin cambiar su interfaz.
    app.extensions["consultas"] = RepositorioConsultas()

    from .blueprints.core import bp as core_bp
    from .blueprints.consulta import bp as consulta_bp

    app.register_blueprint(core_bp)
    app.register_blueprint(consulta_bp)

    return app
