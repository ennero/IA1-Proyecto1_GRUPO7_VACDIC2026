"""
Módulo de consulta 

Pantalla de inicio (T3.2) y parte de investigación (T3.3): seleccionar caso,
motivo y datos del paciente, candidatas, interrogar, antecedentes, examen,
pruebas y línea temporal, con descubrimiento progresivo. Toda la información
proviene de Prolog; aquí solo se leen hechos y se renderiza la interfaz.
"""

from flask import Blueprint, abort, current_app, render_template, request

from .. import investigacion
from ..casos import ids_de_casos, listar_casos
from ..responses import error, ok

bp = Blueprint("consulta", __name__)


def _prolog():
    return current_app.extensions["prolog"]


def _consultas():
    return current_app.extensions["consultas"]


def _caso_de(consulta_id):
    """Devuelve el caso_id de una consulta, o None si la consulta no existe."""
    consulta = _consultas().obtener(consulta_id)
    return consulta["caso_id"] if consulta else None


# --- Rutas web -------------------------------------------------------------

@bp.get("/")
def inicio():
    """Pantalla de inicio: casos disponibles, estado de consultas y accesos."""
    prolog = _prolog()
    casos = listar_casos(prolog) if prolog.ready else []
    consultas = _consultas().listar()
    nombres = {caso["caso_id"]: caso["nombre"] for caso in casos}
    # Estado por caso (una consulta por caso): caso_id -> estado.
    estados = {c["caso_id"]: c["estado"] for c in consultas}
    return render_template(
        "inicio.html",
        casos=casos,
        consultas=consultas,
        nombres=nombres,
        estados=estados,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


@bp.get("/consulta/<int:consulta_id>")
def modulo_consulta(consulta_id):
    """Módulo de consulta: investigación progresiva del caso (T3.3)."""
    consulta = _consultas().obtener(consulta_id)
    if consulta is None:
        abort(404)
    prolog = _prolog()
    titulo, motivo = None, None
    if prolog.ready:
        for caso in listar_casos(prolog):
            if caso["caso_id"] == consulta["caso_id"]:
                titulo, motivo = caso["nombre"], caso["motivo"]
                break
    return render_template(
        "consulta.html",
        consulta=consulta,
        titulo=titulo,
        motivo=motivo,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


# --- API: inicio (contrato 4.5) --------------------------------------------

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
    # El estado es por caso: si ya hay una consulta de este caso, se retoma en
    # vez de crear otra (enunciado: "estado de los casos iniciados o completados").
    existente = _consultas().por_caso(caso_id)
    if existente is not None:
        return ok({"consulta_id": existente["consulta_id"]})
    consulta_id = _consultas().crear(caso_id)
    return ok({"consulta_id": consulta_id}, 201)


@bp.get("/api/consultas")
def api_listar_consultas():
    return ok(_consultas().listar())


# --- API: investigación de una consulta (contrato 4.5) ---------------------

@bp.get("/api/consultas/<int:consulta_id>")
def api_consulta(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.datos_paciente(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/candidatas")
def api_candidatas(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.candidatas(_prolog(), caso_id))


@bp.post("/api/consultas/<int:consulta_id>/interrogar")
def api_interrogar(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    datos = request.get_json(silent=True) or {}
    emisor = datos.get("emisor")
    resultado = investigacion.declaraciones(_prolog(), caso_id, emisor)
    if resultado is None:
        return error("El emisor debe ser 'paciente' o 'familiar'.")
    return ok(resultado)


@bp.get("/api/consultas/<int:consulta_id>/antecedentes")
def api_antecedentes(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.antecedentes(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/examen")
def api_examen(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.examen(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/pruebas")
def api_pruebas(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.pruebas(_prolog(), caso_id))


@bp.post("/api/consultas/<int:consulta_id>/pruebas")
def api_solicitar_prueba(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    datos = request.get_json(silent=True) or {}
    prueba_id = datos.get("prueba_id")
    if not prueba_id:
        return error("Falta el identificador de la prueba (prueba_id).")
    resultado = investigacion.resultado_prueba(_prolog(), caso_id, prueba_id)
    if resultado is None:
        return error(f"La prueba '{prueba_id}' no está disponible en este caso.", 404)
    return ok(resultado)


@bp.get("/api/consultas/<int:consulta_id>/linea-temporal")
def api_linea_temporal(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    return ok(investigacion.linea_temporal(_prolog(), caso_id))
