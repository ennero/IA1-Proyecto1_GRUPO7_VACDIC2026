"""Regresión de la vista al retomar un caso, sin modificar consultas reales."""
import json
import tempfile
import unittest
from pathlib import Path

from app import create_app
from app.portadas import PORTADAS, archivo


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
        self.assertEqual(len(PORTADAS), 20)
        for clave in PORTADAS:
            self.assertTrue((Path(self.app.static_folder) / archivo(clave)).is_file())
        datos = {"titulo": "Tos", "motivo": "Prueba", "portada": "02"}
        try:
            admin.crear_caso(dict(datos, caso_id="zz_portada_test"))
            admin._portadas.clear()
            admin.restaurar()
            self.assertEqual(admin.portada("zz_portada_test"), "02")
            self.assertIn("portadas/02.webp", self.cliente.get("/").get_data(as_text=True))
        finally:
            if admin._caso_existe("zz_portada_test"):
                admin.eliminar_caso("zz_portada_test")
