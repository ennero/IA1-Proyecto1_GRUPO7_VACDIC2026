"""
Pruebas de seguridad y robustez del módulo administrativo (T1.6).

Usan una aplicación Flask propia dentro del proceso (cliente de pruebas), con
almacenamiento temporal, así que no tocan los datos del servidor en ejecución.
"""

import base64
import os
import tempfile
import unittest
from pathlib import Path

from app import create_app
from app.admin import AlmacenArchivo


class _AlmacenQueFalla:
    def cargar(self):
        return None

    def guardar(self, datos):
        raise OSError("disco lleno")


def _crear_app(**extra):
    directorio = tempfile.mkdtemp()
    config = {
        "DATABASE_URL": None,
        "PROLOG_EXPORT_DIR": os.path.join(directorio, "casos-pl"),
        "ADMIN_STORE_PATH": os.path.join(directorio, "admin_hechos.json"),
        "ADMIN_USER": "tester",
        "ADMIN_PASSWORD": "clave-de-prueba",
        "SECRET_KEY": "clave-de-pruebas",
    }
    config.update(extra)
    return create_app(config)


def _iniciar_sesion(cliente, usuario="tester", clave="clave-de-prueba", **extra):
    return cliente.post("/admin/login", data={"usuario": usuario, "clave": clave, **extra})


class ExpedienteTest(unittest.TestCase):
    def setUp(self):
        self.app = _crear_app()
        self.cliente = self.app.test_client()
        self.admin = self.app.extensions["admin"]
        self.addCleanup(self.admin._aplicar, self.admin._instantanea())
        nueva = self.cliente.post("/api/consultas", json={"caso_id": "caso_fiebre"})
        self.identificador = nueva.get_json()["data"]["consulta_id"]
        self.web = f"/consulta/{self.identificador}"
        self.api = f"/api/consultas/{self.identificador}"

    def test_informe_requiere_eleccion_sin_registrar_visitas_fallidas(self):
        consultas = self.app.extensions["consultas"]
        antes = list(consultas.bitacora(self.identificador))
        pagina = self.cliente.get(self.web + "/informe")
        self.assertEqual(pagina.status_code, 302)
        self.assertEqual(pagina.location, self.web)
        respuesta = self.cliente.get(self.api + "/informe")
        self.assertEqual(respuesta.status_code, 409)
        self.assertNotIn("diagnostico_sistema", respuesta.get_json())
        self.assertEqual(consultas.bitacora(self.identificador), antes)
        self.cliente.post(self.api + "/diagnostico", json={"enfermedad": "influenza"})
        self.assertEqual(self.cliente.get(self.web + "/informe").status_code, 200)
        self.assertEqual(self.cliente.get(self.api + "/informe").status_code, 200)

    def test_familiares_no_completan_el_minimo_del_paciente(self):
        self.admin.eliminar_declaracion("caso_fiebre", "decl_refiere_escalofrios")
        caso = self.admin.obtener_caso("caso_fiebre")
        self.assertEqual(len(caso["declaraciones"]), 6)
        self.assertEqual(caso["faltantes"], ["5 declaraciones del paciente (hay 4)"])
        panel = next(c for c in self.admin.resumen()["casos"] if c["caso_id"] == "caso_fiebre")
        self.assertEqual(panel["conteos"]["declaraciones"], 4)
        self.assertEqual(panel["faltantes"], caso["faltantes"])
        publicos = self.cliente.get("/api/casos").get_json()["data"]
        self.assertNotIn("caso_fiebre", {c["caso_id"] for c in publicos})
        nueva = self.cliente.post("/api/consultas", json={"caso_id": "caso_fiebre"})
        self.assertEqual(nueva.status_code, 409)
        self.assertIn(caso["faltantes"][0], nueva.get_json()["error"])
        self.assertEqual(self.cliente.get(self.web).status_code, 409)
        self.assertEqual(self.cliente.get(self.api + "/probabilidades").status_code, 409)
        self.assertEqual(self.cliente.get(self.api + "/antecedentes").status_code, 409)
        self.admin.agregar_declaracion("caso_fiebre", {
            "declaracion_id": "decl_refiere_escalofrios", "emisor": "paciente",
            "sobre": "escalofrios", "valor": "si", "texto": "Refiere escalofríos.",
        })
        reabierta = self.cliente.post("/api/consultas", json={"caso_id": "caso_fiebre"})
        self.assertEqual(reabierta.status_code, 200)
        self.assertEqual(reabierta.get_json()["data"]["consulta_id"], self.identificador)

    def test_exporta_al_guardar_y_regenera_el_archivo_al_arrancar(self):
        archivo = Path(self.app.config["PROLOG_EXPORT_DIR"]) / "zz_exportacion.pl"
        try:
            self.admin.crear_caso({
                "caso_id": "zz_exportacion", "titulo": "Caso de exportación",
                "motivo": "Prueba", "dificultad": "basico", "dias_evolucion": 3,
            })
            contenido = archivo.read_text(encoding="utf-8")
            self.assertIn("caso('zz_exportacion', 'Caso de exportación'", contenido)
            archivo.unlink()
            restaurada = create_app(self.app.config).extensions["admin"]
            self.assertEqual(archivo.read_text(encoding="utf-8"), contenido)
            restaurada.eliminar_caso("zz_exportacion")
            self.assertFalse(archivo.exists())
        finally:
            if self.admin._caso_existe("zz_exportacion"):
                self.admin.eliminar_caso("zz_exportacion")


    def test_informe_inconcluso_sin_alarma_ni_calificacion(self):
        for fila in self.admin._filas("candidata", 2, ("caso_fiebre",)):
            self.admin._borrar("criterio_minimo", 3, fila[1])
        resultado = self.cliente.post(self.api + "/diagnostico", json={"enfermedad": "influenza"})
        self.assertIsNone(resultado.get_json()["data"]["acierto"])
        informe = self.cliente.get(self.api + "/informe").get_json()["data"]
        self.assertIsNone(informe["diagnostico_sistema"])
        self.assertIsNone(informe["acierto"])
        self.assertEqual(informe["tratamiento"]["recomendados"], [])
        html = self.cliente.get(self.web + "/informe").get_data(as_text=True)
        self.assertIn("Sin diagnóstico concluyente", html)
        self.assertIn("requiere referencia médica", html)
        self.assertNotIn("señales de alarma", html)
        self.assertNotIn("difiere del sistema", html)


class SesionTest(unittest.TestCase):
    def setUp(self):
        self.app = _crear_app()
        self.cliente = self.app.test_client()

    def test_sin_sesion_la_pantalla_redirige_al_login_sin_dialogo_del_navegador(self):
        r = self.cliente.get("/admin/casos")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/admin/login?next=/admin/casos", r.headers["Location"])
        self.assertNotIn("WWW-Authenticate", r.headers)

    def test_sin_sesion_la_api_responde_401_json_sin_desafio(self):
        r = self.cliente.get("/api/admin/casos")
        self.assertEqual(r.status_code, 401)
        self.assertFalse(r.get_json()["ok"])
        self.assertNotIn("WWW-Authenticate", r.headers)

    def test_la_pagina_de_login_se_muestra(self):
        r = self.cliente.get("/admin/login")
        self.assertEqual(r.status_code, 200)
        self.assertIn('name="clave"', r.get_data(as_text=True))

    def test_credenciales_incorrectas(self):
        r = _iniciar_sesion(self.cliente, clave="mala")
        self.assertEqual(r.status_code, 401)
        self.assertIn("incorrectos", r.get_data(as_text=True))
        self.assertEqual(self.cliente.get("/api/admin/casos").status_code, 401)

    def test_login_correcto_abre_sesion_y_cierre_la_termina(self):
        r = _iniciar_sesion(self.cliente, next="/admin/casos")
        self.assertEqual(r.status_code, 302)
        self.assertTrue(r.headers["Location"].endswith("/admin/casos"))
        cookie = r.headers["Set-Cookie"]
        self.assertIn("HttpOnly", cookie)
        self.assertIn("SameSite=Lax", cookie)
        self.assertEqual(self.cliente.get("/api/admin/casos").status_code, 200)
        self.assertEqual(self.cliente.get("/admin").status_code, 200)

        self.assertEqual(self.cliente.post("/admin/logout").status_code, 302)
        self.assertEqual(self.cliente.get("/api/admin/casos").status_code, 401)

    def test_no_hay_redireccion_abierta(self):
        for destino in ("//evil.example", "https://evil.example", "/otra", "/admin\\@evil", ""):
            cliente = self.app.test_client()
            r = _iniciar_sesion(cliente, next=destino)
            self.assertEqual(r.status_code, 302, destino)
            self.assertEqual(r.headers["Location"], "/admin", destino)

    def test_http_basic_sigue_sirviendo_para_scripts(self):
        token = base64.b64encode(b"tester:clave-de-prueba").decode()
        r = self.cliente.get("/api/admin/casos", headers={"Authorization": f"Basic {token}"})
        self.assertEqual(r.status_code, 200)
        mala = base64.b64encode(b"tester:mala").decode()
        r = self.cliente.get("/api/admin/casos", headers={"Authorization": f"Basic {mala}"})
        self.assertEqual(r.status_code, 401)

    def test_bloqueo_tras_demasiados_intentos(self):
        for _ in range(5):
            self.assertEqual(_iniciar_sesion(self.cliente, clave="mala").status_code, 401)
        r = _iniciar_sesion(self.cliente, clave="mala")
        self.assertEqual(r.status_code, 429)
        self.assertGreater(int(r.headers["Retry-After"]), 0)
        # Con el bloqueo activo ni la clave correcta entra.
        self.assertEqual(_iniciar_sesion(self.cliente).status_code, 429)

    def test_deshabilitado_sin_contrasena(self):
        app = _crear_app(ADMIN_PASSWORD=None)
        cliente = app.test_client()
        self.assertEqual(cliente.get("/api/admin/casos").status_code, 503)
        self.assertEqual(cliente.get("/admin").status_code, 503)
        self.assertEqual(cliente.get("/admin/login").status_code, 503)

    def test_cabeceras_de_seguridad(self):
        r = self.cliente.get("/admin/login")
        self.assertEqual(r.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r.headers["X-Frame-Options"], "DENY")
        self.assertEqual(r.headers["Cache-Control"], "no-store")


class RobustezTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = _crear_app()

    def setUp(self):
        self.cliente = self.app.test_client()
        _iniciar_sesion(self.cliente)

    def test_errores_de_la_api_son_json(self):
        r = self.cliente.get("/api/admin/no-existe")
        self.assertEqual(r.status_code, 404)
        self.assertFalse(r.get_json()["ok"])
        r = self.cliente.patch("/api/admin/casos", json={})
        self.assertEqual(r.status_code, 405)
        self.assertFalse(r.get_json()["ok"])

    def test_cuerpo_demasiado_grande(self):
        r = self.cliente.post("/api/admin/casos", json={"titulo": "x" * 300000})
        self.assertEqual(r.status_code, 413)
        self.assertFalse(r.get_json()["ok"])

    def test_json_malformado_o_de_tipo_incorrecto(self):
        r = self.cliente.post(
            "/api/admin/casos", data="{no es json", content_type="application/json"
        )
        self.assertEqual(r.status_code, 400)
        r = self.cliente.post("/api/admin/casos", json=["lista"])
        self.assertEqual(r.status_code, 400)

    def test_origen_ajeno_se_rechaza_en_escrituras(self):
        r = self.cliente.post(
            "/api/admin/casos",
            json={"caso_id": "zz_origen", "titulo": "x", "motivo": "y"},
            headers={"Origin": "https://sitio-malicioso.example"},
        )
        self.assertEqual(r.status_code, 403)
        self.assertEqual(self.cliente.get("/api/admin/casos/zz_origen").status_code, 404)

    def test_si_no_se_puede_guardar_el_cambio_se_revierte(self):
        servicio = self.app.extensions["admin"]
        original = servicio._almacen
        servicio._almacen = _AlmacenQueFalla()
        try:
            r = self.cliente.post(
                "/api/admin/casos",
                json={"caso_id": "zz_revertido", "titulo": "x", "motivo": "y"},
            )
            self.assertEqual(r.status_code, 500)
            self.assertIn("no se aplicó", r.get_json()["error"])
        finally:
            servicio._almacen = original
        self.assertEqual(self.cliente.get("/api/admin/casos/zz_revertido").status_code, 404)
        self.assertNotIn(
            "zz_revertido", self.cliente.get("/api/admin/base-conocimiento").get_json()["data"]["casos"]
        )

    def test_restaurar_recupera_los_cambios_guardados(self):
        r = self.cliente.post("/api/admin/medicamentos", json={
            "med_id": "zz_restaurado", "nombre": "Restaurado", "principio_activo": "zz_p",
            "familia": "zz_f", "indicaciones": ["dengue"],
        })
        self.assertEqual(r.status_code, 201, r.get_json())
        servicio = self.app.extensions["admin"]
        # Simula un reinicio: Prolog pierde la edición y se vuelve a cargar la copia.
        servicio._ejecutar("retractall(medicamento(zz_restaurado, _, _, _))")
        self.assertEqual(self.cliente.get("/api/admin/medicamentos/zz_restaurado").status_code, 404)
        self.assertTrue(servicio.restaurar())
        r = self.cliente.get("/api/admin/medicamentos/zz_restaurado")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["data"]["nombre"], "Restaurado")
        self.cliente.delete("/api/admin/medicamentos/zz_restaurado")

    def _tratamiento(self, consulta_id):
        r = self.cliente.get(f"/api/consultas/{consulta_id}/tratamiento")
        self.assertEqual(r.status_code, 200, r.get_json())
        datos = r.get_json()["data"]
        recomendados = [m["id"] for m in datos["recomendados"]]
        descartados = {(d["medicamento"]["id"], d["motivo"]) for d in datos["descartados"]}
        return recomendados, descartados

    def test_los_cambios_del_administrador_llegan_al_motor_de_inferencia(self):
        """Editar al paciente cambia el tratamiento que razona Prolog."""
        r = self.cliente.post("/api/consultas", json={"caso_id": "caso_fiebre"})
        consulta = r.get_json()["data"]["consulta_id"]
        recomendados, _ = self._tratamiento(consulta)
        self.assertIn("paracetamol_500", recomendados)

        paciente = self.cliente.get("/api/admin/casos/caso_fiebre/paciente").get_json()["data"]
        original = dict(paciente)
        try:
            # El paciente pasa a ser alérgico al paracetamol: Prolog debe descartarlo.
            paciente["alergias"] = paciente["alergias"] + ["paracetamol"]
            r = self.cliente.put("/api/admin/casos/caso_fiebre/paciente", json=paciente)
            self.assertEqual(r.status_code, 200, r.get_json())
            recomendados, descartados = self._tratamiento(consulta)
            self.assertNotIn("paracetamol_500", recomendados)
            self.assertIn(("paracetamol_500", "alergia"), descartados)
        finally:
            r = self.cliente.put("/api/admin/casos/caso_fiebre/paciente", json=original)
            self.assertEqual(r.status_code, 200)
        recomendados, descartados = self._tratamiento(consulta)
        self.assertIn("paracetamol_500", recomendados)
        self.assertNotIn(("paracetamol_500", "alergia"), descartados)

    def test_una_contraindicacion_nueva_descarta_el_medicamento(self):
        """Editar el catálogo también cambia lo que razona Prolog."""
        r = self.cliente.post("/api/consultas", json={"caso_id": "caso_fiebre"})
        consulta = r.get_json()["data"]["consulta_id"]
        paciente = self.cliente.get("/api/admin/casos/caso_fiebre/paciente").get_json()["data"]
        med = self.cliente.get("/api/admin/medicamentos/oseltamivir_75").get_json()["data"]
        self.assertIn("oseltamivir_75", self._tratamiento(consulta)[0])
        try:
            # Una condición nueva del paciente y una contraindicación nueva del medicamento.
            self.cliente.put("/api/admin/casos/caso_fiebre/paciente", json={
                **paciente, "enfermedades_cronicas": paciente["enfermedades_cronicas"] + ["zz_condicion"],
            })
            r = self.cliente.put("/api/admin/medicamentos/oseltamivir_75", json={
                **med, "contraindicaciones": med["contraindicaciones"] + ["zz_condicion"],
            })
            self.assertEqual(r.status_code, 200, r.get_json())
            recomendados, descartados = self._tratamiento(consulta)
            self.assertNotIn("oseltamivir_75", recomendados)
            self.assertIn(("oseltamivir_75", "contraindicacion"), descartados)
        finally:
            self.cliente.put("/api/admin/medicamentos/oseltamivir_75", json=med)
            self.cliente.put("/api/admin/casos/caso_fiebre/paciente", json=paciente)
        self.assertIn("oseltamivir_75", self._tratamiento(consulta)[0])

    def test_una_enfermedad_nueva_participa_en_el_diagnostico(self):
        """Enfermedad + caso creados desde el administrador: Prolog los razona."""
        c = self.cliente
        try:
            r = c.post("/api/admin/enfermedades", json={
                "enfermedad": "zz_enf", "nombre": "Enfermedad nueva",
                "sintomas_cardinales": ["zz_sint"], "evidencias_relacionadas": [],
                "criterio_minimo": {"evidencias": ["zz_sint", "zz_otro"], "minimo": 2},
                "factores_riesgo": ["zz_riesgo"], "evolucion": {"dia_min": 1, "dia_max": 9},
                "exclusiones": [], "complicaciones": [{"texto": "Complicación nueva"}],
                "medicamentos": ["paracetamol_500"],
            })
            self.assertEqual(r.status_code, 201, r.get_json())
            c.post("/api/admin/casos", json={
                "caso_id": "zz_caso_e2e", "titulo": "Caso e2e", "motivo": "m",
                "dificultad": "basico", "dias_evolucion": 3,
            })
            base = "/api/admin/casos/zz_caso_e2e"
            c.put(base + "/paciente", json={
                "nombre": "P", "edad": 30, "peso_kg": 70, "sexo": "f", "embarazo": "no",
            })
            for enfermedad in ("zz_enf", "dengue", "influenza", "covid19"):
                c.post(base + "/candidatas", json={"enfermedad": enfermedad})
            for evidencia in ("zz_sint", "zz_otro"):
                r = c.post(base + "/evidencias", json={
                    "evidencia_id": evidencia, "tipo": "sintoma", "estado": "presente", "dia": 1,
                })
                self.assertEqual(r.status_code, 201, r.get_json())
            for i in range(8):
                r = c.post(base + "/evidencias", json={
                    "evidencia_id": f"zz_ausente_{i}", "tipo": "sintoma", "estado": "ausente",
                })
                self.assertEqual(r.status_code, 201, r.get_json())
            for antecedente in ["zz_riesgo"] + [f"zz_antecedente_{i}" for i in range(4)]:
                r = c.post(base + "/antecedentes", json={"antecedente_id": antecedente, "tipo": "otro"})
                self.assertEqual(r.status_code, 201, r.get_json())
            for i in range(5):
                r = c.post(base + "/declaraciones", json={
                    "declaracion_id": f"zz_declaracion_{i}", "emisor": "paciente",
                    "sobre": "zz_sint", "valor": "si",
                })
                self.assertEqual(r.status_code, 201, r.get_json())

            # No se puede borrar una enfermedad que es candidata de un caso.
            r = c.delete("/api/admin/enfermedades/zz_enf")
            self.assertEqual(r.status_code, 409)
            self.assertIn("zz_caso_e2e", r.get_json()["error"])

            consulta = c.post("/api/consultas", json={"caso_id": "zz_caso_e2e"}).get_json()["data"]["consulta_id"]
            probabilidades = {
                p["id"]: p for p in c.get(f"/api/consultas/{consulta}/probabilidades").get_json()["data"]
            }
            self.assertNotEqual(probabilidades["zz_enf"]["nivel"], "descartada")
            self.assertTrue(probabilidades["zz_enf"]["es_mas_probable"], probabilidades)
            recomendados = [
                m["id"] for m in c.get(f"/api/consultas/{consulta}/tratamiento").get_json()["data"]["recomendados"]
            ]
            self.assertIn("paracetamol_500", recomendados)

            # Un criterio de exclusión nuevo descarta la enfermedad.
            actual = c.get("/api/admin/enfermedades/zz_enf").get_json()["data"]
            actual["exclusiones"] = [{"evidencia": "zz_otro", "estado": "presente"}]
            r = c.put("/api/admin/enfermedades/zz_enf", json=actual)
            self.assertEqual(r.status_code, 200, r.get_json())
            probabilidades = {
                p["id"]: p for p in c.get(f"/api/consultas/{consulta}/probabilidades").get_json()["data"]
            }
            self.assertEqual(probabilidades["zz_enf"]["nivel"], "descartada")
        finally:
            self.app.extensions["consultas"]._consultas.clear()
            c.delete("/api/admin/casos/zz_caso_e2e")
            c.delete("/api/admin/enfermedades/zz_enf")

    def test_restaurar_recupera_una_enfermedad_con_su_criterio(self):
        c = self.cliente
        servicio = self.app.extensions["admin"]
        try:
            r = c.post("/api/admin/enfermedades", json={
                "enfermedad": "zz_enf_snap", "nombre": "Snap", "sintomas_cardinales": ["zz_a"],
                "criterio_minimo": {"evidencias": ["zz_a", "zz_b"], "minimo": 2},
                "evolucion": {"dia_min": 1, "dia_max": 3},
            })
            self.assertEqual(r.status_code, 201, r.get_json())
            servicio._ejecutar("retractall(criterio_minimo(zz_enf_snap, _, _)), retractall(enfermedad(zz_enf_snap, _))")
            self.assertEqual(c.get("/api/admin/enfermedades/zz_enf_snap").status_code, 404)
            self.assertTrue(servicio.restaurar())
            datos = c.get("/api/admin/enfermedades/zz_enf_snap").get_json()["data"]
            self.assertEqual(datos["criterio_minimo"], {"evidencias": ["zz_a", "zz_b"], "minimo": 2})
        finally:
            c.delete("/api/admin/enfermedades/zz_enf_snap")

    def test_texto_con_comillas_y_caracteres_especiales(self):
        r = self.cliente.post("/api/admin/casos", json={
            "caso_id": "zz_comillas", "titulo": "It's \"raro\" \\ ñandú",
            "motivo": "línea 'uno'", "dificultad": "basico",
        })
        self.assertEqual(r.status_code, 201, r.get_json())
        self.assertEqual(r.get_json()["data"]["titulo"], "It's \"raro\" \\ ñandú")
        self.cliente.delete("/api/admin/casos/zz_comillas")

    def test_dia_de_inicio_no_puede_superar_la_evolucion(self):
        ruta = "/api/admin/casos/zz_dias"
        self.cliente.post("/api/admin/casos", json={
            "caso_id": "zz_dias", "titulo": "x", "motivo": "y", "dias_evolucion": 3,
        })
        try:
            r = self.cliente.post(ruta + "/evidencias", json={
                "evidencia_id": "zz_tos", "tipo": "sintoma", "estado": "presente", "dia": 9,
            })
            self.assertEqual(r.status_code, 400)
            self.assertIn("evolución", r.get_json()["error"])
            r = self.cliente.post(ruta + "/evidencias", json={
                "evidencia_id": "zz_tos", "tipo": "sintoma", "estado": "presente", "dia": 2,
            })
            self.assertEqual(r.status_code, 201)
        finally:
            self.cliente.delete(ruta)

    def test_listas_demasiado_largas_se_rechazan(self):
        r = self.cliente.post("/api/admin/medicamentos", json={
            "med_id": "zz_largo", "nombre": "x", "principio_activo": "zz_p", "familia": "zz_f",
            "contraindicaciones": [f"c{i}" for i in range(100)],
        })
        self.assertEqual(r.status_code, 400)
        self.assertIn("máximo", r.get_json()["error"])

    def test_un_error_a_mitad_de_la_escritura_no_deja_datos_a_medias(self):
        servicio = self.app.extensions["admin"]
        original = servicio._agregar

        def falla_en_la_indicacion(predicado, *argumentos):
            if predicado == "indicacion":
                raise RuntimeError("fallo simulado de Prolog")
            return original(predicado, *argumentos)

        servicio._agregar = falla_en_la_indicacion
        try:
            r = self.cliente.post("/api/admin/medicamentos", json={
                "med_id": "zz_a_medias", "nombre": "x", "principio_activo": "zz_p",
                "familia": "zz_f", "indicaciones": ["dengue"],
            })
            self.assertEqual(r.status_code, 500)
            self.assertFalse(r.get_json()["ok"])
        finally:
            servicio._agregar = original
        self.assertEqual(self.cliente.get("/api/admin/medicamentos/zz_a_medias").status_code, 404)


if __name__ == "__main__":
    unittest.main()
