# Threats to validity

- Internal, author-reported results; no independent replication yet.
- Original Tier 2 cell records, reviewed receipts, frozen tasks and manifests are now included; raw traces, candidate patches, executable evaluator sources and frozen memory seeds remain unavailable. Older campaign summaries are still aggregate transcriptions. Arithmetic verification is not an execution audit.
- Repetitions measure stability on known tasks rather than breadth; third-party repositories do not establish held-out status.
- Equal approval counts do not establish equivalence or non-inferiority. Paired outcomes, task-level uncertainty and predefined margins are needed.
- Scope validity is not semantic correctness or general security. The historical patch campaign includes externally failing applied proposals.
- Tier 2 v1.3.2 uses 14.01% more uncached input and 21.84% more summed elapsed time; output falls 61.58% from exact counts.
- Token reductions are not cost or compute reductions. Provider pricing, cache behavior, local overhead, setup, repair and maintenance matter.
- No component ablation or direct comparison against published competing methods is provided.
- The published case oracles are no longer hidden; future held-out evaluations must use fresh tasks.
- QK Tier 2 v1.3.2 first-pass success was 18/36 vs 23/36 standalone; final approval is 23/36 in both arms after repair. Eleven QK intermediate out-of-scope proposals were preserved.
- The pooled Tier 2 row overlaps the latest campaign. Do not add them as independent samples.
- The proprietary engine is not distributed; full independent reproduction requires controlled access or a reviewed executable.
- No universal claims about correctness, general intelligence, production performance or non-software domains are supported.

## Additional v1.4.1 limitations

- The new 117 attempts comprise two distinct campaigns, not one pool. Codex Tier 2 r1 has one repeat of each of 12 known tasks; Neon has three repeats of nine known tasks. No independent generalization claim.
- Both assisted arms had conditional repair allowances absent in standalone. Neon first-pass counts for QK are inferred from successful repair counts, not directly audited. All Neon arms passed all reported external examples; the approval difference is scope validity.
- Codex v1.4.1 has 6/12 first-pass approvals, 8/12 final, +19.96% uncached input and +37.07% summed time vs standalone. Werkzeug remains a regression (2/4 vs 4/4).
- New raw cells, receipts and full failure diagnostics are not distributed. Original Neon verification hashes are historical, not proof of the sanitized public subset. No causal attribution of agent-session gains to IPC is supported by the aggregate evidence.
- Offline comparisons mix cold and warm states; cold/overlay timings have one sample, warm medians three. First IPC calls were much slower. Digest agreement covers measured projections only. RAM footprint, concurrent load, crash recovery and tail latency require additional tests.
- Fact-survival and TokenSlim shared-protocol comparisons are planned, not measured in these runs.
