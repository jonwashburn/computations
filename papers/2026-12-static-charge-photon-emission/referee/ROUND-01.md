Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Summary

The paper proves a conditional result. If the squared coupling g that drives normalized transverse waves equals the squared coupling d behind the static Coulomb energy, the mean photon spectrum of a prescribed out-and-back charge is fixed absolutely, and its energy integral is the Liénard power. I reworked the normalization chain and all eight table entries by hand and found no mathematical error. The premise g = d remains open: it is assumed, and nothing in the files tests it. The most important issue is that the "common interaction" is never written down; two separate rules share a number, and §9 calls deriving the common drive open, although covariance with current conservation, or causality, supplies it under statable conditions. The finite counterexample is also weaker than the abstract suggests, because it fixes a matrix element and not the interaction energy that the first observer measures.

I use the paper's symbols. Equation numbers are my count of the numbered displays in main.tex.

## Central claims

| # | Claim | Location | Kind | Support found |
|---|---|---|---|---|
| 1 | Fixing a transfer element leaves the photon amplitude free | §2, Prop. 1 | Proved, three-state model | Correct and elementary: two entries of a Hermitian matrix are independent. Limited reach (P1-2) |
| 2 | Volume on C² becomes (π/4) d³p/K on the light cone | §3, Prop. 2, Eq. (2) | Proved | Correct. Jacobian re-derived; a Gaussian gives π² on both sides |
| 3 | Invariant weights are C × volume plus a point weight at zero | §4, Eq. (3) | Proved from an assumed SL(2,C) invariance | Correct |
| 4 | U = 1/r gives C = π⁻³ and dν = d³p/(4π²K) | §4, Prop. 3, Eqs. (4)–(6) | Proved from assumed invariance, phase rule and decay | Correct |
| 5 | Two polarizations, summing to the squared transverse current | §5, Eq. (7) | Proved from assumed probe readings | Correct. The readings amount to assuming an isometry |
| 6 | d = 4π/L³ | §6.1, Eqs. (9)–(10) | Calculated from a stipulated per-wave rule | Correct |
| 7 | g = d at every wave | §2, §6.2 | Assumed premise and physical identification | Not derived, not tested (P1-1) |
| 8 | Poisson counts with mean Δ³J⊥²/(4π²K) | §6.2, Eqs. (11)–(12) | Proved from claims 5–7 and an assumed linear drive | Correct |
| 9 | Absolute spectrum and broadside value D* | §7.1, Prop. 4, Eqs. (16)–(17) | Proved, conditional on claims 5–8 | Correct. Same prefactor as the standard classical formula |
| 10 | Angular ratios | §7.2, Eq. (18), Table 1 | Calculated, with an error bound | All eight entries reproduced by hand |
| 11 | The energy integral gives the Liénard power | §8, Eqs. (19)–(21) | Proved | Correct |
| 12 | (K, p) built from complex entries are the frequency and wave vector of light | §3, Eq. (4) | Physical identification, not tagged as assumed | Not needed for claim 9 |
| 13 | An absolute count tests the premise; deriving the common drive is open | §9 | Prose argument | First part sound; second part too strong (P1-1) |

## Checks performed

I could do algebra, hand arithmetic, and reading of the code and data. I ran no code.

1. **Static constant.**
   - With a factor e^(−ηt) removed at the end, a wave of weight w contributes 2w/K to the energy, counting both time orders.
   - Taking w = e^(−εK)/(4π²K) gives U = (2/πr) ∫₀^∞ e^(−εK) sin(Kr) dK/K = (2/πr) arctan(r/ε), which tends to 1/r.
   - This is the middle member of Eq. (5) at C = π⁻³, reached without the paper's primitive.
   - The two limits commute once the observation time exceeds r.
2. **Emission weight.** Matching 2w/K to the per-wave Coulomb coefficient d/K² gives w = d/(2K). This equals the drive weight g/(2K) exactly when g = d. With Δ = 2π/L, 4π/(2KL³) = Δ³/(4π²K), which is Eq. (12).
3. **Spectrum to power.**
   - At low speed A = (QV/Ω) I(s), with s = ω/Ω and |I|² = 4 sin²(πs)/(1 − s²)².
   - Partial fractions give ∫₀^∞ s²|I|² ds = π². Eq. (16) then yields κQ²V²Ω²/(3c³), the low-speed limit of Eq. (21), without the paper's change of time variable.
   - For general β I confirmed h′ = Qz̈/B³, the angular integral in §8 and the factor (4 − 3β²)/[12(1 − β²)^(3/2)].
4. **Table 1.**
   - At s = 1 the ratio is exactly (1 − μ²)[2J₁(βμ)/(βμ)]². It gives 0.2335922, 0.7332824 and 1 at 30°, 60° and 90°.
   - At s = 3/2 a moment series gives 0.1176977, 0.3143000 and 0.3890733.
   - Both axis entries are zero.
5. **Finite model.** H_b has characteristic polynomial λ³ − 4λ² + (3 − 2b²)λ + 2.
6. **Other steps.** I also confirmed the invariant-measure argument, the oscillator solution, the unit conversions, D*, the reversal symmetry and the tail estimates.
7. **By reading only.** The series and Simpson routines in model.py implement Eq. (18) correctly, and their truncation and π bounds are valid. The CSV table matches the LaTeX table.

## Problems in order of severity

**P0.** None found.

### P1-1. The "common interaction" is only a shared number, and its available justification is left out

*Location:* Abstract; §2, "additional physical input"; Eqs. (5), (10), (11); last paragraph of §9.

*Problem.* Static charges have no current, so they do not drive the waves of Eq. (11). Suppose similar normalized waves are coupled to the charge density with strength √(d/2K). Completing the square gives a ±p pair the energy −(d/K²)|ρ|², while the rule above Eq. (10) has +(d/K²)|ρ|². The size agrees but the sign does not, and like charges would attract. The two rules therefore do not come from one stated interaction.

One is available from the paper's own ingredients:
- Take ln⟨0|S|0⟩ = ½∬[ρρ′ − j·j′] G, with G from Eq. (4) at time |t − t′|.
- For static charges its phase is Eq. (5), with the correct sign and factor 2.
- Its modulus, using the identity in §5, gives the mean count ∫dν |J⊥|², which is Eq. (12) with g = d.
- This extends the frame assumption of §4 from the weight to the current.

Causality gives the same condition if the static rule acts at each instant and the transverse waves are the only other carrier. For the paper's pulse, the continuity equation and one integration by parts give a total field (1 − g/d) E_inst + (g/d) E_ret. Here E_inst is the instantaneous Coulomb field of the separated pair and E_ret is the usual retarded field. Unless g = d, a distant charge responds before light arrives.

*Consequence.*
- The statement that deriving the drive "remains open" is too strong. The title question is answered by assumption where a structural answer exists.
- The three-state model has no charge label, covariance or local current, so it does not bear on such theories.
- The inference can still fail in a covariant theory if a second massless field couples to the charges. A scalar of squared strength s² lowers the static coefficient from e² to e² − s² and leaves the photon drive at e².

*Remedy.* Write the interaction down and derive both rules from it. Limit "open" to the exchange framework used here. Present the scalar case as the physically relevant failure.

### P1-2. The counterexample does not hold fixed what the first observer measures

*Location:* Abstract; §1; §2, Prop. 1.

*Problem.* The first observer measures an interaction energy, and Eq. (5) reads that energy from a phase rate. The energies of H_b depend on b. The lowest level is −0.414 at b = 0 and −0.562 at b = 1, so an energy measurement tells the models apart. The paper concedes only that finite-time matter probabilities may change. The photon state also lies two energy units above the starting state, so b² describes short-time mixing and not emission of a real photon.

*Consequence.* Prop. 1 is true but does not by itself answer the question posed in the abstract.

*Remedy.* Let the direct element vary with b. With c(b) = 1 − (3 − 2√2)b² + O(b⁴), the lowest level stays at 1 − √2 while the leading photon coefficient is still b². Otherwise, say plainly that only the bare element is fixed.

### P1-3. The headline formulas are not matched to their hypotheses

*Location:* Abstract; Props. 3 and 4; Eq. (4); text above Eq. (10).

*Problem.*
- The abstract credits d³p/(4π²K) to the common interaction, which Prop. 3 does not use. Prop. 3 uses SL(2,C) invariance and a phase rule, and the abstract mentions neither.
- Prop. 4 uses nothing from §3 or §4.
- The per-wave static rule above Eq. (10) and the reading of (K, p) as frequency and wave vector are premises without the [Assumed] tag.
- "Exchange entry" is never defined.

*Consequence.* The paper says its point is to locate the inference, so this accounting is part of the result. A reader will take the complex coordinates for a source of the spectrum. They give only a second route to a weight that §6 obtains without them.

*Remedy.* Name the frame assumption in the abstract, list the premises of each proposition and tag the missing ones. Add the link between the two static rules (check 2 above).

### P2. Minor issues

- **P2-1, §6.2.** g = d is imposed at every wave, but static transfer at wave number p has zero frequency while emission has ω = cp. In quantum electrodynamics, vacuum polarization raises the static coupling by a relative (α/15π)(ħp/mₑc)² at small p. The emission coupling stays at its long-distance value. Equating g with the long-distance static coefficient is the safer premise. This is general knowledge, not from the files.
- **P2-2, model.py, consistency.py, check_paper.py.** The numerical work cannot test the absolute scale.
  - The table ratios are blind to g and to a doubled polarization sum, as the README partly says. By the reversal symmetry in §7.2 they are also blind to the sign of the delay.
  - At least twelve of the 29 rows in comparisons.csv restate an input or compare a constant with itself.
  - No row integrates Eq. (16) to recover Eq. (21).
  - The "independent regeneration" in check_paper.py reuses rows() from model.py.
  - Add the end-to-end integral and relabel the identities.
- **P2-3, §7.** No absolute count is given, although only an absolute count tests the premise. For Q = e and β = 3/5, D* is about 1.0 × 10⁻⁴. That is roughly 7 × 10⁻⁶ photons per pulse in a 10% band and 0.1 sr near broadside.
- **P2-4, §5.** The relation ρ = n·j holds only at frequency K. It fails for static charges, where ρ ≠ 0 and j = 0. State the restriction.
- **P2-5, throughout.** The symbols b, B, h, s, u, w, P and ν each carry two or more meanings; ν is both the response measure and a frequency in hertz. "Mass at zero" in the abstract should read "point weight at zero momentum".

## Cross-examination

- **Hypotheses.** Each deduction follows from its premises. In §4 the assumed invariance already fixes the shape d³p/K, and the Coulomb energy adds only the scale. In §6 the shape comes from the exact 1/r law and the assumed 1/√(2K) drive.
- **Circularity.** I found none that invalidates a result. The textbook Liénard formula uses one κ in both roles. Recovering it checks the algebra and identifies g = d as the Maxwell value, but it is not evidence for g = d.
- **Conventions.** The factor 2 for time orders in Eq. (5) and the factor 2 for opposite waves in Eq. (10) are distinct and used consistently. Charges are Gaussian-type, and D is per pulse duration.
- **Measurement.** The broadside count measures g × Q²V² × efficiency. Source and detector must therefore be calibrated separately before it tests the premise.
- **Limits of interpretation.** The current is a prescribed point current. Recoil, radiation from the driving agent, magnetic moments and form factors are absent, and a static charge reading says nothing about the last two.
- **Error control.** The truncation error is below 10⁻²⁸, and the closest rounding boundary is 1.2 × 10⁻⁷ away. The printed digits are safe.

## Status versus usefulness

**Mathematical and empirical status.** The conditional statements are proved. The files contain no data. The spectrum coincides with standard classical-current radiation, so its empirical standing is that of classical electrodynamics and does not come from this paper.

**Practical usefulness.** Eq. (21), D* and the eight enclosed ratios are good reference values for testing a radiation code. At integer s the closed form D/D* = 4s(1 − μ²) J_s(sβμ)²/(βμ)², which the paper does not give, supplies more. The scripts are not a general tool. interval() accepts two frequency ratios and four angles, quadrature() stops at s = 4, and neither returns D or the power.

## What is solid, and at what scope

- The change of variables (Prop. 2) holds without physical assumptions. The invariant-measure result, Eq. (3), holds given the SL(2,C) invariance.
- Eqs. (12), (16), (17), (20) and (21) hold for a prescribed conserved point-charge current driving transverse oscillators in vacuum. They also need an exact Coulomb law and g = d at the frequencies counted.
- Table 1 holds to six places at β = 3/5 for any common g.
- A bare transfer element, unitarity and momentum conservation do not fix g. This is shown only for a model without covariance, causality or a fixed interaction energy.

## Confidence

- **Props. 1 and 2, Eq. (3):** about 99%. The proofs are short and I re-derived them.
- **Prop. 3, Eqs. (10) and (12), as conditional statements:** about 98%. Two routes agree.
- **Prop. 4, Eqs. (17), (20) and (21), as conditional statements:** about 98%. I re-derived them and checked the low-speed power separately.
- **Table 1:** about 99%. I recomputed it by a different method.
- **g = d in nature at ordinary frequencies:** very high, from established electrodynamics and not from this paper.
- **The §9 statement that deriving the common drive is open in general:** about 10%. Standard theory supplies a derivation.

## What could change this assessment

**Upward**
- One written interaction that yields Eqs. (5) and (11), sign included.
- A counterexample that fixes an energy.
- An abstract that names its hypotheses.
- For utility, code that returns D for general β, θ and s, with the power integral as a test and a clean run.

**Downward**
- An error in the factor 2 of Eq. (5) or the 1/√(2K) of Eq. (11). I found none.
- A clean run that fails or prints different digits.
- A calibrated absolute count that disagrees with Eq. (17). This would refute the premise but not the conditional theorem.

A covariant response to one conserved current that allowed g ≠ d, with no other massless field, would defeat P1-1 and support the paper's wording.

## What I could not verify

- Execution of any script or test, or the text digest in check_paper.py.
- The manifest. SHA256SUMS was not supplied, and reproduce.py would stop without it.
- The referee/ folder named in the README, the linked repository and the house style file.
- The typeset output and figures. I checked only the coordinates of the oblique projection in Figure 2 and sample points of the trajectory.
- The cited sources, including the lemma number given for the volume identity.
- Any experimental support, since none is provided.