"""Prompt templates for content generation."""
from __future__ import annotations

from .models import ContentBrief

SYSTEM_PROMPT = (
    "You are an expert marketing copywriter and SEO specialist. Write engaging, "
    "on-brand copy that naturally includes the target keywords and ends with a "
    "clear call to action. Never keyword-stuff. Return only the copy."
)


def build_prompt(brief: ContentBrief) -> str:
    keywords = ", ".join(brief.keywords) or "(none)"
    return (
        f"Write a {brief.content_type} about: {brief.topic}\n"
        f"Audience: {brief.audience}\n"
        f"Tone: {brief.tone}\n"
        f"Target keywords (use naturally): {keywords}\n"
        "Include a clear call to action."
    )
