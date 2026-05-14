from __future__ import annotations

from app.models.schemas import SourceReliability, TrustedSource
from app.utils.text_processor import domain_from_url


TRUSTED_SOURCES = [
    TrustedSource(name="Reuters", domain="reuters.com", category="News agency", reliability_score=92, notes="Global wire service with editorial standards."),
    TrustedSource(name="Associated Press", domain="apnews.com", category="News agency", reliability_score=92, notes="Nonprofit news agency with broad fact-based reporting."),
    TrustedSource(name="BBC", domain="bbc.com", category="Public broadcaster", reliability_score=86, notes="Large public broadcaster; still verify opinion/context pieces."),
    TrustedSource(name="WHO", domain="who.int", category="Health authority", reliability_score=95, notes="Primary global health institution."),
    TrustedSource(name="CDC", domain="cdc.gov", category="Health authority", reliability_score=94, notes="US public health authority."),
    TrustedSource(name="Nature", domain="nature.com", category="Scientific journal", reliability_score=90, notes="Peer-reviewed scientific publishing platform."),
    TrustedSource(name="Science", domain="science.org", category="Scientific journal", reliability_score=90, notes="Peer-reviewed scientific publishing platform."),
    TrustedSource(name="UK Government", domain="gov.uk", category="Government", reliability_score=93, notes="Primary official UK government source."),
    TrustedSource(name="United Nations", domain="un.org", category="International organization", reliability_score=91, notes="Primary source for UN statements and data."),
]


class SourceAnalyzer:
    def list_sources(self) -> list[TrustedSource]:
        return TRUSTED_SOURCES

    def analyze(self, source_url: str | None, content: str) -> SourceReliability:
        domain = domain_from_url(source_url)
        if not domain:
            return SourceReliability(
                source_name="Unknown source",
                domain=None,
                reliability_score=45,
                bias_or_context="Unknown",
                notes="No source URL was provided. Treat the content as unverified until checked against primary or reputable sources.",
            )

        for trusted in TRUSTED_SOURCES:
            if domain.endswith(trusted.domain):
                return SourceReliability(
                    source_name=trusted.name,
                    domain=domain,
                    reliability_score=trusted.reliability_score,
                    bias_or_context=trusted.category,
                    notes=trusted.notes,
                )

        score = 55
        notes = "Source is not in the starter trusted-source registry. Check ownership, editorial policy, author history, corrections policy, and citations."
        if domain.endswith((".gov", ".edu", ".ac.uk")):
            score = 75
            notes = "Institutional domain detected, but the exact source still needs context verification."
        elif any(token in domain for token in ["blog", "forum", "viral", "news24"]):
            score = 42
            notes = "The domain pattern may indicate user-generated or lower-context content. Verify carefully."

        return SourceReliability(
            source_name=domain,
            domain=domain,
            reliability_score=score,
            bias_or_context="Needs review",
            notes=notes,
        )
