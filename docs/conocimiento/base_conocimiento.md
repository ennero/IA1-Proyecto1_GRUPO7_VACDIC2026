# Documentación Técnica de la Base de Conocimiento y Motor de Inferencia en Prolog (T2.8)

Responsable: **I2 (Ingeniero de conocimiento)** · Forma parte de la [documentación técnica](../../README.md#contenido) (T1.9)
Archivos documentados: `prolog/main.pl`, `prolog/hechos/*.pl` y `prolog/reglas/*.pl`.

> **Aviso académico:** La base de conocimiento y las reglas clínicas y farmacológicas descritas en este documento tienen fines exclusivamente académicos. No sustituyen el criterio de un profesional de la salud ni deben utilizarse con pacientes reales.

---

## 1. Arquitectura modular de la base de conocimiento

Toda la lógica deductiva de **Logic Detective: Diagnóstico y Farmacia** reside exclusivamente en **SWI-Prolog**. La capa en Python (Flask + PySwip) actúa únicamente como consumidora de consultas y formateadora de vistas, sin programar condiciones médicas ni farmacológicas fuera del motor simbólico.

```mermaid
flowchart TD
    Main["prolog/main.pl<br/>Punto de carga único (UTF-8, multifile, dynamic, discontiguous)"]
    subgraph Hechos["Base de Hechos (prolog/hechos/)"]
        Enf["enfermedades.pl<br/>12 enfermedades, criterios, exclusiones, evolución, 14 alarmas, 20 reglas, texto/2"]
        Med["medicamentos.pl<br/>26 medicamentos, indicaciones, contraindicaciones, interacciones, edad mínima, dosis"]
        C1["caso_fiebre.pl<br/>Caso 1: Fiebre y dolor de cuerpo (adolescente 15 años)"]
        C2["caso_digestivo.pl<br/>Caso 2: Malestar digestivo (gestante 29 años)"]
        C3["caso_respiratorio.pl<br/>Caso 3: Problema respiratorio (adulta 27 años)"]
    end
    subgraph Reglas["Motor de Inferencia (prolog/reglas/)"]
        Util["utilidades.pl<br/>Listas, recursividad, conteo, inserción estable y máximo"]
        Diag["diagnostico.pl<br/>Inferencias 1–6, 10–13 y linea_temporal/2"]
        Cont["contradicciones.pl<br/>Inferencias 7, 8 y 9 (contradicciones, alarma y referencia)"]
        Trat["tratamiento.pl<br/>Inferencias 14 y 15, tratamiento_recomendado/2 y alternativa/3"]
        Expl["explicacion.pl<br/>Inferencia 16 (explicacion/3), pista/2 y listar_base/2"]
    end
    Main --> Hechos
    Main --> Reglas
    Hechos --> Diag
    Util --> Diag
    Hechos --> Cont
    Diag --> Trat
    Med --> Trat
    Diag --> Expl
    Cont --> Expl
    Trat --> Expl
```

### Decisiones clave de ingeniería del conocimiento

1. **Punto de carga único (`prolog/main.pl`):** utiliza `prolog_load_context(directory, Dir)` y `load_files(user:RutaAbsoluta, [encoding(utf8)])` para cargar todos los módulos en el espacio `user` de forma independiente del directorio de trabajo desde el que se invoque Python, Docker o las pruebas unitarias.
2. **Hechos dinámicos y distribuidos (`multifile`, `dynamic`, `discontiguous`):** todos los predicados de casos, enfermedades y medicamentos admiten cláusulas repartidas en distintos archivos sin sobrescribirse entre sí y permiten inserción, edición y borrado en caliente (`assertz`/`retractall`) desde el módulo administrativo (`/admin/*`).
3. **Interfaz limpia para PySwip:** los **22 predicados públicos** del contrato devuelven únicamente **átomos, números enteros, textos entre comillas simples o listas planas de átomos**, evitando términos compuestos para que la serialización a JSON en Python sea directa y libre de errores de parseo.

---

## 2. Explicación de los hechos de la base de conocimiento (`prolog/hechos/`)

### 2.1 Conocimiento médico general (`prolog/hechos/enfermedades.pl`)

Modela el conocimiento clínico independiente de cada paciente para las **12 enfermedades candidatas** (4 por síndrome clínico), los **14 signos de alarma**, el catálogo de **20 reglas identificadas (`r01`–`r20`)** y los textos legibles en español (`texto/2`):

| Predicado | Aridad | Propósito en el modelo simbólico | Ejemplo real en `enfermedades.pl` |
| :--- | :---: | :--- | :--- |
| `enfermedad` | `/2` | Declara cada una de las 12 enfermedades y su nombre oficial | `enfermedad(dengue, 'Dengue').` |
| `sintoma_cardinal` | `/2` | Síntomas o signos principales que sugieren inicialmente la enfermedad | `sintoma_cardinal(rinitis_alergica, prurito_nasal).` |
| `evidencia_relacionada` | `/2` | Conjunto total de síntomas, signos y pruebas que respaldan la hipótesis | `evidencia_relacionada(amebiasis, prueba_copro_ameba).` |
| `criterio_minimo` | `/3` | Lista diagnóstica de evidencias y umbral entero mínimo de coincidencias | `criterio_minimo(influenza, [fiebre, tos, mialgias, cefalea, fatiga, prueba_influenza_positiva], 3).` |
| `factor_riesgo` | `/2` | Antecedentes epidemiológicos, alimentarios o crónicos asociados | `factor_riesgo(dengue, viaje_zona_endemica).` |
| `evolucion` | `/3` | Ventana temporal típica `[DiaMin, DiaMax]` del cuadro clínico | `evolucion(amebiasis, 7, 28).` |
| `exclusion` | `/3` | Hallazgo (`presente` o `ausente`) que descarta la enfermedad candidata | `exclusion(bronquitis, tos, ausente).` |
| `complicacion` | `/2` | Enfermedades asociadas o complicaciones potenciales del diagnóstico | `complicacion(amebiasis, absceso_hepatico_amebiano).` |
| `sintoma_alarma` | `/1` | Signos graves que obligan a referir al paciente a valoración médica | `sintoma_alarma(sangre_en_heces).` |
| `regla` | `/2` | Identificador `r01`–`r20` y descripción humana para trazabilidad lógica | `regla(r16, 'Descarte de medicamento por contraindicación...').` |
| `texto` | `/2` | Traducción legible en español para cualquier identificador `snake_case` | `texto(dolor_retroocular, 'Dolor detrás de los ojos').` |

**Diseño pedagógico de los nombres de pruebas en `texto/2`:** los exámenes de laboratorio llevan nombres clínicos neutros (p. ej. `'Prueba rápida de antígeno para influenza A/B'`, `'Examen coproparasitológico seriado'`), de modo que la interfaz no revele si el resultado es positivo o negativo antes de que el estudiante solicite la prueba.

### 2.2 Hechos de los tres casos clínicos (`caso_*.pl`)

Cada caso clínico representa la historia completa de un paciente simulado mediante 12 predicados (`caso/4`, `paciente/6`, `alergia/2`, `enfermedad_cronica/2`, `tratamiento_actual/2`, `candidata/2`, `evidencia/4`, `resultado_prueba/3`, `inicio_evidencia/3`, `dias_evolucion/2`, `antecedente/3` y `declaracion/5`). Los tres cumplen los mínimos obligatorios del enunciado.

| Métrica / Requisito | Mínimo obligatorio | Caso 1 (`caso_fiebre`) | Caso 2 (`caso_digestivo`) | Caso 3 (`caso_respiratorio`) |
| :--- | :---: | :---: | :---: | :---: |
| **Paciente completo** | Edad, peso, embarazo, alergia, crónica, trat. actual | Carlos Méndez, 15 a, 56 kg, `m`, `no_aplica`, alergia `penicilinas`, crónica `rinitis_alergica`, toma `cetirizina` | Mariana Gómez, 29 a, 64 kg, `f`, **`embarazo=si`**, alergia `aine`, crónica `hipertension`, toma `paracetamol` | Lucía Robles, 27 a, 63 kg, `f`, `embarazo=no`, alergia `loratadina`, crónica `asma`, toma `salbutamol` |
| **Enfermedades candidatas** | **≥ 4** | **4** (`dengue`, `influenza`, `covid19`, `faringitis_bacteriana`) | **4** (`gastroenteritis_viral`, `intoxicacion_alimentaria`, `amebiasis`, `gastritis`) | **4** (`resfriado_comun`, `rinitis_alergica`, `sinusitis`, `bronquitis`) |
| **Evidencias clínicas** | **≥ 10** | **15** (11 presentes, 4 ausentes; 3 pruebas) | **15** (9 presentes, 6 ausentes; 2 pruebas) | **12** (7 presentes, 5 ausentes; 1 prueba) |
| **Días de evolución** | Entero ≥ 1 | **3 días** | **10 días** | **3 días** |
| **Antecedentes / riesgo** | **≥ 5** | **5** | **5** | **5** |
| **Declaraciones del paciente** | **≥ 5** | **5** | **5** | **5** |
| **Declaraciones adicionales de familiares** | Sin mínimo | 2 | 2 | 2 |
| **Signo de alarma** | ≥ 1 en algún caso | Ninguno | **`sangre_en_heces`** (`requiere_referencia`) | Ninguno |

### 2.3 Integración con el catálogo de medicamentos (`prolog/hechos/medicamentos.pl`)

El motor consume los **26 medicamentos** modelados por I1 (`≥ 15` requeridos), verificando para cada fármaco su principio activo y familia (`medicamento/4`), enfermedades para las que está indicado (`indicacion/2`), condiciones médicas o fisiológicas prohibidas (`contraindicacion/2`), choques farmacológicos (`interaccion/2`), restricción etaria (`edad_minima/2`) y posología (`dosis_referencia/2`).

---

## 3. Explicación de las reglas del motor de inferencia (`prolog/reglas/`)

### 3.1 Módulo `utilidades.pl` — Procesamiento recursivo de listas

Implementa sin depender de bibliotecas externas las operaciones recursivas fundamentales del motor:
* **Pertenencia, longitud y deduplicación estable:** `pertenece_lista/2`, `longitud_lista/2` y `eliminar_duplicados/2` (apoyada en `quitar_ocurrencias/3` con corte `!`), que preserva el orden de primera aparición.
* **Filtrado y conteo clínico recursivo:** `filtrar_evidencias_presentes/3`, `contar_evidencias_presentes/3` y `contar_antecedentes_presentes/3` (que unifica tanto `antecedente/3` como `enfermedad_cronica/2`).
* **Ordenamiento temporal por inserción estable:** `ordenar_pares_por_dia/2` e `insertar_par_por_dia/3` ordenan pares `[Dia, EvidenciaId]` usando `Dia =< DiaCab` sobre la cola ya ordenada, garantizando estabilidad cuando varias evidencias inician el mismo día, y `extraer_segundos_elementos/2` proyecta la lista plana final para PySwip.
* **Búsqueda recursiva de máximo:** `mejor_candidata_puntaje/3` recorre `[[Enf, Puntaje] | Resto]` para hallar el máximo. La regla final comprueba que sea único.

### 3.2 Módulo `diagnostico.pl` — Inferencias 1 a 6, 10 a 13 y `linea_temporal/2`

* **Compatibilidad multidimensional (Inferencias 1, 2, 3 y 4):**
  * `compatible_por_sintomas/2` (`r01`): verifica con corte interno en `tiene_sintoma_cardinal_presente/2` que exista al menos un síntoma cardinal `presente`, emitiendo a lo sumo una solución por candidata.
  * `compatible_por_antecedentes/2` (`r03`): comprueba factores de riesgo presentes en el historial o en condiciones crónicas del paciente.
  * `compatible_por_evolucion/2` (`r04`): valida aritméticamente `DiaMin =< Dias =< DiaMax`.
  * `cumple_criterios_minimos/2` (`r05`): cuenta recursivamente cuántas evidencias del criterio mínimo están `presente` y compara `Coincidencias >= MinimoCoincidencias`.
* **Exclusión y no descartabilidad (Inferencias 5 y 6):**
  * `diagnostico_descartado/3` (`r06`): identifica qué candidata se descarta y por cuál `EvidenciaId` cuyo estado coincide con `exclusion/3`.
  * `no_descartable/2` (`r07`): aplica **negación por fallo (`\+ diagnostico_descartado(CasoId, Enfermedad, _)`)** para retener las hipótesis aún viables.
* **Evidencias de respaldo y complicaciones (Inferencias 10 y 11):**
  * `evidencias_de/3` (`r02`) y `complicacion_posible/3` (`r08`).
* **Modelo de probabilidad ponderada `0..100` y diagnóstico final (Inferencias 12 y 13):**
  * `probabilidad(CasoId, Enfermedad, Nivel, Puntaje)` (`r09`): si la candidata tiene un criterio de exclusión activo, un corte (`!`) le asigna inmediatamente `Nivel = descartada` y `Puntaje = 0`. Si es `no_descartable`, suma 5 componentes clínicos acotados a `100` puntos:
    $$\text{Puntaje} = \underbrace{\text{round}\!\left(40 \cdot \frac{E_{\text{pres}}}{E_{\text{tot}}}\right)}_{\text{Evidencias rel. (40)}} + \underbrace{\text{round}\!\left(20 \cdot \frac{C_{\text{pres}}}{C_{\text{tot}}}\right)}_{\text{Cardinales (20)}} + \underbrace{\text{round}\!\left(15 \cdot \frac{R_{\text{pres}}}{R_{\text{tot}}}\right)}_{\text{Factores riesgo (15)}} + \underbrace{P_{\text{evol}}}_{\text{10 ó 0}} + \underbrace{P_{\text{crit}}}_{\text{15 ó 0}}$$
  * `clasificar_nivel_puntaje/2` clasifica con cortes (`!`): `alta` ($\ge 70$), `media` ($35\text{–}69$) y `baja` ($< 35$).
  * `diagnostico_mas_probable/2` (`r10`): exige `no_descartable/2` y `cumple_criterios_minimos/2` antes de elegir un máximo positivo único. Los puntajes parciales siguen visibles para el análisis. Si ninguna candidata cumple o varias comparten el máximo, Prolog se abstiene, devuelve una lista vacía de recomendaciones y activa la referencia. El orden de los hechos no resuelve empates.
* **Cronología clínica:** `linea_temporal/2` entrega las evidencias presentes ordenadas ascendentemente por día de inicio.

### 3.3 Módulo `contradicciones.pl` — Inferencias 7, 8 y 9

* **`contradiccion_declaraciones/3` (`r11`):** unifica la variable `Sobre` entre una declaración con valor `no` y otra con valor `si` del mismo caso (`DeclId1 \= DeclId2`). Fijar el orden `(no, si)` elimina duplicados simétricos `(D1, D2)` / `(D2, D1)`.
* **`contradiccion_evidencia/3` (`r12`):** unifica `EvidenciaId` entre `declaracion/5` y `evidencia/4` mediante la tabla de choque `valor_contradice_estado_clinico(no, presente)` y `valor_contradice_estado_clinico(si, ausente)`.
* **`alarma/2` y `requiere_referencia/1` (`r13`):** marca signos presentes catalogados en `sintoma_alarma/1` y activa referencia médica obligatoria si existe al menos una alarma, si no hay diagnóstico viable o si `tratamiento_recomendado/2` queda vacío (`[]`).

### 3.4 Módulo `tratamiento.pl` — Inferencias 14 y 15 y `tratamiento_recomendado/2`

* **`medicamento_indicado/2` (`r14`):** fármacos del catálogo con `indicacion(MedId, Enfermedad)` para el `diagnostico_mas_probable/2`.
* **`medicamento_descartado/4` (`r15`–`r19`):** evalúa sobre cada medicamento indicado los **5 motivos obligatorios**:
  1. `alergia` (`r15`): unifica la alergia del paciente contra el `PrincipioActivo` **o** contra la `Familia` farmacológica (`coincide_alergia_medicamento/3`).
  2. `contraindicacion` (`r16`): verifica `contraindicacion(MedId, Condicion)` (`Condicion \= embarazo`) frente a `condicion_clinica_activa/2`, la cual es verdadera si `Condicion` es el diagnóstico más probable, una `enfermedad_cronica/2` del paciente **o una enfermedad candidata `no_descartable/2`**. Esta regla implementa de forma general la restricción clínica crítica del Caso 1: **mientras `dengue` no sea descartado, todos los AINE y salicilatos quedan bloqueados aunque el diagnóstico principal sea `influenza`**.
  3. `edad` (`r17`): compara `Edad < EdadMinima` (p. ej. 15 años frente a mínimo 16 años en `acido_acetilsalicilico_500` y `naproxeno_250`).
  4. `embarazo` (`r18`): descarta fármacos con `contraindicacion(MedId, embarazo)` cuando el sexto argumento de `paciente/6` es `si` (p. ej. `metronidazol_500` y `tinidazol_500` en `caso_digestivo`).
  5. `interaccion` (`r19`): detecta choques entre `tratamiento_actual/2` e `interaccion/2` (p. ej. `pseudoefedrina_60` con `salbutamol` en `caso_respiratorio`).
* **`tratamiento_recomendado/2` y `alternativa/3` (`r20`):** `medicamento_seguro_para_caso/2` filtra con negación por fallo (`\+ medicamento_descartado(...)`) los fármacos seguros; `elegir_alternativa_segura/3` busca un medicamento seguro indicado con **distinto principio activo** (`PrincipioAlt \= PrincipioDesc`), priorizando mediante corte (`!`) aquellos del mismo grupo terapéutico (`grupo_terapeutico/2`, p. ej. analgesia/antipiresis, antiparasitario intestinal o alivio nasal).

### 3.5 Módulo `explicacion.pl` — Inferencia 16, `pista/2` y `listar_base/2`

* **`explicacion/3`:** comprueba dinámicamente cuáles reglas `r01`–`r20` se cumplieron en tiempo de ejecución tanto para la enfermedad ganadora como para `tratamiento`.
* **`pista/2`:** sintetiza dinámicamente una pista de detective clínico combinando los textos legibles de las contradicciones detectadas y de las pruebas disponibles en el caso sin revelar el diagnóstico.
* **`listar_base/2`:** consulta en vivo los predicados dinámicos (`casos`, `enfermedades`, `medicamentos`, `reglas`, `alarmas`, `evidencias`, `antecedentes`) para la vista administrativa `/admin/base-conocimiento`.

---

## 4. Tabla de conceptos de Prolog demostrados en el sistema

Esta tabla permite ubicar de inmediato cada uno de los **10 conceptos obligatorios de Prolog** solicitados en el enunciado (sección 3.2 y rúbrica 9.1):

| # | Concepto de Prolog | Predicado(s) donde se demuestra | Archivo y líneas de referencia | Cómo se aplica en el razonamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Hechos** | `enfermedad/2`, `criterio_minimo/3`, `paciente/6`, `evidencia/4`, `medicamento/4` | `prolog/hechos/enfermedades.pl` (L31–L365)<br/>`prolog/hechos/caso_fiebre.pl` (L31–L96)<br/>`prolog/hechos/medicamentos.pl` (L35–L245) | Representan el conocimiento declarativo estático y dinámico de enfermedades, pacientes, hallazgos, testimonios y fármacos. |
| **2** | **Reglas** | `compatible_por_evolucion/2`, `cumple_criterios_minimos/2`, `medicamento_descartado/4` | `prolog/reglas/diagnostico.pl` (L53–L80)<br/>`prolog/reglas/tratamiento.pl` (L47–L77) | Cláusulas `Cabeza :- Cuerpo` que deducen nuevas conclusiones clínicas a partir de conjunciones de hechos y subpredicados. |
| **3** | **Consultas** | Invocaciones desde PySwip (`PrologService.consultar`) y suite `plunit` | `app/investigacion.py`, `app/analisis.py`, `tests/prolog/contrato.pl` | Objetivos lógicos ejecutados sobre el módulo `user` para recuperar todas las soluciones por *backtracking*. |
| **4** | **Variables** | Variables lógicas ligadas, libres (`Enfermedad`, `Nivel`, `Puntaje`) y anónimas (`_`) | `prolog/reglas/diagnostico.pl` (L77–L90, L124–L140)<br/>`prolog/reglas/contradicciones.pl` (L19–L32) | Permiten generalizar las reglas para cualquier `CasoId` y descartar argumentos irrelevantes con `_` sin generar *singletons*. |
| **5** | **Predicados** | 22 predicados públicos del contrato + predicados dinámicos `multifile` | `prolog/main.pl` (L11–L40)<br/>Todos los módulos en `prolog/reglas/*.pl` | Separación modular por responsabilidad y aridad estricta (`nombre/aridad`) conforme al contrato compartido. |
| **6** | **Listas** | `[Cabeza \| Resto]` en criterios mínimos, evidencias, cronología, tratamiento y explicación | `prolog/hechos/enfermedades.pl` (`criterio_minimo/3`)<br/>`prolog/reglas/utilidades.pl` (L14–L113)<br/>`prolog/reglas/diagnostico.pl` (L96–L100, L221–L232) | Construcción, filtrado, deduplicación, ordenamiento y proyección de colecciones planas de identificadores. |
| **7** | **Recursividad** | `contar_evidencias_presentes/3`, `filtrar_evidencias_presentes/3`, `eliminar_duplicados/2`, `ordenar_pares_por_dia/2`, `mejor_candidata_puntaje/3` | `prolog/reglas/utilidades.pl` (L14–L113) | Caso base (`[]`) y paso inductivo (`[Cabeza \| Resto]`) para contar síntomas, ordenar la línea temporal y hallar el puntaje máximo. |
| **8** | **Unificación** | `contradiccion_declaraciones/3` (`Sobre`), `coincide_alergia_medicamento/3` (`Sustancia`), `valor_contradice_estado_clinico/2` | `prolog/reglas/contradicciones.pl` (L19–L35)<br/>`prolog/reglas/tratamiento.pl` (L79–L81)<br/>`prolog/reglas/utilidades.pl` (L32, L98) | Emparejamiento estructural automático de átomos y patrones de listas en cabezas de cláusula sin usar condicionales imperativos. |
| **9** | **Negación** | `no_descartable/2` (`\+ diagnostico_descartado(...)`), `medicamento_seguro_para_caso/2` (`\+ medicamento_descartado(...)`), `motivo_de_referencia_medica/1` | `prolog/reglas/diagnostico.pl` (L87–L89)<br/>`prolog/reglas/tratamiento.pl` (L101–L103)<br/>`prolog/reglas/contradicciones.pl` (L60) | Negación por fallo (`\+`) bajo hipótesis de mundo cerrado para deducir qué diagnósticos no tienen exclusión y qué fármacos son seguros. |
| **10** | **Cortes (`!`)** | `evaluar_probabilidad_candidata/4`, `clasificar_nivel_puntaje/2`, `insertar_par_por_dia/3`, `elegir_alternativa_segura/3`, `tiene_sintoma_cardinal_presente/2` | `prolog/reglas/diagnostico.pl` (L32, L129, L189–L195)<br/>`prolog/reglas/utilidades.pl` (L33, L42, L52, L90, L104)<br/>`prolog/reglas/tratamiento.pl` (L79, L87–L93, L133, L139) | Poda controlada del árbol de búsqueda para clasificación mutuamente excluyente (`alta`/`media`/`baja`/`descartada`), prioridad de alternativas y ausencia de soluciones duplicadas. |

---

## 5. Reglas de inferencia activadas por caso clínico (mínimo obligatorio: 10 por caso)

Cada uno de los tres casos clínicos activa **16 reglas distintas** del catálogo `regla/2` (`≥ 10` exigidas por el enunciado):

### 5.1 Matriz de activación por caso (`explicacion/3`)

| ID | Descripción en `regla/2` | Caso 1 (`caso_fiebre`) | Caso 2 (`caso_digestivo`) | Caso 3 (`caso_respiratorio`) |
| :---: | :--- | :---: | :---: | :---: |
| `r01` | Compatibilidad clínica por presencia de síntomas cardinales | (`influenza`) | (`amebiasis`) | (`rinitis_alergica`) |
| `r02` | Respaldo diagnóstico por acumulación de evidencias relacionadas | (9 evidencias) | (7 evidencias) | (7 evidencias) |
| `r03` | Compatibilidad epidemiológica por antecedentes y factores de riesgo | (2 factores) | (3 factores) | (5 factores) |
| `r04` | Compatibilidad cronológica con ventana de evolución típica | (día 3 ∈ `[2,7]`) | (día 10 ∈ `[7,28]`) | (día 3 ∈ `[1,21]`) |
| `r05` | Cumplimiento del umbral de criterios mínimos de diagnóstico | (6/6 ≥ 3) | (5/5 ≥ 3) | (6/6 ≥ 3) |
| `r06` | Descarte de candidata rival por criterio de exclusión | (`covid19`, `faringitis_bacteriana`) | (`gastroenteritis_viral`, `intoxicacion_alimentaria`) | (`sinusitis`, `bronquitis`) |
| `r07` | Permanencia como candidata no descartable (`\+`) | (`influenza`, `dengue`) | (`amebiasis`, `gastritis`) | (`rinitis_alergica`, `resfriado_comun`) |
| `r08` | Identificación de complicaciones o enfermedades asociadas | (`neumonia_secundaria`, `exacerbacion_asmatica`) | (`absceso_hepatico_amebiano`, `colitis_fulminante`) | (`sinusitis_secundaria`, `exacerbacion_asmatica`) |
| `r09` | Clasificación del nivel de probabilidad según puntaje ponderado | (`alta`, 100 pts) | (`alta`, 100 pts) | (`alta`, 100 pts) |
| `r10` | Máximo único entre candidatas sin exclusiones que cumplen los mínimos | (**`influenza`**) | (**`amebiasis`**) | (**`rinitis_alergica`**) |
| `r11` | Contradicción entre declaraciones sobre un mismo hecho | (`viaje_zona_endemica`) | (`consumo_agua_no_potable`) | (`exposicion_polen`) |
| `r12` | Contradicción entre declaración verbal y evidencia clínica | (`fiebre`, `tos`) | (`sangre_en_heces`, `febricula`) | (`estornudos`) |
| `r13` | Activación de referencia médica por alarma, diagnóstico inconcluso o falta de tratamiento | — | (**`sangre_en_heces`**) | — |
| `r14` | Identificación de medicamentos indicados para el diagnóstico | (5 indicados) | (3 indicados) | (4 indicados) |
| `r15` | Descarte farmacológico por alergia (principio activo o familia) | — | — | (`loratadina_10` por `loratadina`) |
| `r16` | Descarte por contraindicación (diagnóstico, crónica o `no_descartable`) | (AINE/AAS por **`dengue` no descartado**) | — | — |
| `r17` | Descarte farmacológico por edad inferior a la mínima segura | (`naproxeno_250`, `acido_acetilsalicilico_500`: 15 < 16) | — | — |
| `r18` | Descarte farmacológico por embarazo en curso | — | (`metronidazol_500`, `tinidazol_500`) | — |
| `r19` | Descarte farmacológico por interacción con tratamiento actual | — | — | (`pseudoefedrina_60` con `salbutamol`) |
| `r20` | Recomendación de tratamiento seguro y alternativa con otro principio activo | (`paracetamol_500`, `oseltamivir_75`) | (`paromomicina_250`) | (`cetirizina_10`, `fluticasona_nasal`) |
| **Total** | **Reglas únicas activadas por caso (mínimo exigido: 10)** | **16 reglas** | **16 reglas** | **16 reglas** |

> En conjunto, los 3 casos clínicos ejercitan **las 20 reglas (`100 %` del catálogo)** y demuestran **los 5 motivos de descarte farmacológico** (`alergia`, `contraindicacion`, `edad`, `embarazo` e `interaccion`).

---

## 6. Consultas de demostración en SWI-Prolog para la defensa

Desde la raíz del repositorio pueden ejecutarse directamente estas consultas para verificar el motor en vivo:

```powershell
# 1. Diagnóstico más probable y tabla de probabilidades de los 3 casos
swipl -q -g "consult('prolog/main.pl'), forall(caso(C,_,_,_), (diagnostico_mas_probable(C, G), findall(E-N-P, probabilidad(C,E,N,P), L), format('~w -> ~w | ~w~n', [C, G, L])))" -t halt

# 2. Tratamiento seguro, descartes farmacológicos, alternativas y necesidad de referencia
swipl -q -g "consult('prolog/main.pl'), forall(caso(C,_,_,_), (tratamiento_recomendado(C, Seg), findall(M-Mot-Det, medicamento_descartado(C,M,Mot,Det), Desc), findall(D-A, alternativa(C,D,A), Alts), (requiere_referencia(C)->Ref=si;Ref=no), format('~w (ref=~w)~n  seguros=~w~n  descartados=~w~n  alternativas=~w~n', [C, Ref, Seg, Desc, Alts])))" -t halt

# 3. Contradicciones detectadas y conteo de reglas activadas por caso (>= 10)
swipl -q -g "consult('prolog/main.pl'), forall(caso(C,_,_,_), (findall(D1-D2, contradiccion_declaraciones(C,D1,D2), CD), findall(D-Ev, contradiccion_evidencia(C,D,Ev), CE), findall(R, (explicacion(C,_,Rs), member(R,Rs)), Todas), sort(Todas, Unicas), length(Unicas, Total), format('~w -> ~w reglas ~w | decl=~w | evid=~w~n', [C, Total, Unicas, CD, CE])))" -t halt
```

---

## 7. Fuentes médicas consultadas

* **Detalle clínico por enfermedad (síntomas, criterios, exclusiones, evolución, complicaciones y alarmas):** [`docs/conocimiento/fuentes_enfermedades.md`](fuentes_enfermedades.md) (I2).
* **Fichas técnicas y guías terapéuticas del catálogo de 26 medicamentos:** [`docs/conocimiento/fuentes_medicamentos.md`](fuentes_medicamentos.md) (I1).

### Resumen bibliográfico de las 12 enfermedades (consultadas el 08/12/2026)

| Código | Institución / Autores | Documento / Guía clínica | Enfermedades respaldadas | Enlace |
| :---: | :--- | :--- | :--- | :--- |
| **[F1]** | OPS / OMS | *Dengue: guías para la atención de enfermos en la Región de las Américas* (2.ª ed.) | `dengue` (signos de alarma y contraindicación de AINE) | https://www.paho.org/es/documentos/dengue-guias-para-atencion-enfermos-region-americas-2a-edicion |
| **[F2]** | OMS | *Dengue y dengue grave — Nota descriptiva* | `dengue` | https://www.who.int/es/news-room/fact-sheets/detail/dengue-and-severe-dengue |
| **[F3]** | MedlinePlus (NIH) | *Dengue* | `dengue` | https://medlineplus.gov/spanish/dengue.html |
| **[F4]** | OMS | *Gripe (estacional) — Nota descriptiva* | `influenza` | https://www.who.int/es/news-room/fact-sheets/detail/influenza-(seasonal) |
| **[F5]** | MedlinePlus (NIH) | *Gripe (Influenza)* | `influenza` | https://medlineplus.gov/spanish/flu.html |
| **[F6]** | CDC | *Influenza Antiviral Medications: Summary for Clinicians* | `influenza` | https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html |
| **[F7]** | OMS | *Enfermedad por coronavirus (COVID-19) — Nota descriptiva* | `covid19` | https://www.who.int/es/news-room/fact-sheets/detail/coronavirus-disease-(covid-19) |
| **[F8]** | MedlinePlus (NIH) | *Enfermedad del coronavirus 2019 (COVID-19)* | `covid19` | https://medlineplus.gov/spanish/covid19coronavirusdisease2019.html |
| **[F9]** | IDSA · Shulman ST, et al. (2012) | *Clinical Practice Guideline for Group A Streptococcal Pharyngitis* | `faringitis_bacteriana` | https://pubmed.ncbi.nlm.nih.gov/22965026/ |
| **[F10]** | MedlinePlus (NIH) | *Amigdalitis estreptocócica — Enciclopedia médica* | `faringitis_bacteriana` | https://medlineplus.gov/spanish/ency/article/000639.htm |
| **[F11]** | OMS | *Enfermedades diarreicas — Nota descriptiva* | `gastroenteritis_viral`, `amebiasis` | https://www.who.int/es/news-room/fact-sheets/detail/diarrhoeal-disease |
| **[F12]** | OMS / UNICEF | *Clinical management of acute diarrhoea (Joint Statement)* | `gastroenteritis_viral` | https://iris.who.int/handle/10665/68627 |
| **[F13]** | MedlinePlus (NIH) | *Gastroenteritis viral (gripe estomacal) — Enciclopedia médica* | `gastroenteritis_viral` | https://medlineplus.gov/spanish/ency/article/000252.htm |
| **[F14]** | OMS | *Inocuidad de los alimentos — Nota descriptiva* | `intoxicacion_alimentaria` | https://www.who.int/es/news-room/fact-sheets/detail/food-safety |
| **[F15]** | MedlinePlus (NIH) | *Intoxicación alimentaria — Enciclopedia médica* | `intoxicacion_alimentaria` | https://medlineplus.gov/spanish/ency/article/001652.htm |
| **[F16]** | MedlinePlus (NIH) | *Amebiasis — Enciclopedia médica* | `amebiasis` | https://medlineplus.gov/spanish/ency/article/000298.htm |
| **[F17]** | CDC DPDx | *Amebiasis: Treatment* | `amebiasis` | https://www.cdc.gov/dpdx/amebiasis/tx.html |
| **[F18]** | MedlinePlus (NIH) | *Gastritis — Enciclopedia médica* | `gastritis` | https://medlineplus.gov/spanish/ency/article/001150.htm |
| **[F19]** | MedlinePlus (NIH) | *Resfriado común — Enciclopedia médica* | `resfriado_comun` | https://medlineplus.gov/spanish/ency/article/000678.htm |
| **[F20]** | ARIA · Brozek JL, et al. (2010) | *Allergic Rhinitis and its Impact on Asthma (ARIA) guidelines: 2010 revision* | `rinitis_alergica` | https://pubmed.ncbi.nlm.nih.gov/20816182/ |
| **[F21]** | MedlinePlus (NIH) | *Rinitis alérgica — Enciclopedia médica* | `rinitis_alergica` | https://medlineplus.gov/spanish/ency/article/000813.htm |
| **[F22]** | IDSA · Chow AW, et al. (2012) | *IDSA Clinical Practice Guideline for Acute Bacterial Rhinosinusitis* | `sinusitis` | https://pubmed.ncbi.nlm.nih.gov/22438350/ |
| **[F23]** | MedlinePlus (NIH) | *Sinusitis — Enciclopedia médica* | `sinusitis` | https://medlineplus.gov/spanish/ency/article/000647.htm |
| **[F24]** | MedlinePlus (NIH) | *Bronquitis aguda — Enciclopedia médica* | `bronquitis` | https://medlineplus.gov/spanish/ency/article/001087.htm |

---

## 8. Validación contra la suite automatizada de QA y ajustes (T4.5 / T2.9)

La base de conocimiento y el motor de inferencia se validaron frente a las tres suites automatizadas en `tests/prolog/` (`contrato.pl`, `caso_respiratorio_test.pl` e `inferencia_test.pl`), alcanzando **100 % de pruebas aprobadas** (superando el umbral mínimo del 80 % exigido en el objetivo SMART del enunciado):

* **Firmas del contrato (`tests/prolog/contrato.pl`):** `18/18` predicados públicos disponibles en `user:`.
* **Integridad estructural de hechos (`tests/prolog/caso_respiratorio_test.pl`):** `6/6` pruebas aprobadas.
* **Suite integral de las 16 inferencias en los 3 casos (`tests/prolog/inferencia_test.pl`):** `25/25` pruebas aprobadas, incluidas las cuatro regresiones del [cierre de QA](../tecnica/entrega-m5.md#verificación-de-las-correcciones-del-issue-99).
* **Ajuste aplicado en `T2.9` (`#45`):** a partir de la observación registrada por QA en `docs/tecnica/operacion-y-qa.md`, se refinó `criterio_minimo/3` de `gastroenteritis_viral` en `prolog/hechos/enfermedades.pl` a `[diarrea_acuosa, nauseas, vomitos, dolor_abdominal, copro_negativo_parasitos]` (mínimo `3`), evitando que cuadros sin diarrea acuosa ni vómitos cumplan preliminarmente el criterio mínimo antes de su descarte, quedando `cumple_criterios_minimos(caso_digestivo, Enf)` alineado de forma exacta con `[amebiasis, gastritis]`. Asimismo, se reforzó la deduplicación en `prolog/reglas/tratamiento.pl` ante inserciones dinámicas desde el módulo administrativo.
