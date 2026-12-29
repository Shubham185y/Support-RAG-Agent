
from evals.metrics import (
    answer_relevance,
    retrieval_recall_at_k,
    unsupported_question_handling,
    unsupported_retrieval_handling,
)


def test_retrieval_recall_success():
    assert retrieval_recall_at_k(
        ["DB-CARD-001", "DB-SEC-001"],
        "DB-CARD-001",
    ) == 1.0


def test_retrieval_recall_failure():
    assert retrieval_recall_at_k(
        ["DB-SEC-001"],
        "DB-CARD-001",
    ) == 0.0


def test_unsupported_retrieval_with_no_context():
    assert unsupported_retrieval_handling([]) == 1.0


def test_unsupported_retrieval_with_irrelevant_context():
    context = [
        {"document_id": "DB-FEES-001", "distance": 0.5133},
        {"document_id": "DB-ATM-001", "distance": 0.5359},
    ]

    assert unsupported_retrieval_handling(context) == 1.0


def test_unsupported_retrieval_with_close_match():
    context = [
        {"document_id": "DB-CARD-001", "distance": 0.40},
    ]

    assert unsupported_retrieval_handling(context) == 0.0


def test_answer_relevance():
    score = answer_relevance(
        "Your debit card arrives within 5-7 business days.",
        "5-7 business days",
    )

    assert score == 1.0


def test_empty_answer_relevance():
    assert answer_relevance("", "some expected answer") == 0.0


def test_unsupported_question_handling():
    answer = (
        "I cannot find information about cryptocurrency trading "
        "in the available DemoBank policies."
    )

    assert unsupported_question_handling(answer) == 1.0


def test_unsupported_question_not_handled():
    answer = "DemoBank offers cryptocurrency trading."

    assert unsupported_question_handling(answer) == 0.0


from evals.metrics import (
    hit_rate_at_k,
    precision_at_k,
    recall_at_k,
    reciprocal_rank_at_k,
)


def test_hit_rate_at_k_success():
    assert hit_rate_at_k(
        ["DB-SEC-001", "DB-CARD-001"],
        ["DB-CARD-001"],
        k=2,
    ) == 1.0


def test_hit_rate_at_k_failure():
    assert hit_rate_at_k(
        ["DB-SEC-001", "DB-ATM-001"],
        ["DB-CARD-001"],
        k=2,
    ) == 0.0


def test_precision_at_k():
    assert precision_at_k(
        ["DB-CARD-001", "DB-SEC-001", "DB-ATM-001", "DB-FEES-001"],
        ["DB-CARD-001", "DB-ATM-001"],
        k=4,
    ) == 0.5


def test_recall_at_k():
    assert recall_at_k(
        ["DB-CARD-001", "DB-SEC-001"],
        ["DB-CARD-001", "DB-ATM-001"],
        k=2,
    ) == 0.5


def test_reciprocal_rank_at_k():
    assert reciprocal_rank_at_k(
        ["DB-SEC-001", "DB-CARD-001", "DB-ATM-001"],
        ["DB-CARD-001"],
        k=3,
    ) == 0.5


def test_reciprocal_rank_at_k_not_found():
    assert reciprocal_rank_at_k(
        ["DB-SEC-001", "DB-ATM-001"],
        ["DB-CARD-001"],
        k=2,
    ) == 0.0


from evals.metrics import faithfulness_score


def test_faithfulness_score_all_claims_supported():
    claims = [
        "Debit cards are delivered within 5 to 7 business days.",
        "Customers can request a replacement debit card.",
    ]

    context = """
    Debit cards are delivered within 5 to 7 business days.
    Customers can request a replacement debit card.
    """

    assert faithfulness_score(claims, context) == 1.0


def test_faithfulness_score_unsupported_claim():
    claims = [
        "Debit cards are delivered within 5 to 7 business days.",
        "DemoBank offers cryptocurrency trading.",
    ]

    context = """
    Debit cards are delivered within 5 to 7 business days.
    """

    assert faithfulness_score(claims, context) < 1.0


def test_faithfulness_score_empty_context():
    assert faithfulness_score(
        ["DemoBank offers cryptocurrency trading."],
        "",
    ) == 0.0
