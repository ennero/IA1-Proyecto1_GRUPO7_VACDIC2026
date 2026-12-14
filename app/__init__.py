"""
Sirve la API y la interfaz desde un solo servicio y mantiene un único punto de
acceso a Prolog (PySwip), reutilizable por el módulo de consulta  y el
módulo administrativo.
"""

import mimetypes

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException
from werkzeug.middleware.proxy_fix import ProxyFix

from .admin import Admin, crear_almacen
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
    # La imagen Python slim no incluye el catálogo MIME del sistema.
    mimetypes.add_type("image/webp", ".webp")
    mimetypes.add_type("font/woff2", ".woff2")
    app = Flask(__name__)
    # Detrás del router de Heroku: toma el esquema y la IP reales.
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    # Servicio único de Prolog. Se crea una sola vez por proceso; las consultas
    # se serializan dentro del propio servicio (PySwip es de un solo hilo).
    app.extensions["prolog"] = PrologService(app.config["PROLOG_MAIN"])

    # Si PostgreSQL está configurado, el arranque requiere esa conexión.
    app.extensions["consultas"] = _crear_repositorio(app.config.get("DATABASE_URL"))

    # Módulo administrativo: edita los hechos de Prolog y los guarda para que
    # sobrevivan a un reinicio (PostgreSQL, o un archivo en data/ sin base).
    admin = Admin(
        app.extensions["prolog"],
        crear_almacen(app.config.get("DATABASE_URL"), app.config["ADMIN_STORE_PATH"]),
        app.extensions["consultas"],
        ruta_exportacion=app.config["PROLOG_EXPORT_DIR"],
    )
    admin.restaurar()
    app.jinja_env.globals["archivo_portada"] = admin.archivo_portada
    app.extensions["admin"] = admin

    from .blueprints.admin import bp as admin_bp
    from .blueprints.core import bp as core_bp
    from .blueprints.consulta import bp as consulta_bp

    app.register_blueprint(core_bp)
    app.register_blueprint(consulta_bp)
    app.register_blueprint(admin_bp)

    _registrar_manejadores(app)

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


_MENSAJES_HTTP = {
    404: "El recurso no existe.",
    405: "Método no permitido para este recurso.",
    413: "La solicitud es demasiado grande.",
}


def _registrar_manejadores(app):
    """Errores de la API siempre en JSON y cabeceras de seguridad comunes."""

    @app.errorhandler(HTTPException)
    def _http(exc):
        if request.path.startswith("/api/"):
            mensaje = _MENSAJES_HTTP.get(exc.code, exc.description)
            return jsonify({"ok": False, "error": mensaje}), exc.code
        return exc

    @app.errorhandler(Exception)
    def _inesperado(exc):
        app.logger.exception("Error no controlado en %s", request.path)
        if request.path.startswith("/api/"):
            return jsonify({"ok": False, "error": "Error interno del servidor."}), 500
        return "Error interno del servidor.", 500

    @app.after_request
    def _cabeceras(respuesta):
        respuesta.headers.setdefault("X-Content-Type-Options", "nosniff")
        respuesta.headers.setdefault("X-Frame-Options", "DENY")
        respuesta.headers.setdefault("Referrer-Policy", "same-origin")
        if request.path.startswith(("/admin", "/api/admin")):
            respuesta.headers["Cache-Control"] = "no-store"
        return respuesta
