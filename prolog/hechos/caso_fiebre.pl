:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Caso clínico 1: Fiebre y dolor de cuerpo (T2.4) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4 "Hechos de cada caso".
%  Escenario clínico: adolescente de 15 años con cuadro febril respiratorio
%  agudo compatible con influenza A confirmada, pero con antecedente reciente
%  de viaje a zona endémica y picaduras de mosquitos sin prueba NS1 negativa,
%  por lo que el dengue NO puede descartarse y bloquea el uso de AINE/AAS.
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
%  1. Datos generales del caso y ficha completa del paciente
% -----------------------------------------------------------------------------
caso(caso_fiebre, 'Fiebre y dolor de cuerpo',
    'Fiebre alta de inicio súbito, tos seca y dolor muscular generalizado', basico).

paciente(caso_fiebre, 'Carlos Méndez', 15, 56, m, no_aplica).
alergia(caso_fiebre, penicilinas).
enfermedad_cronica(caso_fiebre, rinitis_alergica).
tratamiento_actual(caso_fiebre, cetirizina).

% -----------------------------------------------------------------------------
%  2. Enfermedades candidatas (4 candidatas)
% -----------------------------------------------------------------------------
candidata(caso_fiebre, dengue).
candidata(caso_fiebre, influenza).
candidata(caso_fiebre, covid19).
candidata(caso_fiebre, faringitis_bacteriana).

% -----------------------------------------------------------------------------
%  3. Evidencias clínicas: síntomas, signos y pruebas (15 evidencias >= 10)
% -----------------------------------------------------------------------------
evidencia(caso_fiebre, fiebre, signo, presente).
evidencia(caso_fiebre, escalofrios, sintoma, presente).
evidencia(caso_fiebre, mialgias, sintoma, presente).
evidencia(caso_fiebre, cefalea, sintoma, presente).
evidencia(caso_fiebre, fatiga, sintoma, presente).
evidencia(caso_fiebre, tos, sintoma, presente).
evidencia(caso_fiebre, rinorrea_acuosa, sintoma, presente).
evidencia(caso_fiebre, odinofagia, sintoma, presente).
evidencia(caso_fiebre, dolor_retroocular, sintoma, ausente).
evidencia(caso_fiebre, exantema, signo, ausente).
evidencia(caso_fiebre, exudado_amigdalino, signo, ausente).
evidencia(caso_fiebre, anosmia_ageusia, sintoma, ausente).
evidencia(caso_fiebre, prueba_influenza_positiva, prueba, presente).
evidencia(caso_fiebre, prueba_covid_negativa, prueba, presente).
evidencia(caso_fiebre, prueba_estreptococo_negativa, prueba, presente).

% Resultados legibles para cada evidencia de tipo prueba (3/3)
resultado_prueba(caso_fiebre, prueba_influenza_positiva,
    'Hisopado nasofaríngeo: antígeno viral de influenza tipo A reactivo (positivo); tipo B negativo.').
resultado_prueba(caso_fiebre, prueba_covid_negativa,
    'Hisopado nasal: prueba rápida y PCR para SARS-CoV-2 no detectados (negativo).').
resultado_prueba(caso_fiebre, prueba_estreptococo_negativa,
    'Hisopado faríngeo: prueba rápida de antígeno para Streptococcus pyogenes negativa.').

% -----------------------------------------------------------------------------
%  4. Evolución y línea temporal (días 1 a 3 sobre evidencias presentes)
% -----------------------------------------------------------------------------
inicio_evidencia(caso_fiebre, fiebre, 1).
inicio_evidencia(caso_fiebre, escalofrios, 1).
inicio_evidencia(caso_fiebre, mialgias, 1).
inicio_evidencia(caso_fiebre, cefalea, 1).
inicio_evidencia(caso_fiebre, fatiga, 1).
inicio_evidencia(caso_fiebre, tos, 2).
inicio_evidencia(caso_fiebre, rinorrea_acuosa, 2).
inicio_evidencia(caso_fiebre, odinofagia, 2).
inicio_evidencia(caso_fiebre, prueba_influenza_positiva, 3).
inicio_evidencia(caso_fiebre, prueba_covid_negativa, 3).
inicio_evidencia(caso_fiebre, prueba_estreptococo_negativa, 3).

dias_evolucion(caso_fiebre, 3).

% -----------------------------------------------------------------------------
%  5. Antecedentes y factores de riesgo (5 antecedentes >= 5)
% -----------------------------------------------------------------------------
antecedente(caso_fiebre, viaje_zona_endemica, viaje).
antecedente(caso_fiebre, picadura_mosquitos, exposicion).
antecedente(caso_fiebre, contacto_enfermo_respiratorio, contacto).
antecedente(caso_fiebre, sin_vacuna_influenza, otro).
antecedente(caso_fiebre, edad_escolar_adolescente, otro).

% -----------------------------------------------------------------------------
%  6. Declaraciones del paciente y familiares (5 del paciente y 2 del familiar)
%     Incluye contradicción entre declaraciones y contradicciones con evidencia.
% -----------------------------------------------------------------------------
declaracion(caso_fiebre, decl_niega_viaje, paciente, viaje_zona_endemica, no).
declaracion(caso_fiebre, decl_confirma_viaje, familiar, viaje_zona_endemica, si).
declaracion(caso_fiebre, decl_niega_fiebre, paciente, fiebre, no).
declaracion(caso_fiebre, decl_niega_tos, paciente, tos, no).
declaracion(caso_fiebre, decl_confirma_contacto_gripal, familiar, contacto_enfermo_respiratorio, si).
declaracion(caso_fiebre, decl_refiere_dolor_muscular, paciente, mialgias, si).
declaracion(caso_fiebre, decl_refiere_escalofrios, paciente, escalofrios, si).

% -----------------------------------------------------------------------------
%  7. Textos legibles (texto/2) de las declaraciones y elementos del caso
% -----------------------------------------------------------------------------
texto(decl_niega_viaje, 'El paciente asegura que no salió de la ciudad en las últimas dos semanas').
texto(decl_confirma_viaje, 'Su madre indica que viajaron a una finca en la costa sur con abundantes mosquitos hace cinco días').
texto(decl_niega_fiebre, 'El paciente afirma que no ha tenido fiebre, únicamente sensación de frío').
texto(decl_niega_tos, 'El paciente niega haber tenido tos durante estos días').
texto(decl_confirma_contacto_gripal, 'Su madre comenta que varios compañeros del colegio estuvieron con gripe fuerte esta semana').
texto(decl_refiere_dolor_muscular, 'El paciente refiere dolor muscular intenso en espalda y piernas desde el primer día').
texto(decl_refiere_escalofrios, 'El paciente cuenta que tuvo escalofríos durante la noche').

% Textos sincronizados con enfermedades.pl para permitir validación aislada del archivo
texto(dengue, 'Dengue').
texto(influenza, 'Influenza').
texto(covid19, 'COVID-19').
texto(faringitis_bacteriana, 'Faringitis bacteriana').
texto(penicilinas, 'Antibiótico betalactámico (penicilinas)').
texto(rinitis_alergica, 'Rinitis alérgica').
texto(cetirizina, 'Cetirizina').
texto(fiebre, 'Fiebre').
texto(escalofrios, 'Escalofríos').
texto(mialgias, 'Dolor muscular generalizado').
texto(cefalea, 'Dolor de cabeza intenso').
texto(fatiga, 'Fatiga y decaimiento marcado').
texto(tos, 'Tos').
texto(rinorrea_acuosa, 'Secreción nasal acuosa').
texto(odinofagia, 'Dolor de garganta al tragar').
texto(dolor_retroocular, 'Dolor detrás de los ojos').
texto(exantema, 'Erupción cutánea (exantema)').
texto(exudado_amigdalino, 'Exudado purulento en amígdalas').
texto(anosmia_ageusia, 'Pérdida reciente del olfato o del gusto').
texto(prueba_influenza_positiva, 'Prueba rápida de antígeno para influenza A/B').
texto(prueba_covid_negativa, 'Panel molecular PCR para SARS-CoV-2').
texto(prueba_estreptococo_negativa, 'Cultivo y prueba rápida faríngea estreptocócica').
texto(viaje_zona_endemica, 'Viaje reciente a zona endémica con presencia de mosquitos').
texto(picadura_mosquitos, 'Exposición reciente a picaduras de mosquitos').
texto(contacto_enfermo_respiratorio, 'Contacto reciente con personas con síntomas gripales').
texto(sin_vacuna_influenza, 'Sin vacunación contra influenza en la temporada actual').
texto(edad_escolar_adolescente, 'Paciente en edad escolar o adolescente').
