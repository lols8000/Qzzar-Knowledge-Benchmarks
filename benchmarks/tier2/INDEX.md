# Tier 2 — original campaign records

**New:** [v1.4.1 update](../v1.4.1/README.md), including Codex Tier 2 r1, Neon v7 and offline measurements. Kept separate from the original evidence below.

**216 official attempts + 16 transition canary attempts = 232 recorded cells; 231 complete metering receipts.** All five arithmetic audits passed locally on the received archive. Original campaign records and reviewed receipts are preserved; no inference or evaluator was rerun.

| Campaign | Standalone final | QK final | Complete receipts |
|---|---:|---:|---:|
| [v1.2.1 · 6858d163](campanhas/campanha-tier2-v1.2.1-6858d163/REPORT.md) | 21/36 | 24/36 | 71/72 |
| [v1.3.1 · 17efabe4](campanhas/campanha-tier2-v1.3.1-17efabe4/REPORT.md) | 21/36 | 27/36 | 72/72 |
| [v1.3.2 · 53847b98](campanhas/campanha-tier2-v1.3.2-53847b98/REPORT.md) | 23/36 | 23/36 | 72/72 |
| [v1.3 F1 canary · c3906eac](campanhas/canario-tier2-v1.3-f1-c3906eac/REPORT.md) | 3/4 | 3/4 | 8/8 |
| [v1.3.1 canary · 17efabe4](campanhas/canario-tier2-v1.3.1-17efabe4/REPORT.md) | 2/4 | 3/4 | 8/8 |

Official campaigns contain the same 12 tasks with three repetitions per arm. Pooled official approvals: 65/108 standalone, 74/108 QK; do not pool canaries or treat repeated tasks as independent. The v1.2.1 token comparison uses 35 complete matched pairs, not 36. The latest v1.3.2 experiment had 18/36 QK first-pass approvals and 23/36 after repair; standalone had 23/36 both first-pass and final. Eleven intermediate out-of-scope QK proposals were preserved; zero final out-of-scope outcomes were reported.

## Evidence

- [Original package README (Portuguese)](README.md)
- [Campaign inventory](inventario.json)
- [Frozen case specifications](protocolo/v2/cases/)
- [Open symptoms](protocolo/v2/open_symptoms.json)
- [Upstream repository revisions](protocolo/repositorios.json)
- [Protocol README](protocolo/v2/README.md)
- [Public file checksums](SHA256SUMS)
- [Publication scope and withheld harness sources](PUBLICATION-NOTES.md)

Each campaign directory contains individual cells, summaries, manifest, failure diagnostics, report verification and reviewed receipts. Raw traces, candidate patches, private engine and memory snapshots are absent. The protocol source describes the evaluator but its implementation is withheld pending license confirmation. The 12 task oracles are now public and must not be treated as blind holdouts.

```bash
cd benchmarks/tier2
sha256sum -c SHA256SUMS
python3 verificar_relatorios.py .
```

Checksums cover the public subset, excluding this navigation index. Report audit checks consistency of recorded outcomes, not authenticity or independent reproduction.
