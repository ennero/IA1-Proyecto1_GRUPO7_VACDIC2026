:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Conocimiento médico general (T2.3) — Responsable: I2 (Ingeniero de conocimiento)
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4 "Conocimiento médico general".
%  Fuentes clínicas: docs/conocimiento/fuentes_enfermedades.md
%  Diccionario de átomos: docs/conocimiento/atomos_base_conocimiento.md
%
%  AVISO: información de referencia con fines exclusivamente académicos.
%  No sustituye el criterio de un profesional de la salud.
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

% =============================================================================
%  1. ENFERMEDADES CANDIDATAS (12 enfermedades en 3 grupos clínicos)
%     enfermedad(Enfermedad, NombreLegible).
% =============================================================================

% Grupo 1 — Fiebre y dolor de cuerpo (caso_fiebre)
enfermedad(dengue, 'Dengue').
enfermedad(influenza, 'Influenza').
enfermedad(covid19, 'COVID-19').
enfermedad(faringitis_bacteriana, 'Faringitis bacteriana').

% Grupo 2 — Malestar digestivo (caso_digestivo)
enfermedad(gastroenteritis_viral, 'Gastroenteritis viral').
enfermedad(intoxicacion_alimentaria, 'Intoxicación alimentaria').
enfermedad(amebiasis, 'Amebiasis intestinal').
enfermedad(gastritis, 'Gastritis aguda').

% Grupo 3 — Problema respiratorio (caso_respiratorio)
enfermedad(resfriado_comun, 'Resfriado común').
enfermedad(rinitis_alergica, 'Rinitis alérgica').
enfermedad(sinusitis, 'Sinusitis').
enfermedad(bronquitis, 'Bronquitis').

% =============================================================================
%  2. GRUPO 1 — FIEBRE Y DOLOR DE CUERPO
% =============================================================================

% --- 2.1 Dengue (dengue) -----------------------------------------------------
sintoma_cardinal(dengue, fiebre).
sintoma_cardinal(dengue, dolor_retroocular).
sintoma_cardinal(dengue, mialgias).

evidencia_relacionada(dengue, fiebre).
evidencia_relacionada(dengue, dolor_retroocular).
evidencia_relacionada(dengue, mialgias).
evidencia_relacionada(dengue, artralgias).
evidencia_relacionada(dengue, cefalea).
evidencia_relacionada(dengue, exantema).
evidencia_relacionada(dengue, nauseas).
evidencia_relacionada(dengue, prueba_ns1_positiva).
evidencia_relacionada(dengue, trombocitopenia).

criterio_minimo(dengue,
    [fiebre, dolor_retroocular, mialgias, artralgias, cefalea, exantema,
     prueba_ns1_positiva, trombocitopenia],
    3).

factor_riesgo(dengue, viaje_zona_endemica).
factor_riesgo(dengue, picadura_mosquitos).
factor_riesgo(dengue, brote_dengue_comunidad).

evolucion(dengue, 2, 7).

exclusion(dengue, prueba_ns1_negativa, presente).

complicacion(dengue, dengue_grave).
complicacion(dengue, choque_por_dengue).

% --- 2.2 Influenza estacional (influenza) ------------------------------------
sintoma_cardinal(influenza, fiebre).
sintoma_cardinal(influenza, tos).
sintoma_cardinal(influenza, mialgias).

evidencia_relacionada(influenza, fiebre).
evidencia_relacionada(influenza, tos).
evidencia_relacionada(influenza, mialgias).
evidencia_relacionada(influenza, cefalea).
evidencia_relacionada(influenza, fatiga).
evidencia_relacionada(influenza, odinofagia).
evidencia_relacionada(influenza, rinorrea_acuosa).
evidencia_relacionada(influenza, escalofrios).
evidencia_relacionada(influenza, prueba_influenza_positiva).

criterio_minimo(influenza,
    [fiebre, tos, mialgias, cefalea, fatiga, prueba_influenza_positiva],
    3).

factor_riesgo(influenza, contacto_enfermo_respiratorio).
factor_riesgo(influenza, sin_vacuna_influenza).

evolucion(influenza, 2, 7).

exclusion(influenza, prueba_influenza_negativa, presente).

complicacion(influenza, neumonia_secundaria).
complicacion(influenza, exacerbacion_asmatica).

% --- 2.3 COVID-19 (covid19) --------------------------------------------------
sintoma_cardinal(covid19, fiebre).
sintoma_cardinal(covid19, tos).
sintoma_cardinal(covid19, anosmia_ageusia).

evidencia_relacionada(covid19, fiebre).
evidencia_relacionada(covid19, tos).
evidencia_relacionada(covid19, anosmia_ageusia).
evidencia_relacionada(covid19, fatiga).
evidencia_relacionada(covid19, mialgias).
evidencia_relacionada(covid19, cefalea).
evidencia_relacionada(covid19, odinofagia).
evidencia_relacionada(covid19, congestion_nasal).
evidencia_relacionada(covid19, disnea).
evidencia_relacionada(covid19, prueba_covid_positiva).

criterio_minimo(covid19,
    [fiebre, tos, anosmia_ageusia, fatiga, disnea, prueba_covid_positiva],
    3).

factor_riesgo(covid19, contacto_caso_covid).
factor_riesgo(covid19, exposicion_espacio_cerrado).

evolucion(covid19, 2, 14).

exclusion(covid19, prueba_covid_negativa, presente).

complicacion(covid19, neumonia_covid).
complicacion(covid19, insuficiencia_respiratoria).

% --- 2.4 Faringitis bacteriana (faringitis_bacteriana) -----------------------
sintoma_cardinal(faringitis_bacteriana, odinofagia).
sintoma_cardinal(faringitis_bacteriana, fiebre).
sintoma_cardinal(faringitis_bacteriana, exudado_amigdalino).

evidencia_relacionada(faringitis_bacteriana, odinofagia).
evidencia_relacionada(faringitis_bacteriana, fiebre).
evidencia_relacionada(faringitis_bacteriana, exudado_amigdalino).
evidencia_relacionada(faringitis_bacteriana, adenopatia_cervical).
evidencia_relacionada(faringitis_bacteriana, cefalea).
evidencia_relacionada(faringitis_bacteriana, prueba_estreptococo_positiva).

criterio_minimo(faringitis_bacteriana,
    [odinofagia, fiebre, exudado_amigdalino, adenopatia_cervical,
     prueba_estreptococo_positiva],
    3).

factor_riesgo(faringitis_bacteriana, contacto_faringitis_estreptococica).
factor_riesgo(faringitis_bacteriana, edad_escolar_adolescente).

evolucion(faringitis_bacteriana, 2, 7).

exclusion(faringitis_bacteriana, odinofagia, ausente).
exclusion(faringitis_bacteriana, prueba_estreptococo_negativa, presente).
exclusion(faringitis_bacteriana, prueba_ns1_positiva, presente).

complicacion(faringitis_bacteriana, fiebre_reumatica).
complicacion(faringitis_bacteriana, absceso_periamigdalino).

% =============================================================================
%  3. GRUPO 2 — MALESTAR DIGESTIVO
% =============================================================================

% --- 3.1 Gastroenteritis viral aguda (gastroenteritis_viral) -----------------
sintoma_cardinal(gastroenteritis_viral, diarrea_acuosa).
sintoma_cardinal(gastroenteritis_viral, nauseas).
sintoma_cardinal(gastroenteritis_viral, vomitos).

evidencia_relacionada(gastroenteritis_viral, diarrea_acuosa).
evidencia_relacionada(gastroenteritis_viral, nauseas).
evidencia_relacionada(gastroenteritis_viral, vomitos).
evidencia_relacionada(gastroenteritis_viral, dolor_abdominal).
evidencia_relacionada(gastroenteritis_viral, febricula).
evidencia_relacionada(gastroenteritis_viral, mialgias).
evidencia_relacionada(gastroenteritis_viral, copro_negativo_parasitos).

criterio_minimo(gastroenteritis_viral,
    [diarrea_acuosa, nauseas, vomitos, dolor_abdominal, copro_negativo_parasitos],
    3).

factor_riesgo(gastroenteritis_viral, contacto_familiar_diarrea).
factor_riesgo(gastroenteritis_viral, brote_gastroenteritis_entorno).

evolucion(gastroenteritis_viral, 1, 5).

exclusion(gastroenteritis_viral, sangre_en_heces, presente).
exclusion(gastroenteritis_viral, prueba_copro_ameba, presente).

complicacion(gastroenteritis_viral, deshidratacion_aguda).

% --- 3.2 Intoxicación alimentaria aguda (intoxicacion_alimentaria) -----------
sintoma_cardinal(intoxicacion_alimentaria, vomitos).
sintoma_cardinal(intoxicacion_alimentaria, dolor_abdominal).
sintoma_cardinal(intoxicacion_alimentaria, diarrea_acuosa).

evidencia_relacionada(intoxicacion_alimentaria, vomitos).
evidencia_relacionada(intoxicacion_alimentaria, nauseas).
evidencia_relacionada(intoxicacion_alimentaria, dolor_abdominal).
evidencia_relacionada(intoxicacion_alimentaria, diarrea_acuosa).
evidencia_relacionada(intoxicacion_alimentaria, febricula).
evidencia_relacionada(intoxicacion_alimentaria, fatiga).

criterio_minimo(intoxicacion_alimentaria,
    [vomitos, nauseas, dolor_abdominal, diarrea_acuosa],
    3).

factor_riesgo(intoxicacion_alimentaria, consumo_alimento_sospechoso).
factor_riesgo(intoxicacion_alimentaria, comensales_con_mismos_sintomas).

evolucion(intoxicacion_alimentaria, 1, 3).

exclusion(intoxicacion_alimentaria, prueba_copro_ameba, presente).

complicacion(intoxicacion_alimentaria, deshidratacion_aguda).
complicacion(intoxicacion_alimentaria, desequilibrio_electrolitico).

% --- 3.3 Amebiasis intestinal (amebiasis) ------------------------------------
sintoma_cardinal(amebiasis, diarrea_con_moco).
sintoma_cardinal(amebiasis, dolor_abdominal).
sintoma_cardinal(amebiasis, tenesmo_rectal).

evidencia_relacionada(amebiasis, diarrea_con_moco).
evidencia_relacionada(amebiasis, dolor_abdominal).
evidencia_relacionada(amebiasis, tenesmo_rectal).
evidencia_relacionada(amebiasis, sangre_en_heces).
evidencia_relacionada(amebiasis, distension_abdominal).
evidencia_relacionada(amebiasis, febricula).
evidencia_relacionada(amebiasis, prueba_copro_ameba).

criterio_minimo(amebiasis,
    [diarrea_con_moco, dolor_abdominal, tenesmo_rectal, sangre_en_heces,
     prueba_copro_ameba],
    3).

factor_riesgo(amebiasis, consumo_agua_no_potable).
factor_riesgo(amebiasis, consumo_vegetales_crudos_calle).
factor_riesgo(amebiasis, saneamiento_deficiente).

evolucion(amebiasis, 7, 28).

exclusion(amebiasis, copro_negativo_parasitos, presente).

complicacion(amebiasis, absceso_hepatico_amebiano).
complicacion(amebiasis, colitis_fulminante).

% --- 3.4 Gastritis aguda (gastritis) -----------------------------------------
sintoma_cardinal(gastritis, ardor_epigastrico).
sintoma_cardinal(gastritis, nauseas).
sintoma_cardinal(gastritis, plenitud_posprandial).

evidencia_relacionada(gastritis, ardor_epigastrico).
evidencia_relacionada(gastritis, nauseas).
evidencia_relacionada(gastritis, plenitud_posprandial).
evidencia_relacionada(gastritis, vomitos).
evidencia_relacionada(gastritis, dolor_palpacion_epigastrica).
evidencia_relacionada(gastritis, prueba_h_pylori_positiva).

criterio_minimo(gastritis,
    [ardor_epigastrico, nauseas, plenitud_posprandial,
     dolor_palpacion_epigastrica],
    2).

factor_riesgo(gastritis, uso_frecuente_aines).
factor_riesgo(gastritis, consumo_irritantes_alcohol).
factor_riesgo(gastritis, antecedente_h_pylori).

evolucion(gastritis, 2, 14).

exclusion(gastritis, ardor_epigastrico, ausente).

complicacion(gastritis, ulcera_peptica).
complicacion(gastritis, hemorragia_digestiva_alta).

% =============================================================================
%  4. GRUPO 3 — PROBLEMA RESPIRATORIO
%     Sincronizado con prolog/hechos/caso_respiratorio.pl (I4)
% =============================================================================

% --- 4.1 Resfriado común (resfriado_comun) -----------------------------------
sintoma_cardinal(resfriado_comun, congestion_nasal).
sintoma_cardinal(resfriado_comun, rinorrea_acuosa).

evidencia_relacionada(resfriado_comun, congestion_nasal).
evidencia_relacionada(resfriado_comun, rinorrea_acuosa).
evidencia_relacionada(resfriado_comun, estornudos).
evidencia_relacionada(resfriado_comun, odinofagia).
evidencia_relacionada(resfriado_comun, tos).
evidencia_relacionada(resfriado_comun, cefalea).
evidencia_relacionada(resfriado_comun, febricula).
evidencia_relacionada(resfriado_comun, oximetria_normal).

criterio_minimo(resfriado_comun,
    [congestion_nasal, rinorrea_acuosa, estornudos, odinofagia, tos],
    3).

factor_riesgo(resfriado_comun, contacto_enfermo_respiratorio).
factor_riesgo(resfriado_comun, exposicion_frio).

evolucion(resfriado_comun, 2, 10).

exclusion(resfriado_comun, prueba_estreptococo_positiva, presente).
exclusion(resfriado_comun, hipoxemia, presente).

complicacion(resfriado_comun, sinusitis_secundaria).
complicacion(resfriado_comun, otitis_media_aguda).

% --- 4.2 Rinitis alérgica (rinitis_alergica) ---------------------------------
sintoma_cardinal(rinitis_alergica, estornudos).
sintoma_cardinal(rinitis_alergica, rinorrea_acuosa).
sintoma_cardinal(rinitis_alergica, prurito_nasal).

evidencia_relacionada(rinitis_alergica, estornudos).
evidencia_relacionada(rinitis_alergica, rinorrea_acuosa).
evidencia_relacionada(rinitis_alergica, prurito_nasal).
evidencia_relacionada(rinitis_alergica, prurito_ocular).
evidencia_relacionada(rinitis_alergica, congestion_nasal).
evidencia_relacionada(rinitis_alergica, lagrimeo).
evidencia_relacionada(rinitis_alergica, oximetria_normal).

criterio_minimo(rinitis_alergica,
    [estornudos, rinorrea_acuosa, prurito_nasal, prurito_ocular,
     congestion_nasal, lagrimeo],
    3).

factor_riesgo(rinitis_alergica, exposicion_polen).
factor_riesgo(rinitis_alergica, exposicion_polvo).
factor_riesgo(rinitis_alergica, episodios_estacionales_previos).
factor_riesgo(rinitis_alergica, familiar_con_alergia_estacional).
factor_riesgo(rinitis_alergica, asma).

evolucion(rinitis_alergica, 1, 21).

exclusion(rinitis_alergica, fiebre, presente).
exclusion(rinitis_alergica, rinorrea_purulenta, presente).

complicacion(rinitis_alergica, sinusitis_secundaria).
complicacion(rinitis_alergica, exacerbacion_asmatica).

% --- 4.3 Sinusitis aguda (sinusitis) -----------------------------------------
sintoma_cardinal(sinusitis, dolor_facial).
sintoma_cardinal(sinusitis, congestion_nasal).
sintoma_cardinal(sinusitis, rinorrea_purulenta).

evidencia_relacionada(sinusitis, dolor_facial).
evidencia_relacionada(sinusitis, congestion_nasal).
evidencia_relacionada(sinusitis, rinorrea_purulenta).
evidencia_relacionada(sinusitis, cefalea).
evidencia_relacionada(sinusitis, hiposmia).
evidencia_relacionada(sinusitis, fiebre).
evidencia_relacionada(sinusitis, tos).

criterio_minimo(sinusitis,
    [dolor_facial, congestion_nasal, rinorrea_purulenta],
    2).

factor_riesgo(sinusitis, infeccion_respiratoria_previa).
factor_riesgo(sinusitis, episodios_estacionales_previos).

evolucion(sinusitis, 7, 28).

exclusion(sinusitis, dolor_facial, ausente).

complicacion(sinusitis, celulitis_orbitaria).

% --- 4.4 Bronquitis aguda (bronquitis) ---------------------------------------
sintoma_cardinal(bronquitis, tos).
sintoma_cardinal(bronquitis, expectoracion).

evidencia_relacionada(bronquitis, tos).
evidencia_relacionada(bronquitis, expectoracion).
evidencia_relacionada(bronquitis, opresion_toracica).
evidencia_relacionada(bronquitis, sibilancias).
evidencia_relacionada(bronquitis, fatiga).
evidencia_relacionada(bronquitis, febricula).

criterio_minimo(bronquitis,
    [tos, expectoracion, opresion_toracica, sibilancias],
    2).

factor_riesgo(bronquitis, infeccion_respiratoria_previa).
factor_riesgo(bronquitis, exposicion_humo_tabaco).
factor_riesgo(bronquitis, asma).

evolucion(bronquitis, 5, 21).

exclusion(bronquitis, tos, ausente).

complicacion(bronquitis, neumonia_secundaria).
complicacion(bronquitis, broncoespasmo).

% =============================================================================
%  5. SIGNOS Y SÍNTOMAS DE ALARMA (referencia médica obligatoria)
%     sintoma_alarma(EvidenciaId).
% =============================================================================

sintoma_alarma(dolor_abdominal_intenso).
sintoma_alarma(vomitos_persistentes).
sintoma_alarma(sangrado_mucosas).
sintoma_alarma(letargo_irritabilidad).
sintoma_alarma(sangre_en_heces).
sintoma_alarma(deshidratacion_severa).
sintoma_alarma(hematemesis).
sintoma_alarma(melena).
sintoma_alarma(disnea).
sintoma_alarma(hipoxemia).
sintoma_alarma(dolor_toracico_intenso).
sintoma_alarma(disfagia_grave).
sintoma_alarma(edema_periorbitario).
sintoma_alarma(hemoptisis).

% =============================================================================
%  6. CATÁLOGO DE REGLAS DE INFERENCIA PARA EXPLICACIÓN LÓGICA
%     regla(ReglaId, 'Descripción').
% =============================================================================

% Bloque A — Diagnóstico diferencial (r01..r10)
regla(r01, 'Compatibilidad clínica por presencia de síntomas cardinales de la enfermedad').
regla(r02, 'Respaldo diagnóstico por acumulación de evidencias clínicas relacionadas').
regla(r03, 'Compatibilidad epidemiológica por antecedentes y factores de riesgo presentes').
regla(r04, 'Compatibilidad cronológica con la ventana de evolución típica de la enfermedad').
regla(r05, 'Cumplimiento del umbral de criterios mínimos de diagnóstico').
regla(r06, 'Descarte de enfermedad candidata por cumplimiento de un criterio de exclusión').
regla(r07, 'Permanencia de enfermedad candidata como no descartable ante ausencia de exclusión').
regla(r08, 'Identificación de enfermedades asociadas o complicaciones potenciales').
regla(r09, 'Clasificación del nivel de probabilidad diagnóstica según puntaje ponderado').
regla(r10, 'Selección del diagnóstico más probable por máximo único entre candidatas que cumplen los mínimos y no tienen exclusiones').

% Bloque B — Contradicciones y signos de alarma (r11..r13)
regla(r11, 'Detección de contradicción entre declaraciones sobre un mismo hecho con valores opuestos').
regla(r12, 'Detección de contradicción entre una declaración verbal y la evidencia clínica objetiva').
regla(r13, 'Referencia médica por alarma, diagnóstico inconcluso o falta de opciones de tratamiento').

% Bloque C — Seguridad farmacológica y alternativas (r14..r20)
regla(r14, 'Identificación de medicamentos indicados para el diagnóstico más probable').
regla(r15, 'Descarte de medicamento por alergia del paciente al principio activo o a su familia').
regla(r16, 'Descarte de medicamento por contraindicación con el diagnóstico, enfermedad crónica o candidata no descartable').
regla(r17, 'Descarte de medicamento por edad del paciente inferior a la edad mínima segura').
regla(r18, 'Descarte de medicamento contraindicado durante el embarazo en curso').
regla(r19, 'Descarte de medicamento por interacción con el tratamiento actual del paciente').
regla(r20, 'Recomendación de tratamiento seguro y sugerencia de alternativa con distinto principio activo').

% =============================================================================
%  7. TEXTOS LEGIBLES EN ESPAÑOL (texto/2)
%     Nota: los átomos ya declarados con texto/2 en caso_respiratorio.pl usan
%     exactamente la misma cadena para mantener consistencia total.
% =============================================================================

% --- 7.1 Enfermedades candidatas ---------------------------------------------
texto(dengue, 'Dengue').
texto(influenza, 'Influenza').
texto(covid19, 'COVID-19').
texto(faringitis_bacteriana, 'Faringitis bacteriana').
texto(gastroenteritis_viral, 'Gastroenteritis viral').
texto(intoxicacion_alimentaria, 'Intoxicación alimentaria').
texto(amebiasis, 'Amebiasis intestinal').
texto(gastritis, 'Gastritis aguda').
texto(resfriado_comun, 'Resfriado común').
texto(rinitis_alergica, 'Rinitis alérgica').
texto(sinusitis, 'Sinusitis').
texto(bronquitis, 'Bronquitis').

% --- 7.2 Evidencias clínicas: Grupo 1 y generales ----------------------------
texto(fiebre, 'Fiebre').
texto(febricula, 'Febrícula (37.5 a 37.9 °C)').
texto(escalofrios, 'Escalofríos').
texto(cefalea, 'Dolor de cabeza intenso').
texto(mialgias, 'Dolor muscular generalizado').
texto(artralgias, 'Dolor articular').
texto(dolor_retroocular, 'Dolor detrás de los ojos').
texto(exantema, 'Erupción cutánea (exantema)').
texto(fatiga, 'Fatiga y decaimiento marcado').
texto(odinofagia, 'Dolor de garganta al tragar').
texto(exudado_amigdalino, 'Exudado purulento en amígdalas').
texto(adenopatia_cervical, 'Ganglios cervicales inflamados y dolorosos').
texto(anosmia_ageusia, 'Pérdida reciente del olfato o del gusto').
texto(sangrado_mucosas, 'Sangrado de encías o nariz').
texto(letargo_irritabilidad, 'Letargo o irritabilidad marcada').
texto(disfagia_grave, 'Incapacidad para tragar líquidos').
texto(prueba_ns1_positiva, 'Prueba rápida de antígeno NS1 para dengue').
texto(prueba_ns1_negativa, 'Panel serológico NS1 e IgM para dengue').
texto(trombocitopenia, 'Hematología completa con recuento de plaquetas').
texto(prueba_influenza_positiva, 'Prueba rápida de antígeno para influenza A/B').
texto(prueba_influenza_negativa, 'Panel viral respiratorio para influenza A/B').
texto(prueba_covid_positiva, 'Prueba de antígeno/PCR para SARS-CoV-2').
texto(prueba_covid_negativa, 'Panel molecular PCR para SARS-CoV-2').
texto(prueba_estreptococo_positiva, 'Prueba rápida estreptocócica faríngea').
texto(prueba_estreptococo_negativa, 'Cultivo y prueba rápida faríngea estreptocócica').

% --- 7.3 Evidencias clínicas: Grupo 2 (Digestivo) ----------------------------
texto(dolor_abdominal, 'Dolor abdominal tipo cólico').
texto(dolor_abdominal_intenso, 'Dolor abdominal intenso y continuo').
texto(diarrea_acuosa, 'Diarrea líquida abundante sin sangre').
texto(diarrea_con_moco, 'Evacuaciones diarreicas con moco').
texto(sangre_en_heces, 'Presencia de sangre visible en las evacuaciones').
texto(tenesmo_rectal, 'Pujo y sensación de evacuación incompleta (tenesmo)').
texto(distension_abdominal, 'Distensión abdominal y meteorismo').
texto(nauseas, 'Náuseas').
texto(vomitos, 'Vómitos').
texto(vomitos_persistentes, 'Vómitos persistentes que impiden hidratación oral').
texto(ardor_epigastrico, 'Ardor o dolor urente en la boca del estómago').
texto(plenitud_posprandial, 'Sensación de llenura precoz después de comer').
texto(dolor_palpacion_epigastrica, 'Dolor a la palpación en epigastrio').
texto(deshidratacion_severa, 'Signos clínicos de deshidratación grave').
texto(hematemesis, 'Vómito con sangre').
texto(melena, 'Evacuaciones negras alquitranadas (melena)').
texto(prueba_copro_ameba, 'Examen coproparasitológico seriado').
texto(copro_negativo_parasitos, 'Coproparasitológico general de control').
texto(prueba_h_pylori_positiva, 'Prueba de antígeno en heces para Helicobacter pylori').

% --- 7.4 Evidencias clínicas: Grupo 3 (Respiratorio) -------------------------
texto(estornudos, 'Estornudos').
texto(rinorrea_acuosa, 'Secreción nasal acuosa').
texto(rinorrea_purulenta, 'Secreción nasal espesa o purulenta').
texto(prurito_nasal, 'Picor de nariz').
texto(prurito_ocular, 'Picor de ojos').
texto(congestion_nasal, 'Congestión nasal').
texto(lagrimeo, 'Lagrimeo').
texto(dolor_facial, 'Dolor facial').
texto(hiposmia, 'Disminución del sentido del olfato').
texto(tos, 'Tos').
texto(expectoracion, 'Tos con expectoración (flema)').
texto(opresion_toracica, 'Molestia u opresión leve en el pecho al toser').
texto(dolor_toracico_intenso, 'Dolor torácico intenso y persistente').
texto(disnea, 'Dificultad para respirar').
texto(sibilancias, 'Sibilancias').
texto(edema_periorbitario, 'Inflamación alrededor del ojo').
texto(hemoptisis, 'Expectoración con sangre').
texto(oximetria_normal, 'Oximetría en aire ambiente').
texto(hipoxemia, 'Oximetría de pulso con saturación menor de 92 %').

% --- 7.5 Antecedentes y factores de riesgo -----------------------------------
texto(viaje_zona_endemica, 'Viaje reciente a zona endémica con presencia de mosquitos').
texto(picadura_mosquitos, 'Exposición reciente a picaduras de mosquitos').
texto(brote_dengue_comunidad, 'Casos recientes de dengue reportados en su vecindario').
texto(contacto_enfermo_respiratorio, 'Contacto reciente con personas con síntomas gripales').
texto(sin_vacuna_influenza, 'Sin vacunación contra influenza en la temporada actual').
texto(contacto_caso_covid, 'Contacto estrecho con un caso confirmado de COVID-19').
texto(exposicion_espacio_cerrado, 'Asistencia reciente a evento masivo en espacio cerrado').
texto(contacto_faringitis_estreptococica, 'Contacto con caso diagnosticado de faringitis bacteriana').
texto(edad_escolar_adolescente, 'Paciente en edad escolar o adolescente').
texto(consumo_agua_no_potable, 'Consumo reciente de agua sin hervir y vegetales crudos en venta callejera').
texto(consumo_vegetales_crudos_calle, 'Consumo de verduras o frutas crudas en venta callejera').
texto(saneamiento_deficiente, 'Estancia reciente en localidad con saneamiento básico limitado').
texto(consumo_alimento_sospechoso, 'Ingesta reciente de alimentos preparados fuera de refrigeración').
texto(comensales_con_mismos_sintomas, 'Otras personas que comieron lo mismo presentaron síntomas similares').
texto(contacto_familiar_diarrea, 'Conviviente con cuadro reciente de diarrea y vómitos').
texto(brote_gastroenteritis_entorno, 'Brote reciente de gastroenteritis en escuela o trabajo').
texto(uso_frecuente_aines, 'Uso frecuente de antiinflamatorios no esteroideos').
texto(consumo_irritantes_alcohol, 'Consumo frecuente de comidas muy condimentadas, café o alcohol').
texto(antecedente_h_pylori, 'Antecedente previo de infección por Helicobacter pylori').
texto(exposicion_polen, 'Exposición a polen en un parque').
texto(exposicion_polvo, 'Exposición frecuente a polvo').
texto(episodios_estacionales_previos, 'Episodios similares en temporadas anteriores').
texto(familiar_con_alergia_estacional, 'Antecedente familiar de alergia estacional').
texto(exposicion_frio, 'Exposición reciente a cambios bruscos de temperatura').
texto(infeccion_respiratoria_previa, 'Resfriado viral en la semana previa').
texto(exposicion_humo_tabaco, 'Exposición frecuente a humo de tabaco o leña').

% --- 7.6 Complicaciones y enfermedades asociadas -----------------------------
texto(dengue_grave, 'Dengue grave con signos de alarma').
texto(choque_por_dengue, 'Choque hipovolémico por dengue').
texto(neumonia_secundaria, 'Neumonía bacteriana secundaria').
texto(exacerbacion_asmatica, 'Exacerbación aguda de asma bronquial').
texto(neumonia_covid, 'Neumonía viral por SARS-CoV-2').
texto(insuficiencia_respiratoria, 'Insuficiencia respiratoria aguda').
texto(fiebre_reumatica, 'Fiebre reumática aguda').
texto(absceso_periamigdalino, 'Absceso periamigdalino').
texto(deshidratacion_aguda, 'Deshidratación hidroelectrolítica aguda').
texto(desequilibrio_electrolitico, 'Desequilibrio hidroelectrolítico').
texto(absceso_hepatico_amebiano, 'Absceso hepático amebiano').
texto(colitis_fulminante, 'Colitis amebiana fulminante').
texto(ulcera_peptica, 'Úlcera péptica gástrica o duodenal').
texto(hemorragia_digestiva_alta, 'Hemorragia digestiva alta').
texto(sinusitis_secundaria, 'Sinusitis aguda secundaria').
texto(otitis_media_aguda, 'Otitis media aguda').
texto(celulitis_orbitaria, 'Celulitis preseptal u orbitaria').
texto(broncoespasmo, 'Broncoespasmo agudo').

% --- 7.7 Condiciones crónicas y fisiológicas (medicamentos.pl) ---------------
texto(embarazo, 'Embarazo en curso').
texto(hipertension, 'Hipertensión arterial').
texto(enfermedad_hepatica, 'Enfermedad hepática crónica').
texto(enfermedad_renal, 'Enfermedad renal crónica').
texto(asma, 'Asma').

% --- 7.8 Familias farmacológicas (medicamentos.pl) ---------------------------
texto(analgesico_antipiretico, 'Analgésico y antipirético').
texto(aine, 'Antiinflamatorio no esteroideo (AINE)').
texto(salicilatos, 'Salicilatos').
texto(antiviral_neuraminidasa, 'Antiviral inhibidor de neuraminidasa').
texto(antiviral_proteasa, 'Antiviral inhibidor de proteasa').
texto(penicilinas, 'Antibiótico betalactámico (penicilinas)').
texto(macrolidos, 'Antibiótico macrólido').
texto(tetraciclinas, 'Antibiótico tetraciclina').
texto(rehidratante_oral, 'Sales de rehidratación oral').
texto(antidiarreico, 'Antidiarreico inhibidor de motilidad').
texto(antiemetico, 'Antiemético').
texto(nitroimidazoles, 'Antiparasitario y antibacteriano nitroimidazol').
texto(aminoglucosidos, 'Aminoglucósido luminal').
texto(inhibidor_bomba_protones, 'Inhibidor de la bomba de protones').
texto(antagonista_h2, 'Antagonista del receptor H2').
texto(antiacido, 'Antiácido neutralizante').
texto(antihistaminico, 'Antihistamínico H1 de segunda generación').
texto(corticoide_nasal, 'Corticoide intranasal').
texto(descongestionante, 'Descongestionante simpaticomimético').
texto(lavado_nasal, 'Solución isotónica de lavado nasal').
texto(antitusivo, 'Antitusivo de acción central').
texto(mucolitico, 'Mucolítico expectorante').
texto(agonista_beta2, 'Broncodilatador agonista beta-2').

% --- 7.9 Principios activos y tratamientos con interacción -------------------
texto(paracetamol, 'Paracetamol').
texto(ibuprofeno, 'Ibuprofeno').
texto(naproxeno, 'Naproxeno').
texto(acido_acetilsalicilico, 'Ácido acetilsalicílico').
texto(oseltamivir, 'Oseltamivir').
texto(nirmatrelvir_ritonavir, 'Nirmatrelvir + ritonavir').
texto(amoxicilina, 'Amoxicilina').
texto(azitromicina, 'Azitromicina').
texto(doxiciclina, 'Doxiciclina').
texto(sales_rehidratacion, 'Sales de rehidratación oral').
texto(loperamida, 'Loperamida').
texto(ondansetron, 'Ondansetrón').
texto(metronidazol, 'Metronidazol').
texto(tinidazol, 'Tinidazol').
texto(paromomicina, 'Paromomicina').
texto(omeprazol, 'Omeprazol').
texto(famotidina, 'Famotidina').
texto(hidroxido_aluminio_magnesio, 'Hidróxido de aluminio y magnesio').
texto(loratadina, 'Loratadina').
texto(cetirizina, 'Cetirizina').
texto(fluticasona, 'Fluticasona').
texto(pseudoefedrina, 'Pseudoefedrina').
texto(cloruro_sodio_nasal, 'Cloruro de sodio nasal 0.9 %').
texto(dextrometorfano, 'Dextrometorfano').
texto(ambroxol, 'Ambroxol').
texto(salbutamol, 'Salbutamol').
texto(enalapril, 'Enalapril').
texto(losartan, 'Losartán').
texto(warfarina, 'Warfarina').
texto(simvastatina, 'Simvastatina').
texto(amiodarona, 'Amiodarona').
texto(clopidogrel, 'Clopidogrel').
texto(fluoxetina, 'Fluoxetina').
texto(sertralina, 'Sertralina').
texto(propranolol, 'Propranolol').

% --- 7.10 Motivos de descarte y niveles de probabilidad ----------------------
texto(alergia, 'Alergia registrada del paciente').
texto(contraindicacion, 'Contraindicación médica o diagnóstica').
texto(edad, 'Edad inferior a la mínima recomendada').
texto(interaccion, 'Interacción con el tratamiento actual').
texto(alta, 'Probabilidad alta').
texto(media, 'Probabilidad media').
texto(baja, 'Probabilidad baja').
texto(descartada, 'Descartada por criterio de exclusión').
