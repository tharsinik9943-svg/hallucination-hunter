from app.claim_extractor import extract_claims
from app.verifier import overlap_score, verify_claim


def test_extract_claims_splits_sentences():
    assert extract_claims("Earth is a planet. Mars is a planet!") == [
        "Earth is a planet.", "Mars is a planet!"
    ]


def test_overlap_score():
    assert overlap_score("Earth is a planet", "Earth is the third planet") > 0


def test_no_evidence_returns_insufficient():
    result = verify_claim("A completely unrelated claim about zebras.", [])
    assert result["verdict"] == "INSUFFICIENT_EVIDENCE"
