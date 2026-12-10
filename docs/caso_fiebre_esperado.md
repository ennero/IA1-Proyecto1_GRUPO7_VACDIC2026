# Caso clínico 1 (`caso_fiebre`) — Resultados esperados para QA (T2.4 → T4.5)

Responsable: **I2 (Ingeniero de conocimiento)** · Archivo: `prolog/hechos/caso_fiebre.pl`
Consumidor principal: **I4 (DevOps y QA)** para el diseño de pruebas automatizadas en `T4.5`.

> **Aviso académico:** Caso clínico ficticio con fines exclusivamente académicos.

---

## 1. Resumen del caso y cumplimiento de mínimos

* **Identificador:** `caso_fiebre` (`Dificultad = basico`).
* **Paciente completo:** Carlos Méndez, 15 años, 56 kg, sexo masculino (`m`), embarazo `no_aplica`, con alergia a `penicilinas`, antecedente crónico de `rinitis_alergica` y tratamiento habitual con `cetirizina`.
* **Conteo de elementos:**
  * **4 candidatas:** `dengue`, `influenza`, `covid19`, `faringitis_bacteriana`.
  * **15 evidencias** (11 `presente`, 4 `ausente`; incluye síntomas, signos y 3 pruebas de laboratorio con `resultado_prueba/3`).
  * **5 antecedentes:** `viaje_zona_endemica`, `picadura_mosquitos`, `contacto_enfermo_respiratorio`, `sin_vacuna_influenza`, `edad_escolar_adolescente`.
  * **6 declaraciones:** 4 del `paciente` y 2 del `familiar` (madre).

### Lógica clínica clave del caso (restricción de AINE ante dengue no descartado)

El paciente presenta un cuadro respiratorio febril agudo de **3 días** con **influenza A confirmada** por prueba rápida (`prueba_influenza_positiva`), mientras que COVID-19 y faringitis estreptocócica quedan descartadas por pruebas negativas específicas. Sin embargo, el paciente **viajó hace 5 días a una zona endémica con picaduras de mosquitos**, cursa con fiebre alta, mialgias y cefalea, y **no cuenta con prueba NS1/IgM negativa para dengue**. Por ello:

1. El diagnóstico más probable es **`influenza`**.
2. **`dengue` permanece como `no_descartable`** (posible coinfección o sospecha activa sin criterio de exclusión).
3. Al evaluar los 5 medicamentos indicados en el catálogo para `influenza`, el motor **descarta todos los AINE y salicilatos** (`ibuprofeno_400`, `naproxeno_250` y `acido_acetilsalicilico_500`):
   * Por **`contraindicacion` con `dengue`** (cumpliendo el requisito del enunciado: *"Importa descartar dengue antes de recomendar un antiinflamatorio, porque los AINE como el ibuprofeno están contraindicados en ese caso"*).
   * Adicionalmente, `naproxeno_250` y `acido_acetilsalicilico_500` se descartan por **`edad` (`16` años)** al tratarse de un adolescente de 15 años (riesgo de síndrome de Reye con ácido acetilsalicílico).
4. Se recomiendan únicamente **`paracetamol_500`** y **`oseltamivir_75`**.

---

## 2. Resultados esperados por predicado del motor (T2.6 y T2.7)

> **Nota para CI:** Estos resultados son los que devolverá el motor real al integrar `T2.6` y `T2.7` en M3 (mientras tanto, los predicados de `prolog/reglas/` responden con los datos fijos del contrato `T2.1`).

| # | Predicado consultado para `caso_fiebre` | Resultado esperado en el motor real (M3) |
| :---: | :--- | :--- |
| **1** | `compatible_por_sintomas(caso_fiebre, Enf)` | `influenza`, `dengue`, `covid19`, `faringitis_bacteriana` (todas comparten `fiebre`, y las respiratorias `tos`/`odinofagia`) |
| **2** | `compatible_por_antecedentes(caso_fiebre, Enf)` | `influenza` (`contacto_enfermo_respiratorio`, `sin_vacuna_influenza`), `dengue` (`viaje_zona_endemica`, `picadura_mosquitos`), `faringitis_bacteriana` (`edad_escolar_adolescente`) |
| **3** | `compatible_por_evolucion(caso_fiebre, Enf)` | `dengue`, `influenza`, `covid19`, `faringitis_bacteriana` (día 3 dentro de las ventanas `[2,7]` y `[2,14]`) |
| **4** | `cumple_criterios_minimos(caso_fiebre, Enf)` | `influenza` (6/6 ≥ 3), `dengue` (3/8 ≥ 3: `fiebre`, `mialgias`, `cefalea`), `covid19` (3/6 ≥ 3 antes de exclusión) |
| **5** | `diagnostico_descartado(caso_fiebre, Enf, Ev)` | `(covid19, prueba_covid_negativa)` y `(faringitis_bacteriana, prueba_estreptococo_negativa)` |
| **6** | `no_descartable(caso_fiebre, Enf)` | `influenza` y `dengue` |
| **7** | `contradiccion_declaraciones(caso_fiebre, D1, D2)` | `(decl_niega_viaje, decl_confirma_viaje)` (sobre `viaje_zona_endemica`) |
| **8** | `contradiccion_evidencia(caso_fiebre, Decl, Ev)` | `(decl_niega_fiebre, fiebre)` y `(decl_niega_tos, tos)` |
| **9** | `alarma(caso_fiebre, Ev)` / `requiere_referencia(caso_fiebre)` | Falso (sin signos de alarma presentes y cuenta con tratamiento seguro) |
| **10** | `evidencias_de(caso_fiebre, influenza, Lista)` | `[fiebre, tos, mialgias, cefalea, fatiga, odinofagia, rinorrea_acuosa, escalofrios, prueba_influenza_positiva]` (9 evidencias) |
| **11** | `complicacion_posible(caso_fiebre, influenza, Comp)` | `neumonia_secundaria`, `exacerbacion_asmatica` (y para `dengue`: `dengue_grave`, `choque_por_dengue`) |
| **12** | `probabilidad(caso_fiebre, Enf, Nivel, Puntaje)` | `influenza` → `alta`; `dengue` → `media`; `covid19` → `descartada` (`0`); `faringitis_bacteriana` → `descartada` (`0`) |
| **13** | `diagnostico_mas_probable(caso_fiebre, Enf)` | **`influenza`** |
| **14** | `medicamento_indicado(caso_fiebre, Med)` | `paracetamol_500`, `ibuprofeno_400`, `naproxeno_250`, `acido_acetilsalicilico_500`, `oseltamivir_75` |
| **15a** | `medicamento_descartado(caso_fiebre, Med, Motivo, Det)` | `(ibuprofeno_400, contraindicacion, dengue)`, `(naproxeno_250, contraindicacion, dengue)`, `(naproxeno_250, edad, 16)`, `(acido_acetilsalicilico_500, contraindicacion, dengue)`, `(acido_acetilsalicilico_500, edad, 16)` |
| **15b** | `alternativa(caso_fiebre, MedDesc, MedAlt)` | Para `ibuprofeno_400`, `naproxeno_250` y `acido_acetilsalicilico_500` → `paracetamol_500` (y `oseltamivir_75` como antiviral seguro indicado) |
| **16** | `explicacion(caso_fiebre, Conclusion, Reglas)` | Activa ≥ 14 reglas del catálogo (`r01`–`r12`, `r14`, `r16`, `r17`, `r20`) |
| — | `tratamiento_recomendado(caso_fiebre, Lista)` | `[oseltamivir_75, paracetamol_500]` (ambos seguros para 15 años y sin contraindicación en dengue) |
| — | `linea_temporal(caso_fiebre, ListaOrdenada)` | Día 1 (`fiebre`, `escalofrios`, `mialgias`, `cefalea`, `fatiga`) → Día 2 (`tos`, `rinorrea_acuosa`, `odinofagia`) → Día 3 (`prueba_influenza_positiva`, `prueba_covid_negativa`, `prueba_estreptococo_negativa`) |
