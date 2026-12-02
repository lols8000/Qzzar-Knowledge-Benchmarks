# Provenance

This package transcribes two author-supplied documents:

1. Qzzar-Knowledge (QK) — Evolução, Arquitetura & Benchmarks v1.3.0, HTML release overview (reported main revision 53847b98). Source for release comparisons, Tier 2 token composition and per-project approvals.
2. Comparação completa — Codex puro × c4.38.1(Codex) × c4.38.1-patch, campaign campanha-v2-c4381-patch. Source for historical aggregate counts and host outcomes.

The original HTML and private logs are not redistributed. The reported revision label does not independently establish the execution commit. No engine source, private history, knowledge snapshots or credentials are included.

CSV blanks mean unavailable or inapplicable, not zero. Reported rounded values are preserved in campaign-summary.csv; output reduction recalculated from exact Tier 2 counts is 61.58%, versus 61.59% in the overview. SHA256SUMS, if added in a subsequent release, attests only to file integrity. Future corrections should preserve earlier versions.

## Tier 2 original evidence release — 2026-12-01

Source: author-supplied qk-evidencias-tier2.zip. Its original SHA256SUMS and five campaign arithmetic checks were verified locally. The public subset preserves campaign files and selected protocol artifacts byte for byte and regenerates SHA256SUMS for the distributed subset. See [inventory and scope](benchmarks/tier2/INDEX.md). The original report names the latest campaign v1.3.2 at 53847b98, correcting the v1.3.0 display label previously used for identical metrics. No private engine or full raw agent logs were published. The harness sources and historical backup are held pending license confirmation.

## v1.4.1 evidence update — 2026-12-02

Source: author-authorized private Qzzar-Knowledge repository, documentation commit `fc37a8f4bae11c03560060df3ab70f417add95a2`. [Source inventory](benchmarks/v1.4.1/SOURCE-INVENTORY.json) records the original Git blob hashes. Eight benchmark source files are copied as retrieved; the Neon manifest is a restricted projection, excluding private source-file hashes and local provenance. CSVs and SVGs are derived from the retrieved summaries and offline measurements. Six arm-level token reconciliations, Codex cost formulas, offline medians and recorded parity digests were checked during preparation. No model inference, local runtime benchmark or test suite was rerun. The original Neon verification refers to absent original artifacts and cannot be rerun against this subset. The original Tier 2 evidence release remains unchanged.
