"""
Pruebas de la parte de investigación del módulo de consulta 

"""

import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def _base():
    return f"http://127.0.0.1:{os.environ.get('PORT', '5000')}"


def _get(ruta):
    try:
        with urlopen(_base() + ruta, timeout=5) as r:
            return r.status, json.load(r)
    except HTTPError as exc:
        return exc.code, json.load(exc)


def _post(ruta, cuerpo):
    datos = json.dumps(cuerpo).encode("utf-8")
    req = Request(
        _base() + ruta, data=datos,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    try:
        with urlopen(req, timeout=5) as r:
            return r.status, json.load(r)
    except HTTPError as exc:
        return exc.code, json.load(exc)


def _nueva_consulta(caso_id="caso_respiratorio"):
    _, cuerpo = _post("/api/consultas", {"caso_id": caso_id})
    return cuerpo["data"]["consulta_id"]


class InvestigacionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.id = _nueva_consulta()

    def test_datos_paciente(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}")
        self.assertTrue(cuerpo["ok"])
        paciente = cuerpo["data"]["paciente"]
        self.assertEqual(paciente["nombre"], "Lucía Robles")
        self.assertEqual(paciente["edad"], 27)

    def test_candidatas(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/candidatas")
        self.assertTrue(cuerpo["ok"])
        ids = {c["id"] for c in cuerpo["data"]}
        self.assertIn("rinitis_alergica", ids)
        self.assertGreaterEqual(len(ids), 4)

    def test_interrogar_paciente(self):
        _, cuerpo = _post(f"/api/consultas/{self.id}/interrogar", {"emisor": "paciente"})
        self.assertTrue(cuerpo["ok"])
        self.assertTrue(cuerpo["data"])
        for decl in cuerpo["data"]:
            self.assertIn(decl["valor"], ("si", "no"))
            self.assertIn("texto", decl)

    def test_interrogar_emisor_invalido(self):
        _, cuerpo = _post(f"/api/consultas/{self.id}/interrogar", {"emisor": "vecino"})
        self.assertFalse(cuerpo["ok"])

    def test_antecedentes(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/antecedentes")
        self.assertTrue(cuerpo["ok"])
        self.assertGreaterEqual(len(cuerpo["data"]), 5)

    def test_examen_solo_sintomas_y_signos(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/examen")
        self.assertTrue(cuerpo["ok"])
        tipos = {e["tipo"] for e in cuerpo["data"]}
        self.assertTrue(tipos.issubset({"sintoma", "signo"}))
        ids = {e["id"] for e in cuerpo["data"]}
        self.assertIn("estornudos", ids)

    def test_pruebas_y_solicitud(self):
        _, listado = _get(f"/api/consultas/{self.id}/pruebas")
        self.assertTrue(listado["ok"])
        ids = {p["id"] for p in listado["data"]}
        self.assertIn("oximetria_normal", ids)

        _, res = _post(f"/api/consultas/{self.id}/pruebas", {"prueba_id": "oximetria_normal"})
        self.assertTrue(res["ok"])
        self.assertIn("Saturación", res["data"]["resultado"])

    def test_solicitar_prueba_inexistente(self):
        status, cuerpo = _post(
            f"/api/consultas/{self.id}/pruebas", {"prueba_id": "prueba_falsa"}
        )
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])

    def test_linea_temporal_ordenada(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/linea-temporal")
        self.assertTrue(cuerpo["ok"])
        self.assertTrue(cuerpo["data"])
        self.assertEqual(cuerpo["data"][0]["id"], "estornudos")
        self.assertEqual(cuerpo["data"][0]["dia"], 1)

    def test_consulta_inexistente(self):
        status, cuerpo = _get("/api/consultas/999999")
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])


if __name__ == "__main__":
    unittest.main()
