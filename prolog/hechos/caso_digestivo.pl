:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Caso clínico 2: Malestar digestivo — Semilla de contrato (T2.1)
%  Se modela completo con 10+ evidencias, 5+ antecedentes y 5+ declaraciones en T2.5.
% =============================================================================

:- multifile
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5, texto/2.
:- dynamic
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5, texto/2.
:- discontiguous
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5, texto/2.

caso(caso_digestivo, 'Malestar digestivo',
    'Dolor abdominal tipo cólico y evacuaciones con moco de diez días de evolución', avanzado).
paciente(caso_digestivo, 'Mariana Gómez', 29, 64, f, si).

candidata(caso_digestivo, gastroenteritis_viral).
candidata(caso_digestivo, intoxicacion_alimentaria).
candidata(caso_digestivo, amebiasis).
candidata(caso_digestivo, gastritis).

evidencia(caso_digestivo, dolor_abdominal, sintoma, presente).
evidencia(caso_digestivo, diarrea_con_moco, sintoma, presente).
evidencia(caso_digestivo, sangre_en_heces, signo, presente).
evidencia(caso_digestivo, prueba_copro_ameba, prueba, presente).

resultado_prueba(caso_digestivo, prueba_copro_ameba,
    'Examen coproparasitológico: presencia de trofozoítos y quistes de Entamoeba histolytica').

inicio_evidencia(caso_digestivo, dolor_abdominal, 1).
inicio_evidencia(caso_digestivo, diarrea_con_moco, 3).
inicio_evidencia(caso_digestivo, sangre_en_heces, 8).
inicio_evidencia(caso_digestivo, prueba_copro_ameba, 10).
dias_evolucion(caso_digestivo, 10).

antecedente(caso_digestivo, consumo_agua_no_potable, alimento).

declaracion(caso_digestivo, decl_niega_agua_pozo, paciente, consumo_agua_no_potable, no).
declaracion(caso_digestivo, decl_confirma_agua_pozo, familiar, consumo_agua_no_potable, si).
declaracion(caso_digestivo, decl_niega_sangre_heces, paciente, sangre_en_heces, no).

texto(dolor_abdominal, 'Dolor abdominal tipo cólico').
texto(diarrea_con_moco, 'Evacuaciones diarreicas con moco').
texto(sangre_en_heces, 'Presencia de sangre visible en las evacuaciones').
texto(prueba_copro_ameba, 'Examen coproparasitológico seriado').
texto(consumo_agua_no_potable, 'Consumo reciente de agua sin hervir y vegetales crudos en venta callejera').
texto(decl_niega_agua_pozo, 'La paciente afirma haber bebido únicamente agua embotellada').
texto(decl_confirma_agua_pozo, 'Su esposo comenta que bebieron agua de grifo y frescos naturales en un viaje').
texto(decl_niega_sangre_heces, 'La paciente niega haber observado sangre en las evacuaciones').
