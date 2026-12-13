"""
Pruebas de la parte de análisis del módulo de consulta 

Corren contra el servidor vivo. Usan caso_respiratorio
para las vistas de solo lectura y caso_digestivo para la emisión del diagnóstico y
el aviso de referencia, de modo que no alteran el estado que esperan otras pruebas
(caso_fiebre se mantiene intacto).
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


class AnalisisTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resp = _nueva_consulta("caso_respiratorio")
        cls.dig = _nueva_consulta("caso_digestivo")

    def test_probabilidades_ordenadas_con_mas_probable(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/probabilidades")
        self.assertTrue(cuerpo["ok"])
        datos = cuerpo["data"]
        self.assertTrue(datos)
        # Ordenadas de mayor a menor puntaje.
        puntajes = [d["puntaje"] for d in datos]
        self.assertEqual(puntajes, sorted(puntajes, reverse=True))
        # El primero es el más probable: rinitis alérgica.
        self.assertEqual(datos[0]["id"], "rinitis_alergica")
        self.assertTrue(datos[0]["es_mas_probable"])
        self.assertEqual(datos[0]["nivel"], "alta")

    def test_criterios_marca_cumplimiento(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/criterios")
        self.assertTrue(cuerpo["ok"])
        por_id = {c["id"]: c for c in cuerpo["data"]}
        self.assertIn("rinitis_alergica", por_id)
        self.assertTrue(por_id["rinitis_alergica"]["cumple"])
        self.assertIsNotNone(por_id["rinitis_alergica"]["minimo"])

    def test_exclusiones_por_evidencia(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/exclusiones")
        self.assertTrue(cuerpo["ok"])
        pares = {(x["enfermedad_id"], x["evidencia_id"]) for x in cuerpo["data"]}
        self.assertIn(("bronquitis", "tos"), pares)

    def test_contradicciones_declaraciones_y_evidencia(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/contradicciones")
        self.assertTrue(cuerpo["ok"])
        tipos = {x["tipo"] for x in cuerpo["data"]}
        self.assertIn("declaraciones", tipos)
        self.assertIn("evidencia", tipos)

    def test_pista_del_sistema(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/pista")
        self.assertTrue(cuerpo["ok"])
        self.assertIn("polen", cuerpo["data"]["pista"])

    def test_explicacion_resuelve_textos_de_reglas(self):
        _, cuerpo = _get(f"/api/consultas/{self.resp}/explicacion")
        self.assertTrue(cuerpo["ok"])
        por_concl = {e["conclusion_id"]: e for e in cuerpo["data"]}
        self.assertIn("rinitis_alergica", por_concl)
        reglas = por_concl["rinitis_alergica"]["reglas"]
        self.assertTrue(reglas)
        # El texto de la regla debe estar resuelto, no ser solo el id.
        self.assertNotEqual(reglas[0]["texto"], reglas[0]["id"])

    def test_tratamiento_con_referencia(self):
        _, cuerpo = _get(f"/api/consultas/{self.dig}/tratamiento")
        self.assertTrue(cuerpo["ok"])
        datos = cuerpo["data"]
        self.assertTrue(datos["requiere_referencia"])
        ids = {m["id"] for m in datos["recomendados"]}
        self.assertIn("paromomicina_250", ids)

    def test_emitir_diagnostico_acierto_y_estado(self):
        _, cuerpo = _post(
            f"/api/consultas/{self.dig}/diagnostico", {"enfermedad": "amebiasis"}
        )
        self.assertTrue(cuerpo["ok"])
        self.assertTrue(cuerpo["data"]["acierto"])
        self.assertEqual(cuerpo["data"]["diagnostico_sistema"]["id"], "amebiasis")

        _, lista = _get("/api/consultas")
        por_id = {c["consulta_id"]: c for c in lista["data"]}
        self.assertEqual(por_id[self.dig]["estado"], "completada")

    def test_tratamiento_respiratorio_excluye_alergia_e_interaccion(self):
        status, cuerpo = _get(f"/api/consultas/{self.resp}/tratamiento")
        self.assertEqual(status, 200)
        self.assertTrue(cuerpo["ok"])
        datos = cuerpo["data"]
        descartados = {
            (fila["medicamento"]["id"], fila["motivo"]): fila["alternativa"]
            for fila in datos["descartados"]
        }
        self.assertEqual(descartados[("loratadina_10", "alergia")]["id"], "cetirizina_10")
        self.assertIn(("pseudoefedrina_60", "interaccion"), descartados)
        recomendados = {med["id"] for med in datos["recomendados"]}
        self.assertTrue({"loratadina_10", "pseudoefedrina_60"}.isdisjoint(recomendados))

    def test_informe_devuelve_resultado_para_los_tres_casos(self):
        for caso, diagnostico in (
            ("caso_fiebre", "influenza"),
            ("caso_digestivo", "amebiasis"),
            ("caso_respiratorio", "rinitis_alergica"),
        ):
            with self.subTest(caso=caso):
                consulta = _nueva_consulta(caso)
                status, _ = _post(f"/api/consultas/{consulta}/diagnostico", {"enfermedad": diagnostico})
                self.assertEqual(status, 200)
                status, cuerpo = _get(f"/api/consultas/{consulta}/informe")
                self.assertEqual(status, 200)
                self.assertTrue(cuerpo["ok"])
                informe = cuerpo["data"]
                self.assertEqual(informe["diagnostico_sistema"]["id"], diagnostico)
                self.assertEqual(informe["probabilidades"][0]["id"], diagnostico)
                self.assertTrue(informe["explicacion"])
                self.assertEqual(informe["diagnostico_usuario"]["id"], diagnostico)

    def test_complicaciones_tras_emitir_diagnostico(self):
        esperadas = {"absceso_hepatico_amebiano", "colitis_fulminante"}
        _, cuerpo = _post(
            f"/api/consultas/{self.dig}/diagnostico", {"enfermedad": "amebiasis"}
        )
        veredicto = cuerpo["data"]["complicaciones"]
        self.assertEqual({c["id"] for c in veredicto}, esperadas)
        # Con texto legible, no solo el identificador.
        self.assertTrue(all(c["texto"] != c["id"] for c in veredicto))

        _, cuerpo = _get(f"/api/consultas/{self.dig}/informe")
        self.assertEqual({c["id"] for c in cuerpo["data"]["complicaciones"]}, esperadas)

    def test_emitir_diagnostico_no_candidato_falla(self):
        status, cuerpo = _post(
            f"/api/consultas/{self.dig}/diagnostico", {"enfermedad": "dengue"}
        )
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])

    def test_informe_incluye_diagnostico_usuario(self):
        _post(f"/api/consultas/{self.dig}/diagnostico", {"enfermedad": "amebiasis"})
        _, cuerpo = _get(f"/api/consultas/{self.dig}/informe")
        self.assertTrue(cuerpo["ok"])
        self.assertEqual(cuerpo["data"]["diagnostico_usuario"]["id"], "amebiasis")
        self.assertTrue(cuerpo["data"]["acierto"])
        self.assertIn("paciente", cuerpo["data"])

    def test_analisis_consulta_inexistente(self):
        status, cuerpo = _get("/api/consultas/999999/probabilidades")
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])


if __name__ == "__main__":
    unittest.main()
