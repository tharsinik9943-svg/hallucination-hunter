from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .claim_extractor import extract_claims
from .evidence_store import add_evidence, load_evidence
from .schemas import EvidenceCreate, VerifyRequest
from .verifier import verify_claim

app = FastAPI(
    title="Hallucination Hunter API",
    description="A prototype evidence-first verification layer for AI-generated claims.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "hallucination-hunter-api"}


@app.get("/api/evidence")
def get_evidence():
    return {"items": load_evidence()}


@app.post("/api/evidence")
def create_evidence(payload: EvidenceCreate):
    return add_evidence(payload.source, payload.text)


@app.post("/api/verify")
def verify(payload: VerifyRequest):
    claims = extract_claims(payload.text)
    if not claims:
        raise HTTPException(status_code=422, detail="No claims could be extracted from the supplied text.")

    evidence_items = load_evidence()
    results = [verify_claim(claim, evidence_items) for claim in claims]
    return {
        "total_claims": len(results),
        "results": results,
        "disclaimer": (
            "Prototype heuristic only. Lexical overlap is not calibrated confidence "
            "and does not establish factual truth. Review sources and verdicts manually."
        ),
    }
