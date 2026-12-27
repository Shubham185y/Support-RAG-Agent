from pgvector.psycopg import register_vector

from app.core.database import get_connection


def store_chunks(
    document_id: str,
    file_name: str,
    chunks: list[str],
    embeddings: list[list[float]],
) -> None:
    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks must match number of embeddings.")

    with get_connection() as connection:
        register_vector(connection)

        for index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings, strict=True)
        ):
            connection.execute(
                """
                INSERT INTO document_chunks
                    (document_id, file_name, chunk_index, content, embedding)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (document_id, chunk_index) DO UPDATE
                SET file_name = EXCLUDED.file_name,
                    content = EXCLUDED.content,
                    embedding = EXCLUDED.embedding
                """,
                (document_id, file_name, index, chunk, embedding),
            )
