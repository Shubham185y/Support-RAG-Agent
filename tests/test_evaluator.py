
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

    assert len(report["results"]) == 50

    assert 0.0 <= report["average_supported_retrieval_recall"] <= 1.0

    assert 0.0 <= report["average_unsupported_retrieval_handling"] <= 1.0

    assert 0.0 <= report["average_answer_score"] <= 1.0

    delivery_result = next(
    result for result in report["results"]
        if result["question"] == "How long does it take to receive my debit card?"
    )

    unsupported_result = next(
        result for result in report["results"]
        if result["category"] == "unsupported"
    )

    assert delivery_result["retrieval_score"] == 1.0
    assert delivery_result["faithfulness_score"] == 1.0
    assert unsupported_result["retrieval_score"] == 1.0
    assert 0.0 <= report["average_supported_faithfulness"] <= 1.0

    assert all(
        0.0 <= result["faithfulness_score"] <= 1.0
        for result in report["results"]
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
    assert report["average_raw_hit_rate_at_k"] == 0.0
    assert report["average_raw_precision_at_k"] == 0.0
    assert report["average_raw_recall_at_k"] == 0.0
    assert report["average_raw_mrr_at_k"] == 0.0

@patch("evals.evaluator.filter_relevant_context")
@patch("evals.evaluator.generate_answer")
@patch("evals.evaluator.retrieve_context")
@patch(
    "evals.evaluator.EVALUATION_DATASET",
    [
        {
            "question": "How do I report an unauthorized card transaction?",
            "expected_answer": "Report the unauthorized transaction.",
            "expected_document_ids": [
                "DB-CARD-003",
                "DB-CARD-002",
            ],
            "category": "supported",
        }
    ],
)
def test_evaluate_multiple_relevant_documents(
    mock_retrieve,
    mock_generate,
    mock_filter,
):
    mock_retrieve.return_value = [
        {
            "document_id": "DB-CARD-003",
            "file_name": "card_payments_policy.md",
            "chunk_index": 0,
            "content": "Report unauthorized card transactions.",
            "distance": 0.15,
        }
    ]

    mock_filter.return_value = mock_retrieve.return_value

    mock_generate.return_value = (
        "Report unauthorized card transactions to customer support."
    )

    report = evaluate()

    result = report["results"][0]

    assert result["retrieval_score"] == 1.0
    assert result["recall_score"] == 0.5
    assert result["raw_recall_score"] == 0.5