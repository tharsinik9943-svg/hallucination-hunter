import re
from collections import Counter

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "of", "to", "in", "on", "at", "for", "and", "or", "but", "with",
    "as", "by", "from", "that", "this", "it", "its", "than", "then",
    "into", "over", "under", "their", "there", "they", "he", "she",
    "we", "you", "i", "has", "have", "had", "do", "does", "did",
}
NEGATIONS = {"not", "no", "never", "neither", "without", "cannot", "isn't", "aren't"}


def tokens(text: str) -> list[str]:
    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    return [word for word in words if word not in STOP_WORDS and len(word) > 1]


def overlap_score(claim: str, evidence: str) -> float:
    claim_tokens = set(tokens(claim))
    evidence_tokens = set(tokens(evidence))
    if not claim_tokens:
        return 0.0
    return len(claim_tokens & evidence_tokens) / len(claim_tokens)


def verify_claim(claim: str, evidence_items: list[dict]) -> dict:
    ranked = sorted(
        (
            (overlap_score(claim, item["text"]), item)
            for item in evidence_items
        ),
        key=lambda pair: pair[0],
        reverse=True,
    )
    matches = [(score, item) for score, item in ranked if score >= 0.20][:3]

    if not matches:
        verdict = "INSUFFICIENT_EVIDENCE"
        score = 0.0
        explanation = "No sufficiently overlapping evidence was found in the local evidence library."
    else:
        score, best = matches[0]
        claim_neg = bool(set(tokens(claim)) & NEGATIONS)
        evidence_neg = bool(set(tokens(best["text"])) & NEGATIONS)
        if score >= 0.50 and claim_neg != evidence_neg:
            verdict = "CONTRADICTED"
            explanation = "The strongest lexical match contains a different negation signal. Human review is required."
        elif score >= 0.50:
            verdict = "SUPPORTED"
            explanation = "The claim has substantial word overlap with a stored evidence snippet. This is not proof of truth."
        else:
            verdict = "INSUFFICIENT_EVIDENCE"
            explanation = "Some related words were found, but the overlap is too limited for a provisional verdict."

    return {
        "claim": claim,
        "verdict": verdict,
        "overlap_score": round(score, 3),
        "explanation": explanation,
        "evidence": [
            {"id": item["id"], "source": item["source"], "text": item["text"]}
            for _, item in matches
        ],
    }
