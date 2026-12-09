from pydantic import BaseModel, Field


class VerifyRequest(BaseModel):
    text: str = Field(min_length=1, max_length=12000)


class EvidenceCreate(BaseModel):
    source: str = Field(min_length=1, max_length=300)
    text: str = Field(min_length=1, max_length=3000)


class EvidenceItem(BaseModel):
    id: str
    source: str
    text: str


class ClaimResult(BaseModel):
    claim: str
    verdict: str
    overlap_score: float
    explanation: str
    evidence: list[EvidenceItem]


class VerifyResponse(BaseModel):
    total_claims: int
    results: list[ClaimResult]
    disclaimer: str
