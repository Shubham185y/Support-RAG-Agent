from app.core.database import get_connection
from app.retrieval.vector_store import store_chunks


def test_store_chunks():
    document_id = "TEST-VECTOR-001"

    chunks = ["First test chunk", "Second test chunk"]

    embeddings = [
        [0.1] * 384,
        [0.2] * 384,
    ]

    store_chunks(
        document_id=document_id,
        file_name="test.md",
        chunks=chunks,
        embeddings=embeddings,
    )

    # Run storage a second time
    store_chunks(
        document_id=document_id,
        file_name="test.md",
        chunks=chunks,
        embeddings=embeddings,
    )

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT chunk_index, content
            FROM document_chunks
            WHERE document_id = %s
            ORDER BY chunk_index
            """,
            (document_id,),
        ).fetchall()

    # Check the stored content
    assert rows == [
        (0, "First test chunk"),
        (1, "Second test chunk"),
    ]

    # Check that no duplicate rows were created
    assert len(rows) == 2
