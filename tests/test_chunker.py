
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
    assert chunk_text("") == []


def test_exact_chunk_size():
    text = "A" * 500

    chunks = chunk_text(text)

    assert len(chunks) == 1
    assert len(chunks[0]) == 500


def test_markdown_heading_preserved():
    text = (
        "# Policy\n\n"
        "## Password Security\n\n"
        "- Customers should create strong passwords.\n"
        "- Customers must never share passwords.\n\n"
        "## OTP Security\n\n"
        "- Customers must never disclose their OTP."
    )

    chunks = chunk_text(text)

    assert any("## Password Security" in chunk for chunk in chunks)
    assert any("## OTP Security" in chunk for chunk in chunks)


def test_markdown_sections_are_separated():
    text = (
        "## Password Security\n\n"
        "- Create strong passwords.\n\n"
        "## OTP Security\n\n"
        "- Never share your OTP."
    )

    chunks = chunk_text(text)

    password_chunks = [
        chunk for chunk in chunks if "Password Security" in chunk
    ]
    otp_chunks = [
        chunk for chunk in chunks if "OTP Security" in chunk
    ]

    assert len(password_chunks) == 1
    assert len(otp_chunks) == 1
    assert "Never share your OTP" not in password_chunks[0]


def test_markdown_chunks_respect_size():
    text = (
        "## Security Policy\n\n"
        + "\n".join(
            f"- Customers must follow security instruction number {i}."
            for i in range(30)
        )
    )

    chunks = chunk_text(text)

    assert len(chunks) > 1
    assert all(len(chunk) <= 500 for chunk in chunks)
    assert all("## Security Policy" in chunk for chunk in chunks)
