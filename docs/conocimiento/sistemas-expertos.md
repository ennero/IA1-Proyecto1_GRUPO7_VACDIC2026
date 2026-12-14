# Sistemas expertos y MYCIN

Un sistema experto es un programa de inteligencia artificial simbólica que resuelve problemas de un dominio concreto usando conocimiento declarado de forma explícita. Tiene tres partes principales:

| Parte                  | Función                                                  | En Logic Detective                  |
| :--------------------- | :------------------------------------------------------- | :---------------------------------- |
| Base de conocimiento   | Hechos y reglas del dominio                              | `prolog/hechos/` y `prolog/reglas/` |
| Motor de inferencia    | Aplica las reglas a los hechos para obtener conclusiones | SWI-Prolog                          |
| Interfaz y explicación | Presenta las conclusiones y por qué se llegó a ellas     | Aplicación Flask y `explicacion/3`  |

Cada conclusión puede rastrearse hasta las reglas y los hechos que la produjeron. Por ejemplo, el descarte de un medicamento se puede vincular con la restricción que activó la regla.

## MYCIN

MYCIN es uno de los sistemas expertos médicos clásicos. Se desarrolló en la Universidad de Stanford durante la década de 1970, a partir del trabajo doctoral de Edward Shortliffe y con la participación de Bruce Buchanan, entre otros. Ayudaba a identificar las bacterias causantes de infecciones graves, como bacteriemia y meningitis, y recomendaba antibióticos ajustando la dosis al peso del paciente.

- Representaba el conocimiento con varios cientos de reglas del tipo _si condición, entonces conclusión_, escritas en Lisp.
- Razonaba principalmente con **encadenamiento hacia atrás**: partía de una hipótesis y buscaba la evidencia que la sostuviera.
- Manejaba la incertidumbre con **factores de certeza**.
- Podía explicar por qué hacía una pregunta y cómo había llegado a una conclusión.
- En evaluaciones controladas sus recomendaciones se compararon favorablemente con las de especialistas, pero no se llegó a usar en la atención rutinaria de pacientes.

Su motor, separado del conocimiento médico, dio origen a EMYCIN, una estructura reutilizable para construir otros sistemas expertos.

## Relación con Logic Detective

| Aspecto                 | MYCIN                                       | Logic Detective                                                       |
| :---------------------- | :------------------------------------------ | :-------------------------------------------------------------------- |
| Conocimiento            | Reglas de producción en Lisp                | Hechos y reglas de Prolog                                             |
| Inferencia              | Encadenamiento hacia atrás                  | Resolución de Prolog, que también parte del objetivo y retrocede      |
| Incertidumbre           | Factores de certeza                         | Puntaje ponderado de 0 a 100 y niveles alta, media, baja o descartada |
| Seguridad farmacológica | Selección de antibióticos según el paciente | Descarte por alergia, contraindicación, edad, embarazo e interacción  |
| Explicación             | Preguntas «por qué» y «cómo»                | Reglas activadas (`r01` a `r20`) por conclusión                       |

**Referencia:** Buchanan, B. G. y Shortliffe, E. H. (1984). _Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project_. Addison-Wesley.
