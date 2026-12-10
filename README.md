# Understanding the Riemann Hypothesis Proof

> **To see the results, [click on this site](https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/).** The site is rendered from the content in this repository.

A human-readable account of a Lean 4 proof whose root theorem is Mathlib's `RiemannHypothesis`.
The proof is Levent Alpöge's, with Claude: it was released at <https://alpo.ge> with the note
<https://alpo.ge/remark.pdf>. We work from its compact version, `grh-compact` in
[lsernau/grh-lean](https://github.com/lsernau/grh-lean). This repository takes the main argument of that Lean
proof (`src/New`) apart into 113 theorems, one per section (3 known results are
cited inside their sections), with 179 propositions and 713 lemmas — pieces that a reader with a
graduate background can take in one at a time — and gives each theorem a short explanation, a
precise proof in ordinary mathematical language, and its original Lean code, unchanged. The
background library `src/Lib` is cited, not translated or re-proved.

## How to read it

1. The Proof Roadmap ([site](https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/overview.html), also [GUIDE.md](GUIDE.md)): the statement, the route of the proof, the key tricks.
2. The Proof Breakdown ([site](https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/), mobile version: [fork site](https://neneko046.github.io/Understanding-the-Riemann-Hypothesis-Proof/) (after deployment)) — the tree of theorems with the
   explanation of every theorem, its propositions and the definitions at hand.
3. The Full Proof ([HTML](https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/journal.html)) — the proof written as a concise journal-style paper.
4. [long_paper.md](long_paper.md) — the Detailed Proof in Human Language, a precise translation of
   the Lean proof into mathematics ([HTML](https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/long_paper.html)): one section per theorem,
   Appendix A for propositions, lemmas and cited results, Appendix D for the 1,368 definitions.
5. [units/](units/) — one folder per theorem, nested like the Detailed Proof's sections: `README.md`
   (explanation), `paper.md` (the theorem's section of the Detailed Proof), and its Lean code.

## What was checked

- Every declaration of the original Lean project appears exactly once in this repository, byte for
  byte; only `import` lines and scope lines were generated (see [BUILD_REPORT.md](BUILD_REPORT.md)).
  The reorganised project builds, and `#print axioms riemannHypothesis` reports only `propext`,
  `Classical.choice` and `Quot.sound`.
- Every theorem's proof was rebuilt in Lean from the written mathematics (a proof of the theorem's
  statement that uses only the results the text cites) and compiles: 112 own rebuilds,
  and §3.1.1.1.3.4, split off a checked theorem later, is covered by its rebuild. 3
  known results (Behrend 1946, Labesse 2011, Katz 1978) are cited, not re-proved. The rebuilds are largely independent of
  the original proofs (106 of 112 share no non-trivial proof line with them).
- Every precise statement in the Detailed Proof was re-checked clause by clause against its Lean
  statement.
- In the receiver test, a reader model in a fresh read-only session saw only each theorem's
  precise statement, its core idea (one short paragraph), and the precise statements of its child
  units and of the named results the core idea cites; it saw no definitions, proof, outline or
  lemma library, and sketched the proof. A separate judge compared each sketch with the reference proof.
  Reader and judge are both GPT-6.2 Sol. Of the 113 sketches, 113 were
  sufficient, 0 partial, and 0 insufficient.
- The original Lean development was rechecked by independent kernels: nanoda checked 209,630
  declarations with no type errors, and leanchecker replayed 794 modules.
- Detected Issues in the Original Proof ([ORIGINAL_PROOF_ISSUES.md](ORIGINAL_PROOF_ISSUES.md)): the
  original proof compiles and was independently rechecked, and no logical errors were found. We
  detected 32 issues in five categories, places where a name or docstring reads
  differently from what the Lean code states; 6 are load-bearing (the
  argument relies on the point where they differ). None affects correctness; the fixes given there
  are suggestions.

## Re-proved from the explanation

Each theorem's proof was rebuilt in Lean from the human-language text (the 112 own
rebuilds listed above): `units/**/reconstructed/` holds the rebuilt proof (`reconstructed.lean`) and
a proof that its statement is equivalent to the original Lean statement (`fidelity.lean`).
`lake build Reconstructed` checks them all against the reorganised library and prints their axioms.

## Layout

- `units/` — the tree of theorems. Folders are named by the theorem's number in the Detailed Proof and a
  slug (`2_short-forms` holds Theorem 2, *Short forms*); a known result cited inside a section sits in
  that section's `cited/` folder. In each theorem's folder: `README.md`, `paper.md`, `Proof.lean`
  (the theorem's own original Lean code; `Proof_2.lean`, ... when split), `support/` (original
  declarations used only inside this theorem's subtree, placed at their most specific common
  section, by original file), and `reconstructed/` (the proof rebuilt from the text, and its
  fidelity proof).
- `Lib/` — the background library of the original project, unchanged.
- `library/` — the library of propositions, lemmas and cited results (Appendix A entries with their
  statements and code locations) and the definitions.
- `long_paper.md` (the Detailed Proof in Human Language), `GUIDE.md` (the Proof Roadmap), `ORIGINAL_PROOF_ISSUES.md`,
  `web/` (mobile reader source assets); the published site is assembled by GitHub Actions from a pinned upstream snapshot. See [MOBILE_READER.md](MOBILE_READER.md).
- `index.tsv` — every Lean declaration → its file and line here and in the original project;
  `units.tsv` — every theorem → section, label, folder.
- `tools/` — the scripts that regenerate this layout from the sources.
- The other intermediate material of each theorem (decomposition plans, drafts, summary checks,
  Lean reports, raw logs) is distributed separately as a release asset; each theorem's README names
  its folder there.

## Building

Lean v4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` (set in `lean-toolchain` and
`lake-manifest.json`):

```
lake exe cache get
lake build
lake build Reconstructed
```

`lake build` builds `Lib` and `units` (`units.lean` imports every Lean file of the tree). To see the
axioms, run `lake env lean` on a file containing `import units` and
`#print axioms riemannHypothesis`.

## Method

How the theorems were found and checked (the AI explanation method) is described in the paper
[Compressing Lean Proofs into Faithful and Concise Human Mathematical Language: A Case Study on the Riemann Hypothesis](https://arxiv.org/abs/2612.13303)
(arXiv:2612.13303); the method code is in [Lean-Proofs-To-Math](https://github.com/JosephZZ/Lean-Proofs-To-Math).

## Citation

```bibtex
@article{zhou2026compressing,
  title   = {Compressing Lean Proofs into Faithful and Concise Human Mathematical Language: A Case Study on the Riemann Hypothesis},
  author  = {Zhou, Ziheng and Terzopoulos, Demetri and Wu, Ying Nian},
  journal = {arXiv preprint arXiv:2612.13303},
  year    = {2026},
  url     = {https://arxiv.org/abs/2612.13303}
}
```
