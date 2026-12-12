"""
Pruebas de la pantalla de inicio y de la API de casos/consultas (T3.2).

"""

import json
import os
import unittest
from html.parser import HTMLParser
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def _base():
    return f"http://127.0.0.1:{os.environ.get('PORT', '5000')}"


def _get_json(ruta):
    with urlopen(_base() + ruta, timeout=5) as respuesta:
        return respuesta.status, json.load(respuesta)


def _post_json(ruta, cuerpo):
    datos = json.dumps(cuerpo).encode("utf-8")
    peticion = Request(
        _base() + ruta,
        data=datos,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(peticion, timeout=5) as respuesta:
            return respuesta.status, json.load(respuesta)
    except HTTPError as exc:
        return exc.code, json.load(exc)


class RecursosPagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.recursos = set()
        self.retratos = []

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if tag not in ("link", "img", "script"):
            return
        ruta = atributos.get("href" if tag == "link" else "src")
        if ruta:
            self.recursos.add(ruta)
        if tag == "img" and atributos.get("class") == "retrato":
            self.retratos.append(ruta)


class PantallaInicioTest(unittest.TestCase):
    def test_cartas_y_recursos_del_archivo(self):
        pagina = RecursosPagina()
        with urlopen(_base() + "/", timeout=5) as respuesta:
            pagina.feed(respuesta.read().decode("utf-8"))
        self.assertEqual(len(set(pagina.retratos)), 3)
        self.assertIn("/static/js/inicio.js", pagina.recursos)
        for ruta in pagina.recursos:
            with self.subTest(ruta=ruta):
                self.assertTrue(ruta.startswith("/static/"))
                with urlopen(_base() + ruta, timeout=5) as recurso:
                    self.assertTrue(recurso.read())
                    if ruta in pagina.retratos:
                        self.assertEqual(recurso.headers.get_content_type(), "image/webp")

    def test_icono_de_pestana_existe(self):
        with urlopen(_base() + "/", timeout=5) as respuesta:
            html = respuesta.read().decode("utf-8")
        self.assertIn('rel="icon" type="image/png"', html)
        with urlopen(_base() + "/static/favicon.png", timeout=5) as respuesta:
            self.assertEqual(respuesta.headers.get_content_type(), "image/png")
            self.assertEqual(respuesta.read(8), b"\x89PNG\r\n\x1a\n")

    def test_inicio_responde_con_aviso_academico_y_casos(self):
        with urlopen(_base() + "/", timeout=5) as respuesta:
            self.assertEqual(respuesta.status, 200)
            html = respuesta.read().decode("utf-8")
        self.assertIn("académico", html)
        self.assertIn("Fiebre y dolor de cuerpo", html)

    def test_api_casos_lista_los_tres_con_dificultad(self):
        status, cuerpo = _get_json("/api/casos")
        self.assertEqual(status, 200)
        self.assertTrue(cuerpo["ok"])
        por_id = {caso["caso_id"]: caso for caso in cuerpo["data"]}
        self.assertEqual(
            set(por_id),
            {"caso_fiebre", "caso_digestivo", "caso_respiratorio"},
        )
        for caso in cuerpo["data"]:
            self.assertIn("nombre", caso)
            self.assertIn("motivo", caso)
            self.assertIn("dificultad", caso)


class ConsultasTest(unittest.TestCase):
    def test_iniciar_consulta_devuelve_id_y_aparece_en_la_lista(self):
        status, cuerpo = _post_json("/api/consultas", {"caso_id": "caso_fiebre"})
        self.assertIn(status, (200, 201))
        self.assertTrue(cuerpo["ok"])
        consulta_id = cuerpo["data"]["consulta_id"]
        self.assertIsNotNone(consulta_id)

        _, lista = _get_json("/api/consultas")
        self.assertTrue(lista["ok"])
        por_id = {c["consulta_id"]: c for c in lista["data"]}
        self.assertIn(consulta_id, por_id)
        self.assertEqual(por_id[consulta_id]["caso_id"], "caso_fiebre")
        # Con persistencia (T3.5) el caso puede venir de una corrida anterior;
        # basta con que el estado sea uno válido.
        self.assertIn(por_id[consulta_id]["estado"], ("iniciada", "completada"))

    def test_reiniciar_mismo_caso_reusa_la_consulta(self):
        _, a = _post_json("/api/consultas", {"caso_id": "caso_digestivo"})
        _, b = _post_json("/api/consultas", {"caso_id": "caso_digestivo"})
        self.assertEqual(a["data"]["consulta_id"], b["data"]["consulta_id"])

    def test_iniciar_consulta_sin_caso_id_falla(self):
        _, cuerpo = _post_json("/api/consultas", {})
        self.assertFalse(cuerpo["ok"])

    def test_iniciar_consulta_con_caso_inexistente_falla(self):
        status, cuerpo = _post_json("/api/consultas", {"caso_id": "caso_inexistente"})
        self.assertEqual(status, 404)
        self.assertFalse(cuerpo["ok"])


if __name__ == "__main__":
    unittest.main()
