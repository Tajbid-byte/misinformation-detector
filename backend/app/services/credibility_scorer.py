from __future__ import annotations

from app.models.schemas import ClaimCheck, CredibilityScore, SourceReliability
from app.utils.helpers import clamp


class CredibilityScorer:
    def score(self, claims: list[ClaimCheck], source: SourceReliability, red_flags: list[str]) -> CredibilityScore:
        if not claims:
            base = 45
        else:
            verdict_points = {
                "supported": 18,
                "mixed": 4,
                "unverified": -6,
                "misleading": -18,
                "false": -28,
            }
            base = 60
            for claim in claims:
                base += int(verdict_points.get(claim.verdict, -6) * claim.confidence)
            base = int(base / max(1, len(claims)) + 35)

        source_adjustment = int((source.reliability_score - 50) * 0.35)
        red_flag_penalty = min(25, len(red_flags) * 7)
        final_score = clamp(base + source_adjustment - red_flag_penalty)

        if final_score >= 80:
            label = "High"
            risk = "low"
        elif final_score >= 60:
            label = "Medium"
            risk = "moderate"
        elif final_score >= 35:
            label = "Low"
            risk = "high"
        else:
            label = "Very Low"
            risk = "critical"

        reasons = []
        reasons.append(f"Source reliability score: {source.reliability_score}/100.")
        if red_flags:
            reasons.extend(red_flags[:4])
        verdict_summary = ", ".join(sorted({c.verdict for c in claims})) if claims else "no claims extracted"
        reasons.append(f"Claim verdict mix: {verdict_summary}.")

        return CredibilityScore(
            overall_score=final_score,
            label=label,  # type: ignore[arg-type]
            risk_level=risk,  # type: ignore[arg-type]
            reasons=reasons,
        )
