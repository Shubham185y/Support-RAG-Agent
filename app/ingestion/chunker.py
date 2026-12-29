
import re

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def _split_plain_text(text: str) -> list[str]:
    """Preserve the original character-based chunking behavior."""
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])

        if end >= len(text):
            break

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def _split_long_line(line: str, max_size: int) -> list[str]:
    """Split an oversized line at word boundaries where possible."""
    words = line.split()
    chunks: list[str] = []
    current = ""

    for word in words:
        if len(word) > max_size:
            if current:
                chunks.append(current)
                current = ""

            for start in range(0, len(word), max_size):
                chunks.append(word[start : start + max_size])

            continue

        candidate = f"{current} {word}".strip()

        if len(candidate) <= max_size:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = word

    if current:
        chunks.append(current)

    return chunks


def _chunk_section(section: str) -> list[str]:
    """Keep a Markdown section heading with its content."""
    lines = section.splitlines()

    if not lines:
        return []

    heading = ""
    content_lines = lines

    if re.match(r"^#{1,6}\s+", lines[0]):
        heading = lines[0]
        content_lines = lines[1:]

    prefix = heading
    chunks: list[str] = []
    current_lines: list[str] = []

    def current_text() -> str:
        body = "\n".join(current_lines)
        return f"{prefix}\n{body}".strip() if prefix else body

    def flush() -> None:
        chunk = current_text()
        if chunk:
            chunks.append(chunk)
        current_lines.clear()

    for line in content_lines:
        candidate_lines = current_lines + [line]
        candidate = "\n".join(
            part for part in [prefix, *candidate_lines] if part
        )

        if len(candidate) <= CHUNK_SIZE:
            current_lines.append(line)
            continue

        if current_lines:
            flush()

        available_size = CHUNK_SIZE - len(prefix) - 1 if prefix else CHUNK_SIZE

        if len(line) <= available_size:
            current_lines.append(line)
            continue

        # Split unusually long lines without cutting normal words.
        pieces = _split_long_line(line, max(1, available_size))

        for piece in pieces:
            current_lines.append(piece)
            flush()

    flush()

    return chunks


def chunk_text(text: str) -> list[str]:
    """
    Split plain text using character overlap.

    For Markdown documents, split at section boundaries and preserve
    headings with their content.
    """
    if not text:
        return []

    has_markdown_headings = re.search(r"(?m)^#{1,6}\s+", text)

    if not has_markdown_headings:
        return _split_plain_text(text)

    sections = re.split(r"(?m)(?=^#{1,6}\s+)", text)

    chunks: list[str] = []

    for section in sections:
        if section.strip():
            chunks.extend(_chunk_section(section.strip()))

    return chunks
