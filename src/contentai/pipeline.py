"""Content studio: generate variants, score each, rank by SEO score."""
from __future__ import annotations

from typing import List, Optional

from .config import Settings, get_settings
from .models import ContentBrief, Variant
from .seo import analyze


class ContentStudio:
    def __init__(self, settings: Optional[Settings] = None):
        self.settings = settings or get_settings()

    def create(self, brief: ContentBrief, n: int = 2) -> List[Variant]:
        from .generate import generate_variants  # lazy: needs an SDK + key

        texts = generate_variants(brief, self.settings, n)
        variants = [Variant(text=t, seo=analyze(t, brief.keywords)) for t in texts]
        variants.sort(key=lambda v: v.seo.score if v.seo else 0, reverse=True)
        return variants
