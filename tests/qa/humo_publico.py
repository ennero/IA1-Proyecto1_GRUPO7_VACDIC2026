"""Verifica por HTTP la versión del tablero sin crear ni modificar consultas."""

import argparse
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import urlopen

STATIC = Path(__file__).resolve().parents[2] / "app" / "static"
CASOS = {"caso_fiebre", "caso_respiratorio", "caso_digestivo"}


def comprobar(base):
    def leer(ruta):
        with urlopen(base + ruta, timeout=15) as respuesta:
            if respuesta.status != 200 or not respuesta.url.startswith(base + "/"):
                raise RuntimeError(f"Respuesta inesperada para {ruta}")
            return respuesta.read()

    def registros(ruta):
        datos = json.loads(leer(ruta))
        if datos.get("ok") is not True or not isinstance(datos.get("data"), list):
            raise RuntimeError(f"Respuesta inválida de {ruta}")
        return datos["data"]

    if json.loads(leer("/health")).get("status") != "ok":
        raise RuntimeError("Servicio sin salud")
    casos = registros("/api/casos")
    inicio = leer("/").decode()
    if not CASOS.issubset({c["caso_id"] for c in casos}):
        raise RuntimeError("Faltan casos de la entrega")
    if 'id="caso-aleatorio"' not in inicio or any(f'data-caso="{c}"' not in inicio for c in CASOS):
        raise RuntimeError("El archivo de casos está incompleto")
    consultas = registros("/api/consultas")
    if b"<h1>Mis consultas</h1>" not in leer("/mis-consultas"):
        raise RuntimeError("Falta el historial")
    if consultas:
        ruta = f'/consulta/{int(consultas[0]["consulta_id"])}'
        if b'class="placa-tablero"' not in leer(ruta):
            raise RuntimeError("Falta el tablero de pistas")
    print(f"Salud, archivo e historial correctos. Consultas disponibles {len(consultas)}")
    for archivo in ("css/consulta.css", "js/consulta.js", "img/corcho.svg"):
        if leer("/static/" + archivo) != (STATIC / archivo).read_bytes():
            raise RuntimeError(f"El recurso {archivo} difiere del commit probado")
    print("Estilos, lógica y textura del tablero coinciden con la versión probada")
    if b'id="clave"' not in leer("/admin"):
        raise RuntimeError("Se esperaba el formulario de acceso")
    try:
        leer("/api/admin/casos")
    except HTTPError as error:
        if error.code != 401:
            raise
    else:
        raise RuntimeError("La API de administración permitió acceso sin sesión")
    print("Administración requiere iniciar sesión")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    args = parser.parse_args()
    url = urlparse(args.url)
    if url.scheme != "https" and not (url.scheme == "http" and url.hostname == "127.0.0.1"):
        parser.error("Usa HTTPS o un servidor de pruebas local en 127.0.0.1")
    comprobar(args.url.rstrip("/"))
