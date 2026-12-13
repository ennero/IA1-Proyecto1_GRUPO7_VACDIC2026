:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Catálogo de medicamentos (T1.4) — Responsable: I1 (Product Owner)
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4 "Catálogo de medicamentos".
%  Fuentes de cada medicamento: docs/conocimiento/fuentes_medicamentos.md
%
%  AVISO: información de referencia con fines exclusivamente académicos.
%  No sustituye el criterio de un profesional de la salud.
% =============================================================================


% Hechos modificables desde el módulo administrativo (T1.6).
:- dynamic medicamento/4, indicacion/2, contraindicacion/2, interaccion/2,
           edad_minima/2, dosis_referencia/2, dosis_mg_kg/3.
:- discontiguous medicamento/4, indicacion/2, contraindicacion/2, interaccion/2,
           edad_minima/2, dosis_referencia/2, dosis_mg_kg/3.

% -----------------------------------------------------------------------------
%  Átomos usados (deben coincidir con I2 e I4 — ver docs/conocimiento/fuentes_medicamentos.md)
%
%  Enfermedades (12):
%    Caso 1: dengue, influenza, covid19, faringitis_bacteriana
%    Caso 2: gastroenteritis_viral, intoxicacion_alimentaria, amebiasis, gastritis
%    Caso 3: resfriado_comun, rinitis_alergica, sinusitis, bronquitis
%  Condiciones no infecciosas usadas en contraindicacion/2:
%    embarazo, hipertension, enfermedad_hepatica, enfermedad_renal,
%    ulcera_peptica, asma
%  Familias (para alergia/2): aine, salicilatos, penicilinas, macrolidos,
%    tetraciclinas, nitroimidazoles, ...
% -----------------------------------------------------------------------------

% medicamento(MedId, Nombre, PrincipioActivo, Familia).
medicamento(paracetamol_500,      'Paracetamol 500 mg tabletas',            paracetamol,          analgesico_antipiretico).
medicamento(ibuprofeno_400,       'Ibuprofeno 400 mg tabletas',             ibuprofeno,           aine).
medicamento(naproxeno_250,        'Naproxeno 250 mg tabletas',              naproxeno,            aine).
medicamento(acido_acetilsalicilico_500, 'Ácido acetilsalicílico 500 mg tabletas', acido_acetilsalicilico, salicilatos).
medicamento(oseltamivir_75,       'Oseltamivir 75 mg cápsulas',             oseltamivir,          antiviral_neuraminidasa).
medicamento(nirmatrelvir_ritonavir, 'Nirmatrelvir 150 mg + ritonavir 100 mg', nirmatrelvir_ritonavir, antiviral_proteasa).
medicamento(amoxicilina_500,      'Amoxicilina 500 mg cápsulas',            amoxicilina,          penicilinas).
medicamento(azitromicina_500,     'Azitromicina 500 mg tabletas',           azitromicina,         macrolidos).
medicamento(doxiciclina_100,      'Doxiciclina 100 mg cápsulas',            doxiciclina,          tetraciclinas).
medicamento(sales_rehidratacion_oral, 'Sales de rehidratación oral (SRO)',  sales_rehidratacion,  rehidratante_oral).
medicamento(loperamida_2,         'Loperamida 2 mg cápsulas',               loperamida,           antidiarreico).
medicamento(ondansetron_4,        'Ondansetrón 4 mg tabletas',              ondansetron,          antiemetico).
medicamento(metronidazol_500,     'Metronidazol 500 mg tabletas',           metronidazol,         nitroimidazoles).
medicamento(tinidazol_500,        'Tinidazol 500 mg tabletas',              tinidazol,            nitroimidazoles).
medicamento(paromomicina_250,     'Paromomicina 250 mg cápsulas',           paromomicina,         aminoglucosidos).
medicamento(omeprazol_20,         'Omeprazol 20 mg cápsulas',               omeprazol,            inhibidor_bomba_protones).
medicamento(famotidina_20,        'Famotidina 20 mg tabletas',              famotidina,           antagonista_h2).
medicamento(antiacido_al_mg,      'Hidróxido de aluminio y magnesio suspensión', hidroxido_aluminio_magnesio, antiacido).
medicamento(loratadina_10,        'Loratadina 10 mg tabletas',              loratadina,           antihistaminico).
medicamento(cetirizina_10,        'Cetirizina 10 mg tabletas',              cetirizina,           antihistaminico).
medicamento(fluticasona_nasal,    'Fluticasona 50 mcg spray nasal',         fluticasona,          corticoide_nasal).
medicamento(pseudoefedrina_60,    'Pseudoefedrina 60 mg tabletas',          pseudoefedrina,       descongestionante).
medicamento(solucion_salina_nasal, 'Solución salina nasal 0.9 %',           cloruro_sodio_nasal,  lavado_nasal).
medicamento(dextrometorfano_15,   'Dextrometorfano 15 mg jarabe (por 5 mL)', dextrometorfano,     antitusivo).
medicamento(ambroxol_30,          'Ambroxol 30 mg tabletas',                ambroxol,             mucolitico).
medicamento(salbutamol_inhalador, 'Salbutamol 100 mcg inhalador',           salbutamol,           agonista_beta2).

% -----------------------------------------------------------------------------
% indicacion(MedId, Enfermedad).  Las 12 enfermedades tienen al menos uno.
% -----------------------------------------------------------------------------
% Caso 1 — Fiebre y dolor de cuerpo
indicacion(paracetamol_500, dengue).
indicacion(sales_rehidratacion_oral, dengue).
indicacion(paracetamol_500, influenza).
indicacion(ibuprofeno_400, influenza).
indicacion(naproxeno_250, influenza).
indicacion(acido_acetilsalicilico_500, influenza).
indicacion(oseltamivir_75, influenza).
indicacion(paracetamol_500, covid19).
indicacion(ibuprofeno_400, covid19).
indicacion(nirmatrelvir_ritonavir, covid19).
indicacion(amoxicilina_500, faringitis_bacteriana).
indicacion(azitromicina_500, faringitis_bacteriana).
indicacion(paracetamol_500, faringitis_bacteriana).
indicacion(ibuprofeno_400, faringitis_bacteriana).

% Caso 2 — Malestar digestivo
indicacion(sales_rehidratacion_oral, gastroenteritis_viral).
indicacion(loperamida_2, gastroenteritis_viral).
indicacion(ondansetron_4, gastroenteritis_viral).
indicacion(sales_rehidratacion_oral, intoxicacion_alimentaria).
indicacion(ondansetron_4, intoxicacion_alimentaria).
indicacion(metronidazol_500, amebiasis).
indicacion(tinidazol_500, amebiasis).
indicacion(paromomicina_250, amebiasis).
indicacion(omeprazol_20, gastritis).
indicacion(famotidina_20, gastritis).
indicacion(antiacido_al_mg, gastritis).

% Caso 3 — Problema respiratorio
indicacion(paracetamol_500, resfriado_comun).
indicacion(ibuprofeno_400, resfriado_comun).
indicacion(pseudoefedrina_60, resfriado_comun).
indicacion(solucion_salina_nasal, resfriado_comun).
indicacion(loratadina_10, rinitis_alergica).
indicacion(cetirizina_10, rinitis_alergica).
indicacion(fluticasona_nasal, rinitis_alergica).
indicacion(pseudoefedrina_60, rinitis_alergica). % solo para la congestión nasal
indicacion(amoxicilina_500, sinusitis).
indicacion(doxiciclina_100, sinusitis).
indicacion(fluticasona_nasal, sinusitis).
indicacion(solucion_salina_nasal, sinusitis).
indicacion(pseudoefedrina_60, sinusitis).
indicacion(dextrometorfano_15, bronquitis).
indicacion(ambroxol_30, bronquitis).
indicacion(salbutamol_inhalador, bronquitis).
indicacion(paracetamol_500, bronquitis).

% -----------------------------------------------------------------------------
% contraindicacion(MedId, Condicion).
%   Condicion = enfermedad diagnosticada, enfermedad crónica o embarazo.
% -----------------------------------------------------------------------------
% AINE y salicilatos: riesgo de sangrado en dengue (requisito del enunciado).
contraindicacion(ibuprofeno_400, dengue).
contraindicacion(naproxeno_250, dengue).
contraindicacion(acido_acetilsalicilico_500, dengue).
contraindicacion(ibuprofeno_400, gastritis).
contraindicacion(naproxeno_250, gastritis).
contraindicacion(acido_acetilsalicilico_500, gastritis).
contraindicacion(ibuprofeno_400, ulcera_peptica).
contraindicacion(naproxeno_250, ulcera_peptica).
contraindicacion(acido_acetilsalicilico_500, ulcera_peptica).
contraindicacion(ibuprofeno_400, enfermedad_renal).
contraindicacion(naproxeno_250, enfermedad_renal).
contraindicacion(ibuprofeno_400, embarazo).
contraindicacion(naproxeno_250, embarazo).
contraindicacion(acido_acetilsalicilico_500, embarazo).
contraindicacion(ibuprofeno_400, asma).
contraindicacion(paracetamol_500, enfermedad_hepatica).
% Antibióticos y antiparasitarios
contraindicacion(doxiciclina_100, embarazo).
contraindicacion(metronidazol_500, embarazo).
contraindicacion(tinidazol_500, embarazo).
contraindicacion(metronidazol_500, enfermedad_hepatica).
% Antidiarreico: no usar en diarrea invasiva (disentería) ni intoxicación con fiebre.
contraindicacion(loperamida_2, amebiasis).
contraindicacion(loperamida_2, intoxicacion_alimentaria).
contraindicacion(loperamida_2, dengue).
% Descongestionante sistémico
contraindicacion(pseudoefedrina_60, hipertension).
contraindicacion(pseudoefedrina_60, embarazo).
% Antitusivo
contraindicacion(dextrometorfano_15, asma).
% Antivirales
contraindicacion(nirmatrelvir_ritonavir, enfermedad_hepatica).
contraindicacion(nirmatrelvir_ritonavir, enfermedad_renal).

% -----------------------------------------------------------------------------
% interaccion(MedId, PrincipioActivoQueYaToma).
% -----------------------------------------------------------------------------
interaccion(ibuprofeno_400, enalapril).            % reduce efecto antihipertensivo, daño renal
interaccion(naproxeno_250, enalapril).
interaccion(ibuprofeno_400, losartan).
interaccion(naproxeno_250, losartan).
interaccion(ibuprofeno_400, warfarina).            % riesgo de sangrado
interaccion(naproxeno_250, warfarina).
interaccion(acido_acetilsalicilico_500, warfarina).
interaccion(metronidazol_500, warfarina).          % potencia el anticoagulante
interaccion(tinidazol_500, warfarina).
interaccion(nirmatrelvir_ritonavir, simvastatina). % ritonavir inhibe CYP3A4
interaccion(nirmatrelvir_ritonavir, warfarina).
interaccion(azitromicina_500, amiodarona).         % prolongación del QT
interaccion(ondansetron_4, amiodarona).
interaccion(omeprazol_20, clopidogrel).            % reduce la activación del clopidogrel
interaccion(pseudoefedrina_60, enalapril).         % eleva la presión arterial
interaccion(pseudoefedrina_60, losartan).
interaccion(pseudoefedrina_60, salbutamol).        % suma efectos cardiovasculares (caso 3)
interaccion(dextrometorfano_15, fluoxetina).       % síndrome serotoninérgico
interaccion(dextrometorfano_15, sertralina).
interaccion(salbutamol_inhalador, propranolol).    % betabloqueador antagoniza el efecto
interaccion(doxiciclina_100, hidroxido_aluminio_magnesio). % reduce absorción

% -----------------------------------------------------------------------------
% edad_minima(MedId, Anios).  Para la presentación indicada en el catálogo.
% -----------------------------------------------------------------------------
edad_minima(paracetamol_500, 12).
edad_minima(ibuprofeno_400, 12).
edad_minima(naproxeno_250, 16).
edad_minima(acido_acetilsalicilico_500, 16).   % síndrome de Reye
edad_minima(oseltamivir_75, 13).
edad_minima(nirmatrelvir_ritonavir, 12).
edad_minima(amoxicilina_500, 12).
edad_minima(azitromicina_500, 12).
edad_minima(doxiciclina_100, 8).               % tinción dental en menores de 8
edad_minima(sales_rehidratacion_oral, 0).
edad_minima(loperamida_2, 12).
edad_minima(ondansetron_4, 4).
edad_minima(metronidazol_500, 12).
edad_minima(tinidazol_500, 12).
edad_minima(paromomicina_250, 12).
edad_minima(omeprazol_20, 12).
edad_minima(famotidina_20, 12).
edad_minima(antiacido_al_mg, 12).
edad_minima(loratadina_10, 6).
edad_minima(cetirizina_10, 6).
edad_minima(fluticasona_nasal, 4).
edad_minima(pseudoefedrina_60, 12).
edad_minima(solucion_salina_nasal, 0).
edad_minima(dextrometorfano_15, 12).
edad_minima(ambroxol_30, 12).
edad_minima(salbutamol_inhalador, 4).

% -----------------------------------------------------------------------------
% dosis_referencia(MedId, 'Texto').  Dosis orientativa para adulto.
% -----------------------------------------------------------------------------
dosis_referencia(paracetamol_500, '500 mg a 1 g cada 6 a 8 horas; máximo 3 g al día.').
dosis_referencia(ibuprofeno_400, '400 mg cada 8 horas con alimentos; máximo 1200 mg al día sin receta.').
dosis_referencia(naproxeno_250, '250 a 500 mg cada 12 horas con alimentos; máximo 1000 mg al día.').
dosis_referencia(acido_acetilsalicilico_500, '500 mg cada 6 a 8 horas; máximo 3 g al día.').
dosis_referencia(oseltamivir_75, '75 mg cada 12 horas durante 5 días, idealmente en las primeras 48 horas.').
dosis_referencia(nirmatrelvir_ritonavir, '300 mg de nirmatrelvir + 100 mg de ritonavir cada 12 horas durante 5 días.').
dosis_referencia(amoxicilina_500, '500 mg cada 8 horas (o 1 g cada 12 horas) durante 10 días en faringitis.').
dosis_referencia(azitromicina_500, '500 mg una vez al día durante 3 días.').
dosis_referencia(doxiciclina_100, '100 mg cada 12 horas durante 5 a 7 días.').
dosis_referencia(sales_rehidratacion_oral, 'Un sobre en 1 litro de agua segura; tomar a sorbos después de cada evacuación.').
dosis_referencia(loperamida_2, '4 mg al inicio y 2 mg tras cada evacuación líquida; máximo 16 mg al día con indicación médica.').
dosis_referencia(ondansetron_4, '4 a 8 mg cada 8 horas según necesidad.').
dosis_referencia(metronidazol_500, '500 a 750 mg cada 8 horas durante 7 a 10 días.').
dosis_referencia(tinidazol_500, '2 g una vez al día durante 3 días.').
dosis_referencia(paromomicina_250, '25 a 35 mg/kg/día divididos en 3 tomas durante 5 días.').
dosis_referencia(omeprazol_20, '20 mg una vez al día antes del desayuno durante 4 a 8 semanas.').
dosis_referencia(famotidina_20, '20 mg cada 12 horas.').
dosis_referencia(antiacido_al_mg, '10 a 20 mL entre comidas y al acostarse; separar 2 horas de otros medicamentos.').
dosis_referencia(loratadina_10, '10 mg una vez al día.').
dosis_referencia(cetirizina_10, '10 mg una vez al día.').
dosis_referencia(fluticasona_nasal, '2 aplicaciones en cada fosa nasal una vez al día.').
dosis_referencia(pseudoefedrina_60, '60 mg cada 4 a 6 horas; máximo 240 mg al día.').
dosis_referencia(solucion_salina_nasal, '2 a 3 aplicaciones en cada fosa nasal varias veces al día.').
dosis_referencia(dextrometorfano_15, '15 a 30 mg cada 6 a 8 horas; máximo 120 mg al día.').
dosis_referencia(ambroxol_30, '30 mg cada 8 horas.').
dosis_referencia(salbutamol_inhalador, '1 a 2 inhalaciones (100 a 200 mcg) cada 4 a 6 horas según necesidad.').

% -----------------------------------------------------------------------------
% dosis_mg_kg(MedId, MgPorKg, MaxMgDia).  Solo para el opcional TO.2 (I2).
% -----------------------------------------------------------------------------
dosis_mg_kg(paracetamol_500, 15, 3000).
dosis_mg_kg(ibuprofeno_400, 10, 1200).
dosis_mg_kg(amoxicilina_500, 25, 3000).
dosis_mg_kg(azitromicina_500, 10, 500).
dosis_mg_kg(metronidazol_500, 12, 2250).
dosis_mg_kg(paromomicina_250, 10, 3000).
