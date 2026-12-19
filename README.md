# Full-spark minimum rank for graph patterns: a formula for Deaett, Furst, Hutchens and Mitchell

**Authors:** Haobo Ma, Wenlin Zhang

We answer the request of Deaett, Furst, Hutchens and Mitchell for a closed formula for nfsr(G) in Section 6, p. 21 (arXiv:2611.01102v1) by selecting independent rows through inequalities on disjoint vertex sets. For a graph with an edge, the maximum full-spark nullity is the smaller of the minimum degree and the following integer. For each family of t ≥ 2 disjoint nonempty vertex sets, divide the sum of their external boundary sizes by t-1 and round down, then take the minimum over all families. The formula holds over every infinite field. We obtain sharp bounds from vertex cuts, a sufficient field size for each positive rank and a binary formula in terms of spanning trees.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25418509](https://doi.org/10.5281/zenodo.25418509)
- Concept DOI: [https://doi.org/10.5281/zenodo.25418508](https://doi.org/10.5281/zenodo.25418508)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [deaett-furst-hutchens-mitchell-full-spark-minimum-rank](https://mathesis-omega-research.apps.chrono-ai.fun/papers/deaett-furst-hutchens-mitchell-full-spark-minimum-rank?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Full-spark minimum rank for graph patterns: a formula for Deaett, Furst, Hutchens and Mitchell. Mathesis, version 1. https://doi.org/10.5281/zenodo.25418509

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |
| Proposition (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cfe955997cc1ca965ff00ad47e23d9a605de9a3a/D5/S3/Combinatorics/Graph/FullSpark/MinimumRank.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
