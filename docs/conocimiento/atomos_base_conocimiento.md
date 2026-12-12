# Diccionario oficial de átomos de la base de conocimiento (T2.2)

Responsable: **I2 (Ingeniero de conocimiento)** · Fecha de publicación al equipo: **08/12/2026**
Contrato de referencia: `docs/tecnica/convenciones.md` (sección 4.4), sincronizado con `prolog/hechos/medicamentos.pl` (I1, PR `#52`) y `prolog/hechos/caso_respiratorio.pl` (I4, PR `#50`).

Todos los identificadores cumplen la convención `snake_case`, en minúsculas, sin tildes ni `ñ`, y dispondrán de su texto legible en español mediante `texto(Id, 'Texto legible')` en `prolog/hechos/enfermedades.pl` o en su archivo de caso correspondiente.

---

## 1. Casos clínicos (`CasoId`)

| Átomo | Título legible | Dificultad | Responsable |
| :--- | :--- | :---: | :---: |
| `caso_fiebre` | `'Fiebre y dolor de cuerpo'` | `basico` | I2 |
| `caso_digestivo` | `'Malestar digestivo'` | `avanzado` | I2 |
| `caso_respiratorio` | `'Problema respiratorio'` | `intermedio` | I4 |

---

## 2. Las 12 enfermedades candidatas (`Enfermedad`)

Estos 12 átomos son idénticos a los empleados en `indicacion/2` y `contraindicacion/2` de `prolog/hechos/medicamentos.pl` y en `candidata/2` de los tres casos:

| Caso | Átomo (`Enfermedad`) | Texto legible (`texto/2`) |
| :--- | :--- | :--- |
| `caso_fiebre` | `dengue` | `'Dengue'` |
| `caso_fiebre` | `influenza` | `'Influenza'` |
| `caso_fiebre` | `covid19` | `'COVID-19'` |
| `caso_fiebre` | `faringitis_bacteriana` | `'Faringitis bacteriana'` |
| `caso_digestivo` | `gastroenteritis_viral` | `'Gastroenteritis viral'` |
| `caso_digestivo` | `intoxicacion_alimentaria` | `'Intoxicación alimentaria'` |
| `caso_digestivo` | `amebiasis` | `'Amebiasis intestinal'` |
| `caso_digestivo` | `gastritis` | `'Gastritis aguda'` |
| `caso_respiratorio` | `resfriado_comun` | `'Resfriado común'` |
| `caso_respiratorio` | `rinitis_alergica` | `'Rinitis alérgica'` |
| `caso_respiratorio` | `sinusitis` | `'Sinusitis'` |
| `caso_respiratorio` | `bronquitis` | `'Bronquitis'` |

---

## 3. Evidencias clínicas (`EvidenciaId`)

Valores permitidos de `Tipo` en `evidencia(CasoId, EvidenciaId, Tipo, Estado)`: `sintoma`, `signo`, `prueba`.

### 3.1 Evidencias generales y del Grupo 1 (Fiebre)

| Átomo (`EvidenciaId`) | Tipo | Texto legible (`texto/2`) |
| :--- | :---: | :--- |
| `fiebre` | `signo` | `'Fiebre'` |
| `febricula` | `signo` | `'Febrícula (37.5 a 37.9 °C)'` |
| `escalofrios` | `sintoma` | `'Escalofríos'` |
| `cefalea` | `sintoma` | `'Dolor de cabeza intenso'` |
| `mialgias` | `sintoma` | `'Dolor muscular generalizado'` |
| `artralgias` | `sintoma` | `'Dolor articular'` |
| `dolor_retroocular` | `sintoma` | `'Dolor detrás de los ojos'` |
| `exantema` | `signo` | `'Erupción cutánea (exantema)'` |
| `fatiga` | `sintoma` | `'Fatiga y decaimiento marcado'` |
| `odinofagia` | `sintoma` | `'Dolor de garganta al tragar'` |
| `exudado_amigdalino` | `signo` | `'Exudado purulento en amígdalas'` |
| `adenopatia_cervical` | `signo` | `'Ganglios cervicales inflamados y dolorosos'` |
| `anosmia_ageusia` | `sintoma` | `'Pérdida reciente del olfato o del gusto'` |
| `sangrado_mucosas` | `signo` | `'Sangrado de encías o nariz'` |
| `letargo_irritabilidad` | `signo` | `'Letargo o irritabilidad marcada'` |
| `disfagia_grave` | `sintoma` | `'Incapacidad para tragar líquidos'` |
| `prueba_ns1_positiva` | `prueba` | `'Prueba rápida de antígeno NS1 para dengue (positiva)'` |
| `prueba_ns1_negativa` | `prueba` | `'Prueba rápida de antígeno NS1 e IgM para dengue (negativa)'` |
| `trombocitopenia` | `prueba` | `'Hematología con plaquetas bajas (trombocitopenia)'` |
| `prueba_influenza_positiva` | `prueba` | `'Prueba rápida de antígeno de influenza A/B (positiva)'` |
| `prueba_influenza_negativa` | `prueba` | `'Prueba rápida de antígeno de influenza A/B (negativa)'` |
| `prueba_covid_positiva` | `prueba` | `'Prueba de antígeno/PCR para SARS-CoV-2 (positiva)'` |
| `prueba_covid_negativa` | `prueba` | `'Prueba de antígeno/PCR para SARS-CoV-2 (negativa)'` |
| `prueba_estreptococo_positiva` | `prueba` | `'Prueba rápida estreptocócica faríngea (positiva)'` |
| `prueba_estreptococo_negativa` | `prueba` | `'Prueba rápida estreptocócica faríngea (negativa)'` |

### 3.2 Evidencias del Grupo 2 (Digestivo)

| Átomo (`EvidenciaId`) | Tipo | Texto legible (`texto/2`) |
| :--- | :---: | :--- |
| `dolor_abdominal` | `sintoma` | `'Dolor abdominal tipo cólico'` |
| `dolor_abdominal_intenso` | `signo` | `'Dolor abdominal intenso y continuo'` |
| `diarrea_acuosa` | `sintoma` | `'Diarrea líquida abundante sin sangre'` |
| `diarrea_con_moco` | `sintoma` | `'Evacuaciones diarreicas con moco'` |
| `sangre_en_heces` | `signo` | `'Presencia de sangre visible en las evacuaciones'` |
| `tenesmo_rectal` | `sintoma` | `'Pujo y sensación de evacuación incompleta (tenesmo)'` |
| `distension_abdominal` | `signo` | `'Distensión abdominal y meteorismo'` |
| `nauseas` | `sintoma` | `'Náuseas'` |
| `vomitos` | `sintoma` | `'Vómitos'` |
| `vomitos_persistentes` | `signo` | `'Vómitos persistentes que impiden hidratación oral'` |
| `ardor_epigastrico` | `sintoma` | `'Ardor o dolor urente en la boca del estómago'` |
| `plenitud_posprandial` | `sintoma` | `'Sensación de llenura precoz después de comer'` |
| `dolor_palpacion_epigastrica` | `signo` | `'Dolor a la palpación en epigastrio'` |
| `deshidratacion_severa` | `signo` | `'Signos clínicos de deshidratación grave'` |
| `hematemesis` | `signo` | `'Vómito con sangre'` |
| `melena` | `signo` | `'Evacuaciones negras alquitranadas (melena)'` |
| `prueba_copro_ameba` | `prueba` | `'Examen coproparasitológico positivo para Entamoeba histolytica'` |
| `copro_negativo_parasitos` | `prueba` | `'Examen coproparasitológico sin parásitos patógenos'` |
| `prueba_h_pylori_positiva` | `prueba` | `'Prueba de antígeno en heces para Helicobacter pylori (positiva)'` |

### 3.3 Evidencias del Grupo 3 (Respiratorio — sincronizadas con `caso_respiratorio.pl`)

| Átomo (`EvidenciaId`) | Tipo | Texto legible (`texto/2`) |
| :--- | :---: | :--- |
| `estornudos` | `sintoma` | `'Estornudos'` |
| `rinorrea_acuosa` | `sintoma` | `'Secreción nasal acuosa'` |
| `rinorrea_purulenta` | `signo` | `'Secreción nasal espesa o purulenta'` |
| `prurito_nasal` | `sintoma` | `'Picor de nariz'` |
| `prurito_ocular` | `sintoma` | `'Picor de ojos'` |
| `congestion_nasal` | `sintoma` | `'Congestión nasal'` |
| `lagrimeo` | `signo` | `'Lagrimeo'` |
| `dolor_facial` | `sintoma` | `'Dolor facial'` |
| `hiposmia` | `sintoma` | `'Disminución del sentido del olfato'` |
| `tos` | `sintoma` | `'Tos'` |
| `expectoracion` | `sintoma` | `'Tos con expectoración (flema)'` |
| `opresion_toracica` | `sintoma` | `'Molestia u opresión leve en el pecho al toser'` |
| `dolor_toracico_intenso` | `signo` | `'Dolor torácico intenso y persistente'` |
| `disnea` | `sintoma` | `'Dificultad para respirar'` |
| `sibilancias` | `signo` | `'Sibilancias'` |
| `edema_periorbitario` | `signo` | `'Inflamación alrededor del ojo'` |
| `hemoptisis` | `signo` | `'Expectoración con sangre'` |
| `oximetria_normal` | `prueba` | `'Oximetría en aire ambiente'` |
| `hipoxemia` | `prueba` | `'Oximetría de pulso con saturación menor de 92 %'` |

---

## 4. Antecedentes y factores de riesgo (`AntecedenteId`)

Valores permitidos de `Tipo` en `antecedente(CasoId, AntecedenteId, Tipo)`: `viaje`, `exposicion`, `alimento`, `contacto`, `cronico`, `otro`.

| Átomo (`AntecedenteId`) | Tipo | Grupo principal | Texto legible (`texto/2`) |
| :--- | :---: | :--- | :--- |
| `viaje_zona_endemica` | `viaje` | Fiebre | `'Viaje reciente a zona endémica con presencia de mosquitos'` |
| `picadura_mosquitos` | `exposicion` | Fiebre | `'Exposición reciente a picaduras de mosquitos'` |
| `brote_dengue_comunidad` | `exposicion` | Fiebre | `'Casos recientes de dengue reportados en su vecindario'` |
| `contacto_enfermo_respiratorio` | `contacto` | Fiebre / Resp. | `'Contacto reciente con personas con síntomas gripales'` |
| `sin_vacuna_influenza` | `otro` | Fiebre | `'Sin vacunación contra influenza en la temporada actual'` |
| `contacto_caso_covid` | `contacto` | Fiebre | `'Contacto estrecho con un caso confirmado de COVID-19'` |
| `exposicion_espacio_cerrado` | `exposicion` | Fiebre | `'Asistencia reciente a evento masivo en espacio cerrado'` |
| `contacto_faringitis_estreptococica` | `contacto` | Fiebre | `'Contacto con caso diagnosticado de faringitis bacteriana'` |
| `edad_escolar_adolescente` | `otro` | Fiebre | `'Paciente en edad escolar o adolescente'` |
| `consumo_agua_no_potable` | `alimento` | Digestivo | `'Consumo reciente de agua sin hervir o de fuente no tratada'` |
| `consumo_vegetales_crudos_calle` | `alimento` | Digestivo | `'Consumo de verduras o frutas crudas en venta callejera'` |
| `saneamiento_deficiente` | `viaje` | Digestivo | `'Estancia reciente en localidad con saneamiento básico limitado'` |
| `consumo_alimento_sospechoso` | `alimento` | Digestivo | `'Ingesta reciente de alimentos preparados fuera de refrigeración'` |
| `comensales_con_mismos_sintomas` | `contacto` | Digestivo | `'Otras personas que comieron lo mismo presentaron síntomas similares'` |
| `contacto_familiar_diarrea` | `contacto` | Digestivo | `'Conviviente con cuadro reciente de diarrea y vómitos'` |
| `brote_gastroenteritis_entorno` | `exposicion` | Digestivo | `'Brote reciente de gastroenteritis en escuela o trabajo'` |
| `uso_frecuente_aines` | `otro` | Digestivo | `'Uso frecuente de antiinflamatorios no esteroideos'` |
| `consumo_irritantes_alcohol` | `alimento` | Digestivo | `'Consumo frecuente de comidas muy condimentadas, café o alcohol'` |
| `antecedente_h_pylori` | `cronico` | Digestivo | `'Antecedente previo de infección por Helicobacter pylori'` |
| `exposicion_polen` | `exposicion` | Respiratorio | `'Exposición a polen en un parque'` |
| `exposicion_polvo` | `exposicion` | Respiratorio | `'Exposición frecuente a polvo'` |
| `episodios_estacionales_previos` | `otro` | Respiratorio | `'Episodios similares en temporadas anteriores'` |
| `familiar_con_alergia_estacional` | `otro` | Respiratorio | `'Antecedente familiar de alergia estacional'` |
| `exposicion_frio` | `exposicion` | Respiratorio | `'Exposición reciente a cambios bruscos de temperatura'` |
| `infeccion_respiratoria_previa` | `otro` | Respiratorio | `'Resfriado viral en la semana previa'` |
| `exposicion_humo_tabaco` | `exposicion` | Respiratorio | `'Exposición frecuente a humo de tabaco o leña'` |
| `asma` | `cronico` | Respiratorio | `'Asma'` |

---

## 5. Condiciones crónicas, familias y principios activos (`medicamentos.pl`)

Átomos sincronizados con `prolog/hechos/medicamentos.pl` (I1) para `enfermedad_cronica/2`, `contraindicacion/2`, `alergia/2`, `tratamiento_actual/2` e `interaccion/2`:

* **Condiciones médicas y fisiológicas:** `embarazo`, `hipertension`, `enfermedad_hepatica`, `enfermedad_renal`, `ulcera_peptica`, `asma`.
* **Familias farmacológicas (`alergia/2` por familia):** `analgesico_antipiretico`, `aine`, `salicilatos`, `antiviral_neuraminidasa`, `antiviral_proteasa`, `penicilinas`, `macrolidos`, `tetraciclinas`, `rehidratante_oral`, `antidiarreico`, `antiemetico`, `nitroimidazoles`, `aminoglucosidos`, `inhibidor_bomba_protones`, `antagonista_h2`, `antiacido`, `antihistaminico`, `corticoide_nasal`, `descongestionante`, `lavado_nasal`, `antitusivo`, `mucolitico`, `agonista_beta2`.
* **Principios activos con interacciones registradas (`tratamiento_actual/2`):** `enalapril`, `losartan`, `warfarina`, `simvastatina`, `amiodarona`, `clopidogrel`, `fluoxetina`, `sertralina`, `propranolol`, `salbutamol`, `hidroxido_aluminio_magnesio`.

---

## 6. Complicaciones o enfermedades asociadas (`Complicacion`)

| Átomo (`Complicacion`) | Enfermedades relacionadas | Texto legible (`texto/2`) |
| :--- | :--- | :--- |
| `dengue_grave` | `dengue` | `'Dengue grave con signos de alarma'` |
| `choque_por_dengue` | `dengue` | `'Choque hipovolémico por dengue'` |
| `neumonia_secundaria` | `influenza`, `bronquitis` | `'Neumonía bacteriana secundaria'` |
| `exacerbacion_asmatica` | `influenza`, `rinitis_alergica` | `'Exacerbación aguda de asma bronquial'` |
| `neumonia_covid` | `covid19` | `'Neumonía viral por SARS-CoV-2'` |
| `insuficiencia_respiratoria` | `covid19` | `'Insuficiencia respiratoria aguda'` |
| `fiebre_reumatica` | `faringitis_bacteriana` | `'Fiebre reumática aguda'` |
| `absceso_periamigdalino` | `faringitis_bacteriana` | `'Absceso periamigdalino'` |
| `deshidratacion_aguda` | `gastroenteritis_viral`, `intoxicacion_alimentaria` | `'Deshidratación hidroelectrolítica aguda'` |
| `desequilibrio_electrolitico` | `intoxicacion_alimentaria` | `'Desequilibrio hidroelectrolítico'` |
| `absceso_hepatico_amebiano` | `amebiasis` | `'Absceso hepático amebiano'` |
| `colitis_fulminante` | `amebiasis` | `'Colitis amebiana fulminante'` |
| `ulcera_peptica` | `gastritis` | `'Úlcera péptica gástrica o duodenal'` |
| `hemorragia_digestiva_alta` | `gastritis` | `'Hemorragia digestiva alta'` |
| `sinusitis_secundaria` | `resfriado_comun`, `rinitis_alergica` | `'Sinusitis aguda secundaria'` |
| `otitis_media_aguda` | `resfriado_comun` | `'Otitis media aguda'` |
| `celulitis_orbitaria` | `sinusitis` | `'Celulitis preseptal u orbitaria'` |
| `broncoespasmo` | `bronquitis` | `'Broncoespasmo agudo'` |
