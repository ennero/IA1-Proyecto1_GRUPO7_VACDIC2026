:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Caso clínico 1: Fiebre y dolor de cuerpo — Semilla de contrato (T2.1)
%  Se modela completo con 10+ evidencias, 5+ antecedentes y 5+ declaraciones en T2.4.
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

caso(caso_fiebre, 'Fiebre y dolor de cuerpo',
    'Fiebre alta de inicio súbito y dolor muscular generalizado', basico).
paciente(caso_fiebre, 'Carlos Méndez', 15, 56, m, no_aplica).

candidata(caso_fiebre, dengue).
candidata(caso_fiebre, influenza).
candidata(caso_fiebre, covid19).
candidata(caso_fiebre, faringitis_bacteriana).

evidencia(caso_fiebre, fiebre, signo, presente).
evidencia(caso_fiebre, dolor_retroocular, sintoma, presente).
evidencia(caso_fiebre, mialgias, sintoma, presente).
evidencia(caso_fiebre, prueba_ns1_positiva, prueba, presente).

resultado_prueba(caso_fiebre, prueba_ns1_positiva,
    'Antígeno NS1 para dengue reactivo (positivo)').

inicio_evidencia(caso_fiebre, fiebre, 1).
inicio_evidencia(caso_fiebre, mialgias, 1).
inicio_evidencia(caso_fiebre, dolor_retroocular, 2).
inicio_evidencia(caso_fiebre, prueba_ns1_positiva, 3).
dias_evolucion(caso_fiebre, 3).

antecedente(caso_fiebre, viaje_zona_endemica, viaje).

declaracion(caso_fiebre, decl_niega_viaje, paciente, viaje_zona_endemica, no).
declaracion(caso_fiebre, decl_confirma_viaje, familiar, viaje_zona_endemica, si).
declaracion(caso_fiebre, decl_niega_fiebre, paciente, fiebre, no).

texto(dolor_retroocular, 'Dolor detrás de los ojos').
texto(mialgias, 'Dolor muscular generalizado').
texto(prueba_ns1_positiva, 'Prueba rápida de antígeno NS1 para dengue').
texto(viaje_zona_endemica, 'Viaje reciente a zona endémica con presencia de mosquitos').
texto(decl_niega_viaje, 'El paciente asegura que no salió de la ciudad en las últimas semanas').
texto(decl_confirma_viaje, 'Su madre indica que visitaron la costa sur hace una semana').
texto(decl_niega_fiebre, 'El paciente afirma que no ha tenido fiebre, solo escalofríos').
