"""Ruta base de infraestructura: chequeo de salud del servicio."""

from flask import Blueprint, jsonify

bp = Blueprint("core", __name__)


@bp.get("/health")
def health():
    """Salud del servicio (CI, HEALTHCHECK de Docker y despliegue).
    """
    return jsonify({"status": "ok"})
