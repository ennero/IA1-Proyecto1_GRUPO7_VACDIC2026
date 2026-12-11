
import os

# Raíz del repositorio: el padre del paquete ``app``. En el contenedor es
# /srv/app, por lo que la base de conocimiento queda en /srv/app/prolog/main.pl.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Config:
    # Contrato de Flask: SECRET_KEY se define por entorno en producción (Heroku).
    SECRET_KEY = os.environ.get("SECRET_KEY", "clave-de-desarrollo-cambiar-en-produccion")

    # Compose y Heroku proporcionan la conexión de la bitácora.
    DATABASE_URL = os.environ.get("DATABASE_URL")

    # Punto de carga único de la base de conocimiento (lo entrega I2 en T2.1).
    PROLOG_MAIN = os.environ.get(
        "PROLOG_MAIN", os.path.join(BASE_DIR, "prolog", "main.pl")
    )
