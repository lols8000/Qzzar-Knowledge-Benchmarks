<div align="center">

# Qzzar-Knowledge (QK)

**Structural Context Engineering for AI Coding Agents**

Public benchmark evidence · Research preview · Proprietary engine

[Results](#results) · [Methodology](METHODOLOGY.md) · [Data](data/) · [Limitations](LIMITATIONS.md) · [Português](README.pt-BR.md)

![Reported Tier 2 token consumption and valid approvals](assets/tier2-results.svg)

</div>

## What is QK?

Qzzar-Knowledge is an independent research and engineering project that supplies AI coding agents with repository-aware context, persistent knowledge and implementation controls. Its hypothesis is that structural context and deterministic verification can reduce redundant model processing while preserving or improving task outcomes.

The model generates proposals; external mechanisms provide context and verify supported constraints. This repository publishes experimental evidence, **not the proprietary QK engine**.

## Results

Internal, author-reported experiments. These results have not been independently replicated.

| Evaluation | Standalone agent | With QK | Total token reduction |
|---|---:|---:|---:|
| Codex / Python (v1.0.0) | 114/128 | **126/128** | 70.22% |
| Neon / Python (v1.0.0) | 21/27 | **27/27** | 35.16% |
| Multilingual Tier 1 (v1.2 / v1.3) | 35/36 | **36/36** | 78.68% |
| Multilingual Tier 2 (v1.3.0) | 23/36 | 23/36 | **78.78%** |
| Tier 2 pooled, three campaigns | 65/108 | 74/108 | Not reported |

Tier 1 refers to targeted edits; Tier 2 refers to open-ended symptoms without a file hint. Reported public third-party repositories: Werkzeug (Python), ai-memory (Rust) and Traccar (Java). The pooled row includes the latest Tier 2 campaign; it is not additional independent evidence.

### v1.3.0 — Open-ended tasks

| Metric | Standalone Codex | Codex + QK | Change |
|---|---:|---:|---:|
| Valid approvals | 23/36 | 23/36 | Same observed count |
| Total tokens | 9,939,743 | 2,108,914 | −78.78% |
| Cached input | 9,231,488 | 1,336,704 | −85.52% |
| Uncached input | 661,591 | 754,284 | +14.01% |
| Output | 46,664 | 17,926 | −61.58% |
| Final out-of-scope outcomes | 11 | 0 | 11 fewer |
| Summed elapsed time | Reference | +21.84% | Slower |

The QK arm includes discovery, implementation and repair tokens. Equal approval counts do not establish statistical equivalence. Token savings are not monetary savings: a normalized illustration using uncached input, cached input and output weights of 1, 0.1 and 8 yields a 47.33% reduction, not an actual invoice. The overview separately reports a 63.24% equivalent-cost metric whose formula was not supplied.

### Negative results matter

An earlier separate 384-attempt study (16 tasks × eight repetitions × three arms) found that a C4.38.1 patch increased valid deliveries from 85 to 107 out of 128, while externally failing applied proposals increased from 11 to 15. Standalone Codex delivered 117/128 valid results. See the [historical data](data/historical-c4.38.1-patch.csv). The later release overview does not establish that all earlier failure modes have been eliminated.

## Inspect the evidence

| Artifact | Purpose |
|---|---|
| [Campaign summary](data/campaign-summary.csv) | Reported release comparisons |
| [Tier 2 token totals](data/tier2-v1.3.0.csv) | Exact aggregate counts |
| [Tier 2 project results](data/tier2-projects.csv) | Heterogeneous outcomes by repository |
| [Historical patch campaign](data/historical-c4.38.1-patch.csv) | Earlier results, including failures |
| [Methodology](METHODOLOGY.md) | Protocol and metric definitions |
| [Provenance](PROVENANCE.md) | Sources and missing artifacts |
| [Limitations](LIMITATIONS.md) | Threats to validity |
| [Verification script](analysis/verify.py) | Recompute supported aggregate metrics and check integrity |

```bash
python analysis/verify.py
```

The initial package contains aggregate transcriptions, not per-attempt receipts, frozen tasks, patches, evaluators or the executable engine. The verification script checks arithmetic and file integrity, not experimental authenticity or independent reproducibility.

## Research questions

- Can structural context reduce token consumption without sacrificing valid deliveries?
- Can deterministic controls reduce out-of-scope actions without introducing false approvals or false rejections?
- How do outcomes vary across agents, models, effort levels, languages and unseen repositories?
- Which components account for gains, and how do indexing, repair and maintenance affect end-to-end costs?

## Feedback and collaboration

Independent evaluation, methodology criticism, related research and suggestions for held-out tasks are welcome via [GitHub Issues](https://github.com/lols8000/Qzzar-Knowledge-Benchmarks/issues).

QK is an independently developed project. The engine remains private; commercial availability or access is not promised here. See [citation metadata](CITATION.cff) and [rights notice](RIGHTS.md).
