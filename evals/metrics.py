
import re

DEFAULT_MAX_DISTANCE = 0.5


def hit_rate_at_k(
    retrieved_document_ids: list[str],
    relevant_document_ids: set[str] | list[str],
    k: int = 5,
) -> float:
    """Return 1 if any relevant document appears in the top K results."""

    relevant = set(relevant_document_ids)

    if k <= 0 or not relevant:
        return 0.0

    return float(
        any(doc_id in relevant for doc_id in retrieved_document_ids[:k])
    )


def precision_at_k(
    retrieved_document_ids: list[str],
    relevant_document_ids: set[str] | list[str],
    k: int = 5,
) -> float:
    """Calculate the proportion of top K documents that are relevant."""

    relevant = set(relevant_document_ids)

    if k <= 0 or not relevant:
        return 0.0

    retrieved = retrieved_document_ids[:k]

    relevant_count = sum(
        doc_id in relevant for doc_id in retrieved
    )

    return relevant_count / k


def recall_at_k(
    retrieved_document_ids: list[str],
    relevant_document_ids: set[str] | list[str],
    k: int = 5,
) -> float:
    """Calculate the proportion of relevant documents found in top K."""

    relevant = set(relevant_document_ids)

    if k <= 0 or not relevant:
        return 0.0

    retrieved = set(retrieved_document_ids[:k])

    return len(retrieved.intersection(relevant)) / len(relevant)


def reciprocal_rank_at_k(
    retrieved_document_ids: list[str],
    relevant_document_ids: set[str] | list[str],
    k: int = 5,
) -> float:
    """Return the reciprocal rank of the first relevant document."""

    relevant = set(relevant_document_ids)

    if k <= 0 or not relevant:
        return 0.0

    for rank, document_id in enumerate(
        retrieved_document_ids[:k],
        start=1,
    ):
        if document_id in relevant:
            return 1.0 / rank

    return 0.0


def retrieval_recall_at_k(
    retrieved_document_ids: list[str],
    expected_document_id: str,
) -> float:
    """Backward-compatible wrapper for the original retrieval metric."""

    return hit_rate_at_k(
        retrieved_document_ids,
        [expected_document_id],
    )


def unsupported_retrieval_handling(
    retrieved_context: list[dict[str, str | int | float]],
    max_distance: float = DEFAULT_MAX_DISTANCE,
) -> float:
    """Check whether retrieval avoids sufficiently close matches."""

    if not retrieved_context:
        return 1.0

    has_relevant_context = any(
        float(chunk["distance"]) <= max_distance
        for chunk in retrieved_context
    )

    return float(not has_relevant_context)


def answer_relevance(
    answer: str,
    expected_answer: str,
) -> float:
    """Measure expected-answer keyword overlap."""

    if not answer.strip():
        return 0.0

    expected_words = set(
        re.findall(r"\b[\w-]+\b", expected_answer.lower())
    )
    answer_words = set(
        re.findall(r"\b[\w-]+\b", answer.lower())
    )

    if not expected_words:
        return 0.0

    matching_words = expected_words.intersection(answer_words)

    return len(matching_words) / len(expected_words)


def unsupported_question_handling(answer: str) -> float:
    """Check whether the assistant uses a recognizable refusal phrase."""

    refusal_phrases = [
        "cannot find",
        "not available",
        "don't have enough information",
        "do not have enough information",
        "not specified",
        "unable to confirm",
    ]

    normalized_answer = answer.lower()

    return float(
        any(phrase in normalized_answer for phrase in refusal_phrases)
    )


def faithfulness_score(
    answer_claims: list[str],
    context: str,
    minimum_overlap: float = 0.5,
) -> float:
    """Measure how many answer claims overlap with the supplied context."""

    if not answer_claims:
        return 1.0

    context_words = set(
        re.findall(r"\b[\w-]+\b", context.lower())
    )

    if not context_words:
        return 0.0

    supported_claims = 0

    for claim in answer_claims:
        claim_words = set(
            re.findall(r"\b[\w-]+\b", claim.lower())
        )

        if not claim_words:
            continue

        overlap = len(claim_words.intersection(context_words))
        score = overlap / len(claim_words)

        if score >= minimum_overlap:
            supported_claims += 1

    return supported_claims / len(answer_claims)
