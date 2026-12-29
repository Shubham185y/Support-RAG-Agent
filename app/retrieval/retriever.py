from app.ingestion.embedder import generate_embeddings
from app.retrieval.vector_store import search_similar_chunks


def retrieve_context(
    query: str,
    top_k: int = 10,
) -> list[dict[str, str | int | float]]:
    """
    Retrieve the most relevant document chunks for a customer query.
    """

    if not query.strip():
        return []

    query_embedding = generate_embeddings([query])[0]

    results = search_similar_chunks(
        query_embedding=query_embedding,
        limit=top_k,
    )

    return results