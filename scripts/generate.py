#!/usr/bin/env python
"""Generate marketing copy variants and rank them by SEO score (needs a key).

    python scripts/generate.py --topic "a grippy trail running shoe" \
        --keywords "trail running shoes,grip" --type "product description" -n 2
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from contentai.models import ContentBrief  # noqa: E402
from contentai.pipeline import ContentStudio  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate + rank marketing copy.")
    ap.add_argument("--topic", required=True)
    ap.add_argument("--keywords", default="")
    ap.add_argument("--type", default="product description", dest="content_type")
    ap.add_argument("--audience", default="general audience")
    ap.add_argument("--tone", default="professional and friendly")
    ap.add_argument("-n", type=int, default=2)
    args = ap.parse_args()

    brief = ContentBrief(
        topic=args.topic,
        audience=args.audience,
        tone=args.tone,
        keywords=[k.strip() for k in args.keywords.split(",") if k.strip()],
        content_type=args.content_type,
    )
    variants = ContentStudio().create(brief, n=args.n)

    for i, v in enumerate(variants, 1):
        print(f"=== Variant {i} — SEO {v.seo.score}/100 ===")
        print(v.text)
        print()
    print(f"Winner: Variant 1 (SEO {variants[0].seo.score}/100)")


if __name__ == "__main__":
    main()
