from __future__ import annotations

from fastapi import APIRouter

from app.models.schemas import TrustedSource
from app.services.source_analyzer import SourceAnalyzer

router = APIRouter()
source_analyzer = SourceAnalyzer()


@router.get("/sources", response_model=list[TrustedSource])
async def list_trusted_sources():
    return source_analyzer.list_sources()
