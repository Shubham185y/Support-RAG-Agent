from app.core.database import get_connection


def test_database_connection():
    with get_connection() as connection:
        result = connection.execute("SELECT 1").fetchone()

        assert result == (1,)
