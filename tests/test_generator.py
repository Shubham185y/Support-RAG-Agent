from unittest.mock import patch

import pytest

from app.generation.generator import (
    FALLBACK_RESPONSE,
    generate_answer,
)


def test_generate_answer():
    query = "How long does card delivery take?"

    mock_context = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Debit cards are delivered within 5-7 business days.",
            "distance": 0.15,
        }
    ]

    expected_answer = "Your debit card will be delivered within 5-7 business days."

    with (
        patch(
            "app.generation.generator.retrieve_context",
            return_value=mock_context,
        ) as mock_retriever,
        patch(
            "app.generation.generator.generate_response",
            return_value=expected_answer,
        ) as mock_llm,
    ):
        answer = generate_answer(query)

    assert answer == expected_answer
    mock_retriever.assert_called_once_with(query, top_k=10)
    mock_llm.assert_called_once()


def test_generate_answer_rejects_empty_query():
    with pytest.raises(ValueError):
        generate_answer("   ")


@patch("app.generation.generator.generate_response")
@patch("app.generation.generator.retrieve_context")
def test_empty_llm_response(mock_retrieve, mock_generate):
    mock_retrieve.return_value = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Cards arrive within 5-7 business days.",
            "distance": 0.15,
        }
    ]

    mock_generate.return_value = "   "

    answer = generate_answer("When will my card arrive?")

    assert answer == FALLBACK_RESPONSE
