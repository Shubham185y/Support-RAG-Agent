from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_success():
    expected_answer = "Your debit card will arrive within 5-7 business days."

    with patch(
        "app.api.chat.generate_answer",
        return_value=expected_answer,
    ):
        response = client.post(
            "/api/v1/chat",
            json={"question": "How long does debit card delivery take?"},
        )

    assert response.status_code == 200
    assert response.json() == {"answer": expected_answer}


def test_chat_empty_question():
    response = client.post(
        "/api/v1/chat",
        json={"question": "   "},
    )

    assert response.status_code == 422


def test_chat_missing_question():
    response = client.post(
        "/api/v1/chat",
        json={},
    )

    assert response.status_code == 422


def test_chat_generation_error():
    with patch(
        "app.api.chat.generate_answer",
        side_effect=RuntimeError("Ollama unavailable"),
    ):
        response = client.post(
            "/api/v1/chat",
            json={"question": "Hello"},
        )

    assert response.status_code == 500
    assert response.json() == {
        "detail": "An error occurred while generating the response."
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
