
import os

# Raíz del repositorio: el padre del paquete ``app``. En el contenedor es
# /srv/app, por lo que la base de conocimiento queda en /srv/app/prolog/main.pl.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


CLAVE_DE_DESARROLLO = "clave-de-desarrollo-cambiar-en-produccion"

# Heroku define DYNO en cada dyno: sirve para saber que se corre en producción.
EN_PRODUCCION = bool(os.environ.get("DYNO"))


class Config:
    # Contrato de Flask: SECRET_KEY se define por entorno en producción (Heroku).
    # Firma la sesión del administrador: debe ser estable y secreta.
    SECRET_KEY = os.environ.get("SECRET_KEY", CLAVE_DE_DESARROLLO)

    # Sesión del módulo administrativo.
    SESSION_COOKIE_NAME = "logic_detective_sesion"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get(
        "SESSION_COOKIE_SECURE", "1" if EN_PRODUCCION else "0"
    ) == "1"
    PERMANENT_SESSION_LIFETIME = int(os.environ.get("ADMIN_SESION_SEGUNDOS", "28800"))

    # Tamaño máximo de una solicitud (las ediciones son JSON pequeño).
    MAX_CONTENT_LENGTH = 256 * 1024

    # Bloqueo de inicio de sesión: intentos fallidos por IP dentro de una ventana.
    ADMIN_MAX_FALLOS = int(os.environ.get("ADMIN_MAX_FALLOS", "5"))
    ADMIN_VENTANA_SEGUNDOS = int(os.environ.get("ADMIN_VENTANA_SEGUNDOS", "300"))

    # Compose y Heroku proporcionan la conexión de la bitácora.
    DATABASE_URL = os.environ.get("DATABASE_URL")

    # Punto de carga único de la base de conocimiento (lo entrega I2 en T2.1).
    PROLOG_MAIN = os.environ.get(
        "PROLOG_MAIN", os.path.join(BASE_DIR, "prolog", "main.pl")
    )

    # Módulo administrativo (T1.6). Sin ADMIN_PASSWORD el módulo queda
    # deshabilitado; en Compose y en Heroku se define por entorno.
    ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

    # Instantánea de los hechos editados cuando no hay PostgreSQL.
    PROLOG_EXPORT_DIR = os.environ.get("PROLOG_EXPORT_DIR", "/tmp/logic-detective-casos")
    ADMIN_STORE_PATH = os.environ.get(
        "ADMIN_STORE_PATH", os.path.join(BASE_DIR, "data", "admin_hechos.json")
    )
