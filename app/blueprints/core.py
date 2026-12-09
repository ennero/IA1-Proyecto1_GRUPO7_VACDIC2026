"""Rutas base: chequeo de salud y marcador de la pantalla de inicio."""

from flask import Blueprint, current_app, jsonify, render_template

bp = Blueprint("core", __name__)


@bp.get("/health")
def health():
    """Salud del servicio (CI, HEALTHCHECK de Docker y despliegue).

    Responde sin tocar Prolog, para que el contenedor se marque sano aunque la
    base de conocimiento todavía no esté cargada.
    """
    return jsonify({"status": "ok"})


@bp.get("/")
def inicio():
    """Marcador de posición de la pantalla de inicio """
    prolog = current_app.extensions["prolog"]
    return render_template(
        "base.html",
        contenido="Esqueleto en funcionamiento. La pantalla de inicio llega en T3.2.",
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )
