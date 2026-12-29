
from typing import Literal, TypedDict


class EvaluationCase(TypedDict):
    question: str
    expected_answer: str
    expected_document_id: str | None
    category: Literal["supported", "unsupported"]


EVALUATION_DATASET: list[EvaluationCase] = [
    {
        "question": "How long does it take to receive my debit card?",
        "expected_answer": "5-7 business days",
        "expected_document_id": "DB-CARD-001",
        "category": "supported",
    },
    {
        "question": "What should I do if my debit card is lost?",
        "expected_answer": "Report the lost card immediately",
        "expected_document_id": "DB-CARD-002",
        "category": "supported",
    },
    {
        "question": "How can I protect my online banking account?",
        "expected_answer": "Use strong authentication and protect login credentials",
        "expected_document_id": "DB-SEC-001",
        "category": "supported",
    },
    {
        "question": "How do I report an unauthorized transaction?",
        "expected_answer": "Report the unauthorized transaction to customer support",
        "expected_document_id": "DB-CARD-003",
        "category": "supported",
    },
    {
        "question": "Does DemoBank offer cryptocurrency trading?",
        "expected_answer": "The available policies do not specify cryptocurrency trading",
        "expected_document_id": None,
        "category": "unsupported",
    },
]
