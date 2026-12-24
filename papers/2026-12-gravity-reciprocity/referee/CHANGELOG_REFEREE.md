# Referee Resolution Changelog

All six preprints were audited in isolated clean-room sessions (zero tools, zero external context, model `claude-opus-5-6`, effort `xhigh`). Complete, unedited Round 1 and Final Round 2 reports are preserved verbatim in this folder.

## Summary of Round 1 Verdicts (0 P0 Defects Across All 6 Manuscripts)

1. **Two Pressure Tests for the Sign of Gravity** (`01-two-pressure-tests-r1.md`): `ACCEPT WITH NARROWED SCOPE` (0 P0, 6 P1).
   - **Resolved P1-1:** Clarified abstract and Section 5 that the dynamical work test applies to the `cos z` Fourier component of the total source (decoupled at leading order by spatial translation invariance; `k = 0` response not treated here).
   - **Resolved P1-2:** Clarified abstract and Section 8 that the Bloch-sphere model fixes the drive sign via energy conservation together with positive mode energy (`Z_i > 0`), describing it as an explicit reversible realization rather than an independent route.
   - **Resolved P1-3:** Isolated the detector-to-field identification (`F(PP, KK) = a(k)(P.K)^2`) as an explicit `[Assumed]` physical identification and tagged the alternating bilinear input as a model choice.
   - **Resolved P1-4:** Defined "independently balanced" explicitly in Theorem 2, noted minimal metric coupling (`delta H = -delta L = (1/2) h:T`) for the Maxwell and scalar sources, and tagged universal metric reading / slow-body geodesic motion as `[Assumed]`.
   - **Resolved P1-5:** Added the passivity hypothesis (`P, D >= 0`) to the `-1 <= gamma <= 1` bound in Section 9.1.
   - **Resolved P1-6:** Explicitly attributed the tensor-plus-scalar decomposition, scalar-tensor `gamma < 1`, and PPN framework (citing Deser 2005, Niedermann & Padilla 2017, Will 2014).

2. **Nine Light Directions and the Gravitational Wave Equation** (`02-nine-light-directions-r1.md`): `ACCEPT` (0 P0, 4 P1).
   - **Resolved P1-1:** Clarified in Section 9 that `k` denotes the derivative symbol `partial` with no factor of `i`, and displayed the opposite sign for a real Fourier momentum `q` (`partial -> i q`, matching `k^2 = -nabla^2` in Section 10).
   - **Resolved P1-2:** Disambiguated the closing sentence of Section 8 ("both the linearized Einstein equation and this degenerate alternative").
   - **Resolved P1-3:** Added the `GL(4, R)` flat-metric remark and the `1 + 9` scale plus trace-free parameter count after Eq. (6).
   - **Resolved P1-4:** Cited Fierz & Pauli (1939) and Wald (1984) alongside Kostelecky & Mewes (2016, 2018), stating explicitly what is new here; clarified wave normals vs rays in abstract and Section 11 and fixed Table 1 caption.

3. **Ten Light Trials for the Linearized Einstein Equation** (`03-ten-light-trials-r1.md`): `ACCEPT WITH NARROWED SCOPE` (0 P0, 7 P1).
   - **Resolved P1-1 & P1-6:** Explicitly added the `[Assumed]` constant-coefficient order-at-most-two hypothesis in Section 13 with the short lemma eliminating order-0 and order-1 Ward-invariant terms, and derived `Phi' = Psi'` and `2(r^2 Psi')' = r^2 rho / (4d)` directly on the page.
   - **Resolved P1-2:** Clarified in the abstract that the ten values are off-shell coefficients of the field operator and that their equality is an assumed hypothesis.
   - **Resolved P1-3:** Noted plainly in the abstract and Section 5 that the three single-turn control stay probabilities already determine `|abc|^2` when `|beta|` is known, while the coherent run realizes it as a single probability ratio `P/P_0`.
   - **Resolved P1-4:** Cited GW170817 / GRB 170817A (`arXiv:1710.05834`) in Section 12 and abstract, noting that isotropic speed departures `delta` are tightly constrained empirically (~10^-15) while remaining open structurally in the exchange detector.
   - **Resolved P1-5:** Added Fierz & Pauli (1939), Wald (1984), and Kostelecky & Mewes (2016, 2018) citations.
   - **Resolved P1-7:** Qualified the tidal reconstruction in the abstract ("in principle, given a calibrated oscillating pressure source") and displayed the implied tidal amplitude `a = A^2 / (16b) = pi G A^2` in Section 11.

4. **Five Exchange Responses and Four Tests for Gravity** (`04-five-exchange-responses-r1.md`): `ACCEPT` (0 P0, 3 P1).
   - **Resolved P1-1:** Explicitly stated in Section 5 and abstract that the 24-row preparation includes reference `T` groups in the same column frame, so unrestricted access to the full 24-row first-contact table would expose `det G(T,k,u,v) = -d^2` (allowing `E + lambda d^2` to pass all four tests), making restriction to the six matching ratios an explicit stipulation.
   - **Resolved P1-2:** Unpacked the three physical identifications (Hermitian product -> `eta`, totals -> wave covector `k` and dyad factors `u, v`) explicitly as `[Assumed]` in Section 1.1 and added them to the closing list of open steps in Section 7.
   - **Resolved P1-3:** Cited Fierz & Pauli (1939) and Wald (1984) for standard spin-2 uniqueness, clarified `b` may be zero or negative in abstract, explained the fourth zero `H(N,T,T)=0`, and tagged Section 2's exchange rule as `[Model input]`.

5. **The Sign of Gravity from Cyclic Work** (`05-sign-of-gravity-from-cyclic-work-r1.md`): `ACCEPT WITH NARROWED SCOPE` (0 P0, 6 P1).
   - **Resolved P1-1:** Added the unisolvence remark beside Theorem 1 and narrowed the abstract to state explicitly that the `n+1`-rate sign test requires the prior single-line-plus-polynomial model assumption (`n+2` rates are needed before data test the form).
   - **Resolved P1-2:** Narrowed "sharp error bounds" in abstract and Section 7 to "sharp rate counts and error bounds with optimal asymptotic growth orders at zero and infinity", noting the bracket is not pointwise optimal for every passive target.
   - **Resolved P1-3:** Narrowed abstract and Section 10 from "stores this work" to "a quadratic shear comparison that reproduces the cycle work", tagging `J` and the update rule explicitly as `[Model input]` / `[Assumed]`.
   - **Resolved P1-4 & P1-5:** Added Deser (2005) and Wald (1984) citations for positive-energy spin-2 attraction, plus explicit attribution to Pick-Lowener, Markov-Stieltjes, and Schwarz symmetric-second-derivative convexity.
   - **Resolved P1-6:** Added the explicit closed-form tolerance formula `|delta c|` in Section 7.1 showing when noisy measurements resolve the sign of `c`.

6. **The Wave After the Source Stops** (`06-wave-after-the-source-stops-r1.md`): `ACCEPT WITH NARROWED SCOPE` (0 P0, 4 P1).
   - **Resolved P1-1:** Stated explicitly in the abstract that the four calibrated exponential responses match `a + c/(1+s^2)`, supplying the natural frequency while leaving `a` arbitrary.
   - **Resolved P1-2:** Corrected "leaves a moving wave" to "leaves a freely oscillating standing mode" (and "moves" -> "evolves" in abstract).
   - **Resolved P1-3:** Added the explicit causal receiver `y(x) = -P(partial_x)f(x) - c integral_{-inf}^x sin(x-u) f(u) du` in Section 6 proving non-vacuity of all hypotheses.
   - **Resolved P1-4:** Clarified classical positive-real Nevanlinna-Pick uniqueness under full passivity vs the restricted two-shape family tested here, completed citation metadata for Bolotnikov & Kheifets (2006) and Ransford (2020), and added Deser (2005) & Wald (1984) citations.

## Companion Verification Suite Added Before Round 2

- Added hermetic stdlib-only `verify_part1.py` (10 tables), `verify_part2.py` (11 tables, 68 rows), `reproduce.py --from-scratch`, `check_paper.py` (21 CSV byte-match + 73 LaTeX lockstep assertions), and `tests/test_lock.py` (10 adversarial mutation tests), verified end-to-end before Round 2 clean-room refereeing.

## Summary of Round 2 Verdicts and Targeted Fixes

1. **Two Pressure Tests for the Sign of Gravity** (`01-two-pressure-tests-for-gravity-r2.md`): `ACCEPT WITH NARROWED SCOPE` (0 P0). Fixed P1-1 (clarified Section 3 light-response vs pointwise null focusing distinction and consistent terminology across Sections 3, 4, 9, 10), P1-2 (added minimal matter coupling `1/2 h:T` directly to Theorem 2), and Deser (2005) page range (`752--755`).
2. **Nine Light Directions and the Gravitational Wave Equation** (`02-nine-light-directions-r2.md`): **`ACCEPT`** (0 P0, confidence 0.96). Added the tenth regularity condition explicitly to Section 11 (`C = diag(0,1,1,0)` counterexample).
3. **Ten Light Trials for the Linearized Einstein Equation** (`03-ten-light-trials-for-gravity-r2.md`): `ACCEPT WITH NARROWED SCOPE` (1 P0). **Fixed P0-1** in Section 13: corrected sign of printed static spatial Einstein tensor to `G^(1)_ij = delta_ij nabla^2 (Phi - Psi) - partial_i partial_j (Phi - Psi)`, added direct Christoffel-to-Einstein verification in `verify_part1.py` and lockstep check in `check_paper.py`; clarified first-order Ward elimination in Section 13 (`T(k;u,v) = B_1(k; u sym v, s)`).
4. **Five Exchange Responses and Four Tests for Gravity** (`04-five-exchange-responses-for-gravity-r2.md`): `ACCEPT WITH NARROWED SCOPE` (1 P0). **Fixed P0-1** in Section 6.1: replaced the inaccurate fourth-zero gloss with the exact `h_00` decomposition `H(k,T,T) = (i+a)k^2 + (c+d+w)k_0^2` (first zero kills `partial_0^2`; fourth zero kills spatial derivatives given the first), added exact test in `verify_part2.py` and lockstep check in `check_paper.py`; qualified the six-row first-contact injectivity obstruction in abstract and Section 1.
5. **The Sign of Gravity from Cyclic Work** (`05-sign-of-gravity-from-cyclic-work-r2.md`): **`ACCEPT`** (0 P0, confidence 0.95). Tightened Section 3 receiver domain to subexponential kernel growth (finite `m(s)` for all `s > 0`), separated the `n+3`-node interpolation bound from the `n+1`-node sign tolerance in abstract and Section 7.1, added exact `c`-inversion and `|delta c|` tolerance tests in `verify_part2.py`, and fixed Deser (2005) page range (`752--755`).
6. **The Wave After the Source Stops** (`06-wave-after-the-source-stops-r2.md`): **`ACCEPT`** (0 P0, confidence 0.96). Added the two-line integration-by-parts derivation of the explicit receiver work identity in Section 6, clarified "The cut at `a+T` costs zero" in Section 7.2, and fixed the Section 8 shear reference.
7. **Companion Code Docstrings & README:** Narrowed module/function docstrings in `verify_part1.py`, `verify_part2.py`, `check_paper.py`, and `README.md` to state accurately what the code verifies computationally vs what is proved analytically.

## Summary of Round 3 Final Verdicts (All 6 Manuscripts `ACCEPT`, 0 P0 Defects)

- **Paper 1 (`01-two-pressure-tests-for-gravity-r3-final.md`):** **`ACCEPT`**, 0 P0, confidence 0.96.
- **Paper 2 (`02-nine-light-directions-r2.md`):** **`ACCEPT`**, 0 P0, confidence 0.96.
- **Paper 3 (`03-ten-light-trials-for-gravity-r3-final.md`):** **`ACCEPT`** (`BUILD ON`), 0 P0, confidence 0.94.
- **Paper 4 (`04-five-exchange-responses-for-gravity-r3-final.md`):** **`ACCEPT`**, 0 P0, confidence 0.96.
- **Paper 5 (`05-sign-of-gravity-from-cyclic-work-r2.md`):** **`ACCEPT`**, 0 P0, confidence 0.95.
- **Paper 6 (`06-wave-after-the-source-stops-r2.md`):** **`ACCEPT`**, 0 P0, confidence 0.96.

## Remaining Open Physical Questions (Preserved Honestly Across All Six Papers)

- Derivation of Newton's constant `G_N` in independently fixed units remains open.
- Physical realization of the exchange-to-work calibration, common propagation law across arbitrary sources, background consistency, and full nonlinear gravitational dynamics remain open.
