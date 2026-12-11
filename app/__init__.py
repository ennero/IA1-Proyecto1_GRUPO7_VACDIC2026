"""
Sirve la API y la interfaz desde un solo servicio y mantiene un único punto de
acceso a Prolog (PySwip), reutilizable por el módulo de consulta  y el
módulo administrativo.
"""

from flask import Flask

from .config import Config
from .consultas import RepositorioConsultas
from .prolog_service import PrologService


def _crear_repositorio(database_url):
    """Usa memoria solo cuando el entorno no configura PostgreSQL."""
    if not database_url:
        return RepositorioConsultas()

    from .persistencia import RepositorioConsultasPostgres

    return RepositorioConsultasPostgres(database_url)


def create_app(config_override=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    # Servicio único de Prolog. Se crea una sola vez por proceso; las consultas
    # se serializan dentro del propio servicio (PySwip es de un solo hilo).
    app.extensions["prolog"] = PrologService(app.config["PROLOG_MAIN"])

    # Si PostgreSQL está configurado, el arranque requiere esa conexión.
    app.extensions["consultas"] = _crear_repositorio(app.config.get("DATABASE_URL"))

    from .blueprints.core import bp as core_bp
    from .blueprints.consulta import bp as consulta_bp

    app.register_blueprint(core_bp)
    app.register_blueprint(consulta_bp)

    @app.context_processor
    def enlaces_disponibles():
        """Muestra la entrada administrativa cuando existe una ruta web."""
        return {
            "administracion_disponible": any(
                regla.rule.rstrip("/") == "/admin" and "GET" in regla.methods
                for regla in app.url_map.iter_rules()
            )
        }

    return app
