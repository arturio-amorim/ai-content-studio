"""Tests for the SEO analyzer (pure, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from contentai.seo import analyze, keyword_density  # noqa: E402

GOOD_COPY = (
    "Our trail running shoes give you grip on any terrain. Lightweight and "
    "comfortable, these shoes keep you fast on long runs. Shop now and feel the "
    "difference on your next trail."
)


def test_keyword_density_basic():
    assert keyword_density("the cat sat on the mat", "cat") == round(1 / 6 * 100, 2)
    assert keyword_density("", "cat") == 0.0


def test_analyze_returns_score_in_range():
    report = analyze(GOOD_COPY, ["trail running shoes"])
    assert 0 <= report.score <= 100
    assert report.checks


def test_keywords_present_check():
    ok = analyze("buy our trail running shoes now", ["trail running shoes"])
    assert any(c.name == "keywords_present" and c.passed for c in ok.checks)
    missing = analyze("a plain sentence with no target", ["unicorn saddle"])
    assert any(c.name == "keywords_present" and not c.passed for c in missing.checks)


def test_cta_detection():
    with_cta = analyze("Great product. Shop now!", [])
    assert any(c.name == "has_cta" and c.passed for c in with_cta.checks)
    without = analyze("Just a neutral description of a thing.", [])
    assert any(c.name == "has_cta" and not c.passed for c in without.checks)


def test_title_and_meta_length_checks():
    report = analyze(GOOD_COPY, ["trail running shoes"], title="x" * 50, meta="y" * 130)
    names = {c.name: c.passed for c in report.checks}
    assert names.get("title_length") is True
    assert names.get("meta_length") is True


def test_good_copy_scores_well():
    report = analyze(GOOD_COPY, ["trail running shoes"])
    assert report.score >= 60
