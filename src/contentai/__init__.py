"""contentai — generate marketing content and score it for SEO/readability.

The analyzer (SEO + readability) is pure-Python and fully tested; only content
generation calls an LLM.
"""
from .models import Check, ContentBrief, SEOReport, Variant
from .readability import flesch_reading_ease
from .seo import analyze

__version__ = "0.1.0"
__all__ = ["Check", "ContentBrief", "SEOReport", "Variant", "flesch_reading_ease", "analyze", "__version__"]
