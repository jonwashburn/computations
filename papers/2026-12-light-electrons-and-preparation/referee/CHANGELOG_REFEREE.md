# Clean-Room Referee Revision Changelog

This directory preserves all five complete, unedited reports (`round1.md` through `round5.md`) from isolated cross-family clean-room scientific referee audits of the public manuscript and companion verification package for **Light Modes, Identical Electrons, and Finite Preparation in Charged Exchange Dynamics**.

No author commentary, internal notes, or tool access were provided to the referee rooms. Every substantive mathematical and verification defect identified across Rounds 1 through 4 was resolved and re-audited from scratch. The published v1.0 edition is preserved byte-identical to the Round 5 audited source (`main.tex` SHA-256 `cf5c37f461a9b977a7b340822aab0999db83295006fbae60044aae7c77343fd7`; `model/fixtures.json` SHA-256 `c1046af876c498837bd967b63e7b3d20dbd6b281597e03927aa1908094e66494`).

## Summary of Rounds

| Round | Theory / Claims Verdict | Engineering Utility Verdict | Open P0s | Overall Confidence |
|---|---|---|---:|---:|
| Round 1 (`round1.md`) | `REJECT` | `SALVAGEABLE COMPONENT` | 10 | -- |
| Round 2 (`round2.md`) | `REJECT` | `SALVAGEABLE COMPONENT` | 7 | -- |
| Round 3 (`round3.md`) | `REJECT` | `SALVAGEABLE COMPONENT` | 3 | 0% (conjunction) |
| Round 4 (`round4.md`) | `ACCEPT WITH NARROWED SCOPE` | `SALVAGEABLE COMPONENT` | 3 | 92% |
| Round 5 (`round5.md`) | `ACCEPT WITH NARROWED SCOPE` | `BUILD ON` | **0** | **93%** |

## Round 1 -> Round 2 Resolutions

- **Two-photon normalization (Theorem 9, Eq. 22):** Corrected double-counting of distinct unordered photon channels to the exact Frobenius formula `(1/2) sum ||M (F + F^T) M^T||_F^2`, verified directly against the 15-state Hamiltonian exponential for rank-1, full-rank `I_2`, and unequal complex couplings.
- **Intra-leg vertical support (Proposition 2):** Restricted exact ordered darkness (`P_ord = 0`) to completed legs, explicitly proving why unfinished `z`-legs spread via the discrete Dirichlet kernel.
- **Theorem 2 static-response antiderivative sign:** Corrected the sign of `F'_eps(t)` so `-Im G_eps = +C pi^2 F'_eps(t)` integrates directly to `+C pi^3 / r`.
- **Vacancy shear criterion (Theorem 8):** Narrowed equality from individual shears to the exact two-shear mean `(1/2)(||C F||^2 + ||D F||^2) = ||F||^2`.
- **Short-time ratios (Table 4):** Eliminated premature rounding before dividing by `t^2`; verified all four unrounded `t = 1e-3` ratios against exact `O(t^2)` Taylor expansions.
- **Continuum & shrinking-cube proofs (Lemma 2, Theorem 11, Theorem 12, Proposition 3):** Added explicit uniform Dyson occupation-tail lemma (Lemma 2), self-contained open-box four-cosine velocity proof, smooth upper/lower lamp envelopes, compactness proof for bounded-support separation, and self-contained alternating-layer spin separation proof.
- **Companion verification:** Replaced floating-point floor calls in controller/screen checks with exact integer arithmetic, added multi-grid admissible `1 <= M <= N` lamp controls, and expanded `check_paper.py` and `tests/test_adversarial.py`.

## Round 2 -> Round 3 Resolutions

- **Hilbert-space norm inequality (Theorem 11):** Replaced the invalid factor-2 complementary-subspace inequality with the exact bound `||V - Psi||^2 <= 4(1 - Re <V, W Psi>) <= 4z`.
- **High-frequency adiabatic propagation (Lemma 3):** Extracted a standalone uniform propagation lemma with explicit cross-band projection control, within-band photon unitary Duhamel bounds, trailing-leg difference estimates `||R_s(q')^dagger R_s(q) - I||`, and phase Taylor remainders.
- **Finite-time emission recurrences (Theorem 6):** Restricted simultaneous positive radiation to sufficiently small nonzero `t`, added spin argument to `P_emit(u,t;z,s)`, and added Remark 1 exhibiting the exact recurrence at `u = -2/3, t_* = 2 pi / sqrt(5)`.
- **Emission-path closure & noncollision (Theorem 9):** Added explicit hypotheses (i) emission-path closure through second order on `V^n x R` and (ii) accessible-page momentum noncollision `#(v_i = z) == n_fresh`.
- **Reversible controller fiber widths (Proposition 2(3)):** Replaced the false uniform `floor(N/128)` fiber-width assertion with the exact mass-weighted boundary-counting identity `sum w_k V_N(k) <= 1539 / (2N) -> 0` and Markov's inequality.
- **Shrinking-cube and site-mark limits (Theorem 12, Proposition 3(1)):** Extended Theorem 11(1) to all nonzero continuous periodic envelopes, added the explicit localization bound `<= sqrt(3)|l| M h -> 0`, established the exact global weak limit outside measure-zero crossing sets, and retained exact translation phases `exp(i l . x_0)` uniformly over growing site indices.
- **Lamp inequality:** Fixed `2 - 2 cos(0.5200) > 0.2643 > 0.240 > 0.2099` (exact radius score `0.264417`).
- **Notation, citations, and checker:** Defined relative-coordinate basis `|B - W(n), s; P - B; n>`, clarified factor `1/2` in periodic electrostatics, added Sakurai and Grimmett-Janson-Scudo references, upgraded `check_paper.py` to exact scientific-notation strings (272 checks) and 12 adversarial mutations.

## Round 3 -> Round 4 Resolutions

- **Transverse Brillouin-zone seams and zero shift (Lemma 3):** Separated `l = 0` (`M_law(B,0) = 1` identically) and required exclusions on all three centered Brillouin-zone seams `|B_x +- 6N| > |l_x| + 1`, `|B_y +- 6N| > |l_y| + 1`, and `|B_z +- 6N| > 4(K_0+1) + |l_z| + 1` with gap `g_law(q) >= 8 sqrt(3) h |l|`; carried all three exclusions through Theorems 11-12 and Proposition 3(1); added explicit elementary derivative proofs (`<= 1/g` and `<= 12/g`) and matrix expansion near `q = 0`; added Remark 3 and numerical regression on the transverse wraparound counterexample (`1.168764` at seam vs `0.000110` interior).
- **Momentum noncollision in summaries (Theorem 9):** Restored momentum noncollision across Abstract, Table 1, Section 3.4, and Section 5, and added a numerical noncollision countermodel.
- **Single-channel recoil rate (Section 4.1):** Corrected single-channel short-time emission probability coefficient from `2 gamma^2` to `gamma^2 = 1/65536` (`4 gamma^2 = 1/16384` total) and added direct per-channel verification in `model/engine.py`.
- **Model boundaries and precision:** Explicitly separated the auxiliary driven-oscillator model in Part I from the finite generator `H`, added heat-regularized periodic Coulomb Green function, assigned input/output indices `H_ab = <a|H|b>`, clarified external-record swap symmetry and static calibration vs independent testing, distinguished integer vs double-precision calculations accurately, and upgraded to 282 checks and 14 adversarial mutations.

## Round 4 -> Round 5 Resolutions

- **Complete 21-state closed noncollision counterexample (Theorem 9):** Expanded the noncollision countermodel from 10 to 21 states containing the complete four-state input space `V^2` across total-flow sectors `+2, 0, -2` and all reachable 1- and 2-fresh-photon pages, verifying complete closure, swap invariance, and total-flow conservation in `model/engine.py` (`0.249950` at `t = 0.02`, exact limit `0.25`).
- **Divided-law inequality and unwrapped chart (Lemma 3):** Replaced the reversed subsidiary inequality with the universal one-line proof `|sin|q|| <= |q| => 1/|q| <= 2/g_div(q)`; introduced explicit unwrapped finite-dimensional operators `\tilde C(q,h)` and `\tilde R_s(q,h)` agreeing with actual finite-grid operators wherever seam exclusions hold.
- **Remark 3 rounding and 3D interacting block test:** Corrected `-7/25 cos(2 pi/15) approx -0.255793` and verified it from `fixtures.json`; added a 12-run interacting 3D fixed-block verification of Lemma 3 Eq. (30) at nonzero transverse momentum `q = (pi/3, pi/4, 7 pi/36)`, full 4-mode recoil `gamma = 1/256`, shift `l = (1, 1, 0)`, `N in {12, 24, 48}`, and trailing legs `s in {0, 1}` (`error/h < 0.85` across all 12 runs, plus `K_0 = 0` vs `n_tot <= 2` norm difference `4.24e-07`).
- **Periodic Coulomb convergence, UV scope, and regularity wording:** Added the 4-line periodic heat-kernel convergence proof for `G_per(x)`, clarified UV scope for intermediate-time point-charge stops, narrowed Remark 4 regularity wording and Section 5 necessity language, distinguished fresh final controller codes, and upgraded `reproduce.py` (source-bound SHA-256 digests + interpreter metadata in `REPRODUCE_RECEIPT.json`), `check_paper.py` (303 assertions including Table 2/6/8 labels and per-section provenance tags), and `tests/test_adversarial.py` (15 mutations).

## Round 5 Final Status (Published v1.0)

Round 5 (`round5.md`) returned **`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`**, **`Engineering Utility Verdict: BUILD ON`**, **0 open P0 stop-ship defects**, and **93% overall confidence**, with Claims C1 through C11 verified and all numerical tables consistent with `model/fixtures.json`. The minor non-blocking P1/P2 polish remarks noted in `round5.md` (explicit notation for the calibrated final controller code `k_d^out`, operator-norm wording in Lemma 2, expanded freezing step in Theorem 11, and nested `K = 0` vs `K = 1` multi-block tests) are preserved transparently in `round5.md` for future revisions without altering the byte-verified v1.0 release.
