from app.core.database import get_connection
from app.ingestion.embedder import generate_embeddings
from app.retrieval.vector_store import search_similar_chunks, store_chunks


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


def test_search_similar_chunks():
    document_id = "TEST-SEARCH-001"
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM document_chunks WHERE document_id LIKE 'TEST-%'"
        )

    chunks = [
        "Debit cards usually arrive within 5 to 7 business days.",
        "Customers can apply for a personal loan through the mobile app.",
        "Lost debit cards should be blocked immediately.",
    ]

    embeddings = generate_embeddings(chunks)
    store_chunks(
        document_id=document_id,
        file_name="test_search.md",
        chunks=chunks,
        embeddings=embeddings,
    )
    query = "Where is my debit card? It has not arrived."

    query_embedding = generate_embeddings([query])[0]
    results = search_similar_chunks(query_embedding, limit=3)
    assert results[0]["content"] == (
        "Debit cards usually arrive within 5 to 7 business days."
    )
    distances = [result["distance"] for result in results]

    assert distances == sorted(distances)

    store_chunks(
        document_id=document_id,
        file_name="test_search.md",
        chunks=chunks,
        embeddings=embeddings,
    )
