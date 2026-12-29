from app.generation.llm import generate_response


def test_generate_response():
    prompt = "Explain RAG in one sentence."

    response = generate_response(prompt)

    assert isinstance(response, str)
    assert len(response) > 0
