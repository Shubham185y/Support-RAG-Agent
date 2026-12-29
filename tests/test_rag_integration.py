from app.generation.generator import generate_answer


def test_card_delivery_question():
    answer = generate_answer("How long does it take to receive my debit card?")

    print("\nGenerated answer:", answer)

    assert isinstance(answer, str)
    assert len(answer) > 0
    assert "5" in answer or "7" in answer


def test_unsupported_question():
    answer = generate_answer("Does DemoBank offer cryptocurrency trading?")

    print("\nGenerated answer:", answer)

    assert isinstance(answer, str)
    assert len(answer) > 0
