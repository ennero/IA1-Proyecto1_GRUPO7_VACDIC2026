"""Regresión de la vista al retomar un caso, sin modificar consultas reales."""
import json
import tempfile
import unittest
from pathlib import Path

from app import create_app
from app.admin import ErrorAdmin, MAX_CASOS
from app.portadas import GENERICAS, PORTADAS, archivo, sugerir


class TableroTest(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.app = create_app({
            "DATABASE_URL": None,
            "ADMIN_STORE_PATH": str(Path(temporal.name) / "datos.json"),
        })
        self.cliente = self.app.test_client()

    def tablero(self, consulta):
        pagina = self.cliente.get(f"/consulta/{consulta}").get_data(as_text=True)
        contenido = pagina.split('id="tablero-inicial" type="application/json">')[1]
        return json.loads(contenido.split("</script>")[0])

    def test_reabrir_conserva_orden_y_resultados_sin_duplicar_acciones(self):
        repo = self.app.extensions["consultas"]
        consulta = repo.crear("caso_respiratorio")
        base = f"/api/consultas/{consulta}"
        self.cliente.get(base + "/examen")
        self.cliente.post(base + "/interrogar", json={"emisor": "familiar"})
        self.cliente.post(base + "/pruebas", json={"prueba_id": "oximetria_normal"})
        self.cliente.get(base + "/examen")
        self.cliente.get(base + "/cartas/diagnostico")
        self.assertIsNone(self.tablero(consulta)["veredicto"])
        self.cliente.post(base + "/diagnostico", json={"enfermedad": "rinitis_alergica"})
        entradas = repo.bitacora(consulta)
        tablero = self.tablero(consulta)
        self.assertEqual([a for a, _ in tablero["cartas"]],
                         ["examen", "interrogar-familiar", "pruebas", "diagnostico"])
        self.assertTrue(tablero["resultados"]["oximetria_normal"])
        self.assertTrue(tablero["veredicto"]["acierto"])
        self.assertEqual(repo.bitacora(consulta), entradas)
        self.assertEqual(self.tablero(repo.crear("caso_fiebre"))["cartas"], [])

    def test_portadas_validas_y_persistentes(self):
        admin = self.app.extensions["admin"]
        self.assertEqual(len(PORTADAS), 50)
        for clave in PORTADAS:
            self.assertTrue((Path(self.app.static_folder) / archivo(clave)).is_file())
        datos = {"titulo": "Tos", "motivo": "Prueba", "portada": "02"}
        try:
            admin.crear_caso(dict(datos, caso_id="zz_portada_test"))
            admin._portadas.clear()
            admin.restaurar()
            self.assertEqual(admin.portada("zz_portada_test"), "02")
            self.assertEqual(admin.archivo_portada("zz_portada_test"), "img/portadas/02.webp")
            self.assertNotIn('data-caso="zz_portada_test"', self.cliente.get("/").get_data(as_text=True))
        finally:
            if admin._caso_existe("zz_portada_test"):
                admin.eliminar_caso("zz_portada_test")

    def test_portada_repetida_se_rechaza_y_se_libera_al_eliminar(self):
        admin = self.app.extensions["admin"]
        datos = {"titulo": "Feibre", "motivo": "Prueba"}
        ids = ("zz_portada_a", "zz_portada_b")
        try:
            caso = admin.crear_caso(dict(datos, caso_id=ids[0]))
            self.assertEqual(caso["portada"], "11")
            with self.assertRaisesRegex(ErrorAdmin, "ya utiliza"):
                admin.crear_caso(dict(datos, caso_id=ids[1], portada="11"))
            otro = admin.crear_caso(dict(datos, caso_id=ids[1]))
            self.assertIn(otro["portada"], GENERICAS)
            admin.eliminar_caso(ids[0])
            self.assertEqual(admin.sugerir_portada("Fiebre")["id"], "11")
        finally:
            for caso_id in ids:
                if admin._caso_existe(caso_id):
                    admin.eliminar_caso(caso_id)


class SugerenciasTest(unittest.TestCase):
    def test_tildes_plurales_y_errores(self):
        for titulo, clave in [
            ("Dolor de cabesa", "01"), ("FIEVRE", "11"), ("Feibre", "11"),
            ("Dolor de oíod", "07"), ("Estornudos", "19"), ("Náuseas", "14"),
            ("Estómago", "12"), ("Feibre y tos", "02"),
        ]:
            with self.subTest(titulo=titulo):
                self.assertEqual(sugerir(titulo, set()), clave)

    def test_caben_todos_los_casos_sin_repetir_escenas(self):
        usadas = set()
        for _ in range(MAX_CASOS):
            clave = sugerir("Expediente sin identificar", usadas)
            self.assertIn(clave, GENERICAS)
            self.assertNotIn(clave, usadas)
            usadas.add(clave)
