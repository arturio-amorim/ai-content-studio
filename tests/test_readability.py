"""Tests for readability scoring (pure)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from contentai.readability import count_syllables, flesch_reading_ease  # noqa: E402


def test_count_syllables():
    assert count_syllables("cat") == 1
    assert count_syllables("hello") == 2
    assert count_syllables("beautiful") == 3
    assert count_syllables("a") == 1
    assert count_syllables("") == 0


def test_simpler_text_scores_higher():
    simple = "The cat sat on the mat. The dog ran fast."
    complex_ = "Utilization of sophisticated methodologies necessitates comprehensive evaluation."
    assert flesch_reading_ease(simple) > flesch_reading_ease(complex_)


def test_empty_text_is_zero():
    assert flesch_reading_ease("") == 0.0
    assert flesch_reading_ease("   ") == 0.0
