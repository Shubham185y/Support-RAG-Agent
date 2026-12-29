
import re

DEFAULT_MAX_DISTANCE = 0.65
MINIMUM_MATCHED_CONCEPTS = 2
MINIMUM_SECURITY_SIGNALS = 2

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "do", "does", "did", "how", "what", "when",
    "where", "why", "who", "can", "could", "should",
    "would", "will", "my", "me", "i", "we", "you",
    "your", "their", "they", "it", "to", "of",
    "in", "on", "for", "and", "or", "but", "if",
    "within", "through", "with", "from", "by",
    "long", "take",
}

CONCEPT_ALIASES = {
    "receive": {
        "receive", "received", "delivery",
        "delivered", "arrive", "arrival",
    },
    "debit": {"debit"},
    "card": {"card", "cards"},
    "lost": {"lost", "stolen", "missing"},
    "unauthorized": {
        "unauthorized", "unrecognized", "suspicious",
    },
    "transaction": {"transaction", "transactions"},
    "report": {"report", "reported", "reporting"},
}

SECURITY_QUERY_TERMS = {
    "protect", "protection", "security",
    "secure", "safeguard",
}
SECURITY_SIGNALS = {
    "password", "passwords",
    "credential", "credentials",
    "otp", "otps",
    "pin",
    "verification", "verified",
    "identity", "authentication",
    "unauthorized", "suspicious",
    "compromised",
    "login", "access",
    "device", "devices",
    "disclose", "share",
    "protect", "protection",
    "security", "secure",
    "report", "reported",
}

SECURITY_ACCOUNT_ANCHORS = {
    "account", "accounts",
    "password", "passwords",
    "credential", "credentials",
    "login", "logins",
    "device", "devices",
}

OTP_PROTECTION_TERMS = {
    "otp", "otps",
    "disclose", "share",
    "password", "passwords",
    "pin",
}

def _extract_body(content: str) -> str:
    """Remove the section heading and document metadata."""

    lines = content.splitlines()

    if lines and re.match(r"^#{1,6}\s+", lines[0]):
        lines = lines[1:]

    metadata_pattern = re.compile(
        r"^\s*\*\*(document id|department|last updated|status):\*\*",
        re.IGNORECASE,
    )

    body_lines = [
        line
        for line in lines
        if not metadata_pattern.match(line.strip())
    ]

    return "\n".join(body_lines).strip()


def _normalize_tokens(text: str) -> set[str]:
    tokens = set(re.findall(r"\b[a-z]+\b", text.lower()))

    normalized = set()

    for token in tokens:
        if token in STOPWORDS:
            continue

        concept = token

        for canonical, aliases in CONCEPT_ALIASES.items():
            if token in aliases:
                concept = canonical
                break

        normalized.add(concept)

    return normalized


def _is_security_query(query: str) -> bool:
    query_tokens = set(re.findall(r"\b[a-z]+\b", query.lower()))

    return bool(query_tokens.intersection(SECURITY_QUERY_TERMS))


def _has_security_evidence(content: str) -> bool:
    """Require concrete customer account-protection evidence."""

    content_tokens = set(re.findall(r"\b[a-z]+\b", content.lower()))

    matched_signals = content_tokens.intersection(SECURITY_SIGNALS)
    matched_anchors = content_tokens.intersection(
        SECURITY_ACCOUNT_ANCHORS
    )

    # Normal account-security guidance.
    has_account_security = (
        len(matched_signals) >= MINIMUM_SECURITY_SIGNALS
        and bool(matched_anchors)
    )

    # OTP-specific protection, such as never disclosing OTPs
    # or entering them only through verified interfaces.
    has_otp_protection = (
        bool(content_tokens.intersection({"otp", "otps"}))
        and bool(
            content_tokens.intersection(
                {"disclose", "share", "never", "verified"}
            )
        )
    )

    return has_account_security or has_otp_protection

def _is_card_payment_context(content: str) -> bool:
    """Identify card-payment content unrelated to online account security."""

    tokens = set(re.findall(r"\b[a-z]+\b", content.lower()))

    payment_terms = {
        "payment", "payments",
        "purchase", "purchases",
        "merchant",
        "transaction", "transactions",
    }

    return "card" in tokens and bool(tokens.intersection(payment_terms))

def _is_relevant_chunk(
    chunk: dict[str, str | int | float],
    query_concepts: set[str],
    max_distance: float,
    security_query: bool,
) -> bool:
    distance = float(chunk["distance"])

    if distance > max_distance:
        return False

    body = _extract_body(str(chunk["content"]))

    if not body:
        return False

    if security_query:
        if _is_card_payment_context(body):
            return False

        return _has_security_evidence(body)

    content_concepts = _normalize_tokens(body)
    matched_concepts = query_concepts.intersection(content_concepts)

    return len(matched_concepts) >= MINIMUM_MATCHED_CONCEPTS

def filter_relevant_context(
    context: list[dict[str, str | int | float]],
    query: str,
    max_distance: float = DEFAULT_MAX_DISTANCE,
) -> list[dict[str, str | int | float]]:
    """Return only chunks that pass the relevance checks."""

    if not context or not query.strip():
        return []

    query_concepts = _normalize_tokens(query)

    if not query_concepts:
        return []

    security_query = _is_security_query(query)

    return [
        chunk
        for chunk in context
        if _is_relevant_chunk(
            chunk,
            query_concepts,
            max_distance,
            security_query,
        )
    ]


def is_relevant_context(
    context: list[dict[str, str | int | float]],
    query: str,
    max_distance: float = DEFAULT_MAX_DISTANCE,
) -> bool:
    """Check whether at least one relevant chunk exists."""

    return bool(filter_relevant_context(context, query, max_distance))
