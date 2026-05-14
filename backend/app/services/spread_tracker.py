from __future__ import annotations

import re

from app.models.schemas import SpreadEdge, SpreadNode, SpreadPattern
from app.utils.helpers import clamp


class SpreadTracker:
    def analyze(self, content: str) -> SpreadPattern:
        lowered = content.lower()
        platforms = []
        for platform in ["facebook", "x", "twitter", "tiktok", "youtube", "whatsapp", "telegram", "reddit"]:
            if platform in lowered:
                platforms.append(platform.title())

        share_signals = len(re.findall(r"share|viral|forward|repost|breaking|urgent", lowered))
        url_count = len(re.findall(r"https?://", content))
        virality = clamp(30 + share_signals * 12 + url_count * 5)

        nodes = [
            SpreadNode(id="origin", label="Original post/source", platform="Web", influence=70),
            SpreadNode(id="social", label="Social resharing", platform=platforms[0] if platforms else "Social", influence=virality),
            SpreadNode(id="messaging", label="Private forwarding", platform="Messaging", influence=max(20, virality - 15)),
            SpreadNode(id="audience", label="General audience", platform="Audience", influence=max(15, virality - 25)),
        ]
        edges = [
            SpreadEdge(source="origin", target="social", weight=max(10, virality - 5)),
            SpreadEdge(source="social", target="messaging", weight=max(8, virality - 18)),
            SpreadEdge(source="messaging", target="audience", weight=max(6, virality - 30)),
        ]

        summary = "Potential spread is moderate based on share-language and platform mentions."
        if virality >= 75:
            summary = "Potential spread is high. The content uses strong viral or urgent sharing signals."
        elif virality < 45:
            summary = "Potential spread is low to moderate. Few explicit resharing signals were detected."

        return SpreadPattern(summary=summary, virality_score=virality, nodes=nodes, edges=edges)
