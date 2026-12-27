from app.retrieval.retriever import retrieve_context


def test_retrieve_context():
    query = "How long does debit card delivery take?"

    results = retrieve_context(query, top_k=3)

    assert len(results) == 3

    assert all("content" in result for result in results)


def test_empty_query():
    results = retrieve_context("   ")

    assert results == []
