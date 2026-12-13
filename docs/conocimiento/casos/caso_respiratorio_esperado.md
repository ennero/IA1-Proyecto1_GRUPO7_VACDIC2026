# Caso respiratorio y criterios de QA

Caso ficticio para la simulación académica. Los nombres de los predicados
siguen [el contrato de Prolog](../../tecnica/convenciones.md#44-contrato-de-la-base-de-conocimiento-prolog).
El caso contiene cuatro candidatas, doce evidencias, cinco antecedentes y
siete declaraciones (cinco de la paciente y dos del familiar). El resultado orientativo de la simulación es rinitis
alérgica por la exposición estacional, los estornudos, el prurito nasal y
ocular y la secreción acuosa.

Los identificadores de enfermedades y evidencias deben quedar alineados con
la base de I2. I1 debe confirmar cómo se representa `loratadina` en el
catálogo y qué alternativas existen para el caso ficticio. La ficha documenta
el salbutamol como tratamiento actual de la paciente simulada.

## Resultados a comprobar en el motor

| Prueba | Resultado esperado |
| --- | --- |
| Resp-01 · Compatibilidad por síntomas | Los estornudos, el prurito y la rinorrea apoyan rinitis alérgica. |
| Resp-02 · Antecedentes y evolución | La exposición a polen y el comienzo inmediato se reflejan en los criterios aplicados. |
| Resp-03 · Criterios mínimos y exclusiones | Se cumplen los criterios de la candidata principal. Para cada descarte, QA comprobará el criterio explícito acordado con I2. |
| Resp-04 · Diagnósticos sin descarte | Una candidata sin criterio de exclusión queda como alternativa pendiente de contraste. |
| Resp-05 · Declaraciones contradictorias | La negación de exposición a polen contradice el relato de la familiar con el mismo identificador de antecedente. |
| Resp-06 · Declaración frente a evidencia | La negación de estornudos contradice el hallazgo documentado durante el episodio. |
| Resp-07 · Alarmas y referencia | El caso base carece de dificultad respiratoria. La prueba positiva de alarma requiere un escenario separado acordado con I2. |
| Resp-08 · Evidencias y complicaciones | La explicación cita las evidencias del caso. Las complicaciones se contrastan contra las relaciones declaradas por I2. |
| Resp-09 · Clasificación y diagnóstico final | Rinitis alérgica encabeza las candidatas, con su puntaje y nivel coherentes con las reglas. |
| Resp-10 · Indicación y exclusión por alergia | Si el catálogo indica un medicamento cuyo principio activo es loratadina, la alergia registrada lo excluye de los resultados seguros. |
| Resp-11 · Alternativas e interacciones | Cuando exista una alternativa elegible, su principio activo es distinto y pasa las restricciones registradas. |
| Resp-12 · Explicación final | El resultado enlaza las evidencias y reglas que justifican el diagnóstico y la exclusión del medicamento. |

En CI, [`caso_respiratorio_test.pl`](../../../tests/prolog/caso_respiratorio_test.pl)
comprueba los hechos por separado y
[`inferencia_test.pl`](../../../tests/prolog/inferencia_test.pl) valida los
resultados del motor sobre los tres casos. La API también comprueba que el
informe respiratorio refleje los descartes por alergia e interacción.

[Referencia para los síntomas del caso simulado](https://medlineplus.gov/ency/article/000813.htm)
