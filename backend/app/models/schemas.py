from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field, HttpUrl


class AnalysisRequest(BaseModel):
    content: str = Field(..., min_length=20, description="News article, social media post, or transcript text.")
    content_type: Literal["article", "social_post", "claim", "transcript"] = "article"
    source_url: Optional[HttpUrl] = None


class ClaimCheck(BaseModel):
    claim: str
    verdict: Literal["supported", "misleading", "false", "unverified", "mixed"]
    confidence: float = Field(..., ge=0, le=1)
    explanation: str
    suggested_verification_sources: list[str] = []


class CredibilityScore(BaseModel):
    overall_score: int = Field(..., ge=0, le=100)
    label: Literal["High", "Medium", "Low", "Very Low"]
    risk_level: Literal["low", "moderate", "high", "critical"]
    reasons: list[str]


class SourceReliability(BaseModel):
    source_name: str
    domain: str | None = None
    reliability_score: int = Field(..., ge=0, le=100)
    bias_or_context: str = "Unknown"
    notes: str = "No detailed source metadata available."


class SpreadNode(BaseModel):
    id: str
    label: str
    platform: str
    influence: int = Field(..., ge=0, le=100)


class SpreadEdge(BaseModel):
    source: str
    target: str
    weight: int = Field(..., ge=1, le=100)


class SpreadPattern(BaseModel):
    summary: str
    virality_score: int = Field(..., ge=0, le=100)
    nodes: list[SpreadNode]
    edges: list[SpreadEdge]


class AnalysisResponse(BaseModel):
    analysis_id: str
    content_type: str
    summary: str
    credibility: CredibilityScore
    claims: list[ClaimCheck]
    source_reliability: SourceReliability
    spread_pattern: SpreadPattern
    recommendations: list[str]
    created_at: str


class TrustedSource(BaseModel):
    name: str
    domain: str
    category: str
    reliability_score: int
    notes: str


class DashboardStats(BaseModel):
    total_analyses: int
    high_risk_items: int
    average_credibility_score: float
    common_verdicts: dict[str, int]
    recent_items: list[AnalysisResponse]
