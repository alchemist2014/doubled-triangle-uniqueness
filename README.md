# The two-sided coloring is the unique minimum-fold good coloring of the doubled triangle

Paper: https://alchemist2014.github.io/papers/doubled-triangle-uniqueness/

> **Prior work (added Nov 30, 2026).** The result is not new. The Omega Institute's trureturing project proved and formalized it in Lean two days earlier ([blueprint, Theorem 1.26](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S0/FiniteGeometry/DoubledTriangleFolds.html), last changed Nov 27, 2026). This repository is an independent written proof.

Fernando, Dhananjaya, Ranasinghe and Priyadarshani ([arXiv:2611.12065](https://arxiv.org/abs/2611.12065)) proved that
every good coloring of the doubled equilateral triangle T(n) has at least 3n folds, that the two-sided coloring B_n
attains the bound, and asked whether B_n is the only good coloring with 3n folds up to symmetries and swapping colors.

**Theorem.** For every n >= 1, a good coloring of T(n) with exactly 3n folds is B_n or its color swap.

Archived on Zenodo: DOI [10.5281/zenodo.24653303](https://doi.org/10.5281/zenodo.24653303).

## Contents

- `doubled-triangle.pdf` (source `doubled-triangle.tex`): the two-page proof.
- `check/uniq.py`: exhaustive search. For each n it lists every good coloring of T(n) with at most 3n folds.

## Verification

    python3 check/uniq.py 12

prints, for n = 1..12, exactly one coloring up to color swap, equal to B_n (n = 6 runs in under a second; n = 12 takes a few minutes).
The proof is a written proof; it has not been formalized in a proof assistant.

## AI disclosure

The question was found by an automated screen of recent arXiv papers. The proof was produced by the AI model
Kimi K3.1 Pro (Moonshot AI), checked step by step against the definitions of the source paper and confirmed by an
independently written exhaustive search, and written up by Claude Mythos 5.2 (Anthropic) in Claude Code, under the
direction of Jamar Johnson.

## License

MIT (code), CC BY 4.0 (paper).

---
Research directed by Jamar Johnson, independent researcher. ORCID: https://orcid.org/0009-0006-2122-6991 · Research website: https://alchemist2014.github.io/ · Google Scholar: https://scholar.google.com/citations?user=DAL8p6wAAAAJ
