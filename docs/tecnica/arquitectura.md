# Documentación técnica — Logic Detective: Diagnóstico y Farmacia


**Logic Detective: Diagnóstico y Farmacia** es un sistema experto **académico** (no
clínico real) de diagnóstico diferencial y recomendación segura de medicamentos. El
usuario investiga un caso como un detective (interroga, examina, pide pruebas) y un
motor de inferencia en **Prolog** deduce diagnósticos, descartes, contradicciones y
tratamiento, justificando cada conclusión con las reglas que se activaron.

## 1. Regla central de la arquitectura

**Toda la lógica de inferencia vive en Prolog. Python es solo API, integración y UI —
nunca reglas de diagnóstico.** Es un requisito de la rúbrica: condicionar diagnósticos
con `if` en Python se considera incumplimiento. Los módulos de Python **solo leen hechos
de Prolog (vía PySwip) y los formatean** para la interfaz y la API; no deciden nada.

## 2. Diagrama de arquitectura

El sistema es un único servicio web que atiende a la vez la interfaz (HTML) y la API
(JSON), apoyado en un motor Prolog y en una base de datos PostgreSQL.

![Diagrama de arquitectura del sistema](diagramas/arquitectura.png)


### Flujo de una petición

1. El navegador pide una página (Jinja2) o llama a un endpoint `/api/...` (JSON).
2. Flask enruta la petición al *blueprint* correspondiente.
3. El blueprint delega en un módulo de servicio (`casos`, `investigacion`, `analisis`,
   `admin`), que consulta a Prolog a través de `prolog_service` (un único proceso con
   *lock* de un hilo).
4. Prolog **razona siempre sobre el caso completo**; el servicio formatea el resultado a
   tipos simples (átomos, números, texto, listas).
5. Las consultas del usuario y su bitácora se guardan en PostgreSQL (o, en desarrollo sin
   base de datos, en un repositorio en memoria); el módulo admin persiste allí los hechos
   que edita.
6. El blueprint responde con HTML o con JSON en el formato estándar `{ok, data}`.

## 3. Componentes

### 3.1 `prolog/` — base de conocimiento e inferencia

- **`main.pl`**: punto de carga único. Declara los predicados `multifile`/`dynamic`/
  `discontiguous` y carga los hechos y las reglas.
- **`hechos/`**: conocimiento del dominio.
  - `caso_fiebre.pl`, `caso_respiratorio.pl`, `caso_digestivo.pl`: casos clínicos.
  - `enfermedades.pl`: conocimiento médico (síntomas, criterios, exclusiones).
  - `medicamentos.pl`: catálogo de medicamentos y contraindicaciones.
  - Los hechos de casos y catálogo son `dynamic`/`discontiguous` para que el módulo admin
    los modifique.
- **`reglas/`**: motor de inferencia.
  - `diagnostico.pl`: diagnóstico diferencial y probabilidades.
  - `contradicciones.pl`: detección de contradicciones en lo investigado.
  - `tratamiento.pl`: recomendación segura y medicamentos descartados.
  - `explicacion.pl`: justificación (reglas activadas) de cada conclusión.
  - `utilidades.pl`: predicados auxiliares compartidos.

**Convenciones de Prolog**: identificadores en `snake_case`, minúsculas, sin tildes ni ñ
(`dolor_retroocular`); los textos visibles van como átomos entre comillas simples, en
español y con tildes, vía `texto(Id, 'Texto legible')`. Todos los `.pl` declaran
`:- encoding(utf8).`. Los predicados que consume Python devuelven **solo** átomos,
números, textos o listas de ellos (sin términos compuestos), para que la integración con
PySwip sea directa. El contrato ejecutable está en `tests/prolog/contrato.pl`.

### 3.2 `app/` — API, integración y UI (Flask)

- **`__init__.py`**: fábrica `create_app()`. Carga `Config`, crea **una sola** instancia
  de `PrologService` por proceso y la expone en `app.extensions["prolog"]`; registra el
  repositorio de consultas en `app.extensions["consultas"]` (PostgreSQL si hay
  `DATABASE_URL`, en memoria si no) y el módulo administrativo en `app.extensions["admin"]`
  (que restaura su estado al arrancar). Registra los blueprints `core`, `consulta` y
  `admin`, define manejadores de error que devuelven JSON en rutas `/api/...`, añade
  cabeceras de seguridad y expone `administracion_disponible` a las plantillas.
- **`config.py`**: variables de entorno (`DATABASE_URL`, `SECRET_KEY`, `WSGI_APP`, etc.).
- **`prolog_service.py`**: envoltorio de PySwip. Expone `ready`/`error` (estado de carga)
  y `consultar(...)`, con un `threading.Lock` que serializa el acceso a Prolog
  (PySwip no es seguro con varios hilos) y normaliza los resultados a tipos simples.
- **`responses.py`**: *helpers* `ok(data)` y `error(mensaje)` que construyen el formato
  estándar de la API.
- **`casos.py`**: lee de Prolog la lista de casos y la ficha de cada caso.
- **`investigacion.py`**: acciones de investigación progresiva (interrogatorio, examen,
  pruebas, línea temporal, antecedentes); solo lee y formatea.
- **`analisis.py`**: lectura de las conclusiones de Prolog (candidatas, criterios,
  exclusiones, contradicciones, probabilidades, pista, tratamiento, explicación) y armado
  del **informe final** del caso.
- **`consultas.py`**: repositorio **en memoria** de consultas (una por caso, con
  `threading.Lock`). Es el respaldo de desarrollo y el punto de costura de la persistencia.
- **`persistencia.py`**: repositorio de consultas sobre **PostgreSQL** (bitácora incluida),
  usado cuando hay `DATABASE_URL`.
- **`admin.py`**: clase `Admin` y almacén de cambios del administrador; CRUD de casos,
  enfermedades y medicamentos sobre los hechos editables de Prolog, con persistencia.
- **`blueprints/`**: rutas HTTP (ver sección 4).
  - `core.py`: salud del servicio.
  - `consulta.py`: interfaz pública (inicio, consulta, informe) y la API JSON de
    investigación y análisis.
  - `admin.py`: panel administrativo (páginas protegidas por sesión y su API).
- **`templates/`**: plantillas Jinja2 (`base.html` y las páginas de inicio, consulta e
  informe). Un solo servicio sirve la interfaz y la API.
- **`static/`**: estilos en `css/`, scripts en `js/`, ilustraciones en `img/` y tipografías en `fuentes/`.

### 3.3 Persistencia

PostgreSQL guarda las **consultas**, la **bitácora** de acciones, los **cambios del
administrador** y los **hechos editables**, de modo que el estado sobrevive al recrear el
contenedor o arrancar otro dyno. En desarrollo sin base de datos, el repositorio en
memoria (`consultas.py`) actúa como respaldo y se reinicia con el proceso. Compose incluye
un servicio `db`; Heroku inyecta `DATABASE_URL`.

### 3.4 Pruebas

- `tests/prolog/`: base de conocimiento, con **plunit** (`run_tests`); `contrato.pl`
  verifica las firmas de los predicados.
- `tests/python/`: API e integración, con **unittest**.

## 4. Descripción de la API

### 4.1 Formato de respuesta

Salvo `/health`, toda respuesta usa uno de estos dos sobres JSON:

```json
{ "ok": true,  "data": ... }
{ "ok": false, "error": "mensaje" }
```

Los identificadores de la API coinciden con los átomos de Prolog. Las rutas que devuelven
páginas responden con HTML (Jinja2).

### 4.2 Salud

| Método | Ruta       | Qué hace                                    | Respuesta           |
|--------|------------|---------------------------------------------|---------------------|
| GET    | `/health`  | Sondeo de salud (CI, Docker, despliegue).   | `{"status": "ok"}`  |

### 4.3 Interfaz pública (blueprint `consulta`)

Páginas HTML:

| Método | Ruta                               | Qué hace                                      |
|--------|------------------------------------|-----------------------------------------------|
| GET    | `/`                                | Pantalla de inicio: casos, "Mis consultas", aviso académico. |
| GET    | `/mis-consultas`                   | Lista de consultas del usuario.               |
| GET    | `/consulta/<id>`                   | Pantalla de investigación del caso.           |
| GET    | `/consulta/<id>/informe`           | Informe imprimible. Si falta la elección, redirige al tablero (302).     |

API JSON (todas devuelven `{ok, data}`):

| Método | Ruta                                       | Qué hace                                               |
|--------|--------------------------------------------|--------------------------------------------------------|
| GET    | `/api/casos`                               | Lista de casos disponibles.                            |
| POST   | `/api/consultas`                           | Crea o retoma la consulta de un caso.                  |
| GET    | `/api/consultas`                           | Lista las consultas registradas.                       |
| GET    | `/api/consultas/<id>`                       | Datos del paciente y estado de la consulta.            |
| GET    | `/api/consultas/<id>/candidatas`            | Enfermedades candidatas del caso.                      |
| POST   | `/api/consultas/<id>/interrogar`            | Registra una pregunta del interrogatorio.              |
| GET    | `/api/consultas/<id>/antecedentes`          | Antecedentes del paciente.                             |
| GET    | `/api/consultas/<id>/examen`                | Resultados del examen físico.                          |
| GET    | `/api/consultas/<id>/cartas/<accion>` | Abre y registra la carta de `diagnostico` o `bitacora`. |
| GET    | `/api/consultas/<id>/pruebas`               | Pruebas disponibles / solicitadas.                     |
| POST   | `/api/consultas/<id>/pruebas`               | Solicita una prueba.                                   |
| GET    | `/api/consultas/<id>/linea-temporal`        | Línea temporal de síntomas.                            |
| GET    | `/api/consultas/<id>/criterios`             | Criterios de inclusión de las candidatas.              |
| GET    | `/api/consultas/<id>/exclusiones`           | Criterios de exclusión (descartes).                    |
| GET    | `/api/consultas/<id>/contradicciones`       | Contradicciones detectadas.                            |
| GET    | `/api/consultas/<id>/probabilidades`        | Probabilidad relativa de cada candidata.               |
| GET    | `/api/consultas/<id>/pista`                 | Siguiente pista sugerida.                              |
| GET    | `/api/consultas/<id>/tratamiento`           | Tratamiento recomendado y medicamentos descartados.    |
| GET    | `/api/consultas/<id>/explicacion`           | Reglas activadas que justifican las conclusiones.      |
| POST   | `/api/consultas/<id>/diagnostico`           | Registra el diagnóstico del usuario y devuelve el veredicto con las complicaciones posibles.      |
| GET    | `/api/consultas/<id>/informe`               | Exige estado `completada` y diagnóstico del usuario. En otro caso devuelve 409 sin registrar una visita. Si el motor se abstiene, `diagnostico_sistema` y `acierto` son `null` tanto en el veredicto como en el informe.                   |
| GET    | `/api/consultas/<id>/bitacora`              | Bitácora de acciones de la consulta.                   |

### 4.4 Panel administrativo (blueprint `admin`)

Requiere sesión iniciada. Las páginas viven bajo `/admin`; la API bajo `/api/admin`. El
enlace a este módulo solo aparece si está disponible (`administracion_disponible`).

Sesión y páginas:

| Método    | Ruta                        | Qué hace                                  |
|-----------|-----------------------------|-------------------------------------------|
| GET, POST | `/admin/login`              | Formulario e inicio de sesión.            |
| POST      | `/admin/logout`             | Cierra la sesión.                         |
| GET       | `/admin`                    | Panel de control.                         |
| GET       | `/admin/casos`              | Gestión de casos.                         |
| GET       | `/admin/enfermedades`       | Gestión de enfermedades.                  |
| GET       | `/admin/medicamentos`       | Gestión de medicamentos.                  |
| GET       | `/admin/base-conocimiento`  | Vista de la base de conocimiento.         |

API de administración (`{ok, data}`):

| Método | Ruta                                          | Qué hace                                        |
|--------|-----------------------------------------------|-------------------------------------------------|
| GET    | `/api/admin/resumen`                          | Resumen (conteos) de la base de conocimiento.   |
| GET    | `/api/admin/portadas?titulo=…&caso_id=…` | Sugiere una portada libre. Al editar, se excluye el caso actual del recuento de portadas ocupadas. |
| GET    | `/api/admin/ids-conocidos`                    | Identificadores ya usados (evita duplicados).   |
| GET    | `/api/admin/enfermedades`                     | Lista de enfermedades.                          |
| POST   | `/api/admin/enfermedades`                     | Crea una enfermedad.                            |
| GET    | `/api/admin/enfermedades/<id>`                | Detalle de una enfermedad.                      |
| PUT    | `/api/admin/enfermedades/<id>`                | Actualiza una enfermedad.                       |
| DELETE | `/api/admin/enfermedades/<id>`                | Elimina una enfermedad.                         |
| GET    | `/api/admin/casos`                            | Lista de casos.                                 |
| POST   | `/api/admin/casos`                            | Crea un caso.                                   |
| GET    | `/api/admin/casos/<id>`                        | Detalle de un caso.                             |
| PUT    | `/api/admin/casos/<id>`                        | Actualiza un caso.                              |
| DELETE | `/api/admin/casos/<id>`                        | Elimina un caso.                                |
| GET    | `/api/admin/casos/<id>/paciente`               | Datos del paciente del caso.                    |
| POST, PUT | `/api/admin/casos/<id>/paciente`            | Crea o actualiza los datos del paciente.        |
| DELETE | `/api/admin/casos/<id>/paciente`               | Elimina los datos del paciente.                 |
| GET    | `/api/admin/casos/<id>/candidatas`             | Candidatas del caso.                            |
| POST   | `/api/admin/casos/<id>/candidatas`             | Añade una candidata.                            |
| PUT    | `/api/admin/casos/<id>/candidatas`             | Actualiza el conjunto de candidatas.            |
| DELETE | `/api/admin/casos/<id>/candidatas`             | Elimina todas las candidatas.                   |
| DELETE | `/api/admin/casos/<id>/candidatas/<item_id>`   | Elimina una candidata concreta.                 |
| GET    | `/api/admin/medicamentos`                     | Lista de medicamentos.                          |
| POST   | `/api/admin/medicamentos`                     | Crea un medicamento.                            |
| GET    | `/api/admin/medicamentos/<id>`                | Detalle de un medicamento.                      |
| PUT    | `/api/admin/medicamentos/<id>`                | Actualiza un medicamento.                       |
| DELETE | `/api/admin/medicamentos/<id>`                | Elimina un medicamento.                         |
| GET    | `/api/admin/base-conocimiento`                | Base de conocimiento completa.                  |
| GET    | `/api/admin/base-conocimiento/detalle`        | Detalle de una entrada de la base.              |

## 5. Restricciones técnicas 

- **PySwip no es seguro con varios hilos**: el contenedor corre gunicorn con
  `--workers 1 --threads 1` y hay un *lock* de un hilo en `prolog_service`. No introducir
  concurrencia sobre Prolog.
- **Tipos simples en la frontera Python↔Prolog**: los predicados que consume Python
  devuelven solo átomos, números, textos o listas de ellos.
- **UTF-8** en todos los archivos; los `.pl` declaran `:- encoding(utf8).`.
- **Aviso académico** visible en la pantalla de inicio, en el informe y en el manual.
- **Contratos compartidos** (nombre de predicado, endpoint, estructura) solo se cambian por
  acuerdo del equipo y mediante PR que actualice `docs/gestion/reparto.md`.

## 6. Entorno

Python 3.11 · SWI-Prolog 9.x · Flask + Jinja2 · gunicorn. Puerto interno `5000` (`PORT`
en Heroku). Variables: `DATABASE_URL`, `SECRET_KEY`, `WSGI_APP` (por defecto
`app:create_app()`). Comandos de operación y pruebas en
[`docs/tecnica/operacion-y-qa.md`](operacion-y-qa.md).
