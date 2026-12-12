"""Reconstruye las cartas en orden de descubrimiento sin registrar visitas nuevas."""
from . import analisis, investigacion

LECTURAS = {
    "paciente": investigacion.datos_paciente,
    "candidatas": investigacion.candidatas,
    "antecedentes": investigacion.antecedentes,
    "examen": investigacion.examen,
    "pruebas": investigacion.pruebas,
    "linea-temporal": investigacion.linea_temporal,
    "criterios": analisis.criterios,
    "exclusiones": analisis.exclusiones,
    "contradicciones": analisis.contradicciones,
    "probabilidades": analisis.probabilidades,
    "tratamiento": analisis.tratamiento,
    "explicacion": analisis.explicacion,
    "diagnostico": investigacion.candidatas,
}


def reconstruir(prolog, consulta, entradas):
    caso = consulta["caso_id"]
    cartas = {}
    resultados = {}
    for entrada in entradas:
        accion = entrada["accion"].replace("_", "-")
        detalle = entrada["detalle"]
        if accion == "abrir-diagnostico":
            accion = "diagnostico"
        if accion == "interrogar":
            accion = f"interrogar-{detalle}"
        if accion == "solicitar-prueba":
            accion = "pruebas"
            if detalle not in resultados:
                prueba = investigacion.resultado_prueba(prolog, caso, detalle)
                if prueba:
                    resultados[detalle] = prueba["resultado"]
        if accion in cartas:
            continue
        if accion in LECTURAS:
            cartas[accion] = LECTURAS[accion](prolog, caso)
        elif accion in ("interrogar-paciente", "interrogar-familiar"):
            cartas[accion] = investigacion.declaraciones(prolog, caso, detalle)
        elif accion == "pista":
            cartas[accion] = {"pista": analisis.pista(prolog, caso)}
        elif accion == "bitacora":
            cartas[accion] = {"total": len(entradas)}

    diagnostico = consulta["diagnostico_usuario"]
    return {
        "cartas": list(cartas.items()),
        "resultados": resultados,
        "veredicto": analisis.veredicto(prolog, caso, diagnostico) if diagnostico else None,
    }
