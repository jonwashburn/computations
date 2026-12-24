<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:24:44.607868+00:00, input_sha256=f938eedd9b84aa6ef5c4a14946cf08666b8a6c69d6ac67db53f2c015bbb4ad05 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

The mathematical core is correct. I re-derived Theorem 1 (all three parts), Theorem 2, Proposition 3, the error bar, the sign tolerance and the controller bound by hand, and found no sign, factor or index error. The physical conclusion is conditional. If shear and static fields obey one linearized equation with one constant `b`, and the shear reading is `1/(b(1+s²))` plus an even polynomial of degree below `n` in `s²`, then nonnegative cycle work forces `b>0` and hence attraction. The text states these premises openly and concedes that the positive-energy/attraction link is already standard.

The paper does not establish that any real apparatus satisfies the premises, nor any value of Newton's constant, and it says so. The most important problem is a domain mismatch. The standing receiver assumption guarantees a finite reading only at rates tied to the "slowest sampled rate", while Theorems 1(2) and 2 conclude at every positive rate, including slower ones. This is a one-line repair. I found no P0 defect.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The drive `e^t−e^{2t}` transfers work `1/(20b)` out of matter | PROVED | §1, eq. (2) | Correct. Hypotheses: eq. (1), no incoming wave. |
| 2 | One constant `b` governs the shear equation `b(ÿ+y)=−f` and the static law `a_r=−M/(16πb r²)`, so `G_N=1/(16πb)` | PROVED from an ASSUMED field equation | §2, eqs. (3)–(4) | The algebra is correct. The common equation, metric coupling and absence of extra forces are tagged `[Assumed]`, and they carry the physical conclusion. |
| 3 | On `n+1` rates an explicit cycle has work `c/(2∏(1+s_j²))`, so nonnegative work gives `c≥0` | PROVED | Thm 1(1), §5 | Complete. Hypotheses: `m=P(s²)+c/(1+s²)` with `deg P<n` at the sampled rates, and drive moments vanishing through order `n−1`. |
| 4 | Passivity on all order-`n` cycles plus agreement on `n+3` rates gives `m=m_*` at every positive rate | PROVED | Thm 1(2), §6 | Complete once `m` is finite on all of `(0,∞)`. The stated receiver assumption does not guarantee that (Problem 1). |
| 5 | The counts `n+1`, and `n+3` for `c>0`, cannot be reduced | PROVED | Thm 1(3), §8 | Correct, relative to passivity on order-`n` cycles. |
| 6 | `(1+x)²m(√x)` lies between two polynomial interpolants, giving an explicit error bar | PROVED | Thm 2, eqs. (14)–(16) | Correct. Same domain remark as claim 4. |
| 7 | The endpoint growth orders `x^{-1}` and `x^n` are optimal | PROVED | §7.2 | Correct. The recurrence step is terse but valid. |
| 8 | There is an explicit tolerance for the sign of `c` on `n+1` rates | PROVED | §7.1 | Correct under the model form. It does not use passivity. |
| 9 | A continuous energy, bounded below, with a common centered-difference bound along an additive orbit forces `W≥0` | PROVED | Prop. 3 | The proof is complete. Its physical use rests on additivity, which the text calls a "substantial physical requirement". |
| 10 | Visible gain obeys `z≤k/4+δ`, sharply | PROVED | §9.3 | Correct for two fixed profiles with nonnegative total quadratic cost. |
| 11 | A shear comparison `|z|²/2` reproduces the cycle work with `c=|L|²` | PROVED as an identity; IDENTIFIED as a price | §10 | The identity is correct, but `|L|` is chosen to match `c`. The text admits "Nothing in the addition rule or the price selects `|L|`". |
| 12 | The fitted `c` is the gravitational `1/b`, and `W_m` is the complete work account | IDENTIFIED / ASSUMED | §§3, 4, 11 | Admitted explicitly. Measuring at `n+2` or more rates tests the form of the reading. Comparing the inferred `c/(16π)` with an independent static measurement of `G_N` tests the identification. |

**Prose against proofs.** The abstract carries its main provisos: "Provided the reading has the single-line form…" and "under the stated model assumptions". I found no material overclaim. Two wording mismatches appear as Problems 4 and 5.

## 3. Problems

**1. [P1] `main.tex` §3 against Theorems 1(2) and 2: receiver domain.**
- The text assumes a receiver "with no exponential growth faster than the slowest sampled rate". The theorems then conclude at "every positive real rate" and "each `x>0`".
- Suppose the response kernel grows at rate `γ` with `0<γ<s_min`. It meets the stated assumption, yet its response to `e^{st}` diverges for `s≤γ`, so `m(s)` is undefined there. The new-rate cycles in §6 and the passivity definition are then undefined too.
- The equality case, growth exactly at the slowest rate, also fails.
- The definition of passivity ("for every `A`") implicitly presupposes a finite `m` on `(0,∞)`, so the proofs survive.
- *Fix:* assume `m(s)` is finite for every `s>0`, for example by requiring subexponential kernel growth. Alternatively, restrict the conclusions to rates above the growth bound.

**2. [P1] `main.tex` §4: classical theory named without references.**
- The text invokes "classical Pick–Löwner and Markov–Stieltjes theory" and the "classical Schwarz symmetric-second-derivative convexity theorem". Only one boundary-interpolation paper is cited.
- These literatures bear directly on what is new. Theorem 1(2) is a conditional-positivity version of uniqueness for a degenerate Pick problem.
- The disclaimer of priority is honest, but a reader cannot check the boundary of the contribution.
- *Fix:* add a standard reference for each, plus one sentence stating how moment-constrained positivity differs from the full kernel case.

**3. [P1] `verify_part2.py`, `check_paper.py`, `test_lock.py`: coverage of this paper.**
- The displayed inversion for `c` and the bound on `|δc|` in §7.1 support the abstract's sign tolerance. `verify_paper5` tests neither.
- The manuscript check for this paper is seven hard-coded string searches. None is built from a computed table. None covers the rate counts, eq. (15), eq. (16) or the `c` formula.
- `check_paper.py` describes itself as "comparing regenerated tables against the six LaTeX manuscripts". For this paper it does not do that.
- Only one mutation test targets this paper.
- I checked the untested formulas by hand and they are correct, so this is a coverage gap and not an error.
- *Fix:* add an exact test of the `c` inversion and tolerance, add searches for the key theorem formulas, and correct the docstring.

**4. [P2] Abstract: source of the sign tolerance.**
- The abstract says: "Two polynomial interpolations bound the effect of errors at the known rates and give an explicit tolerance for the sign."
- The tolerance actually comes from a separate divided-difference formula on `n+1` nodes, not from the two interpolants on `n+3` nodes.
- §7.1 then says of "the bounds" that "They assume exact passivity". That is true of eq. (16) and false of the `|δc|` bound.
- *Fix:* separate the two statements.

**5. [P2] §1: "prove sharp rate counts and error bounds for its complete work".**
- The error bounds concern the reading `m` and the coefficient `c`, not the work.
- "Sharp" can be read as covering the error bounds, but §7.1 says the bracket "is not pointwise optimal for every passive target".
- *Fix:* use the abstract's more careful phrase, "optimal asymptotic growth orders".

**6. [P2] §7.1: the non-optimality remark has no justification.**
- It is true. For `m=1/(s²+r)` with `r≠1`, both test works are strictly positive, so the target lies strictly inside the bracket. The multiplier `r+z²` in place of `1+z²` would pin the same target exactly.
- *Fix:* add this one-line example.

**7. [P2] §3: edge work of the allowed polynomial terms.**
- The text warns that a singular impulse at switch-off needs separate analysis, but does not say whether its own polynomial terms create one.
- They do not. For `deg P<n`, the singular part of `ẏ` at `t=0` involves at most the `(n−2)`th derivative of a delta function. It pairs with derivatives of `f` that vanish there.
- *Fix:* state this. It explains the restriction `deg P<n` and closes a natural question.

**8. [P2] §§1, 4, 11: two logical uses of the sign test are blended.**
- Measuring `W` (or the readings) and finding its sign needs no passivity.
- Assuming passivity excludes `c<0` in advance, so nothing is left to distinguish.
- *Fix:* one sentence separating the measurement from the theoretical exclusion.

**9. [P2] §11: units of the `G_N` formula.**
- `G_N=(W/8π)∏(1+s_j²)` holds for unit drive coefficients, unit wave number, light speed one, and work divided by the cell integral of `cos²z`.
- *Fix:* restate these normalizations beside the formula, or give the dimensional version.

**10. [P2] Notation.**
- `A` is a drive and also a residue in eq. (17).
- `Q` is a polarization matrix and also `(1+x)²m`.
- `z` is a coordinate, a transform variable, a visible gain and a shear parameter.
- `Z(x)` and `Z_A` are unrelated.
- `b` is the coupling, and `b_j` are drive coefficients.
- *Fix:* rename at least the residues in eq. (17) and the gain in §9.3.

**11. [P2] Tags and residue.**
- The manuscript uses `[Model input]` and `[Open]`. The README defines `[Model input / derived bound]` and has no `[Open]`. The manuscript never defines its tags.
- The scripts refer to "Paper 5", but the README does not number the papers.
- "Section 2" in §3 is a typed number, not a live reference. It is currently correct.
- Forced page breaks fall inside a proof and between closely linked paragraphs.

## 4. What is solid

**Rework A: sign test (Theorem 1(1)). Every sign and factor holds.**
1. Direct integration gives `W(A,B)=−Σ a_i b_j s_i m(t_j)/(s_i+t_j)`.
2. For `K_r=1/(s²+r)`, `(sK_r(t)+tK_r(s))/(s+t)=K_r(s)K_r(t)(s²−st+t²+r)`. The negative of this equals `(r+st)K_r(s)K_r(t)−K_r(s)−K_r(t)`.
3. Summing with `A[1]=0` gives `2W=rA[K_r]²+A[sK_r]²`.
4. From `st²/(s+t)=st−s²t/(s+t)` one gets `W_{s²m}(A)=−A[s]A[sm]−W_m(sA)`. Repeated use reduces `s^{2k}` with `k≤n−1` to a constant response on a cycle of order at least one, which costs zero.
5. With `R_A=1/D`, the `z^{−n−1}` decay gives `n` vanishing moments. Also `R_A(i)=−iZ_A` and `|R_A(i)|²=1/∏(1+s_j²)`, so `W=c/(2∏(1+s_j²))`.
6. For rates 1 and 2 this is `c/20`. The direct integral is `−(1/b)(1/4−1/15−1/3+1/10)=1/(20b)`. They agree.

**Rework B: Theorem 2. Every sign and factor holds.**
1. There are `n+4` rates and a cubic numerator, so the decay is at least `z^{−n−1}`.
2. The residue is `a_j=(1+x_j)(α−βs_j)/∏_{k≠j}(s_k−s_j)`.
3. The value is `R(s_j)=(1+x_j)(α+βs_j)/(2s_j∏_{k≠j}(s_k+s_j))`.
4. Hence `a_j s_j R(s_j)=(1+x_j)²(α²−β²x_j)/(2∏_{k≠j}(x_k−x_j))`, which is eq. (15).
5. Expanding the Lagrange weights gives `(H(x)−I(H)(x))/∏(u_i−x)`.
6. The two tests give `(Q−I(Q))/∏≥0` and `(I(XQ)−xQ)/∏≥0`. This is the bracket, whichever sign the product has.
7. For `m_*`, the degrees are at most `n+1` and `n+2`, so subtraction is exact. This step does not need `c≥0`.

**Other results checked and found sound**
- **Theorem 1(2).** The null cycle has `Z_A=0`. The linear term must vanish, and the residual `b_s s R_A(s)(m−m_*)` has nonzero prefactors. Scope: `m` finite on `(0,∞)` and passive on all order-`n` cycles. The `c=0` remark (`n+1` rates suffice) also holds.
- **Theorem 1(3).** At `n` nodes a costless polynomial matches `−1/(1+x)`. At `n+2` nodes the residues have the claimed signs, `deg P_1=n−1`, and the two-line reading is passive.
- **Unisolvence remark.** Correct, and an honest statement that `n+1` rates cannot test the model form.
- **Growth orders.** `1/s²` costs `A[1/s]²/2` and `(−s²)^n` costs `A[s^n]²/2`. Both are passive and realize the stated orders.
- **Sign tolerance.** The formula for `c` follows from the partial fractions of `1/∏(x_k−z)` at `z=−1`. The bound on `|δc|` follows by linearity.
- **Metric reduction.** With signature `(+−−−)` and the stated Ricci convention, the transverse part of `−2G^{(1)}` is `(∂_t²−∂_z²)h`. The static equations and `G_N=1/(16πb)` are correct, as is the sign of the work term `½T^{μν}∂_t h_{μν}`.
- **Proposition 3.** The interior-minimum argument is complete for continuous `F` on the whole line.
- **§9.2.** The map has slopes 3/2, 1 and 1/2, and the centered change is exactly `−2h²`.
- **§9.3.** The identity, bound, sharp example and the `∓z` works from `60z` coupling all check.
- **§10.** The equivalence of drives under `Z_A=Z_B`, the shear price `|z|²/2` and the centered difference all check.
- **Code against text.** By reading, the formulas in `verify_paper5` match the manuscript wherever they overlap, and the seven searched strings are present. The supplied PDF text agrees with the source in the formulas I compared.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Toy work `1/(20b)` | 0.99 | Computed two ways |
| 2. Common `b` gives both equations | 0.98 | Re-derived; conventions consistent |
| 3. Theorem 1(1) | 0.99 | Full rework |
| 4. Theorem 1(2) | 0.97 | Proof complete; small deduction for the domain wording |
| 5. Theorem 1(3) | 0.98 | Both counterexamples checked |
| 6. Theorem 2 and error bar | 0.97 | Full rework; same domain wording |
| 7. Optimal growth orders | 0.98 | Explicit passive witnesses |
| 8. Sign tolerance | 0.98 | Derived by hand; not covered by the code |
| 9. Proposition 3 | 0.98 | Proof checked line by line |
| 10. Controller bound | 0.99 | Elementary algebra |
| 11. Shear comparison identity | 0.98 | Identity checked; match to `c` is by choice of `|L|` |
| 12a. Premises imply attraction | 0.97 | Follows from claims 2 and 3 |
| 12b. A real apparatus could satisfy all premises together | 0.3 | The room offers no evidence; the text lists this as open |

**Work as a whole: 0.95.** This is the probability that every theorem, proposition and displayed formula is correct, reading `m` as finite at all positive rates and the physical conclusions as conditional on the tagged premises. It is not a probability that the experiment is realizable or that the framework in reference [6] is right.

## 6. What would change my mind

**Toward a lower assessment**
- A passive `m`, finite on `(0,∞)`, that agrees with some `m_*` at `n+3` rates and differs elsewhere, or that violates the bracket (14).
- A demonstration that the quadratic work of any consistent background plus signed stress necessarily contains a term outside `P(s²)+c/(1+s²)`. That would leave the theorems intact but empty the physical identification.
- A prior publication containing the same moment-constrained rate counts, which would remove the stated contribution.

**Toward a higher assessment**
- The domain hypothesis repaired and the classical references supplied.
- An explicit source, background and support model in which eq. (6) is derived as the complete quadratic work and `c=1/b` follows.
- Data at `n+2` or more rates that test the assumed form, with the inferred `c` compared with an independent static measurement.

## 7. Not checked

- **Execution.** I did not run any code. `verify_part1.py`, `SHA256SUMS`, the other five manuscripts and the generated CSV files are absent, so the full reproduction and lockstep run cannot be assessed from this room. I would need the complete repository and a run log.
- **File hashes.** I did not verify the manifest digests.
- **References.** I could not open any cited work.
  - I could not confirm that references [1] and [2] state the spin-two attraction result as described, that [5] supports the uniqueness statement, or that the DOI and shear price attributed to [6] are correct.
  - From memory and not from the room, I associate Deser's article with pages 752–755, not 652–655. The author should check this.
- **Novelty.** I could not search the literature on Pick, Löwner or conditionally positive kernels.
- **Physical realizability.** The room contains no apparatus model, background solution or data. I cannot judge whether the complete work account in eq. (6) is achievable.
- **Typeset appearance.** I saw extracted text only, not the rendered pages.
