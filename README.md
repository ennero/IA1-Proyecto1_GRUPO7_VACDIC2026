# Logic Detective: Diagnóstico y Farmacia

`IA1-Proyecto1_GRUPO7_VACDIC2026`

**Proyecto 1 · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026 · USAC**

> ⚠️ **Aviso académico:** Sistema con fines exclusivamente académicos; no sustituye el criterio de un profesional de la salud y no debe usarse con pacientes reales.

[Instalación](#instalación-y-ejecución) · [Documentación](docs/README.md) · [Solución de problemas](docs/solucion-de-problemas.md)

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

## Arquitectura (resumen)

| Componente                                 | Tecnología                          |
| :----------------------------------------- | :---------------------------------- |
| Motor de inferencia y base de conocimiento | SWI-Prolog 9.x                      |
| API e interfaz web                         | Python 3.11, Flask + Jinja2, PySwip |
| Contenedores                               | Docker y Docker Compose             |
| CI/CD                                      | GitHub Actions                      |
| Despliegue                                 | Heroku Cedar, Docker y Heroku Postgres |

Casos clínicos incluidos: **fiebre y dolor de cuerpo**, **malestar digestivo** y **problema respiratorio**.

## Equipo

| Integrante | Nombre                         | Usuario GitHub  | Rol                            |
| :--------: | :----------------------------- | :-------------- | :----------------------------- |
|     I1     | David Estuardo Barrios Ramírez | @DavidBarrios45 | Product Owner (capitán)        |
|     I2     | _(completar)_                  | _(completar)_   | Ingeniero(a) de conocimiento   |
|     I3     | _(completar)_                  | _(completar)_   | Desarrollador(a) de aplicación |
|     I4     | _(completar)_                  | _(completar)_   | DevOps y calidad (QA)          |

Tutor: @JorgeBa3

## Planificación

- Reparto y calendario: [`docs/reparto.md`](docs/reparto.md)
- Convenciones y contratos: [`docs/convenciones.md`](docs/convenciones.md)
- Milestones M1 a M5 (8 al 12 de diciembre de 2026) y tablero kanban en GitHub Projects.

## Flujo de trabajo

```
feature/<n-issue>-<desc>  ──PR + 1 aprobación + CI──►  develop  ──PR final (12/12)──►  main  ──►  v1.0 + despliegue
```

- `develop` es la rama por defecto: todo PR apunta ahí y lleva `Closes #N`.
- `main` solo recibe la versión estable que se entrega.
- Detalle completo en [`docs/convenciones.md`](docs/convenciones.md).

## Instalación y ejecución

Instala Docker con el complemento Compose v2 y usa la rama `develop` para
trabajar con la versión integrada de Flask y Prolog.

```bash
# En Linux, usar el UID y GID del usuario que tiene ./data.
export APP_UID="$(id -u)" APP_GID="$(id -g)"
docker compose up --build --wait
curl --fail http://127.0.0.1:5000/health
```

La API responde `{"status":"ok"}` en `/health`. La aplicación está en
`http://127.0.0.1:5000`. El contenedor usa `app:create_app()` como punto de
entrada WSGI por defecto. Si el equipo utiliza otro, colócalo en `WSGI_APP`
en un archivo `.env` local o expórtalo antes de iniciar Compose.

Compose inicia también PostgreSQL 18 con un volumen dedicado y proporciona
`DATABASE_URL` a la aplicación para guardar consultas y bitácora. Las
verificaciones de entrega se registran en la [guía de QA](docs/operacion-y-qa.md).
El montaje `./data` queda disponible para archivos locales de trabajo.

Detén el entorno con `docker compose down` para conservar el volumen de la base.

[Guía de CI, QA y despliegue en Heroku](docs/operacion-y-qa.md).
[Abrir Logic Detective en Heroku](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/).

## Estructura del repositorio

| Ruta | Contenido |
| --- | --- |
| [`app/`](app/) | API Flask, integración con PySwip, vistas y recursos web. |
| [`prolog/`](prolog/) | Hechos de los casos, catálogo y reglas de inferencia. |
| [`tests/`](tests/) | Pruebas HTTP y de Prolog. |
| [`deploy/`](deploy/) | Publicación y comprobación de la versión en Heroku. |
| [`.github/`](.github/) | Flujos de CI/CD y plantillas de colaboración. |
| [`data/`](data/) | Montaje local del contenedor. |
| [`docs/`](docs/README.md) | Guías, casos esperados, convenciones y evidencias del curso. |
