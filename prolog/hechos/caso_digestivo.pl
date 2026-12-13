:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Caso clínico 2: Malestar digestivo (T2.5) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4 "Hechos de cada caso".
%  Escenario clínico: paciente femenina de 29 años cursando embarazo, con
%  cuadro digestivo subagudo de 10 días tras consumo de agua sin hervir y
%  vegetales crudos en venta callejera, examen coproparasitológico positivo
%  para Entamoeba histolytica y presencia de sangre en heces (signo de alarma
%  que obliga a referencia médica). El embarazo descarta metronidazol y
%  tinidazol, dejando paromomicina como alternativa luminal segura.
%
%  AVISO: caso simulado con fines exclusivamente académicos.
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

% -----------------------------------------------------------------------------
%  1. Datos generales del caso y ficha completa de la paciente
% -----------------------------------------------------------------------------
caso(caso_digestivo, 'Malestar digestivo',
    'Dolor abdominal tipo cólico y evacuaciones con moco de diez días de evolución', avanzado).

paciente(caso_digestivo, 'Mariana Gómez', 29, 64, f, si).
alergia(caso_digestivo, aine).
enfermedad_cronica(caso_digestivo, hipertension).
tratamiento_actual(caso_digestivo, paracetamol).

% -----------------------------------------------------------------------------
%  2. Enfermedades candidatas (4 candidatas)
% -----------------------------------------------------------------------------
candidata(caso_digestivo, gastroenteritis_viral).
candidata(caso_digestivo, intoxicacion_alimentaria).
candidata(caso_digestivo, amebiasis).
candidata(caso_digestivo, gastritis).

% -----------------------------------------------------------------------------
%  3. Evidencias clínicas: síntomas, signos y pruebas (15 evidencias >= 10)
% -----------------------------------------------------------------------------
evidencia(caso_digestivo, dolor_abdominal, sintoma, presente).
evidencia(caso_digestivo, distension_abdominal, signo, presente).
evidencia(caso_digestivo, diarrea_con_moco, sintoma, presente).
evidencia(caso_digestivo, nauseas, sintoma, presente).
evidencia(caso_digestivo, ardor_epigastrico, sintoma, presente).
evidencia(caso_digestivo, tenesmo_rectal, sintoma, presente).
evidencia(caso_digestivo, febricula, signo, presente).
evidencia(caso_digestivo, sangre_en_heces, signo, presente).
evidencia(caso_digestivo, diarrea_acuosa, sintoma, ausente).
evidencia(caso_digestivo, vomitos, sintoma, ausente).
evidencia(caso_digestivo, vomitos_persistentes, signo, ausente).
evidencia(caso_digestivo, deshidratacion_severa, signo, ausente).
evidencia(caso_digestivo, plenitud_posprandial, sintoma, ausente).
evidencia(caso_digestivo, prueba_copro_ameba, prueba, presente).
evidencia(caso_digestivo, prueba_h_pylori_positiva, prueba, ausente).

% Resultados legibles para cada evidencia de tipo prueba (2/2)
resultado_prueba(caso_digestivo, prueba_copro_ameba,
    'Examen coproparasitológico seriado: presencia de trofozoítos hematófagos y quistes de Entamoeba histolytica; eritrocitos y moco abundantes.').
resultado_prueba(caso_digestivo, prueba_h_pylori_positiva,
    'Prueba de antígeno fecal para Helicobacter pylori: resultado negativo (no detectado).').

% -----------------------------------------------------------------------------
%  4. Evolución y línea temporal (días 1 a 10 sobre evidencias presentes)
% -----------------------------------------------------------------------------
inicio_evidencia(caso_digestivo, dolor_abdominal, 1).
inicio_evidencia(caso_digestivo, distension_abdominal, 2).
inicio_evidencia(caso_digestivo, diarrea_con_moco, 3).
inicio_evidencia(caso_digestivo, nauseas, 4).
inicio_evidencia(caso_digestivo, ardor_epigastrico, 4).
inicio_evidencia(caso_digestivo, tenesmo_rectal, 5).
inicio_evidencia(caso_digestivo, febricula, 6).
inicio_evidencia(caso_digestivo, sangre_en_heces, 8).
inicio_evidencia(caso_digestivo, prueba_copro_ameba, 10).

dias_evolucion(caso_digestivo, 10).

% -----------------------------------------------------------------------------
%  5. Antecedentes y factores de riesgo (5 antecedentes >= 5)
% -----------------------------------------------------------------------------
antecedente(caso_digestivo, consumo_agua_no_potable, alimento).
antecedente(caso_digestivo, consumo_vegetales_crudos_calle, alimento).
antecedente(caso_digestivo, saneamiento_deficiente, viaje).
antecedente(caso_digestivo, consumo_alimento_sospechoso, alimento).
antecedente(caso_digestivo, hipertension, cronico).

% -----------------------------------------------------------------------------
%  6. Declaraciones de la paciente y su familiar (5 del paciente y 2 del familiar)
%     Incluye contradicción entre declaraciones y contradicciones con evidencia.
% -----------------------------------------------------------------------------
declaracion(caso_digestivo, decl_niega_agua_pozo, paciente, consumo_agua_no_potable, no).
declaracion(caso_digestivo, decl_confirma_agua_pozo, familiar, consumo_agua_no_potable, si).
declaracion(caso_digestivo, decl_niega_sangre_heces, paciente, sangre_en_heces, no).
declaracion(caso_digestivo, decl_niega_fiebre_digestivo, paciente, febricula, no).
declaracion(caso_digestivo, decl_confirma_ensalada_calle, familiar, consumo_vegetales_crudos_calle, si).
declaracion(caso_digestivo, decl_refiere_colico_moco, paciente, diarrea_con_moco, si).
declaracion(caso_digestivo, decl_refiere_nauseas, paciente, nauseas, si).

% -----------------------------------------------------------------------------
%  7. Textos legibles (texto/2) de las declaraciones y elementos del caso
% -----------------------------------------------------------------------------
texto(decl_niega_agua_pozo, 'La paciente afirma haber bebido únicamente agua embotellada y purificada').
texto(decl_confirma_agua_pozo, 'Su esposo comenta que durante una visita familiar bebieron agua de grifo sin hervir y frescos naturales').
texto(decl_niega_sangre_heces, 'La paciente niega haber observado sangre en las evacuaciones').
texto(decl_niega_fiebre_digestivo, 'La paciente asegura que su temperatura ha estado completamente normal toda la semana').
texto(decl_confirma_ensalada_calle, 'Su esposo recuerda que comieron ensalada de vegetales crudos en un puesto callejero hace doce días').
texto(decl_refiere_colico_moco, 'La paciente refiere cólicos abdominales diarios acompañados de evacuaciones con moco').
texto(decl_refiere_nauseas, 'La paciente refiere náuseas desde el cuarto día').

% Textos sincronizados con enfermedades.pl para permitir validación aislada del archivo
texto(gastroenteritis_viral, 'Gastroenteritis viral').
texto(intoxicacion_alimentaria, 'Intoxicación alimentaria').
texto(amebiasis, 'Amebiasis intestinal').
texto(gastritis, 'Gastritis aguda').
texto(aine, 'Antiinflamatorio no esteroideo (AINE)').
texto(hipertension, 'Hipertensión arterial').
texto(paracetamol, 'Paracetamol').
texto(dolor_abdominal, 'Dolor abdominal tipo cólico').
texto(distension_abdominal, 'Distensión abdominal y meteorismo').
texto(diarrea_con_moco, 'Evacuaciones diarreicas con moco').
texto(nauseas, 'Náuseas').
texto(ardor_epigastrico, 'Ardor o dolor urente en la boca del estómago').
texto(tenesmo_rectal, 'Pujo y sensación de evacuación incompleta (tenesmo)').
texto(febricula, 'Febrícula (37.5 a 37.9 °C)').
texto(sangre_en_heces, 'Presencia de sangre visible en las evacuaciones').
texto(diarrea_acuosa, 'Diarrea líquida abundante sin sangre').
texto(vomitos, 'Vómitos').
texto(vomitos_persistentes, 'Vómitos persistentes que impiden hidratación oral').
texto(deshidratacion_severa, 'Signos clínicos de deshidratación grave').
texto(plenitud_posprandial, 'Sensación de llenura precoz después de comer').
texto(prueba_copro_ameba, 'Examen coproparasitológico seriado').
texto(prueba_h_pylori_positiva, 'Prueba de antígeno en heces para Helicobacter pylori').
texto(consumo_agua_no_potable, 'Consumo reciente de agua sin hervir y vegetales crudos en venta callejera').
texto(consumo_vegetales_crudos_calle, 'Consumo de verduras o frutas crudas en venta callejera').
texto(saneamiento_deficiente, 'Estancia reciente en localidad con saneamiento básico limitado').
texto(consumo_alimento_sospechoso, 'Ingesta reciente de alimentos preparados fuera de refrigeración').
