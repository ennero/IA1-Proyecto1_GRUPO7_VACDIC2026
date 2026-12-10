"""

Solo consulta hechos de la base de conocimiento (paciente, candidata, evidencia,
antecedente, declaracion, resultado_prueba, linea_temporal…) y resuelve los
textos legibles. NO contiene lógica de diagnóstico: eso vive en Prolog.

"""

EMISORES_VALIDOS = ("paciente", "familiar")


def _textos(prolog):
    """Diccionario Id -> texto legible (enfermedad/2 y texto/2; texto/2 gana)."""
    dicc = {}
    for fila in prolog.consultar("enfermedad(Id, Txt)"):
        dicc[str(fila["Id"])] = str(fila["Txt"])
    for fila in prolog.consultar("texto(Id, Txt)"):
        dicc[str(fila["Id"])] = str(fila["Txt"])
    return dicc


def _legible(dicc, ident):
    ident = str(ident)
    return dicc.get(ident, ident.replace("_", " ").capitalize())


def _primera(filas):
    return filas[0] if filas else None


def datos_paciente(prolog, caso_id):
    """Motivo de consulta y datos completos del paciente."""
    dicc = _textos(prolog)
    caso = _primera(prolog.consultar(f"caso({caso_id}, Titulo, Motivo, Dif)"))
    pac = _primera(
        prolog.consultar(f"paciente({caso_id}, Nombre, Edad, Peso, Sexo, Embarazo)")
    )
    dias = _primera(prolog.consultar(f"dias_evolucion({caso_id}, Dias)"))

    paciente = None
    if pac is not None:
        paciente = {
            "nombre": str(pac["Nombre"]),
            "edad": pac["Edad"],
            "peso_kg": pac["Peso"],
            "sexo": str(pac["Sexo"]),
            "embarazo": str(pac["Embarazo"]),
        }

    return {
        "caso_id": caso_id,
        "titulo": str(caso["Titulo"]) if caso else caso_id,
        "motivo": str(caso["Motivo"]) if caso else "",
        "dias_evolucion": dias["Dias"] if dias else None,
        "paciente": paciente,
        "alergias": [
            _legible(dicc, f["S"]) for f in prolog.consultar(f"alergia({caso_id}, S)")
        ],
        "enfermedades_cronicas": [
            _legible(dicc, f["E"])
            for f in prolog.consultar(f"enfermedad_cronica({caso_id}, E)")
        ],
        "tratamiento_actual": [
            _legible(dicc, f["P"])
            for f in prolog.consultar(f"tratamiento_actual({caso_id}, P)")
        ],
    }


def candidatas(prolog, caso_id):
    """Enfermedades candidatas del caso."""
    dicc = _textos(prolog)
    return [
        {"id": str(f["E"]), "texto": _legible(dicc, f["E"])}
        for f in prolog.consultar(f"candidata({caso_id}, E)")
    ]


def declaraciones(prolog, caso_id, emisor):
    """Lo que declara el paciente o un familiar al interrogarlo."""
    if emisor not in EMISORES_VALIDOS:
        return None
    dicc = _textos(prolog)
    return [
        {
            "id": str(f["DeclId"]),
            "sobre": str(f["Sobre"]),
            "valor": str(f["Valor"]),
            "texto": _legible(dicc, f["DeclId"]),
        }
        for f in prolog.consultar(
            f"declaracion({caso_id}, DeclId, {emisor}, Sobre, Valor)"
        )
    ]


def antecedentes(prolog, caso_id):
    """Antecedentes y factores de riesgo."""
    dicc = _textos(prolog)
    return [
        {"id": str(f["Id"]), "tipo": str(f["Tipo"]), "texto": _legible(dicc, f["Id"])}
        for f in prolog.consultar(f"antecedente({caso_id}, Id, Tipo)")
    ]


def examen(prolog, caso_id):
    """Síntomas y signos (evidencias de tipo sintoma o signo)."""
    dicc = _textos(prolog)
    hallazgos = []
    for f in prolog.consultar(f"evidencia({caso_id}, Id, Tipo, Estado)"):
        tipo = str(f["Tipo"])
        if tipo in ("sintoma", "signo"):
            hallazgos.append(
                {
                    "id": str(f["Id"]),
                    "tipo": tipo,
                    "estado": str(f["Estado"]),
                    "texto": _legible(dicc, f["Id"]),
                }
            )
    return hallazgos


def pruebas(prolog, caso_id):
    """Pruebas disponibles (evidencias de tipo prueba)."""
    dicc = _textos(prolog)
    return [
        {"id": str(f["Id"]), "estado": str(f["Estado"]), "texto": _legible(dicc, f["Id"])}
        for f in prolog.consultar(f"evidencia({caso_id}, Id, prueba, Estado)")
    ]


def resultado_prueba(prolog, caso_id, prueba_id):
    """Resultado de una prueba solicitada; None si la prueba no existe en el caso."""
    if prueba_id not in {p["id"] for p in pruebas(prolog, caso_id)}:
        return None
    dicc = _textos(prolog)
    fila = _primera(
        prolog.consultar(f"resultado_prueba({caso_id}, {prueba_id}, Texto)")
    )
    return {
        "prueba_id": prueba_id,
        "texto": _legible(dicc, prueba_id),
        "resultado": str(fila["Texto"]) if fila else "Sin resultado registrado.",
    }


def linea_temporal(prolog, caso_id):
    """Evidencias ordenadas por día de inicio (predicado inferido linea_temporal/2)."""
    dicc = _textos(prolog)
    fila = _primera(prolog.consultar(f"linea_temporal({caso_id}, Lista)"))
    if not fila:
        return []
    temporal = []
    for ident in fila["Lista"]:
        ident = str(ident)
        dia = _primera(prolog.consultar(f"inicio_evidencia({caso_id}, {ident}, Dia)"))
        temporal.append(
            {
                "id": ident,
                "texto": _legible(dicc, ident),
                "dia": dia["Dia"] if dia else None,
            }
        )
    return temporal
