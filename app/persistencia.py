"""
Persistencia en PostgreSQL de las consultas y la bitácora 

Aquí el estado sí sobrevive a reiniciar el contenedor o arrancar otro dyno.

"""

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

_ESQUEMA = (
    """
    CREATE TABLE IF NOT EXISTS consultas (
        consulta_id          SERIAL PRIMARY KEY,
        caso_id              TEXT NOT NULL UNIQUE,
        estado               TEXT NOT NULL DEFAULT 'iniciada',
        diagnostico_usuario  TEXT,
        iniciada_en          TIMESTAMPTZ NOT NULL DEFAULT now(),
        completada_en        TIMESTAMPTZ
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS bitacora (
        id          SERIAL PRIMARY KEY,
        consulta_id INTEGER NOT NULL REFERENCES consultas(consulta_id) ON DELETE CASCADE,
        fecha_hora  TIMESTAMPTZ NOT NULL DEFAULT now(),
        accion      TEXT NOT NULL,
        detalle     TEXT
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_bitacora_consulta ON bitacora (consulta_id, id)",
)


def _normalizar_url(url):
    """Heroku entrega el esquema ``postgres://``; psycopg prefiere ``postgresql://``."""
    if url and url.startswith("postgres://"):
        return "postgresql://" + url[len("postgres://"):]
    return url


def _iso(valor):
    """Convierte un datetime a texto ISO (segundos); deja el resto igual."""
    return valor.isoformat(timespec="seconds") if hasattr(valor, "isoformat") else valor


def _consulta(fila):
    if fila is None:
        return None
    return {
        "consulta_id": fila["consulta_id"],
        "caso_id": fila["caso_id"],
        "estado": fila["estado"],
        "diagnostico_usuario": fila["diagnostico_usuario"],
        "iniciada_en": _iso(fila["iniciada_en"]),
        "completada_en": _iso(fila["completada_en"]),
    }


class RepositorioConsultasPostgres:
    def __init__(self, database_url):
        self._pool = ConnectionPool(
            _normalizar_url(database_url),
            min_size=1,
            max_size=4,
            kwargs={"row_factory": dict_row},
            open=True,
        )
        with self._pool.connection() as con:
            for sentencia in _ESQUEMA:
                con.execute(sentencia)

    def crear(self, caso_id):
        """Inicia (o retoma) la consulta del caso y devuelve su identificador."""
        consulta_id, _ = self.crear_si_no_existe(caso_id)
        return consulta_id

    def crear_si_no_existe(self, caso_id):
        """(consulta_id, creada) de forma atómica: una sola consulta por caso."""
        with self._pool.connection() as con:
            fila = con.execute(
                "INSERT INTO consultas (caso_id) VALUES (%s) "
                "ON CONFLICT (caso_id) DO NOTHING RETURNING consulta_id",
                (caso_id,),
            ).fetchone()
            if fila is not None:
                return fila["consulta_id"], True
            fila = con.execute(
                "SELECT consulta_id FROM consultas WHERE caso_id = %s", (caso_id,)
            ).fetchone()
            return fila["consulta_id"], False

    def obtener(self, consulta_id):
        with self._pool.connection() as con:
            return _consulta(
                con.execute(
                    "SELECT * FROM consultas WHERE consulta_id = %s", (consulta_id,)
                ).fetchone()
            )

    def listar(self):
        with self._pool.connection() as con:
            filas = con.execute(
                "SELECT * FROM consultas ORDER BY consulta_id"
            ).fetchall()
        return [_consulta(f) for f in filas]

    def por_caso(self, caso_id):
        with self._pool.connection() as con:
            return _consulta(
                con.execute(
                    "SELECT * FROM consultas WHERE caso_id = %s", (caso_id,)
                ).fetchone()
            )

    def marcar_completada(self, consulta_id, diagnostico_usuario):
        with self._pool.connection() as con:
            return _consulta(
                con.execute(
                    "UPDATE consultas SET estado = 'completada', "
                    "diagnostico_usuario = %s, completada_en = now() "
                    "WHERE consulta_id = %s RETURNING *",
                    (diagnostico_usuario, consulta_id),
                ).fetchone()
            )

    # --- Bitácora (T3.5) ---------------------------------------------------

    def registrar(self, consulta_id, accion, detalle=None):
        """Añade una entrada a la bitácora si la consulta existe."""
        with self._pool.connection() as con:
            con.execute(
                "INSERT INTO bitacora (consulta_id, accion, detalle) "
                "SELECT %s, %s, %s "
                "WHERE EXISTS (SELECT 1 FROM consultas WHERE consulta_id = %s)",
                (consulta_id, accion, detalle, consulta_id),
            )

    def bitacora(self, consulta_id):
        with self._pool.connection() as con:
            filas = con.execute(
                "SELECT consulta_id, fecha_hora, accion, detalle FROM bitacora "
                "WHERE consulta_id = %s ORDER BY id",
                (consulta_id,),
            ).fetchall()
        return [
            {
                "consulta_id": f["consulta_id"],
                "fecha_hora": _iso(f["fecha_hora"]),
                "accion": f["accion"],
                "detalle": f["detalle"],
            }
            for f in filas
        ]
