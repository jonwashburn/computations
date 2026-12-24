# Companion Verification Package: Real-Data Tests of Exchange Physics Clocks and Path Information

**Author:** Jonathan Washburn (Recognition Physics Research Institute, Austin, Texas; ORCID `0009-0001-8868-7497`)  
**Paper:** *Real-Data Tests of Exchange Physics Clocks and Path Information* (Preprint v1.0, 23 December 2026)  
**License:** MIT (companion code); CC BY 4.0 (bundled unmodified dataset `data/chou2024/` by K. S. Chou et al., DOI `10.5281/zenodo.11099521`).

## One-Command From-Scratch Offline Reproduction

Requires only Python 3.10+ standard library (zero third-party packages, zero network calls):

```sh
python3 reproduce.py --from-scratch /tmp/exchange-clocks-verify
```

This command:
1. Exhaustively verifies every regular file in the distribution against `SHA256SUMS` (refusing symlinks, unhashed files, modified inputs, or optimized `-O` runs).
2. Copies only source scripts, `main.tex`, tests, the raw CC BY 4.0 Chou et al. CSVs, and digitized figure data into the fresh directory outside this folder (no cached outputs).
3. Recomputes `model/results.json` and `model/fixtures.json` from scratch and verifies agreement using scale-sensitive relative tolerances (`1e-9` relative tolerance on nonzero physical values).
4. Runs `check_paper.py` to parse `main.tex` directly and verify explicitly marked blocks (Tables 1--6, marked displayed-equation inequalities/coefficients, 10 marked inline directed-bound blocks, and marked TikZ plot grids in Figures 1--3) against freshly computed outputs of `model/engine.py`.
5. Runs all unit tests (`tests/test_model.py`) and adversarial mutation tests (`tests/test_mutations.py`) and confirms exact match with `model/TESTS.txt`.

## Contents

- `main.tex`: Standalone manuscript source (compiled with LuaLaTeX using `recognitionphysics-paper.sty`).
- `reproduce.py`: Hermetic from-scratch verifier (`--from-scratch <new-dir>`).
- `check_paper.py`: Automated manuscript-to-code consistency checker with directed bound checks.
- `model/engine.py`: Pure-Python-stdlib physics, statistics, and countermodel engine (quadrature boosts, swap countermodel, Chou et al. CSV parser, exact rational Chernoff block certificates and simultaneous Hoeffding bounds, collective-mode certificate floor, 3-row large-background Kraus counterexample, Brandl Fig. 18 calibration recovery, $^{40}\mathrm{Ca}^+$ mass budget, two-disk geometry, uniform delay-window bound, and 49-point Schug Fig. 10 3x3 OLS + L1 pseudoinverse sensitivity analysis).
- `model/results.py`: Emits `model/results.json` and `model/fixtures.json`.
- `model/results.json`, `model/fixtures.json`, `model/TESTS.txt`: Frozen verified outputs.
- `data/chou2024/`: Unmodified CC BY 4.0 archive files from K. S. Chou et al. (`10.5281/zenodo.11099521`), verified by both MD5 and SHA-256.
- `data/brandl2016_fig18_digitized.json`: Axis calibration and glyph geometry extracted from Brandl et al. (`arXiv:1607.04980`, Fig. 18, PDF SHA-256 recorded).
- `data/schug2014_fig10_digitized.json`: All 49 digitized `(phase, depletion_pp, half_bar_pp)` coordinates per scheme extracted from Schug et al. (`arXiv:1406.4049`, Fig. 10, PDF SHA-256 recorded), used as direct input to the from-scratch OLS and L1 sensitivity solver in `engine.py`.
- `tests/test_model.py` & `tests/test_mutations.py`: Physics/statistics tests (including adaptive tree simulation, late-pulse intertwining, interior two-disk sweeps, and exact rational block proofs) and adversarial mutation tests.
- `referee/`: Verbatim independent referee reports (`round1.md`, `round2.md`) and `CHANGELOG_REFEREE.md`.
- `SHA256SUMS`: Cryptographic manifest for all distributed files.

## Exact Coverage Inventory and What This Code Does Not Check

Every output block is labeled explicitly:
- `[Calculated]`: evaluated directly by `model/engine.py` from stated equations, the raw CC BY 4.0 Chou et al. CSVs, unrounded coordinate conversion of the bundled Brandl diamond geometry using the supplied PDF axis-calibration parameters, and the 49-point Schug coordinate JSON.
- `[Model input / derived bound]`: CODATA 2022 constants, BIPM/NIST $^{40}\mathrm{Ca}$ values (noting `39.96259086 u` is the neutral isotope mass), cavity frequencies from Chou et al. (`arXiv:2307.03169` Table I), Chwalla et al. (`arXiv:0806.1414`, 86% at 1 ms), Brandl reported decay time and supplied PDF axis calibration parameters, and the digitized vector coordinates extracted from the unmodified Brandl and Schug PDFs (the copyrighted PDFs themselves are not redistributed here).
- `[Assumed]`: physical identifications and sampling premises (zero-energy phase normalization `chi_t(0)=1`, all-frame resolved-map covariance, small-background fixed-group mode encoding, common qualifying preparation across settings, microscopic second-pulse intertwining, mutual independence of all 10,000 shot scores within each two-setting comparison, invariant mass-gap identification, history-blind optical analyzer matching reported contrast, and ensemble overlap angle winding).

**Exact `check_paper.py` coverage inventory:** `check_paper.py` checks Tables 1--6 (every numeric cell of Tables 2--5 and key quantitative assertions/inequalities in Tables 1 and 6), all 10 marked inline blocks (including directed lower/upper bound checks on Brandl graphical bounds and Corollary 1, forbidding false numerical biconditionals), marked displayed equation inequalities and constants (`cavity_ceiling`, `mass_budget`, `window_bound`), and canonical ordered-abscissa TikZ blocks in Figures 1--3 (`boost_fig`, `boost_circle`, 15-point `chou`, 24-point `floor` over $B\in[0,3]$, 15-point `ca_v50` and `ca_v86` over $t\in[0.5,20]\,\mathrm{ms}$, and all 16 `schug_bars` values). Note that `fixtures.json` exports a 25-point background-floor curve extending to $B=5$ (including $B_{\mathrm{cross}}=0.59685$) for interactive visualization, while Figure 2(b) plots the canonical 24-point grid on $[0,3]$. Unmarked prose, unmarked figure annotations, and symbolic algebraic proof steps are checked by human and independent referee review rather than by the Python checker.

Running `reproduce.py` certifies arithmetic consistency, matrix identities, OLS/sensitivity reproduction from digitized coordinates, and lockstep agreement on marked manuscript blocks. It does **not** independently re-extract vector geometry from copyrighted PDFs, certify experimental hardware calibration, establish shot-level statistical independence (the Zenodo archive provides aggregate counts without timestamps), assign statistical coverage to Brandl Fig. 18 (which prints no error bars), or establish any departure from standard quantum mechanics.
