# Documentación técnica: introducción y mapa

**Logic Detective: Diagnóstico y Farmacia** · Grupo 7 · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026

> **Aviso académico:** sistema con fines exclusivamente académicos; no sustituye el criterio de un profesional de la salud y no debe usarse con pacientes reales.

## 1. Sistemas expertos

Un sistema experto es un programa de inteligencia artificial simbólica que resuelve problemas de un dominio concreto usando conocimiento declarado de forma explícita. Tiene tres partes principales:

| Parte | Función | En Logic Detective |
| :--- | :--- | :--- |
| Base de conocimiento | Hechos y reglas del dominio | `prolog/hechos/` y `prolog/reglas/` |
| Motor de inferencia | Aplica las reglas a los hechos para obtener conclusiones | SWI-Prolog |
| Interfaz y explicación | Presenta las conclusiones y por qué se llegó a ellas | Aplicación Flask y `explicacion/3` |

A diferencia de un modelo entrenado con datos, cada conclusión puede rastrearse hasta las reglas y los hechos que la produjeron. Esa trazabilidad es importante cuando la decisión debe justificarse, como al descartar un medicamento.

## 2. MYCIN

MYCIN es uno de los sistemas expertos médicos clásicos. Se desarrolló en la Universidad de Stanford durante la década de 1970, a partir del trabajo doctoral de Edward Shortliffe y con la participación de Bruce Buchanan, entre otros. Ayudaba a identificar las bacterias causantes de infecciones graves, como bacteriemia y meningitis, y recomendaba antibióticos ajustando la dosis al peso del paciente.

- Representaba el conocimiento con varios cientos de reglas del tipo *si condición, entonces conclusión*, escritas en Lisp.
- Razonaba principalmente con **encadenamiento hacia atrás**: partía de una hipótesis y buscaba la evidencia que la sostuviera.
- Manejaba la incertidumbre con **factores de certeza**.
- Podía explicar por qué hacía una pregunta y cómo había llegado a una conclusión.
- En evaluaciones controladas sus recomendaciones se compararon favorablemente con las de especialistas, pero no se llegó a usar en la atención rutinaria de pacientes.

Su motor, separado del conocimiento médico, dio origen a EMYCIN, una estructura reutilizable para construir otros sistemas expertos.

### Relación con nuestro sistema

| Aspecto | MYCIN | Logic Detective |
| :--- | :--- | :--- |
| Conocimiento | Reglas de producción en Lisp | Hechos y reglas de Prolog |
| Inferencia | Encadenamiento hacia atrás | Resolución de Prolog, que también parte del objetivo y retrocede |
| Incertidumbre | Factores de certeza | Puntaje ponderado de 0 a 100 y niveles alta, media, baja o descartada |
| Seguridad farmacológica | Selección de antibióticos según el paciente | Descarte por alergia, contraindicación, edad, embarazo e interacción |
| Explicación | Preguntas «por qué» y «cómo» | Reglas activadas (`r01` a `r20`) por conclusión |

**Referencia:** Buchanan, B. G. y Shortliffe, E. H. (1984). *Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project*. Addison-Wesley.

## 3. Integración de Python y Prolog

PySwip permite consultar SWI-Prolog desde Python. La aplicación carga `prolog/main.pl`, envía consultas y convierte las respuestas a tipos simples para la interfaz. Toda la deducción ocurre en Prolog. El detalle está en [arquitectura y API](arquitectura.md).

## 4. Roles del equipo

| Integrante | Rol | Responsabilidad principal |
| :--- | :--- | :--- |
| David Barrios | Product Owner (capitán) | Visión, backlog, catálogo de medicamentos, módulo administrativo y entrega |
| Álvaro Ceballos | Ingeniero de conocimiento | Fuentes médicas, casos clínicos y reglas de inferencia |
| Yulianne Nicole López Elias | Desarrolladora de aplicación | Interfaz, API, integración con Prolog, bitácora e informe |
| Enner Mendizabal | DevOps y calidad (QA) | Contenedores, CI/CD, pruebas y despliegue |

## 5. Contenido de la documentación técnica

| Tema | Documento |
| :--- | :--- |
| Instalación, despliegue, CI/CD y pruebas | [README](../../README.md#instalación-y-ejecución) y [operación y QA](operacion-y-qa.md) |
| Arquitectura, API y diagramas | [Arquitectura](arquitectura.md) y [flujo del sistema](diagramas/flujo_sistema.png) |
| Hechos y reglas de la base de conocimiento | [Base de conocimiento](../conocimiento/base_conocimiento.md) |
| Fuentes médicas | [Enfermedades](../conocimiento/fuentes_enfermedades.md) y [medicamentos](../conocimiento/fuentes_medicamentos.md) |
| Evolución del tablero por milestone | [Kanban](../gestion/kanban.md) |
