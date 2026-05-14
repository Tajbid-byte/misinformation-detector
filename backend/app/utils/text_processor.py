from __future__ import annotations

import re
from urllib.parse import urlparse


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text


def split_sentences(text: str) -> list[str]:
    cleaned = clean_text(text)
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [p.strip() for p in parts if len(p.strip()) > 10]


def extract_urls(text: str) -> list[str]:
    return re.findall(r"https?://[^\s)]+", text)


def domain_from_url(url: str | None) -> str | None:
    if not url:
        return None
    parsed = urlparse(str(url))
    host = parsed.netloc.lower().replace("www.", "")
    return host or None


def truncate(text: str, limit: int = 6000) -> str:
    cleaned = clean_text(text)
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[:limit] + "..."
