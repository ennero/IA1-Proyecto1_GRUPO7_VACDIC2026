"""
Módulo de consulta 

"""

from flask import Blueprint, abort, current_app, render_template, request

from ..casos import ids_de_casos, listar_casos
from ..responses import error, ok

bp = Blueprint("consulta", __name__)


def _prolog():
    return current_app.extensions["prolog"]


def _consultas():
    return current_app.extensions["consultas"]


# --- Rutas web -------------------------------------------------------------

@bp.get("/")
def inicio():
    """Pantalla de inicio: casos disponibles, estado de consultas y accesos."""
    prolog = _prolog()
    casos = listar_casos(prolog) if prolog.ready else []
    consultas = _consultas().listar()
    nombres = {caso["caso_id"]: caso["nombre"] for caso in casos}
    return render_template(
        "inicio.html",
        casos=casos,
        consultas=consultas,
        nombres=nombres,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


@bp.get("/consulta/<int:consulta_id>")
def modulo_consulta(consulta_id):
    """Marcador del módulo de consulta; la investigación se construye en T3.3."""
    consulta = _consultas().obtener(consulta_id)
    if consulta is None:
        abort(404)
    prolog = _prolog()
    nombre = None
    if prolog.ready:
        for caso in listar_casos(prolog):
            if caso["caso_id"] == consulta["caso_id"]:
                nombre = caso["nombre"]
                break
    return render_template(
        "consulta.html",
        consulta=consulta,
        nombre=nombre,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


# --- API del módulo de consulta (contrato sección 4.5) ---------------------

@bp.get("/api/casos")
def api_casos():
    prolog = _prolog()
    if not prolog.ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(listar_casos(prolog))


@bp.post("/api/consultas")
def api_crear_consulta():
    prolog = _prolog()
    if not prolog.ready:
        return error("La base de conocimiento no está disponible.", 503)
    datos = request.get_json(silent=True) or {}
    caso_id = datos.get("caso_id")
    if not caso_id:
        return error("Falta el identificador del caso (caso_id).")
    if caso_id not in ids_de_casos(prolog):
        return error(f"El caso '{caso_id}' no existe.", 404)
    consulta_id = _consultas().crear(caso_id)
    return ok({"consulta_id": consulta_id}, 201)


@bp.get("/api/consultas")
def api_listar_consultas():
    return ok(_consultas().listar())
