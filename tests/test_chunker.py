from app.ingestion.chunker import chunk_text


def test_chunk_text():
    text = "A" * 1000

    chunks = chunk_text(text)

    assert len(chunks) == 3
    assert len(chunks[0]) == 500
    assert len(chunks[1]) == 500
    assert len(chunks[2]) == 200
    assert chunks[0][-100:] == chunks[1][:100]


def test_short_text():
    text = "A" * 200

    chunks = chunk_text(text)

    assert len(chunks) == 1
    assert len(chunks[0]) == 200


def test_empty_text():
    chunks = chunk_text("")

    assert chunks == []


def test_exact_chunk_size():
    text = "A" * 500

    chunks = chunk_text(text)

    assert len(chunks) == 1
    assert len(chunks[0]) == 500
