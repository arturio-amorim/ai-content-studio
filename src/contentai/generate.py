"""Content generation via an LLM (needs an API key)."""
from __future__ import annotations

from typing import List

from .config import Settings
from .models import ContentBrief
from .templates import SYSTEM_PROMPT, build_prompt


def generate_variants(brief: ContentBrief, settings: Settings, n: int = 2) -> List[str]:
    prompt = build_prompt(brief)
    # higher temperature + multiple calls => diverse A/B variants
    return [_call(prompt, settings, temperature=0.8) for _ in range(max(1, n))]


def _call(prompt: str, settings: Settings, temperature: float = 0.8) -> str:
    if settings.llm_provider == "anthropic":
        import anthropic

        client = anthropic.Anthropic()
        msg = client.messages.create(
            model=settings.gen_model,
            max_tokens=700,
            temperature=temperature,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(b.text for b in msg.content if b.type == "text").strip()

    from openai import OpenAI

    if settings.llm_provider == "ollama":
        client = OpenAI(base_url=settings.ollama_base_url, api_key="ollama")  # local, free
        model = settings.ollama_model
    else:
        client = OpenAI()
        model = settings.openai_model
    resp = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return (resp.choices[0].message.content or "").strip()
