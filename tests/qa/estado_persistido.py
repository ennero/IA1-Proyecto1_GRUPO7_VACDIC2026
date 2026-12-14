"""Comprueba la consulta y un caso administrativo en la base aislada de CI."""

import argparse
import base64
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

CASO_QA = "zz_persistencia_ci"


def consultar(ruta, *, metodo="GET", datos=None, admin=False):
    puerto = os.environ.get("PORT", "5000")
    cabeceras = {}
    if admin:
        usuario = os.environ["ADMIN_USER"]
        clave = os.environ["ADMIN_PASSWORD"]
        credencial = base64.b64encode(f"{usuario}:{clave}".encode()).decode()
        cabeceras["Authorization"] = f"Basic {credencial}"
    if datos is not None:
        cabeceras["Content-Type"] = "application/json"
        datos = json.dumps(datos).encode()
    peticion = Request(f"http://127.0.0.1:{puerto}{ruta}", datos, cabeceras, method=metodo)
    with urlopen(peticion, timeout=5) as respuesta:
        return json.load(respuesta)["data"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preparar", action="store_true")
    preparar = parser.parse_args().preparar
    ruta_casos = "/api/admin/casos"
    ruta_caso = f"{ruta_casos}/{CASO_QA}"
    if preparar:
        datos = {"titulo": "Caso de prueba", "motivo": "Persistencia de QA", "dificultad": "basico", "dias_evolucion": 4}
        consultar(ruta_casos, metodo="POST", datos={**datos, "caso_id": CASO_QA}, admin=True)
        consultar(ruta_caso, metodo="PUT", datos={**datos, "titulo": "Caso editado"}, admin=True)
    caso = consultar(ruta_caso, admin=True)
    if caso["titulo"] != "Caso editado":
        raise SystemExit("La edición administrativa no se conservó.")
    carpeta = Path(os.environ.get("PROLOG_EXPORT_DIR", "/tmp/logic-detective-casos"))
    archivo = carpeta / f"{CASO_QA}.pl"
    if "Caso editado" not in archivo.read_text(encoding="utf-8"):
        raise SystemExit("El expediente Prolog no corresponde al caso editado.")
    consulta = next(
        fila
        for fila in consultar("/api/consultas")
        if fila["caso_id"] == "caso_respiratorio"
    )
    bitacora = consultar(f"/api/consultas/{consulta['consulta_id']}/bitacora")
    if consulta["estado"] != "completada" or not bitacora:
        raise SystemExit("La consulta de prueba requiere diagnóstico y bitácora.")
    print(json.dumps({"consulta": consulta, "bitacora": bitacora, "caso": caso}, sort_keys=True))
