"""A measurable SEO/quality analyzer for marketing copy (pure Python).

Turns "does this copy look good?" into a reproducible 0-100 score with
itemised checks — the same idea as evaluating an LLM, applied to content.
"""
from __future__ import annotations

import re
from typing import List, Optional

from .models import Check, SEOReport
from .readability import flesch_reading_ease

_WORD = re.compile(r"[A-Za-z']+")

CTA_PHRASES = [
    "buy now", "shop now", "sign up", "get started", "learn more", "subscribe",
    "try it", "try free", "contact us", "order now", "discover", "start today",
    "join", "download",
]


def _words(text: str) -> List[str]:
    return _WORD.findall(text.lower())


def keyword_density(text: str, keyword: str) -> float:
    """Percentage of words made up by `keyword` occurrences (phrase-aware)."""
    total = len(_words(text))
    if total == 0:
        return 0.0
    kw_words = _words(keyword)
    if not kw_words:
        return 0.0
    occurrences = text.lower().count(keyword.lower())
    return round(occurrences * len(kw_words) / total * 100, 2)


def _clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def analyze(
    text: str,
    keywords: Optional[List[str]] = None,
    *,
    title: Optional[str] = None,
    meta: Optional[str] = None,
    min_words: int = 30,
) -> SEOReport:
    keywords = keywords or []
    checks: List[Check] = []
    word_count = len(_words(text))

    # 1. length
    checks.append(
        Check("word_count", word_count >= min_words, _clamp(word_count / min_words),
              f"{word_count} words (min {min_words})")
    )

    # 2. all keywords present
    lower = text.lower()
    present = [k for k in keywords if k.lower() in lower]
    if keywords:
        frac = len(present) / len(keywords)
        checks.append(Check("keywords_present", frac == 1.0, frac,
                            f"{len(present)}/{len(keywords)} keywords found"))

    # 3. primary keyword density in a healthy band (0.5%-3%)
    if keywords:
        density = keyword_density(text, keywords[0])
        ok = 0.5 <= density <= 3.0
        score = 1.0 if ok else _clamp(1 - abs(density - 1.5) / 3)
        checks.append(Check("keyword_density", ok, score, f"{density}% for '{keywords[0]}'"))

    # 4. readability
    flesch = flesch_reading_ease(text)
    checks.append(Check("readability", flesch >= 50, _clamp(flesch / 100),
                        f"Flesch {flesch}"))

    # 5. call to action
    has_cta = any(p in lower for p in CTA_PHRASES)
    checks.append(Check("has_cta", has_cta, 1.0 if has_cta else 0.0,
                        "CTA found" if has_cta else "no clear CTA"))

    # 6. optional title / meta length
    if title is not None:
        ok = 40 <= len(title) <= 60
        checks.append(Check("title_length", ok, 1.0 if ok else 0.5, f"{len(title)} chars (ideal 40-60)"))
    if meta is not None:
        ok = 110 <= len(meta) <= 160
        checks.append(Check("meta_length", ok, 1.0 if ok else 0.5, f"{len(meta)} chars (ideal 110-160)"))

    overall = round(sum(c.score for c in checks) / len(checks) * 100) if checks else 0
    return SEOReport(score=overall, checks=checks)
