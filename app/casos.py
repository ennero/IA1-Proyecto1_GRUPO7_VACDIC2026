

_NIVELES = {
    "basico": (0, "Básico"),
    "intermedio": (1, "Intermedio"),
    "avanzado": (2, "Avanzado"),
}


def listar_casos(prolog):
    """Devuelve los casos disponibles ordenados por dificultad.

    Cada caso es un diccionario con tipos simples (texto), listo para JSON o
    para la plantilla.
    """
    filas = prolog.consultar("caso(Id, Nombre, Motivo, Dificultad)")
    casos = []
    for fila in filas:
        dificultad = str(fila["Dificultad"])
        _orden, etiqueta = _NIVELES.get(dificultad, (99, dificultad.capitalize()))
        casos.append(
            {
                "caso_id": str(fila["Id"]),
                "nombre": str(fila["Nombre"]),
                "motivo": str(fila["Motivo"]),
                "dificultad": dificultad,
                "dificultad_texto": etiqueta,
            }
        )
    casos.sort(key=lambda caso: _NIVELES.get(caso["dificultad"], (99, ""))[0])
    return casos


def ids_de_casos(prolog):
    """Conjunto de identificadores de caso válidos (para validar entradas)."""
    return {caso["caso_id"] for caso in listar_casos(prolog)}
