# Recognizing extremal systems in Li, Li, and Luo's Problem 5.1 on full character spectra

**Authors:** Haobo Ma, Wenlin Zhang

We extend the arbitrary-field solution of Li, Li, and Luo's Conjecture 1 and Problem 5.1 (arXiv:2610.42006v1, pp. 9 and 24) in the Gemini-produced manuscript posted by Ximing Wang on 30 November 2026 (Theorem 2.2). Over any field, a spanning multiset of n projective points of rank k with a full codimension-r character spectrum exists exactly when n-r+1 < 2^(k-r+1), for 1 ≤ r ≤ k ≤ n. At the largest such size, put d=k-r. We prove that the d+1 characters n-r+1-2^i for 0 ≤ i ≤ d force fullness and a basis with r unit weights and one weight 2^i for each 1 ≤ i ≤ d. For positive d, rank descent identifies a heaviest point whose removal preserves the test. For d ≥ 2 each prescribed character is indispensable.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25656215](https://doi.org/10.5281/zenodo.25656215)
- Concept DOI: [https://doi.org/10.5281/zenodo.25656214](https://doi.org/10.5281/zenodo.25656214)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [li-li-luo-full-projective-character-spectrum](https://mathesis-omega-research.apps.chrono-ai.fun/papers/li-li-luo-full-projective-character-spectrum?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Recognizing extremal systems in Li, Li, and Luo's Problem 5.1 on full character spectra. Mathesis, version 3. https://doi.org/10.5281/zenodo.25656215

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f199baf2b08d99dcdd90af738c76e1e9272a2363/D5/S3/Geometry/FiniteGeometry/LiFullCharacter/FullSpectrumBound.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f199baf2b08d99dcdd90af738c76e1e9272a2363/D5/S3/Geometry/FiniteGeometry/LiFullCharacter/FullSpectrumBound.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f199baf2b08d99dcdd90af738c76e1e9272a2363/D5/S3/Geometry/FiniteGeometry/LiFullCharacter/FullSpectrumBound.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
