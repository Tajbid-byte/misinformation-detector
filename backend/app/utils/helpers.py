from __future__ import annotations

import hashlib
from datetime import datetime, timezone


def make_analysis_id(content: str) -> str:
    digest = hashlib.sha256(f"{content}{datetime.now(timezone.utc).isoformat()}".encode()).hexdigest()
    return digest[:16]


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def clamp(value: int, minimum: int = 0, maximum: int = 100) -> int:
    return max(minimum, min(maximum, value))
