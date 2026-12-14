"""
Pruebas del módulo administrativo (T1.6).

Corren contra el servidor vivo con las credenciales de ADMIN_USER y
ADMIN_PASSWORD. Cada prueba crea sus propios datos con prefijo ``zz_`` y los
elimina al terminar, para no alterar los casos ni el catálogo de la entrega.
"""

import base64
import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def _base():
    return f"http://127.0.0.1:{os.environ.get('PORT', '5000')}"


def _auth(usuario=None, clave=None):
    usuario = os.environ.get("ADMIN_USER", "admin") if usuario is None else usuario
    clave = os.environ.get("ADMIN_PASSWORD", "admin-local") if clave is None else clave
    return "Basic " + base64.b64encode(f"{usuario}:{clave}".encode()).decode()


def _llamar(metodo, ruta, cuerpo=None, auth=True, tipo="application/json"):
    cabeceras = {}
    if auth is True:
        cabeceras["Authorization"] = _auth()
    elif auth:
        cabeceras["Authorization"] = auth
    datos = None
    if cuerpo is not None:
        datos = json.dumps(cuerpo).encode("utf-8")
        cabeceras["Content-Type"] = tipo
    peticion = Request(_base() + ruta, data=datos, headers=cabeceras, method=metodo)
    try:
        with urlopen(peticion, timeout=10) as respuesta:
            return respuesta.status, respuesta.read(), respuesta.headers
    except HTTPError as exc:
        return exc.code, exc.read(), exc.headers


def _json(metodo, ruta, cuerpo=None, **kw):
    codigo, cuerpo_bruto, _ = _llamar(metodo, ruta, cuerpo, **kw)
    return codigo, json.loads(cuerpo_bruto)


PACIENTE = {
    "nombre": "Paciente de prueba", "edad": 30, "peso_kg": 70.5, "sexo": "f",
    "embarazo": "no", "alergias": ["penicilinas"], "enfermedades_cronicas": ["asma"],
    "tratamientos_actuales": ["enalapril"],
}


class AutenticacionTest(unittest.TestCase):
    def test_sin_credenciales_la_api_responde_401_sin_dialogo_del_navegador(self):
        for ruta in ("/api/admin/casos", "/api/admin/medicamentos"):
            codigo, _, cabeceras = _llamar("GET", ruta, auth=False)
            self.assertEqual(codigo, 401, ruta)
            self.assertIsNone(cabeceras.get("WWW-Authenticate"))

    def test_sin_credenciales_las_pantallas_llevan_al_login(self):
        for ruta in ("/admin", "/admin/casos", "/admin/sintomas", "/admin/pruebas", "/admin/antecedentes", "/admin/declaraciones", "/admin/medicamentos"):
            codigo, cuerpo, _ = _llamar("GET", ruta, auth=False)
            self.assertEqual(codigo, 200, ruta)  # tras seguir la redirección
            self.assertIn('name="clave"', cuerpo.decode("utf-8"))

    def test_clave_incorrecta_responde_401(self):
        codigo, cuerpo = _json("GET", "/api/admin/casos", auth=_auth(clave="incorrecta"))
        self.assertEqual(codigo, 401)
        self.assertFalse(cuerpo["ok"])

    def test_las_escrituras_exigen_json(self):
        codigo, cuerpo = _json(
            "POST", "/api/admin/casos", {"caso_id": "zz_x"}, tipo="text/plain"
        )
        self.assertEqual(codigo, 415)
        self.assertFalse(cuerpo["ok"])

    def test_pantallas_con_credenciales(self):
        for ruta in ("/admin", "/admin/casos", "/admin/sintomas", "/admin/pruebas", "/admin/antecedentes", "/admin/declaraciones", "/admin/medicamentos", "/admin/base-conocimiento"):
            codigo, cuerpo, _ = _llamar("GET", ruta)
            self.assertEqual(codigo, 200, ruta)
            self.assertIn("Logic Detective", cuerpo.decode("utf-8"))


class BaseConocimientoTest(unittest.TestCase):
    def test_vista_de_la_base_usa_listar_base(self):
        codigo, cuerpo = _json("GET", "/api/admin/base-conocimiento")
        self.assertEqual(codigo, 200)
        datos = cuerpo["data"]
        for tipo in ("casos", "enfermedades", "medicamentos", "reglas", "alarmas"):
            self.assertIn(tipo, datos)
        self.assertGreaterEqual(len(datos["casos"]), 3)
        self.assertGreaterEqual(len(datos["medicamentos"]), 15)


class PanelTest(unittest.TestCase):
    def test_resumen_trae_los_indicadores_del_panel(self):
        codigo, cuerpo = _json("GET", "/api/admin/resumen")
        self.assertEqual(codigo, 200, cuerpo)
        datos = cuerpo["data"]
        for clave in (
            "sistema", "totales", "cumplimiento_global", "casos", "familias",
            "enfermedades", "consultas", "acciones", "actividad", "alertas",
        ):
            self.assertIn(clave, datos)
        self.assertTrue(datos["sistema"]["prolog"])
        self.assertGreaterEqual(datos["totales"]["casos"], 3)
        self.assertGreaterEqual(datos["totales"]["medicamentos"], 15)
        self.assertEqual(datos["totales"]["enfermedades"], len(datos["enfermedades"]))
        self.assertTrue(0 <= datos["cumplimiento_global"] <= 100)
        for caso in datos["casos"]:
            self.assertTrue(0 <= caso["cumplimiento"] <= 100)
            self.assertEqual(set(caso["minimos"]), {"candidatas", "evidencias", "antecedentes", "declaraciones"})
        consultas = datos["consultas"]
        self.assertLessEqual(consultas["sin_iniciar"], datos["totales"]["casos"])
        self.assertEqual(consultas["completadas"] + consultas["iniciadas"], datos["totales"]["consultas"])

    def test_resumen_exige_sesion(self):
        codigo, _ = _json("GET", "/api/admin/resumen", auth=False)
        self.assertEqual(codigo, 401)

    def test_un_caso_nuevo_aparece_incompleto_en_el_panel(self):
        _json("DELETE", "/api/admin/casos/zz_panel")
        try:
            _json("POST", "/api/admin/casos", {"caso_id": "zz_panel", "titulo": "Panel", "motivo": "m"})
            _, cuerpo = _json("GET", "/api/admin/resumen")
            caso = [c for c in cuerpo["data"]["casos"] if c["caso_id"] == "zz_panel"][0]
            self.assertEqual(caso["consulta"], "sin_iniciar")
            self.assertLess(caso["cumplimiento"], 100)
            self.assertFalse(caso["paciente"])
            self.assertTrue(any(a["nivel"] == "aviso" for a in cuerpo["data"]["alertas"]))
        finally:
            _json("DELETE", "/api/admin/casos/zz_panel")


class DetalleBaseTest(unittest.TestCase):
    def test_detalle_enriquece_cada_elemento_de_listar_base(self):
        _, ids = _json("GET", "/api/admin/base-conocimiento")
        codigo, cuerpo = _json("GET", "/api/admin/base-conocimiento/detalle")
        self.assertEqual(codigo, 200, cuerpo)
        detalle = cuerpo["data"]
        self.assertEqual(set(detalle), set(ids["data"]))
        for tipo, elementos in detalle.items():
            self.assertEqual(
                [e["id"] for e in elementos], ids["data"][tipo], tipo
            )
            for elemento in elementos:
                self.assertTrue(elemento["nombre"], (tipo, elemento["id"]))
        dengue = [e for e in detalle["enfermedades"] if e["id"] == "dengue"][0]
        self.assertEqual(dengue["nombre"], "Dengue")
        datos = dict(dengue["datos"])
        self.assertIn("Síntomas cardinales", datos)
        self.assertIn("Paracetamol", datos["Medicamentos indicados"])
        medicamento = [e for e in detalle["medicamentos"] if e["id"] == "paracetamol_500"][0]
        self.assertIn("Dosis de referencia", dict(medicamento["datos"]))

    def test_detalle_exige_sesion(self):
        codigo, _ = _json("GET", "/api/admin/base-conocimiento/detalle", auth=False)
        self.assertEqual(codigo, 401)


ENFERMEDAD = {
    "nombre": "Enfermedad de prueba", "sintomas_cardinales": ["zz_sintoma"],
    "evidencias_relacionadas": ["zz_otro"],
    "criterio_minimo": {"evidencias": ["zz_sintoma", "zz_otro"], "minimo": 2},
    "factores_riesgo": ["zz_riesgo"], "evolucion": {"dia_min": 1, "dia_max": 5},
    "exclusiones": [{"evidencia": "zz_prueba_negativa", "estado": "presente"}],
    "complicaciones": [{"texto": "Complicación de prueba"}], "medicamentos": ["paracetamol_500"],
}


class EnfermedadesTest(unittest.TestCase):
    ID = "zz_enfermedad"

    def setUp(self):
        _json("DELETE", f"/api/admin/enfermedades/{self.ID}")

    tearDown = setUp

    def test_crud_de_enfermedades(self):
        codigo, cuerpo = _json("POST", "/api/admin/enfermedades", {**ENFERMEDAD, "enfermedad": self.ID})
        self.assertEqual(codigo, 201, cuerpo)
        datos = cuerpo["data"]
        self.assertEqual(datos["criterio_minimo"], {"evidencias": ["zz_sintoma", "zz_otro"], "minimo": 2})
        # Las cardinales y las del criterio también son evidencias relacionadas.
        self.assertEqual(set(datos["evidencias_relacionadas"]), {"zz_sintoma", "zz_otro"})
        self.assertEqual(datos["complicaciones"][0]["id"], "complicacion_de_prueba")
        self.assertEqual(datos["medicamentos"], ["paracetamol_500"])
        self.assertTrue(datos["advertencias"], "debe avisar de lo que no se activará")

        codigo, _ = _json("POST", "/api/admin/enfermedades", {**ENFERMEDAD, "enfermedad": self.ID})
        self.assertEqual(codigo, 409)

        ruta = f"/api/admin/enfermedades/{self.ID}"
        codigo, cuerpo = _json("PUT", ruta, {**ENFERMEDAD, "nombre": "Renombrada",
                                              "medicamentos": [], "factores_riesgo": []})
        self.assertEqual(codigo, 200, cuerpo)
        self.assertEqual(cuerpo["data"]["nombre"], "Renombrada")
        self.assertEqual(cuerpo["data"]["medicamentos"], [])

        _, lista = _json("GET", "/api/admin/enfermedades")
        self.assertIn(self.ID, [e["enfermedad"] for e in lista["data"]])
        _, base = _json("GET", "/api/admin/base-conocimiento")
        self.assertIn(self.ID, base["data"]["enfermedades"])

        codigo, _ = _json("DELETE", ruta)
        self.assertEqual(codigo, 200)
        codigo, _ = _json("GET", ruta)
        self.assertEqual(codigo, 404)

    def test_valida_las_entradas(self):
        casos = [
            ({**ENFERMEDAD, "enfermedad": "Mala Id"}, "enfermedad"),
            ({**ENFERMEDAD, "enfermedad": self.ID, "nombre": ""}, "nombre"),
            ({**ENFERMEDAD, "enfermedad": self.ID, "sintomas_cardinales": []}, "cardinal"),
            ({**ENFERMEDAD, "enfermedad": self.ID,
              "criterio_minimo": {"evidencias": ["zz_a"], "minimo": 2}}, "minimo"),
            ({**ENFERMEDAD, "enfermedad": self.ID,
              "evolucion": {"dia_min": 9, "dia_max": 2}}, "dia_min"),
            ({**ENFERMEDAD, "enfermedad": self.ID,
              "exclusiones": [{"evidencia": "zz_x", "estado": "quizas"}]}, "estado"),
            ({**ENFERMEDAD, "enfermedad": self.ID, "medicamentos": ["no_existe"]}, "no existen"),
            ({k: v for k, v in ENFERMEDAD.items() if k != "evolucion"} | {"enfermedad": self.ID}, "evolucion"),
        ]
        for cuerpo, texto in casos:
            codigo, respuesta = _json("POST", "/api/admin/enfermedades", cuerpo)
            self.assertEqual(codigo, 400, cuerpo)
            self.assertIn(texto, respuesta["error"])
        codigo, _ = _json("GET", f"/api/admin/enfermedades/{self.ID}")
        self.assertEqual(codigo, 404, "ninguna entrada inválida debe dejar datos a medias")

    def test_ids_conocidos_indican_que_enfermedades_los_usan(self):
        codigo, cuerpo = _json("GET", "/api/admin/ids-conocidos")
        self.assertEqual(codigo, 200)
        antecedentes = {a["id"]: a for a in cuerpo["data"]["antecedentes"]}
        self.assertEqual(antecedentes["viaje_zona_endemica"]["usada_por"], ["Dengue"])
        evidencias = {e["id"]: e for e in cuerpo["data"]["evidencias"]}
        self.assertIn("Dengue", evidencias["fiebre"]["usada_por"])

    def test_exige_sesion(self):
        for ruta in ("/api/admin/enfermedades", "/api/admin/ids-conocidos", "/api/admin/enfermedades/dengue"):
            codigo, _ = _json("GET", ruta, auth=False)
            self.assertEqual(codigo, 401, ruta)


class CasosTest(unittest.TestCase):
    CASO = "zz_caso_prueba"

    def setUp(self):
        _json("DELETE", f"/api/admin/casos/{self.CASO}")

    tearDown = setUp

    def _crear(self):
        return _json("POST", "/api/admin/casos", {
            "caso_id": self.CASO, "titulo": "Caso de prueba", "motivo": "Motivo 'con' comillas",
            "dificultad": "basico", "dias_evolucion": 4,
        })

    def test_listado_agrupado_conserva_los_registros_de_cada_caso(self):
        self._crear()
        for seccion in ("evidencias", "antecedentes", "declaraciones"):
            ruta = f"/api/admin/registros/{seccion}"
            self.assertEqual(_json("GET", ruta, auth=False)[0], 401)
            codigo, respuesta = _json("GET", ruta)
            self.assertEqual(codigo, 200)
            grupos = {grupo["caso_id"]: grupo["filas"] for grupo in respuesta["data"]}
            self.assertEqual(grupos[self.CASO], [])
            for caso_id, filas in grupos.items():
                _, datos = _json("GET", f"/api/admin/casos/{caso_id}/{seccion}")
                self.assertEqual(filas, datos["data"])
        self.assertEqual(_json("GET", "/api/admin/registros/otro")[0], 404)

    def test_opciones_para_paciente_y_medicamentos(self):
        _, respuesta = _json("GET", "/api/admin/ids-conocidos")
        opciones = respuesta["data"]
        _, respuesta = _json("GET", "/api/admin/medicamentos")
        for med in respuesta["data"]:
            self.assertIn(med["familia"], opciones["familia"])
            self.assertIn(med["principio_activo"], opciones["principio_activo"])
            self.assertTrue(set(med["interacciones"]) <= set(opciones["sustancias"]))
            self.assertTrue(set(med["contraindicaciones"]) <= set(opciones["condiciones"]))

    def test_crud_completo_de_un_caso(self):
        codigo, cuerpo = self._crear()
        self.assertEqual(codigo, 201, cuerpo)
        self.assertIn("datos del paciente", cuerpo["data"]["faltantes"])

        codigo, _ = self._crear()
        self.assertEqual(codigo, 409)

        ruta = f"/api/admin/casos/{self.CASO}"
        codigo, cuerpo = _json("PUT", ruta, {
            "titulo": "Caso editado", "motivo": "Otro", "dificultad": "avanzado",
            "dias_evolucion": 6,
        })
        self.assertEqual(codigo, 200)
        self.assertEqual(cuerpo["data"]["titulo"], "Caso editado")
        self.assertEqual(cuerpo["data"]["dias_evolucion"], 6)

        codigo, cuerpo = _json("GET", "/api/casos")
        self.assertNotIn(self.CASO, [c["caso_id"] for c in cuerpo["data"]])

        codigo, _ = _json("DELETE", ruta)
        self.assertEqual(codigo, 200)
        codigo, _ = _json("GET", ruta)
        self.assertEqual(codigo, 404)

    def test_el_cambio_llega_a_los_hechos_de_prolog(self):
        self._crear()
        codigo, cuerpo = _json("GET", "/api/admin/base-conocimiento")
        self.assertIn(self.CASO, cuerpo["data"]["casos"])

    def test_valida_las_entradas(self):
        casos = [
            ({"caso_id": "Con Espacios", "titulo": "x", "motivo": "y"}, "caso_id"),
            ({"caso_id": "zz_a), foo(", "titulo": "x", "motivo": "y"}, "caso_id"),
            ({"caso_id": self.CASO, "titulo": "", "motivo": "y"}, "titulo"),
            ({"caso_id": self.CASO, "titulo": "x", "motivo": "y", "dificultad": "imposible"}, "dificultad"),
            ({"caso_id": self.CASO, "titulo": "x", "motivo": "y", "dias_evolucion": -1}, "dias_evolucion"),
        ]
        for cuerpo, campo in casos:
            codigo, respuesta = _json("POST", "/api/admin/casos", cuerpo)
            self.assertEqual(codigo, 400, cuerpo)
            self.assertIn(campo, respuesta["error"])
        codigo, _ = _json("GET", "/api/admin/casos/inexistente")
        self.assertEqual(codigo, 404)

    def test_paciente_candidatas_y_secciones(self):
        self._crear()
        ruta = f"/api/admin/casos/{self.CASO}"

        codigo, cuerpo = _json("PUT", ruta + "/paciente", PACIENTE)
        self.assertEqual(codigo, 200, cuerpo)
        self.assertEqual(cuerpo["data"]["peso_kg"], 70.5)
        self.assertEqual(cuerpo["data"]["alergias"], ["penicilinas"])
        codigo, cuerpo = _json("PUT", ruta + "/paciente", {**PACIENTE, "sexo": "m", "embarazo": "si"})
        self.assertEqual(codigo, 400)
        codigo, _ = _json("DELETE", ruta + "/paciente")
        self.assertEqual(codigo, 409)

        codigo, cuerpo = _json("POST", ruta + "/candidatas", {"enfermedad": "dengue"})
        self.assertEqual(codigo, 201)
        self.assertEqual([c["enfermedad"] for c in cuerpo["data"]], ["dengue"])
        codigo, _ = _json("POST", ruta + "/candidatas", {"enfermedad": "dengue"})
        self.assertEqual(codigo, 409)
        codigo, _ = _json("POST", ruta + "/candidatas", {"enfermedad": "no_existe"})
        self.assertEqual(codigo, 404)

        codigo, cuerpo = _json("POST", ruta + "/evidencias", {
            "evidencia_id": "zz_fiebre", "tipo": "sintoma", "estado": "presente",
            "dia": 1, "texto": "Fiebre de prueba",
        })
        self.assertEqual(codigo, 201, cuerpo)
        codigo, _ = _json("POST", ruta + "/evidencias", {
            "evidencia_id": "zz_prueba", "tipo": "prueba", "estado": "presente",
        })
        self.assertEqual(codigo, 400, "una prueba exige resultado")
        codigo, cuerpo = _json("POST", ruta + "/evidencias", {
            "evidencia_id": "zz_prueba", "tipo": "prueba", "estado": "presente",
            "resultado": "NS1 positivo",
        })
        self.assertEqual(codigo, 201)
        prueba = [e for e in cuerpo["data"] if e["evidencia_id"] == "zz_prueba"][0]
        self.assertEqual(prueba["resultado"], "NS1 positivo")
        codigo, cuerpo = _json("PUT", ruta + "/evidencias/zz_fiebre", {
            "tipo": "signo", "estado": "ausente",
        })
        self.assertEqual(codigo, 200)
        fiebre = [e for e in cuerpo["data"] if e["evidencia_id"] == "zz_fiebre"][0]
        self.assertEqual((fiebre["tipo"], fiebre["estado"]), ("signo", "ausente"))

        codigo, cuerpo = _json("POST", ruta + "/antecedentes", {
            "antecedente_id": "zz_viaje", "tipo": "viaje", "texto": "Viajó a la costa",
        })
        self.assertEqual(codigo, 201, cuerpo)

        codigo, cuerpo = _json("POST", ruta + "/declaraciones", {
            "declaracion_id": "zz_decl", "emisor": "paciente", "sobre": "zz_viaje",
            "valor": "no", "texto": "Dice que no viajó",
        })
        self.assertEqual(codigo, 201, cuerpo)
        codigo, _ = _json("POST", ruta + "/declaraciones", {
            "declaracion_id": "zz_decl2", "emisor": "paciente", "sobre": "no_existe", "valor": "no",
        })
        self.assertEqual(codigo, 400)

        # No se puede borrar lo que una declaración cita.
        codigo, cuerpo = _json("DELETE", ruta + "/antecedentes/zz_viaje")
        self.assertEqual(codigo, 409)
        self.assertIn("zz_decl", cuerpo["error"])
        codigo, _ = _json("DELETE", ruta + "/declaraciones/zz_decl")
        self.assertEqual(codigo, 200)
        codigo, _ = _json("DELETE", ruta + "/antecedentes", {"antecedente_id": "zz_viaje"})
        self.assertEqual(codigo, 200)
        codigo, cuerpo = _json("DELETE", ruta + "/evidencias?id=zz_prueba")
        self.assertEqual(codigo, 200)
        self.assertNotIn("zz_prueba", [e["evidencia_id"] for e in cuerpo["data"]])

        codigo, cuerpo = _json("GET", ruta)
        self.assertEqual(codigo, 200)
        self.assertEqual(len(cuerpo["data"]["candidatas"]), 1)


class MedicamentosTest(unittest.TestCase):
    MED = "zz_med_prueba"

    def setUp(self):
        _json("DELETE", f"/api/admin/medicamentos/{self.MED}")

    tearDown = setUp

    DATOS = {
        "med_id": MED, "nombre": "Medicamento de prueba 10 mg", "principio_activo": "zz_principio",
        "familia": "zz_familia", "indicaciones": ["dengue"], "contraindicaciones": ["embarazo"],
        "interacciones": ["warfarina"], "edad_minima": 12, "dosis_referencia": "10 mg cada 8 horas",
        "dosis_mg_kg": {"mg_por_kg": 5, "maximo_mg": 400},
    }

    def test_crud_de_medicamentos(self):
        codigo, cuerpo = _json("POST", "/api/admin/medicamentos", self.DATOS)
        self.assertEqual(codigo, 201, cuerpo)
        med = cuerpo["data"]
        self.assertEqual(med["indicaciones"], ["dengue"])
        self.assertEqual(med["dosis_mg_kg"], {"mg_por_kg": 5, "maximo_mg": 400})

        codigo, _ = _json("POST", "/api/admin/medicamentos", self.DATOS)
        self.assertEqual(codigo, 409)

        ruta = f"/api/admin/medicamentos/{self.MED}"
        codigo, cuerpo = _json("PUT", ruta, {
            **self.DATOS, "contraindicaciones": ["embarazo", "asma"], "dosis_mg_kg": None,
            "edad_minima": None,
        })
        self.assertEqual(codigo, 200, cuerpo)
        self.assertEqual(cuerpo["data"]["contraindicaciones"], ["embarazo", "asma"])
        self.assertIsNone(cuerpo["data"]["dosis_mg_kg"])
        self.assertIsNone(cuerpo["data"]["edad_minima"])

        codigo, cuerpo = _json("GET", "/api/admin/base-conocimiento")
        self.assertIn(self.MED, cuerpo["data"]["medicamentos"])

        codigo, _ = _json("DELETE", ruta)
        self.assertEqual(codigo, 200)
        codigo, _ = _json("GET", ruta)
        self.assertEqual(codigo, 404)
        codigo, cuerpo = _json("GET", "/api/admin/base-conocimiento")
        self.assertNotIn(self.MED, cuerpo["data"]["medicamentos"])

    def test_valida_las_entradas(self):
        casos = [
            ({**self.DATOS, "principio_activo": "Con Tilde á"}, "principio_activo"),
            ({**self.DATOS, "indicaciones": ["enfermedad_que_no_existe"]}, "Indicaciones"),
            ({**self.DATOS, "edad_minima": 500}, "edad_minima"),
            ({**self.DATOS, "nombre": ""}, "nombre"),
            ({**self.DATOS, "dosis_mg_kg": {"mg_por_kg": "x", "maximo_mg": 5}}, "mg_por_kg"),
        ]
        for cuerpo, texto in casos:
            codigo, respuesta = _json("POST", "/api/admin/medicamentos", cuerpo)
            self.assertEqual(codigo, 400, cuerpo)
            self.assertIn(texto, respuesta["error"])


if __name__ == "__main__":
    unittest.main()
