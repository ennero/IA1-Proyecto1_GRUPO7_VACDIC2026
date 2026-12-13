"""
Pruebas de la página dedicada del informe final 

Corren contra el servidor vivo. Verifican que la ruta web responda HTML con las secciones obligatorias del
informe 
"""

import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def _base():
    return f"http://127.0.0.1:{os.environ.get('PORT', '5000')}"


def _get_html(ruta):
    req = Request(_base() + ruta, method="GET")
    try:
        with urlopen(req, timeout=5) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read().decode("utf-8")
    except HTTPError as exc:
        return exc.code, exc.headers.get("Content-Type", ""), exc.read().decode("utf-8")


def _nueva_consulta(caso_id):
    datos = json.dumps({"caso_id": caso_id}).encode("utf-8")
    req = Request(
        _base() + "/api/consultas", data=datos,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urlopen(req, timeout=5) as r:
        return json.load(r)["data"]["consulta_id"]


class InformePaginaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.consulta = _nueva_consulta("caso_respiratorio")
        req = Request(
            _base() + f"/api/consultas/{cls.consulta}/diagnostico",
            data=json.dumps({"enfermedad": "rinitis_alergica"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST",
        )
        with urlopen(req, timeout=5) as respuesta:
            if not json.load(respuesta)["ok"]:
                raise AssertionError("No se pudo completar la consulta")

    def test_pagina_informe_responde_html(self):
        status, tipo, cuerpo = _get_html(f"/consulta/{self.consulta}/informe")
        self.assertEqual(status, 200)
        self.assertIn("text/html", tipo)
        self.assertIn("Informe de caso", cuerpo)

    def test_pagina_informe_incluye_secciones_obligatorias(self):
        _, _, cuerpo = _get_html(f"/consulta/{self.consulta}/informe")
        # Requisitos del enunciado: diagnóstico, tratamiento, medicamentos
        # descartados y reglas activadas.
        self.assertIn("Paciente", cuerpo)
        self.assertIn("Diagnóstico", cuerpo)
        self.assertIn("Tratamiento recomendado", cuerpo)
        self.assertIn("Medicamentos descartados", cuerpo)
        self.assertIn("reglas activadas", cuerpo)
        # El diagnóstico del sistema (dato real de Prolog) debe aparecer.
        self.assertIn("rinitis", cuerpo.lower())
        # Aviso académico visible.
        self.assertIn("fines exclusivamente académicos", cuerpo)

    def test_pagina_informe_consulta_inexistente(self):
        status, _, _ = _get_html("/consulta/999999/informe")
        self.assertEqual(status, 404)

    def test_consulta_muestra_etapas_y_respeta_estado_del_informe(self):
        consulta = _nueva_consulta("caso_fiebre")
        status, _, html = _get_html(f"/consulta/{consulta}")
        self.assertEqual(status, 200)
        self.assertIn('aria-controls="etapa-investigar" aria-pressed="true"', html)
        self.assertIn('id="etapa-analizar" hidden', html)
        enlace = f'href="/consulta/{consulta}/informe"'
        self.assertIn(enlace, html)
        self.assertEqual(
            enlace + " hidden" in html,
            'id="estado-consulta">investigación en curso' in html,
        )


if __name__ == "__main__":
    unittest.main()
