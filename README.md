# Logic Detective: Diagnóstico y Farmacia

`IA1-Proyecto1_GRUPO7_VACDIC2026`

**Proyecto 1 · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026 · USAC**

> ⚠️ **Aviso académico:** Sistema con fines exclusivamente académicos; no sustituye el criterio de un profesional de la salud y no debe usarse con pacientes reales.

[Aplicación en línea](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/) · [Manual de usuario](docs/usuario/manual/README.md) · [Solución de problemas](docs/usuario/solucion-de-problemas.md)

## Contenido

| Sección                                                       | Documento completo                                                                                                                |
| :------------------------------------------------------------ | :-------------------------------------------------------------------------------------------------------------------------------- |
| [Visión del producto](#visión-del-producto)                   | En esta página                                                                                                                    |
| [Sistemas expertos y MYCIN](#sistemas-expertos-y-mycin)       | En esta página                                                                                                                    |
| [Arquitectura](#arquitectura)                                 | [Arquitectura y API](docs/tecnica/arquitectura.md)                                                                                |
| [Flujo del sistema](#flujo-del-sistema)                       | [Diagrama de flujo](docs/tecnica/diagramas/flujo_sistema.png)                                                                     |
| [Base de conocimiento](#base-de-conocimiento)                 | [Hechos y reglas](docs/conocimiento/base_conocimiento.md)                                                                         |
| [Fuentes médicas](#fuentes-médicas)                           | [Enfermedades](docs/conocimiento/fuentes_enfermedades.md) y [medicamentos](docs/conocimiento/fuentes_medicamentos.md)             |
| [Manual de usuario](#manual-de-usuario)                       | [Manual con capturas](docs/usuario/manual/README.md)                                                                              |
| [Instalación, pruebas y despliegue](#instalación-y-ejecución) | [Operación y QA](docs/tecnica/operacion-y-qa.md)                                                                                  |
| Presentación del producto                                       | [Diapositivas](docs/presentacion/presentacion.pdf) y [guion](docs/presentacion/guion.md) |
| [Equipo y planificación](#equipo-y-planificación)             | [Kanban](docs/gestion/kanban.md), [reuniones](docs/gestion/reuniones.md) y [participación](docs/gestion/informe_participacion.md) |

## Visión del producto

Logic Detective es un **sistema experto** que pone al usuario en el papel de un médico investigador. A partir de un caso clínico, el usuario interroga al paciente y a sus familiares, revisa antecedentes, examina síntomas y signos y solicita pruebas. Un **motor de inferencia en Prolog** analiza toda esa evidencia para:

- identificar las enfermedades compatibles con los síntomas, los antecedentes y la evolución del caso;
- descartar diagnósticos con criterios de exclusión;
- detectar contradicciones entre lo que dice el paciente y la evidencia clínica;
- determinar el diagnóstico más probable;
- recomendar un tratamiento **seguro** para ese paciente (alergias, embarazo, edad, enfermedades crónicas e interacciones) o indicar que debe referirse a un médico;
- **justificar cada conclusión** con las reglas lógicas que se activaron.

## ¿Para quién es?

Estudiantes de medicina y farmacia, y docentes que practican **diagnóstico diferencial** y selección segura de medicamentos con casos simulados.

## Propuesta de valor

A diferencia de un caso resuelto en papel, el sistema obliga a investigar progresivamente, explica por qué descarta o recomienda cada opción y muestra en qué se equivocó el usuario al comparar su diagnóstico con el del sistema.

## Módulos

| Módulo                  | Qué permite                                                                                                                                                                                                                                                                                                                                                                     |
| :---------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Consulta**            | Elegir un caso (o uno aleatorio) e investigar de forma progresiva: datos del paciente, interrogatorio, antecedentes, examen, pruebas y línea temporal. Después analiza probabilidades, criterios, exclusiones, contradicciones y pistas, emite el diagnóstico y revisa el tratamiento, los medicamentos descartados y la explicación lógica. Cada acción queda en una bitácora. |
| **Informe final**       | Página imprimible, con estilo de receta, que compara el diagnóstico del usuario con el del sistema y detalla el tratamiento y las reglas activadas.                                                                                                                                                                                                                             |
| **Administración**      | Con inicio de sesión: crear, editar y eliminar casos, medicamentos y enfermedades, y ver la base de conocimiento. Los cambios se reflejan de inmediato en Prolog.                                                                                                                                                                                                               |
| **Motor de inferencia** | Base de conocimiento en Prolog con 12 enfermedades, 3 casos clínicos y 26 medicamentos. Toda la deducción ocurre aquí. Python solo consulta y presenta.                                                                                                                                                                                                                         |

## Sistemas expertos y MYCIN

Un sistema experto es un programa de inteligencia artificial simbólica que resuelve problemas de un dominio concreto usando conocimiento declarado de forma explícita. Tiene tres partes principales:

| Parte                  | Función                                                  | En Logic Detective                  |
| :--------------------- | :------------------------------------------------------- | :---------------------------------- |
| Base de conocimiento   | Hechos y reglas del dominio                              | `prolog/hechos/` y `prolog/reglas/` |
| Motor de inferencia    | Aplica las reglas a los hechos para obtener conclusiones | SWI-Prolog                          |
| Interfaz y explicación | Presenta las conclusiones y por qué se llegó a ellas     | Aplicación Flask y `explicacion/3`  |

A diferencia de un modelo entrenado con datos, cada conclusión puede rastrearse hasta las reglas y los hechos que la produjeron. Esa trazabilidad es importante cuando la decisión debe justificarse, como al descartar un medicamento.

### MYCIN

MYCIN es uno de los sistemas expertos médicos clásicos. Se desarrolló en la Universidad de Stanford durante la década de 1970, a partir del trabajo doctoral de Edward Shortliffe y con la participación de Bruce Buchanan, entre otros. Ayudaba a identificar las bacterias causantes de infecciones graves, como bacteriemia y meningitis, y recomendaba antibióticos ajustando la dosis al peso del paciente.

- Representaba el conocimiento con varios cientos de reglas del tipo _si condición, entonces conclusión_, escritas en Lisp.
- Razonaba principalmente con **encadenamiento hacia atrás**: partía de una hipótesis y buscaba la evidencia que la sostuviera.
- Manejaba la incertidumbre con **factores de certeza**.
- Podía explicar por qué hacía una pregunta y cómo había llegado a una conclusión.
- En evaluaciones controladas sus recomendaciones se compararon favorablemente con las de especialistas, pero no se llegó a usar en la atención rutinaria de pacientes.

Su motor, separado del conocimiento médico, dio origen a EMYCIN, una estructura reutilizable para construir otros sistemas expertos.

### Relación con Logic Detective

| Aspecto                 | MYCIN                                       | Logic Detective                                                       |
| :---------------------- | :------------------------------------------ | :-------------------------------------------------------------------- |
| Conocimiento            | Reglas de producción en Lisp                | Hechos y reglas de Prolog                                             |
| Inferencia              | Encadenamiento hacia atrás                  | Resolución de Prolog, que también parte del objetivo y retrocede      |
| Incertidumbre           | Factores de certeza                         | Puntaje ponderado de 0 a 100 y niveles alta, media, baja o descartada |
| Seguridad farmacológica | Selección de antibióticos según el paciente | Descarte por alergia, contraindicación, edad, embarazo e interacción  |
| Explicación             | Preguntas «por qué» y «cómo»                | Reglas activadas (`r01` a `r20`) por conclusión                       |

**Referencia:** Buchanan, B. G. y Shortliffe, E. H. (1984). _Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project_. Addison-Wesley.

## Arquitectura

**Toda la inferencia vive en Prolog. Python es API, integración e interfaz.**

PySwip permite consultar SWI-Prolog desde Python. La aplicación carga `prolog/main.pl`, envía consultas y convierte las respuestas a tipos simples para la interfaz. Toda la deducción ocurre en Prolog.

![Diagrama de arquitectura](docs/tecnica/diagramas/arquitectura.png)

| Componente                                                      | Tecnología                             |
| :-------------------------------------------------------------- | :------------------------------------- |
| Motor de inferencia y base de conocimiento                      | SWI-Prolog 9.x                         |
| API e interfaz web                                              | Python 3.11, Flask + Jinja2, PySwip    |
| Persistencia de consultas, bitácora y cambios del administrador | PostgreSQL                             |
| Contenedores                                                    | Docker y Docker Compose                |
| CI/CD                                                           | GitHub Actions                         |
| Despliegue                                                      | Heroku Cedar, Docker y Heroku Postgres |

➡️ [Componentes y endpoints de la API](docs/tecnica/arquitectura.md) · [Convenciones y contratos](docs/tecnica/convenciones.md)

## Flujo del sistema

El usuario elige un caso, investiga, analiza, emite su diagnóstico y revisa el tratamiento y el informe. El administrador edita los hechos que usa el motor.

![Diagrama de flujo del sistema](docs/tecnica/diagramas/flujo_sistema.png)

Los cambios no modifican los archivos `.pl`. El paso a paso con capturas está en el [manual de administración](docs/usuario/manual/README.md#7-administración).

## Base de conocimiento

| Caso                     | Dificultad | Enfermedades candidatas                                                |
| :----------------------- | :--------- | :--------------------------------------------------------------------- |
| Fiebre y dolor de cuerpo | Básico     | Dengue, influenza, COVID-19 y faringitis bacteriana                    |
| Problema respiratorio    | Intermedio | Resfriado común, rinitis alérgica, sinusitis y bronquitis              |
| Malestar digestivo       | Avanzado   | Gastroenteritis viral, intoxicación alimentaria, amebiasis y gastritis |

En total hay **12 enfermedades**, **26 medicamentos** y **20 reglas** identificadas (`r01` a `r20`). Cada caso activa 16 de ellas.

Un **hecho** declara conocimiento. La influenza cumple su criterio mínimo con al menos 3 de estas evidencias:

```prolog
criterio_minimo(influenza,
    [fiebre, tos, mialgias, cefalea, fatiga, prueba_influenza_positiva],
    3).
```

Una **regla** deduce conocimiento nuevo. Una candidata no se puede descartar si ningún criterio de exclusión se activa:

```prolog
no_descartable(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    \+ diagnostico_descartado(CasoId, Enfermedad, _).
```

El motor usa hechos, reglas, consultas, variables, predicados, listas, recursividad, unificación, negación y cortes. La documentación indica dónde se ve cada concepto.

➡️ [Hechos, reglas y conceptos de Prolog](docs/conocimiento/base_conocimiento.md) · [Diccionario de átomos](docs/conocimiento/atomos_base_conocimiento.md) · Resultados esperados: [fiebre](docs/conocimiento/casos/caso_fiebre_esperado.md), [digestivo](docs/conocimiento/casos/caso_digestivo_esperado.md) y [respiratorio](docs/conocimiento/casos/caso_respiratorio_esperado.md)

## Fuentes médicas

El contenido clínico se apoya en guías y fichas de OPS/OMS, CDC, IDSA, ARIA, MedlinePlus y CIMA. El documento de medicamentos señala qué datos no se confirmaron en la fuente y dónde se usó un criterio propio.

➡️ [Fuentes de enfermedades](docs/conocimiento/fuentes_enfermedades.md) · [Fuentes de medicamentos](docs/conocimiento/fuentes_medicamentos.md)

## Manual de usuario

1. **Abrir un caso** desde el inicio, o usar **Caso aleatorio**.
2. **Investigar:** paciente, candidatas, interrogatorio, antecedentes, examen, pruebas y línea temporal.
3. **Analizar:** probabilidades, criterios, exclusiones, contradicciones, pista, tratamiento y explicación.
4. **Emitir el diagnóstico** y compararlo con el del sistema.
5. **Abrir el informe final** y guardarlo en PDF.

![Tablero de hallazgos de una consulta](docs/usuario/manual/capturas/09-tablero.webp)

➡️ [Manual completo, incluido el módulo administrativo](docs/usuario/manual/README.md) · [Solución de problemas](docs/usuario/solucion-de-problemas.md)

## Instalación y ejecución

Instala Docker con el complemento Compose v2 y usa la rama `develop` para
trabajar con la versión integrada de Flask y Prolog.

```bash
./bootstrap.sh
curl --fail http://127.0.0.1:5000/health
```

La API responde `{"status":"ok"}` en `/health`. La aplicación está en
`http://127.0.0.1:5000`. El contenedor usa `app:create_app()` como punto de
entrada WSGI por defecto. Si el equipo utiliza otro, colócalo en `WSGI_APP`
en un archivo `.env` local o expórtalo antes de iniciar Compose.

Compose inicia también PostgreSQL 18 con un volumen dedicado y proporciona
`DATABASE_URL` a la aplicación para guardar consultas y bitácora. Las
verificaciones de entrega se registran en la [guía de QA](docs/tecnica/operacion-y-qa.md).
El montaje `./data` queda disponible para archivos locales de trabajo.

Detén el entorno con `./teardown.sh`; los datos de PostgreSQL se conservan. Para borrar también el volumen local de la base de datos, ejecuta `./teardown.sh --volumes`. Esta opción no borra archivos de `./data`.

### Pruebas

```bash
docker compose exec -T app python -m unittest discover -s tests/python -v
docker compose exec -T app swipl -q -g "consult('prolog/main.pl'), consult(['tests/prolog/contrato.pl', 'tests/prolog/inferencia_test.pl']), run_tests" -t halt
```

Detalle en el [README de pruebas](tests/README.md).

### Módulo administrativo

Compose crea el usuario `admin` con una contraseña solo para desarrollo local. En producción, `ADMIN_PASSWORD` y `SECRET_KEY` se definen por variables de entorno. Las variables de configuración están en el [README de la aplicación](app/README.md#variables-de-entorno).

### Despliegue

[Guía de CI, QA y despliegue en Heroku](docs/tecnica/operacion-y-qa.md).
[Abrir Logic Detective en Heroku](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/).

## Equipo y planificación

| Integrante | Nombre                      | Usuario GitHub  | Rol                          | Responsabilidad principal                                                  |
| :--------: | :-------------------------- | :-------------- | :--------------------------- | :------------------------------------------------------------------------- |
|     I1     | David Barrios               | @DavidBarrios45 | Product Owner (capitán)      | Visión, backlog, catálogo de medicamentos, módulo administrativo y entrega |
|     I2     | Álvaro Ceballos             | @AlvaroCeballos | Ingeniero de conocimiento    | Fuentes médicas, casos clínicos y reglas de inferencia                     |
|     I3     | Yulianne Nicole López Elias | @Yuliniclee     | Desarrolladora de aplicación | Interfaz, API, integración con Prolog, bitácora e informe                  |
|     I4     | Enner Mendizabal            | @ennero         | DevOps y calidad (QA)        | Contenedores, CI/CD, pruebas y despliegue                                  |

Tutor: @JorgeBa3. El aporte de cada integrante está en el [informe de participación](docs/gestion/informe_participacion.md).

El trabajo se planificó en cinco milestones, con un [tablero kanban en GitHub Projects](https://github.com/users/ennero/projects/3):

| Milestone                                     | Fecha límite |
| :-------------------------------------------- | :----------: |
| M1 · Planificación y cimientos                |   08-12-26   |
| M2 · Base de conocimiento                     |   09-12-26   |
| M3 · Motor de inferencia                      |   10-12-26   |
| M4 · Integración, administración y despliegue |   11-12-26   |
| M5 · Documentación y entrega                  |   12-12-26   |

➡️ [Evolución del kanban](docs/gestion/kanban.md) · [Registro de reuniones](docs/gestion/reuniones.md) · [Informe de participación](docs/gestion/informe_participacion.md) · [Reparto y calendario](docs/gestion/reparto.md)

### Flujo de trabajo

```
feature/<n-issue>-<desc>  ──PR + 1 aprobación + CI──►  develop  ──PR final (12/12)──►  main  ──►  v1.0 + despliegue
```

- `develop` es la rama por defecto: todo PR apunta ahí y lleva `Closes #N`.
- `main` solo recibe la versión estable que se entrega.
- Detalle completo en [`docs/tecnica/convenciones.md`](docs/tecnica/convenciones.md).

## Estructura del repositorio

| Ruta                          | Contenido                                                    |
| ----------------------------- | ------------------------------------------------------------ |
| [`app/`](app/README.md)       | API Flask, integración con PySwip, vistas y recursos web.    |
| [`prolog/`](prolog/README.md) | Hechos de los casos, catálogo y reglas de inferencia.        |
| [`tests/`](tests/README.md)   | Pruebas HTTP y de Prolog.                                    |
| [`bootstrap.sh`](bootstrap.sh) y [`teardown.sh`](teardown.sh) | Arranque y apagado del entorno local con Docker Compose. |
| [`deploy/`](deploy/)          | Publicación y comprobación de la versión en Heroku.          |
| [`.github/`](.github/)        | Flujos de CI/CD y plantillas de colaboración.                |
| [`data/`](data/)              | Montaje local del contenedor.                                |
| [`docs/`](docs/README.md)     | Guías, casos esperados, convenciones y evidencias del curso. |
