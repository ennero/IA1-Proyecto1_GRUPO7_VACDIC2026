# Catálogo de medicamentos — fuentes y acuerdos (T1.4)

Responsable: I1 · Archivo: `prolog/hechos/medicamentos.pl` · 26 medicamentos · 12 enfermedades cubiertas

> Información de referencia con fines exclusivamente académicos. No sustituye el criterio de un profesional de la salud.

## 1. Átomos que deben coincidir con I2 e I4

| Tipo | Átomos usados en el catálogo | Quién los define |
| :--- | :--- | :---: |
| Enfermedades caso 1 | `dengue`, `influenza`, `covid19`, `faringitis_bacteriana` | I2 |
| Enfermedades caso 2 | `gastroenteritis_viral`, `intoxicacion_alimentaria`, `amebiasis`, `gastritis` | I2 |
| Enfermedades caso 3 | `resfriado_comun`, `rinitis_alergica`, `sinusitis`, `bronquitis` | I2 / I4 |
| Condiciones (`enfermedad_cronica/2`) | `hipertension`, `enfermedad_hepatica`, `enfermedad_renal`, `ulcera_peptica`, `asma` | I2 / I4 |
| Embarazo | `embarazo` (se activa cuando `paciente(..., Embarazo)` es `si`) | I2 (regla) |
| Familias para `alergia/2` | `aine`, `salicilatos`, `penicilinas`, `macrolidos`, `tetraciclinas`, `nitroimidazoles`, `antihistaminico`… | I2 / I4 |
| Tratamientos actuales con interacción | `enalapril`, `losartan`, `warfarina`, `simvastatina`, `amiodarona`, `clopidogrel`, `fluoxetina`, `sertralina`, `propranolol`, `salbutamol`, `hidroxido_aluminio_magnesio` | I2 / I4 |

**Caso 3 (I4, PR #50):** paciente de 27 años con `alergia(caso_respiratorio, loratadina)`, `enfermedad_cronica(caso_respiratorio, asma)` y `tratamiento_actual(caso_respiratorio, salbutamol)`. Con diagnóstico `rinitis_alergica`, el motor debe descartar:
- `loratadina_10` por **alergia** (principio activo), con alternativa `cetirizina_10` o `fluticasona_nasal`;
- `pseudoefedrina_60` por **interacción** con `salbutamol`, con alternativa `fluticasona_nasal`.

**Acuerdos con I2, ya implementados en el motor:**
- `main.pl` debe cargar `hechos/medicamentos.pl`.
- La regla de alergia debe comparar `alergia/2` contra el principio activo **y** contra la familia.
- `texto/2` debe incluir las condiciones, familias y tratamientos que se muestren en la interfaz.
- Al elegir una alternativa, preferir un medicamento con el mismo propósito (por ejemplo, no ofrecer un antibiótico en lugar de un descongestionante).

El archivo usa únicamente los predicados del contrato (sección 4.4 de `docs/tecnica/convenciones.md`).

## 2. Casos de descarte obligatorios (sección T1.4 del reparto)

| Requisito | Dónde está en el catálogo | Alternativa (otro principio activo) |
| :--- | :--- | :--- |
| AINE contraindicado en dengue | `contraindicacion(ibuprofeno_400, dengue)` (también naproxeno y ácido acetilsalicílico) | `paracetamol_500`, `sales_rehidratacion_oral` |
| Al menos uno con edad mínima | `edad_minima(acido_acetilsalicilico_500, 16)` (síndrome de Reye), `edad_minima(doxiciclina_100, 8)`; los 26 tienen edad mínima | `paracetamol_500` (12), `amoxicilina_500` |
| Al menos uno no apto en embarazo | `ibuprofeno_400`, `naproxeno_250`, `acido_acetilsalicilico_500`, `doxiciclina_100`, `metronidazol_500`, `tinidazol_500`, `pseudoefedrina_60` | `paracetamol_500`; en amebiasis, `paromomicina_250` |
| Interacción con el tratamiento del caso 3 | `interaccion(pseudoefedrina_60, salbutamol)` | `fluticasona_nasal` |
| Coincidencia con la alergia del caso 3 | `loratadina_10` → principio activo `loratadina` (familia `antihistaminico`) | `cetirizina_10`, `fluticasona_nasal` |

Los descartes por alergia, contraindicación, embarazo o interacción tienen al menos una alternativa. **Excepción por edad:** el catálogo usa presentaciones de adulto, por lo que en menores de 12 años algunas enfermedades pueden quedar sin medicamento seguro; en ese caso el motor debe indicar que se refiera al paciente a un médico.

## 3. Cobertura por enfermedad

| Enfermedad | Medicamentos indicados |
| :--- | :--- |
| dengue | paracetamol, SRO |
| influenza | paracetamol, ibuprofeno, naproxeno, ácido acetilsalicílico, oseltamivir |
| covid19 | paracetamol, ibuprofeno, nirmatrelvir/ritonavir |
| faringitis_bacteriana | amoxicilina, azitromicina, paracetamol, ibuprofeno |
| gastroenteritis_viral | SRO, loperamida, ondansetrón |
| intoxicacion_alimentaria | SRO, ondansetrón |
| amebiasis | metronidazol, tinidazol, paromomicina |
| gastritis | omeprazol, famotidina, hidróxido de aluminio y magnesio |
| resfriado_comun | paracetamol, ibuprofeno, pseudoefedrina, solución salina nasal |
| rinitis_alergica | loratadina, cetirizina, fluticasona nasal, pseudoefedrina |
| sinusitis | amoxicilina, doxiciclina, fluticasona nasal, solución salina, pseudoefedrina |
| bronquitis | dextrometorfano, ambroxol, salbutamol, paracetamol |

## 4. Fuentes consultadas

Fecha de consulta de todos los enlaces: **08/12/2026**. CIMA es el Centro de Información de Medicamentos de la Agencia Española de Medicamentos (AEMPS).

### 4.1 Fuente por medicamento

| Medicamento | Fuentes |
| :--- | :--- |
| `paracetamol_500` | [CIMA: Antidol 500 mg](https://cima.aemps.es/cima/dochtml/ft/56423/FT_56423.html) · [OPS: guía de dengue](https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion) |
| `ibuprofeno_400` | [CIMA: Ibuprofeno Cinfamed 400 mg](https://cima.aemps.es/cima/dochtml/ft/67278/FT_67278.html) · [OPS: guía de dengue](https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion) |
| `naproxeno_250` | [CIMA: Lundiran 250 mg](https://cima.aemps.es/cima/dochtml/ft/54246/FT_54246.html) · [OPS: guía de dengue](https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion) |
| `acido_acetilsalicilico_500` | [CIMA: A.A.S. 500 mg](https://cima.aemps.es/cima/dochtml/ft/42956/FT_42956.html) · [OPS: guía de dengue](https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion) |
| `oseltamivir_75` | [CIMA: Tamiflu 75 mg](https://cima.aemps.es/cima/dochtml/ft/02222001/FT_02222001.html) · [CDC: antivirales de influenza](https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html) |
| `nirmatrelvir_ritonavir` | [CIMA: Paxlovid](https://cima.aemps.es/cima/dochtml/ft/1221625001/FT_1221625001.html) |
| `amoxicilina_500` | [CIMA: Amoxicilina Cinfa 500 mg](https://cima.aemps.es/cima/dochtml/ft/62586/FT_62586.html) · [IDSA faringitis](https://pubmed.ncbi.nlm.nih.gov/22965026/) · [IDSA rinosinusitis](https://pubmed.ncbi.nlm.nih.gov/22438350/) |
| `azitromicina_500` | [CIMA: Azitromicina Cinfa 500 mg](https://cima.aemps.es/cima/dochtml/ft/65600/FT_65600.html) · [IDSA faringitis](https://pubmed.ncbi.nlm.nih.gov/22965026/) |
| `doxiciclina_100` | [CIMA: Vibracina 100 mg](https://cima.aemps.es/cima/dochtml/ft/46406/FT_46406.html) · [IDSA rinosinusitis](https://pubmed.ncbi.nlm.nih.gov/22438350/) |
| `sales_rehidratacion_oral` | [CIMA: Sueroral Casen](https://cima.aemps.es/cima/dochtml/ft/55838/FT_55838.html) · [OMS/UNICEF: diarrea aguda](https://iris.who.int/handle/10665/68627) |
| `loperamida_2` | [CIMA: Diarfin 2 mg](https://cima.aemps.es/cima/dochtml/ft/67219/FT_67219.html) |
| `ondansetron_4` | [CIMA: Zofran 4 mg](https://cima.aemps.es/cima/dochtml/ft/59069/FT_59069.html) |
| `metronidazol_500` | [CIMA: Flagyl 250 mg](https://cima.aemps.es/cima/dochtml/ft/35034/FT_35034.html) · [CDC: amebiasis](https://www.cdc.gov/dpdx/amebiasis/tx.html) |
| `tinidazol_500` | [MedlinePlus: tinidazol](https://medlineplus.gov/spanish/druginfo/meds/a604036-es.html) · [CDC: amebiasis](https://www.cdc.gov/dpdx/amebiasis/tx.html) |
| `paromomicina_250` | [CIMA: Humatin 250 mg](https://cima.aemps.es/cima/dochtml/ft/36795/FT_36795.html) · [CDC: amebiasis](https://www.cdc.gov/dpdx/amebiasis/tx.html) |
| `omeprazol_20` | [CIMA: Omeprazol Cinfa 20 mg](https://cima.aemps.es/cima/dochtml/ft/63983/FT_63983.html) |
| `famotidina_20` | [CIMA: Famotidina Cinfa 20 mg](https://cima.aemps.es/cima/dochtml/ft/63319/FT_63319.html) |
| `antiacido_al_mg` | [MedlinePlus: hidróxido de aluminio y magnesio](https://medlineplus.gov/spanish/druginfo/meds/a601013-es.html) · [CIMA: Almax (almagato, compuesto afín)](https://cima.aemps.es/cima/dochtml/ft/58329/FT_58329.html) |
| `loratadina_10` | [CIMA: Clarityne 10 mg](https://cima.aemps.es/cima/dochtml/ft/58518/FT_58518.html) · [ARIA 2010](https://pubmed.ncbi.nlm.nih.gov/20816182/) |
| `cetirizina_10` | [CIMA: Alerlisin 10 mg](https://cima.aemps.es/cima/dochtml/ft/58499/FT_58499.html) · [ARIA 2010](https://pubmed.ncbi.nlm.nih.gov/20816182/) |
| `fluticasona_nasal` | [CIMA: Flixonase 50 mcg](https://cima.aemps.es/cima/dochtml/ft/60483/FT_60483.html) · [ARIA 2010](https://pubmed.ncbi.nlm.nih.gov/20816182/) · [IDSA rinosinusitis](https://pubmed.ncbi.nlm.nih.gov/22438350/) |
| `pseudoefedrina_60` | [CIMA: Respidina 120 mg](https://cima.aemps.es/cima/dochtml/ft/82731/FT_82731.html) · [MedlinePlus: pseudoefedrina](https://medlineplus.gov/spanish/druginfo/meds/a682619-es.html) |
| `solucion_salina_nasal` | [IDSA rinosinusitis](https://pubmed.ncbi.nlm.nih.gov/22438350/) |
| `dextrometorfano_15` | [CIMA: Bisolvon Antitusivo](https://cima.aemps.es/cima/dochtml/ft/57174/FT_57174.html) |
| `ambroxol_30` | [CIMA: Ambroxol Cinfa jarabe](https://cima.aemps.es/cima/dochtml/ft/63626/FT_63626.html) |
| `salbutamol_inhalador` | [CIMA: Ventolin 100 mcg](https://cima.aemps.es/cima/dochtml/ft/53010/FT_53010.html) |

### 4.2 Guías y referencias generales

1. OPS/OMS. *Dengue: guías para la atención de enfermos en la Región de las Américas*, 2.ª ed. <https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion>
2. OMS. *Lista Modelo de Medicamentos Esenciales*, 23.ª lista, 2023. <https://www.who.int/publications/i/item/WHO-MHP-HPS-EML-2023.02>
3. OMS/UNICEF. *Clinical management of acute diarrhoea* (declaración conjunta). <https://iris.who.int/handle/10665/68627>
4. CDC. *Influenza Antiviral Medications: Summary for Clinicians*. <https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html>
5. CDC DPDx. *Amebiasis: Treatment*. <https://www.cdc.gov/dpdx/amebiasis/tx.html>
6. Shulman ST, et al. IDSA guideline for group A streptococcal pharyngitis, 2012. <https://doi.org/10.1093/cid/cis629>
7. Chow AW, et al. IDSA guideline for acute bacterial rhinosinusitis, 2012. <https://pubmed.ncbi.nlm.nih.gov/22438350/>
8. Brozek JL, et al. *ARIA guidelines: 2010 revision*. <https://doi.org/10.1016/j.jaci.2010.06.047>

### 4.3 Alcance del cotejo y criterios propios

- Los datos principales se contrastaron por muestreo con las fichas de CIMA; no es una revisión exhaustiva de cada hecho. Las guías de 4.2 se citan como respaldo y su texto completo no se cotejó.
- **Sin confirmar en la fuente citada:** edad mínima de paromomicina, famotidina y ondansetrón; dosis de adulto de ambroxol; datos de tinidazol y solución salina nasal. En amoxicilina y azitromicina la ficha fija el corte por peso (40 y 45 kg), aquí aproximado como 12 años.
- **Criterio más conservador que la ficha:** paracetamol (máximo 3 g y contraindicado en enfermedad hepática; la ficha permite hasta 2 g), ibuprofeno (máximo 1200 mg; la ficha llega a 2400 mg en adultos) y nirmatrelvir/ritonavir (desde 12 años; la ficha vigente indica desde 6 años y 20 kg).
- **Uso fuera de ficha:** ondansetrón está autorizado para náuseas por quimioterapia, radioterapia y posoperatorias, no para gastroenteritis ni intoxicación alimentaria.
- **Presentación distinta a la de la fuente:** metronidazol (ficha de 250 mg), pseudoefedrina (ficha de 120 mg de liberación prolongada), ambroxol (ficha en jarabe) y antiácido (la ficha es de almagato).
- La interacción `pseudoefedrina` + `salbutamol` corresponde a la advertencia de la ficha sobre "otros simpaticomiméticos" (efectos cardiovasculares aditivos).
