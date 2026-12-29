from app.generation.llm import generate_response
from app.generation.prompt import build_prompt
from app.guardrails.input_validation import validate_query
from app.guardrails.retrieval_validation import filter_relevant_context
from app.retrieval.retriever import retrieve_context

FALLBACK_RESPONSE = (
    "I'm sorry, but I couldn't generate a reliable answer. "
    "Please contact DemoBank customer support for assistance."
)


def generate_answer(query: str) -> str:
    query = validate_query(query)

    context = retrieve_context(query, top_k=10)

    context = filter_relevant_context(context, query)

    prompt = build_prompt(query, context)

    answer = generate_response(prompt)

    if not answer or not answer.strip():
        return FALLBACK_RESPONSE

    return answer.strip()
