import psycopg

from app.core.config import settings


def get_connection() -> psycopg.Connection:
    return psycopg.connect(settings.database_url)


def test_connection() -> None:
    with get_connection() as connection:
        result = connection.execute("SELECT 1").fetchone()
        print(result)
