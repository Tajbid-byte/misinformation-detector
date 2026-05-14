from __future__ import annotations

from app.models.schemas import AnalysisRequest, AnalysisResponse, ClaimCheck
from app.models.database import add_progress, save_analysis
from app.services.credibility_scorer import CredibilityScorer
from app.services.groq_service import GroqService
from app.services.source_analyzer import SourceAnalyzer
from app.services.spread_tracker import SpreadTracker
from app.utils.helpers import make_analysis_id, now_iso


class FactChecker:
    def __init__(self) -> None:
        self.groq = GroqService()
        self.source_analyzer = SourceAnalyzer()
        self.spread_tracker = SpreadTracker()
        self.scorer = CredibilityScorer()

    async def analyze(self, request: AnalysisRequest) -> AnalysisResponse:
        analysis_id = make_analysis_id(request.content)
        add_progress(analysis_id, "queued", "Analysis request received.", 10)

        source = self.source_analyzer.analyze(str(request.source_url) if request.source_url else None, request.content)
        add_progress(analysis_id, "source", "Source reliability checked.", 30)

        ai_result = await self.groq.analyze_content(request.content, request.content_type)
        add_progress(analysis_id, "claims", "Claims extracted and checked.", 65)

        claims = [ClaimCheck(**claim) for claim in ai_result.get("claims", [])]
        red_flags = ai_result.get("red_flags", []) or []
        credibility = self.scorer.score(claims, source, red_flags)
        spread = self.spread_tracker.analyze(request.content)
        add_progress(analysis_id, "scoring", "Credibility and spread pattern calculated.", 85)

        response = AnalysisResponse(
            analysis_id=analysis_id,
            content_type=request.content_type,
            summary=ai_result.get("summary", "No summary available."),
            credibility=credibility,
            claims=claims,
            source_reliability=source,
            spread_pattern=spread,
            recommendations=ai_result.get("recommended_actions", []) or [
                "Cross-check this with trusted independent sources.",
                "Look for primary-source documents or direct statements.",
            ],
            created_at=now_iso(),
        )
        save_analysis(response)
        add_progress(analysis_id, "complete", "Analysis complete.", 100)
        return response
