from openai import OpenAI

from app.core.config import settings

client = OpenAI(
    api_key=settings.free_ai_api_key,
    base_url=settings.free_ai_base_url,
)


def generate_response(prompt: str) -> str:
    """
    Send a prompt to Free.ai and return the generated response.
    """

    response = client.chat.completions.create(
        model=settings.free_ai_model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    content = response.choices[0].message.content

    if content is None:
        raise ValueError("Free.ai returned an empty response.")

    return content