import pytest

from app.generation.prompt import build_prompt


def test_build_prompt_includes_query_and_context():
    query = "How long does card delivery take?"

    context = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Debit cards are delivered within 5-7 business days.",
            "distance": 0.15,
        }
    ]

    prompt = build_prompt(query, context)

    assert query in prompt
    assert "DB-CARD-001" in prompt
    assert "5-7 business days" in prompt
    assert "ONLY" in prompt


def test_build_prompt_without_context():
    query = "What is the interest rate?"

    prompt = build_prompt(query, [])

    assert query in prompt
    assert "cannot find enough information" in prompt
    assert "Do not guess" in prompt


def test_build_prompt_rejects_empty_query():
    with pytest.raises(ValueError):
        build_prompt("   ", [])
        
def test_build_prompt_prevents_unsupported_claims():
    prompt = build_prompt(
        "Does DemoBank offer cryptocurrency trading?",
        [
            {
                "document_id": "DB-CARD-001",
                "file_name": "card_delivery_policy.md",
                "content": "Debit cards are delivered within 5-7 business days.",
            }
        ],
    )

    assert "Never invent" in prompt
    assert "Do not use general knowledge" in prompt
    assert "explicitly establish it" in prompt