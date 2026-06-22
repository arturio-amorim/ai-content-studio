# ✍️ AI Content Studio (with SEO scoring)

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![AI](https://img.shields.io/badge/AI-content%20%2B%20measurable%20SEO-orange)

Generate marketing copy with an LLM **and measure it**: a pure-Python
**SEO/readability analyzer** scores every variant 0-100, so A/B variants are
ranked **objectively** instead of by gut feel.

> Multi-domain AI portfolio piece (marketing). Like my other projects, the
> measurable, reliable part — the analyzer — is **pure-Python and fully tested**;
> only generation calls an LLM.

## ✨ Features

- **Content generation** from a brief (topic, audience, tone, keywords, type).
- **SEO analyzer (no key)** — keyword presence + density, Flesch readability,
  CTA detection, word count, optional title/meta length → a 0-100 score.
- **Ranked A/B variants** — generate several, score each, pick the best.
- **Provider-swappable** generation (Claude / OpenAI).

## 🏗️ Architecture

```mermaid
flowchart LR
    B[Brief] --> G["Generate N variants (LLM)"] --> S[SEO analyzer] --> R[Rank] --> W[Winner + report]
```

Details in [`docs/architecture.md`](docs/architecture.md).

## 🚀 Quickstart

```bash
pip install -e .

# 1. Score existing copy — fully offline, no key
python scripts/score.py --keywords "trail running shoes,grip"
```

Output:

```
SEO score: 81/100

  [PASS] word_count         87 words (min 30)
  [PASS] keywords_present   2/2 keywords found
  [FAIL] keyword_density    3.45% for 'trail running shoes'   <- flags over-optimization
  [PASS] readability        Flesch 69.6
  [PASS] has_cta            CTA found
```

```bash
# 2. Generate + rank variants (needs an API key)
cp .env.example .env       # add ANTHROPIC_API_KEY
python scripts/generate.py --topic "a grippy trail running shoe" \
    --keywords "trail running shoes,grip" -n 2
```

## 🗂️ Project structure

```
ai-content-studio/
├── src/contentai/
│   ├── seo.py           # SEO analyzer (scored checks)  ← the core
│   ├── readability.py   # Flesch reading ease
│   ├── generate.py      # LLM content generation
│   ├── templates.py     # prompts
│   └── pipeline.py      # ContentStudio: generate -> score -> rank
├── data/                # sample_content.txt, sample_briefs.json
├── scripts/             # score.py (offline), generate.py (LLM)
└── tests/               # seo + readability, no key
```

## ✅ Tests

```bash
pytest -q     # SEO analyzer + readability — fully offline
```

## 🧭 Roadmap

- [x] SEO/readability analyzer with scored checks (tested)
- [x] LLM generation + ranked A/B variants
- [ ] Brand-voice presets + tone consistency checks
- [ ] Plagiarism / similarity guard across variants
- [ ] Web UI + export to CMS

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Arturio Amorim Sobrinho** — AI/LLM Engineer.
[GitHub](https://github.com/arturio-amorim) · [LinkedIn](https://www.linkedin.com/in/arturio-amorim-33b60736/)
