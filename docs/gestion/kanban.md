# Evolución del tablero kanban por milestone (T1.7)

**Proyecto:** Logic Detective: Diagnóstico y Farmacia · **Grupo 7** · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026

Este documento registra el avance del trabajo en GitHub Projects al cierre de cada milestone, con el estado del tablero, los issues completados y las capturas que lo respaldan.

**Tablero:** [Logic Detective - Kanban](https://github.com/users/ennero/projects/3)

## Organización del tablero

| Columna     | Significado                                               |
| :---------- | :-------------------------------------------------------- |
| Backlog     | Trabajo registrado que aún no se ha programado            |
| Por hacer   | Trabajo programado que no ha iniciado                     |
| En progreso | Trabajo que se está realizando                            |
| En revisión | Trabajo con pull request abierto, en espera de aprobación |
| Hecho       | Trabajo terminado e integrado                             |

## Milestones

| Milestone                                                                                      | Fecha límite | Estado  | Captura del tablero |
| :--------------------------------------------------------------------------------------------- | :----------: | :------ | :------------------ |
| [M1 - Planificación y cimientos](#m1---planificación-y-cimientos)                              |   08-12-26   | Cerrado | 08-12-26 22:16      |
| [M2 - Base de conocimiento](#m2---base-de-conocimiento)                                        |   09-12-26   | Cerrado | 09-12-26 22:08      |
| [M3 - Motor de inferencia](#m3---motor-de-inferencia)                                          |   10-12-26   | Cerrado | 10-12-26 21:55      |
| [M4 - Integración, administración y despliegue](#m4---integración-administración-y-despliegue) |   11-12-26   | Cerrado | 11-12-26 21:28      |
| [M5 - Documentación y entrega](#m5---documentación-y-entrega)                                  |   12-12-26   | Cerrado | 12-12-26            |

## Evolución general

Cantidad de tarjetas por columna al momento de cada captura. El tablero incluye issues y pull requests, por lo que el total crece conforme se integran cambios.

| Cierre        | Backlog | Por hacer | En progreso | En revisión | Hecho | Total |
| :------------ | :-----: | :-------: | :---------: | :---------: | :---: | :---: |
| M1 (08-12-26) |   13    |    18     |      3      |      0      |  14   |  48   |
| M2 (09-12-26) |   13    |    13     |      2      |      0      |  26   |  54   |
| M3 (10-12-26) |    7    |     8     |      4      |      0      |  41   |  60   |
| M4 (11-12-26) |    2    |     4     |      7      |      0      |  52   |  65   |
| M5 (12-12-26) |    0    |     0     |      6      |      0      |  65   |  71   |

---

## M1 - Planificación y cimientos

**Fecha límite:** 08-12-26 · **Estado:** cerrado · **Avance:** 100 % (13 elementos: 10 issues y 3 pull requests)

### Descripción

Preparación de la base del proyecto: repositorio, backlog, milestones, tablero, convenciones, contrato ejecutable de Prolog, investigación de fuentes médicas, esqueleto de la aplicación, Docker, integración continua y protección de la rama principal.

### Issues completados

| Issue | Tarea                                       | Responsable   |
| :---: | :------------------------------------------ | :------------ |
|  #1   | T1.1 Repositorio, integrantes y etiquetas   | David Barrios |
|  #2   | T1.2 Milestones, tablero kanban y backlog   | David Barrios |
|  #3   | T1.3 Convenciones, plantilla de PR y README | David Barrios |
|  #13  | T3.1 Esqueleto Flask y servicio PySwip      | @Yuliniclee   |
|  #21  | T4.1 Dockerfile y Docker Compose            | Enner         |
|  #22  | T4.2 Flujo de GitHub Actions                | Enner         |
|  #23  | T4.3 Protección de la rama principal        | Enner         |
|  #37  | T2.1 Contrato ejecutable de Prolog          | Álvaro        |
|  #38  | T2.2 Fuentes médicas de las 12 enfermedades | Álvaro        |
|  #47  | Asignación automática de los PR a su autor  | Enner         |

### Estado del tablero

Al cierre había 14 tarjetas en **Hecho** y 3 en **En progreso**: el diagrama de flujo (#5), las capturas del kanban (#7) y el registro de reuniones (#30).

![Tablero al cierre de M1](kanban/M1_08-12.png)

### Milestone antes del cierre

![Issues de M1 completados](kanban/M1_08-12_open.png)

### Milestone cerrado

![Milestone M1 cerrado](kanban/M1_08-12_closed.png)

### Milestones restantes

![Milestones abiertos al cierre de M1](kanban/M1_08-12_milestones.png)

---

## M2 - Base de conocimiento

**Fecha límite:** 09-12-26 · **Estado:** cerrado · **Avance:** 100 % (14 elementos: 8 issues y 6 pull requests)

### Descripción

Construcción de la base de conocimiento: conocimiento médico de las enfermedades, los tres casos clínicos y el catálogo de medicamentos. Incluye la pantalla de inicio, la investigación progresiva del caso y la primera versión del diagrama de flujo.

### Issues completados

| Issue | Tarea                                         | Responsable   |
| :---: | :-------------------------------------------- | :------------ |
|  #4   | T1.4 Catálogo de medicamentos                 | David Barrios |
|  #5   | T1.5 Diagrama de flujo del sistema            | David Barrios |
|  #14  | T3.2 Pantalla de inicio                       | @Yuliniclee   |
|  #15  | T3.3 Módulo de consulta: investigación        | @Yuliniclee   |
|  #24  | T4.4 Caso clínico 3: problema respiratorio    | Enner         |
|  #39  | T2.3 Conocimiento médico general              | Álvaro        |
|  #40  | T2.4 Caso clínico 1: fiebre y dolor de cuerpo | Álvaro        |
|  #41  | T2.5 Caso clínico 2: malestar digestivo       | Álvaro        |

### Estado del tablero

Las tarjetas en **Hecho** pasaron de 14 a 26. En **En progreso** quedaron las tareas continuas: capturas del kanban (#7) y registro de reuniones (#30).

![Tablero al cierre de M2](kanban/M2_09-12.png)

### Milestone antes del cierre

![Issues de M2 completados](kanban/M2_09-12_open.png)

### Milestone cerrado

![Milestone M2 cerrado](kanban/M2_09-12_closed.png)

### Milestones restantes

![Milestones abiertos al cierre de M2](kanban/M2_09-12_milestones.png)

---

## M3 - Motor de inferencia

**Fecha límite:** 10-12-26 · **Estado:** cerrado · **Avance:** 100 % (10 elementos: 5 issues y 5 pull requests)

### Descripción

Implementación del razonamiento en Prolog (diagnóstico, contradicciones, alarmas, tratamiento, explicación y pistas), sus pruebas automatizadas y la conexión con las vistas de análisis y la bitácora de consulta.

### Issues completados

| Issue | Tarea                                                     | Responsable |
| :---: | :-------------------------------------------------------- | :---------- |
|  #16  | T3.4 Módulo de consulta: análisis                         | @Yuliniclee |
|  #17  | T3.5 Bitácora de consulta                                 | @Yuliniclee |
|  #25  | T4.5 Pruebas de la base de conocimiento                   | Enner       |
|  #42  | T2.6 Reglas de diagnóstico                                | Álvaro      |
|  #43  | T2.7 Reglas de contradicciones, tratamiento y explicación | Álvaro      |

El Product Owner no tenía issues propios en este milestone; su trabajo continuo (#7, #12 y #30) pertenece a M5.

### Estado del tablero

Las tarjetas en **Hecho** pasaron de 26 a 41. En **En progreso** estaban las capturas del kanban (#7), el seguimiento diario (#12), el registro de reuniones (#30) y la corrección de reglas (#45).

![Tablero al cierre de M3](kanban/M3_10-12.png)

### Milestone antes del cierre

![Issues de M3 completados](kanban/M3_10-12_open.png)

### Milestone cerrado

![Milestone M3 cerrado](kanban/M3_10-12_closed.png)

### Milestones restantes

![Milestones abiertos al cierre de M3](kanban/M3_10-12_milestones.png)

---

## M4 - Integración, administración y despliegue

**Fecha límite:** 11-12-26 · **Estado:** cerrado · **Avance:** 100 % (13 elementos: 7 issues y 6 pull requests)

### Descripción

Integración de la aplicación con la base de conocimiento y puesta en marcha del sistema: módulo administrativo, informe final del caso, corrección y documentación de las reglas de Prolog, documentación de la arquitectura y la API, pruebas automatizadas de la API y despliegue con Docker en Heroku.

### Issues completados

| Issue | Tarea                                          | Responsable   |
| :---: | :--------------------------------------------- | :------------ |
|  #6   | T1.6 Módulo administrativo                     | David Barrios |
|  #18  | T3.6 Informe final del caso                    | @Yuliniclee   |
|  #19  | T3.7 Documentación técnica: arquitectura y API | @Yuliniclee   |
|  #26  | T4.6 Pruebas automatizadas de la API           | Enner         |
|  #27  | T4.7 Despliegue Docker en Heroku y CD          | Enner         |
|  #44  | T2.8 Documentación de la base de conocimiento  | Álvaro        |
|  #45  | T2.9 Corrección de reglas según las pruebas    | Álvaro        |

### Estado del tablero

Las tarjetas en **Hecho** pasaron de 41 a 52. En **En progreso** quedaron siete tareas de M5: capturas del kanban (#7), manual de usuario (#8), documentación técnica (#9), informe de participación (#10), presentación (#11), seguimiento y entrega (#12) y registro de reuniones (#30). En **Por hacer** había cuatro (manual de consulta, prueba de humo y dos opcionales) y en **Backlog** dos (niveles de dificultad y sesión de transferencia). **En revisión** estaba vacía.

![Tablero al cierre de M4](kanban/M4_11-12.png)

### Milestone antes del cierre

![Issues de M4 completados](kanban/M4_11-12_open.png)

### Milestone cerrado

![Milestone M4 cerrado](kanban/M4_11-12_closed.png)

### Milestones restantes

![Milestones abiertos al cierre de M4](kanban/M4_11-12_milestones.png)

---

## M5 - Documentación y entrega

**Fecha límite:** 12-12-26 · **Estado:** cerrado · **Avance:** 100 % (14 issues y sus pull requests)

### Descripción

Cierre del proyecto: manual de usuario, documentación técnica, informe de participación, presentación del producto, sesión de transferencia de conocimiento, prueba de humo sobre la URL pública y entrega.

### Issues completados

| Issue | Tarea                                              | Responsable   |
| :---: | :------------------------------------------------- | :------------ |
|  #7   | T1.7 Capturas del kanban                           | David Barrios |
|  #8   | T1.8 Manual de usuario                             | David Barrios |
|  #9   | T1.9 Documentación técnica                         | David Barrios |
|  #10  | T1.10 Informe de participación                     | David Barrios |
|  #11  | T1.11 Presentación del producto                    | David Barrios |
|  #12  | T1.12 Seguimiento y versión v1.0                   | David Barrios |
|  #20  | T3.8 Manual del módulo de consulta                 | @Yuliniclee   |
|  #28  | T4.8 Documentación de instalación, CI/CD y pruebas | Enner         |
|  #29  | T4.9 Resolución de problemas comunes               | Enner         |
|  #30  | TC.1 Reuniones diarias                             | David Barrios |
|  #31  | TC.5 Transferencia de conocimiento y ensayo        | David Barrios |
|  #32  | TC.6 Prueba de humo final                          | Enner         |
|  #35  | TO.3 Informe en PDF e historial (opcional)         | @Yuliniclee   |
|  #36  | TO.4 Selección aleatoria del caso (opcional)       | Enner         |

### Estado del tablero

Las tarjetas en **Hecho** pasaron de 52 a 65. **Backlog**, **Por hacer** y **En revisión** quedaron vacías. La captura se tomó antes de integrar el pull request de cierre: en **En progreso** estaban las capturas del kanban (#7), la documentación técnica (#9), la presentación (#11), el seguimiento y entrega (#12), la sesión de transferencia (#31) y la prueba de humo (#32). Con esa integración pasaron a **Hecho** y el milestone se completó.

![Tablero al cierre de M5](kanban/M5_12-12.png)

### Milestone final

![Issues de M5 antes del cierre](kanban/M5_12-12_milestones.png)
