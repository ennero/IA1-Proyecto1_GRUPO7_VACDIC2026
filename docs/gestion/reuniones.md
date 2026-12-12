# Registro de reuniones diarias (TC.1)

**Proyecto:** Logic Detective: Diagnóstico y Farmacia · **Grupo 7** · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026

Este documento registra las reuniones de seguimiento del equipo y sirve como evidencia para el informe de participación. Cada reunión incluye su propósito, el aporte y el plan de cada integrante, los acuerdos tomados y la captura de la sesión.

## Integrantes

| Código | Integrante | Usuario de GitHub | Rol |
| :----: | :--------- | :---------------- | :-- |
| I1 | David Barrios | @DavidBarrios45 | Product Owner (capitán) |
| I2 | Álvaro | @AlvaroCeballos | Ingeniero de conocimiento |
| I3 | @Yuliniclee | @Yuliniclee | Desarrolladora de aplicación |
| I4 | Enner | @ennero | DevOps y calidad (QA) |

## Índice de reuniones

| Fecha | Horario | Tema principal | Asistencia |
| :---- | :------ | :------------- | :--------: |
| [08-12-26](#08-12-26) | 19:00–19:30 | Cierre de la planificación y los cimientos (M1) | 4 de 4 |
| [09-12-26](#09-12-26) | 21:00–21:30 | Base de conocimiento (M2) | 4 de 4 |
| [10-12-26](#10-12-26) | 21:30–22:00 | Motor de inferencia (M3) | 4 de 4 |
| [11-12-26](#11-12-26) | 20:00-20:30 | Integración, administración y despliegue (M4) | 4 de 4 |
| [12-12-26](#12-12-26) | 10:30-11:00 | Documentación y entrega (M5) | 4 de 4 |

---

## 08-12-26

**Horario:** 19:00–19:30 · **Asistencia:** los 4 integrantes · **Milestone:** M1 - Planificación y cimientos

### Descripción

Primera reunión de seguimiento, centrada en el cierre de los cimientos del proyecto. Se revisó la creación del repositorio, los milestones, el tablero kanban y el backlog (T1.1 y T1.2, #1 y #2), la publicación de las convenciones (T1.3, #3), la configuración de Docker, CI y protección de ramas (T4.1 a T4.3, #21 a #23) y el esqueleto de la aplicación (T3.1, #13). El punto pendiente más importante era el contrato ejecutable de Prolog (T2.1, #37), del que dependía el avance de la aplicación y de las pruebas.

### Participación por integrante

#### I1 · David Barrios, Product Owner

- **Avance:** terminó sus issues de M1: repositorio, milestones, tablero kanban, convenciones, plantilla de PR, README y catálogo de 26 medicamentos con sus fuentes.
- **Plan:** diagrama de flujo v1 (T1.5), captura del kanban de M2 y seguimiento del equipo.
- **Bloqueos:** ninguno.

#### I2 · Álvaro, Ingeniero de conocimiento

- **Avance:** estaba terminando el contrato ejecutable de Prolog (T2.1) y subiéndolo en un PR.
- **Plan:** enfermedades y casos clínicos 1 y 2 (T2.3 a T2.5); inicio de las reglas de diagnóstico.
- **Bloqueos:** ninguno.

#### I3 · @Yuliniclee, Desarrolladora de aplicación

- **Avance:** terminó sus issues asignados de M1 (esqueleto de la aplicación Flask con PySwip).
- **Plan:** pantalla de inicio y módulo de consulta, parte de investigación (T3.2 y T3.3).
- **Bloqueos:** ninguno.

#### I4 · Enner, DevOps y QA

- **Avance:** terminó sus issues de M1: Docker, CI, protección de ramas, preparación del despliegue y caso respiratorio.
- **Plan:** inicio de las pruebas de la base de conocimiento (T4.5).
- **Bloqueos:** ninguno.

### Acuerdos

- Integrar cuanto antes el PR de T2.1, porque I3 e I4 lo necesitan para avanzar.
- Capturar el kanban de M1 al cierre del día.

### Captura de la reunión

![Reunión del 08-12-26](reuniones/reunion_08-12.png)

---

## 09-12-26

**Horario:** 21:00–21:30 · **Asistencia:** los 4 integrantes · **Milestone:** M2 - Base de conocimiento

### Descripción

Reunión dedicada al cierre de la base de conocimiento. Se revisó el conocimiento médico general y los tres casos clínicos (T2.3 a T2.5, #39 a #41, y T4.4, #24), la pantalla de inicio y la investigación progresiva del caso (T3.2 y T3.3, #14 y #15) y el diagrama de flujo del sistema (T1.5, #5). Con esa base, el equipo planificó el inicio del motor de inferencia (M3).

### Participación por integrante

#### I1 · David Barrios, Product Owner

- **Avance:** terminó su issue pendiente de M2: diagrama de flujo del sistema (T1.5, #5).
- **Plan:** inicio del módulo administrativo (T1.6), captura del kanban de M2 y seguimiento del equipo.
- **Bloqueos:** ninguno.

#### I2 · Álvaro, Ingeniero de conocimiento

- **Avance:** terminó sus issues de M2: conocimiento médico general y casos clínicos 1 y 2 (T2.3 a T2.5, #39, #40 y #41).
- **Plan:** reglas de inferencia de diagnóstico, contradicciones y tratamiento (T2.6 y T2.7).
- **Bloqueos:** ninguno.

#### I3 · @Yuliniclee, Desarrolladora de aplicación

- **Avance:** terminó sus issues de M2: pantalla de inicio y módulo de consulta, parte de investigación (T3.2 y T3.3, #14 y #15).
- **Plan:** módulo de consulta, parte de análisis, y bitácora (T3.4 y T3.5).
- **Bloqueos:** ninguno.

#### I4 · Enner, DevOps y QA

- **Avance:** cerró su issue de M2, caso clínico 3 (T4.4, #24), e integró los PR de la base de conocimiento (#58, #59 y #61).
- **Plan:** pruebas de la base de conocimiento (T4.5), inicio de las pruebas de la API (T4.6) y del despliegue (T4.7).
- **Bloqueos:** ninguno.

### Acuerdos

- Cerrar M2 en la fecha prevista.
- Capturar el kanban al cierre del día.
- Continuar con M3 (motor de inferencia), que vence el 10/12.

### Captura de la reunión

![Reunión del 09-12-26](reuniones/reunion_09-12.png)

---

## 10-12-26

**Horario:** 21:30–22:00 · **Asistencia:** los 4 integrantes · **Milestone:** M3 - Motor de inferencia

### Descripción

Reunión de cierre del motor de inferencia. Se revisaron las reglas de diagnóstico, contradicciones, tratamiento, explicación y pistas con su documentación (T2.6 a T2.8, #42 a #44), el módulo de consulta con análisis y bitácora persistente (T3.4 y T3.5, #16 y #17) y las pruebas automatizadas de la base de conocimiento (T4.5, #25). El equipo planificó la integración, la administración y el despliegue (M4).

### Participación por integrante

#### I1 · David Barrios, Product Owner

- **Avance:** revisó e integró el PR del módulo de consulta, parte de análisis (T3.4, #64), y tomó las capturas del kanban y de los milestones al cierre de M3.
- **Plan:** módulo administrativo (T1.6, #6) y seguimiento del equipo.
- **Bloqueos:** ninguno.

#### I2 · Álvaro, Ingeniero de conocimiento

- **Avance:** terminó las reglas de inferencia y la documentación de la base de conocimiento (T2.6 a T2.8, #42, #43 y #44; PR #65, #66 y #67).
- **Plan:** corrección de reglas según los resultados de las pruebas (T2.9, #45).
- **Bloqueos:** ninguno.

#### I3 · @Yuliniclee, Desarrolladora de aplicación

- **Avance:** terminó el módulo de consulta, parte de análisis, y la bitácora con persistencia en PostgreSQL (T3.4 y T3.5, #16 y #17; PR #64 y #68).
- **Plan:** informe final del caso y documentación de arquitectura (T3.6 y T3.7, #18 y #19).
- **Bloqueos:** ninguno.

#### I4 · Enner, DevOps y QA

- **Avance:** terminó las pruebas de la base de conocimiento, la documentación de instalación y pruebas y la solución de problemas (T4.5, T4.8 y T4.9; PR #69), y la selección aleatoria de casos (TO.4, PR #70).
- **Plan:** pruebas de la API (T4.6, #26) y despliegue (T4.7, #27).
- **Bloqueos:** ninguno.

### Acuerdos

- M3 (motor de inferencia) queda cerrado en la fecha prevista.
- Capturar el kanban al cierre del día.
- Continuar con M4 (integración, administración y despliegue), que vence el 11/12 junto con el congelamiento de funcionalidades.

### Captura de la reunión

![Reunión del 10-12-26](reuniones/reunion_10-12.png)

---

## 11-12-26

**Horario:** 20:00-20:30 · **Asistencia:** los 4 integrantes · **Milestone:** M4 - Integración, administración y despliegue

### Descripción

Reunión de cierre de la integración, la administración y el despliegue. Se revisaron el módulo administrativo (T1.6, #6), el informe final del caso (T3.6, #18), la documentación y corrección de las reglas de la base de conocimiento (T2.8 y T2.9, #44 y #45), las pruebas de la API y el despliegue en Heroku (T4.6 y T4.7, #26 y #27) y la documentación de la arquitectura y la API (T3.7, #19). El equipo planificó la documentación y la entrega final (M5).

### Participación por integrante

#### I1 · David Barrios, Product Owner

- **Avance:** integró el módulo administrativo con inicio de sesión y edición de casos, medicamentos y enfermedades (T1.6, #6; PR #77).
- **Plan:** capturas del kanban al cierre de M4 y M5 (T1.7), manual de usuario (T1.8), documentación técnica (T1.9), informe de participación (T1.10), presentación (T1.11) y seguimiento de la entrega (T1.12).
- **Bloqueos:** por confirmar.

#### I2 · Álvaro, Ingeniero de conocimiento

- **Avance:** cerró la documentación de la base de conocimiento y la corrección de reglas según las pruebas (T2.8 y T2.9, #44 y #45; PR #67 y #72).
- **Plan:** apoyo en la documentación y en las revisiones de los pull requests.
- **Bloqueos:** por confirmar.

#### I3 · @Yuliniclee, Desarrolladora de aplicación

- **Avance:** terminó el informe final del caso con página imprimible (T3.6, #18; PR #73).
- **Plan:** cierre de la documentación de arquitectura y API (T3.7, #19) y manual de usuario del módulo de consulta (T3.8, #20).
- **Bloqueos:** por confirmar.

#### I4 · Enner, DevOps y QA

- **Avance:** completó las pruebas de la API y el despliegue en Heroku (T4.6 y T4.7, #26 y #27; PR #74, #75 y #79) y simplificó el recorrido de la consulta (PR #76).
- **Plan:** documentación de la arquitectura y la API (PR #78) y prueba de humo final sobre la URL pública (TC.6, #32).
- **Bloqueos:** por confirmar.

### Acuerdos

- Cerrar M4 (integración, administración y despliegue) en la fecha prevista.
- Capturar el kanban al cierre del día.
- Continuar con M5 (documentación y entrega), que vence el 12/12, con la sesión de transferencia de conocimiento a las 16:00 y la entrega de las secciones de documentación a I1 antes de las 12:00.

### Captura de la reunión

![Reunión del 11-12-26](reuniones/reunion_11-12.png)

---

## 12-12-26

**Horario:** 10:30-11:00 · **Asistencia:** los 4 integrantes · **Milestone:** M5 - Documentación y entrega

### Descripción

Reunión de cierre del proyecto. Se revisaron los issues de M5: capturas del kanban (#7), manual de usuario (#8, #20 y #29), documentación técnica (#9 y #28), informe de participación (#10), presentación (#11), seguimiento y versión final (#12), registro de reuniones (#30), sesión de transferencia (#31) y prueba de humo (#32). También se revisaron el rediseño de la consulta como archivo de investigación clínica (#87) y la integración de `develop` en `main` (PR #90).

### Participación por integrante

#### I1 · David Barrios, Product Owner

- **Avance:** completó el manual de usuario con el módulo administrativo (#8), la documentación técnica (#9), el informe de participación (#10), la presentación (#11), las capturas del kanban (#7), el registro de reuniones (#30) y el seguimiento de la entrega (#12). Integró las mejoras de la administración (PR #86) y revisó los PR #85, #88 y #89.
- **Plan:** sesión de transferencia de conocimiento y ensayo (#31), etiqueta `v1.0` y entrega en UEDI.
- **Bloqueos:** ninguno.

#### I2 · Álvaro, Ingeniero de conocimiento

- **Avance:** apoyó la documentación y las revisiones; aprobó el PR #85 de la prueba de humo.
- **Plan:** sesión de transferencia de conocimiento (#31) y entrega en UEDI.
- **Bloqueos:** ninguno.

#### I3 · @Yuliniclee, Desarrolladora de aplicación

- **Avance:** completó la sección del módulo de consulta del manual de usuario (#20).
- **Plan:** sesión de transferencia de conocimiento (#31) y entrega en UEDI.
- **Bloqueos:** ninguno.

#### I4 · Enner, DevOps y QA

- **Avance:** rediseñó la consulta como archivo de investigación clínica con tablero de pistas (#87; PR #88 y #89), documentó la prueba de humo (PR #85) y completó la prueba de humo final sobre la URL pública (#32).
- **Plan:** integración de `develop` en `main` (PR #90), comprobación del despliegue y entrega en UEDI.
- **Bloqueos:** ninguno.

### Acuerdos

- Cerrar M5 (documentación y entrega) el 12/12.
- Integrar el PR #90 y comprobar la versión publicada antes de la entrega.
- Los opcionales que no se completaron (#33, #34 y #35) quedan fuera de la entrega obligatoria.
- Cada integrante entrega el proyecto de forma individual en UEDI.

### Captura de la reunión

![Reunión del 12-12-26](reuniones/reunion_12-12.png)