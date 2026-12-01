# Experimental methodology (reported)

The release overview describes standalone and QK-augmented agents, isolated disposable copies of frozen databases per cell, unchanged frozen code and hashes, and separate reporting of one-time preparation. It describes 12 frozen multilingual tasks in Python, Rust and Java, split into targeted Tier 1 and open-ended Tier 2. Each Tier 2 arm has 36 attempts. Reported model labels: gpt-6-luna low (Codex), gemini-4-neon-low (Neon). The separate historical patch study used 16 tasks × eight repetitions × three arms, Luna low, zero automatic corrections and no external ai-memory.

These conditions are author-reported. The Tier 2 evidence release includes frozen task specifications, repository commits, campaign manifests and reviewed receipts. Raw receipts, candidate patches, executable engine and harness sources are not distributed; see the [publication scope](benchmarks/tier2/PUBLICATION-NOTES.md). Repeated attempts are not independent tasks.

## Metrics

- Approved: valid delivery under the campaign rules. The historical report requires delivery, host tests, external examples and valid scope; later exact rules require the frozen evaluator.
- Total tokens = cached input + uncached input + output. Cached input is part of input.
- Reduction = 100 × (1 − QK / baseline).
- Elapsed delta = 100 × (QK / baseline − 1); time refers to summed sessions, not campaign wall clock.
- Final out-of-scope: reported scope violations, not all possible correctness or safety failures.
- Applied external failure: host-authorized application failing external evaluation. Standalone agents have no corresponding host APPLIED state.
- Protocol equivalent cost = uncached input × 1 + cached input × 0.25 + output × 4, as documented in the [frozen protocol](benchmarks/tier2/protocolo/v2/README.md).
- Illustrative weighted cost = uncached input × 1 + cached input × 0.1 + output × 8. Not an actual provider invoice.

## Tier 2 v1.3.2 (53847b98)

The overview reports 72/72 receipts, with QK discovery 1,189,508 tokens, direct implementation 685,510 and repair 233,896, totaling 2,108,914. Final approval: 23/36 each; exact target localization: 27/36 for QK. The same approval count does not establish statistical equivalence. Cache was not controlled in the historical patch study; cache conditions for the later study require full protocol documentation.

## Next evidence release

The [Tier 2 release](benchmarks/tier2/INDEX.md) adds reviewed per-attempt metrics, original task manifests, hashes and failure diagnostics. Future work: publish evaluator sources where licensing permits, additional environment/run-order details and raw evidence where safe; account for bootstrap and maintenance. Distinguish first-pass and repaired trajectories. Preserve historical outcomes and separate future campaigns.
