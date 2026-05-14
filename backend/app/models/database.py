from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List

from app.models.schemas import AnalysisResponse

# Simple in-memory storage for MVP/demo.
# Replace with Postgres/Supabase/MongoDB for production.
ANALYSES: Dict[str, AnalysisResponse] = {}
PROGRESS_EVENTS: Dict[str, List[dict]] = {}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def save_analysis(analysis: AnalysisResponse) -> None:
    ANALYSES[analysis.analysis_id] = analysis


def list_analyses() -> list[AnalysisResponse]:
    return list(ANALYSES.values())


def add_progress(analysis_id: str, stage: str, message: str, progress: int) -> None:
    PROGRESS_EVENTS.setdefault(analysis_id, []).append(
        {
            "analysis_id": analysis_id,
            "stage": stage,
            "message": message,
            "progress": progress,
            "timestamp": now_iso(),
        }
    )


def get_progress(analysis_id: str) -> list[dict]:
    return PROGRESS_EVENTS.get(analysis_id, [])
