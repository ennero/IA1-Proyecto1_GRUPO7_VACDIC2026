"""
Módulo de consulta

Pantalla de inicio, investigación progresiva  y análisis:
seleccionar caso, investigar (paciente, candidatas, interrogatorio, antecedentes,
examen, pruebas, línea temporal) y analizar (probabilidades, criterios,
exclusiones, contradicciones, pista, tratamiento, explicación), emitir el diagnóstico final y ver el informe.
"""


#  aquí solo se leen los resultados razonados y se renderiza la interfaz.

from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for
from ..tablero import reconstruir

from .. import analisis, investigacion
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


def _consulta_lista(consulta_id):
    """(caso_id, None) si la consulta existe y Prolog está listo; (None, error) si no."""
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return None, error("La consulta no existe.", 404)
    if not _prolog().ready:
        return None, error("La base de conocimiento no está disponible.", 503)
    return caso_id, None


def _registrar(consulta_id, accion, detalle=None):
    """Anota una acción del usuario en la bitácora de la consulta (T3.5)."""
    _consultas().registrar(consulta_id, accion, detalle)


# --- Rutas web -------------------------------------------------------------

@bp.get("/")
def inicio():
    """Pantalla de inicio: casos disponibles, estado de consultas y accesos."""
    prolog = _prolog()
    casos = listar_casos(prolog) if prolog.ready else []
    consultas = _consultas().listar()
    # Estado por caso (una consulta por caso): caso_id -> estado.
    estados = {c["caso_id"]: c["estado"] for c in consultas}
    return render_template(
        "inicio.html",
        casos=casos,
        consultas=consultas,
        estados=estados,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


@bp.get("/mis-consultas")
def mis_consultas():
    """Módulo aparte: estado de los casos iniciados o completados."""
    prolog = _prolog()
    casos = listar_casos(prolog) if prolog.ready else []
    expedientes = {caso["caso_id"]: caso for caso in casos}
    return render_template(
        "mis_consultas.html",
        consultas=_consultas().listar(),
        expedientes=expedientes,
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
        tablero=reconstruir(prolog, consulta, _consultas().bitacora(consulta_id)) if prolog.ready else {},
        consulta=consulta,
        titulo=titulo,
        motivo=motivo,
        prolog_ok=prolog.ready,
        prolog_error=prolog.error,
    )


def _informe_disponible(consulta):
    return consulta["estado"] == "completada" and bool(consulta["diagnostico_usuario"])


@bp.get("/consulta/<int:consulta_id>/informe")
def pagina_informe(consulta_id):
    """Informe final del caso: página dedicada e imprimible 

    Solo presenta lo que el motor de Prolog ya razonó (diagnóstico, tratamiento,
    medicamentos descartados y reglas activadas); no decide nada en Python.
    """
    consulta = _consultas().obtener(consulta_id)
    if consulta is None:
        abort(404)
    if not _informe_disponible(consulta):
        return redirect(url_for("consulta.modulo_consulta", consulta_id=consulta_id))
    prolog = _prolog()
    informe = None
    titulo = None
    if prolog.ready:
        informe = analisis.informe(
            prolog, consulta["caso_id"], consulta["diagnostico_usuario"]
        )
        titulo = informe["paciente"]["titulo"]
        _registrar(consulta_id, "informe")
    return render_template(
        "informe.html",
        consulta=consulta,
        informe=informe,
        titulo=titulo,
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
    # La búsqueda y la creación son atómicas (un solo lock) para que dos
    # solicitudes simultáneas del mismo caso no generen consultas duplicadas.
    consulta_id, creada = _consultas().crear_si_no_existe(caso_id)
    return ok({"consulta_id": consulta_id}, 201 if creada else 200)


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
    _registrar(consulta_id, "paciente")
    return ok(investigacion.datos_paciente(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/candidatas")
def api_candidatas(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "candidatas")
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
    _registrar(consulta_id, "interrogar", emisor)
    return ok(resultado)


@bp.get("/api/consultas/<int:consulta_id>/antecedentes")
def api_antecedentes(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "antecedentes")
    return ok(investigacion.antecedentes(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/examen")
def api_examen(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "examen")
    return ok(investigacion.examen(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/pruebas")
def api_pruebas(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "pruebas")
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
    if not isinstance(prueba_id, str) or not prueba_id:
        return error("Falta el identificador de la prueba (prueba_id).")
    resultado = investigacion.resultado_prueba(_prolog(), caso_id, prueba_id)
    if resultado is None:
        return error(f"La prueba '{prueba_id}' no está disponible en este caso.", 404)
    _registrar(consulta_id, "solicitar_prueba", prueba_id)
    return ok(resultado)


@bp.get("/api/consultas/<int:consulta_id>/linea-temporal")
def api_linea_temporal(consulta_id):
    caso_id = _caso_de(consulta_id)
    if caso_id is None:
        return error("La consulta no existe.", 404)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "linea_temporal")
    return ok(investigacion.linea_temporal(_prolog(), caso_id))


# --- API: análisis de una consulta  --------------------

@bp.get("/api/consultas/<int:consulta_id>/criterios")
def api_criterios(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "criterios")
    return ok(analisis.criterios(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/exclusiones")
def api_exclusiones(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "exclusiones")
    return ok(analisis.exclusiones(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/contradicciones")
def api_contradicciones(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "contradicciones")
    return ok(analisis.contradicciones(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/probabilidades")
def api_probabilidades(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "probabilidades")
    return ok(analisis.probabilidades(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/pista")
def api_pista(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "pista")
    return ok({"pista": analisis.pista(_prolog(), caso_id)})


@bp.get("/api/consultas/<int:consulta_id>/tratamiento")
def api_tratamiento(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "tratamiento")
    return ok(analisis.tratamiento(_prolog(), caso_id))


@bp.get("/api/consultas/<int:consulta_id>/explicacion")
def api_explicacion(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    _registrar(consulta_id, "explicacion")
    return ok(analisis.explicacion(_prolog(), caso_id))


@bp.post("/api/consultas/<int:consulta_id>/diagnostico")
def api_diagnostico(consulta_id):
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    datos = request.get_json(silent=True) or {}
    enfermedad = datos.get("enfermedad")
    if not isinstance(enfermedad, str) or not enfermedad:
        return error("Falta el diagnóstico (enfermedad).")
    if enfermedad not in analisis.candidatas_ids(_prolog(), caso_id):
        return error(f"'{enfermedad}' no es una enfermedad candidata del caso.", 404)
    _consultas().marcar_completada(consulta_id, enfermedad)
    _registrar(consulta_id, "diagnostico", enfermedad)
    return ok(analisis.veredicto(_prolog(), caso_id, enfermedad))


@bp.get("/api/consultas/<int:consulta_id>/informe")
def api_informe(consulta_id):
    consulta = _consultas().obtener(consulta_id)
    if consulta is None:
        return error("La consulta no existe.", 404)
    if not _informe_disponible(consulta):
        return error("Emite un diagnóstico antes de abrir el informe.", 409)
    if not _prolog().ready:
        return error("La base de conocimiento no está disponible.", 503)
    _registrar(consulta_id, "informe")
    return ok(
        analisis.informe(_prolog(), consulta["caso_id"], consulta["diagnostico_usuario"])
    )


@bp.get("/api/consultas/<int:consulta_id>/bitacora")
def api_bitacora(consulta_id):
    """Bitácora de la consulta: cada acción registrada con fecha y detalle (T3.5)."""
    if _consultas().obtener(consulta_id) is None:
        return error("La consulta no existe.", 404)
    return ok(_consultas().bitacora(consulta_id))


@bp.get("/api/consultas/<int:consulta_id>/cartas/<accion>")
def api_carta_final(consulta_id, accion):
    """Distingue abrir la selección de diagnóstico de emitir el veredicto."""
    caso_id, fallo = _consulta_lista(consulta_id)
    if fallo:
        return fallo
    if accion == "diagnostico":
        candidatas = investigacion.candidatas(_prolog(), caso_id)
        _registrar(consulta_id, "abrir_diagnostico")
        return ok(candidatas)
    if accion == "bitacora":
        _registrar(consulta_id, "bitacora")
        return ok(_consultas().bitacora(consulta_id))
    return error("Carta desconocida.", 404)
