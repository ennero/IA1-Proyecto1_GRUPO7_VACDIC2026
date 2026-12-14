# Operación y QA

> **Estado del despliegue.** Heroku se dio de baja al terminar el curso. CI sigue disponible. Las URL de Heroku y sus registros se conservan como evidencia histórica. Para repetir los recorridos usa Docker Compose en local.

Consulta los [resultados del 12 de diciembre y las pruebas del tablero](qa-tablero.md) para repetir los recorridos en Chromium y la verificación pública.

## Actualización de los casos incluidos

Si existe una instantánea de administración, el arranque conserva las ediciones personalizadas. Revisa en el panel cuántas declaraciones corresponden al paciente. Para completar expedientes originales de v1.0 con cuatro declaraciones, usa la sección **Declaraciones** del caso y los hechos de referencia en `prolog/hechos/caso_*.pl`. Las instalaciones sin instantánea cargan las cinco automáticamente. Evita borrar la base para actualizar el catálogo.

## Desarrollo y CI

Sigue la [instalación del README](../../README.md#instalación-y-ejecución).
Docker Compose levanta el servicio `app`. En el workflow **CI**, el trabajo
**entorno** valida Compose, la imagen base y los archivos de integración. El
trabajo **pruebas** construye la aplicación y ejecuta las pruebas dentro del
contenedor.

Con Flask y Prolog integrados en `develop`, CI ejecuta ambos trabajos en los
PR, incluidos los borradores. Los PR hacia `main` y los pushes a esa rama
también verifican la aplicación completa.

```bash
./bootstrap.sh
docker compose exec -T app python -m unittest discover -s tests/python -v
docker compose exec -T app swipl -q \
  -g "consult('prolog/main.pl'), consult(['tests/prolog/contrato.pl', 'tests/prolog/inferencia_test.pl']), run_tests" -t halt
./teardown.sh
```

`./bootstrap.sh` construye e inicia `app` y PostgreSQL, asignando al contenedor
el UID/GID del usuario local y esperando a que el servicio esté sano. El apagado
normal con `./teardown.sh` conserva el volumen de PostgreSQL; usa
`./teardown.sh --volumes` solo cuando quieras eliminar también esos datos. Los
archivos montados desde `./data` no se eliminan.

Las suites de Prolog verifican las firmas públicas, los hechos del caso
respiratorio y las inferencias esperadas en los tres expedientes ficticios. La suite HTTP cubre salud, inicio, investigación,
análisis e informe. GitHub Actions conserva el resultado por trabajo y commit
en el [historial del workflow](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml).

| Verificación para la entrega | Evidencia esperada |
| --- | --- |
| Motor de inferencia | Las tres candidatas principales coinciden con sus fichas. También se comprueban descartes, contradicciones, alarmas y restricciones del catálogo. |
| Consulta | La API devuelve el informe de los tres casos y expone los motivos de exclusión que reporta Prolog. |
| Bitácora | CI compara la consulta y sus registros antes y después de recrear el contenedor web con el mismo PostgreSQL. |
| Administración | `tests/python/test_admin.py` cubre el acceso, el CRUD de casos y medicamentos, la validación de entradas y `listar_base/2`. `tests/python/test_admin_seguridad.py` cubre sesión, cierre de sesión, bloqueo por intentos, redirecciones, origen ajeno, errores JSON, tamaño máximo y reversión de cambios fallidos. La persistencia de una edición tras recrear el contenedor se comprueba con `docker compose up -d --force-recreate app`. |
| Humo local | El servidor responde en `/health`, muestra el archivo y restringe la administración a usuarios autenticados. |

En la validación local del 10 de diciembre de 2026 pasaron las 34 pruebas
HTTP y las 39 de contrato e inferencia de Prolog. Con PostgreSQL 18, la
consulta completada y su bitácora se conservaron al recrear el contenedor web.

El ajuste de criterios mínimos del caso digestivo se integró en
[#72](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/72).

## Evidencia de la entrega académica

Durante el curso, GitHub Actions publicó en Heroku la imagen probada y adjuntó
su paquete a la release. La ejecución y su configuración se conservan como
referencia histórica. El workflow actual termina con las pruebas locales en
Docker Compose.

- [Ejecución CI/CD de v1.0.1](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/49071929787)
- [Configuración de la entrega original](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/blob/v1.0.1/.github/workflows/ci.yml)
- [Evidencia de humo y persistencia](entrega-m5.md)

## Problemas comunes

| Síntoma | Qué revisar |
| --- | --- |
| Faltan `requirements.txt` o `prolog/main.pl` | Comprueba que estás en la raíz y trae los cambios recientes de `develop`. |
| El contenedor falla al arrancar | Ejecuta `docker compose logs app`. Confirma el valor de `WSGI_APP` y la conexión indicada en `DATABASE_URL`. |
| La web local no responde | Revisa `docker compose ps` y los registros de `app`. |
| La administración solicita credenciales | Usa la cuenta de demostración acordada con I1. |
| Un cambio desaparece al reiniciar | Confirma que el módulo persiste en PostgreSQL y que lee los cambios al arrancar. |

## Flujo de revisión e integración

1. Con un issue abierto, usa **Actions → Crear rama de trabajo → Run workflow** en `develop`. Indica el tipo, número y una descripción corta como `tablero-de-pistas`. La acción crea una referencia nueva desde la punta de `develop`. Si ya existe, la operación falla y conserva la rama anterior.
2. Para trabajar en esa rama usa `git fetch origin` y `git switch --track origin/feature/87-tablero-de-pistas` sustituyendo el nombre por el que imprimió Actions. Abre un PR hacia `develop` y solicita la revisión cruzada. El workflow de asignación añade al autor si el PR llega sin asignados.
3. Comprueba que `entorno` y `pruebas` pasen. Esos trabajos validan Compose, Flask, Prolog y la persistencia con PostgreSQL.
4. Los cambios se integran después de una revisión de otro integrante y con CI en verde. Consulta las [convenciones del equipo](convenciones.md).

Como referencia de la entrega académica:

Comprueba los resultados en Actions y Releases. El recorrido de cada integrante del equipo se registra en #32. El pipeline nunca vacía PostgreSQL de producción.

## Expedientes y archivos Prolog generados

Administración permite editar expedientes incompletos. El archivo público y el
sorteo muestran los que cumplen los mínimos. Si se intenta iniciar o retomar una
investigación incompleta, la API devuelve 409 y explica qué falta. El historial
conserva el progreso y permite retomarlo cuando se completen los requisitos.

El arranque y cada guardado administrativo actualizan un archivo por caso en
`PROLOG_EXPORT_DIR` (por defecto `/tmp/logic-detective-casos`). Los archivos son
copias de los hechos del expediente. PostgreSQL conserva la instantánea para
reconstruirlos en un contenedor nuevo.

Para inspeccionarlos en desarrollo:

```bash
docker compose exec -T app ls -l /tmp/logic-detective-casos
```
