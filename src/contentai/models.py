"""Domain models (pure dataclasses)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Check:
    name: str
    passed: bool
    score: float  # 0.0 .. 1.0
    detail: str = ""


@dataclass
class SEOReport:
    score: int  # 0 .. 100
    checks: List[Check] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return all(c.passed for c in self.checks)


@dataclass
class ContentBrief:
    topic: str
    audience: str = "general audience"
    tone: str = "professional and friendly"
    keywords: List[str] = field(default_factory=list)
    content_type: str = "product description"  # blog intro, social post, email, ...


@dataclass
class Variant:
    text: str
    seo: Optional[SEOReport] = None
