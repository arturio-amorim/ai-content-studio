#!/usr/bin/env python
"""Score a piece of marketing copy for SEO + readability — offline, no key.

    python scripts/score.py --keywords "trail running shoes,grip"
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from contentai.seo import analyze  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser(description="SEO/readability score for a text file.")
    ap.add_argument("--file", default=str(ROOT / "data" / "sample_content.txt"))
    ap.add_argument("--keywords", default="trail running shoes,grip")
    args = ap.parse_args()

    text = Path(args.file).read_text(encoding="utf-8")
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    report = analyze(text, keywords)

    print(f"SEO score: {report.score}/100\n")
    for c in report.checks:
        mark = "PASS" if c.passed else "FAIL"
        print(f"  [{mark}] {c.name:<18} {c.detail}")


if __name__ == "__main__":
    main()
