
from unittest.mock import patch

from evals.evaluator import evaluate


@patch("evals.evaluator.generate_answer")
@patch("evals.evaluator.retrieve_context")
def test_evaluate(mock_retrieve, mock_generate):
    mock_retrieve.return_value = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Cards arrive within 5-7 business days.",
            "distance": 0.15,
        }
    ]

    mock_generate.return_value = (
        "Your debit card arrives within 5-7 business days."
    )

    report = evaluate()

    assert len(report["results"]) == 5

    assert 0.0 <= report["average_supported_retrieval_recall"] <= 1.0

    assert 0.0 <= report["average_unsupported_retrieval_handling"] <= 1.0

    assert 0.0 <= report["average_answer_score"] <= 1.0

    # The first question is supported and its expected document is retrieved.
    assert report["results"][0]["retrieval_score"] == 1.0

    # The fifth question is unsupported.
    # The guardrail removes the irrelevant mocked document.
    assert report["results"][4]["retrieval_score"] == 1.0
    assert 0.0 <= report["average_supported_faithfulness"] <= 1.0

    assert (
        0.0
        <= report["results"][0]["faithfulness_score"]
        <= 1.0
    )

    assert (
        report["results"][0]["faithfulness_score"] == 1.0
    )

    mock_generate.assert_called()
    mock_retrieve.assert_called()


@patch("evals.evaluator.EVALUATION_DATASET", [])
def test_evaluate_empty_dataset():
    report = evaluate()

    assert report["results"] == []
    assert report["average_supported_retrieval_recall"] == 0.0
    assert report["average_unsupported_retrieval_handling"] == 0.0
    assert report["average_answer_score"] == 0.0
    assert report["average_supported_faithfulness"] == 0.0
