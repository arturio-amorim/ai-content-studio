# Architecture

```mermaid
flowchart TD
    B["Content brief<br/>(topic · audience · tone · keywords · type)"] --> G["Generate N variants (LLM)"]
    G --> S["Score each variant<br/>SEO + readability analyzer"]
    S --> R["Rank by score"]
    R --> W["Winner + full report"]

    subgraph Analyzer["SEO analyzer (pure-Python, tested)"]
      C1[keyword presence]
      C2[keyword density 0.5-3%]
      C3[readability Flesch]
      C4[has CTA]
      C5[word count]
      C6[title / meta length]
    end
    S --- Analyzer
```

## The idea: measurable content quality

Most "AI writes your marketing" tools just generate text. This one **scores**
it: every variant gets a reproducible 0-100 SEO/readability report, so you can
**A/B and pick the best objectively** instead of by gut feel — the same
evaluation-first mindset as my [llm-eval-observability](https://github.com/arturio-amorim/llm-eval-observability)
project, applied to content.

## Design choices

- **Analyzer is pure-Python and unit-tested** — keyword density, Flesch
  readability, CTA detection, length checks. No key, deterministic, auditable.
- **Generation is the only LLM step**, and its output is immediately measured.
- **Ranked A/B variants** — generate several, score, sort; the winner is the one
  that actually scores best.
