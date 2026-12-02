<div align="center">

# Qzzar-Knowledge (QK)

**Structural Context Engineering for AI Coding Agents**

Public benchmark evidence · Research preview · Proprietary engine

[Latest v1.4.1](benchmarks/v1.4.1/README.md) · [Results](#results) · [Methodology](METHODOLOGY.md) · [Data](data/) · [Original Tier 2 records](benchmarks/tier2/INDEX.md) · [Limitations](LIMITATIONS.md) · [Português](README.pt-BR.md)

![QK v1.4.1 agent campaign results](assets/v1.4.1-agent-results.svg)

</div>

## What is QK?

Qzzar-Knowledge is an independent research and engineering project that supplies AI coding agents with repository-aware context, persistent knowledge and implementation controls. Its hypothesis is that structural context and deterministic verification can reduce redundant model processing while preserving or improving task outcomes.

The model generates proposals; external mechanisms provide context and verify supported constraints. This repository publishes experimental evidence, **not the proprietary QK engine**.

## Latest release — v1.4.1

Two new agent campaigns (117 attempts across three arms) and a separate offline runtime gate. See the [complete visual report](benchmarks/v1.4.1/README.md) and [Portuguese version](benchmarks/v1.4.1/README.pt-BR.md).

| Metric | Neon v7 | Codex Tier 2 r1 |
|---|---:|---:|
| Standalone → QK final approvals | 22/27 → 27/27 | 7/12 → 8/12 |
| Total tokens | −63.53% | −67.74% |
| Uncached input | −28.04% | +19.96% |
| Weighted token cost (1/.25/4) | −48.15% | −46.10% |
| Summed session time | −29.39% | +37.07% |
| Final scope violations | 5 → 0 | 4 → 0 |

![Efficiency trade-offs](assets/v1.4.1-tradeoffs.svg)

Neon external examples passed 27/27 in all arms. The QK arms could repair while standalone had no automatic repair. Codex first-pass approvals were 6/12 with QK and 7/12 standalone; the new sample has one repetition per task. These are aggregate author-reported results, not independent validation.

![Offline local runtime](assets/v1.4.1-runtime.svg)

Local warm IPC vs cold SQLite ranges from 21.8× to 189.9× on the three measured projects. These are operation-specific microbenchmarks, not end-to-end agent speedups. Warm medians use three samples; cold/overlay use one. Full details, including first-call latency and evidence limitations, are in the [v1.4.1 report](benchmarks/v1.4.1/README.md).

## Results

Internal, author-reported experiments. These results have not been independently replicated.

| Evaluation | Standalone agent | With QK | Total token reduction |
|---|---:|---:|---:|
| Codex / Python (v1.0.0) | 114/128 | **126/128** | 70.22% |
| Neon / Python (v1.0.0) | 21/27 | **27/27** | 35.16% |
| Multilingual Tier 1 (v1.2 / v1.3) | 35/36 | **36/36** | 78.68% |
| Multilingual Tier 2 (v1.3.2) | 23/36 | 23/36 | **78.78%** |
| Tier 2 pooled, three historical campaigns | 65/108 | 74/108 | Not reported |
| Neon v7 (v1.4.1) | 22/27 | 27/27 | 63.53% |
| Codex Tier 2 r1 (v1.4.1) | 7/12 | 8/12 | 67.74% |

Tier 1 refers to targeted edits; Tier 2 refers to open-ended symptoms without a file hint. Reported public third-party repositories: Werkzeug (Python), ai-memory (Rust) and Traccar (Java). The pooled row includes v1.3.2, but not the new v1.4.1 r1 sample; it is not additional independent evidence.

### v1.3.2 — Open-ended tasks (53847b98)

| Metric | Standalone Codex | Codex + QK | Change |
|---|---:|---:|---:|
| Valid approvals | 23/36 | 23/36 | Same observed count |
| Total tokens | 9,939,743 | 2,108,914 | −78.78% |
| Cached input | 9,231,488 | 1,336,704 | −85.52% |
| Uncached input | 661,591 | 754,284 | +14.01% |
| Output | 46,664 | 17,926 | −61.58% |
| Final out-of-scope outcomes | 11 | 0 | 11 fewer |
| Summed elapsed time | Reference | +21.84% | Slower |

The QK arm includes discovery, implementation and repair tokens. Equal approval counts do not establish statistical equivalence. Token savings are not monetary savings: a normalized illustration using uncached input, cached input and output weights of 1, 0.1 and 8 yields a 47.33% reduction, not an actual invoice. The frozen protocol uses weights 1, 0.25 and 4 respectively and reports equivalent cost 3,156,119 vs 1,160,164 (−63.24%). Neither weighting is an actual invoice. QK first-pass approvals were 18/36, increasing to 23/36 after repair; standalone first-pass and final were 23/36. Eleven intermediate QK out-of-scope proposals were preserved, with zero final outcomes of that type.

### Negative results matter

An earlier separate 384-attempt study (16 tasks × eight repetitions × three arms) found that a C4.38.1 patch increased valid deliveries from 85 to 107 out of 128, while externally failing applied proposals increased from 11 to 15. Standalone Codex delivered 117/128 valid results. See the [historical data](data/historical-c4.38.1-patch.csv). The later release overview does not establish that all earlier failure modes have been eliminated.

## Inspect the evidence

| Artifact | Purpose |
|---|---|
| [Campaign summary](data/campaign-summary.csv) | Reported release comparisons |
| [v1.4.1 agent metrics](data/v1.4.1-agent-metrics.csv) | Six arms with token categories, approvals and weighted costs |
| [v1.4.1 offline measurements](data/v1.4.1-offline.csv) | Local runtime timings and parity |
| [v1.4.1 source reports](benchmarks/v1.4.1/README.md) | Two new campaigns, source inventory and scope |
| [Tier 2 token totals](data/tier2-v1.3.2.csv) | Exact aggregate counts |
| [Tier 2 project results](data/tier2-projects.csv) | Heterogeneous outcomes by repository |
| [Historical patch campaign](data/historical-c4.38.1-patch.csv) | Earlier results, including failures |
| [Methodology](METHODOLOGY.md) | Protocol and metric definitions |
| [Provenance](PROVENANCE.md) | Sources and missing artifacts |
| [Limitations](LIMITATIONS.md) | Threats to validity |
| [Verification script](analysis/verify.py) | Recompute supported aggregate metrics and check integrity |

```bash
python analysis/verify.py
```

The [Tier 2 evidence release](benchmarks/tier2/INDEX.md) adds original campaign records for 232 cells (231 complete receipts), reviewed per-attempt receipts, frozen task specifications, upstream commits, checksums and report arithmetic verification. It includes 216 official attempts and 16 transition canary attempts. The engine, raw traces, candidate patches and unlicensed harness sources remain private. The original report labels commit 53847b98 as v1.3.2; the earlier overview and initial public post used v1.3.0 for these same metrics. The version label has been corrected without changing the results.

```bash
cd benchmarks/tier2
sha256sum -c SHA256SUMS
python3 verificar_relatorios.py .
```

These checks establish internal consistency of the recorded data, not experimental authenticity or independent reproducibility.

## Research questions

- Can structural context reduce token consumption without sacrificing valid deliveries?
- Can deterministic controls reduce out-of-scope actions without introducing false approvals or false rejections?
- How do outcomes vary across agents, models, effort levels, languages and unseen repositories?
- Which components account for gains, and how do indexing, repair and maintenance affect end-to-end costs?

## Feedback and collaboration

Independent evaluation, methodology criticism, related research and suggestions for held-out tasks are welcome via [GitHub Issues](https://github.com/lols8000/Qzzar-Knowledge-Benchmarks/issues).

QK is an independently developed project. The engine remains private; commercial availability or access is not promised here. See [citation metadata](CITATION.cff) and [rights notice](RIGHTS.md).
