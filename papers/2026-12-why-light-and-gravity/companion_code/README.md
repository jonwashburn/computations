# Why Light and Gravity Are the Only Long-Range Forces

*Helicity-Preserving Long-Range Forces, Universal Coupling, and the Missing Axiom for Gravity* (companion code)

A massless quantum of count `n` (twice its helicity: `n = 2` for light, `n = 4` for gravity) that leaves the count of its account unchanged enters a three-end act with `K = n/2` spinor brackets. In the soft limit, reference independence of the amplitude across all generic soft directions holds if and only if

    sum over ends a of  g_a (y . P_a . b)^(n/2 - 1) = 0     for all spinors y and b

where `P_a = l_a t_a^T` is the null energy-momentum matrix of end `a`, listed all incoming. Both helicity conventions are implemented and tested explicitly: positive count `+n` with dotted reference spinor (`[q,a] = 0` poles, little-group weight `t^(+n)`) and negative count `-n` with undotted reference spinor (`<q,a> = 0` poles, little-group weight `t^(-n)`). Light (`n = 2`) reads `0` powers of energy-momentum (a conserved scalar charge) with mirror sign `-1`, so a charge and its mirror cancel (`1 - 1 = 0`). Gravity (`n = 4`) reads `1` power of energy-momentum with mirror sign `+1`, so a particle and its mirror add (`1 + 1 = 2`) and every connected web shares one universal strength. Odd counts cannot leave an account's count unchanged, and even counts `6, 8, ...` fail conservation on the first two bodies that deflect at an interior angle (`0 < theta < pi`). Counts `0` (massless scalars reading nothing conserved) and `3` (helicity-shifting gravitinos) remain open under the base tree-level demands.

All algebraic calculations use exact complex rational arithmetic (`fractions.Fraction`) from the Python standard library. No third-party packages are required.

## Run from scratch

    python3 reproduce.py --from-scratch /tmp/counts_repro

You need Python 3.9 or newer. If the LaTeX manuscript sits beside this folder at `../paper/main.tex`, `reproduce.py` compares every keyed `\val` number, preamble macro, citation, cross-reference, figure filename, table, table caption, figure caption, and mapped displayed/statement formula automatically; use `--paper <path>` to point elsewhere, or pass `--without-paper` to run everything except the manuscript comparison.

The command refuses optimized Python (`-O`, `-OO`, `PYTHONOPTIMIZE`), refuses a target folder inside this package or containing any earlier files, verifies every distributed file against `SHA256SUMS`, copies only source scripts, tests, and the manuscript plus `.bib` files (never `published/`), builds `fixtures.json`, `TESTS.txt`, and `PAPER_KEYS.txt` twice in single-threaded deterministic environments, verifies strict byte-for-byte identity across the two builds, compares against `published/` (using exact integer matching and per-component floating-point tolerances while reporting whether the observed match is byte-for-byte identical), validates the provenance tag vocabulary and table row shapes with zero untagged data components (including siblings of column-tagged tables), writes all provenance-tagged CSV tables and supplementary SVG plots, and runs the full independent and adversarial test suites. The final line must start with `EVERYTHING PASSED`.

After the run, the fresh folder contains:

| Path | Contents |
|---|---|
| `out/TESTS.txt` | All 295 engine tests, with `EXPECTED` flushed to disk before each computation runs |
| `out/fixtures.json` | All named leaves and 1,285 data numeric components (0 untagged; excludes `meta` and `tol` metadata), every component carrying an explicit provenance tag |
| `out/PAPER_KEYS.txt` | Complete `\val{key}{printed}` key reference for the manuscript |
| `out/tables/` | 28 CSV files covering every table and curve, with per-column or per-row provenance tags |
| `out/figures/` | 5 supplementary standalone SVG plots rendered directly from the CSV files (distinct from the manuscript's 5 TikZ vector PDFs) |
| `REPORT.txt` | Complete step-by-step pass/fail log and platform metadata |
| `SHA256SUMS` | Fresh SHA-256 digests of every regenerated artifact |

## What this package certifies vs. does not certify

**What this package certifies:**
- Exact, reproducible evaluation of every numeric value in `fixtures.json` (`1,285` tagged data numeric components, `0` untagged, excluding `meta` and `tol` numeric metadata), independently recomputed from first principles without importing `counts_engine.py` in `tests/test_independent.py` (all `341/341` `[Calculated]` `value`-object leaves verified by the leaf-coverage gate with `0` unvisited, plus dedicated array-length and cell-value checks covering all remaining `295` calculated components in column-tagged table arrays and key CSV exports).
- Exact single-sector four-end `(a, Q, a', Q')` pole checks on all six pole branches (`<f,q>=0`, `[f,q]=0`, `<f,p>=0`, `[f,p]=0`, and `fn` both hands) for pure light (`c in {0, 1}`) and pure gravity (`c in {0, 1, 2, 3}`), including explicit bare-light `fn` checks on both branches (`beta = 0` and `gamma = 0`) for both `c = 0` and `c = 1` (`120` checks) and `120` checks of the 6th pole branch (`<f,p> = 0, [f,p] != 0`) across `20` generic closed records, plus negative witnesses for light at `c = 2` on `[f,q] = 0`, mixed scalar+photon `fn` graviton exchange derived from universal soft `kappa = 1` (`-1` on both `beta = 0` and `gamma = 0` branches, `0` in bare light), the `h = 0` scalar model evaluated across multiple `t`, and all `90` six-branch cuts of count-8 webs without gravity (`(8,8,8)`, `(8,8,0)`, and `(+8,0,-8,0)`) with little-group scaling invariance.
- Exact unified pure-real graded crossing, slot-symmetric conjugation (`g_tilde = (-1)^K conj(g)`), and pole-sewing (`sigma(c_M) = (-1)^(c_M(c_M-1)/2)`): verified on actual spinor monomials and couplings under `(2 <-> 3)` relabeling for `(3,0,1) <-> (3,1,0)`, bosonic and fermionic mirror signs, all `504` Theorem 3.6 endpoint triples (explicitly checking the U-channel Koszul factor `(-1)^(c(n+c))` and internal swaps) plus an explicit nonzero Count-3 SUSY partner multiplet (`D_down = 9, D_up = 16, |kappa|^2 = 25`), `h = 1` (`5/6`) and `h = 2` (`25/36`) self-interaction cuts, and all `180` six-branch factorizations of `F_light` and `sigma(c) F_grav` across 5 frame/unit transformations.
- Exact rational shift degrees under both shift orientations (`N - 2 - c` forward, `N - 2 + c` conjugate; minimum `N - 2 - |c|`) across all `28` signed `(N, c, orientation)` cases (including high-degree `+6` boundaries and pole-avoidance), exact soft sums and D1/soft scalings for both `+n` (`348` randomized cases) and `-n` (`360` randomized cases) helicities, exact linear-algebra ranks (including pairwise-distinct Veronese rank-drop records starting at `r = 5`, plus `r = 6, 10`, and massive backscatter at `theta = pi`), exhaustive 3-kind ternary classification (`20` survivors: ALL `20` explicitly rotated via exact Gaussian-rational unitary `U in U(3)` to a unit phase times compact `so(3)` `epsilon_{abc}`, reconciling with Theorem 5.5(a); read naively as real structure constants without species rotation, full `3x3` Killing form gives `2` compact `so(3)` trace `-6`, `18` split `sl(2,R)` trace `+2`, `0` degenerate solvable, all `rank M = rank B = 3`, `B^2 = 4I`, `det B = -8`), exact anomaly charge algebra, and exact soft memory projections across 20 sampled sky directions plus symmetric exceptions.
- Automated verification in `check_paper.py` of every `\val{key}{printed}` macro (enforcing exact rational equality on designated small-denominator fractions and braced negative/multi-digit exponents), unique preamble definitions and exact expansions for guarded rendering/helper/tag macros (`\val`, `\half`, `\ii`, `\ang`, `\sq`, `\Calc`, `\Input`, `\Est`, `\Assumed`, forbidding `\def`/`\let` aliasing and reversed bracket order), bare unkeyed numbers above threshold, `\cite` keys against `.bib`/`\bibitem` and per-section `citations` bindings, `\ref`/`\cref`/`\eqref` targets against `\label`, `\includegraphics` `figure_files`, table provenance tags, table cells (preserving `\cite` keys), table captions, figure captions, `44` mandatory `must_print` headline keys, and displayed/statement formulas against `paper_map.json`.

**What this package does NOT certify:**
- **Full multi-species, multi-point D1-D6 consistency of an interacting theory.** The four-end world checks test single-sector `(a, Q, a', Q')` amplitudes only. They do not test mixed four-account processes such as `(a, a', gamma, gamma')` or arbitrary `r >= 5` amplitudes. Complete tree-level existence of QED (`c <= 1`) and Einstein-Maxwell (`c <= 2`) enters as a cited textbook input.
- **Derivation of the classification bounds, prose proofs, or manuscript PDF compilation.** The 224-act census applies the derived pair and room bounds as filters; it checks the enumeration count, not the proof of those bounds. Likewise, `check_paper.py` checks `\val` numbers against `fixtures.json` and compares mapped tables, captions, and displayed/statement equations against a frozen snapshot (`paper_map.json`); it does not audit natural-language prose wording, small inline integers (`<= 99`) or small inline fractions (`<= 12`) outside `\val`, or regenerate the manuscript's 5 TikZ vector PDFs.
- **Whether gravity exists (`k != 0`), whether counts 0 or 3 exist, or coupling magnitudes.** A massless scalar (count 0) reads nothing conserved; count 3 requires gravity and partners; exact free-fall universality also requires empirical absences not derived here (no light scalar pulling on bodies, no partners, no second long-range count-2 force coupled to neutral matter).
- **One-loop integrals, massive soft derivations, and raw experimental analyses.** Anomaly ring equations, massive soft factors, CODATA 2022 / NIST constants, and empirical bounds under `measured` (atom neutrality `1e-21`, titanium-platinum free fall `-1.5e-15`, pulsar universality `2.6e-6`, Nordtvedt parameter `-2e-5`, speed of gravity `-3e-15` to `7e-16`) are cited external inputs.

## What is verified

| Statement | Verification method | Cases | Result |
|---|---|---|---|
| Ladder of counts `0` to `8`: helicity, brackets `n/2`, powers `n/2 - 1`, room `2 - n/2`, mirror sign `(-1)^(n/2)`, free strengths at 4 ends | Exact rational arithmetic; all 224 three-end acts up to count 8 sorted by the filter rules (`54` read nothing, `159` struck out, `11` left) | 224 | exact, 0 failures |
| Two equal-energy particles deflect at interior angle `theta`: equal strengths minimize the fixed-norm miss across counts `4, 6, 8, 10` (0 for counts 2 and 4; `sin(theta)` for count 6; `sqrt(3/2) sin(theta)` for count 8; 0 at `180` deg) | Exact rational eigenvalues across 39 angles and 4 counts, plus direct 4-vector symmetric tensor check at 3-4-5 | 156 | exact, 0 failures |
| Free strengths at 4 to 10 massless ends on the generic maximal-rank Zariski-open locus (`3, 1, 0, 0` at 4 ends; `n - 1, 1, 0, 0` across multiple processes), plus pairwise-distinct Veronese rank-drop examples starting at `r = 5` (and `r = 6, 10`) | Exact rational null space of spinor-monomial matrices | 60 | exact, 0 failures |
| Soft factor reference independence and D1 little-group / soft scaling across 4 to 8 ends: positive hand `+n` (dotted ref, 348 cases) and negative hand `-n` (undotted ref, 360 cases) | Exact rational soft sums and scaling ratios (`t^(+n)` vs `t^(-n)`, pole scaling `2^(n/2+1)`, physical `1/E_q`) | 708 | exact, 0 failures |
| Mirror sign `(-1)^(n/2)` (96 bracket reversals) plus unified graded crossing, slot-symmetric conjugation, `(3,0,1)<->(3,1,0)` relabeling, 504 Theorem 3.6 triples, Count-3 SUSY, `h=1,2` cuts, and 180 six-branch factorizations | Exact complex rational graded crossing and pole sewing | 780 | exact, 0 failures |
| Universal coupling on a connected massive web (`1` free strength linked vs `2` unlinked), interior vs backscatter (`theta = pi`) massive nullities, and `2 |delta| sin(theta/2)` tipping defect | Exact Compton and massive elastic kinematics plus null space | 19 | exact, 0 failures |
| Self-interaction classification, unitary `so(3)` equivalence & full Killing-matrix census, count-8 webs without gravity (all 6 branches, scaling-invariant), and fixed-`s` scalar counterexample | Exhaustive enumeration of all 19,682 nonzero antisymmetric 3-kind ternary tables at count 2 (`20` pass `S = T - U` and Jacobi; ALL `20` are unitarily equivalent in `U(3)` to compact `so(3)` `epsilon_{abc}`; read naively as real structure constants, `2` compact `so(3)`, `18` split `sl(2,R)`, `0` degenerate solvable, all `rank M = 3`, `B^2 = 4I`, `det B = -8`), 240 exact count-4 residue checks, 90 count-8 cuts across `(8,8,8)`, `(8,8,0)`, `(+8,0,-8,0)`, and bounded `h = 0` scalar evaluated across `t = 1..1000` | 240 | exact, 0 failures |
| Single-sector four-end factorization (all 6 pole branches) and both shift orientations (`min = N - 2 - |c|`): pure light (`c = 0, 1`: 180 checks + 120 explicit bare-light `fn` checks on both branches), pure gravity (`c = 0..3`: 600 checks), `<f,p> = 0` 6th branch across `20` generic records (`120` checks), `c = 2` light wrong-branch pole (`-1`), mixed scalar+photon `fn` pole, and all 28 signed shift degrees | Exact complex rational 4-point amplitudes and pole-free exact rational finite-difference Laurent degree | 1020 | exact, 0 failures |
| Neutral atom charge algebra: weak ring plus light ring fixes `(up, down, neutrino, electron) = (2/3, -1/3, 0, -1)` so proton `+` electron `= 0` | Exact rational algebraic identities checked on 200 random families (one-loop anomaly equations enter as cited inputs) | 200 | exact, 0 failures |
| Permanent soft marks: histories A (along x) and B (along y) share end totals yet leave distinct electromagnetic pushes and gravitational shifts across 20 sampled sky directions, plus symmetric directions `(3/5, 4/5, 0)` and `(2/3, 2/3, 1/3)` | Exact rational memory projections, transversality, tracelessness, and round-trip control | 20 | exact, 0 failures |

## Epistemic provenance tags

Every data numeric component in `fixtures.json` (1,285 total, 0 untagged; excluding `meta` and `tol` metadata) and every numeric cell in `out/tables/*.csv` carries one of four non-overlapping provenance tags:

- **`[Calculated]`**: evaluated directly from stated algebraic equations or constants by these scripts (765 numeric components: 374 components across 341 `[Calculated]` value-object leaves, 295 calculated entries in column-tagged table arrays, and 96 components in the calculated act-list and massive-exchange arrays).
- **`[Model input / derived bound]`**: fixed kinematic inputs, table grid angles/directions/switches, CODATA 2022 / NIST physical constants, or published experimental bounds with exact citations (520 numeric components).
- **`[Estimated]`**: order-of-magnitude scaling or approximation judgment (0 numeric values in this package).
- **`[Assumed]`**: unproved physical premise or open condition stated explicitly in `assumed` and `undecided` (16 explicit text entries).

## Sensitivity margins and wrong-rule falsifiers

Wrong premises and small perturbations were injected deliberately to test the boundaries of each result:

- **One-percent tipping at count 4.** Raising one particle's gravitational strength by `1/100` breaks soft conservation linearly in proportion to momentum transfer: `0.01` at 60 degrees, `0.014142` at 90 degrees, and `0.02` at 180 degrees. At `theta = 0` no deflection occurs and the miss is 0 for any tip.
- **Both shift orientations on `c = -1` and `c = +1`.** Under the forward shift alone, light on the mirror account `c = -1` grows as `z^(+1)`, while under the conjugate shift it decays as `z^(-1)` (`min = N - 2 - |c| = -1 < 0`). Count-4 gravity grows or tends to a constant under BOTH orientations for `|c| <= 2` (`+1` and `+3` on `c = ±1`; `0` and `+4` on `c = ±2`), so demanding strict decay under at least one shift orientation excludes gravity on every connected web containing a species with `|c| <= 2` while allowing bare abelian light on spinning accounts `|c| = 1` (charged scalars `c = 0` fail strict decay under both shifts, and `c = 2` lies outside the bare abelian sector).
- **Removing the weak ring.** Keeping the light and gravity rings without the weak link allows `(up, down, neutrino, electron) = (1, 0, 0, -1)`, giving a proton of charge `2`, a neutron of charge `1`, and a hydrogen atom of net charge `1` (the weak ring sum is `2` instead of `0`).
- **Impostor worlds and scope boundaries.** Dropping positivity lets a negative-norm ghost system close at counts `4` and `8`. Dropping connectivity lets two gravities (`1` and `5`) coexist. Rotating one active and one inert count-4 species by `3/5, 4/5` breaks equality between self-coupling squared (`729/15625`) and four-point residue strength (`81/625`). Without an active count-4 graviton, nonreading count-8 webs `(8,8,8)`, `(8,8,0)`, and `(+8,0,-8,0)` obey D4 on all 6 pole branches. Replacing fixed-`s` vanishing by mere boundedness admits `h = 0` scalar scattering `g^2(1/s + 1/t + 1/u) + C` (limit `7/2` at `g = 1, s = 2, C = 3`). Pairwise distinct directions on a common Veronese family drop monomial rank even with nonzero partial determinants; massive backscatter (`theta = 180` degrees) yields per-leg nullities `(3, 2, 2)` (equal mass) and `(3, 2, 1)` (unequal mass).
- **Electric vs gravitational strength.** Between one electron and one proton, the electric pull exceeds gravity's pull by `2.2687e39`, yet hydrogen's net charge cancels to `0` (experimentally `< 1e-21`) while gravity reads its full rest energy `938.783` MeV (calculated from CODATA 2022 / NIST inputs).

## Files

| File | Role |
|---|---|
| `counts_engine.py` | Exact complex rational engine: spinor brackets, `+n` and `-n` soft sums, deflection miss, 3-end acts, unified graded crossing/sewing, 4-point factorizations (all 6 branches), both shift orientations, full Killing-matrix self-interaction classification, count-8 webs, anomaly rings, soft marks, massive webs |
| `build_fixtures.py` | Runs all 295 engine tests and writes `TESTS.txt`, `fixtures.json`, and `PAPER_KEYS.txt` |
| `make_tables.py` | Exports all 28 provenance-tagged CSV datasets from `fixtures.json` |
| `make_figures.py` | Generates 5 supplementary standalone SVG plots directly from the CSV datasets |
| `check_paper.py`, `paper_map.json` | LaTeX-to-code lockstep verifier checking guarded preamble macros, `\val` exactness, braced exponents, bare numbers, citations, cross-references, figure files, provenance tags, table/figure captions, tables, and formulas |
| `tests/test_independent.py` | Independent second-route verification of all 341 `[Calculated]` value-object leaves (0 unvisited, 0 untagged) plus array & CSV value checks without importing `counts_engine.py` |
| `tests/test_programs.py` | Adversarial invalid-input, boundary-guard, and wrong-physics mutation tests against `counts_engine.py` and `build_fixtures.py` |
| `tests/test_check_paper.py` | Adversarial manuscript, macro, citation, figure/table caption, exact-rational, table, formula, inequality, doubled-sign, and README mutation tests |
| `tests/test_reproduce.py` | Refusal-gate, tag-vocabulary, row-shape, and fixture-difference mutation tests for `reproduce.py` |
| `reproduce.py` | Hermetic one-command from-scratch reproduction runner |
| `published/` | Reference copies of `fixtures.json`, `TESTS.txt`, and `PAPER_KEYS.txt` (never copied into a `--from-scratch` target) |
| `referee/` | Complete verbatim isolated clean-room referee reports across Rounds 1-4 plus `referee/CHANGELOG_REFEREE.md` |
| `SHA256SUMS`, `.gitattributes` | Integrity manifest for every distributed file and binary checkout line-ending lock |

MIT License, see `LICENSE`.
