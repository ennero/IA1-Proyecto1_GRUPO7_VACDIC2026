# Caso clínico 2 (`caso_digestivo`) — Resultados esperados para QA (T2.5 → T4.5)

Responsable: **I2 (Ingeniero de conocimiento)** · Archivo: `prolog/hechos/caso_digestivo.pl`
Consumidor principal: **I4 (DevOps y QA)** para el diseño de pruebas automatizadas en `T4.5`.

> **Aviso académico:** Caso clínico ficticio con fines exclusivamente académicos.

---

## 1. Resumen del caso y cumplimiento de mínimos

* **Identificador:** `caso_digestivo` (`Dificultad = avanzado`).
* **Paciente completa:** Mariana Gómez, 29 años, 64 kg, sexo femenino (`f`), **embarazo en curso (`si`)**, con alergia a `aine`, antecedente crónico de `hipertension` y tratamiento actual ocasional con `paracetamol`.
* **Conteo de elementos:**
  * **4 candidatas:** `gastroenteritis_viral`, `intoxicacion_alimentaria`, `amebiasis`, `gastritis`.
  * **15 evidencias** (9 `presente`, 6 `ausente`; incluye síntomas, signos y 2 pruebas diagnósticas con `resultado_prueba/3`).
  * **5 antecedentes:** `consumo_agua_no_potable`, `consumo_vegetales_crudos_calle`, `saneamiento_deficiente`, `consumo_alimento_sospechoso`, `hipertension`.
  * **6 declaraciones:** 4 de la `paciente` y 2 del `familiar` (esposo).

### Lógica clínica clave del caso (evolución, alimentos, laboratorio, alarma y embarazo)

El caso cumple los tres ejes diferenciales exigidos por el enunciado para el síndrome digestivo:

1. **Tiempo de evolución (`10` días):** es compatible con la instalación subaguda de la **`amebiasis`** (`[7, 28]` días) y con `gastritis` (`[2, 14]` días), pero **incompatible** con los cuadros autolimitados agudos de `intoxicacion_alimentaria` (`[1, 3]` días) y `gastroenteritis_viral` (`[1, 5]` días).
2. **Alimentos e higiene hídrica:** antecedente confirmado de `consumo_agua_no_potable`, `consumo_vegetales_crudos_calle` y `saneamiento_deficiente`.
3. **Resultados de laboratorio:** `prueba_copro_ameba` (`presente`) identifica trofozoítos hematófagos y quistes de *Entamoeba histolytica*, lo que además actúa como criterio de exclusión definitivo frente a `gastroenteritis_viral` e `intoxicacion_alimentaria`.
4. **Signo de alarma y referencia médica:** la presencia de **`sangre_en_heces`** (disentería amebiana en paciente gestante) activa `alarma(caso_digestivo, sangre_en_heces)` y **`requiere_referencia(caso_digestivo)`**.
5. **Seguridad farmacológica en embarazo:** de los 3 medicamentos indicados para `amebiasis` (`metronidazol_500`, `tinidazol_500`, `paromomicina_250`), el motor **descarta `metronidazol_500` y `tinidazol_500` por motivo `embarazo`** y recomienda **`paromomicina_250`** como alternativa luminal segura con distinto principio activo.

---

## 2. Resultados esperados por predicado del motor (T2.6 y T2.7)

> **Nota para CI:** Estos son los resultados que devuelve el motor (`T2.6` y `T2.7`) y que verifican las pruebas automatizadas.

| # | Predicado consultado para `caso_digestivo` | Resultado esperado en el motor real (M3) |
| :---: | :--- | :--- |
| **1** | `compatible_por_sintomas(caso_digestivo, Enf)` | `amebiasis` (`diarrea_con_moco`, `dolor_abdominal`, `tenesmo_rectal`), `gastritis` (`ardor_epigastrico`, `nauseas`), `gastroenteritis_viral` (`nauseas`), `intoxicacion_alimentaria` (`dolor_abdominal`) |
| **2** | `compatible_por_antecedentes(caso_digestivo, Enf)` | `amebiasis` (`consumo_agua_no_potable`, `consumo_vegetales_crudos_calle`, `saneamiento_deficiente`) e `intoxicacion_alimentaria` (`consumo_alimento_sospechoso`) |
| **3** | `compatible_por_evolucion(caso_digestivo, Enf)` | `amebiasis` (`[7, 28]`) y `gastritis` (`[2, 14]`) — 10 días excluye cronológicamente `gastroenteritis_viral` (`[1, 5]`) e `intoxicacion_alimentaria` (`[1, 3]`) |
| **4** | `cumple_criterios_minimos(caso_digestivo, Enf)` | `amebiasis` (5/5 ≥ 3) y `gastritis` (2/4 ≥ 2: `ardor_epigastrico`, `nauseas`) |
| **5** | `diagnostico_descartado(caso_digestivo, Enf, Ev)` | `(gastroenteritis_viral, sangre_en_heces)`, `(gastroenteritis_viral, prueba_copro_ameba)` e `(intoxicacion_alimentaria, prueba_copro_ameba)` |
| **6** | `no_descartable(caso_digestivo, Enf)` | `amebiasis` y `gastritis` |
| **7** | `contradiccion_declaraciones(caso_digestivo, D1, D2)` | `(decl_niega_agua_pozo, decl_confirma_agua_pozo)` (sobre `consumo_agua_no_potable`) |
| **8** | `contradiccion_evidencia(caso_digestivo, Decl, Ev)` | `(decl_niega_sangre_heces, sangre_en_heces)` y `(decl_niega_fiebre_digestivo, febricula)` |
| **9** | `alarma(caso_digestivo, Ev)` / `requiere_referencia(caso_digestivo)` | `alarma(caso_digestivo, sangre_en_heces)` → **Verdadero** y `requiere_referencia(caso_digestivo)` → **Verdadero** |
| **10** | `evidencias_de(caso_digestivo, amebiasis, Lista)` | `[diarrea_con_moco, dolor_abdominal, tenesmo_rectal, sangre_en_heces, distension_abdominal, febricula, prueba_copro_ameba]` (7 evidencias) |
| **11** | `complicacion_posible(caso_digestivo, amebiasis, Comp)` | `absceso_hepatico_amebiano`, `colitis_fulminante` |
| **12** | `probabilidad(caso_digestivo, Enf, Nivel, Puntaje)` | `amebiasis` → `alta`; `gastritis` → `baja` o `media`; `gastroenteritis_viral` → `descartada` (`0`); `intoxicacion_alimentaria` → `descartada` (`0`) |
| **13** | `diagnostico_mas_probable(caso_digestivo, Enf)` | **`amebiasis`** |
| **14** | `medicamento_indicado(caso_digestivo, Med)` | `metronidazol_500`, `tinidazol_500`, `paromomicina_250` |
| **15a** | `medicamento_descartado(caso_digestivo, Med, Motivo, Det)` | `(metronidazol_500, embarazo, embarazo)` y `(tinidazol_500, embarazo, embarazo)` |
| **15b** | `alternativa(caso_digestivo, MedDesc, MedAlt)` | Para `metronidazol_500` y `tinidazol_500` → `paromomicina_250` |
| **16** | `explicacion(caso_digestivo, Conclusion, Reglas)` | Activa ≥ 15 reglas del catálogo (`r01`–`r14`, `r18`, `r20`) |
| — | `tratamiento_recomendado(caso_digestivo, Lista)` | `[paromomicina_250]` (acompañado de `requiere_referencia(caso_digestivo)` por el signo de alarma `sangre_en_heces`) |
| — | `linea_temporal(caso_digestivo, ListaOrdenada)` | Día 1 (`dolor_abdominal`) → Día 2 (`distension_abdominal`) → Día 3 (`diarrea_con_moco`) → Día 4 (`nauseas`, `ardor_epigastrico`) → Día 5 (`tenesmo_rectal`) → Día 6 (`febricula`) → Día 8 (`sangre_en_heces`) → Día 10 (`prueba_copro_ameba`) |
