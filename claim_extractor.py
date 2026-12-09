import re


def extract_claims(text: str) -> list[str]:
    """Split input into simple sentence-level claims.

    This intentionally uses lightweight punctuation splitting. It is not a
    linguistic claim detector and may split abbreviations or complex prose.
    """
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [part.strip() for part in parts if part.strip()]
