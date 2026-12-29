
import pytest

from app.guardrails.input_validation import validate_query
from app.guardrails.retrieval_validation import (
    filter_relevant_context,
    is_relevant_context,
)


def test_validate_query():
    assert validate_query("  Hello  ") == "Hello"


def test_validate_query_empty():
    with pytest.raises(ValueError):
        validate_query("   ")


def test_validate_query_too_long():
    query = "a" * 2001

    with pytest.raises(ValueError):
        validate_query(query)


def test_relevant_context():
    context = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Cards are delivered within 5-7 business days.",
            "distance": 0.15,
        }
    ]

    assert is_relevant_context(
        context,
        "How long does it take to receive my debit card?",
    ) is True


def test_irrelevant_context():
    context = [
        {
            "document_id": "DB-CARD-001",
            "file_name": "card_delivery_policy.md",
            "chunk_index": 0,
            "content": "Cards are delivered within 5-7 business days.",
            "distance": 0.85,
        }
    ]

    assert is_relevant_context(
        context,
        "How long does it take to receive my debit card?",
    ) is False


def test_empty_context():
    assert is_relevant_context(
        [],
        "How long does it take to receive my debit card?",
    ) is False


def test_online_banking_security():
    context = [
        {
            "document_id": "DB-PRIVACY-001",
            "file_name": "privacy_and_data_protection_policy.md",
            "chunk_index": 1,
            "content": (
                "Customers should protect their login credentials "
                "and registered devices. Customers must never share "
                "passwords or OTPs."
            ),
            "distance": 0.5313,
        }
    ]

    assert is_relevant_context(
        context,
        "How can I protect my online banking account?",
    ) is True


def test_cryptocurrency_false_match():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "file_name": "digital_banking_policy.md",
            "chunk_index": 0,
            "content": (
                "Customers can view account balances, review "
                "transaction history, track card delivery, and "
                "manage supported account settings."
            ),
            "distance": 0.4695,
        }
    ]

    assert is_relevant_context(
        context,
        "Does DemoBank offer cryptocurrency trading?",
    ) is False


def test_unrelated_context_with_close_distance():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "file_name": "digital_banking_policy.md",
            "chunk_index": 0,
            "content": (
                "Customers can view account balances and "
                "track card delivery."
            ),
            "distance": 0.40,
        }
    ]

    assert is_relevant_context(
        context,
        "How can I protect my online banking account?",
    ) is False
def test_filter_relevant_context_removes_unrelated_chunks():
    context = [
        {
            "document_id": "DB-CARD-001",
            "content": "Debit cards are delivered within 5-7 business days.",
            "distance": 0.30,
        },
        {
            "document_id": "DB-REFUND-001",
            "content": "Refunds may take up to 7 business days.",
            "distance": 0.40,
        },
    ]

    filtered = filter_relevant_context(
        context,
        "How long does it take to receive my debit card?",
    )

    assert len(filtered) == 1
    assert filtered[0]["document_id"] == "DB-CARD-001"


def test_filter_relevant_context_rejects_unrelated_query():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "content": "Customers can view account balances and track card delivery.",
            "distance": 0.40,
        },
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []


def test_filter_relevant_context_returns_empty_for_no_context():
    assert filter_relevant_context(
        [],
        "How can I protect my account?",
    ) == []

def test_filter_relevant_context_rejects_digital_features_for_security_query():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "content": (
                "Customers can use the DemoBank mobile application "
                "to view account balances, review transaction history, "
                "track card delivery, and request replacement cards."
            ),
            "distance": 0.40,
        },
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []


def test_security_query_rejects_digital_banking_features():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "chunk_index": 4,
            "content": (
                "## 4. Digital Banking Features\n\n"
                "Customers can use the DemoBank mobile application to:\n"
                "- View available account balances.\n"
                "- Review transaction history.\n"
                "- Track card delivery.\n"
                "- Request replacement cards."
            ),
            "distance": 0.40,
        }
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []


def test_security_query_retains_digital_security_requirements():
    context = [
        {
            "document_id": "DB-DIGITAL-001",
            "chunk_index": 6,
            "content": (
                "## 6. Security Requirements\n\n"
                "- Customers should use strong, unique passwords.\n"
                "- Customers should avoid logging in through public "
                "or untrusted devices.\n"
                "- Customers must never disclose OTPs or passwords.\n"
                "- Suspected unauthorized access must be reported immediately."
            ),
            "distance": 0.40,
        }
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert len(filtered) == 1
    assert filtered[0]["document_id"] == "DB-DIGITAL-001"


def test_security_query_rejects_metadata_only_chunk():
    context = [
        {
            "document_id": "DB-SEC-001",
            "chunk_index": 0,
            "content": (
                "# DemoBank — Account Security Policy\n\n"
                "**Document ID:** DB-SEC-001\n"
                "**Department:** Account Security\n"
                "**Last Updated:** December 2026\n"
                "**Status:** Active"
            ),
            "distance": 0.40,
        }
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []

def test_security_query_rejects_online_card_payment_chunk():
    context = [
        {
            "document_id": "DB-CARD-003",
            "content": (
                "## 2. Online Card Payments\n\n"
                "Customers can use their DemoBank debit card "
                "for supported online purchases. Online transactions "
                "may require additional authentication through an "
                "OTP or another approved verification method."
            ),
            "distance": 0.40,
        }
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []


def test_security_query_rejects_employee_data_protection_chunk():
    context = [
        {
            "document_id": "DB-PRIVACY-001",
            "content": (
                "## 1. Customer Data Protection\n\n"
                "DemoBank protects customer information using "
                "approved security controls. Customer information "
                "must only be accessed for legitimate banking and "
                "support purposes. Employees must follow internal "
                "data protection procedures."
            ),
            "distance": 0.40,
        }
    ]

    filtered = filter_relevant_context(
        context,
        "How can I protect my online banking account?",
    )

    assert filtered == []