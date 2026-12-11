"""Imprime el estado de la consulta que deja preparada test_bitacora."""

import json
import os
from urllib.request import urlopen


def consultar(ruta):
    puerto = os.environ.get("PORT", "5000")
    with urlopen(f"http://127.0.0.1:{puerto}{ruta}", timeout=5) as respuesta:
        return json.load(respuesta)["data"]


if __name__ == "__main__":
    consulta = next(
        fila
        for fila in consultar("/api/consultas")
        if fila["caso_id"] == "caso_respiratorio"
    )
    bitacora = consultar(f"/api/consultas/{consulta['consulta_id']}/bitacora")
    if consulta["estado"] != "completada" or not bitacora:
        raise SystemExit("La consulta de prueba requiere diagnóstico y bitácora.")
    print(json.dumps({"consulta": consulta, "bitacora": bitacora}, sort_keys=True))
