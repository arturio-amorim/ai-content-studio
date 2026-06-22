"""Readability scoring (pure Python) — Flesch Reading Ease."""
from __future__ import annotations

import re

_WORD = re.compile(r"[A-Za-z']+")
_SENT = re.compile(r"[.!?]+")
_VOWELS = re.compile(r"[aeiouy]+")


def count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = _VOWELS.findall(w)
    count = len(groups)
    if w.endswith("e") and count > 1:  # rough silent-e adjustment
        count -= 1
    return max(1, count)


def flesch_reading_ease(text: str) -> float:
    """Higher = easier. ~60-70 is plain English; <30 is very hard."""
    sentences = [s for s in _SENT.split(text) if s.strip()]
    words = _WORD.findall(text)
    if not sentences or not words:
        return 0.0
    syllables = sum(count_syllables(w) for w in words)
    words_per_sentence = len(words) / len(sentences)
    syllables_per_word = syllables / len(words)
    score = 206.835 - 1.015 * words_per_sentence - 84.6 * syllables_per_word
    return round(score, 1)
