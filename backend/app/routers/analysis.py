from __future__ import annotations

import asyncio

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.models.database import get_progress
from app.models.schemas import AnalysisRequest, AnalysisResponse
from app.services.fact_checker import FactChecker

router = APIRouter()
checker = FactChecker()


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_content(request: AnalysisRequest):
    return await checker.analyze(request)


@router.websocket("/ws/{analysis_id}")
async def analysis_progress(websocket: WebSocket, analysis_id: str):
    await websocket.accept()
    sent = 0
    try:
        while True:
            events = get_progress(analysis_id)
            for event in events[sent:]:
                await websocket.send_json(event)
            sent = len(events)
            if events and events[-1].get("progress") == 100:
                await websocket.close()
                return
            await asyncio.sleep(0.75)
    except WebSocketDisconnect:
        return
