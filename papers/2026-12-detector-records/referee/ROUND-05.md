Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE

Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Summary

The paper proves two separate results, each inside a stated model. On a ring with one excitation and exchange-only coupling, mode profiles can be chosen so that all clock orders agree uniformly over N separated pulse pairs exactly when N·R_n → 0, with R_n = 1/T_n(1/sin(πS/2)). For charges on prescribed paths, the difference between joint probabilities computed in two opposite complete orders vanishes as a common laboratory damping is removed. I rederived both and accept them as stated; the narrowing concerns what the ring example can be taken to show. Still open are a derivation of either model from a dynamical detector, any link between the two, and the size of the ring disagreement as distinct from its threshold. The most important issue is that the 0.92 disagreement in the three-mode example comes entirely from omitting the terms that raise a hand while creating a photon: with them restored, and the same modes, profile and delay, ideal pulses commute and the disagreement is exactly zero.

## Central claims and their support

Numbers follow the shared theorem counter: Proposition 1, Theorem 2 (length criterion), Proposition 3 (overlap matrix), Theorem 4 (two complete orders).

| Claim | Location | Support | Assessment |
|---|---|---|---|
| Order independence is equivalent to the adjacent-exchange test | Proposition 1, §2 | Proved | Correct, elementary |
| Fair single-station counts can hide opposite joint results | §2.1, masks.csv | Direct calculation | Correct |
| Ring, one excitation, exchange-only coupling, clock-order rule, lossless storage | §3 to §3.2 | Assumed premises | Stated openly, not derived |
| Records are written and compared at a meeting | §3.3, eq. (4) | Construction with supplied controls | Consistent; the threshold does not depend on the transport |
| Least ripple is R_n, attained with nonnegative mode powers | §4.1, eqs. (6), (8) | Proved | Correct |
| Order difference is at most 4R times the summed area products, overlaps included | §4.2, eq. (9) | Proved, with the slicing limit argued in prose | Correct, constant not tight |
| Uniform agreement is possible if and only if N_n R_n → 0 | Theorem 2, §4.2–4.3 | Proved from the ring premises | Correct |
| Three-mode values, gap above 0.919, early response 25/49 | §4.4, echo.csv, bounds.csv | Calculated | Correct; meaning limited by item 1 |
| Light law with common incoming vector X | §5, eqs. (12)–(14) | Assumed; physically identified with coherent radiation from prescribed currents | Usual form and normalisation |
| Overlaps give nonnegative, normalised probabilities | Proposition 3, §5.1 | Proved | Correct |
| Order differences vanish with common damping | Theorem 4, §5.2, eqs. (17)–(19) | Proved | Correct; familiar spacelike commutation made quantitative |
| The joint overlap carries a multiplier with a positive real limit | §5.3, eq. (20) | Proved | Correct |
| A changed starting cut can alter later predictions | §6 | Direct calculation | Correct |

## Examination

**Premises.** Theorem 2 needs:
- a single excitation and exchange-only coupling
- equal pulse widths within a pair, and pairs whose mutual order is the same for every clock
- lossless phase storage
- no limit on peak strength or elapsed time

The paper states all of these. Unit response at arrival is not a delicate assumption. The extremal argument scales linearly, so a response of modulus r still forces a ripple of at least r·R_n. In the path model, X affects only relative phases, so contrasts do not depend on it.

**Circularity.** I found none in the proofs. In both models, though, the outcome follows from the law put in. The ring pulses disagree because exchange-only couplings do not commute at spacelike separation, and Theorem 2 measures how much. The path orders agree because the light law uses lightlike modes with an invariant measure, up to the damping, and because the incoming field is fixed on one surface. Neither result is evidence about nature, and §7 says so.

**Conventions.** The delay is y = u − t. The bracket [a,b] is linear in its first entry, which holds the earlier current. With these choices the sign in eq. (18) is right, and `mode_pair`, `seed` and `action` in diagnostics.py agree with it. Integrating out the overall phase of u turns eq. (12) into d³k/(4π²|k|), the standard weight for Gaussian charges.

**Measurements.** There are no data. The readout in §3.3 is a set of supplied Hamiltonians, and every probability is calculated.

**Error control.** Eq. (11) is valid but loose. It allows 0.00192 in the printed case, while the direct evolution differs from the ideal value by about 10⁻¹⁰. The path quadrature has no certified error. Its last refinement changes values by up to 1.9×10⁻⁵.

**Executable material.** The scripts implement the printed formulas, and I found no sign or indexing error. The string and digest checks in check_paper.py guard against edits and say nothing about the theorems, as the README states.

## Steps reworked independently

**1. Least ripple.** With z = e^{2iθ} and cos θ = sin(y/2), the band |y| ≤ Sπ becomes |cos θ| ≤ sin(πS/2). Averaging over ±θ leaves a real polynomial of degree at most n in cos θ, equal to 1 at cos θ = 1. The usual sign-alternation count gives the bound.

The trace t_n of M(z)^n obeys t_{n+1} = ζ(1+z)t_n − z·t_{n−1}, so t_n = 2e^{inθ}T_n(ζ cos θ). Its coefficients are nonnegative because the entries of M are. This yields a closed form the paper could quote: R_n = 2/(cⁿ + c⁻ⁿ) with c = cot(πS/4). For S = 1/3, c = 2+√3, giving 1/7 at n = 2 and 1/18817 at n = 8, as in crosschecks.csv.

**2. Length criterion.**
- *Sufficiency.* C_B(u)C_A(t) = h(u−t)|B⟩⟨A|, so the commutator norm is exactly |h|. Two clocks order a pair of slices differently only if its delay lies between vπ and v′π. Each inverted pair therefore costs at most R_n times its area product.
- *Necessity.* D_aD_b is a rotation by 2ϑ − π. B-first rounds therefore rotate the field by 4ϑ each, while A-first rounds cancel. The B-up probabilities are sin²((4k+1)ϑ) and 0.
- *Constants.* With a_* = min(δ/32, 1/16), the list fits within N slots, the angle lies between 2a_* and 10a_* < π/2, and the final gap exceeds a_*²/2.
- *Numbers.* For sin ϑ = 1/7, sin 5ϑ = 11041/16807 and sin 9ϑ = 38774593/40353607. Their squares are the printed 0.431555 and 0.923272.

**3. Order change on prescribed paths.** Diagonalising the phase matrix gives two complex Gaussian integrals and eq. (18). Reversing a cross-station pair changes the action by ∓(2i/π)·W·Im G_ε, where Im G_ε = 2εΔ⁰/|Q − ε² − 2iεΔ⁰|². This is first order in ε and within the paper's bound. The quarter-delay differences in diagnostics.csv are 1.97×10⁻⁷, 1.02×10⁻⁷ and 4.7×10⁻⁸ at ε = 1, 1/2 and 1/4. They halve as required.

**4. Path contrast.** A small-velocity estimate, neglecting the skew of the detours, gives −ln|F_PQ| ≈ 0.027 at ε = 1 and 0.186 at ε = 1/4. The tabulated ports give 0.0276 and 0.200.

## Checks I could do

- **By hand:**
  - the derivations above, both propositions and the §6 example
  - all four printed tables
  - the constants in eqs. (9)–(11) and (19)
  - the pulse bounds 12.69, 29.61 and 0.00472, and the path bounds 0.231, 0.104 and 0.0491
  - the convergence of the path quadrature, whose successive changes fall by a factor of about 4, as a midpoint rule should
- **By reading:** every Python file against the formulas. The digest in check_paper.py matches the main.tex entry in SHA256SUMS as a string.
- **Not done:** I ran no code and computed no hash.

## Problems in order of severity

**P0.** None found.

### P1

**1. The main ring example lacks the control that fixes its meaning** (abstract; opening of §3; §4.4).

The exchange rule drops the terms that raise a hand while creating a photon, and their adjoints. The hands have equal energy, so no fast oscillation justifies this, as the paper concedes. Restore the terms with the same modes and profiles, and each drive becomes σ_x times a field operator, with

[H_A(t), H_B(u)] = −2i Im h(u−t) σ_x^A σ_x^B.

In the example h(0) = −1/7 is real. Ideal pulses then commute, and the eight-slot disagreement falls from 0.92 to zero. At the printed width it stays below 10⁻³. At y = π/3, Im h = −√3/14, so a finite mode set can still produce an order effect, but with a different size and at different delays.

*Consequence:* the printed number measures the omitted terms, not the finite mode count or the clock change alone. The paper says necessity is specific to the exchange rule, but not that its own example vanishes without it. Theorem 2 is unaffected.

*Remedy:* state this control in §4.4 and the abstract. It is exactly solvable. Reversing every pair of ideal pulses multiplies the evolution by exp(±2i σ_x^A σ_x^B Σ α_ℓβ_ℓ Im h(y_ℓ)). A companion criterion with |Im h| in place of |h| looks within reach.

### P2

**2. Three zero-damping questions left open can be settled for the companion paths** (§5.2 after the proof; §5.3; README, "Finite settings").

- *Contrast.* Suppose the velocities are Lipschitz. For each light direction n̂, use t + n̂·x(t) as the integration variable. The difference between two alternatives is then the transform of a compactly supported Lipschitz function, which makes the radiated weight finite uniformly in n̂. Every |F_ij| has a strictly positive limit. For the companion paths I estimate about 0.65 for |F_PQ|.
- *Phase.* The self-action gives Im D_i ≃ −(1/πε) Σ_a q_a² ∫g(v_ia)dt, with g(v) = (1−v²)·artanh(v)/v. For the companion paths this predicts arg F_PQ ≃ −0.0172/ε. Fitting A/ε + B + Cε to the three tabulated dampings gives A = −0.0171.
- *Multiplier.* The cross-station integral is nonsingular at ε = 0. A small-excursion expansion gives C_0/π ≈ −1.83×10⁻⁴, consistent with the trend 0.999846, 0.999824, 0.999818.

*Consequence:* with c_i = 0, the companion port probabilities oscillate and have no limit. "Could" in §5.2 is "does" for this example. The limiting multiplier there is also not one.

*Remedy:* add the contrast lemma, use the freedom in c_i(ε) to cancel the 1/ε term, and evaluate C_0 directly. I have not bounded the remainder in the phase law.

**3. The size of the ring disagreement is left loose** (§4.2–4.3).

The proof's lower bound is quadratic in N·R and its upper bound is linear. A different two-slot list in the three-mode example gives a first-order gap:
- Slot one has delay π and areas (π/4, π/2). Slot two has delay 0 and areas (π/2, −π/4).
- B is up with probability 16/49 when A goes first in slot two, and 1/4 when B does.
- The gap is 15/196 ≈ 0.077, against 1/49 ≈ 0.020 for the paper's two-slot list.

A general linear lower bound would need control of a relative phase for every profile, which I have not shown.

The constants can also be tightened. Eq. (9) holds with R in place of 4R, eq. (11) with 4smJ in place of 8smJ, and the §5.2 total-variation bound with 2D_* in place of 4D_*.

*Remedy:* add such a list and the sharper constants.

**4. A useful corollary is missing** (§4.4, final paragraphs).

Near S = 1, n·ln cot(πS/4) ≈ πn(1−S)/2. The ceiling can therefore approach light speed if 1 − S_n stays well above (2/π)·ln N_n/n. Every fixed delay before arrival then enters the controlled band. This partly answers the paper's own warning that agreement can be misleading.

*Remedy:* state it.

**5. The switching is much faster than the mode cutoff** (§4.3–4.4).

The example uses width 10⁻⁵ with highest retained frequency 3. Nothing explains why such switching leaves higher modes alone. The package contains a more convincing case that the paper does not quote. With overlapping pulses of width 0.3 and speeds ±0.04, the B-up probabilities are 0.051 and 0.824 (`three_overlap` rows, diagnostics.csv).

*Remedy:* quote that case and list isolation of the retained modes as a premise.

**6. The numerical test of opposite orders is nearly degenerate** (`path_grid` and `path_rows` in diagnostics.py; README table).

Im G_ε is odd in Δ⁰ and the two windows coincide, so the order change cancels exactly for straight paths. The remaining 2×10⁻⁷ comes from the small skew of the detours, against a bound of 0.23. The code also refuses ε below 1/4.

*Remedy:* use motions strongly skewed in time, and treat the self-term analytically to reach smaller ε.

**7. Presentation.**
- The two models share no technical step and read as two papers.
- Symbols are heavily reused. D is a modulus, a reflection, an action and a bound. K is a kernel, a slice count and a covector. The letters s, h and H also change meaning.
- "Exchange Physics" labels the approach without adding content.
- In §4.2, "a retained finite reference and common lossless continuation" needs explanation.
- consistency.py calls itself independent but takes most mode powers and its example targets from model.py. Its direct pulse evolution is the independent part.

*Remedy:* restate Theorem 2 with numbered hypotheses, rename the symbols and move the §3.3 transport to an appendix.

## Mathematical status and practical use of the computations

**Mathematical status.** Theorems 2 and 4 rest on proofs. The tables illustrate them and add no support. Nothing here is empirical.

**Practical use.** The pulse code is reusable for testing simulations of exchange-only models along different time slicings. It offers exact benchmarks and direct finite-width evolution. Eq. (9) also gives a design rule: with the stated weights, n ≥ ln(8NM₀²/tol)/ln cot(πS/4) keeps the order error below tol. It does not certify causal behaviour, because delays between Sπ and π remain uncontrolled.

The path code is a diagnostic for ε between 1/4 and 1. It should not be used for zero-damping predictions until the phase in item 2 is removed. Neither part supports designing an instrument.

## What is solid, and at what scope

- **Least ripple and its realisation:** every n and every 0 < S < 1, for all calibrated complex profiles.
- **Upper bound (9):** any two clocks within the ceiling, overlapping pulses and finite areas, in the one-excitation exchange-only sector.
- **Threshold N_n R_n → 0:** the same sector, with separated pairs, ideal storage and unlimited peak strength and time.
- **Early response despite agreeing clocks:** exact in the three-mode example.
- **Theorem 4 with bound (19):** finitely many alternatives, continuously differentiable sublight paths, d < L, a fixed analyzer, and common damping and incoming field.
- **Proposition 3 and identity (20):** every ε > 0.

## Confidence

- **Very high** for the least ripple, Theorem 4, the multiplier and the printed three-mode numbers. The derivations are short and complete, and hand arithmetic agrees.
- **High** for Theorem 2. I followed each step, but the slicing argument for overlapping pulses is the longest chain and is given in prose.
- **High** for the companion path values. Contrast, order difference, phase trend and multiplier all match my estimates, although I did not run the code.
- **High** for the control in item 1, which is a short exact calculation, and for the leading phase coefficient in item 2.
- **Low** for relevance to actual detectors, because the coupling rule, storage and drive strengths are all assumed.

## What would change this assessment

**Upward:**
- a derivation of the exchange rule, with an error bound, from a controllable detector Hamiltonian
- a length criterion that includes the omitted terms
- a lower bound linear in N·R for every profile
- a phase-compensated path example with proven individual limits

**Downward:**
- a gap in the slicing argument for overlapping pulses
- failure of the scripts to reproduce the supplied CSV files
- an earlier proof of the same threshold, which would reduce novelty but not correctness

## What I could not verify

- That the scripts run, that the hashes are correct, or that the supplied CSV files came from these scripts.
- The linked repository, the earlier reports it is said to contain and the institute style file.
- The content of the cited works and the novelty of either theorem.