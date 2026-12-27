from pgvector.psycopg import register_vector

from app.core.database import get_connection


def create_tables() -> None:
    with get_connection() as connection:
        register_vector(connection)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS document_chunks (
                id SERIAL PRIMARY KEY,
                document_id TEXT NOT NULL,
                file_name TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                content TEXT NOT NULL,
                embedding VECTOR(384) NOT NULL
                UNIQUE (document_id, chunk_index)
            );
        """)


if __name__ == "__main__":
    create_tables()
    print("Database tables created successfully!")
