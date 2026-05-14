from __future__ import annotations

import json
import re
from typing import Any

import httpx

from app.config import get_settings
from app.utils.text_processor import truncate


SYSTEM_PROMPT = """
You are a careful misinformation analysis assistant. Analyze the supplied content without overclaiming.
Return only valid JSON. Do not include Markdown.
Use cautious labels when evidence is insufficient.
Schema:
{
  "summary": "brief neutral summary",
  "claims": [
    {
      "claim": "specific factual claim",
      "verdict": "supported|misleading|false|unverified|mixed",
      "confidence": 0.0,
      "explanation": "why this verdict is appropriate",
      "suggested_verification_sources": ["source name or source type"]
    }
  ],
  "red_flags": ["list of signals such as no source, emotional wording, impossible numbers"],
  "recommended_actions": ["what user should do next"]
}
"""


class GroqService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.endpoint = "https://api.groq.com/openai/v1/chat/completions"

    async def analyze_content(self, content: str, content_type: str) -> dict[str, Any]:
        if not self.settings.groq_api_key:
            return self._fallback_analysis(content)

        payload = {
            "model": self.settings.groq_model,
            "temperature": 0.1,
            "max_tokens": 1600,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"Content type: {content_type}\n\nContent:\n{truncate(content)}",
                },
            ],
            "response_format": {"type": "json_object"},
        }
        headers = {
            "Authorization": f"Bearer {self.settings.groq_api_key}",
            "Content-Type": "application/json",
        }

        try:
            async with httpx.AsyncClient(timeout=45) as client:
                response = await client.post(self.endpoint, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                raw = data["choices"][0]["message"]["content"]
                return self._parse_json(raw)
        except Exception as exc:
            fallback = self._fallback_analysis(content)
            fallback["red_flags"].append(f"Groq analysis unavailable: {exc.__class__.__name__}")
            return fallback

    def _parse_json(self, raw: str) -> dict[str, Any]:
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if match:
                return json.loads(match.group(0))
            raise

    def _fallback_analysis(self, content: str) -> dict[str, Any]:
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", content) if len(s.strip()) > 25]
        claims = []
        for sentence in sentences[:5]:
            verdict = "unverified"
            confidence = 0.45
            explanation = "No AI API key was configured, so this is a cautious heuristic result. Verify with independent trusted sources."
            claims.append(
                {
                    "claim": sentence[:280],
                    "verdict": verdict,
                    "confidence": confidence,
                    "explanation": explanation,
                    "suggested_verification_sources": ["Reuters", "Associated Press", "official government or institutional source"],
                }
            )
        if not claims:
            claims.append(
                {
                    "claim": content[:280],
                    "verdict": "unverified",
                    "confidence": 0.35,
                    "explanation": "The text is too short or unclear for strong claim extraction.",
                    "suggested_verification_sources": ["Primary source", "Fact-checking organization"],
                }
            )

        red_flags = []
        lowered = content.lower()
        if any(word in lowered for word in ["shocking", "secret", "must share", "they don't want you to know", "viral"]):
            red_flags.append("Emotionally charged or viral-style wording detected.")
        if not re.search(r"https?://", content):
            red_flags.append("No external source link found in the submitted text.")

        return {
            "summary": content[:220] + ("..." if len(content) > 220 else ""),
            "claims": claims,
            "red_flags": red_flags,
            "recommended_actions": [
                "Check whether the claim appears in multiple reputable sources.",
                "Look for the original primary source, not only reposts.",
                "Be careful with content using urgent emotional language.",
            ],
        }
