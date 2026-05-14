from __future__ import annotations

from collections import Counter

from fastapi import APIRouter

from app.models.database import list_analyses
from app.models.schemas import DashboardStats

router = APIRouter()


@router.get("/dashboard/stats", response_model=DashboardStats)
async def dashboard_stats():
    analyses = list_analyses()
    if not analyses:
        return DashboardStats(
            total_analyses=0,
            high_risk_items=0,
            average_credibility_score=0,
            common_verdicts={},
            recent_items=[],
        )

    high_risk = sum(1 for item in analyses if item.credibility.risk_level in {"high", "critical"})
    avg_score = sum(item.credibility.overall_score for item in analyses) / len(analyses)
    verdicts = Counter(claim.verdict for item in analyses for claim in item.claims)
    recent = sorted(analyses, key=lambda x: x.created_at, reverse=True)[:5]

    return DashboardStats(
        total_analyses=len(analyses),
        high_risk_items=high_risk,
        average_credibility_score=round(avg_score, 2),
        common_verdicts=dict(verdicts),
        recent_items=recent,
    )
