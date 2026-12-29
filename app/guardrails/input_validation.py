MAX_QUERY_LENGTH = 2000


def validate_query(query: str) -> str:
    """
    Validate and normalize a customer question.
    """

    if not query or not query.strip():
        raise ValueError("Question cannot be empty.")

    query = query.strip()

    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError(f"Question cannot exceed {MAX_QUERY_LENGTH} characters.")

    return query
