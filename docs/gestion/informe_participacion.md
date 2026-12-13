# Informe de distribución del trabajo grupal y porcentaje de participación

**Universidad de San Carlos de Guatemala · Facultad de Ingeniería · Ingeniería en Ciencias y Sistemas**
**Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones de Diciembre 2026**

| Dato | Detalle |
| :--- | :--- |
| Proyecto | Proyecto 1 · Logic Detective: Diagnóstico y Farmacia |
| Grupo | 7 |
| Repositorio | `IA1-Proyecto1_GRUPO7_VACDIC2026` |
| Tutor | @JorgeBa3 |
| Elaborado por | David Barrios, Product Owner (capitán) |
| Issue asociado | [#10](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/10) (T1.10) |

> **Estado del documento.** Este informe recoge el trabajo del equipo hasta el cierre del milestone M5, el 12 de diciembre de 2026.

---

## 1. Propósito

Este informe cumple con el entregable «Informe de distribución del trabajo grupal» del enunciado del proyecto. Presenta a los integrantes del Grupo 7, sus roles y el porcentaje de participación de cada uno. La suma de los porcentajes es igual al 100 %. El informe se respalda con evidencia verificable del repositorio: issues, pull requests, revisiones, commits y registro de reuniones.

## 2. Integrantes y roles

| Código | Integrante | Usuario de GitHub | Rol |
| :----: | :--------- | :---------------- | :-- |
| I1 | David Barrios | @DavidBarrios45 | Product Owner (capitán) |
| I2 | Álvaro Ceballos | @AlvaroCeballos | Ingeniero de conocimiento |
| I3 | Yulianne Nicole López Elias | @Yuliniclee | Desarrolladora de aplicación |
| I4 | Enner Mendizabal | @ennero | DevOps y calidad (QA) |

Como indica el enunciado, todos los integrantes programan, revisan los pull requests de sus compañeros y deben poder explicar cualquier parte del sistema. El rol define la responsabilidad principal de cada persona, pero no limita su aporte.

### Resumen del aporte de cada rol

- **I1 · David Barrios, Product Owner (capitán).** Definió la visión del producto y el usuario al que se dirige, redactó y priorizó el backlog, propuso los milestones y dio seguimiento al tablero kanban. Elaboró las convenciones del equipo, el catálogo de medicamentos, el diagrama de flujo y el módulo administrativo. También coordinó la entrega y la documentación general: manual de usuario, documentación técnica, este informe y la presentación del producto.
- **I2 · Álvaro Ceballos, Ingeniero de conocimiento.** Investigó las fuentes médicas y modeló en Prolog las enfermedades, los casos clínicos de fiebre y malestar digestivo, y las reglas de diagnóstico, contradicciones, tratamiento y explicación. Documentó la base de conocimiento y corrigió las reglas según los resultados de las pruebas.
- **I3 · Yulianne Nicole López Elias, Desarrolladora de aplicación.** Construyó la aplicación web en Flask y su integración con Prolog mediante PySwip. Desarrolló la pantalla de inicio, el módulo de consulta (investigación y análisis), la bitácora con persistencia en PostgreSQL y el informe final del caso.
- **I4 · Enner Mendizabal, DevOps y QA.** Configuró Docker, Docker Compose, el flujo de GitHub Actions y la preparación del despliegue. Modeló el caso respiratorio, mantuvo las pruebas automatizadas y redactó la guía de instalación, operación y solución de problemas.

## 3. Criterio de distribución

El equipo trabajó con un reparto equitativo de las actividades, definido en [`reparto.md`](reparto.md). Cada integrante recibió tareas de su rol en los cinco milestones, más tareas comunes de revisión, pruebas y documentación. Por ello, la participación se reconoce de forma igualitaria entre los cuatro integrantes.

## 4. Porcentaje de participación

| Código | Integrante | Rol | Participación |
| :----: | :--------- | :-- | :-----------: |
| I1 | David Barrios | Product Owner (capitán) | **25 %** |
| I2 | Álvaro Ceballos | Ingeniero de conocimiento | **25 %** |
| I3 | Yulianne Nicole López Elias | Desarrolladora de aplicación | **25 %** |
| I4 | Enner Mendizabal | DevOps y calidad (QA) | **25 %** |
| | **Total** | | **100 %** |

## 5. Actividades realizadas por integrante

Estado al 12 de diciembre de 2026.

### 5.1 I1 · David Barrios, Product Owner

Como Product Owner y capitán del grupo, definió la visión del producto y el usuario al que se dirige, organizó el backlog, los milestones y el tablero kanban, y estableció las convenciones de trabajo del equipo. También desarrolló el catálogo de medicamentos, el diagrama de flujo y el módulo administrativo, y coordinó la documentación general y la entrega final.

| Issue | Actividad | Estado |
| :---: | :-------- | :----: |
| [#1](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/1) | Creación del repositorio, invitación del equipo y tutor, configuración de etiquetas | Cerrado |
| [#2](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/2) | Milestones, tablero kanban y backlog completo | Cerrado |
| [#3](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/3) | Convenciones, plantilla de PR y README inicial | Cerrado |
| [#4](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/4) | Catálogo de 26 medicamentos con sus fuentes | Cerrado |
| [#5](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/5) | Diagrama de flujo del sistema | Cerrado |
| [#6](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/6) | Módulo administrativo: endpoints `/api/admin/*` y pantallas `/admin/*` | Cerrado |
| [#7](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/7) | Capturas del tablero kanban al cierre de cada milestone | Cerrado |
| [#8](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/8) | Manual de usuario: inicio, módulo administrativo y consolidación | Cerrado |
| [#9](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/9) | Documentación técnica: introducción, roles, kanban, fuentes y consolidación | Cerrado |
| [#10](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/10) | Informe de distribución del trabajo y porcentaje de participación | Cerrado |
| [#11](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/11) | Presentación del producto con guion de demostración | Cerrado |
| [#12](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/12) | Seguimiento diario, verificación final y versión `v1.0` | Cerrado |
| [#30](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/30) | Reuniones diarias y su registro | Cerrado |
| [#31](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/31) | Sesión de transferencia de conocimiento y ensayo | Cerrado |
| [#33](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/33) | Niveles de dificultad y sistema de puntuación (opcional) | No incluido |

#### Descripción de los issues

- **#1 · Repositorio.** Se creó el repositorio del Grupo 7, se invitó al equipo y al tutor y se configuraron las etiquetas (`prolog`, `python`, `devops`, `docs`, `bug`) para clasificar el trabajo.
- **#2 · Milestones, kanban y backlog.** Se definieron los cinco milestones (M1 a M5) con su objetivo y fecha límite, se creó el tablero en GitHub Projects con las columnas exigidas y se registró todo el backlog como issues con historia de usuario y criterios de aceptación.
- **#3 · Convenciones y README.** Se publicaron las convenciones del equipo (flujo de ramas, formato de commits, contratos de la API y de Prolog), la plantilla de pull request y el README inicial con la visión del producto, el usuario objetivo y el aviso académico. Se integraron junto con `reparto.md` y `reuniones.md`.
- **#4 · Catálogo de medicamentos.** Se modelaron en `medicamentos.pl` 26 medicamentos, con principio activo, indicaciones, contraindicaciones, interacciones y dosis de referencia, y al menos uno indicado para cada una de las 12 enfermedades. Las fuentes y los descartes obligatorios se documentaron en `fuentes_medicamentos.md`.
- **#5 · Diagrama de flujo.** Se elaboró el diagrama del recorrido del sistema: inicio, selección del caso, investigación, análisis, diagnóstico, tratamiento e informe final, además del módulo administrativo. Indica qué pasos solo leen hechos y cuáles ejecutan inferencia en Prolog. Se entregó como imagen.
- **#6 · Módulo administrativo.** Se implementó un módulo con inicio de sesión para crear, editar y eliminar casos clínicos, medicamentos y enfermedades sin modificar los archivos `.pl`. Los cambios se aplican en Prolog, se guardan en PostgreSQL y se restauran al arrancar, de modo que el motor razona con ellos de inmediato. Incluye cookie de sesión, límite de intentos fallidos y validaciones de cada formulario.
- **#7 · Capturas del kanban.** Registró el estado del tablero y de los milestones al cierre de cada etapa en [`kanban.md`](kanban.md).
- **#8 · Manual de usuario.** Consolidó el [manual](../usuario/manual/README.md) y documentó el módulo administrativo completo con capturas: acceso, panel de control, casos, registros clínicos, enfermedades, medicamentos y base de conocimiento.
- **#9 · Documentación técnica.** Consolidó la introducción, los roles, la evolución del kanban y las fuentes médicas.
- **#10 · Informe de participación.** Elaboró este documento.
- **#11 · Presentación.** Preparó la presentación del producto y el guion de la demostración.
- **#12 y #30 · Seguimiento y reuniones.** Dio seguimiento diario al equipo, verificó los entregables y llevó el [registro de las reuniones](reuniones.md) del 8 al 12 de diciembre.
- **#31 · Transferencia de conocimiento.** Coordinó la sesión en la que cada integrante explica su parte y el ensayo de la presentación.

Además, priorizó el backlog, mejoró la administración con avisos flotantes, pantallas de registros clínicos y selectores (PR #86) y revisó los pull requests del equipo.

### 5.2 I2 · Álvaro Ceballos, Ingeniero de conocimiento

Como ingeniero de conocimiento, investigó las fuentes médicas y tradujo ese conocimiento a hechos y reglas de Prolog. Modeló las enfermedades, dos de los tres casos clínicos y el motor de inferencia que diagnostica, detecta contradicciones y recomienda un tratamiento seguro, y documentó la base de conocimiento.

| Issue | Actividad | Estado |
| :---: | :-------- | :----: |
| [#37](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/37) | Contrato ejecutable de Prolog (`main.pl` y reglas) | Cerrado |
| [#38](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/38) | Investigación de fuentes médicas de las 12 enfermedades | Cerrado |
| [#39](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/39) | Conocimiento médico general en `enfermedades.pl` | Cerrado |
| [#40](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/40) | Caso clínico 1: fiebre y dolor de cuerpo | Cerrado |
| [#41](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/41) | Caso clínico 2: malestar digestivo | Cerrado |
| [#42](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/42) | Reglas de diagnóstico y línea temporal | Cerrado |
| [#43](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/43) | Reglas de contradicciones, alarma, tratamiento, explicación y pistas | Cerrado |
| [#44](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/44) | Documentación de la base de conocimiento | Cerrado |
| [#45](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/45) | Corrección de reglas según las pruebas | Cerrado |
| #34 | Cálculo de dosis según peso y edad (opcional) | No incluido |

#### Descripción de los issues

- **#37 · Contrato ejecutable de Prolog.** Se creó el punto de carga único `main.pl`, los hechos semilla y los 22 predicados inferidos del contrato con datos fijos. Esto permitió que la aplicación y las pruebas avanzaran en paralelo mientras se implementaban las reglas reales.
- **#38 · Fuentes médicas.** Se investigaron los síntomas cardinales, criterios mínimos, exclusiones, evolución, complicaciones y signos de alarma de las 12 enfermedades, respaldados con 24 fuentes oficiales verificadas (OPS/OMS, CDC, IDSA, ARIA y MedlinePlus). Se publicó además el diccionario oficial de átomos de la base de conocimiento.
- **#39 · Conocimiento médico general.** En `enfermedades.pl` se modelaron las 12 enfermedades con sus síntomas cardinales, evidencias, criterios mínimos, factores de riesgo, evolución, exclusiones y complicaciones. Se agregaron 14 signos de alarma, el catálogo de 20 reglas de inferencia y los textos legibles de cada átomo.
- **#40 · Caso 1, fiebre y dolor de cuerpo.** Se modeló un paciente adolescente con datos completos, 4 enfermedades candidatas, 15 evidencias (incluidas 3 pruebas diagnósticas), 5 antecedentes y 6 declaraciones, algunas contradictorias. Se documentaron los resultados esperados para las pruebas.
- **#41 · Caso 2, malestar digestivo.** Se modeló una paciente gestante, con 4 candidatas, 15 evidencias (con el signo de alarma de sangre en las heces y 2 pruebas), 10 días de evolución, 5 antecedentes y 6 declaraciones con contradicciones. Se documentaron los resultados esperados.
- **#42 · Reglas de diagnóstico.** Se reemplazaron los datos fijos por las reglas reales de compatibilidad por síntomas, antecedentes y evolución, criterios mínimos, descartes y probabilidad, además de la línea temporal ordenada. Usan listas, recursividad, unificación, negación por fallo y cortes.
- **#43 · Contradicciones, alarma, tratamiento y explicación.** Se implementaron las reglas que detectan declaraciones contradictorias, los signos de alarma, el tratamiento seguro con descartes por alergia, embarazo, edad e interacción y sus alternativas, las pistas y la explicación lógica dinámica. Cada caso activa 16 reglas identificables.
- **#44 · Documentación de la base de conocimiento.** Se documentó la arquitectura, cada hecho y regla, los 10 conceptos de Prolog exigidos con su ubicación en el código, la matriz de reglas activadas por caso y consultas de demostración.
- **#45 · Corrección de reglas.** A partir de las pruebas de QA se ajustó el criterio mínimo de la gastroenteritis viral para que el caso digestivo devuelva las candidatas esperadas, y se reforzó la deduplicación del tratamiento ante hechos dinámicos. Con ello pasó el 100 % de las pruebas de la base de conocimiento.

Modeló la base de conocimiento: hechos, reglas de inferencia y su documentación.

### 5.3 I3 · Yulianne Nicole López Elias, Desarrolladora de aplicación

Como desarrolladora de aplicación, construyó la interfaz web y la API en Flask, y su comunicación con el motor de Prolog mediante PySwip. Desarrolló la experiencia del usuario que investiga el caso: la pantalla de inicio, la consulta, la bitácora de acciones y el informe final.

| Issue | Actividad | Estado |
| :---: | :-------- | :----: |
| [#13](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/13) | Esqueleto Flask, servicio PySwip y `/health` | Cerrado |
| [#14](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/14) | Pantalla de inicio | Cerrado |
| [#15](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/15) | Módulo de consulta: investigación progresiva | Cerrado |
| [#16](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/16) | Módulo de consulta: análisis e inferencia | Cerrado |
| [#17](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/17) | Bitácora de consulta y persistencia en PostgreSQL | Cerrado |
| [#18](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/18) | Informe final del caso con página imprimible | Cerrado |
| [#19](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/19) | Documentación técnica: arquitectura y API | Cerrado |
| [#20](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/20) | Sección de consulta del manual de usuario | Cerrado |
| #35 | Exportar informe en PDF e historial (opcional) | Cerrado |

#### Descripción de los issues

- **#13 · Esqueleto de la aplicación.** Se creó la aplicación Flask con una fábrica `create_app`, el servicio único de conexión a Prolog con PySwip, el endpoint `/health`, la plantilla base con el aviso académico y `requirements.txt`.
- **#14 · Pantalla de inicio.** Muestra los tres casos disponibles con su dificultad, leídos desde Prolog, permite iniciar una consulta y presenta el estado de las consultas iniciadas y completadas, el acceso al módulo administrativo y el aviso académico. Agregó los endpoints para listar casos y crear y listar consultas.
- **#15 · Módulo de consulta: investigación.** El usuario descubre el caso de forma progresiva: datos del paciente, enfermedades candidatas, interrogatorio al paciente y familiares, antecedentes, examen de síntomas y signos, solicitud de pruebas y línea temporal. Python solo consulta los hechos de Prolog y presenta la información.
- **#16 · Módulo de consulta: análisis.** Consume los predicados inferidos para mostrar probabilidades, criterios mínimos, exclusiones, contradicciones, pistas, tratamiento seguro y explicación lógica. Permite emitir el diagnóstico final y compararlo con el del sistema. Incluyó el refinamiento visual de la interfaz y la página «Mis consultas».
- **#17 · Bitácora y persistencia.** Cada acción del usuario (interrogar, examinar, pedir pruebas, analizar, diagnosticar) queda registrada con su hora y detalle y puede consultarse en la interfaz. Se agregó la persistencia en PostgreSQL para que las consultas y la bitácora sobrevivan al reinicio del contenedor.
- **#18 · Informe final del caso.** Es una página imprimible, con estilo de receta médica, que reúne el diagnóstico del usuario y el del sistema, las probabilidades, el tratamiento recomendado, los medicamentos descartados y la explicación lógica con las reglas activadas. Incluye el botón para imprimir o guardar en PDF.
- **#19 · Documentación de arquitectura y API.** Se documentó la arquitectura del sistema con un diagrama, la descripción de sus componentes (base de conocimiento en Prolog, aplicación Flask, persistencia y pruebas), la regla central de que Prolog razona y Python solo presenta, y los endpoints de la interfaz pública y del panel administrativo. El documento está en [`docs/tecnica/arquitectura.md`](../tecnica/arquitectura.md).
- **#35 · Informe en PDF e historial (opcional).** El informe final se puede imprimir o guardar en PDF y la página «Mis consultas» conserva el historial de casos resueltos.
- **#20 · Manual del módulo de consulta.** Documentó el recorrido de una consulta: abrir el caso, investigar, analizar, emitir el diagnóstico, consultar el informe y retomar la consulta.

Construyó la interfaz y la API del módulo de consulta y su integración con Prolog.

### 5.4 I4 · Enner Mendizabal, DevOps y QA

Como responsable de DevOps y calidad, preparó el entorno de contenedores, la integración continua y el despliegue, y mantuvo las pruebas automatizadas que validan cada cambio. Modeló además el tercer caso clínico y redactó la guía de instalación, operación y solución de problemas.

| Issue | Actividad | Estado |
| :---: | :-------- | :----: |
| [#21](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/21) | `Dockerfile` y `docker-compose.yml` funcionales | Cerrado |
| [#22](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/22) | Flujo de GitHub Actions con pruebas en cada PR | Cerrado |
| [#23](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/23) | Protección de la rama `main` | Cerrado |
| [#24](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/24) | Caso clínico 3: problema respiratorio | Cerrado |
| [#25](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/25) | Pruebas automatizadas de la base de conocimiento | Cerrado |
| [#28](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/28) | Documentación técnica: instalación, despliegue, CI/CD y pruebas | Cerrado |
| [#29](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/29) | Manual de usuario: resolución de problemas comunes | Cerrado |
| [#36](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/36) | Selección aleatoria del caso (opcional) | Cerrado |
| [#47](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/47) | Asignación automática de los PR a su autor | Cerrado |
| [#26](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/26) | Pruebas automatizadas de la API | Cerrado |
| [#27](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/27) | Despliegue Docker en Heroku y CD | Cerrado |
| [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32) | Prueba de humo final sobre la URL pública | Cerrado |
| [#87](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/87) | Consulta como archivo de investigación clínica | Cerrado |

#### Descripción de los issues

- **#21 · Docker y Compose.** Se definió una imagen con Python 3.11 y SWI-Prolog 9 que arranca con Gunicorn. Compose levanta la aplicación en el puerto 5000 junto con PostgreSQL 18 y un volumen para los datos.
- **#22 · Flujo de GitHub Actions.** El CI valida Compose y la imagen base, construye la aplicación, ejecuta las pruebas de Python y de Prolog en cada pull request y comprueba que la persistencia sobreviva al recrear el servicio web.
- **#23 · Protección de ramas.** Configuración de las reglas de protección de la rama principal para exigir pull request, aprobación de otro integrante y CI exitoso antes de integrar.
- **#24 · Caso 3, problema respiratorio.** Se modeló un caso con 4 diagnósticos candidatos, 12 evidencias, 5 antecedentes y 6 declaraciones. Incluye un paciente con una alergia y una medicación actual que limitan los medicamentos posibles, además de una prueba, la cronología y contradicciones. Se documentó su matriz de QA.
- **#25 · Pruebas de la base de conocimiento.** Se integraron 21 pruebas de inferencia sobre los tres casos y las 16 inferencias, junto con las pruebas del contrato y del caso respiratorio. Se ejecutan en el CI.
- **#26 · Pruebas automatizadas de la API.** Se completó la cobertura de las pruebas de los endpoints de consulta y de administración, incluida la seguridad del acceso administrativo. Se ejecutan en el CI junto con las pruebas de Prolog, y se agregó una comprobación de la persistencia de las ediciones administrativas.
- **#27 · Despliegue en Heroku y CD.** Se preparó el despliegue del contenedor Docker en Heroku (stack de contenedores) con Heroku Postgres. El flujo de CI empaqueta la imagen probada, la publica al integrar en `main` y verifica que la aplicación y la base de datos respondan en producción. La URL pública está en el README.
- **#28 · Documentación técnica de operación.** Se redactó la guía de instalación, operación y QA: ejecución local, pruebas, CI/CD, despliegue y la prueba de humo de entrega. También se reorganizó el README y la documentación.
- **#29 · Resolución de problemas comunes.** Se agregó la guía de solución de problemas del manual de usuario.
- **#36 · Caso aleatorio (opcional).** Se agregó el botón «Caso aleatorio» junto al catálogo. Usa la misma API que las tarjetas y retoma la consulta existente si el caso ya se había abierto.
- **#47 · Asignación automática de PR.** Se creó un flujo que asigna cada pull request nuevo a su autor por defecto, para mantener el tablero ordenado.
- **#32 · Prueba de humo.** Verificó el recorrido completo sobre la URL pública y dejó la evidencia en [`entrega-m5.md`](../tecnica/entrega-m5.md).
- **#87 · Archivo de investigación clínica.** Rediseñó la consulta con cartas ilustradas y un tablero de pistas, organizó la administración lateral y agregó la galería de portadas (PR #88 y #89).

Configuró la infraestructura de contenedores y el CI, y mantuvo las pruebas automatizadas.

## 6. Evidencias

| Evidencia | Ubicación |
| :-------- | :-------- |
| Issues, responsables y milestones | [Issues del repositorio](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues?q=is%3Aissue) |
| Pull requests y sus revisiones | [Pull requests del repositorio](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pulls?q=is%3Apr) |
| Commits por autor | [Historial de `develop`](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/commits/develop) y [contribuidores](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/graphs/contributors) |
| Reuniones diarias con la participación de cada integrante | [`reuniones.md`](reuniones.md) |
| Evolución del tablero por milestone | [`kanban.md`](kanban.md) y [capturas](kanban/) |
| Reparto inicial de tareas y calendario | [`reparto.md`](reparto.md) |

### Resumen de evidencias por integrante al redactar el informe (41 PR)

| Integrante | Issues cerrados | Pull requests integrados (autor) | Pull requests de otros aprobados |
| :--------- | :-------------: | :------------------------------: | :------------------------------: |
| I1 · David Barrios | 14 | 10 | 15 |
| I2 · Álvaro Ceballos | 9 | 9 | 6 |
| I3 · Yulianne López | 9 | 7 | 4 |
| I4 · Enner Mendizabal | 13 | 15 | 17 |

- **I1 · David Barrios.** Autoría: [#49](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/49), [#52](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/52), [#56](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/56), [#62](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/62), [#63](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/63), [#71](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/71), [#77](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/77), [#84](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/84), [#86](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/86), [#91](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/91). Aprobaciones: [#46](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/46), [#48](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/48), [#50](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/50), [#51](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/51), [#54](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/54), [#57](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/57), [#60](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/60), [#64](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/64), [#75](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/75), [#78](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/78), [#79](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/79), [#82](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/82), [#85](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/85), [#88](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/88), [#89](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/89).
- **I2 · Álvaro Ceballos.** Autoría: [#53](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/53), [#55](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/55), [#58](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/58), [#59](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/59), [#61](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/61), [#65](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/65), [#66](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/66), [#67](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/67), [#72](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/72). Aprobaciones: [#56](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/56), [#63](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/63), [#69](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/69), [#70](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/70), [#85](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/85), [#91](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/91).
- **I3 · Yulianne López.** Autoría: [#54](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/54), [#57](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/57), [#60](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/60), [#64](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/64), [#68](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/68), [#73](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/73), [#92](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/92). Aprobaciones: [#72](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/72), [#74](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/74), [#75](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/75), [#76](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/76).
- **I4 · Enner Mendizabal.** Autoría: [#46](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/46), [#48](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/48), [#50](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/50), [#51](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/51), [#69](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/69), [#70](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/70), [#74](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/74), [#75](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/75), [#76](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/76), [#78](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/78), [#79](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/79), [#82](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/82), [#85](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/85), [#88](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/88), [#89](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/89). Aprobaciones: [#49](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/49), [#52](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/52), [#53](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/53), [#55](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/55), [#58](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/58), [#59](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/59), [#61](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/61), [#62](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/62), [#65](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/65), [#66](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/66), [#67](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/67), [#68](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/68), [#71](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/71), [#73](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/73), [#77](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/77), [#84](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/84), [#86](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/86).

Datos de pull requests tomados de GitHub el 12 de diciembre de 2026.

### Actualización de QA al corte de v1.0

El [historial de PR integrados](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pulls?q=is%3Apr+is%3Amerged+merged%3A%3C%3D2026-12-13T04%3A45%3A00Z) incluye 47 PR hasta el [merge de entrega](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/90). Se cuenta una aprobación por revisor y PR ajeno antes de integrar. Un PR puede tener varios revisores. Este corte complementa el registro anterior y mantiene los porcentajes acordados.

| Cuenta | PR integrados como autor | PR ajenos aprobados |
| --- | ---: | ---: |
| DavidBarrios45 | 11 | 20 |
| AlvaroCeballos | 9 | 6 |
| Yuliniclee | 7 | 4 |
| ennero | 20 | 19 |
| Total | 47 | 49 |

## 7. Observaciones finales

- El equipo cerró los milestones M1 a M5 dentro del periodo de elaboración, del 8 al 12 de diciembre de 2026.
- El trabajo se integró mediante pull requests con revisión y con el flujo de GitHub Actions.
- El despliegue se realizó en Heroku con contenedores Docker y Heroku Postgres.
- De los opcionales se completaron la selección aleatoria del caso (#36) y la exportación del informe en PDF con historial (#35). El sistema de puntuación (#33) y el cálculo de dosis (#34) no forman parte de la entrega; los niveles de dificultad sí se muestran en el inicio.
- La cantidad de commits no refleja por sí sola el aporte de cada integrante; el porcentaje considera también issues, pull requests, revisiones, documentación y reuniones.

## 8. Declaración del capitán

Como Product Owner y capitán del Grupo 7, declaro que la distribución de actividades y los porcentajes de este informe corresponden al trabajo realizado por los cuatro integrantes y que pueden verificarse en las evidencias de la sección 6.

**David Barrios** · Product Owner (capitán), Grupo 7 · 12 de diciembre de 2026
