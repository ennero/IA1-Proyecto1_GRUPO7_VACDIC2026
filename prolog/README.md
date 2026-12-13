# Base de conocimiento y motor de inferencia (Prolog)

Esta carpeta contiene todo el razonamiento de Logic Detective. Según el enunciado, la identificación de enfermedades compatibles, los descartes, las contradicciones, el diagnóstico y la recomendación de medicamentos se resuelven aquí y no en Python. La aplicación solo consulta estos predicados mediante PySwip.

**Requisito:** SWI-Prolog 9.x. En Docker ya está incluido.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `main.pl` | Punto de carga único. Declara los predicados compartidos como `multifile`, `dynamic` y `discontiguous`, y carga los demás archivos. |
| `hechos/enfermedades.pl` | Conocimiento médico general de las 12 enfermedades: síntomas cardinales, evidencias, criterios mínimos, factores de riesgo, evolución, exclusiones, complicaciones, signos de alarma y el catálogo de reglas con sus textos legibles. |
| `hechos/medicamentos.pl` | Catálogo de 26 medicamentos con indicaciones, contraindicaciones, interacciones, edad mínima y dosis de referencia. |
| `hechos/caso_fiebre.pl` | Caso 1: fiebre y dolor de cuerpo. |
| `hechos/caso_digestivo.pl` | Caso 2: malestar digestivo. |
| `hechos/caso_respiratorio.pl` | Caso 3: problema respiratorio. |
| `reglas/utilidades.pl` | Predicados de apoyo sobre listas: conteo, filtrado, eliminación de duplicados y ordenamiento recursivo. |
| `reglas/diagnostico.pl` | Compatibilidad por síntomas, antecedentes y evolución, criterios mínimos, descartes, probabilidad, diagnóstico más probable y línea temporal. |
| `reglas/contradicciones.pl` | Contradicciones entre declaraciones y entre una declaración y la evidencia, y signos de alarma que exigen referir al paciente. |
| `reglas/tratamiento.pl` | Medicamentos indicados, descartes por alergia, edad, embarazo, enfermedad crónica o interacción, y alternativas. |
| `reglas/explicacion.pl` | Explicación lógica con las reglas activadas, pistas y la vista de la base de conocimiento. |

## Casos incluidos

Cada caso modela un paciente completo, 4 enfermedades candidatas, al menos 12 evidencias, 5 antecedentes y 6 declaraciones, algunas contradictorias.

| Caso | Paciente | Evidencias |
| --- | --- | :-: |
| `caso_fiebre` | Adolescente | 15 |
| `caso_digestivo` | Paciente gestante | 15 |
| `caso_respiratorio` | Paciente con alergia y medicación actual | 12 |

## Conceptos de Prolog que se aplican

Hechos, reglas, consultas, variables, predicados, listas, recursividad, unificación, negación por fallo (`\+`) y cortes (`!`). La [documentación de la base de conocimiento](../docs/conocimiento/base_conocimiento.md) indica en qué archivo y línea se usa cada uno.

## Uso rápido

Desde la raíz del repositorio:

```bash
swipl -q -g "consult('prolog/main.pl')" -t halt
```

Ejemplos de consultas en el intérprete (`swipl prolog/main.pl`):

```prolog
?- caso(Id, Titulo, _, _).
?- diagnostico_mas_probable(caso_fiebre, Enfermedad).
?- tratamiento_recomendado(caso_respiratorio, Medicamentos).
?- diagnostico_mas_probable(caso_digestivo, Enf), explicacion(caso_digestivo, Enf, Reglas).
```

Las pruebas se ejecutan con:

```bash
swipl -q -g "consult('prolog/main.pl'), consult(['tests/prolog/contrato.pl', 'tests/prolog/inferencia_test.pl']), run_tests" -t halt
```

## Más información

- [Documentación técnica de la base de conocimiento](../docs/conocimiento/base_conocimiento.md)
- [Diccionario de átomos](../docs/conocimiento/atomos_base_conocimiento.md)
- [Contrato de predicados](../docs/tecnica/convenciones.md)
- [Fuentes de enfermedades](../docs/conocimiento/fuentes_enfermedades.md) y [de medicamentos](../docs/conocimiento/fuentes_medicamentos.md)
- Resultados esperados: [fiebre](../docs/conocimiento/casos/caso_fiebre_esperado.md), [digestivo](../docs/conocimiento/casos/caso_digestivo_esperado.md) y [respiratorio](../docs/conocimiento/casos/caso_respiratorio_esperado.md)
