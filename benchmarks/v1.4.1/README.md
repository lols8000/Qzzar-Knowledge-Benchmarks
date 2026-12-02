# QK v1.4.1 — benchmark update

**Research preview · 2 agent campaigns · 117 attempts · separate offline runtime measurements**

These are author-reported results, not independently reproduced. Both campaigns compare standalone, v1.4 and v1.4.1; QK received up to one conditional repair while standalone had zero automatic corrections. The source engine remains proprietary.

[Português](README.pt-BR.md) · [Source inventory](SOURCE-INVENTORY.json) · [Agent CSV](../../data/v1.4.1-agent-metrics.csv) · [Offline CSV](../../data/v1.4.1-offline.csv)

![Agent campaign comparisons](../../assets/v1.4.1-agent-results.svg)

## What changed

v1.4 introduced resident RAM and incremental deterministic overlays; v1.4.1 adds a local Unix-socket IPC daemon. SQLite remains the persistent source of truth. These are architectural descriptions, not a claim that the daemon caused the observed agent outcomes.

## Agent campaigns

| Campaign | Standalone first → final | v1.4 first → final | v1.4.1 first → final | Total tokens change vs standalone |
|---|---:|---:|---:|---:|
| Neon v7 (9 tasks, 3 repeats) | 22 → 22 / 27 | 20 → 27 / 27* | 21 → 27 / 27* | −63.53% |
| Codex Tier 2 r1 (12 tasks, 1 repeat) | 7 → 7 / 12 | 5 → 6 / 12 | 6 → 8 / 12 | −67.74% |

*Neon first-pass assisted counts are inferred by subtracting recorded rescue counts from final approvals, not directly reported first-pass cell records. All three Neon arms passed 27/27 external examples; the standalone approval deficit comes from five scope violations. The Codex sample is r1 only. No inference of statistical superiority is warranted.

![Trade-offs](../../assets/v1.4.1-tradeoffs.svg)

| v1.4.1 vs v1.4 | Neon | Codex |
|---|---:|---:|
| Total tokens | −3.16% | +2.91% |
| Uncached input | +5.53% | −1.00% |
| Weighted token cost | −0.14% | +1.01% |
| Summed session time | +2.54% | +12.01% |

The weighted cost uses uncached/cache/output weights 1/0.25/4; alternative reference cost uses 1/0.1/8. Neither is an invoice. Cache was not controlled. The QK Codex campaign still spends 429,052 of 757,009 tokens (56.7%) in discovery. Werkzeug falls to 2/4 from standalone 4/4; ai-memory is 3/4 vs 1/4; Traccar 3/4 vs 2/4. One intermediate invalid-scope proposal is reported in each assisted Codex arm. Repair policies differ, and the actual daemon utilization in individual sessions is not established by the supplied aggregate records.

## Offline runtime gate (no API tokens)

![Local runtime measurements](../../assets/v1.4.1-runtime.svg)

| Repository | Cold SQLite → median warm IPC | Direct CLI → daemon CLI median |
|---|---:|---:|
| Werkzeug | 1,423.36 → 65.22 ms (21.8×) | 973.00 → 177.41 ms (5.5×) |
| ai-memory | 22,033.50 → 125.88 ms (175.0×) | 9,673.32 → 185.59 ms (52.1×) |
| Traccar | 8,579.84 → 45.19 ms (189.9×) | 3,599.71 → 91.75 ms (39.2×) |

Cold and overlay measurements use one sample per repository; RAM, IPC and CLI medians use three samples. First IPC observations were substantially slower (952.34, 3,082.69 and 514.30 ms). The four tested projections (N1/N2/N3/search) agree by recorded digest before and after flush and with reindexing in all three repositories. CLI hashes agree for all three. This is a bounded microbenchmark, not a 190× acceleration of an entire agent or proof of all graph transitions.

## Original source reports and data

- [Codex Tier 2 r1 report](v1.4.1-codex-tier2-r1/REPORT.md), [summary](v1.4.1-codex-tier2-r1/summary.json), [manifest](v1.4.1-codex-tier2-r1/manifest.json), [offline samples](v1.4.1-codex-tier2-r1/offline-v14-scale.json).
- [Neon v7 report](v1.4.1-neon-v7/REPORT.md), [summary](v1.4.1-neon-v7/summary.json), [sanitized manifest](v1.4.1-neon-v7/manifest-public.json), [task CSV](v1.4.1-neon-v7/task-results.csv), [original report verification](v1.4.1-neon-v7/report-verification.json).

The original Neon report and verification refer to files not distributed here (including cells and failure diagnostics). The verification is historical, not a fresh check of this public subset. The Neon manifest is projected to campaign configuration and engine commit IDs, excluding private source-file hashes and local provenance. The Codex records are aggregate and per-task report data, not individual receipts. All 117 receipts are reported complete by the source; they have not been independently audited here. Source reports retain their original historical v1.3.0 label for 53847b98; the original archived Tier 2 report identifies that same revision as v1.3.2. No old results were changed. The source calls a normalized cost “commercial”; this is not a billing claim.

## Next research step

Complete repeated Tier 2 runs, compare equal repair budgets, add independently defined fact survival and critical-fact survival, and test fresh tasks. The proposed TokenSlim comparison remains a planned pilot, not a completed result.
