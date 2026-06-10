from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from core.enums import InputType, Verdict, Stance, SourceStrength

class InputData(BaseModel):
    input_type: InputType
    raw_text: str

class ClaimAnalysis(BaseModel):
    language: str
    main_claim: str
    is_fact_checkable: bool
    reasoning: str
    topic: Optional[str] = None

class SourceEvidence(BaseModel):
    url: str
    title: Optional[str] = None
    domain: Optional[str] = None
    author: Optional[str] = None
    published_at: Optional[str] = None
    extracted_text: Optional[str] = None

    source_type_score: int = 0
    methodology_score: int = 0
    independence_score: int = 0
    recency_score: int = 0
    author_transparency_score: int = 0
    source_score: int = 0

    stance: Stance = Stance.UNKNOWN
    stance_reasoning: Optional[str] = None
    strength: SourceStrength = SourceStrength.WEAK

class VerdictResult(BaseModel):
    verdict: Verdict
    confidence: str
    short_explanation: str
    support_score: int
    refute_score: int
    mixed_score: int
    sources_used: List[SourceEvidence]
    limitations: List[str]