# Aplicación web (Flask + PySwip)

Aplicación que sirve la interfaz y la API de Logic Detective. Python no decide ningún diagnóstico: consulta a Prolog mediante PySwip, formatea el resultado y lo presenta.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `__init__.py` | Fábrica `create_app()`, el punto de entrada WSGI. |
| `config.py` | Configuración por variables de entorno. |
| `prolog_service.py` | Servicio único de conexión a Prolog. Serializa las llamadas porque PySwip no es seguro con varios hilos. |
| `casos.py`, `investigacion.py`, `analisis.py` | Lectura de los casos, investigación progresiva y análisis (probabilidades, criterios, exclusiones, contradicciones, pista, tratamiento y explicación). |
| `tablero.py` | Reconstruye las cartas desde la bitácora por consulta sin registrar visitas adicionales. |
| `portadas.py` | Catálogo visual local de 50 ilustraciones. Compara el título con términos normalizados mediante distancia de edición. La elección queda en la instantánea administrativa. |
| `consultas.py`, `persistencia.py` | Consultas, bitácora y persistencia en PostgreSQL. |
| `admin.py` | Lógica del módulo administrativo: edición de hechos, validaciones y recarga en Prolog. |
| `responses.py` | Respuestas JSON comunes. |
| `blueprints/` | Rutas: `core.py` (salud), `consulta.py` (consulta e informe) y `admin.py` (administración). |
| `templates/` | Plantillas Jinja2 de inicio, consulta, informe, «Mis consultas». Las vistas administrativas viven en `templates/admin/`. |
| `static/css/` | Estilos compartidos en `base.css` y hojas de archivo, consulta, informe y administración. |
| `static/js/` | Inicio, tablero y gestión en `admin/`. Los formularios clínicos comparten `fichas.js`, los catálogos comparten `catalogos.js` y las listas de sugerencias usan `buscador.js`. |
| `static/img/`, `static/fuentes/` | Retratos ficticios, textura y fuentes locales con sus licencias. |

## Interfaz

| Ruta | Pantalla |
| --- | --- |
| `/` | Inicio con los casos, su estado y el acceso a la administración. |
| `/consulta/<id>` | Consulta con las etapas Investigar, Analizar y Concluir. |
| `/consulta/<id>/informe` | Informe final imprimible. |
| `/mis-consultas` | Consultas iniciadas y completadas. |
| `/admin/login` y `/admin/*` | Módulo administrativo con sesión. |

## API

Todas las respuestas son JSON. El contrato completo está en la sección 4.5 de [`docs/tecnica/convenciones.md`](../docs/tecnica/convenciones.md).

| Método y ruta | Función |
| --- | --- |
| `GET /health` | Estado del servicio. |
| `GET /api/casos` | Casos disponibles. |
| `POST /api/consultas`, `GET /api/consultas` | Iniciar y listar consultas. |
| `GET /api/consultas/<id>` | Detalle de una consulta. |
| `GET .../candidatas`, `.../antecedentes`, `.../examen`, `.../linea-temporal` | Investigación del caso. |
| `POST .../interrogar`, `GET` y `POST .../pruebas` | Interrogatorio y pruebas. |
| `GET .../criterios`, `.../exclusiones`, `.../contradicciones`, `.../probabilidades` | Análisis de la evidencia. |
| `GET .../pista`, `.../tratamiento`, `.../explicacion` | Pista, tratamiento y explicación lógica. |
| `POST .../diagnostico` | Emite el diagnóstico final. |
| `GET .../informe`, `.../bitacora` | Informe del caso y registro de acciones. |
| `/api/admin/registros/<seccion>` | Listado administrativo agrupado por caso de evidencias, antecedentes o declaraciones. Incluye expedientes vacíos. |
| `/api/admin/*` | Altas, cambios y bajas de casos, medicamentos y enfermedades. Exige sesión. |

## Variables de entorno

| Variable | Uso |
| --- | --- |
| `DATABASE_URL` | Conexión a PostgreSQL. Sin ella, la bitácora no se conserva y los cambios administrativos se guardan en `data/admin_hechos.json`. |
| `SECRET_KEY` | Firma de la sesión del administrador. Debe ser secreta y estable en producción. |
| `ADMIN_USER`, `ADMIN_PASSWORD` | Credenciales del módulo administrativo. Sin contraseña, el módulo queda deshabilitado. |
| `PROLOG_MAIN` | Ruta de `main.pl`. Por defecto, `prolog/main.pl`. |
| `ADMIN_MAX_FALLOS`, `ADMIN_VENTANA_SEGUNDOS`, `ADMIN_SESION_SEGUNDOS` | Intentos fallidos permitidos (5), ventana de bloqueo (300 s) y duración de la sesión (8 h). |
| `PORT` | Puerto de escucha. Por defecto, 5000. |

## Ejecución

Lo habitual es usar Docker Compose desde la raíz, como indica el [README principal](../README.md#instalación-y-ejecución). La aplicación se inicia con Gunicorn, un trabajador y un hilo, por la limitación de PySwip.

## Más información

- [Contrato de la API y de Prolog](../docs/tecnica/convenciones.md)
- [Manual de usuario](../docs/usuario/manual/README.md)
- [Operación y QA](../docs/tecnica/operacion-y-qa.md)
