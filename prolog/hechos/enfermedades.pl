:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Conocimiento médico general — Semilla para contrato ejecutable (T2.1)
%  Se completa con el modelado médico integral en T2.3.
% =============================================================================

:- multifile
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2.
:- dynamic
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2.
:- discontiguous
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2.

% Las 12 enfermedades candidatas de los 3 casos clínicos
enfermedad(dengue, 'Dengue').
enfermedad(influenza, 'Influenza').
enfermedad(covid19, 'COVID-19').
enfermedad(faringitis_bacteriana, 'Faringitis bacteriana').

enfermedad(gastroenteritis_viral, 'Gastroenteritis viral').
enfermedad(intoxicacion_alimentaria, 'Intoxicación alimentaria').
enfermedad(amebiasis, 'Amebiasis intestinal').
enfermedad(gastritis, 'Gastritis aguda').

enfermedad(resfriado_comun, 'Resfriado común').
enfermedad(rinitis_alergica, 'Rinitis alérgica').
enfermedad(sinusitis, 'Sinusitis aguda').
enfermedad(bronquitis, 'Bronquitis aguda').

% Hechos semilla del contrato (se expanden en T2.3)
sintoma_cardinal(dengue, fiebre).
sintoma_cardinal(amebiasis, diarrea_con_moco).
sintoma_cardinal(rinitis_alergica, prurito_nasal).

evidencia_relacionada(dengue, fiebre).
evidencia_relacionada(dengue, dolor_retroocular).
evidencia_relacionada(amebiasis, diarrea_con_moco).
evidencia_relacionada(rinitis_alergica, estornudos).

criterio_minimo(dengue, [fiebre, dolor_retroocular, mialgias], 2).
criterio_minimo(amebiasis, [diarrea_con_moco, dolor_abdominal], 2).
criterio_minimo(rinitis_alergica, [estornudos, rinorrea_acuosa, prurito_nasal], 2).

factor_riesgo(dengue, viaje_zona_endemica).
factor_riesgo(amebiasis, consumo_agua_no_potable).
factor_riesgo(rinitis_alergica, exposicion_polen).

evolucion(dengue, 2, 7).
evolucion(amebiasis, 7, 28).
evolucion(rinitis_alergica, 1, 14).

exclusion(faringitis_bacteriana, prueba_ns1_positiva, presente).
exclusion(intoxicacion_alimentaria, prueba_copro_ameba, presente).
exclusion(bronquitis, tos, ausente).

complicacion(dengue, dengue_grave).
complicacion(amebiasis, absceso_hepatico_amebiano).
complicacion(rinitis_alergica, sinusitis_secundaria).

sintoma_alarma(sangre_en_heces).
sintoma_alarma(sangrado_mucosas).
sintoma_alarma(disnea).

% Catálogo semilla de reglas para explicación (se completa en T2.3/T2.6/T2.7)
regla(r01, 'Compatibilidad por síntomas cardinales y evidencias presentes').
regla(r02, 'Compatibilidad por antecedentes y factores de riesgo del paciente').
regla(r03, 'Compatibilidad con el tiempo de evolución del cuadro clínico').
regla(r04, 'Descarte diagnóstico por presencia de criterio de exclusión').
regla(r05, 'Detección de contradicciones entre declaraciones y hallazgos').
regla(r06, 'Selección de tratamiento seguro y descarte por contraindicación o alergia').

% Textos legibles base
texto(dengue, 'Dengue').
texto(influenza, 'Influenza').
texto(covid19, 'COVID-19').
texto(faringitis_bacteriana, 'Faringitis bacteriana').
texto(gastroenteritis_viral, 'Gastroenteritis viral').
texto(intoxicacion_alimentaria, 'Intoxicación alimentaria').
texto(amebiasis, 'Amebiasis intestinal').
texto(gastritis, 'Gastritis aguda').
texto(dengue_grave, 'Dengue grave con signos de alarma').
texto(absceso_hepatico_amebiano, 'Absceso hepático amebiano').
texto(sinusitis_secundaria, 'Sinusitis aguda secundaria').
texto(embarazo, 'Embarazo en curso').
