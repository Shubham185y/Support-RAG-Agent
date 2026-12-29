import ollama

from app.core.config import settings

client = ollama.Client(host=settings.ollama_host)


def generate_response(prompt: str) -> str:
    """
    Send a prompt to the configured Ollama model
    and return the generated response.
    """

    response = client.chat(
        model=settings.ollama_model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        options={
            "num_ctx": 2048,
            "num_gpu": 0,
        },
    )

    content = response.message.content

    if content is None:
        raise ValueError("Ollama returned an empty response.")

    return content