<div align="center">

<img src="app/static/img/insignia.svg" alt="Insignia de Logic Detective" width="76" />

# Logic Detective

**Aplicación web académica para investigar expedientes simulados, evaluar diagnósticos y explorar opciones farmacológicas con SWI-Prolog.**

[![CI](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml)
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![SWI-Prolog 9](https://img.shields.io/badge/SWI--Prolog-9-375A7F)
![PostgreSQL 18](https://img.shields.io/badge/PostgreSQL-18-4169E1?logo=postgresql&logoColor=white)
[![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-0A7E55)](LICENSE)

**Grupo 7 · Laboratorio de Inteligencia Artificial 1 · Universidad de San Carlos de Guatemala**

[Inicio rápido](#instalación-y-ejecución) · [Recorrido](#recorrido) · [Arquitectura](#arquitectura) · [Pruebas](#pruebas) · [Equipo](#equipo) · [Documentación](#documentación-y-colaboración)

</div>

> **Uso académico.** Utiliza únicamente casos simulados. La aplicación se diseñó para practicar razonamiento clínico bajo supervisión docente.

![Tablero de Logic Detective con las pistas reunidas durante una consulta](docs/usuario/manual/capturas/09-tablero.webp)

## Instalación y ejecución

Requiere Git, Docker y el complemento Docker Compose v2. Los comandos se ejecutan en una terminal compatible con Bash.

```bash
git clone https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026.git
cd IA1-Proyecto1_GRUPO7_VACDIC2026
./bootstrap.sh
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). El script construye la imagen y espera a que Flask y PostgreSQL estén listos. Puedes comprobar el estado con `curl --fail http://127.0.0.1:5000/health`.

Para detener el entorno, ejecuta `./teardown.sh`. Compose conserva los datos de PostgreSQL en un volumen local. Si necesitas ayuda, consulta la [guía de solución de problemas](docs/usuario/solucion-de-problemas.md).

### Módulo administrativo

El entorno local de Compose usa `admin` y `admin-local` por defecto. En **Administración** puedes editar expedientes, evidencias, enfermedades y medicamentos. Consulta las [variables de entorno](app/README.md#variables-de-entorno) si necesitas cambiar la configuración.

## Recorrido

1. Elige un expediente. La instalación incluye **Fiebre y dolor de cuerpo**, **Problema respiratorio** y **Malestar digestivo**.
2. Investiga al paciente. Revisa los antecedentes y el examen, contrasta las declaraciones y solicita pruebas. La bitácora conserva tus acciones.
3. Analiza las candidatas. Consulta los criterios mínimos, las exclusiones y los puntajes de compatibilidad.
4. Registra tu diagnóstico y abre el informe. Puedes revisar el veredicto, las reglas que lo explican y las opciones registradas para el caso simulado.

| Archivo de expedientes | Informe final |
| --- | --- |
| ![Tarjetas del archivo con los tres casos iniciales](docs/usuario/manual/capturas/01-inicio.webp) | ![Informe de una consulta concluida](docs/usuario/manual/capturas/05-informe.webp) |

El [manual de usuario](docs/usuario/manual/README.md) documenta las pantallas de consulta y administración.

## Arquitectura

| Componente | Responsabilidad | Código |
| --- | --- | --- |
| SWI-Prolog | Aplica las reglas a los hechos de cada expediente para evaluar compatibilidad, exclusiones y conclusiones. | [`prolog/`](prolog/README.md) |
| Flask, PySwip y Jinja | Reciben las acciones del navegador, consultan el motor y presentan los resultados. | [`app/`](app/README.md) |
| PostgreSQL | Conserva las consultas, la bitácora y los cambios administrativos que se restauran en Prolog al iniciar. | [`app/persistencia.py`](app/persistencia.py), [`app/admin.py`](app/admin.py) |
| Docker Compose | Reproduce la aplicación y la base de datos en desarrollo y en las pruebas automatizadas. | [`Dockerfile`](Dockerfile), [`docker-compose.yml`](docker-compose.yml) |

El sistema utiliza reglas explícitas. Los valores de 0 a 100 del tablero son **puntajes ponderados de compatibilidad**. Si faltan los criterios mínimos o hay empate en el máximo entre candidatas elegibles, el motor deja el diagnóstico inconcluso.

- [Arquitectura, diagramas y API](docs/tecnica/arquitectura.md)
- [Hechos, reglas y resultados esperados](docs/conocimiento/base_conocimiento.md)
- [Sistemas expertos y MYCIN](docs/conocimiento/sistemas-expertos.md)
- [Fuentes de enfermedades](docs/conocimiento/fuentes_enfermedades.md) y [medicamentos](docs/conocimiento/fuentes_medicamentos.md)

## Pruebas

Con los servicios de Compose en ejecución:

```bash
docker compose exec -T app python -m unittest discover -s tests/python -v

docker compose exec -T app swipl -q \
  -g "consult('prolog/main.pl'), consult(['tests/prolog/contrato.pl', 'tests/prolog/inferencia_test.pl']), run_tests" -t halt

python3 tests/qa/humo_publico.py http://127.0.0.1:5000
```

GitHub Actions ejecuta las suites de Python y Prolog, comprueba la persistencia después de recrear el contenedor web y hace una prueba de humo local. La [guía de pruebas](tests/README.md) describe las suites y cómo repetirlas.

La entrega académica original se publicó en Heroku. El servicio fue retirado al finalizar la evaluación. Se conservan la [ejecución de entrega](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/49071929787) y la [release v1.0.1](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/releases/tag/v1.0.1) como evidencia histórica.

## Equipo

| Integrante | Aporte |
| --- | --- |
| [David Barrios](https://github.com/DavidBarrios45) | Coordinación del producto, catálogo farmacológico, administración y entrega. |
| [Álvaro Ceballos](https://github.com/AlvaroCeballos) | Investigación de fuentes, representación del conocimiento y reglas en Prolog. |
| [Yulianne Nicole López Elias](https://github.com/Yuliniclee) | Interfaz, API, integración con Prolog, bitácora e informe. |
| [Enner Mendizabal](https://github.com/ennero) | Contenedores, automatización de CI/CD, pruebas y despliegue de la entrega. |

Consulta el [informe de participación](docs/gestion/informe_participacion.md), el [tablero de trabajo](docs/gestion/kanban.md) o la [presentación del producto](docs/presentacion/presentacion.pdf).

## Documentación y colaboración

El [índice de documentación](docs/README.md) reúne el manual, la base de conocimiento, las decisiones técnicas y el trabajo del equipo. Para proponer cambios, consulta la [guía de contribución](CONTRIBUTING.md). Para reportes sensibles, usa el [canal de seguridad](SECURITY.md).

## Licencia

Logic Detective se distribuye bajo la [licencia MIT](LICENSE).
