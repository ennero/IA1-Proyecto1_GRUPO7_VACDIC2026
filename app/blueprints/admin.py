"""
Módulo administrativo (T1.6): endpoints ``/api/admin/*`` y pantallas ``/admin/*``.

Acceso con una pantalla de inicio de sesión (``/admin/login``) y una sesión
firmada en una cookie ``HttpOnly``. Las credenciales salen de ``ADMIN_USER`` y
``ADMIN_PASSWORD``. Para scripts también se acepta HTTP Basic (sin desafío, de
modo que el navegador nunca muestre su diálogo). Sin contraseña, o en
producción con la clave de sesión por defecto, el módulo queda deshabilitado.
"""

import hmac
import threading
import time
from urllib.parse import urlparse

from flask import (
    Blueprint, current_app, redirect, render_template, request, session,
    url_for,
)

from ..portadas import ORIGINALES, PORTADAS, archivo
from ..admin import (
    DIFICULTADES, EMBARAZOS, EMISORES, ESTADOS_EVIDENCIA, SEXOS, TIPOS_ANTECEDENTE,
    TIPOS_EVIDENCIA, VALORES_DECLARACION, ErrorAdmin,
)
from ..config import CLAVE_DE_DESARROLLO, EN_PRODUCCION
from ..responses import error, ok

bp = Blueprint("admin", __name__)

_CON_CUERPO = {"POST", "PUT", "PATCH"}
_LECTURA = {"GET", "HEAD", "OPTIONS"}
_SIN_AUTENTICACION = {"admin.login", "admin.logout"}


class LimitadorIntentos:
    """Bloquea una IP tras demasiados inicios de sesión fallidos en una ventana."""

    def __init__(self, maximo, ventana):
        self.maximo = maximo
        self.ventana = ventana
        self._fallos = {}
        self._lock = threading.Lock()

    def _vigentes(self, clave, ahora):
        marcas = [t for t in self._fallos.get(clave, []) if ahora - t < self.ventana]
        if marcas:
            self._fallos[clave] = marcas
        else:
            self._fallos.pop(clave, None)
        return marcas

    def segundos_de_espera(self, clave):
        """0 si puede intentar; si no, los segundos hasta el próximo intento."""
        with self._lock:
            ahora = time.monotonic()
            marcas = self._vigentes(clave, ahora)
            if len(marcas) < self.maximo:
                return 0
            return max(1, int(self.ventana - (ahora - marcas[0])) + 1)

    def fallo(self, clave):
        with self._lock:
            ahora = time.monotonic()
            self._vigentes(clave, ahora)
            self._fallos.setdefault(clave, []).append(ahora)
            if len(self._fallos) > 10000:  # evita crecimiento sin límite
                for otra in list(self._fallos):
                    self._vigentes(otra, ahora)

    def exito(self, clave):
        with self._lock:
            self._fallos.pop(clave, None)


def _limitador():
    app = current_app
    if "limitador_admin" not in app.extensions:
        app.extensions["limitador_admin"] = LimitadorIntentos(
            app.config["ADMIN_MAX_FALLOS"], app.config["ADMIN_VENTANA_SEGUNDOS"]
        )
    return app.extensions["limitador_admin"]


def _admin():
    return current_app.extensions["admin"]


def _es_api():
    return request.path.startswith("/api/")


def _habilitado():
    """El módulo exige contraseña y, en producción, una clave de sesión propia."""
    config = current_app.config
    if not config.get("ADMIN_PASSWORD"):
        return False
    if EN_PRODUCCION and config.get("SECRET_KEY") == CLAVE_DE_DESARROLLO:
        return False
    return True


def _motivo_deshabilitado():
    if not current_app.config.get("ADMIN_PASSWORD"):
        return "El módulo administrativo está deshabilitado: falta configurar ADMIN_PASSWORD."
    return "El módulo administrativo está deshabilitado: falta configurar SECRET_KEY."


def _coinciden(usuario, clave):
    config = current_app.config
    ok_usuario = hmac.compare_digest(
        (usuario or "").encode(), (config.get("ADMIN_USER") or "").encode()
    )
    ok_clave = hmac.compare_digest(
        (clave or "").encode(), (config.get("ADMIN_PASSWORD") or "").encode()
    )
    return ok_usuario and ok_clave


def _siguiente(valor):
    """Solo se redirige a rutas internas del módulo (evita redirecciones abiertas)."""
    if (
        isinstance(valor, str)
        and valor.startswith("/admin")
        and not valor.startswith("//")
        and "\\" not in valor
        and not urlparse(valor).netloc
    ):
        return valor
    return "/admin"


def _usuario_actual():
    """Usuario autenticado por sesión o por HTTP Basic; ``None`` si no hay."""
    if session.get("admin") is True:
        return session.get("usuario") or "admin"
    enviadas = request.authorization
    if enviadas is not None and enviadas.type == "basic":
        ip = request.remote_addr or "?"
        if _limitador().segundos_de_espera(ip):
            return None
        if _coinciden(enviadas.username, enviadas.password):
            _limitador().exito(ip)
            return enviadas.username
        _limitador().fallo(ip)
    return None


@bp.before_request
def exigir_autenticacion():
    if request.endpoint in _SIN_AUTENTICACION:
        return None
    if not _habilitado():
        if _es_api():
            return error(_motivo_deshabilitado(), 503)
        return render_template(
            "admin/admin_login.html", deshabilitado=_motivo_deshabilitado(), siguiente="/admin"
        ), 503

    usuario = _usuario_actual()
    if usuario is None:
        if _es_api():
            return error("Se requiere iniciar sesión como administrador.", 401)
        return redirect(url_for("admin.login", next=request.full_path.rstrip("?")))

    if request.method not in _LECTURA:
        # Una escritura debe venir de esta misma página, nunca de otro sitio.
        origen = request.headers.get("Origin")
        if origen and urlparse(origen).netloc != request.host:
            return error("Origen no permitido.", 403)
        if request.method in _CON_CUERPO and _es_api() and not request.is_json:
            return error("El cuerpo debe enviarse como JSON (Content-Type: application/json).", 415)
        current_app.logger.info("admin %s %s %s", usuario, request.method, request.path)
    return None


# --- Inicio y cierre de sesión -----------------------------------------------

@bp.route("/admin/login", methods=["GET", "POST"])
def login():
    siguiente = _siguiente(request.values.get("next"))
    if not _habilitado():
        return render_template(
            "admin/admin_login.html", deshabilitado=_motivo_deshabilitado(), siguiente=siguiente
        ), 503
    if session.get("admin") is True:
        return redirect(siguiente)
    if request.method == "GET":
        return render_template("admin/admin_login.html", siguiente=siguiente)

    ip = request.remote_addr or "?"
    espera = _limitador().segundos_de_espera(ip)
    if espera:
        respuesta = render_template(
            "admin/admin_login.html", siguiente=siguiente,
            mensaje=f"Demasiados intentos fallidos. Vuelve a intentarlo en {espera} s.",
        )
        return respuesta, 429, {"Retry-After": str(espera)}

    usuario = (request.form.get("usuario") or "").strip()
    if _coinciden(usuario, request.form.get("clave")):
        _limitador().exito(ip)
        session.clear()
        session["admin"] = True
        session["usuario"] = usuario
        session.permanent = True
        current_app.logger.info("admin %s inició sesión", usuario)
        return redirect(siguiente)

    _limitador().fallo(ip)
    current_app.logger.warning("Inicio de sesión administrativo fallido desde %s", ip)
    return render_template(
        "admin/admin_login.html", siguiente=siguiente, usuario=usuario,
        mensaje="Usuario o contraseña incorrectos.",
    ), 401


@bp.post("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


@bp.errorhandler(ErrorAdmin)
def _error_admin(exc):
    return error(exc.mensaje, exc.codigo)


def _cuerpo():
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        raise ErrorAdmin("Se esperaba un objeto JSON en el cuerpo de la solicitud.")
    return datos


def _identificador(clave, ruta_id):
    """El id de un elemento llega en la ruta, en el cuerpo o en ``?id=``."""
    if ruta_id:
        return ruta_id
    valor = request.args.get("id")
    if valor:
        return valor
    cuerpo = request.get_json(silent=True)
    if isinstance(cuerpo, dict) and cuerpo.get(clave):
        return cuerpo[clave]
    raise ErrorAdmin(f"Falta el identificador ('{clave}').")


# --- Pantallas ---------------------------------------------------------------

def _opciones():
    return {
        "dificultades": DIFICULTADES, "sexos": SEXOS, "embarazos": EMBARAZOS,
        "tipos_evidencia": TIPOS_EVIDENCIA, "estados": ESTADOS_EVIDENCIA,
        "tipos_antecedente": TIPOS_ANTECEDENTE, "emisores": EMISORES,
        "valores": VALORES_DECLARACION,
    }


@bp.get("/admin")
def pagina_admin():
    return render_template("admin/admin_inicio.html", seccion_activa="panel")


def _opciones_casos():
    opciones = _opciones()
    opciones["portadas"] = [
        {"id": clave, "titulo": titulo, "generica": not claves, "src": url_for("static", filename=archivo(clave))}
        for clave, (titulo, claves) in PORTADAS.items()
    ]
    opciones["originales"] = {
        clave: url_for("static", filename=archivo(clave)) for clave in ORIGINALES
    }
    return opciones


@bp.get("/admin/casos")
def pagina_casos():
    return render_template("admin/admin_casos.html", opciones=_opciones_casos(), seccion_activa="casos")


_REGISTROS = {
    "sintomas": ("Síntomas y signos", "Síntomas y signos de todos los casos."),
    "pruebas": ("Pruebas", "Pruebas diagnósticas y el resultado que verá el usuario al solicitarlas."),
    "antecedentes": ("Antecedentes", "Antecedentes y factores de riesgo de los pacientes."),
    "declaraciones": ("Declaraciones", "Cada caso requiere cinco declaraciones del paciente. Las de familiares se registran aparte."),
}


def _pagina_registro(tipo):
    titulo, descripcion = _REGISTROS[tipo]
    return render_template(
        "admin/admin_registros.html", opciones=_opciones_casos(), seccion_activa=tipo,
        tipo_registro=tipo, titulo_registro=titulo, descripcion_registro=descripcion,
    )


for _tipo in _REGISTROS:
    bp.add_url_rule(
        f"/admin/{_tipo}", f"pagina_{_tipo}", lambda _t=_tipo: _pagina_registro(_t), methods=["GET"]
    )


@bp.get("/admin/enfermedades")
def pagina_enfermedades():
    return render_template("admin/admin_enfermedades.html", seccion_activa="enfermedades")


@bp.get("/admin/medicamentos")
def pagina_medicamentos():
    return render_template("admin/admin_medicamentos.html", seccion_activa="medicamentos")


@bp.get("/admin/base-conocimiento")
def pagina_base():
    return render_template("admin/admin_base.html", seccion_activa="base")


# --- API: panel de control -------------------------------------------------------

@bp.get("/api/admin/resumen")
def api_resumen():
    return ok(_admin().resumen())


# --- API: casos ----------------------------------------------------------------

@bp.get("/api/admin/enfermedades")
def api_enfermedades():
    return ok(_admin().listar_enfermedades())


@bp.post("/api/admin/enfermedades")
def api_crear_enfermedad():
    return ok(_admin().crear_enfermedad(_cuerpo()), 201)


@bp.get("/api/admin/enfermedades/<enfermedad_id>")
def api_obtener_enfermedad(enfermedad_id):
    return ok(_admin().obtener_enfermedad(enfermedad_id))


@bp.put("/api/admin/enfermedades/<enfermedad_id>")
def api_actualizar_enfermedad(enfermedad_id):
    return ok(_admin().actualizar_enfermedad(enfermedad_id, _cuerpo()))


@bp.delete("/api/admin/enfermedades/<enfermedad_id>")
def api_eliminar_enfermedad(enfermedad_id):
    return ok(_admin().eliminar_enfermedad(enfermedad_id))


@bp.get("/api/admin/ids-conocidos")
def api_ids_conocidos():
    return ok(_admin().ids_conocidos())


@bp.get("/api/admin/portadas")
def api_sugerir_portada():
    titulo = request.args.get("titulo", "")[:120]
    return ok(_admin().sugerir_portada(titulo, request.args.get("caso_id")))


@bp.get("/api/admin/registros/<seccion>")
def api_registros(seccion):
    return ok(_admin().registros_por_caso(seccion))


@bp.get("/api/admin/casos")
def api_listar_casos():
    return ok(_admin().listar_casos())


@bp.post("/api/admin/casos")
def api_crear_caso():
    return ok(_admin().crear_caso(_cuerpo()), 201)


@bp.get("/api/admin/casos/<caso_id>")
def api_obtener_caso(caso_id):
    return ok(_admin().obtener_caso(caso_id))


@bp.put("/api/admin/casos/<caso_id>")
def api_actualizar_caso(caso_id):
    return ok(_admin().actualizar_caso(caso_id, _cuerpo()))


@bp.delete("/api/admin/casos/<caso_id>")
def api_eliminar_caso(caso_id):
    return ok(_admin().eliminar_caso(caso_id))


# --- API: secciones de un caso --------------------------------------------------

@bp.get("/api/admin/casos/<caso_id>/paciente")
def api_obtener_paciente(caso_id):
    paciente = _admin().obtener_paciente(caso_id)
    if paciente is None:
        raise ErrorAdmin("El caso todavía no tiene paciente registrado.", 404)
    return ok(paciente)


@bp.route("/api/admin/casos/<caso_id>/paciente", methods=["POST", "PUT"])
def api_guardar_paciente(caso_id):
    return ok(_admin().guardar_paciente(caso_id, _cuerpo()))


@bp.delete("/api/admin/casos/<caso_id>/paciente")
def api_eliminar_paciente(caso_id):
    raise ErrorAdmin("Un caso requiere paciente: edítalo con PUT en lugar de eliminarlo.", 409)


@bp.get("/api/admin/casos/<caso_id>/candidatas")
def api_listar_candidatas(caso_id):
    return ok(_admin().listar_candidatas(caso_id))


@bp.post("/api/admin/casos/<caso_id>/candidatas")
def api_agregar_candidata(caso_id):
    return ok(_admin().agregar_candidata(caso_id, _cuerpo()), 201)


@bp.put("/api/admin/casos/<caso_id>/candidatas")
def api_reemplazar_candidata(caso_id):
    raise ErrorAdmin("Una candidata solo se agrega (POST) o se elimina (DELETE).", 405)


@bp.delete("/api/admin/casos/<caso_id>/candidatas")
@bp.delete("/api/admin/casos/<caso_id>/candidatas/<item_id>")
def api_eliminar_candidata(caso_id, item_id=None):
    return ok(_admin().eliminar_candidata(caso_id, _identificador("enfermedad", item_id)))


def _registrar_seccion(seccion, clave, listar, agregar, actualizar, eliminar):
    """Crea las rutas GET/POST/PUT/DELETE de una sección con elementos por id."""
    base = f"/api/admin/casos/<caso_id>/{seccion}"

    def _listar(caso_id):
        return ok(listar(caso_id))

    def _agregar(caso_id):
        return ok(agregar(caso_id, _cuerpo()), 201)

    def _actualizar(caso_id, item_id=None):
        return ok(actualizar(caso_id, _identificador(clave, item_id), _cuerpo()))

    def _eliminar(caso_id, item_id=None):
        return ok(eliminar(caso_id, _identificador(clave, item_id)))

    bp.add_url_rule(base, f"listar_{seccion}", _listar, methods=["GET"])
    bp.add_url_rule(base, f"agregar_{seccion}", _agregar, methods=["POST"])
    for ruta in (base, base + "/<item_id>"):
        sufijo = "id" if "<item_id>" in ruta else "cuerpo"
        bp.add_url_rule(ruta, f"actualizar_{seccion}_{sufijo}", _actualizar, methods=["PUT"])
        bp.add_url_rule(ruta, f"eliminar_{seccion}_{sufijo}", _eliminar, methods=["DELETE"])


def _registrar_secciones():
    a = _admin
    _registrar_seccion(
        "evidencias", "evidencia_id",
        lambda c: a().listar_evidencias(c), lambda c, d: a().agregar_evidencia(c, d),
        lambda c, i, d: a().actualizar_evidencia(c, i, d), lambda c, i: a().eliminar_evidencia(c, i),
    )
    _registrar_seccion(
        "antecedentes", "antecedente_id",
        lambda c: a().listar_antecedentes(c), lambda c, d: a().agregar_antecedente(c, d),
        lambda c, i, d: a().actualizar_antecedente(c, i, d), lambda c, i: a().eliminar_antecedente(c, i),
    )
    _registrar_seccion(
        "declaraciones", "declaracion_id",
        lambda c: a().listar_declaraciones(c), lambda c, d: a().agregar_declaracion(c, d),
        lambda c, i, d: a().actualizar_declaracion(c, i, d), lambda c, i: a().eliminar_declaracion(c, i),
    )


_registrar_secciones()


# --- API: medicamentos ---------------------------------------------------------

@bp.get("/api/admin/medicamentos")
def api_listar_medicamentos():
    return ok(_admin().listar_medicamentos())


@bp.post("/api/admin/medicamentos")
def api_crear_medicamento():
    return ok(_admin().crear_medicamento(_cuerpo()), 201)


@bp.get("/api/admin/medicamentos/<med_id>")
def api_obtener_medicamento(med_id):
    return ok(_admin().obtener_medicamento(med_id))


@bp.put("/api/admin/medicamentos/<med_id>")
def api_actualizar_medicamento(med_id):
    return ok(_admin().actualizar_medicamento(med_id, _cuerpo()))


@bp.delete("/api/admin/medicamentos/<med_id>")
def api_eliminar_medicamento(med_id):
    return ok(_admin().eliminar_medicamento(med_id))


# --- API: base de conocimiento ---------------------------------------------------

@bp.get("/api/admin/base-conocimiento")
def api_base_conocimiento():
    return ok(_admin().base_conocimiento())


@bp.get("/api/admin/base-conocimiento/detalle")
def api_base_conocimiento_detalle():
    return ok(_admin().detalle_base())
