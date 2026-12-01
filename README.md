# Counterexamples to Banić and Elezović's cyclic-dispersion monotonicities

**Authors:** Haobo Ma, Wenlin Zhang

The two monotonicities proposed in Remark 3.12 of Banić and Elezović's Discrete total variation under the multinomial, Part 5 (arXiv:2611.14735v1, p. 15) fail, as exact occupancy counts show. The earliest failures in draw count occur at two draws for bin-count monotonicity and at three to four draws for sample-size monotonicity. We give the complete two-, three- and four-draw profiles; both the two- and four-draw profiles have their unique maximum at four bins, answering the mode-free question in Remark 3.13 negatively. For every fixed number N>=2 of draws, the variance per draw is a polynomial in 1/n for n>=4, with first terms 4(N-1)/n-4(N-1)(3N-4)/n^2; hence it is strictly decreasing for all sufficiently large bin counts.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24576352](https://doi.org/10.5281/zenodo.24576352)
- Concept DOI: [https://doi.org/10.5281/zenodo.24576351](https://doi.org/10.5281/zenodo.24576351)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [banic-elezovic-2026-cyclic-dispersion-monotonicities](https://mathesis-omega-research.apps.chrono-ai.fun/papers/banic-elezovic-2026-cyclic-dispersion-monotonicities?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counterexamples to Banić and Elezović's cyclic-dispersion monotonicities. Mathesis, version 3. https://doi.org/10.5281/zenodo.24576352

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b40e9bda5e0bbf3faa1874047f612e763c63a2b7/D5/S3/TotalVariation/BanicR312Settlement.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b40e9bda5e0bbf3faa1874047f612e763c63a2b7/D5/S3/TotalVariation/BanicR312Settlement.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b40e9bda5e0bbf3faa1874047f612e763c63a2b7/D5/S3/TotalVariation/BanicR312Settlement.lean) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b40e9bda5e0bbf3faa1874047f612e763c63a2b7/D5/S3/TotalVariation/BanicR312Settlement.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
