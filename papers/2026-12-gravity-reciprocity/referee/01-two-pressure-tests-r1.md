<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:08:30.564373+00:00, input_sha256=2959469b590360f34705732ea483c1b7beea960f2b44ecda2cfceb53a2499f60 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The manuscript proves a conditional statement. Suppose one reciprocal, frequency-independent, massless response `F` governs both static fields and waves, light reads matter as `a(k)(P·K)²`, and the driven free modes carry nonnegative energy. Then the static coefficient `C` is a positive combination of two wave responses, and gravity attracts whenever either response is nonzero.

I re-derived both theorems, the table, the two field sources, the Bloch-sphere model, the static solution and the counterexamples. I found no sign, factor or algebra error, and no P0 defect.

It does not establish the common propagation law, the positivity of mode energy, the conversion of the detector signal into a field response, the equality of clock and spatial response, or Newton's constant. The text admits most of this.

The most important problem is that some of the prose says more than the calculations. The work theorem concerns one Fourier component of the source, but §5 says the test "applies to the total source". The "second route to positivity" in §8 assumes positive mode energy, the same physical input as the first route. The step from a local detector count to the numerator of a long-range field is also not isolated as an identification. All of these can be fixed by rewording and explicit hypotheses.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The two orders of turns differ in phase by the signal `2\|z\|²`; with an alternating bilinear input the summed signal is `4\|β\|²K·P`. | PROVED, given the chosen input rule | §3 | Correct. The alternating bilinear rule is a model input and is not tagged as one. |
| 2 | The crossing rate is `nK·P` per transverse area and affine interval. | PROVED | §3 | Correct. |
| 3 | The light response is `F(PP,KK)=a(k)(P·K)²`. | ASSUMED / IDENTIFIED | §3, eq. (2) | Tagged [Assumed], but the tag names only a gain. Equating a local detector rate with the response `F` of eq. (1) is a further step (Problem 3). |
| 4 | Light readings plus reciprocity force `F=A T:U+B trT trU`, with `B` undetermined by light. | PROVED | Theorem 1 | Complete proof. Hypotheses: real bilinear symmetric `F` on all symmetric tensors; eq. (2) for all streams, including rest and null ones, and all light probes. |
| 5 | Static and radiative responses share one massless `F`. | ASSUMED | §2, eq. (1) | Explicitly admitted. This assumption carries the conclusion. |
| 6 | Two pressure patterns isolate `A` and `A+2B`; `C=(100/81)P+(25/16)D` and `L=(100/81)P−(25/16)D`. | PROVED | §5, Theorem 2 | Correct. It is the tensor/scalar split `C=A/2+λ` rewritten in the table's normalization. |
| 7 | Exact free-field sources with compensating beams realize the two patterns. | PROVED, for the part odd under `z→z+π` | §6 | Correct in flat spacetime. The full source also has `k=0` and `k=2` parts. |
| 8 | If the modes balance energy and carry nonnegative energy, then `P,D≥0`, and any nonzero response gives `C>0` and `\|L\|≤C`. | PROVED conditionally | Theorem 2 | Correct. Energy balance, positivity and metric coupling of all matter are assumed. |
| 9 | A reversible spin–mode model fixes the drive sign and allows any positive strength. | PROVED given `Z_i>0` | §8, eqs. (9)–(10) | The algebra is correct. The sign of `R` comes from `Z_i>0`, not from conservation alone. |
| 10 | A static mass attracts slow bodies with an inverse-square law; if `D=0`, `G_N=A/(8π)`. | PROVED given claims 5 and 8; IDENTIFIED for `h` as the metric read by clocks and bodies | §9 | Correct. The metric reading is testable by redshift, free fall and light propagation. |
| 11 | `−1≤γ≤1`, and Cassini is consistent with a silent area channel. | PROVED for the bound, with passivity; IDENTIFIED for the solar application | §9.1 | Correct with passivity, which is not restated there. The empirical claim is suitably modest. |
| 12 | Counterexamples show that common propagation, absence of a scalar, and the strength are independent inputs. | PROVED | §10 | Correct and useful. |

## 3. Problems

I found no P0 defects.

**P1-1. "Total source" versus one Fourier mode (`main.tex`, end of §5, §7, abstract).**
- §5 says "The dynamical test below applies to the total source." §7 says "This is the work in a single standing mode." The second statement is the accurate one.
- The transverse block in §6 is `(1/2+f+g+2fg) diag(σ,1)`, with `2fg=(b²/4)(cos 2z−cos 2t)`. The source also has uniform `T^{00}=T^{33}=5/2`. It therefore drives `k=0` and `k=2` as well as `k=1`.
- The `k=2` drive is constant in time, so that mode returns to rest at `t=2π` and gives no net work. The `k=0` part does not cancel.
- Taking eq. (1) literally at `k=0`, the matter energy change per volume is `−½F(∫T̄dt,∫T̄dt)`. For the Maxwell source the mean stress is `diag(5/2,−1/2,1/2,5/2)`, so `F=13A` and the change is `−26π²A`.
- The `k=1` work per volume is `−81π²A/800`, smaller by a factor of about 257.
- The `k=0` sector is also where the torus constraint fails, as the manuscript itself notes. The abstract's "work lost by such a source" is therefore not the quantity computed.
- *Fix:* say that the test applies to the `cos z` component of the total source. State that the `k=0` response is not treated, and explain why translation invariance lets the `k=1` balance be considered separately.

**P1-2. The "second route to positivity" is not independent (§8, abstract).**
- §8 opens with "There is a second route to positivity which avoids a prescribed cycle." The abstract says a model shows "how energy conservation can fix the sign".
- Conservation gives `d_i=−s_i/(2Z_i)`, hence `R=Σ s_i²/(4Z_i)`. If every `Z_i<0`, conservation holds equally well and `R<0`.
- Conservation fixes the relative sign of the read and drive couplings. The sign of `R` comes from `Z_i>0`, the same physical input as Theorem 2's nonnegative free energy. The assumption is tagged in the section but missing from the abstract's sentence.
- *Fix:* write "energy conservation together with positive mode energy", and describe §8 as an explicit realization, not a second route.

**P1-3. The detector-to-field identification is not isolated (§3, eq. (2)).**
- The detector calculation gives a local signal times a local crossing rate. `F(T,KK)` in eq. (1) is the source of a propagating field as read by light.
- The text assigns a gain and says "This gives the condition on the reduced response". Nothing shown makes the local signal equal to that source term.
- Theorem 1 uses only eq. (2), so the detector construction is motivation, not a logical premise.
- *Fix:* add an explicit [Assumed] statement. One option is that the converted reading equals the linearized focusing `Ric(K,K)=−½□h(K,K)`, which matches eq. (1) and §9. Also tag the alternating bilinear input as a model choice.

**P1-4. Untagged or compressed hypotheses in Theorem 2 and §9.**
- "Independently balanced mode" is not defined in the theorem. It should say that the energy lost by matter through a given Fourier component equals the free energy gained by that component.
- The proof derives the energy shift for a particle and then applies it to Maxwell and scalar fields "when the full source couples in this way". The result does extend at first order, through `δH=−δL=½h:T` for minimal coupling, but this is not shown.
- Universal metric coupling and the slow-body equation are physical identifications and carry no tag.
- *Fix:* one sentence for each.

**P1-5. Missing hypothesis on the `γ` bound (§9.1).**
- The text reads "in the exterior with `C>0`, the ratio … `−1≤γ≤1`". `C>0` alone is not enough. For `A=1`, `B=−0.9`, one has `C=0.1`, `L=0.9` and `γ=9`.
- The bound needs `P,D≥0`.
- *Fix:* add "with both modes passive".

**P1-6. Relation to known results is under-stated (§§4, 5, 7, 9).**
- Eq. (5) (`C`, `L` in terms of `P`, `D`) is equivalent to `C=A/2+λ`, `L=A/2−λ`, the massless tensor-plus-scalar split. The weights `100/81` and `25/16` are only `1/(4u²)` and `1/(4w²)` for the chosen stress amplitudes.
- That a positive-energy scalar lowers `γ` below one is standard in scalar–tensor gravity. The torus constraint obstruction is also known.
- The manuscript credits Deser for the sign argument and calls the tensor and scalar structures "familiar", which is honest but incomplete.
- *Fix:* state the equivalence. Cite standard sources for the exchange decomposition, scalar–tensor `γ`, the parametrized post-Newtonian convention, and linearization on closed flat space.

**P2-1. Invariance wording (§4).** "This argument uses no prior invariant ansatz for the numerator" is true of the general `F`. However, eq. (2) already contains the invariant `(P·K)²`, so Lorentz structure enters through the premise. Say so.

**P2-2. Overloaded notation.** These reuses make Theorem 2 harder to read than it needs to be:
- `P` is a momentum and a response.
- `D` is a matrix and a response.
- `L` is a turn, a photon momentum and a static coefficient.
- `f,g` are a mixture fraction, travelling waves and potential gradients.
- `U,V` are a receiver, a vector and field amplitudes.
- `z`, `u` and `y` each have several meanings.

**P2-3. Thought experiments.** The "tests" are idealized calculations. One sentence should say that no measurement is proposed.

**P2-4. Project wording.** The closing link advertises "source manuscripts, and independent referee reports". This is project housekeeping. A plain code-availability statement would do.

**P2-5. Terms and tags.** "Exchange Physics" is not defined for a new reader, and the tags [Calculated] and [Assumed] have no legend.

## 4. What is solid

**Theorem 1, reworked from scratch. Every step holds.**
- Reciprocity between photons gives `(a(k)−a(l))(K·L)²=0`. A third ray handles parallel pairs, so there is a single gain `A`.
- `Q_P(1,n)=c+2b·n+nᵀDn=0` on the unit sphere. Opposite directions give `b=0`, the axes give `D_ii=−c`, and the diagonals give `D_ij=0`. Hence `Q_P(V)=c(P)V²`.
- The rest vector is a valid stream, since `K(e₁)+K(e₂)=(1,0,0,0)`. Reciprocity with it gives `c(P)=c(e₀)P²`.
- The light and rest dyads span the symmetric tensors, because a quadratic form vanishing on the cone is `cV²`, and vanishing at rest gives `c=0`.
- `C=A+B`, `L=−B` and `λ=B+A/2` are correct.

**Theorem 2, reworked from scratch. Every sign and factor holds.**
- With `S^{0b}=S^{3b}`, the longitudinal parts cancel. `S:S=2(u²+v²+w²)` and `trS=−2w`, which gives eq. (4) for `F(S,S)`.
- `P=2A(9/20)²=81A/200` and `D=2(A+2B)(2/5)²=8(A+2B)/25`. Substitution gives `C=A+B` and `L=−B`.
- `y=R(t cos t−sin t)` satisfies `y''+y=−2R sin t` with zero initial data, and `y'=−Rt sin t`.
- Varying `g^{ab}p_ap_b=m²` in the stated signature gives `2Eδp₀=h_{ab}P^aP^b`, so the matter power is `+T:ḣ/2`.
- `∫₀^{2π}t sin²t dt=π²`, hence `ΔE_m=−π²R/2`. The canonical mode energy `(y'²+y²)/(8R)` at the end is `+π²R/2`, an independent check.
- The uniform `T^{00}` and `T^{33}` do no work on the `cos z` mode, so the beams do not spoil the result.

**Table 1.** All counts, energies and stresses are correct: `5/2`, `9/10`, `40`, `36/5`, `32/5`. The half-differences give `S_+` and `S_0`.

**Section 6 sources.**
- The Maxwell and scalar equations both reduce to `U_t=V_z`, `V_t=U_z`, and both hold.
- The stresses are correct, including the sign of `T^{03}`. The beams bring `T^{00}` and `T^{33}` to `5/2` and `T^{03}` to zero. The beam densities are at least `1/4`.
- The odd part is exactly `b sin t cos z diag(σ,1)`, and the chosen `b` values reproduce `S_+` and `S_0`.
- Scope: free matter in flat spacetime.

**Section 3 algebra.** The amplitudes, the weights `1/2` and `1`, the signal `2|z|²`, the identity `|det[k,u]|²=2K·K(u)` and the crossing Jacobian are all correct.

**Section 8 algebra.** The Bloch equations, the power `zh'/2`, the free solution, the normalization `m=sin t`, the cost `r²/2` and eq. (10) for `d_i` and `R` are correct, given `Z_i>0`.

**Section 9.**
- `∇²Φ=Cρ` and `∇²Ψ=Lρ` follow from eq. (1) with correct signs.
- The linearized Ricci components, the equation `(f−g)'=(f−g)/r`, and `G_N=A/(8π)` are correct.
- `D/P=(64/81)(1−γ)/(1+γ)` is correct.
- The flat-torus constraint formula in §7 also has the right sign in this signature.

**Section 10.** The instantaneous trace term leaves light readings unchanged, does no net work over the cycle, and flips `C` to `−C`. The scalar example gives the stated `C`, `L` and `D=16λ/25`.

## 5. Confidence

"True as stated" includes the stated hypotheses.

| Claim | Probability | Reason |
|---|---|---|
| Turn-order signal and crossing rate (1, 2) | 0.99 | Direct algebra, rechecked. |
| Eq. (2) as the physical response of light to matter through this detector (3) | 0.15 for the detector origin | The form `T(K,K)` agrees with established gravity, but nothing here supports the exchange-detector mechanism. |
| Theorem 1 (4) | 0.98 | Complete short proof, rechecked. |
| Common massless response as a fact about gravity (5) | 0.9 in the weak-field regime | Assumed here; my estimate rests on standard gravitational physics, not on this text. |
| Response sum rule (6) | 0.99 | Exact algebra. |
| Field sources (7) | 0.98 | Exact, for the odd component. |
| Conditional sign theorem (8) | 0.96 | Correct; the small doubt is the undefined term "independently balanced". |
| Spin–mode model (9) | 0.97 with `Z_i>0`; 0.05 if read as conservation alone | The sign follows `Z_i`. |
| Static attraction and `G_N=A/(8π)` (10) | 0.97 conditional | Rechecked. |
| `γ` bound and Cassini reading (11) | 0.97 with passivity stated | The bound fails with only `C>0`. |
| Independence examples (12) | 0.97 | Rechecked. |

**Work as a whole: 0.93.** This is the probability that the conditional mathematical results are correct as stated, after the P1 wording corrections. It is not a probability that the exchange detector describes nature.

## 6. What would change my mind

**Upward, to ACCEPT:**
- The §5 sentence and the abstract corrected to refer to one Fourier component.
- `Z_i>0` named wherever the §8 sign result is stated.
- The detector-to-field identification written as its own assumption.
- Passivity added to the `γ` bound.
- A stronger scientific case would also need a derivation of eq. (1), or of eq. (2) as a field response, from the exchange construction. An asymptotically flat, localized version of the source would remove the torus problem.

**Downward:**
- A demonstration that the `k=1` energy balance cannot be separated from the `k=0` sector at leading order. This would undermine the dynamical test for the constructed sources, though not the algebra.
- A symmetric bilinear `F` satisfying eq. (2) but not of the form in Theorem 1. I believe the proof excludes this.
- Evidence that the cited companion paper defines the light reading in a way incompatible with eq. (2).

## 7. Not checked

- **Companion calculations.** The manuscript links to a repository, but no code, tests or README were supplied. I would need those files to compare them with the displayed numbers.
- **The two Washburn preprints.** I could not check the detector's origin, the comparison cost, or the attributed equilibrium condition `Ric(K,K)=A T(K,K)`. I would need both texts.
- **External citations.** The Deser, Niedermann–Padilla, Gertsenshtein and Cassini entries, and the quoted `γ` value, agree with my recollection. I did not consult the sources, and I could not resolve any DOI or link.
- **Novelty.** I had no literature access, so the attribution comments in P1-6 rest on general knowledge.
- **Typesetting.** I did not compile the file or inspect the figures. By reading, the internal section, table, theorem and equation references appear consistent.
- **Self-gravitating realization.** I did not test whether either full source extends to a consistent solution with gravity included. The manuscript says this is open.
