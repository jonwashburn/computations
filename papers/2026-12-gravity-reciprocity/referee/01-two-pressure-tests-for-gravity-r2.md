<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:24:49.035882+00:00, input_sha256=dba742fca7e9e2d333eadb2b8ad3c3c54c65deee935548e3c53b86310f52fa87 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

Both theorems are correct as conditional statements, and I found no sign, factor or arithmetic error in their proofs. Given a reciprocal bilinear response with light reading F(PP,KK) = a(k)(P·K)², the response must be A T:U + B trT trU. Given one common massless pole, the metric reading rule and nonnegative energy in each driven mode, the static coefficient C is a positive weighted sum of the two wave responses, so any nonzero response is attractive. The paper does not establish that the exchange detector measures a gravitational response, that the common pole holds in nature, or that the modes are passive. It says so in each case. The physical content of Theorem 2 is the known tensor-plus-scalar sign result in a particular normalization, which the text also admits.

The most important problem is in Section 3, which justifies the light premise by the identity Ric(K,K) = −½□h(K,K). That identity fails in the paper's own model class unless B = −A/2. As a result, "light readings" means one thing in Sections 3, 4 and 10 and an incompatible thing in Section 9. No proof uses the identity, but the physical meaning of "What light cannot determine" depends on it.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The two orders of the turn give the same final weights, different later weights, and a phase comparison 2\|z\|². | PROVED | §3 | Correct. The weights 1/2 and 1 at z = 1 are confirmed. |
| 2 | The detector rate is 4\|β\|² n (K·P)². | PROVED given model choices | §3 | The algebra is correct. The alternating input and the label density nP⁰ are inputs. The first is flagged as a model choice, the second is only stated. |
| 3 | That rate is the reduced gravitational response F(PP,KK). | IDENTIFIED / ASSUMED | §3, eq. (2) | Tagged [Assumed]. The supporting parenthetical is wrong for general B (Problem 1). |
| 4 | Theorem 1: F = A T:U + B trT trU, with B invisible to (2). | PROVED | §4 | Complete. Hypotheses are bilinearity, symmetry, extension to all symmetric tensors, and (2) for all causal streams (null included) and all null probes. The extension to all stresses carries much of the conclusion, and the text says so. |
| 5 | The wave self-response is 2A(u²+v²) + 2(A+2B)w². | PROVED | §5, eq. (4) | Correct for conserved on-shell stress along z. |
| 6 | Table 1, S₊ and S₀. | PROVED | §5 | Every entry is correct. |
| 7 | Free Maxwell or scalar fields plus two null beams give a conserved source whose z → z+π odd part is exactly the required pattern. | PROVED | §6 | Correct in flat spacetime. A self-gravitating version is not constructed, and this is admitted. |
| 8 | Theorem 2: C = (100/81)P + (25/16)D and L = (100/81)P − (25/16)D. Passivity then gives C > 0 and \|L\| ≤ C. | PROVED conditionally | §7 | Correct. The assumed common pole, metric reading rule and mode-by-mode passivity carry the sign. |
| 9 | One cycle changes matter energy by −(π²/2)R per ∫cos²z. | PROVED | §7, eq. (6) | Correct, including sign. |
| 10 | In the Bloch-sphere model, energy balance with Z_i > 0 forces R = Σ s_i²/(4Z_i) and leaves the size free. | PROVED within the model | §8 | Correct. Positivity is an input (Z_i > 0), as stated. |
| 11 | The static force is inward, G_N = A/(8π) on the D = 0 branch, and γ = L/C lies in [−1, 1]. | PROVED given the [Assumed] metric reading | §9 | Correct. |
| 12 | Three modifications defeat or limit the inference. | PROVED (arithmetic) and ARGUED (zero cycle work) | §10 | Valid. I confirmed the zero-work statement by hand. |

## 3. Problems

I found no P0 defect.

**P1-1. The focusing identity in Section 3 is false for general B and contradicts Section 9.**
*Location:* `main.tex` §3, "[Assumed] Field identification", with knock-on effects in §4, §9 and §10.

Section 3 identifies the detector rate with F(PP,KK) in (1), "matching linearized null focusing Ric(K,K) = −½□h(K,K)". In this signature the linearized identity is

Ric_ab = −½□h_ab + ½(∂_a W_b + ∂_b W_a), with W_b = ∂^c h_cb − ½∂_b h.

Inserting (1) and (3) for a conserved source gives □W_b = 2λ ∂_b trT, with λ = B + A/2. Hence, up to homogeneous solutions,

Ric(K,K) = F(T,KK) + (K·∂)²χ, with □χ = 2λ trT.

The quoted identity therefore holds only when λ = 0. In the static case χ = Ψ − Φ. Outside a spherical mass this equals λM/(2πr). A radial ray then has Ric(K,K) = (K⁰)² λM/(πr³) in vacuum, while F(T,KK) = 0.

The paper's own Section 9 shows the conflict:
- Section 9 proves that Ric(K,K) = A T(K,K) forces Φ′ = Ψ′, and hence B = −A/2.
- Section 3 combined with Theorem 1 would give Ric(K,K) = A T(K,K) for every B.
- Section 9 calls Ric(K,K) the "readings" of a ray. Sections 4 and 10 say light readings are unchanged for every B and for every added λ.

If the detector reads pointwise focusing, light does determine B and the second pressure test is not needed. If it reads F(T,KK), it is not pointwise focusing.

*Fix:* State that −½□h(K,K) equals Ric(K,K) only in harmonic gauge, which (1) satisfies only for λ = 0. Say which quantity the detector is assumed to read. One consistent choice is focusing integrated along a complete ray, where (K·∂)²χ integrates to zero for suitable decay. Use different words for the two readings in §§4, 9 and 10.

**P1-2. Theorem 2 does not state a hypothesis that fixes its sign.**
*Location:* `main.tex` §7, Theorem 2.

The work sign requires the driving matter to feel the same h through δH = ½h:T. The rule appears in the prose below (1), and it enters the proof as "For minimal metric coupling". The tagged assumption "[Assumed] Metric reading" comes only in Section 9, after the theorem. If the source's back-reaction used a different reading, the relation between R and the mode energy would be lost.

*Fix:* Add to the theorem statement: "matter, including the source, couples to h through the energy shift ½h:T".

**P1-3. The companion checks cover less than they claim, and the gaps include the decisive signs.**
*Location:* `verify_part1.py`, `check_paper.py`, `test_lock.py`.

The `verify_part1.py` docstring says it covers "every mathematical identity, matrix calculation, determinant, sign, factor, table entry, and counterexample". For this paper:
- The work sign is typed in (`work_coeff_pi2_R = -half * int_coeff_pi2`). The matter power ½T:ḣ is never derived or tested.
- The static equations ∇²Φ = Cρ and ∇²Ψ = Lρ are not derived from (1).
- The Maxwell and scalar field equations (U_t = V_z, V_t = U_z) are not checked. Only the stress algebra and two trigonometric identities are.
- For Theorem 1, only the spanning rank is checked. The single-gain and reciprocity steps are not.
- The Ricci components of §9 are typed in, not computed from the metric.
- For the static-scalar counterexample, only C − 2C = −C is evaluated. The output row nevertheless reads "with zero light/wave change" and is tagged [Calculated].
- The paper-1 "lockstep" formula checks are searches for hard-coded LaTeX strings, not comparisons with computed values. The count checks only ask whether "2" and "32" occur somewhere in the file. The mutation tests exercise the same string searches.

*Fix:* Narrow the docstring and the counterexample row. Add tests for the work sign, the field equations and the static reduction, for example by comparing the mode's energy gain with an independent field-energy expression. Generate the LaTeX fragments from the computed values.

**P2-1. "Unit streams" is ambiguous.** *Location:* Theorem 1. It means weight n = 1, but it can be read as P² = 1. That reading excludes the null sources used in the proof's first step. Say "streams of unit weight, including null ones".

**P2-2. Heavy symbol reuse.**
- L is a turn matrix, a photon, a spatial coefficient and (in δL) a Lagrangian.
- P is a momentum and a mode response.
- D is a matrix and a mode response.
- U, V are tensors, vectors and wave fields.
- z is an input, a coordinate and a Bloch component.
- λ is a scalar coupling and an eigenvalue.
- h is a metric perturbation and a level splitting.

The collisions of P and D between Theorem 1 and Theorem 2 are the most confusing.

**P2-3. Unclear sentence.** *Location:* §7, "Positivity of two total energies would say nothing about their difference." It is unclear which energies are meant. Say that the premise concerns the energy added to the mode, not the positivity of the initial and final totals.

**P2-4. The abstract omits the background restriction.** The body states that the linear Einstein constraint on a flat torus excludes the uniform positive energy, and that the k = 0 response is untreated. A clause such as "at leading order on a fixed flat background" would match the body.

**P2-5. "Referee reports" link.** *Location:* closing "Calculations" line. The README says the work has not had journal peer review, but the manuscript line does not. Say what kind of reports these are.

**P2-6. Attribution.** Deser is credited for the tensor sign and Will for the scalar effect on γ. The general statement that positive-energy massless scalar and tensor exchange both attract is textbook material and deserves a textbook citation next to Theorem 2.

**P2-7. Source regularity.** *Location:* §9. State a simple condition on ρ, such as bounded and compactly supported, so that the ball integration and the decay condition are covered.

## 4. What is solid

I reworked the following by hand.

**Theorem 1.**
- Reciprocity on two null dyads gives (a(k) − a(l))(K·L)² = 0. A third direction handles parallel rays, so there is a single gain A.
- For fixed P, let Q_P(1,n) = c + 2b·n + nᵀDn vanish on the unit sphere. Opposite points give b = 0, the axes give D_ii = −c, and the normalized diagonals give D_ij = 0. So Q_P(V) = c(P)V².
- The rest vector is K(1,0) + K(0,1). Symmetry gives c(P) = c(e₀)P².
- Null dyads plus e₀e₀ span the ten-dimensional space of symmetric tensors.
- No continuity assumption is needed. Every step holds.

**Screen formula (4).** With S^{0b} = S^{3b}, S:S reduces to 2(u²+v²+w²) and trS = −2w. This gives (4) exactly.

**Table 1 and the sum rule.**
- A slow pair gives 9/10 and a fast pair gives 32/15. The energies are 5/2 and 40, and the half-differences are 9/20 and 2/5.
- Then P = 81A/200 and D = 8(A+2B)/25. The weighted sum is A/2 + (A+2B)/2 = A+B = C, and the difference is −B = L.
- Also C+L = (200/81)P and C−L = (25/8)D, so the bounds and the equality case follow.

**Work in one cycle, with sign.**
- For y = R(t cos t − sin t), y′ = −Rt sin t and y″ + y = −2R sin t.
- Varying g^{ab}p_a p_b = m² with g = η + h gives 2E δp₀ = h_ab P^a P^b, so the matter power is +½T:ḣ. The field result δH = −δL = ½h:T has the same sign in this signature.
- ∫₀^{2π} t sin²t dt = π², so ΔE_m = −(π²/2)R.
- *Independent tensor check:* with A = 8πG, the standard field energy density is (1/8A)(ḣ_ij² + (∇h_ij)²). The final field 2πA S_ij gives +(π²/2)A S:S = +(π²/2)R for the shape mode.
- *Independent scalar check:* for h_ab = η_ab ψ, energy balance requires field-energy normalization 1/(4λ). This is positive exactly when λ > 0, the case that adds attraction.

**Free-field sources.** Maxwell's equations and the wave equation hold. The transverse factor is (U²−V²)/2 = ½ + f + g + 2fg. The beams give T⁰⁰ = T³³ = 5/2 and T^{0i} = 0, with densities at least 1/4 for |b| ≤ 1. The odd part is b sin t cos z diag(σ,1), and both chosen amplitudes give the stated S₊ and S₀.

**Bloch model.** The precession equations, energy rate, free solution, balance condition and R = Σ s_i²/(4Z_i) are correct. The final mode energy agrees with (π²/2)R.

**Section 9.** The static equations, inward force, linearized Ricci components, radial–tangential argument, G_N = A/(8π) and D/P = (64/81)(1−γ)/(1+γ) are correct.

**Section 10.** The instantaneous scalar gives a response proportional to sin t, whose cycle work is proportional to ∫ sin t cos t dt = 0. The other two examples are also correct.

**Consistency.** The manuscript, the PDF text and the supplied code agree on the numbers and formulas I compared.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| Ordered-turn and detector-rate algebra (1, 2) | 0.98 | Direct calculation. |
| Detector rate equals the gravitational response (3) | 0.05 | A postulate about nature with no supporting evidence in the room. |
| The parenthetical Ric(K,K) = −½□h(K,K) for general B | 0.02 | Contradicted by direct calculation and by Section 9. |
| Theorem 1 (4) | 0.98 | Reproved step by step. |
| Screen formula and Table 1 (5, 6) | 0.99 | Recomputed. |
| Conserved free-field sources (7) | 0.98 | Recomputed in flat spacetime at leading order. |
| Theorem 2 with stated and prose hypotheses (8) | 0.96 | Reworked, with two independent energy checks. |
| Work integral and sign (9) | 0.98 | Reworked. |
| Bloch model (10) | 0.98 | Reworked. |
| Static force, G_N and γ relations (11) | 0.97 | Reworked. |
| Three modifications (12) | 0.96 | Reworked, including zero cycle work. |

**Work as a whole: 0.93.** This is the probability that the conditional mathematical results (Theorems 1 and 2 and their static consequences) are correct once P1-1 and P1-2 are repaired. It is not a probability that the exchange detector describes gravity.

## 6. What would change my mind

**Upward, to a plain ACCEPT:**
- A corrected light-reading statement that uses one definition throughout and agrees with Section 9.
- The metric reading rule in the statement of Theorem 2.
- Companion tests that derive the work sign and check the field equations, or a docstring narrowed to what is tested.

**Further upward, on physical significance:**
- A derivation of the common pole, or of the detector-to-response identification, from the exchange model.
- A detector-specific prediction that differs from standard scalar–tensor gravity.

**Downward:**
- A demonstration that (2) must be read as pointwise null focusing. Theorem 1's freedom in B would then be empty, and the second pressure test would lose its purpose.
- A model satisfying every stated hypothesis of Theorem 2 with C ≤ 0 and a nonzero response.
- Evidence that the cos z energy balance does not decouple at leading order from the untreated uniform sector.

## 7. Not checked

- **Code execution.** I ran nothing. I read `verify_part1.py`, `check_paper.py`, `reproduce.py` and `test_lock.py`, and all my checks were by hand. Running the suite needs `verify_part2.py`, the other five manuscripts and `SHA256SUMS`, none of which are in the room.
- **Hashes.** I did not verify the hashes in `MANIFEST.txt`.
- **The other five papers.** I did not review the sections of `verify_part1.py` that concern them.
- **The two cited preprints [2, 3].** I could not check that they contain the detector, the comparison cost or the spherical light equilibrium attributed to them. I would need their texts.
- **External references.** I could not confirm bibliographic details or that each source supports its citation. The page range for Deser (652–655) should be checked against the journal. The tensor–scalar exchange citation to [4, 5] should also be checked.
- **The Cassini value.** I took it as quoted.
- **Typeset output.** I saw extracted PDF text only, so I cannot judge figures or layout.
- **A self-gravitating realization.** The paper does not supply one, and I did not attempt it.
