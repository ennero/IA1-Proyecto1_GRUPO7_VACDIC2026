# Investigación de fuentes médicas de las 12 enfermedades (T2.2)

Responsable: **I2 (Ingeniero de conocimiento)** · Fecha de consulta y consolidación: **08/12/2026**
Archivos destino en la base de conocimiento: `prolog/hechos/enfermedades.pl`, `prolog/hechos/caso_fiebre.pl` y `prolog/hechos/caso_digestivo.pl` (integrados con `prolog/hechos/caso_respiratorio.pl` y `prolog/hechos/medicamentos.pl`).

> **Aviso académico:** Este documento sintetiza criterios clínicos generales con fines exclusivamente académicos para el modelado simbólico en Prolog. No sustituye el juicio clínico de un profesional de la salud ni debe emplearse con pacientes reales.

---

## 1. Resumen de cobertura clínica

Se documentan las **12 enfermedades candidatas** distribuidas en los **3 casos clínicos obligatorios** del proyecto (4 candidatas por caso). Para cada enfermedad se especifican los seis ejes requeridos por el motor de inferencia:

1. **Síntomas cardinales y evidencias clínicas** (`sintoma_cardinal/2`, `evidencia_relacionada/2`).
2. **Criterios mínimos de diagnóstico y factores de riesgo** (`criterio_minimo/3`, `factor_riesgo/2`).
3. **Criterios de exclusión diagnóstica** (`exclusion/3`).
4. **Evolución temporal típica en días** (`evolucion/3`).
5. **Complicaciones o enfermedades asociadas** (`complicacion/2`).
6. **Signos y síntomas de alarma que obligan a referencia médica** (`sintoma_alarma/1`).

| Grupo clínico | Caso asociado | Enfermedades candidatas (`snake_case`) |
| :--- | :--- | :--- |
| **1. Fiebre y dolor de cuerpo** | `caso_fiebre` | `dengue`, `influenza`, `covid19`, `faringitis_bacteriana` |
| **2. Malestar digestivo** | `caso_digestivo` | `gastroenteritis_viral`, `intoxicacion_alimentaria`, `amebiasis`, `gastritis` |
| **3. Problema respiratorio** | `caso_respiratorio` | `resfriado_comun`, `rinitis_alergica`, `sinusitis`, `bronquitis` |

---

## 2. Grupo 1 — Fiebre y dolor de cuerpo (`caso_fiebre`)

En los síndromes febriles agudos las etapas iniciales comparten fiebre, cefalea y mialgias. Según las guías de la OPS/OMS, en zonas endémicas **no debe administrarse ningún AINE (ibuprofeno, naproxeno) ni salicilato (ácido acetilsalicílico) mientras el dengue no haya sido descartado**, por el riesgo de hemorragia asociada a trombocitopenia y disfunción plaquetaria.

### 2.1 Dengue (`dengue`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* fiebre alta de inicio súbito (`fiebre`), dolor retroocular que empeora con el movimiento ocular (`dolor_retroocular`), mialgias intensas (`mialgias`).
  * *Evidencias de apoyo:* artralgias (`artralgias`), cefalea intensa (`cefalea`), exantema maculopapular (`exantema`), náuseas (`nauseas`), prueba rápida de antígeno NS1 reactiva en los primeros 5 días (`prueba_ns1_positiva`) y trombocitopenia/leucopenia en hematología (`trombocitopenia`). Típicamente carece de síntomas respiratorios altos prominentes (tos o rinorrea).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* fiebre aguda acompañada de al menos 2 hallazgos clásicos (`dolor_retroocular`, `mialgias`, `artralgias`, `exantema`, `cefalea`, `nauseas`, `trombocitopenia` o `prueba_ns1_positiva`). En el modelo: al menos **3 coincidencias** sobre la lista diagnóstica incluyendo `fiebre`.
  * *Factores de riesgo:* viaje o residencia en zona endémica en los últimos 14 días (`viaje_zona_endemica`), exposición a picaduras de mosquitos *Aedes* (`picadura_mosquitos`), brote comunitario activo (`brote_dengue_comunidad`).
* **Criterios de exclusión:**
  * Prueba combinada negativa confiable para dengue (`prueba_ns1_negativa`, `presente`) acompañada de foco bacteriano localizado exclusivo, o evolución febril continua mayor de 10 días incompatible con la fase febril aguda. *(Si no se realiza o no resulta negativa la prueba específica en paciente expuesto, el dengue permanece como `no_descartable` y bloquea el uso de AINE).*
* **Evolución temporal típica:** fase febril aguda de **2 a 7 días** (`evolucion(dengue, 2, 7)`).
* **Complicaciones asociadas:** dengue grave con extravasación de plasma (`dengue_grave`) y choque hipovolémico por dengue (`choque_por_dengue`).
* **Signos de alarma (referencia médica obligatoria):** dolor abdominal intenso y continuo (`dolor_abdominal_intenso`), vómitos persistentes (`vomitos_persistentes`), sangrado de mucosas como epistaxis o gingivorragia (`sangrado_mucosas`), letargo o irritabilidad (`letargo_irritabilidad`).
* **Fuentes:** [F1] OPS/OMS (Guía de dengue para las Américas); [F2] OMS (Nota descriptiva de dengue y dengue grave); [F3] MedlinePlus (Dengue).

### 2.2 Influenza estacional (`influenza`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* fiebre de inicio abrupto (`fiebre`), tos seca o no productiva (`tos`), mialgias marcadas (`mialgias`).
  * *Evidencias de apoyo:* cefalea (`cefalea`), fatiga o postración intensa (`fatiga`), odinofagia leve a moderada (`odinofagia`), rinorrea acuosa (`rinorrea_acuosa`), escalofríos (`escalofrios`) y prueba rápida de antígeno viral para influenza A/B positiva (`prueba_influenza_positiva`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* cuadro respiratorio febril agudo con al menos **3 hallazgos** entre `[fiebre, tos, mialgias, cefalea, fatiga, prueba_influenza_positiva]`.
  * *Factores de riesgo:* contacto reciente con persona con cuadro gripal (`contacto_enfermo_respiratorio`), ausencia de vacunación estacional contra influenza (`sin_vacuna_influenza`).
* **Criterios de exclusión:**
  * Prueba diagnóstica de influenza negativa (`prueba_influenza_negativa`, `presente`) o confirmación etiológica excluyente con ausencia total de síntomas respiratorios (`tos` ausente junto con `prueba_ns1_positiva` presente).
* **Evolución temporal típica:** **2 a 7 días** para el cuadro febril agudo (`evolucion(influenza, 2, 7)`), aunque la tos y fatiga residuales pueden extenderse más.
* **Complicaciones asociadas:** neumonía viral primaria o bacteriana secundaria (`neumonia_secundaria`) y exacerbación de asma o enfermedad pulmonar crónica (`exacerbacion_asmatica`).
* **Signos de alarma:** dificultad para respirar (`disnea`), dolor u opresión torácica persistente (`dolor_toracico_intenso`), hipoxemia (`hipoxemia`).
* **Fuentes:** [F4] OMS (Gripe estacional); [F5] MedlinePlus (Gripe / Influenza); [F6] CDC (Resumen clínico de antivirales para influenza).

### 2.3 COVID-19 (`covid19`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* fiebre o escalofríos (`fiebre`), tos seca persistente (`tos`), pérdida reciente del olfato o del gusto (`anosmia_ageusia`).
  * *Evidencias de apoyo:* fatiga (`fatiga`), mialgias (`mialgias`), cefalea (`cefalea`), odinofagia (`odinofagia`), congestión nasal (`congestion_nasal`), disnea (`disnea`) y prueba molecular o de antígeno SARS-CoV-2 positiva (`prueba_covid_positiva`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[fiebre, tos, anosmia_ageusia, fatiga, disnea, prueba_covid_positiva]`.
  * *Factores de riesgo:* contacto estrecho con caso confirmado de COVID-19 (`contacto_caso_covid`), asistencia reciente a espacios cerrados aglomerados sin ventilación (`exposicion_espacio_cerrado`).
* **Criterios de exclusión:**
  * Prueba diagnóstica específica para SARS-CoV-2 negativa (`prueba_covid_negativa`, `presente`).
* **Evolución temporal típica:** **2 a 14 días** de cuadro sintomático agudo (`evolucion(covid19, 2, 14)`).
* **Complicaciones asociadas:** neumonía intersticial bilateral (`neumonia_covid`) e insuficiencia respiratoria aguda (`insuficiencia_respiratoria`).
* **Signos de alarma:** dificultad respiratoria (`disnea`), saturación de oxígeno baja (`hipoxemia`), dolor torácico persistente (`dolor_toracico_intenso`), confusión o letargo (`letargo_irritabilidad`).
* **Fuentes:** [F7] OMS (Enfermedad por coronavirus COVID-19); [F8] MedlinePlus (COVID-19).

### 2.4 Faringitis bacteriana estreptocócica (`faringitis_bacteriana`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* dolor faríngeo intenso al deglutir (`odinofagia`), fiebre (`fiebre`), exudado amigdalino purulento (`exudado_amigdalino`).
  * *Evidencias de apoyo:* adenopatías cervicales anteriores dolorosas (`adenopatia_cervical`), cefalea (`cefalea`), ausencia de tos (criterio clásico de Centor) y prueba rápida estreptocócica positiva (`prueba_estreptococo_positiva`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo (basado en criterios de Centor / IDSA):* al menos **3 hallazgos** entre `[fiebre, odinofagia, exudado_amigdalino, adenopatia_cervical, prueba_estreptococo_positiva]`.
  * *Factores de riesgo:* contacto cercano con caso de faringitis estreptocócica (`contacto_faringitis_estreptococica`), edad escolar o adolescente (`edad_escolar_adolescente`).
* **Criterios de exclusión:**
  * Ausencia de dolor de garganta (`odinofagia`, `ausente`), presencia de tos prominente con rinorrea viral típica cuando la prueba rápida estreptocócica es negativa (`prueba_estreptococo_negativa`, `presente`), o prueba NS1 positiva para dengue (`prueba_ns1_positiva`, `presente`). (La guía IDSA destaca que tos, rinorrea y disfonía sugieren fuertemente etiología viral).
* **Evolución temporal típica:** **2 a 7 días** (`evolucion(faringitis_bacteriana, 2, 7)`).
* **Complicaciones asociadas:** fiebre reumática aguda (`fiebre_reumatica`) y absceso periamigdalino (`absceso_periamigdalino`).
* **Signos de alarma:** incapacidad para deglutir líquidos o babeo por obstrucción faríngea (`disfagia_grave`), dificultad respiratoria (`disnea`).
* **Fuentes:** [F9] IDSA Guideline for Group A Streptococcal Pharyngitis (Shulman et al., 2012); [F10] MedlinePlus (Amigdalitis estreptocócica).

---

## 3. Grupo 2 — Malestar digestivo (`caso_digestivo`)

El diagnóstico diferencial digestivo se apoya decisivamente en tres variables destacadas por el enunciado: **tiempo de evolución** (cuadros hiperagudos de horas/pocos días frente a cuadros subagudos ≥ 7 días), **antecedentes alimentarios o hídricos** y **resultados del examen coproparasitológico**.

### 3.1 Gastroenteritis viral aguda (`gastroenteritis_viral`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* diarrea acuosa no sanguinolenta (`diarrea_acuosa`), náuseas (`nauseas`), vómitos (`vomitos`).
  * *Evidencias de apoyo:* dolor o cólico abdominal difuso (`dolor_abdominal`), febrícula (`febricula`), mialgias leves (`mialgias`) y examen coproparasitológico sin parásitos ni leucocitos fecales (`copro_negativo_parasitos`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[diarrea_acuosa, nauseas, vomitos, dolor_abdominal, copro_negativo_parasitos]`.
  * *Factores de riesgo:* contacto con familiares o compañeros con diarrea/vómitos recientes (`contacto_familiar_diarrea`), asistencia a guardería, escuela o comedor colectivo (`brote_gastroenteritis_entorno`).
* **Criterios de exclusión:**
  * Presencia de sangre franca en las heces (`sangre_en_heces`, `presente`) o identificación de parásitos invasivos en heces (`prueba_copro_ameba`, `presente`).
* **Evolución temporal típica:** inicio rápido y resolución autolimitada en **1 a 5 días** (`evolucion(gastroenteritis_viral, 1, 5)`).
* **Complicaciones asociadas:** deshidratación hidroelectrolítica aguda (`deshidratacion_aguda`).
* **Signos de alarma:** signos de deshidratación grave como oliguria o mucosa seca marcada (`deshidratacion_severa`), vómitos incoercibles que impiden hidratación oral (`vomitos_persistentes`).
* **Fuentes:** [F11] OMS (Enfermedades diarreicas); [F12] OMS/UNICEF (Clinical management of acute diarrhoea); [F13] MedlinePlus (Gastroenteritis viral).

### 3.2 Intoxicación alimentaria aguda (`intoxicacion_alimentaria`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* inicio súbito de vómitos (`vomitos`), cólicos abdominales (`dolor_abdominal`), diarrea acuosa aguda (`diarrea_acuosa`).
  * *Evidencias de apoyo:* náuseas intensas (`nauseas`), febrícula ocasional (`febricula`), debilidad general (`fatiga`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[vomitos, nauseas, dolor_abdominal, diarrea_acuosa]` tras ingesta sospechosa reciente.
  * *Factores de riesgo:* ingesta en las últimas 6–24 horas de alimentos mal refrigerados, lácteos, mayonesas o carnes en mal estado (`consumo_alimento_sospechoso`), varios comensales afectados tras la misma comida (`comensales_con_mismos_sintomas`).
* **Criterios de exclusión:**
  * Hallazgo confirmado de *Entamoeba histolytica* en examen coproparasitológico (`prueba_copro_ameba`, `presente`) o cuadro subagudo mayor de 7 días sin vómitos iniciales.
* **Evolución temporal típica:** cuadro hiperagudo de **1 a 3 días** (`evolucion(intoxicacion_alimentaria, 1, 3)`).
* **Complicaciones asociadas:** deshidratación aguda (`deshidratacion_aguda`) y desequilibrio electrolítico (`desequilibrio_electrolitico`).
* **Signos de alarma:** vómitos incoercibles (`vomitos_persistentes`), deshidratación grave (`deshidratacion_severa`), sangre en las heces (`sangre_en_heces`).
* **Fuentes:** [F14] OMS (Inocuidad de los alimentos); [F15] MedlinePlus (Intoxicación alimentaria).

### 3.3 Amebiasis intestinal (`amebiasis`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* evacuaciones diarreicas frecuentes con moco (`diarrea_con_moco`), dolor abdominal tipo cólico (`dolor_abdominal`), tenesmo rectal (`tenesmo_rectal`).
  * *Evidencias de apoyo:* evacuaciones con sangre visible — disentería amebiana (`sangre_en_heces`), flatulencia o distensión abdominal (`distension_abdominal`), febrícula ocasional (`febricula`), pérdida leve de peso y **examen coproparasitológico positivo para trofozoítos o quistes de *Entamoeba histolytica*** (`prueba_copro_ameba`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[diarrea_con_moco, dolor_abdominal, tenesmo_rectal, sangre_en_heces, prueba_copro_ameba]`.
  * *Factores de riesgo:* consumo de agua sin hervir o no potable (`consumo_agua_no_potable`), ingesta de vegetales o frutas crudas lavadas con agua no tratada en ventas callejeras (`consumo_vegetales_crudos_calle`), viaje o residencia en área con saneamiento deficiente (`saneamiento_deficiente`).
* **Criterios de exclusión:**
  * Examen coproparasitológico y antigénico seriado negativo para *E. histolytica* (`copro_negativo_parasitos`, `presente`) o ausencia completa de evacuaciones diarreicas (`diarrea_con_moco` ausente y `diarrea_acuosa` ausente).
* **Evolución temporal típica:** instalación insidiosa o subaguda de **7 a 28 días** (`evolucion(amebiasis, 7, 28)`), lo que la distingue claramente de la intoxicación alimentaria y la gastroenteritis viral.
* **Complicaciones asociadas:** absceso hepático amebiano (`absceso_hepatico_amebiano`) y colitis amebiana fulminante o perforación (`colitis_fulminante`).
* **Signos de alarma:** presencia de sangre en las evacuaciones / disentería (`sangre_en_heces`), dolor abdominal intenso con defensa (`dolor_abdominal_intenso`), deshidratación severa (`deshidratacion_severa`). *(Además, en embarazo los nitroimidazoles sistémicos como metronidazol y tinidazol están contraindicados en el catálogo, requiriendo evaluación médica y alternativa luminal segura como paromomicina).*
* **Fuentes:** [F16] MedlinePlus (Amebiasis); [F11] OMS (Enfermedades diarreicas); [F17] CDC DPDx (Amebiasis Treatment — citado en `docs/conocimiento/fuentes_medicamentos.md`).

### 3.4 Gastritis aguda (`gastritis`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* dolor o ardor urente en epigastrio (`ardor_epigastrico`), náuseas (`nauseas`), plenitud posprandial precoz (`plenitud_posprandial`).
  * *Evidencias de apoyo:* vómitos ocasionales (`vomitos`), hipersensibilidad epigástrica a la palpación (`dolor_palpacion_epigastrica`) y prueba de antígeno en heces o aliento para *Helicobacter pylori* positiva cuando es infecciosa (`prueba_h_pylori_positiva`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **2 hallazgos** del tracto digestivo superior entre `[ardor_epigastrico, nauseas, plenitud_posprandial, dolor_palpacion_epigastrica]`.
  * *Factores de riesgo:* uso frecuente o reciente de AINE como ibuprofeno o naproxeno (`uso_frecuente_aines`), consumo de irritantes gástricos, café excesivo o alcohol (`consumo_irritantes_alcohol`), antecedente de infección por *H. pylori* (`antecedente_h_pylori`).
* **Criterios de exclusión:**
  * Ausencia de ardor o dolor epigástrico (`ardor_epigastrico`, `ausente`) acompañada de síndrome disentérico bajo (`diarrea_con_moco`, `presente` o `prueba_copro_ameba`, `presente`).
* **Evolución temporal típica:** **2 a 14 días** en episodios agudos (`evolucion(gastritis, 2, 14)`).
* **Complicaciones asociadas:** úlcera péptica gástrica o duodenal (`ulcera_peptica`) y hemorragia digestiva alta (`hemorragia_digestiva_alta`).
* **Signos de alarma:** vómito con sangre o en "posos de café" (`hematemesis`), evacuaciones negras alquitranadas (`melena`).
* **Fuentes:** [F18] MedlinePlus (Gastritis).

---

## 4. Grupo 3 — Problema respiratorio (`caso_respiratorio`)

Los identificadores de síntomas, signos, pruebas y antecedentes de este grupo están **100 % sincronizados** con `prolog/hechos/caso_respiratorio.pl` (integrado por I4 en el PR `#50`) y con `prolog/hechos/medicamentos.pl` (integrado por I1 en el PR `#52`).

### 4.1 Resfriado común (`resfriado_comun`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* congestión nasal (`congestion_nasal`), secreción nasal inicialmente acuosa (`rinorrea_acuosa`).
  * *Evidencias de apoyo:* estornudos (`estornudos`), dolor o irritación de garganta (`odinofagia`), tos leve (`tos`), cefalea leve (`cefalea`), febrícula ocasional (`febricula`) y oximetría normal (`oximetria_normal`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[congestion_nasal, rinorrea_acuosa, estornudos, odinofagia, tos]`.
  * *Factores de riesgo:* contacto reciente con persona resfriada (`contacto_enfermo_respiratorio`), exposición a cambios bruscos de temperatura o estación fría (`exposicion_frio`).
* **Criterios de exclusión:**
  * Fiebre alta persistente con exudado purulento estreptocócico (`prueba_estreptococo_positiva`, `presente`) o hipoxemia/infiltrado neumónico (`hipoxemia`, `presente`). *(En `caso_respiratorio` no presenta criterio de exclusión, quedando como diagnóstico diferencial `no_descartable` con menor puntaje que rinitis alérgica por la ausencia de prurito ocular/nasal y de factores alérgicos).*
* **Evolución temporal típica:** **2 a 10 días**, con pico entre los días 2 y 3 (`evolucion(resfriado_comun, 2, 10)`).
* **Complicaciones asociadas:** sinusitis aguda secundaria (`sinusitis_secundaria`) y otitis media aguda (`otitis_media_aguda`).
* **Signos de alarma:** dificultad para respirar (`disnea`), saturación de oxígeno reducida (`hipoxemia`).
* **Fuentes:** [F19] MedlinePlus (Resfriado común).

### 4.2 Rinitis alérgica (`rinitis_alergica`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* estornudos en salvas (`estornudos`), secreción nasal clara y acuosa (`rinorrea_acuosa`), picor de nariz (`prurito_nasal`).
  * *Evidencias de apoyo:* picor de ojos (`prurito_ocular`), lagrimeo (`lagrimeo`), congestión nasal (`congestion_nasal`) y oximetría en aire ambiente normal (`oximetria_normal`). El prurito nasal y ocular es el principal diferenciador clínico frente al resfriado común.
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **3 hallazgos** entre `[estornudos, rinorrea_acuosa, prurito_nasal, prurito_ocular, congestion_nasal, lagrimeo]`.
  * *Factores de riesgo:* exposición reciente a polen al aire libre (`exposicion_polen`), exposición frecuente a polvo o ácaros (`exposicion_polvo`), episodios similares en temporadas anteriores (`episodios_estacionales_previos`), antecedente familiar de alergia estacional (`familiar_con_alergia_estacional`) y coexistencia de atopia/asma (`asma`).
* **Criterios de exclusión:**
  * Presencia de fiebre (`fiebre`, `presente`) o secreción purulenta con dolor facial intenso bacteriano (`rinorrea_purulenta`, `presente`), dado que la rinitis alérgica pura no causa fiebre.
* **Evolución temporal típica:** inicio inmediato tras la exposición al alérgeno y duración variable mientras persista el estímulo; para el episodio agudo estacional evaluado: **1 a 21 días** (`evolucion(rinitis_alergica, 1, 21)`).
* **Complicaciones asociadas:** sinusitis aguda secundaria (`sinusitis_secundaria`) y exacerbación de asma bronquial (`exacerbacion_asmatica`).
* **Signos de alarma:** aparición de disnea (`disnea`) o sibilancias audibles (`sibilancias`) que sugieran crisis asmática asociada.
* **Fuentes:** [F20] ARIA Guidelines 2010 Revision (Brozek et al.); [F21] MedlinePlus (Rinitis alérgica — español e inglés).

### 4.3 Sinusitis aguda (`sinusitis`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* dolor o presión facial periorbitaria/maxilar (`dolor_facial`), congestión u obstrucción nasal (`congestion_nasal`), secreción nasal espesa o purulenta (`rinorrea_purulenta`).
  * *Evidencias de apoyo:* cefalea frontal o maxilar (`cefalea`), disminución del olfato (`hiposmia`), fiebre (`fiebre`) y tos por descarga retronasal (`tos`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* al menos **2 hallazgos mayores** entre `[dolor_facial, congestion_nasal, rinorrea_purulenta]`.
  * *Factores de riesgo:* infección respiratoria viral alta previa (`infeccion_respiratoria_previa`), antecedente de rinitis crónica o pólipos (`episodios_estacionales_previos`).
* **Criterios de exclusión:**
  * Ausencia de dolor o presión facial (`dolor_facial`, `ausente`) en un cuadro de corta duración sin secreción purulenta.
* **Evolución temporal típica:** según la guía IDSA, la rinosinusitis aguda bacteriana suele sospecharse ante síntomas que persisten sin mejoría por **7 a 28 días** o empeoran tras 5–7 días (`evolucion(sinusitis, 7, 28)`).
* **Complicaciones asociadas:** celulitis orbitaria o preseptal (`celulitis_orbitaria`).
* **Signos de alarma:** edema o eritema periorbitario con alteración visual (`edema_periorbitario`), cefalea intensa con signos meníngeos (`letargo_irritabilidad`).
* **Fuentes:** [F22] IDSA Clinical Practice Guideline for Acute Bacterial Rhinosinusitis (Chow et al., 2012); [F23] MedlinePlus (Sinusitis).

### 4.4 Bronquitis aguda (`bronquitis`)

* **Síntomas cardinales y evidencias:**
  * *Cardinales:* tos persistente, seca al inicio y luego productiva (`tos`), producción de esputo o flema (`expectoracion`).
  * *Evidencias de apoyo:* molestia u opresión torácica leve con la tos (`opresion_toracica`), sibilancias leves (`sibilancias`), fatiga (`fatiga`), febrícula (`febricula`).
* **Criterios mínimos y factores de riesgo:**
  * *Criterio mínimo:* presencia obligatoria de `tos` acompañada de al menos otro hallazgo bronquial (`[tos, expectoracion, opresion_toracica, sibilancias]`, mínimo **2**).
  * *Factores de riesgo:* infección viral respiratoria reciente (`infeccion_respiratoria_previa`), exposición a humo de tabaco o contaminantes (`exposicion_humo_tabaco`), antecedente de hiperreactividad bronquial o asma (`asma`).
* **Criterios de exclusión:**
  * Ausencia de tos (`tos`, `ausente`), ya que la tos es el síntoma definitorio indispensable de la bronquitis aguda.
* **Evolución temporal típica:** **5 a 21 días** (`evolucion(bronquitis, 5, 21)`).
* **Complicaciones asociadas:** neumonía bacteriana secundaria (`neumonia_secundaria`) y broncoespasmo agudo (`broncoespasmo`).
* **Signos de alarma:** dificultad respiratoria en reposo (`disnea`), hipoxemia en oximetría (`hipoxemia`), hemoptisis (`hemoptisis`).
* **Fuentes:** [F24] MedlinePlus (Bronquitis aguda).

---

## 5. Catálogo consolidado de signos de alarma (`sintoma_alarma/1`)

Cualquiera de estos hallazgos con estado `presente` en un caso clínico activará `alarma(CasoId, EvidenciaId)` y `requiere_referencia(CasoId)` para indicar que el paciente debe ser referido a evaluación médica presencial:

| Átomo (`EvidenciaId`) | Significado clínico | Grupo principal |
| :--- | :--- | :--- |
| `dolor_abdominal_intenso` | Dolor abdominal intenso y continuo o con defensa peritoneal | Fiebre (dengue) / Digestivo |
| `vomitos_persistentes` | Vómitos frecuentes que impiden la hidratación o medicación oral | Fiebre (dengue) / Digestivo |
| `sangrado_mucosas` | Sangrado de encías, epistaxis u otro sangrado mucoso | Fiebre (dengue) |
| `letargo_irritabilidad` | Alteración del estado de alerta, letargo o confusión | Fiebre / Neurológico |
| `sangre_en_heces` | Evacuaciones con sangre visible (disentería / rectorragia) | Digestivo (amebiasis) |
| `deshidratacion_severa` | Signos de deshidratación grave (oliguria, hipotensión, letargo) | Digestivo |
| `hematemesis` | Vómito con sangre fresca o en posos de café | Digestivo (gastritis/úlcera) |
| `melena` | Heces negras alquitranadas por sangrado digestivo alto | Digestivo (gastritis/úlcera) |
| `disnea` | Dificultad para respirar o falta de aire en reposo | Respiratorio / Fiebre |
| `hipoxemia` | Saturación de oxígeno arterial menor de 92 % en aire ambiente | Respiratorio / Fiebre |
| `dolor_toracico_intenso` | Dolor u opresión torácica persistente | Respiratorio / Fiebre |
| `disfagia_grave` | Incapacidad para tragar líquidos o sialorrea obstructiva | Fiebre (faringitis) |
| `edema_periorbitario` | Inflamación ocular/orbitaria asociada a sinusitis complicada | Respiratorio (sinusitis) |
| `hemoptisis` | Expectoración con sangre | Respiratorio (bronquitis) |

---

## 6. Referencias bibliográficas verificadas

Fecha de verificación y consulta de todos los enlaces: **08/12/2026**.

| Código | Institución / Autores | Título de la fuente | Enlace oficial |
| :---: | :--- | :--- | :--- |
| **[F1]** | OPS / OMS | *Dengue: guías para la atención de enfermos en la Región de las Américas* (2.ª ed.) | https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion |
| **[F2]** | OMS | *Dengue y dengue grave — Nota descriptiva* | https://www.who.int/es/news-room/fact-sheets/detail/dengue-and-severe-dengue |
| **[F3]** | MedlinePlus (NIH) | *Dengue* | https://medlineplus.gov/spanish/dengue.html |
| **[F4]** | OMS | *Gripe (estacional) — Nota descriptiva* | https://www.who.int/es/news-room/fact-sheets/detail/influenza-(seasonal) |
| **[F5]** | MedlinePlus (NIH) | *Gripe (Influenza)* | https://medlineplus.gov/spanish/flu.html |
| **[F6]** | CDC | *Influenza Antiviral Medications: Summary for Clinicians* | https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html |
| **[F7]** | OMS | *Enfermedad por coronavirus (COVID-19) — Nota descriptiva* | https://www.who.int/es/news-room/fact-sheets/detail/coronavirus-disease-(covid-19) |
| **[F8]** | MedlinePlus (NIH) | *Enfermedad del coronavirus 2019 (COVID-19)* | https://medlineplus.gov/spanish/covid19coronavirusdisease2019.html |
| **[F9]** | IDSA · Shulman ST, et al. (2012) | *Clinical Practice Guideline for the Diagnosis and Management of Group A Streptococcal Pharyngitis* | https://pubmed.ncbi.nlm.nih.gov/22965026/ |
| **[F10]** | MedlinePlus (NIH) | *Amigdalitis estreptocócica — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000639.htm |
| **[F11]** | OMS | *Enfermedades diarreicas — Nota descriptiva* | https://www.who.int/es/news-room/fact-sheets/detail/diarrhoeal-disease |
| **[F12]** | OMS / UNICEF | *Clinical management of acute diarrhoea (Joint Statement)* | https://iris.who.int/handle/10665/68627 |
| **[F13]** | MedlinePlus (NIH) | *Gastroenteritis viral (gripe estomacal) — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000252.htm |
| **[F14]** | OMS | *Inocuidad de los alimentos — Nota descriptiva* | https://www.who.int/es/news-room/fact-sheets/detail/food-safety |
| **[F15]** | MedlinePlus (NIH) | *Intoxicación alimentaria — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/001652.htm |
| **[F16]** | MedlinePlus (NIH) | *Amebiasis — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000298.htm |
| **[F17]** | CDC DPDx | *Amebiasis: Treatment* | https://www.cdc.gov/dpdx/amebiasis/tx.html |
| **[F18]** | MedlinePlus (NIH) | *Gastritis — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/001150.htm |
| **[F19]** | MedlinePlus (NIH) | *Resfriado común — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000678.htm |
| **[F20]** | ARIA · Brozek JL, et al. (2010) | *Allergic Rhinitis and its Impact on Asthma (ARIA) guidelines: 2010 revision* | https://pubmed.ncbi.nlm.nih.gov/20816182/ |
| **[F21]** | MedlinePlus (NIH) | *Rinitis alérgica — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000813.htm |
| **[F22]** | IDSA · Chow AW, et al. (2012) | *IDSA Clinical Practice Guideline for Acute Bacterial Rhinosinusitis in Children and Adults* | https://pubmed.ncbi.nlm.nih.gov/22438350/ |
| **[F23]** | MedlinePlus (NIH) | *Sinusitis — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/000647.htm |
| **[F24]** | MedlinePlus (NIH) | *Bronquitis aguda — Enciclopedia médica* | https://medlineplus.gov/spanish/ency/article/001087.htm |
