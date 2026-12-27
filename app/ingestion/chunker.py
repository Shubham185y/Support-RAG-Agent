CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def chunk_text(text: str) -> list[str]:
    start = 0
    end = start + CHUNK_SIZE
    chunks = []
    while start < len(text):
        chunk = text[start:end]
        chunks.append(chunk)
        if end >= len(text):
            break
        start += CHUNK_SIZE - CHUNK_OVERLAP
        end = start + CHUNK_SIZE
    return chunks
