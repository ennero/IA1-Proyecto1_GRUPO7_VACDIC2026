"""
Expone la fábrica ``create_app`` que usa el contenedor (``WSGI_APP=app:create_app()``).
Sirve la API y la interfaz desde un solo servicio y mantiene un único punto de
acceso a Prolog (PySwip), reutilizable por el módulo de consulta  y el
módulo administrativo.
"""

from flask import Flask

from .config import Config
from .prolog_service import PrologService


def create_app(config_override=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    # Servicio único de Prolog. Se crea una sola vez por proceso; las consultas
    # se serializan dentro del propio servicio (PySwip es de un solo hilo).
    app.extensions["prolog"] = PrologService(app.config["PROLOG_MAIN"])

    from .blueprints.core import bp as core_bp
    app.register_blueprint(core_bp)

    return app
