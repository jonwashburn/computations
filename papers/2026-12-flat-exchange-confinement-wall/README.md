# Companion Verification Package: Why Ordinary Flat Exchange Webs Cannot Confine Light

Author: Jonathan Washburn, Recognition Physics Research Institute, Austin, Texas  
ORCID: `0009-0001-8868-7497`  
License: MIT (`LICENSE`)

This self-contained Python standard-library package reproduces the rational flat-web witnesses, cross-cut contact probability examples, optical aliasing and fractional-drift tables, axial tension-strip yo-yo integrals, reversible drift amplification, rational smooth-onset illustrations, exact continuous two-level Hermitian mismatch, and surviving microscopic loophole witnesses in *Why Ordinary Flat Exchange Webs Cannot Confine Light* (`main.tex`).

## Quickstart (One-Command From-Scratch Reproduction)

Requires Python 3.10 or newer with zero third-party packages. Run without `-O` / `PYTHONOPTIMIZE` so all runtime assertions remain active:

```bash
python3 reproduce.py --from-scratch /tmp/flat-exchange-confinement-wall-check
```

`reproduce.py --from-scratch` performs five steps:
1. Verifies every self-contained computational and manuscript file in this folder against `SHA256SUMS`.
2. Copies only minimal source files (`main.tex`, `reproduce.py`, `check_paper.py`, `model/engine.py`, `model/results.py`, and `tests/`) into the fresh directory, leaving stored outputs behind.
3. Recomputes `model/results.json` and `model/fixtures.json` from scratch with single-threaded deterministic settings and verifies agreement with the stored JSON files (exact type-preserving equality for strings, booleans, and integers; floating-point tolerance `rel_tol=1e-9`, `abs_tol=1e-11`).
4. Runs `check_paper.py` to verify all three marked numerical tables (including every column header and exact witness labels), the marked inline summary block (binding both input parameters and recomputed outputs dynamically), theorem-scoped key formulas and whitespace-normalized reversed-inequality guards, and the six marked TikZ curve blocks (verifying exact abscissa grids and ordinates to tolerance `0.002` in plotted units).
5. Runs all unit tests (`tests/test_model.py`) and adversarial mutation tests (`tests/test_mutations.py`), checking exact parity with `model/TESTS.txt`.

## Optional LaTeX Compilation (Separate From Numerical Reproduction)

`reproduce.py --from-scratch` performs pure Python verification and does not invoke LaTeX. To compile `main.tex` to PDF locally with LuaLaTeX (`lualatex -no-shell-escape main.tex`, run twice), `recognitionphysics-paper.sty` loads the house fonts and header mark when present under `fonts/` and `brand/`, and falls back automatically to standard Latin Modern OpenType fonts (no external assets required) when compiled directly from this code-only package.

## Package Layout

- `main.tex`: Complete standalone LaTeX manuscript source.
- `recognitionphysics-paper.sty`: Print typography style with portable Latin Modern fallback.
- `model/engine.py`: Pure standard-library exact-rational (`fractions.Fraction`) and floating-point engine implementing the computations in Sections 2 to 6.
- `model/results.py`: Deterministic generator producing `model/results.json` and `model/fixtures.json` with explicit `[Calculated]`, `[Model input / derived bound]`, and `[Assumed]` sections.
- `check_paper.py`: Automated LaTeX-to-code verifier for marked tables, headers, inline numbers, inequalities, and plotted curves.
- `tests/test_model.py` and `tests/test_mutations.py`: Unit verification and adversarial mutation test suites.
- `SHA256SUMS`: Self-contained SHA-256 digests of the 14 distributed computational and manuscript files verified by `reproduce.py`.
- `referee/` (present in the public release repository, omitted from isolated clean-room review rooms): Verbatim isolated referee reports, `CHANGELOG_REFEREE.md`, and their separate digest manifest `referee/SHA256SUMS.referee`.

## Epistemic Provenance Tags

Outputs in `model/results.json`, `model/fixtures.json`, and `main.tex` separate three provenance levels:
- **`[Calculated]`**: Evaluated directly by `model/engine.py` from stated equations using exact rational arithmetic or standard IEEE-754 floating-point arithmetic.
- **`[Model input / derived bound]`**: Imported identities from *Exchange Physics from Reversible Pairs to Causal Histories* (`doi:10.5281/zenodo.25574765`) and *From Meaning to Matter* (`doi:10.5281/zenodo.25582092`), the holding Gram-matrix energy-momentum and determinant-weighted next-contact identifications, the mass-blind joint conditional event-bit transition kernel $K(e, b \mid h)$ (with symmetric directional marginal $1/2$), and the stationary diamond integrated stress split target.
- **`[Assumed]`**: Explicit flat-frame finite-web simultaneous future-causal cut conditions, convex branchwise mixing, center-frame reduction for Eq. (14), optical diagnostic extension, finite connected tiling with axial null inequalities and integrated strip budgets, separate free-boundary endpoint balances with null-tip evolution and repeated fixed-mass launch initialization, additive zero-junction reduced action, and closed-holding / finite-Hermitian / smooth-amplitude hypotheses.

## What This Code Does Not Check

This suite checks exact rational conservation on finite witnesses, numerical precision of optical and yo-yo calculations, consistency of marked manuscript tables/headers/inline values/curves against the model within the tolerances above, and rejection of specific deliberate mutations. It does not check unmarked prose or figure captions, does not substitute for the analytic proofs in `main.tex`, and does not prove or disprove light confinement in continuum field theories, non-analytic/infinite-mode evolutions, or dynamically curved spacetime.
