Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

# Referee report: "When Do Moving Observers Agree on Detector Records?"

## Summary

The manuscript proves two separate results. First, in a ring model where one excitation is exchanged between two detectors and n+1 light modes, two clock orderings of up to N pulse pairs can be made to agree uniformly exactly when NR → 0. Here R is the smallest achievable transfer amplitude over delays whose order can be reversed. Second, for charges on prescribed, spacelike-separated paths, the order-dependent part of every joint probability vanishes as the mode damping ε is removed, while a real factor in the joint contrast remains. I found no error in either proof, and every printed number I recomputed agrees.

The most important issue is scope: the necessary half of the first theorem, and all the numerical pulse disagreements shown, come from the assumed exchange-only coupling, not from the finite number of modes alone. Still open are the zero-damping limits of the individual probabilities in the second model and, as the author says, its derivation from a switched detector.

## Central claims

Propositions and theorems share one counter, so the length criterion is Theorem 2 and the two-orders result is Theorem 4.

| Claim | Location | Kind of support | Assessment |
|---|---|---|---|
| All admissible orders give one law exactly when every adjacent exchange passes in context | Prop. 1, §2 | Proved | Correct; standard reordering argument |
| Shared-mode example: fair marginals, match probability 0 or 1 | §2.1, second table | Exact calculation | Recomputed, correct |
| Recoil, writing and transport reduce to eq. (4) | §3.1–3.3, eqs. (3)–(4) | Prose derivation from assumed controls | Correct given those controls |
| Least ripple is R = 1/Tₙ(1/sin(πS/2)), and it is attained | §4.1, eqs. (5)–(8) | Proved | Reworked, correct |
| Order differences are at most 4R times the summed area products, overlaps included | §4.2, eq. (9) | Proved | Reworked, correct; constant can be halved |
| If NR does not tend to 0, one meeting event shows a fixed gap | §4.3, eqs. (10)–(11) | Proved, for the exchange model | Reworked, correct |
| Three modes: 0 against 0.923272, finite-width gap above 0.919 | §4.4 | Exact arithmetic plus analytic error bound | Recomputed, correct |
| The overlap law gives genuine joint probabilities | Prop. 3, §5.1, eqs. (13)–(16) | Proved | Reworked, correct |
| Order differences vanish as ε → 0 | Theorem 4, §5.2, eqs. (17)–(19) | Proved, with amplitudes, phases and analyzer assumed common | Reworked, correct |
| A real factor exp(C/π) modifies the joint contrast | §5.3, eq. (20) | Identity proved; survival left conditional | Identity correct; see P1-2 |
| A cut needs the full state, not basis probabilities | §6 | Exact calculation | Recomputed, correct |
| Exchange-only coupling, ring clock rule, ideal storage | §3, §3.2 | Assumed premises | Labelled as such |
| "Moving observers" are represented by two evolution rules | Title, abstract, §3.2 | Physical identification | Not derived; see P1-1 |

## Checks performed

All checks were by hand.

- I followed each proof step by step.
- I recomputed the four printed tables and the §4.4 error bound.
- I recomputed selected entries from all eight CSV files.
- I read the scripts against the equations they implement.
- I confirmed by eye that the digest of `main.tex` written into `check_paper.py` equals the manifest entry.

I did not execute code, compute digests, typeset the paper, open the companion link or consult the cited works.

## Independent reworking

**1. Ripple and pulse sequence (§4.1, §4.3).**
- The trace in (8) obeys t_{k+1} = ζ(1+z)t_k − z t_{k−1}, which gives 2e^{inθ}Tₙ(ζ cos θ) at z = e^{2iθ}.
- For n = 2 and ζ = 2 the polynomial is 4 + 6z + 4z². This gives the powers (2,3,2)/7 and |h(0)| = 1/7, where h(y) is the transfer amplitude at delay y.
- In the plane of the two field directions, D_aD_b is minus a rotation by 2ϑ. A round with B first therefore rotates the light by 4ϑ, and a round with A first is the identity.
- With sin ϑ = 1/7, sin 5ϑ = 11041/16807 and sin 9ϑ = 38774593/40353607. Their squares are 0.431555 and 0.923272, as printed.
- The width error is 8 × 10⁻⁵ × 3 × 8 = 0.00192 per probability, leaving a gap of at least 0.91943.

**2. A different route to necessity.** I repeated the three slots (π/2, π/2), (0, −π/2), (−π/2, 0), starting in A, with no release or read-out.
- With A first, each round is exactly the identity, so B is never up.
- With B first, one round leaves amplitude w = |h(y)| on B. After k rounds the B probability is ¼ sin²(2kw), up to corrections that vanish with w at fixed kw.
- For general areas (α, β) the rotation per round is 4w sin(α/2) sin(β/2).

This confirms the threshold. It also indicates that the hypothesis M₀ ≥ π can be weakened to any fixed M₀ > 0.

**3. Damped kernel, order change and joint factor (§5.2–5.3).** The Gaussian integrals give 1/{π[(ε + iΔ⁰)² + |**Δ**|²]}, which equals −G_ε/π in (18). In terms of photon momentum the measure (12) is d³k/(4π²k), the usual normalisation in Gaussian units. I then expanded the README's path example in powers of the displacements and of the inverse separation.

| Quantity (unit charges) | By hand | From the CSV |
|---|---|---|
| Joint factor at ε = 1/4 | 0.9998184 − 1.45 × 10⁻⁶ i | 0.9998183977 − 1.4511 × 10⁻⁶ i |
| Phase shift between orders at ε = 1, 1/2, 1/4 (×10⁻⁷) | 4.06, 2.25, 1.16 | 4.05, 2.25, 1.16 |

The CSV phase shifts are inferred from the order differences at the quarter-phase port. At ε = 0 my expansion gives a joint factor of 1 − 1.84 × 10⁻⁴.

## Examination

**Hypotheses and conventions.** The conventions are consistent across sections. The packet label b corresponds to position −bΔ, which reproduces both the emission phase e^{−ijπ} and the step duration γ(2+v)Δ.

One step looked doubtful. Theorem 4 carries the initial field X as a fixed vector, although in a moving chart part of one station's static past falls after the other station's window begins. Those pairs satisfy |Δ⁰| ≤ |v|L. The estimate (19) therefore covers them, with d replaced by |v|L and L² − d² by (1 − v²)L², and the theorem survives. A remark would help.

**Reasoning and circularity.** I found no circularity. Both theorems do assume that everything except cross-station order is common to the two descriptions. Theorem 4 in particular assumes order-independent splitting, recombination and added phases. What it proves is that the photon commutator contribution vanishes, with an explicit rate.

**Alternatives.** Replacing exchange by linear coupling changes the necessary half of Theorem 2 but not the sufficient half (P1-1). Giving each observer a separate isotropic damping would spoil Theorem 4 at fixed phases, because the divergent self-phase in P1-2 is not Lorentz invariant. Carrying the laboratory damping into both charts is therefore essential.

**Measurements and interpretation.** The tested event is a proper joint record, and the masked-bit example shows why marginals are not enough. The disagreement is between two candidate evolution rules for one apparatus, as §1 and §3.2 say. It does not predict that observers find different marks, and it is not evidence for a preferred frame.

**Calculations, error control and code.** I found no mismatch between scripts and equations.
- The width bound (11) is rigorous and very conservative: the finite-width run differs from the ideal value by about 10⁻¹⁰.
- The path quadrature behaves as second order. At ε = 1/4 the successive changes in the quarter-phase port are 7.4 × 10⁻⁵ and 1.9 × 10⁻⁵, suggesting a remaining error near 6 × 10⁻⁶. This is an estimate, not a bound, as the README acknowledges.
- The most informative run uses overlapping pulses of width 0.3 at speeds ±0.04, giving 0.051 against 0.824. It shows that the effect does not need the zero-width limit, and it deserves a place in the text.

## Problems in order of severity

**P0.** None found.

**P1-1. Necessity is a property of the exchange rule, and the abstract does not say so** (abstract; Theorem 2; §4.4; §7).
- *Problem:* The model forbids raising a hand while creating a photon. The hands are gapless, so the forbidden terms oscillate at the same frequencies as the retained ones, and §3 rightly declines to call this an approximation. The paper does not show how much depends on it.
- *Evidence:* For ordinary linear coupling σ_x(a + a†), with the same modes and profiles, the commutator of the two operations is proportional to Im h(y) instead of h(y). This is odd in y. At zero laboratory delay and opposite speeds the two orders then agree exactly, for any pulse width and any number of modes. That is the setting of the §4.4 table and of every pulse run in `diagnostics.csv`.
- *Consequence:* A reader could take NR → 0 as necessary for truncated fields in general, which is not shown.
- *Remedy:* State in the abstract that necessity is specific to exchange-only coupling, and add this comparison after Theorem 2. The sufficient half does carry over. With linear coupling the orders differ in each slot by exp(iθσ_xσ_x) with |θ| ≤ 2R|αβ|, so (9) holds with the same constant.

**P1-2. The zero-damping limit of the second model is not characterised** (§5, phases c_i(ε); end of §5.2; §5.3; abstract, "conditions under which it remains observable").
- *Contrast:* The joint factor survives only if the edge contrasts stay nonzero as ε → 0. The paper leaves this as a condition, and continuously differentiable paths do not ensure it. Square-integrable acceleration does.
  - Integrate Y_i − Y_j by parts. The end terms cancel because positions and velocities agree there.
  - What remains is 1/κ times a function of mode frequency κ that is square integrable uniformly in direction.
  - The measure grows only as κ dκ, so the exponent converges and the limiting contrast is strictly positive.
- *Phase:* With c_i = 0, as in the README, each history carries a self-action phase −(1/πε) Σ q² ∫ g(v) dt, where g(v) = (1 − v²) artanh(v)/v. Histories with different speeds therefore acquire a relative phase growing as 1/ε.
  - For the README paths this is about −0.017/ε. Between ε = 1/2 and 1/4 the supplied ports drift by −0.029, against −0.034 from this leading term.
  - I estimate a limiting contrast of about 0.66 in the dipole approximation, so those port probabilities oscillate and have no limit.
- *Consequence:* Theorem 4 is unaffected. However, the premise of "if either probability converges, both share its limit" fails in the paper's own numerical example. A reader also cannot tell whether the contrast correction ever survives.
- *Remedy:* Add the regularity hypothesis, state the counterterm needed for individual limits, and quote the size of the effect. For this geometry the exponent is −1.84 × 10⁻⁴ for unit Gaussian charges, and roughly −1.3 × 10⁻⁶ for elementary charges.

**P2-1. The path diagnostics barely test Theorem 4** (`diagnostics.path_grid`). The permitted change is 0.05 to 0.23, while the computed change is below 4 × 10⁻⁷. Interchanging the two orders would pass, and nothing tests the preparation phase computed by `seed`. Compare with the leading analytic shift, and use motions offset in time so that the effect is larger.

**P2-2. README and manifest disagree.** The README says a referee directory is covered by the manifest, and the paper advertises independent reports. The supplied `SHA256SUMS` lists no such files. Because `reproduce.py` rejects unlisted files, adding the reports without regenerating the manifest would stop the reproduction.

**P2-3. "Sharp" refers only to the threshold** (Theorem 2 title; §7, "exact asymptotic limit"). The proof gives a gap of order (NR)²/2048 against an upper bound of 4π²NR. The commutator norm is |h|, not 2|h|, so (9) holds with 2R. Likewise the 4D_* bound after Theorem 4 can be 2D_*.

**P2-4. The abstract's opening describes a single spacelike pair.** In an N-slot sequence only the two pulses within a slot are spacelike separated, and light circulates between slots. Say that the reversal is slot by slot.

**P2-5. §7 refers to the "excitation-conserving ring", but the theorem treats one excitation.** The two exchange couplings have commutator h̄σ_A⁺σ_B⁻ − hσ_A⁻σ_B⁺ in every number sector, so one added line would extend (9).

**P2-6. Readability.**
- Symbols such as D, K, Q, V, X, h, r, s and z each carry several meanings.
- "Real correction" should read "real-valued correction".
- The tables have no numbers.
- "Exchange Physics" has only a one-sentence gloss and no reference, and no result depends on it.
- The law (12)–(14) should be identified as the standard coherent-state overlap for prescribed currents with a static past, which is what I find it to be.

## Mathematical status and usefulness of the computations

The theorems rest on their proofs. The scripts illustrate them at fixed settings, and there are no empirical data. `check_paper.py` guards the text by matching strings and a digest, which protects against accidental edits but does not test the mathematics.

Three pieces are reusable:
- the exact positive-power profile in `model.powers`;
- the bound (9), which directly gives the number of modes needed for a chosen error and sequence length;
- the finite-pulse simulator `diagnostics.live`.

The ring is not an apparatus design. It assumes lossless storage and externally timed controls, and its converse needs unbounded peak strength.

## What is solid, and at what scope

- **Least ripple and its profile:** every n and every 0 < S < 1, for profiles calibrated to unit response at arrival.
- **Bound (9):** finite n, any widths, any real areas, overlapping pulses, in the one-excitation exchange model. My checks extend it to other excitation numbers and to linear coupling.
- **Necessity:** the one-excitation exchange ring, with slot-by-slot reversal, ideal storage, and no limit on strength or elapsed time.
- **Proposition 3 and Theorem 4:** finitely many alternatives, a fixed finite set of charges at fixed axial positions, sublight transverse motion and separated windows. Theorem 4 also needs complete reversal and one laboratory damping used in both charts.
- **Joint factor (20):** an identity at every positive damping.
- **The finite examples** in §2.1 and §6.

## Confidence

These percentages are judgements.

- **Theorem 2 as stated, about 97%.** The proof is short and explicit, and a second pulse sequence reproduces the threshold.
- **Proposition 3 and Theorem 4 as stated, about 97%.** The kernel is elementary, and my expansion matches the supplied order differences in sign, size and scaling.
- **Joint factor identity, about 97%.** Its survival under square-integrable acceleration is about 93%, since that argument is mine and brief.
- **Exact agreement for linear coupling at zero delay, about 97%.** It follows from a two-line commutator.
- **Relevance to real detectors: low.** Neither model is derived from one.
- **Novelty: no opinion.**

## What would change this assessment

**Upward.** Resolving P1-1 and P1-2 would justify a plain ACCEPT. The paper would be stronger still with a derivation of either model from a switched detector at controlled error, or with a proof of necessity under linear coupling or bounded pulse strength.

**Downward.** Any of the following would lower it:
- a calibrated profile and pulse sequence whose order difference exceeds (9);
- an admissible family of paths for which (17) fails;
- a clean run that does not reproduce the supplied CSV files.

Prior publication of the NR criterion would reduce the paper's novelty without affecting its correctness.

## What I could not verify

- That the scripts run, that the tests pass, or that the CSV files come from this code. I checked selected values by hand only.
- The SHA-256 digests, beyond seeing that the two recorded values for `main.tex` match.
- The content of the cited works, and therefore the statements in §1.1 about prior results and the novelty of either theorem.
- The companion repository and the "independent reports", which were not among the supplied files.
- The typeset paper and the optional institute style file.
- A certified error for the path quadrature. My figure is inferred from the convergence pattern.
- My limiting contrast of 0.66 beyond the dipole approximation, which also neglects the small skew parameter in the README's paths.