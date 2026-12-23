Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

# Referee report: "When Does Static Charge Fix Photon Emission?"

## Summary

The paper establishes a conditional result. If a prescribed conserved current drives normalized transverse oscillators with the same squared coupling that sets the Coulomb energy (g = d), the absolute photon spectrum of an out-and-back pulse follows, and its energy integral is the Liénard power. It also shows correctly that, without g = d, the energy of charges at rest does not determine the photon count. I checked every numbered equation and every entry of Table 1 by hand and found no error. Why g = d should hold remains open; the paper assumes it and says so. The most important issue is that the paper suggests only photon counting is sensitive to g, whereas in its own model g also sets the interaction of steady currents and is fixed if the interaction phase is frame covariant.

## Central claims, locations and support

Equation numbers follow their order in main.tex.

| Claim | Location | Status | Basis and my check |
|---|---|---|---|
| Fixing the direct transfer element leaves the photon amplitude free | Sec. 2, Prop. 1 | Proved, three-state model only | First-order expansion; H_b rechecked entry by entry |
| d²a d²b maps to (π/4) d³p/K | Sec. 3, Prop. 2, Eq. (2) | Proved | Rederived; reading (K, p) as frequency and wave vector is a physical identification |
| Invariant weights are C times volume plus an atom at zero | Sec. 4, Eq. (3) | Proved from assumed SL(2,ℂ) invariance | Haar measure argument is complete |
| The response is d³p/(4π²K) | Sec. 4, Prop. 3, Eq. (6) | Proved from assumed invariance, phase rule (5), unit Coulomb energy and equal-time decay | Rederived |
| Two polarizations carry the transverse norm | Sec. 5, Eq. (7) | Algebra proved; factoring through j⊥ and the four probe readings are assumed | Rechecked |
| Static coefficient d = 4π/L³ | Sec. 6.1, Eqs. (9)–(10) | Calculation proved; phase per wave assumed | Rechecked |
| g = d | Sec. 6.2, after Eq. (11) | Assumed physical identification | No derivation offered |
| Mean count per cell | Sec. 6.2, Eq. (12) | Proved, given the drive (11) and g = d | Rechecked, including the Poisson solution |
| g = 2d keeps the static energy and doubles the count | Sec. 6.3 | Proved for charges at rest | Correct when j = 0; see P1 |
| Absolute spectrum and broadside value | Sec. 7.1, Prop. 4, Eqs. (16)–(17) | Proved, conditional on Sec. 5, Eq. (11) and g = d | Rederived |
| Table 1 | Sec. 7.2, Eq. (18) | Calculated, with a proved truncation bound | All entries recomputed by hand |
| Mean power equals the cycle-averaged Liénard power | Sec. 8, Eqs. (19)–(21) | Proved; the Liénard formula is cited | Rederived |
| Force, distance and speed predict the count | Sec. 9 | Prose argument resting on g = d | Arithmetic correct: 2πD* = q²β²/4 |

The manuscript tags seven premises as assumed, and the tags are accurate.

## Steps I reworked

**1. One covariant functional gives the static rule, the transverse sum and g = d.** Take G from Eq. (4) without its atom, evaluated at |t − t′|. Suppose the amplitude for a conserved current to emit nothing is

exp{ −½ ∫∫ [ j·j′ − ρρ′ ] G(|t − t′|, x − x′) }.

- **Emission.** Conservation turns |J|² − |ρ|² into |J⊥|², so the squared modulus is exp{−∫|J⊥|² dν}. This is the Poisson probability of no photons, with the mean of Eq. (12) at g = d.
- **Static energy.** For two unit charges at rest I used ∫₀^∞ G_ε dt = −i(Cπ²/r) arctan(r/ε). The cross term is then a pure phase with energy (2Cπ²/r) arctan(r/ε). This is Eq. (5), including its repulsive sign.

The paper's factors of 2, 4π and (2π)³ are therefore mutually consistent. One stronger premise can replace three of its separate ones.

**2. Steady currents depend on g.** For a time-independent current the drive (11) is f = F e^{iKt}, with |F|² = g|e_λ*·j|²/(2K). The paper's own equation iḂ = f̄αB then gives a steady phase with energy −|F|²/K. Summed over modes, two steady currents have interaction energy −(g/d) ∫∫ j₁·j₂/|x − y|. This is the magnetostatic interaction multiplied by g/d.

**3. Frame covariance of the phase fixes g.** Let two unit charges share a velocity v.

- For a pair of opposite waves with relative phase θ, Eqs. (10)–(11) give the phase rate 2cosθ [ d/K² − g|v⊥|²/(K² − (p·v)²) ], where v⊥ is perpendicular to p.
- The rest-frame phase, slowed by time dilation, requires 2cosθ d(1 − v²)/(K² − (p·v)²).
- These agree for all p only if g = d. No dynamical charges are needed.

**4. Table 1.** At ω = Ω the integral in Eq. (18) has a closed form, D/D* = sin²θ [2J₁(β cosθ)/(β cosθ)]². It gives 0.2335922 at 30° and 0.7332824 at 60°. At ω = 3Ω/2 I summed the Taylor series by hand and obtained 0.1176977 at 30° and 0.3143000 at 60°. The broadside value is exactly 3.84/π² = 0.3890733. All agree with the table.

**5. Absolute normalization against the numerical output.** The acceleration jumps at both ends of the pulse, so |A|² tends to 2Q²V²Ω²(1 − cos ωT)/ω⁴. The power above a cutoff ω_c is then 2κQ²V²Ω³/(3π²c³ω_c). In the units of consistency.py this predicts missing power of 3.800×10⁻⁴ at 64Ω and 1.900×10⁻⁴ at 128Ω. The residuals implied by comparisons.csv are 3.809×10⁻⁴ and 1.917×10⁻⁴.

## Examination of the argument

**Hypotheses.** SL(2,ℂ) invariance and the full 1/r law overlap. With invariance, the energy at one separation fixes C and the 1/r form is an output. Without it, an isotropic weight w(K)d³p gives U(r) = (8π/r)∫w(K) sin(Kr) dK. Then U = 1/r at every r already gives w = 1/(4π²K), by formal inversion of the sine transform.

**Circularity.** I found none in the proofs. Two agreements should not be read as support for g = d:
- The box weight matches Eq. (6) because both come from the Fourier transform of the same 1/r.
- The Liénard comparison uses a common charge from the start, as the paper itself says.

**Alternatives.** Any fixed rule relating g to d, including g = 2d, would let static charge predict the count. What singles out g = d is covariance, or a measurement with steady currents.

**Conventions.** Unit charges are defined by U = 1/r, so gL³ = 4π. The standard mode weight 4π/[(2π)³ 2K] equals 1/(4π²K), as in Eq. (6). The unit conversions, mode density and per-hertz factor are correct.

**Measurement and limits.** The ratios in Table 1 are insensitive to g, so only the absolute density tests it. An estimate of g/d from D* carries the fractional errors of the count and of Fr², and twice that of the speed. With g = d the predictions are those of ordinary electrodynamics with a classical source, so the test would not separate this framework from the standard one.

**Calculations and code.** By reading, the scripts implement Eqs. (16), (18) and (21) correctly. The code bounds the Taylor error with |sβ| where the text uses |sβμ|, which is the safer choice. The published interval at 30° and ω = Ω has relative width 6.52×10⁻³⁴, which is what the code's error formula gives.

## Problems in order of severity

**P0.** None.

**P1. The account of what fixes g is incomplete, and one sentence is wrong as worded.**
- *Location:* Sec. 6.3, "If the strengths are independent", third sentence; the sentence on "a useful test" that closes the opening part of Sec. 9; the discussion of g = d in Sec. 9.1.
- *Problem:* "The stationary current leaves every transverse oscillator in its vacuum" is true only for charges at rest, where j = 0. A stationary current normally means a steady nonzero one, and that displaces the oscillators (step 2 above).
- *Consequence:* The g = 2d model matches the g = d model for electrostatics only. By the paper's own phase rule it doubles the interaction of steady current loops. Readers are led to think that g needs absolute photon counting, and that deriving g = d must wait for dynamical charges. Steps 2 and 3 show otherwise.
- *Remedy:* Write "charges at rest, for which j = 0", and state early that "static" means electrostatic. Add the steady-current result and the moving-pair argument. Say plainly that covariance of the phase is a stronger premise than the invariance of the weight assumed in Sec. 4.

**P2-1. The two weights are not independent evidence.** *Location:* abstract ("Independently") and Sec. 6.3. The mode count is independent of Sec. 4, but the weight is not, since both routes take 1/r as input. A reader could count this as corroboration. *Remedy:* say in the abstract that both share the Coulomb normalization.

**P2-2. The densities apply to an isolated pulse.** *Location:* closing question of Sec. 1, Table 1, Sec. 9. "Per second per hertz" invites use for a continuing oscillation. There, N coherent cycles multiply |A|² by sin²(NωT/2)/sin²(ωT/2). Emission then concentrates at integer ω/Ω, and the rate in the 3/2 column tends to zero. *Remedy:* state that each trial starts from an empty field and is counted separately.

**P2-3. The hypotheses of Proposition 3 overlap.** *Location:* abstract and Sec. 4. The reader cannot tell which premise does which work. *Remedy:* state that one separation suffices given invariance, and that isotropy suffices given the full 1/r law.

**P2-4. Sections 2 to 4 do not feed the main prediction.** *Location:* Proposition 4 and the end of Sec. 9.1. Proposition 4 uses only Secs. 5 and 6. The amplitude b and the element 1/h² are never related to g and d, yet the closing question looks to Sec. 2 for a derivation. *Remedy:* add a short statement of logical dependence.

**P2-5. There is no criterion for the prescribed current.** *Location:* Secs. 9 and 9.1. At β = 3/5 one pulse radiates about 1.08 q²ħΩ, and the worked example has q² = 1. Recoil and radiation reaction are listed as omitted, but no scale is given. *Remedy:* require this energy and ħΩ to be small compared with the energy of the moving body.

**P2-6. The package as supplied would not pass its own manifest check.** *Location:* SHA256SUMS and validate() in reproduce.py. Two listed files, referee/CHANGELOG_REFEREE.md and referee/ROUND-01.md, were not supplied. Four supplied files in results/ are not listed. Either condition stops the run before any calculation. This may only reflect how the review copy was assembled. *Remedy:* confirm that the public distribution passes, or adjust the manifest.

**P2-7. The power diagnostic is weaker than it could be.** *Location:* consistency.py and the README. The tolerances are 1% and 0.5%, while the actual residuals are 0.22% and 0.11% and are explained by the analytic tail. *Remedy:* add the tail from step 5 and tighten the tolerance. The closed form in step 4 should also be stated in Sec. 7.2.

## Mathematical status and practical usefulness

**Mathematical and empirical status.** The derivations are correct under their stated premises. The tabulated digits are secured by a valid error bound and by my hand values. There are no experimental data, and nothing computed here tests g = d. Most of the mutation tests are satisfied by the whole-text digest alone, so they show that edits are detected, not that the equations are right. The README says as much.

**Practical usefulness.** Eqs. (16), (18) and (21), with the enclosures, make a good benchmark for radiation codes. They test absolute normalization, the effect of travel time on the angular pattern, and total power. The scripts are deliberately locked to one speed, four angles and two frequencies, so they verify this paper and are not a general calculator.

## What is solid, and at what scope

- The change of variables and the classification of invariant weights hold without physical assumptions beyond those in their statements.
- The response d³p/(4π²K) holds given the invariance, phase, normalization and decay premises.
- Electrostatic energy leaves g free in the prescribed-source model.
- The spectrum and power hold for one isolated pulse, a prescribed trajectory with |V| < c, an initially empty field, ideal detection and g = d.
- The paper is right that agreement with the Liénard power cannot establish g = d.

## Confidence in the central claims

| Claim | Confidence | Reason |
|---|---|---|
| Eq. (6) under its premises | Very high | Rederived directly; its normalization is consistent with step 1 |
| Eq. (16) given g = d | Very high | Rederived; its tail matches the reported numerical residuals |
| Table 1 | Very high | Hand values and rational enclosures agree |
| Eqs. (20)–(21) | Very high | Each integral rederived |
| Electrostatics leaves g free in the model | Very high | True by construction |
| g = d as a fact about nature | Not supported by this paper | Assumed here; its credibility comes from established electrodynamics |
| The package runs as distributed | Moderate | The code reads correctly but was not run |

## What would change this assessment

**Upward:**
- a proposition deriving g = d from covariance of the interaction phase, or from a stated exchange Hamiltonian;
- a clean run of the actual distribution;
- for the empirical question, an absolute count compared with an independent force measurement.

**Downward:**
- a normalization error in Eq. (11) relative to Eq. (10) that both the paper and I missed;
- evidence that the g = 2d model changes an electrostatic energy;
- a run of the scripts that fails or returns different digits.

An error in steps 2 or 3 would weaken my P1 finding and favor the paper as written.

## Checks made and checks not possible

**Made by hand:**
- all 21 numbered equations and the four propositions;
- all entries of Table 1;
- the high-frequency tail against comparisons.csv, and one enclosure width against the code's error formula;
- a line-by-line reading of the scripts, tests and manifest logic.

**Not possible:**
- running any code, compiling the manuscript or computing the hashes;
- consulting the cited works, including the specific lemma credited to Fournais et al. and the use made of Weinberg;
- viewing the public repository or the two referee files named in the manifest;
- searching the literature for novelty. My remarks on standard electrodynamics rest on general knowledge.