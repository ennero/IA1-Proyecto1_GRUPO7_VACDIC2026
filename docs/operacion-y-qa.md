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

## Producción en EC2

```text
Navegador → HTTPS :443 → Caddy → app:5000 → data/ (EBS)
GitHub Actions → paquete en S3 privado → Systems Manager → EC2
```

### Preparar los recursos

1. Confirma el plan de AWS, el saldo y la elegibilidad de los recursos. Usa una
   EC2 Linux x86_64 con Docker Engine, Compose v2, AWS CLI v2, SSM Agent,
   Python 3 y `curl`. Registra la instancia como nodo administrado en Systems
   Manager. Publica TCP `80` y `443` en su grupo de seguridad. Administra el
   host con Session Manager. Apunta el DNS a la IPv4 pública o reserva una
   Elastic IP si vas a publicar directamente por dirección IP.
2. Monta el volumen EBS de datos en `/srv/logic-detective` y configura su
   montaje en `/etc/fstab` por UUID. Conserva ese volumen al terminar la
   instancia. Después de comprobar el montaje, crea el directorio de escritura
   con `sudo install -d -o 1000 -g 1000 -m 0750 /srv/logic-detective/data`.
3. Crea un bucket S3 privado en la misma región y mantén el bloqueo de acceso
   público. El prefijo `releases/` almacena los paquetes de despliegue.
   Permite al rol de la EC2 leer esos objetos y usar Systems Manager.
4. Crea el rol de despliegue de GitHub por OIDC. Limita la confianza al
   repositorio `ennero/IA1-Proyecto1_GRUPO7_VACDIC2026`, a `refs/heads/main` y
   a la audiencia `sts.amazonaws.com`. Concede escritura en `releases/`,
   `ssm:SendCommand` sobre `AWS-RunShellScript` y la instancia de producción,
   y `ssm:GetCommandInvocation` para leer el resultado de la orden.
5. Copia [la plantilla de entorno](../deploy/production.env.example) a
   `/etc/logic-detective/production.env` con propietario `root` y modo
   `0600`. Completa `CADDY_SITE` con el dominio o la Elastic IP, sin prefijo
   `https://`. Usa `CADDY_TLS_MODE=ip_tls` para la IP pública y
   `CADDY_TLS_MODE=domain_tls` para un dominio. Genera `APP_SECRET_KEY` con
   `openssl rand -hex 32` y genera el hash administrativo con
   `docker run --rm -it caddy:2.11-alpine caddy hash-password`. Conserva las
   comillas simples alrededor del hash. Comparte la credencial de `admin`
   con el equipo por un canal privado.

### Habilitar y verificar el despliegue

En **Settings → Secrets and variables → Actions → Variables**, define
`AWS_REGION`, `AWS_DEPLOY_ROLE_ARN`, `EC2_INSTANCE_ID`, `EC2_RELEASE_BUCKET`
y `EC2_PUBLIC_URL` (la URL HTTPS del dominio o de la IP pública). Configura
`EC2_DEPLOY_ENABLED=true` cuando el host, el DNS y los permisos estén listos.
El siguiente merge a `main` publicará la imagen probada. Actions vincula el
paquete al SHA de Git y a su suma SHA-256. El script verifica que EBS esté
montado antes de iniciar la aplicación.

Verifica `/health` desde fuera de EC2 y confirma que aparece la pantalla
principal. Prueba el acceso administrativo y completa los recorridos del
equipo. Publica la URL en el README después de verificarla. Coordina con I1
el tag `v1.0` sobre el commit desplegado.

### Recuperar una versión o los datos

Si falla la comprobación de una publicación, la orden SSM intenta volver a
la última versión sana y marca el despliegue como fallido. Los directorios de
versión quedan bajo `/opt/logic-detective/releases`. Para una recuperación
manual por Session Manager, usa el puntero `previous` y vuelve a comprobar la
URL pública.

```bash
release="$(sudo readlink -f /opt/logic-detective/previous)"
revision="$(sudo cat "$release/revision")"
sudo env APP_IMAGE="logic-detective:$revision" docker compose \
  --env-file /etc/logic-detective/production.env \
  -f "$release/compose.yml" up -d --wait --wait-timeout 90
# Sustituye el dominio por la URL pública.
curl --fail https://logic.example.org/health
```

Después de verificar la recuperación manual, actualiza el puntero de la versión
activa con `sudo ln -sfn "$release" /opt/logic-detective/current`. Un cambio de
imagen conserva el contenido de EBS. Para restaurar datos, detén temporalmente
las escrituras y recupera un respaldo de EBS probado.

## Problemas comunes

| Síntoma | Qué revisar |
| --- | --- |
| Faltan `requirements.txt` o `prolog/main.pl` | Actualiza tu rama desde `develop` después de integrar #13 y #37. |
| El contenedor falla al arrancar | Ejecuta `docker compose logs app`. Confirma el valor de `WSGI_APP` y comprueba los permisos de `./data`. |
| HTTPS todavía falla | Comprueba que el DNS apunte a EC2, que respondan los puertos 80 y 443 y revisa los registros de Caddy. |
| La administración solicita credenciales | Usa el usuario `admin` y la contraseña compartida por el equipo. |
| Un cambio desaparece al reiniciar | Confirma el montaje activo de `./data` en local o de EBS en producción y registra cómo se reprodujo. |
