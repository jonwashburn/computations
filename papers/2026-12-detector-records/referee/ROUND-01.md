Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Summary

The paper proves two results about when different time orderings of spacelike-separated operations predict the same joint records. On a ring with one excitation and n+1 light modes, the least possible peak transfer amplitude at order-reversible delays is R = 1/Tₙ(1/sin(πS/2)), and two clock orderings agree uniformly over N pulse pairs exactly when NR → 0. For charges on prescribed paths with a prescribed light law, reversing the complete order changes every joint probability by an amount that vanishes as the mode damping is removed. I reworked both arguments by hand and found no mathematical error. Deriving both calculations from one dynamical detector remains open, as the author says, and there is no empirical test. The most important issue is that the ring's order sensitivity depends on an excitation-conserving coupling that is not listed among the assumptions: with a coupling linear in the field, the paper's own three-mode example would show no order dependence in the zero-width limit, so Theorem 2 does not give the cost of a finite band in general.

## Central claims and their support

Equation and theorem numbers are counted from the LaTeX source, which I could not compile.

| Claim | Location | Status | Assessment |
|---|---|---|---|
| 1. A finite list is order independent if and only if every admissible adjacent exchange passes in its own context | Prop. 1, §2 | Proved | Complete. It rests on the standard connectivity of orderings of a partial order. |
| 2. Joint records can differ while each station's counts are identical | §2.1, masked-bit table | Exact calculation in an assumed model | Reproduced: match probability 0 or 1, all marginals 1/2. |
| 3. Meeting law of the ring | §3.1–3.3, Eqs. (3)–(4) | Assumed premises plus algebra | Recoil, writing and transport algebra check out. Coupling, drives and clock rule are inputs. |
| 4. The least ripple is R | Theorem 2; §4.1, Eqs. (5), (6), (8) | Proved | Reworked below. |
| 5. NR → 0 is sufficient, overlaps included | Theorem 2; §4.2, Eq. (9) | Proved, with a compressed limit argument | Reworked below. The constant is loose by a factor of 4. |
| 6. NR → 0 is necessary, seen in one event | Theorem 2; §4.3, Eqs. (10)–(11) | Proved | Reworked below. Needs areas up to π, lossless storage and unbounded drive strength. |
| 7. Three-mode contrast of 0 against 0.923272, gap above 0.919 | §4.4 | Calculated, plus bound (11) | All digits reproduced by hand. |
| 8. The path law is a probability law | Prop. 3; §5.1, Eqs. (13)–(16) | Proved from an assumed light law | Reworked below. |
| 9. Opposite complete orders agree as ε → 0 | Theorem 4; §5.2, Eqs. (17)–(19) | Proved, with amplitudes and analyzer held fixed | Reworked below. |
| 10. A real unread-field term can survive | Abstract; §5.3, Eq. (20) | Identity proved; survival is a conditional prose argument | True, but the paper shows no case (problem 2). |
| 11. The clocks represent moving observers | §1, §3.2 | Physical identification | On the ring this is a proposed ordering by t − vx, as the paper says. |
| 12. The ring gives "a precise cost of carrying a finite band" | §7 | Physical identification | Not supported as worded (problem 1). |

## Examination

**Hypotheses.** Theorem 2 assumes one excitation, a coupling that conserves it, one-way light with frequency equal to momentum, hands of zero energy, lossless storage between slots and drives of unlimited strength.
- The unit response at arrival is less restrictive than it looks. The lower bound in §4.1 covers arbitrary complex coefficients, so a fixed arrival amplitude c only replaces R by cR.
- Theorem 4 assumes transverse motion at fixed axial position, matching endpoints, and the same amplitudes, phases, preparation, damping and analyzer in both orders. Fixed amplitudes and analyzer are natural if the splitting and recombination at A and B act on separate factors, but the paper does not say this.

**Reasoning and circularity.** I found no circular step. Theorem 4 is narrower than it first appears. Everything except the time ordering of the cross-station currents is carried covariantly by construction. The one term left over is the field commutator between spacelike points. The theorem is a regulated form of that standard fact, with an explicit error bound.

**Alternatives.**
- The proof of Theorem 2 gives more than its statement. For any given sequence of calibrated profiles, agreement holds if and only if N times that profile's own ripple tends to zero.
- Flat weights have ripple close to 1/(m cos(πS/2)) for large m = n+1. At fixed S they are therefore safe only when N grows more slowly than n. The exponential headroom quoted in §4.4 belongs to weights tuned to S.
- Theorem 4 does not depend on exponential damping. Any common regulator whose antisymmetric part vanishes uniformly over the cross rectangle would serve.
- Changing the ring coupling matters much more (problem 1).

**Conventions.** The signs in Eqs. (5), (14) and (18) are mutually consistent. For two static charges the light law gives the phase exp(−i q_a q_b T/r), so Eq. (12) corresponds to Gaussian charge units. The paper states only c = ħ = 1.

**Measurements.** There are no data. A ring record is an ideal controlled flip followed by an ideal reading. The path model has no recording step; an observed result is a row label of an assumed isometry.

**Limits of interpretation.**
- On the ring, "moving observers" means ordering the drives by t − vx in a chosen cut, which the paper states openly.
- For fixed n, R tends to 1 as S tends to 1, so no finite band protects every subluminal clock.
- The optimal weights are centred near mode n/2 with variance about n/(4 cos(πS/2)). Raising n therefore re-tunes the detector and does not remove a cutoff from a fixed one.
- The paper is right to infer no preferred slicing of nature.

**Calculations and error control.** Equation (9) is valid, but it exceeds 1 for all four printed protocols (1.41, 1.41, 7.05 and 12.7), so the example illustrates only the necessity half. Equation (11) supports the stated gap of 0.919. Equation (19) is nearly tight: at time separation 2, distance 5 and ε = 0.1, its two sides are 9.07 × 10⁻⁴ and 9.30 × 10⁻⁴.

**Executable material.** As far as reading can show, the scripts implement the printed formulas and the files in `results/` agree with them. `consistency.py` applies zero-width pulses directly to the state vector, which is a real second route to Eq. (10), although it takes its mode weights from `model.py` when n ≠ 2. The digest check in `check_paper.py` shows that the text is unchanged, not that it is correct.

## Independent rework

1. **Least ripple (§4.1).**
   - With z = e^{2iθ} and cos θ = sin(y/2), the band |y| ≤ Sπ becomes |cos θ| ≤ ρ. Normalize P(1) = 1 and average the real part of e^{−inθ}P at ±θ. This gives a real polynomial Q of degree at most n, with Q(1) = 1 and |Q(ρx)| bounded by the ripple on [−1, 1].
   - If the ripple were below 1/Tₙ(A), then Tₙ(x) − Tₙ(A)Q(ρx) would have n zeros between the extrema of Tₙ and another at x = A. That is too many for its degree.
   - For attainment, M(z) has trace A(1+z) and determinant z, so tr Mⁿ = 2e^{inθ}Tₙ(A cos θ), with nonnegative coefficients.
   - For n = 2 and A = 2 the weights are (2, 3, 2)/7, and |P| = 1/7 at y = 0 and y = ±π/3. This is the expected three-point equioscillation.

2. **Necessity (§4.3).** Write D(c) = I − 2cc† and a₀ for the paper's `a_*`.
   - Direct multiplication gives D(a)D(b) = −Rot(2ϑ). A round is therefore the identity when A goes first and Rot(4ϑ) when B goes first. The readout gives 0 and sin²((4k+1)ϑ).
   - With k = ⌊2a₀/ϑ⌋ and ϑ < 2a₀, I get (3k+2)ϑ < 10a₀ < δ/2 ≤ Nϑ, so the slots fit.
   - The final angle exceeds 8a₀ − 3ϑ > 2a₀ and stays below 5/8, so the gap exceeds a₀².
   - Two pulses per slot, each with norm error 2sm, give the 8smJ of Eq. (11).

3. **Sufficiency (§4.2).** The commutator [C_A, C_B] = h̄|A⟩⟨B| − h|B⟩⟨A| has norm exactly |h|, where the paper uses 2|h|. Only pulse pieces with delay between vπ and v′π change order, so one slot costs at most R|αβ| in norm. For pure states a probability changes by no more than the norm distance. Equation (9) is therefore correct, and its 4R can be replaced by R. For the single-pair row this turns a vacuous 1.41 into 0.35.

4. **Path model (§5.1–5.2).**
   - Identity (16) follows from D_h + D̄_h = [Y_h, Y_h], with the preparation terms cancelling. Contraction with the mode covector vanishes on current differences Z, so the time component of Z is bounded by its spatial length. Positivity follows.
   - The two Gaussian integrals give (1/π)/(ε² + 2iεΔ⁰ − Q), which is Eq. (18).
   - Reversing the order changes D_i by −(2i/π)∬W Im G_ε. The identity G_ε − 1/Q = (ε² + 2iεΔ⁰)/[Q(Q − ε² − 2iεΔ⁰)] gives Eq. (19), because both denominator factors are at least η in modulus.

5. **Surviving term (§5.3).** Let H keep one charge at rest at each station. Let P displace A's charge by ξ(t) and Q′ displace B's by ζ(s) along the same transverse axis, both vanishing with their velocities at the ends. To lowest order in each displacement, with τ = s − t, Eq. (20) gives

   C₀ = −4 q_A q_B ∬ ξ(t) ζ(s) (L² + τ²)/(L² − τ²)³ dt ds.

   This is nonzero whenever ξ and ζ are nontrivial and each keeps one sign.

## Checks performed

All checks were done by reading and by hand. I ran and compiled nothing.

- The five derivations above and the comparison coupling in problem 1.
- Proposition 1, both finite failures, the packet and recoil phases, the writer, one transport step and the cut examples of §6.
- Every number in the seven results files, the fractions exactly and the decimals to roughly the printed precision.
- A static reading of all scripts and tests against the formulas.

## Problems in order of severity

**P0.** None found.

### P1

**1. The premise behind the ring's order sensitivity is not listed, and its effect is credited to the finite band.**
- *Location:* the [Assumed] paragraph of §3, which omits the coupling; §3.1 ("A local emission lowers one hand", HA = HB = 0); the abstract; §4.4; §7.
- *Issue:* The ring keeps only "lower a hand and emit" and its adjoint. The drives at A and B then fail to commute by |h(y)|, the whole transfer amplitude of Eq. (5).
  - In a coupling linear in the field, σₓ ⊗ Φ, spacelike commutation comes from cancellation between that process and "raise a hand and emit". Exchanging two short pulses then multiplies the evolution by exp(±2iαβ Im h(y) σₓᴬσₓᴮ), so only Im h matters.
  - With the paper's choice f = g, Im h(0) = Σ|f_j|² sin(jπ) = 0. The three-mode example sits exactly at y = 0. With the same modes and weights, the two orders would agree in the zero-width limit, where the paper finds 0 and 0.923.
  - The omitted process cannot be dismissed as off-resonant. The hands have zero energy, so both processes oscillate at the same frequencies.
  - Section 5 uses a field-linear law and shows the same thing: the real part cancels from the order change.
- *Consequence:* Theorem 2 is a correct theorem about excitation-conserving exchange. Its necessity half and the value R do not transfer to finite-band detectors in general. It is not the finite-cutoff counterpart of Theorem 4.
- *Remedy:* List the selection rule under [Assumed], name it in the abstract and Theorem 2, and reword the sentence in §7. A field-linear version would be a natural addition. Equation (9) already holds for it with the same weights, because |Im h| ≤ R, but necessity leads to a different extremal problem.

### P2

**2. The abstract's claim that a real unread-field term "can survive" is not demonstrated.**
- *Location:* abstract; §5.3 after Eq. (20).
- *Issue:* The text requires a nonzero integral and persistent visibility but establishes neither. Continuously differentiable paths are not enough. A merely continuous velocity can radiate an unbounded photon number as ε → 0, which drives the overlaps to zero.
- *Consequence:* The paper supports only a conditional statement. The claim is nevertheless true. Step 5 supplies a nonzero integral, and Lipschitz velocities keep the photon number finite, because the leading high-frequency terms cancel at matching endpoints.
- *Remedy:* Add the regularity condition and one explicit pair of paths.

**3. The area bound in Theorem 2 is ambiguous.**
- *Location:* Theorem 2, "for each fixed bound on the absolute areas, if and only if"; abstract, "bounded-area pulses".
- *Consequence:* The converse uses areas up to π. For a bound below π the printed sequence is not allowed, and necessity is unproved.
- *Remedy:* State the converse for bounds of at least π, or add a weak-pulse version. The slots (α, β), (0, −β), (−α, 0) look promising. A first gives the identity, while B first moves the excitation from hand A to hand B by about αβ|h| per round. I checked this only to leading order.

**4. The example and scripts leave much of the theory unexercised.**
- *Location:* §4.4; `consistency.py`; `tests/test_checks.py`.
- *Consequence:* No script simulates a finite-width or overlapping pulse, a non-optimal profile, or any path from §5. The README describes these limits fairly, so this is a gap and not a misstatement.
- *Remedy:* Three additions would cover most of it.
  - Integrate the five-dimensional three-mode system at finite width and with overlap.
  - Run the same eight-slot sequence at n = 8, where the contrast should fall to about 2.3 × 10⁻⁷ and Eq. (9) gives 0.0047.
  - Compare both orders of F for one pair of smooth paths.

**5. The supplied file tree would fail its own integrity check.**
- *Location:* `validate()` in `reproduce.py`; `SHA256SUMS`.
- *Consequence:* The files on disk must equal the manifest, and the manifest omits `results/*.csv`. If `results/` is part of the distributed directory, the documented command stops before computing anything. If it was added only for review, there is no fault. The "independent reports" mentioned in the paper and README are also absent from both the bundle and the manifest.
- *Remedy:* List or explicitly exclude these files, and test the command on the published tree.

**6. Some wording is broader or less informative than the proofs.**
- *Location:* abstract; §3; §5.
- *Consequence:* The abstract does not say that amplitudes and analyzer are the same in both orders. "Charged detectors" overstates the ring, where the mutual push is removed as a scalar and no charge enters Eqs. (5)–(10). Section 5 does not identify the order change as the field commutator or give its charge units.
- *Remedy:* One clause for each.

**7. Notation is overloaded and some terms are undefined.**
- *Location:* throughout. A is a station and 1/ρ. B is a station, √(A²−1) and the exponent matrix. D is a modulus, a reflection and an action. The letter s is chart time, pulse width and an integration variable. "Lamp", "push", "filed" and "Exchange Physics" are not defined.
- *Consequence:* Checking Theorem 2 is slower and more error-prone than it needs to be.
- *Remedy:* Rename the repeated symbols and define the terms.

## Mathematical status and practical usefulness

The theorems stand on their written proofs. The empirical status is nil, since no apparatus or data are examined. A clean run of the scripts would confirm the arithmetic of the examples, sampled values of the Chebyshev response and the two Gaussian integrals. It would not bear on the theorems, and the README says so.

Two pieces are reusable:

- **Mode weights.** `model.powers` gives exact nonnegative Dolph–Chebyshev weights for rational A.
- **Error bounds.** Equations (9), (11) and (19) are explicit and finite. Equation (9) yields a mode-count rule, n ≥ arcosh(4NM₀²/tolerance)/arcosh(1/sin(πS/2)). For S = 1/3, eight slots, areas up to π and tolerance 0.01, this gives n = 9, or ten modes.

These could guide cutoff choices in numerical models with exchange coupling. The rest of the code is tied to this manuscript: `profile()` fixes A = 2, and `check_paper.py` tests the text. The drives, transport and lossless storage are inputs, so there is no apparatus here to build. That is the reason for the second verdict.

## What is solid, and at what scope

- Proposition 1, for any finite partially ordered set of norm-preserving updates.
- The least ripple, for all complex mode coefficients with fixed arrival modulus, every n and 0 < S < 1.
- Theorem 2, for the lossless one-excitation ring with exchange coupling and orderings by t − vx with |v| ≤ S. The converse holds for area bounds of at least π, with no limit on strength or duration.
- Proposition 3 and Theorem 4, for finitely many prescribed charges in transverse motion with d < L, under light law (12)–(14). Amplitudes, preparation, damping and analyzer must be common to both orders.
- The arithmetic of all four tables.

## Confidence

| Claim | Confidence | Reason |
|---|---|---|
| Prop. 1, least ripple, Prop. 3 | Very high | Short proofs, each step re-derived |
| Theorem 2 | High | Both directions re-derived. Residual risk lies in the compressed overlap limit, which I could not test numerically. |
| Theorem 4 | High | Integral and bound re-derived; the result agrees with the standard vanishing of the commutator |
| §4.4 numbers | Very high | Exact fractions reproduced |
| Survival of a real term | High as physics, low on the paper's own support | Rests on my leading-order calculation and regularity argument |
| Ring result as a general cost of a finite band | Low | Fails for a field-linear coupling at the paper's own example |
| Scripts run cleanly | Moderate | They read correctly, but I did not execute them, and the manifest question is open |

## What could change this assessment

**Upward**
- A field-linear version of Theorem 2, or a derivation of the exchange coupling valid for the short, strong pulses of §4.3.
- One switched detector whose controlled limits reproduce both calculations.
- Finite-width and overlapping simulations that respect Eqs. (9) and (11).

**Downward**
- A pulse list on the ring that violates Eq. (9), or an error in the overlap limit.
- A demonstration that local splitting and recombination cannot keep the amplitudes and analyzer of §5 order independent. That would leave Theorem 4 with no detector content.
- Scripts that fail on a clean copy of the nine manifest files, or results that differ beyond last-digit rounding.

## Not verified

- Execution of the scripts and tests, compilation of the LaTeX source, the SHA-256 values, and whether `results/` was produced by these scripts.
- The cited references, the links, the companion repository and the independent reports.
- Novelty against the literature. Calling the commutator fact behind Theorem 4 standard rests on my general knowledge, not on a source I could check here.
- My own additions: the field-linear comparison in problem 1, the surviving term C₀ and its regularity condition, and the weak-pulse sequence in problem 3. I derived these by hand and they have had no numerical or independent check. The author should confirm them before relying on them.
- Whether any laboratory system realizes the ring's coupling, controls and storage closely enough for Theorem 2 to apply.