"""
Módulo de consulta

Consume los predicados inferidos de Prolog (probabilidad, criterios mínimos,
exclusiones, contradicciones, alarmas, tratamiento seguro, explicación lógica y
diagnóstico más probable) y los formatea a tipos simples para la API y la UI.

"""

from . import investigacion
from .investigacion import _legible, _primera, _textos


def _medicamentos(prolog):
    """MedId -> {id, nombre, principio_activo, familia, dosis}."""
    meds = {}
    for f in prolog.consultar("medicamento(Id, Nombre, Principio, Familia)"):
        meds[str(f["Id"])] = {
            "id": str(f["Id"]),
            "nombre": str(f["Nombre"]),
            "principio_activo": str(f["Principio"]),
            "familia": str(f["Familia"]),
            "dosis": None,
        }
    for f in prolog.consultar("dosis_referencia(Id, Texto)"):
        mid = str(f["Id"])
        if mid in meds:
            meds[mid]["dosis"] = str(f["Texto"])
    return meds


def candidatas_ids(prolog, caso_id):
    """Conjunto de identificadores de enfermedades candidatas del caso."""
    return {str(f["E"]) for f in prolog.consultar(f"candidata({caso_id}, E)")}


def probabilidades(prolog, caso_id):
    """Nivel de probabilidad de cada diagnóstico, ordenado de mayor a menor."""
    dicc = _textos(prolog)
    mas_probable = {
        str(f["E"])
        for f in prolog.consultar(f"diagnostico_mas_probable({caso_id}, E)")
    }
    filas = []
    for f in prolog.consultar(f"probabilidad({caso_id}, E, Nivel, Puntaje)"):
        eid = str(f["E"])
        filas.append(
            {
                "id": eid,
                "texto": _legible(dicc, eid),
                "nivel": str(f["Nivel"]),
                "puntaje": f["Puntaje"],
                "es_mas_probable": eid in mas_probable,
            }
        )
    filas.sort(key=lambda x: x["puntaje"], reverse=True)
    return filas


def criterios(prolog, caso_id):
    """Para cada candidata: criterio mínimo, si lo cumple y sus evidencias."""
    dicc = _textos(prolog)
    cumplen = {
        str(f["E"])
        for f in prolog.consultar(f"cumple_criterios_minimos({caso_id}, E)")
    }
    resultado = []
    for f in prolog.consultar(f"candidata({caso_id}, E)"):
        eid = str(f["E"])
        crit = _primera(prolog.consultar(f"criterio_minimo({eid}, Lista, Min)"))
        evid = _primera(prolog.consultar(f"evidencias_de({caso_id}, {eid}, Ev)"))
        resultado.append(
            {
                "id": eid,
                "texto": _legible(dicc, eid),
                "cumple": eid in cumplen,
                "minimo": crit["Min"] if crit else None,
                "requeridas": [
                    {"id": str(x), "texto": _legible(dicc, x)}
                    for x in (crit["Lista"] if crit else [])
                ],
                "evidencias": [
                    {"id": str(x), "texto": _legible(dicc, x)}
                    for x in (evid["Ev"] if evid else [])
                ],
            }
        )
    return resultado


def exclusiones(prolog, caso_id):
    """Diagnósticos descartados por un criterio de exclusión y por qué evidencia."""
    dicc = _textos(prolog)
    return [
        {
            "enfermedad_id": str(f["E"]),
            "enfermedad": _legible(dicc, f["E"]),
            "evidencia_id": str(f["Ev"]),
            "evidencia": _legible(dicc, f["Ev"]),
        }
        for f in prolog.consultar(f"diagnostico_descartado({caso_id}, E, Ev)")
    ]


def contradicciones(prolog, caso_id):
    """Contradicciones entre declaraciones y entre declaración y evidencia."""
    dicc = _textos(prolog)
    entre_declaraciones = [
        {
            "tipo": "declaraciones",
            "a_id": str(f["D1"]),
            "a": _legible(dicc, f["D1"]),
            "b_id": str(f["D2"]),
            "b": _legible(dicc, f["D2"]),
        }
        for f in prolog.consultar(f"contradiccion_declaraciones({caso_id}, D1, D2)")
    ]
    con_evidencia = [
        {
            "tipo": "evidencia",
            "a_id": str(f["D"]),
            "a": _legible(dicc, f["D"]),
            "b_id": str(f["Ev"]),
            "b": _legible(dicc, f["Ev"]),
        }
        for f in prolog.consultar(f"contradiccion_evidencia({caso_id}, D, Ev)")
    ]
    return entre_declaraciones + con_evidencia


def pista(prolog, caso_id):
    """Pista del sistema para orientar la investigación (o None)."""
    fila = _primera(prolog.consultar(f"pista({caso_id}, Texto)"))
    return str(fila["Texto"]) if fila else None


def alarmas(prolog, caso_id):
    """Señales de alarma y si el caso requiere referir a un médico."""
    dicc = _textos(prolog)
    senales = [
        {"id": str(f["Ev"]), "texto": _legible(dicc, f["Ev"])}
        for f in prolog.consultar(f"alarma({caso_id}, Ev)")
    ]
    requiere = bool(prolog.consultar(f"requiere_referencia({caso_id})"))
    return {"senales": senales, "requiere_referencia": requiere}


def tratamiento(prolog, caso_id):
    """Tratamiento recomendado, medicamentos descartados y sus alternativas."""
    meds = _medicamentos(prolog)
    dicc = _textos(prolog)

    def med(mid):
        mid = str(mid)
        return meds.get(
            mid,
            {
                "id": mid,
                "nombre": _legible(dicc, mid),
                "principio_activo": None,
                "familia": None,
                "dosis": None,
            },
        )

    rec = _primera(prolog.consultar(f"tratamiento_recomendado({caso_id}, Lista)"))
    recomendados = [med(x) for x in (rec["Lista"] if rec else [])]

    alt = {
        str(f["Desc"]): str(f["Alt"])
        for f in prolog.consultar(f"alternativa({caso_id}, Desc, Alt)")
    }

    descartados = []
    for f in prolog.consultar(
        f"medicamento_descartado({caso_id}, Med, Motivo, Detalle)"
    ):
        mid = str(f["Med"])
        reemplazo = alt.get(mid)
        descartados.append(
            {
                "medicamento": med(mid),
                "motivo": str(f["Motivo"]),
                "detalle": _legible(dicc, f["Detalle"]),
                "alternativa": med(reemplazo) if reemplazo else None,
            }
        )

    al = alarmas(prolog, caso_id)
    return {
        "recomendados": recomendados,
        "descartados": descartados,
        "requiere_referencia": al["requiere_referencia"],
        "senales_alarma": al["senales"],
    }


def explicacion(prolog, caso_id):
    """Reglas que se activaron para cada conclusión del caso."""
    dicc = _textos(prolog)
    reglas = {
        str(f["Id"]): str(f["Desc"]) for f in prolog.consultar("regla(Id, Desc)")
    }
    salida = []
    for f in prolog.consultar(f"explicacion({caso_id}, Conclusion, Reglas)"):
        concl = str(f["Conclusion"])
        salida.append(
            {
                "conclusion_id": concl,
                "conclusion": "Tratamiento recomendado"
                if concl == "tratamiento"
                else _legible(dicc, concl),
                "reglas": [
                    {"id": str(r), "texto": reglas.get(str(r), str(r))}
                    for r in f["Reglas"]
                ],
            }
        )
    return salida


def diagnostico_sistema(prolog, caso_id):
    """Diagnóstico más probable según el motor de inferencia (o None)."""
    dicc = _textos(prolog)
    fila = _primera(prolog.consultar(f"diagnostico_mas_probable({caso_id}, E)"))
    if not fila:
        return None
    eid = str(fila["E"])
    return {"id": eid, "texto": _legible(dicc, eid)}


def complicaciones(prolog, caso_id, enfermedad):
    """Enfermedades asociadas o complicaciones posibles de una candidata."""
    dicc = _textos(prolog)
    filas = prolog.consultar(f"complicacion_posible({caso_id}, {enfermedad}, C)")
    ids = dict.fromkeys(str(f["C"]) for f in filas)
    return [{"id": cid, "texto": _legible(dicc, cid)} for cid in ids]


def veredicto(prolog, caso_id, enfermedad):
    """Compara el diagnóstico del usuario con el del sistema."""
    dicc = _textos(prolog)
    sistema = diagnostico_sistema(prolog, caso_id)
    return {
        "diagnostico_usuario": {"id": enfermedad, "texto": _legible(dicc, enfermedad)},
        "diagnostico_sistema": sistema,
        "acierto": sistema is not None and sistema["id"] == enfermedad,
        "complicaciones": (
            complicaciones(prolog, caso_id, sistema["id"]) if sistema else []
        ),
    }


def informe(prolog, caso_id, diagnostico_usuario):
    """Informe final: paciente, veredicto, probabilidades, tratamiento y explicación."""
    dicc = _textos(prolog)
    sistema = diagnostico_sistema(prolog, caso_id)
    usuario = (
        {"id": diagnostico_usuario, "texto": _legible(dicc, diagnostico_usuario)}
        if diagnostico_usuario
        else None
    )
    return {
        "paciente": investigacion.datos_paciente(prolog, caso_id),
        "diagnostico_usuario": usuario,
        "diagnostico_sistema": sistema,
        "acierto": (
            usuario is not None
            and sistema is not None
            and sistema["id"] == diagnostico_usuario
        ),
        # Solo después de que el usuario diagnostica, para no anticiparle pistas.
        "complicaciones": (
            complicaciones(prolog, caso_id, sistema["id"])
            if usuario and sistema
            else []
        ),
        "probabilidades": probabilidades(prolog, caso_id),
        "tratamiento": tratamiento(prolog, caso_id),
        "explicacion": explicacion(prolog, caso_id),
        "contradicciones": contradicciones(prolog, caso_id),
        "pista": pista(prolog, caso_id),
    }
