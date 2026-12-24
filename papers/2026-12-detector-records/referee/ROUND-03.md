Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE

Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Summary

The paper proves two separate results about the order in which operations are applied in specified models. For one excitation exchanged with n+1 ring modes, it finds the smallest possible peak response R_n at order-reversible delays, and shows that some design keeps all admitted clock orders in agreement over N_n coherent uses exactly when N_nR_n → 0. For charges on prescribed paths with an assumed light law, it shows that reversing two complete spacelike-separated operations changes every joint probability by an amount that vanishes with the damping ε. I reworked both proofs by hand and found no error; whether either model describes a real switched detector remains open, as the paper says. The most important issue is that the assumed light law gives interfering histories a relative phase growing like 1/ε, so with fixed phases the individual probabilities generally oscillate and do not converge, a question the paper calls open although its own law settles it. The results should be read as agreement between two orderings of one laboratory-defined model, not between the finished predictions of two relativistic observers.

## Central claims and their support

Theorem and equation numbers are inferred from the LaTeX source, which I did not compile. Theorems and propositions share one counter.

| Claim | Location | Status | Support found |
|---|---|---|---|
| All admissible orders agree if and only if every adjacent exchange passes in context | Prop. 1, Sec. 2 | Proved | Correct; standard chain of adjacent swaps |
| Smallest peak response at reversible delays is R_n = 1/T_n(1/sin(πS_n/2)) | Thm. 2, Sec. 4.1, eqs. (6), (8) | Proved | Reworked; correct |
| Two clocks' probabilities differ by at most 4R times the sum of area products, overlaps included | Sec. 4.2, eq. (9) | Proved in the exchange model | Reworked; correct, constant not optimal |
| Uniform agreement is achievable if and only if N_nR_n → 0 | Thm. 2, eq. (7); Sec. 4.3, eqs. (10), (11) | Proved in the exchange model | Reworked; correct |
| Clocks can agree while B responds early, with probability 25/49 | Sec. 4.4 | Calculated | Recomputed; correct |
| Recoil, writing and transport preserve the hand probabilities | Secs. 3.1, 3.3, eqs. (3), (4) | Derived from assumed controls | Algebra checked; realizability assumed |
| Light law for prescribed currents | Sec. 5, eqs. (12)–(14) | Assumed premise | Coherent-state structure checked; not derived from a detector |
| That law gives nonnegative probabilities summing to one | Prop. 3, eqs. (15), (16) | Proved from the law | Reworked; correct |
| Order differences vanish as ε → 0 | Thm. 4, eqs. (17)–(19) | Proved, given the law and order-independent splitting, phases, damping and analyzer | Reworked; correct |
| The joint multiplier has a real positive limit | Sec. 5.3, eq. (20) | Proved; size and visibility left open | Correct; misdescribed in the abstract |
| A restarted calculation needs the full state, including earlier radiation | Sec. 6 | Prose argument with worked algebra | Checked; correct |
| The parameter v stands for a moving observer | Title, abstract, Secs. 3, 3.2 | Physical identification | Not derived |
| Both models describe one detector | Sec. 7 | Stated as open | None claimed |

## Examination

**Hypotheses.** Theorem 2 assumes exchange-only coupling, equal hand energies, lossless storage, rectangular pulses of equal width within a slot, unit response at arrival, and a start with A excited. All are stated. The order dependence comes from the exchange rule together with the mode cutoff. The product of the two drives is h(y)|B⟩⟨A|, which is nonzero at spacelike delays.

**Circularity.** I found none in Theorem 2. In Theorem 4, part of the conclusion is supplied by hypothesis. Splitting and recombination are declared order independent, so only the field-mediated cross term is tested. The paper discloses this, but the theorem is not evidence that a complete detector is order independent.

**Measurement.** Each write commutes with the distant drive, because that drive annihilates the state in which the local hand is up. The necessity result is also more robust than the paper claims. In the ideal sequence both hands are empty after every slot before readout, so reading them there would not change eq. (10).

**Conventions.** The metric signature, the right-to-left order of factors, the recoil phase in eq. (3), the delay convention in eq. (5) and the sign of the damping term in eq. (18) agree with one another and with the code.

**Alternatives.** Two extensions of Theorem 2 look within reach. Both are my own derivations.

- *Linear coupling.* For a zero-gap coupling of the form σ_x φ on the same modes, the commutator of the two drives is −2i Im h(y) times σ_x at A and σ_x at B. Its norm is at most 2R, so the argument for eq. (9) carries over once the recoil reduction is extended to several photons. The necessity half does not carry over automatically.
- *Error size.* The paper says it has no matching upper and lower estimates. For even n and the optimal profile, |h(0)| = R_n with a real relative phase. Store half the probability in hand B by a transfer at arrival, run the k rounds, then read out with a B-only pulse of area ±π/4. The B probabilities are ¼(1+sin ϑ)² and ¼(1+sin((4k+1)ϑ))², using 3k+4 slots. For small kϑ the gap is about 2kϑ, which is linear in N_nR_n, so eq. (9) has the right order for that profile.

**Error control.** Eqs. (9), (11) and (19) are explicit and correct. The path quadrature has no certified error, as the README says. Successive grid differences fall by a factor of about four, as expected for a second-order rule, and the last ones are below 2×10⁻⁵.

**Limits of interpretation.** Passing the criterion does not certify causality. In the paper's own example B responds at delay 2π/3, before light arrives at π, although all admitted clocks agree.

## Steps reworked independently

1. **Smallest response.** M(z) has trace ζ(1+z) and determinant z. For z = e^{2iθ} its eigenvalues are e^{iθ}μ^{±1} with μ + 1/μ = 2ζ cos θ, so tr Mⁿ = 2e^{inθ}T_n(ζ cos θ). This gives the attained profile, and for n = 2, ζ = 2 it gives (4+6z+4z²)/14. A smaller response would give T_n(x) − T_n(ζ)Q(ρx) at least n+1 zeros at degree at most n, a contradiction.

2. **Necessity.** With a = (1,0) and b = (sin ϑ, cos ϑ), the product D_aD_b is minus a rotation by 2ϑ. One round is therefore the identity when A goes first and a rotation by 4ϑ when B goes first, which gives eq. (10). The choice of k gives (4k+1)ϑ > 2a_* and (3k+2)ϑ < 10a_* < δ/2 < Nϑ. The sequence fits, and the gap depends only on δ. For sin ϑ = 1/7, sin 5ϑ = 11041/16807 and sin 9ϑ = 38774593/40353607. Their squares are 0.431555 and 0.923272, as tabulated.

3. **Sufficiency.** Two clocks differ only in the order of pulse pieces whose delay lies between vπ and v′π, where |h| ≤ R. Summing the K² exchanges gives eq. (9). The commutator norm is exactly |h|, and a probability changes by at most ‖ψ−φ‖ between unit vectors, so the constant 4 can be lowered to 1.

4. **Spacelike estimate.** The phase matrix has eigenvalues Δ⁰ ± |Δ|, and the two Gaussian integrals give eq. (18). Since Q ≤ −η, both denominators have modulus at least η, which gives eq. (19). The real 1/Q term cancels between the two orders.

5. **Self phase (not in the paper).** For one charge near coincidence, set |Δ| = vτ. Then ∫₀^∞ dτ/[(τ−iε)² − v²τ²] = (i/ε) artanh(v)/v. Hence arg F_ij contains

   −(1/πε) Σ_a q_a² ∫₀^d [g(v_ia) − g(v_ja)] dt, with g(v) = (1−v²) artanh(v)/v = 1 − 2v²/3 − 2v⁴/15 − …

   For the README's paths I get −0.0172/ε. The supplied grid-256 values imply phases of 0.0007, −0.0061 and −0.0352 rad at ε = 1, 1/2 and 1/4. Fitting a/ε + b + cε to them gives a = −0.0171.

6. **Limiting multiplier (not in the paper).** Expanding the zero-damping integral C₀ in powers of 1/L² for the same paths gives C₀/π ≈ −1.836×10⁻⁴. Extrapolating the three supplied values in ε² and ε⁴ gives the same number.

## Problems in order of severity

**P0.** None found.

**P1-1. Individual path probabilities do not converge for fixed phases.**
- *Location:* last two sentences of the abstract; last paragraph of Sec. 5.2; README, "zero additional phases".
- *Problem:* The paper says self phases "can still vary" with ε and leaves convergence open. Step 5 shows that eqs. (12)–(14) force a relative phase proportional to 1/ε unless the two histories have equal integrals of g.
- *Consequence:* Where contrast survives, both orders give port probabilities that oscillate together as ε → 0. Theorem 4 stays true, but the paper's own example has no limiting prediction for the two observers to share. A phase proportional to proper time does not repair this in general. It can match the v² term of g but not the v⁴ term, because the damping is isotropic only in the laboratory.
- *Remedy:* State the divergence. Then either specify c_i(ε) or use mirror-image detours at each station, whose equal speeds cancel the divergent terms. If accelerations have bounded variation, the contrast also has a nonzero limit. The example could then show a limiting joint correction.

**P1-2. "Moving observers" are order prescriptions here.**
- *Location:* title; opening of the abstract; "ceiling" in Theorem 2; Sec. 5.2.
- *Problem:* In the ring model, v enters only as an offset vπ in the relative order of the A and B pulses. Sec. 3 disclaims Lorentz symmetry of the ring and Sec. 3.2 calls the clock rule "proposed", but the abstract says neither. In Theorem 4 both clocks carry the laboratory's damping. The paper notes that a cutoff isotropic in each observer's coordinates "changes the question". By step 5 it also changes the answer: for histories with unequal speeds, the 1/ε coefficients differ between clocks of different |v|, starting at order v².
- *Consequence:* A reader of the abstract could take N_nR_n → 0 as a test of relativistic consistency, which it is not.
- *Remedy:* Say in the abstract and in both theorems that the comparison is between clock-order rules applied to one laboratory-specified instrument.

**P2 items**

1. **Multiplier in the abstract.** "A real-valued multiplier" is inaccurate at positive damping. The supplied imaginary parts run from −4.8×10⁻⁶ to −1.5×10⁻⁶, and only the limit is real. Say that the multiplier has a real positive limit.
2. **Limit left unevaluated (Sec. 5.3).** C₀ has a bounded integrand and can be computed directly. Step 6 gives a limiting multiplier of about 0.99982, so the example does have a nonzero limiting correction, though a very small one.
3. **Weak numerical tests.** The pulse bound is 12.7 and 29.6 in two of the three cases, so it cannot fail there. In the third it is 0.0047 against an observed 2.3×10⁻⁷. The path bound at ε = 1 is 0.23 against about 2×10⁻⁷. The unit-diagonal and three-history checks hold algebraically for any Hermitian kernel. State this, and add a case near the bound.
4. **Missing reports.** The README says a referee directory is covered by the manifest, and the paper cites independent reports. The supplied SHA256SUMS lists none. Since `validate()` rejects unlisted files, adding reports without updating the manifest would make the reproduction command fail.
5. **Placement of eq. (9).** This finite bound is the most usable result but is missing from the statement of Theorem 2. It also holds for arbitrary integrable pulse envelopes, with areas replaced by integrated absolute strengths.
6. **Notation.** D, M, P, Q, K, h, r, s and u each carry several meanings, and Sec. 5 reuses ring symbols. "Exchange Physics" is introduced without a definition or reference.

## Computations: status and usefulness

**Mathematical and empirical status.** The proofs do not depend on the code. The code evaluates examples with exact rational tables, a separate state-vector calculation, finite-width evolution and path quadrature. There are no measured data, as the paper states, so nothing here is empirically tested.

**Practical usefulness.** Three pieces can be reused in truncated-mode simulations with exchange-only coupling: the bound in eq. (9), the nonnegative mode powers from eq. (8), and the reflection sequence as a stress test. They budget order dependence only and do not establish causality. The scripts are tied to the paper's settings, including speeds up to 1/3, damping between 1/4 and 1, and one path geometry. The apparatus is not a buildable design, since it needs lossless storage, ideal exchange coupling and peak drive that grows as pulses shorten.

## What is solid, and at what scope

- The minimal response and its realization with nonnegative powers, for n+1 consecutive modes with unit arrival response and any ceiling 0 < S < 1.
- The finite bound in eq. (9), for any number of separated slots, any widths and any finite areas in the exchange model.
- The threshold N_nR_n → 0 in that model, with no claim about peak strength or elapsed time.
- Positivity and normalization of eq. (15) for the assumed light law at each ε > 0.
- Theorem 4 and its finite-ε bound, for finitely many histories, strictly spacelike stations, opposite complete orders and common laboratory data.
- The real positive limit of the joint multiplier when the third history H is attainable.

## Confidence

| Claim | Confidence | Reason |
|---|---|---|
| Minimal response | Very high | Short argument, reworked in full |
| Threshold theorem, within its model | Very high | Both halves reworked; tabulated values reproduced |
| Positivity and Theorem 4, given the light law | Very high | Algebra and estimate reworked; supplied order differences shrink roughly in proportion to ε |
| Divergent self phase (my finding) | High | Analytic coefficient agrees with the supplied outputs to about 1% |
| Four printed tables | Very high | Recomputed by hand |
| Diagnostic outputs | Moderate to high | Spot-checked only |
| Reading as a statement about relativistic observers or real detectors | Low | Not derived in the files |

## What would change this assessment

**Upward**
- A derivation of the paths, amplitudes, recoil and readout from one switched detector, with controlled error in both orders.
- A proof that individual probabilities converge, using stated phases or mirror-image detours.
- A necessity result for a coupling beyond the exchange rule.

**Downward**
- A calibrated profile with peak response below R_n, or an inverted pulse pair with delay outside |y| ≤ S_nπ. Either would break Theorem 2.
- Order dependence in the splitting or recombination of a real device. Theorem 4 would remain true but would not apply to it.
- Regenerated outputs that differ from those supplied.

P1-1 can be tested directly. If it is right, the path code extended to ε = 1/8 and 1/16 on fine enough grids should give phases near −0.10 and −0.24 rad. Values that level off instead would refute it.

## Checks made, and what I could not verify

**Done by hand**
- The six steps above, plus Prop. 1 and the centering identity and positivity argument in eq. (16).
- The recoil, writing and transport algebra, and the Sec. 6 examples.
- The clock and masking tables, 25/49, the 0.00192 width error, and the path variation bounds.
- The nine-mode and equal-power ordered pulse outputs.
- A dipole-order estimate of ln|F| at ε = 1, which gives −0.0275 against −0.0276 from the supplied data.
- A read-through of the code logic against the formulas.

**Not verified**
- I ran no code, compiled no LaTeX and computed no hashes.
- I did not independently reproduce the overlapping-pulse outputs or most of the individual path-grid values.
- I did not check the cited literature, the novelty claims, the linked repository or the independent reports it is said to contain.