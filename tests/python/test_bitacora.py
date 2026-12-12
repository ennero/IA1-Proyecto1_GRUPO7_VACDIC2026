"""
Pruebas de la bitácora de consulta (T3.5).

Corren contra el servidor vivo. Cada acción del usuario debe quedar registrada
con su nombre (sección 4.5), su detalle y su fecha. La bitácora persiste en
PostgreSQL cuando hay DATABASE_URL, así que puede acumular entradas entre
corridas: las aserciones comprueban presencia, no cantidades exactas.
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


def _nueva_consulta(caso_id):
    _, cuerpo = _post("/api/consultas", {"caso_id": caso_id})
    return cuerpo["data"]["consulta_id"]


class BitacoraTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.id = _nueva_consulta("caso_respiratorio")
        # El servidor reutiliza la consulta si ya se abrió desde el navegador.
        _, previa = _get(f"/api/consultas/{cls.id}/bitacora")
        cls.inicio = len(previa["data"])
        # Genera varias acciones para que queden registradas en la bitácora.
        _post(f"/api/consultas/{cls.id}/interrogar", {"emisor": "paciente"})
        _get(f"/api/consultas/{cls.id}/examen")
        _post(f"/api/consultas/{cls.id}/pruebas", {"prueba_id": "oximetria_normal"})
        _post(f"/api/consultas/{cls.id}/diagnostico", {"enfermedad": "rinitis_alergica"})

    def test_registra_las_acciones(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/bitacora")
        self.assertTrue(cuerpo["ok"])
        acciones = [e["accion"] for e in cuerpo["data"][self.inicio:]]
        for esperada in ("interrogar", "examen", "solicitar_prueba", "diagnostico"):
            self.assertIn(esperada, acciones)

    def test_guarda_el_detalle(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/bitacora")
        por_accion = {}
        for e in cuerpo["data"][self.inicio:]:
            por_accion.setdefault(e["accion"], e)
        self.assertEqual(por_accion["interrogar"]["detalle"], "paciente")
        self.assertEqual(por_accion["solicitar_prueba"]["detalle"], "oximetria_normal")
        self.assertEqual(por_accion["diagnostico"]["detalle"], "rinitis_alergica")

    def test_cada_entrada_tiene_fecha(self):
        _, cuerpo = _get(f"/api/consultas/{self.id}/bitacora")
        self.assertTrue(cuerpo["data"][self.inicio:])
        for e in cuerpo["data"][self.inicio:]:
            self.assertIn("fecha_hora", e)
            self.assertTrue(e["fecha_hora"])

    def test_bitacora_consulta_inexistente(self):
        status, cuerpo = _get("/api/consultas/999999/bitacora")
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])


if __name__ == "__main__":
    unittest.main()
