# Operación y QA

## Desarrollo y CI

Sigue la [instalación del README](../README.md#instalación-y-ejecución).
Docker Compose levanta el servicio `app`. En el workflow **CI**, el trabajo
**entorno** valida Compose, la imagen base y los archivos de integración. El
trabajo **pruebas** construye la aplicación y ejecuta las pruebas dentro del
contenedor.

Un PR a `develop` ejecuta **entorno** y omite **pruebas** si los archivos
pendientes también faltan en la rama base. CI falla si el PR elimina alguno
que ya existe en `develop`. Al incorporar los archivos de #13 y #37, CI
ejecuta las pruebas de integración, incluso en borradores. Los PR a `main`
y las publicaciones exigen una aplicación completa.

```bash
docker compose config --quiet
docker compose exec -T app python -m unittest discover -s tests/python -v
docker compose exec -T app swipl -q \
  -g "consult('prolog/main.pl'), consult('tests/prolog/contrato.pl'), run_tests" -t halt
```

Las pruebas iniciales comprueban el contrato de `/health` y las firmas de los
predicados de inferencia. Registra el resultado de un run real de CI y agrega
las verificaciones pendientes en [#25](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/25)
y [#26](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/26).

| Verificación para la entrega | Evidencia esperada |
| --- | --- |
| Caso respiratorio | Identificadores acordados con I2, restricciones acordadas con I1 y resultado esperado documentado. |
| Motor de inferencia | Diez o más consultas con resultados esperados para los tres casos y las 16 inferencias. |
| API y persistencia | Consulta completa, operaciones de administración y recuperación de cambios al recrear el contenedor. |
| Producción | HTTPS válido, `/health` en verde, acceso administrativo autenticado y recorrido completo de cada integrante. |

## Producción en Heroku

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
   Consulta [los requisitos del beneficio estudiantil](https://www.heroku.com/students/).
2. Crea una aplicación [Cedar con el stack `container`](https://devcenter.heroku.com/articles/container-registry-and-runtime).
   Adjunta [Heroku Postgres Essential‑0](https://devcenter.heroku.com/articles/provisioning-heroku-postgres)
   y elige PostgreSQL 18 para igualar Compose. Heroku inyecta `DATABASE_URL` y
   el contenedor escucha el puerto dinámico `PORT`.

   ```bash
   heroku create "$HEROKU_APP_NAME" --stack container
   heroku addons:create heroku-postgresql:essential-0 --app "$HEROKU_APP_NAME" -- --version=18
   heroku pg:wait --app "$HEROKU_APP_NAME"
   ```

3. Configura `SECRET_KEY` en Heroku según el contrato de Flask. Prepara las
   migraciones idempotentes que crean el esquema en el primer arranque.
   Las consultas, la bitácora, los cambios
   administrativos y los hechos editables deben poder recuperarse desde
   PostgreSQL al arrancar otro dyno. Para producción, el cliente de PostgreSQL
   debe exigir TLS. Para desarrollo, Compose proporciona `DATABASE_URL` y un
   volumen de PostgreSQL.
4. Comprueba el acceso al módulo administrativo mediante la autenticación de
   Flask en #6. Prueba que una consulta y una edición administrativa siguen
   presentes después de reiniciar el servicio y que Prolog consume los hechos
   recuperados. Aplica esta prueba también en Heroku antes de publicar la URL.

### Publicar y verificar

En GitHub, define `HEROKU_APP_NAME` como variable de Actions y agrega
`HEROKU_API_KEY` como secreto con acceso a esa app. Activa
`HEROKU_DEPLOY_ENABLED=true` después de comprobar la persistencia y el acceso
administrativo en Compose. Un merge a `main` ejecuta las pruebas, conserva la
imagen probada y publica esa imagen en Docker Manifest V2 Schema 2. Para
reintentar, ejecuta **CI** en Actions con la rama `main`. El flujo comprueba
que el dyno web de la nueva versión esté activo y que `/health` responda por HTTPS.
Tras la primera publicación, confirma el tipo de dyno con
`heroku ps --app "$HEROKU_APP_NAME"` y elige Basic si la cuenta quedó en Eco.
Publica la URL en el README después del recorrido de humo.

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
| Faltan `requirements.txt` o `prolog/main.pl` | Actualiza tu rama desde `develop` después de integrar #13 y #37. |
| El contenedor falla al arrancar | Ejecuta `docker compose logs app`. Confirma el valor de `WSGI_APP` y la conexión indicada en `DATABASE_URL`. |
| HTTPS todavía falla | Usa la URL oficial de Heroku y revisa el estado del dyno, su puerto y sus registros. |
| La administración solicita credenciales | Usa la cuenta de demostración acordada con I1. |
| Un cambio desaparece al reiniciar | Confirma que el módulo persiste en PostgreSQL y que lee los cambios al arrancar. |
