# Operación y QA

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
PR, incluidos los borradores. Los PR a `main` y las publicaciones también
exigen una aplicación completa.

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

La suite de Prolog comprueba 18 firmas y ejecuta 21 pruebas de inferencia
sobre los tres casos ficticios, con resultados esperados para las 16
inferencias del enunciado. La suite HTTP cubre salud, inicio, investigación,
análisis e informe. GitHub Actions conserva el resultado por trabajo y commit
en el [historial del workflow](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml).

| Verificación para la entrega | Evidencia esperada |
| --- | --- |
| Motor de inferencia | Las tres candidatas principales coinciden con sus fichas. También se comprueban descartes, contradicciones, alarmas y restricciones del catálogo. |
| Consulta | La API devuelve el informe de los tres casos y expone los motivos de exclusión que reporta Prolog. |
| Bitácora | CI compara la consulta y sus registros antes y después de recrear el contenedor web con el mismo PostgreSQL. |
| Administración | `tests/python/test_admin.py` cubre el acceso, el CRUD de casos y medicamentos, la validación de entradas y `listar_base/2`. `tests/python/test_admin_seguridad.py` cubre sesión, cierre de sesión, bloqueo por intentos, redirecciones, origen ajeno, errores JSON, tamaño máximo y reversión de cambios fallidos. La persistencia de una edición tras recrear el contenedor se comprueba con `docker compose up -d --force-recreate app`. |
| Producción | HTTPS válido, `/health` en verde, acceso administrativo autenticado y recorrido completo de cada integrante. |

En la validación local del 10 de diciembre de 2026 pasaron las 34 pruebas
HTTP y las 39 de contrato e inferencia de Prolog. Con PostgreSQL 18, la
consulta completada y su bitácora se conservaron al recrear el contenedor web.

El ajuste de criterios mínimos del caso digestivo se integró en
[#72](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/72).

## Producción en Heroku

`bootstrap.sh` y `teardown.sh` operan únicamente sobre Docker Compose local; no
crean ni eliminan recursos de Heroku. La publicación de producción es CI/CD:
GitHub Actions prueba la imagen y la despliega a Heroku al integrar cambios en
`main`. Esto automatiza el despliegue, pero no es GitOps en sentido estricto:
no hay un controlador que reconcilie continuamente el estado de Heroku con un
repositorio declarativo de infraestructura.

```text
Navegador → HTTPS de Heroku → dyno web (Flask + PySwip + Prolog)
                                            │
                                      Heroku Postgres
GitHub Actions → imagen probada → Heroku Container Registry
```

### Preparar la aplicación

1. Confirma el crédito aplicado y los planes disponibles en la cuenta.
   La configuración propuesta usa un dyno Basic y Heroku Postgres
   Essential‑0, con un costo base publicado [de USD 12 al mes](https://devcenter.heroku.com/articles/usage-and-billing).
   El beneficio estudiantil aplica hasta USD 13 al mes durante 24 meses a
   los productos elegibles de Heroku. El crédito de cada mes vence si no
   se usa. Revisa [las condiciones del beneficio](https://help.heroku.com/Z3RHNRHD/how-does-the-heroku-for-github-students-program-work).
2. Crea una aplicación [Cedar con el stack `container`](https://devcenter.heroku.com/articles/container-registry-and-runtime).
   Adjunta [Heroku Postgres Essential‑0](https://devcenter.heroku.com/articles/provisioning-heroku-postgres)
   y elige PostgreSQL 18 para igualar Compose. Heroku inyecta `DATABASE_URL` y
   el contenedor escucha el puerto dinámico `PORT`.

   ```bash
   heroku create "$HEROKU_APP_NAME" --stack container --no-remote
   heroku addons:create heroku-postgresql:essential-0 --app "$HEROKU_APP_NAME" -- --version 18
   heroku pg:wait --app "$HEROKU_APP_NAME"
   ```

3. Configura `SECRET_KEY`, `ADMIN_USER`, `ADMIN_PASSWORD` y `PGSSLMODE=require`
   en Heroku:

   ```bash
   heroku config:set --app "$HEROKU_APP_NAME" \
     SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')" \
     ADMIN_USER=admin ADMIN_PASSWORD='<contraseña larga>' PGSSLMODE=require
   ```

   `SECRET_KEY` firma la sesión del administrador: debe ser fija (si cambia,
   se cierran las sesiones). Sin `ADMIN_PASSWORD`, o con la `SECRET_KEY` por
   defecto, el módulo administrativo queda deshabilitado en Heroku. Con
   `DATABASE_URL` definida, Flask requiere una conexión disponible con
   PostgreSQL antes de atender consultas. Las tablas de la bitácora y de
   consultas se preparan en el arranque.
   Las consultas, la bitácora, los cambios
   administrativos y los hechos editables deben poder recuperarse desde
   PostgreSQL al arrancar otro dyno. Para producción, el cliente de PostgreSQL
   debe exigir TLS. Para desarrollo, Compose proporciona `DATABASE_URL` y un
   volumen de PostgreSQL.
4. Comprueba el acceso al módulo administrativo (pantalla de inicio de sesión
   `/admin/login`, #6). Prueba que una consulta y una edición administrativa siguen
   presentes después de reiniciar el servicio y que Prolog consume los hechos
   recuperados. Aplica esta prueba también en Heroku antes de publicar la URL.

### Publicar y verificar

En GitHub, define `HEROKU_APP_NAME` como variable de Actions y agrega
`HEROKU_API_KEY` como secreto con acceso a esa app. Activa
`HEROKU_DEPLOY_ENABLED=true` después de comprobar la persistencia y el acceso
administrativo en Compose. Un merge a `main` ejecuta las pruebas, conserva la
imagen probada y publica esa imagen en Docker Manifest V2 Schema 2. Para
reintentar, ejecuta **CI** en Actions con la rama `main`. El flujo comprueba
que el dyno web de la nueva versión esté activo y que, por HTTPS, `/health`
responda, `/api/casos` liste el catálogo y `/api/consultas` pueda leer
las consultas guardadas.
Tras la primera publicación, confirma el tipo de dyno con
`heroku ps --app "$HEROKU_APP_NAME"` y elige Basic si la cuenta quedó en Eco.
Publica la URL en el README después del recorrido de humo.

### Capacidad para la calificación

Confirma el tamaño del dyno con `heroku ps --app "$HEROKU_APP_NAME"`.
Si el ensayo en producción muestra demora con varios usuarios, aumenta el
tamaño con margen antes de la calificación y verifica la URL al reiniciar el
dyno. Al terminar la revisión, vuelve a Basic.

```bash
heroku ps:type web=standard-2x --app "$HEROKU_APP_NAME"
heroku ps:type web=basic --app "$HEROKU_APP_NAME"
```

### Prueba de humo en la URL pública

Cada integrante registra fecha, versión, caso, resultado y enlace a su
evidencia en [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32).

1. Abre la URL HTTPS y comprueba que `/health` y `/api/casos` respondan y
   aparezcan los tres casos en el inicio.
2. Abre una consulta, interroga al paciente, solicita una prueba del caso y
   verifica el análisis. Confirma un diagnóstico y comprueba el informe y
   su bitácora.
3. Abre el módulo administrativo en una ventana sin sesión y verifica que
   requiera autenticación. Con la cuenta de prueba, verifica una edición
   acordada con el equipo y restáurala al terminar.
4. Comprueba que una consulta terminada y su bitácora sigan accesibles tras
   recrear el dyno en una prueba coordinada. Registra los errores con el
   paso que los produjo y la versión de Heroku.

### Recuperar una versión

Si la nueva versión falla el chequeo de salud, el flujo solicita recuperar
la última versión que estaba sana, si existe. Revisa la versión activa y los
registros con `heroku releases --app "$HEROKU_APP_NAME"` y
`heroku logs --app "$HEROKU_APP_NAME"`. Para una recuperación manual, ejecuta
`heroku releases:rollback vN --app "$HEROKU_APP_NAME"` y verifica la URL pública.
El rollback de la aplicación conserva los datos de PostgreSQL. Trata los
respaldos y las migraciones de la base de datos por separado.

## Problemas comunes

| Síntoma | Qué revisar |
| --- | --- |
| Faltan `requirements.txt` o `prolog/main.pl` | Comprueba que estás en la raíz y trae los cambios recientes de `develop`. |
| El contenedor falla al arrancar | Ejecuta `docker compose logs app`. Confirma el valor de `WSGI_APP` y la conexión indicada en `DATABASE_URL`. |
| HTTPS todavía falla | Usa la URL oficial de Heroku y revisa el estado del dyno, su puerto y sus registros. |
| La administración solicita credenciales | Usa la cuenta de demostración acordada con I1. |
| Un cambio desaparece al reiniciar | Confirma que el módulo persiste en PostgreSQL y que lee los cambios al arrancar. |

## Operar GitFlow y publicar la entrega

1. Con un issue abierto, usa **Actions → Crear rama de trabajo → Run workflow** en `develop`. Indica el tipo, número y una descripción corta como `tablero-de-pistas`. La acción crea una referencia nueva desde la punta de `develop`. Si ya existe, la operación falla y conserva la rama anterior.
2. Para trabajar en esa rama usa `git fetch origin` y `git switch --track origin/feature/87-tablero-de-pistas` sustituyendo el nombre por el que imprimió Actions. Abre un PR hacia `develop` y solicita la revisión cruzada. El workflow de asignación añade al autor si el PR llega sin asignados.
3. Los trabajos obligatorios son `entorno` y `pruebas`. Cubren Compose, Prolog, Python, persistencia, HTTP y empaquetado. Para simular la release sin conectar a GitHub ejecuta `bash tests/qa/entrega.sh`. Se ensayan la creación, la repetición, un cambio de punta, una rama indebida, una versión inválida y un paquete alterado.
4. Una vez integrado el alcance, revisa el último SHA del PR de `develop` hacia `main`. Pasa el borrador a revisión y obtén la aprobación y ambos controles sobre los cambios finales. El equipo usa directamente ese PR para la entrega según [las convenciones](convenciones.md).
5. El push a `main` con `HEROKU_DEPLOY_ENABLED=true` vuelve a probar la imagen. El artefacto `heroku-image` conserva durante tres días el archivo Docker y su SHA-256. El trabajo `desplegar` verifica la suma, el digest publicado, el dyno y la prueba HTTP pública. La clave de Heroku solo se entrega al paso de publicación.
6. Tras el éxito de Heroku, `entrega` vuelve a verificar el archivo y la punta de `main`. Crea el tag y la GitHub Release sobre el SHA desplegado. Para esta corrección, la versión predeterminada es `v1.0.1`. Adjunta `image.tar` y `image.tar.sha256`. Verifica ambos juntos con `sha256sum -c image.tar.sha256` antes de ejecutar `docker load -i image.tar`. La base PostgreSQL y las credenciales de producción se administran por separado.
7. Para otra versión define la variable de Actions `RELEASE_TAG` antes de integrar, por ejemplo `v1.1`. Si el tag apunta a otro commit, se conserva. Con el mismo commit y una publicación existente, solo se adjuntan los archivos faltantes tras comprobar las sumas de los que ya están publicados. Si difieren, se detiene el proceso sin sobrescribirlos. Para reintentar usa el artefacto de la misma ejecución. Si el tag ya existe sin una release publicada, revisa ese tag y cualquier borrador en GitHub antes de reintentar. Si falla solo la release, revisa la ejecución y reintenta el trabajo fallido. El fallo de publicación en GitHub no revierte el dyno.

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
