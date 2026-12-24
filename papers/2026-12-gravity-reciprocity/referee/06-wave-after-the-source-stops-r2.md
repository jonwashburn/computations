<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:25:05.654721+00:00, input_sha256=92870265ae7451a317348aa3ca59c0f5f25ca1113ce40dbf3545280c868766be -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

The manuscript proves a conditional uniqueness result. It assumes a causal, linear, translatable receiver with the exact work law ∫f′y, nonnegative total work, and driven response a + c/(1+s²) at four rates. The continuous reading after switch-off is then forced to be −(c/10)(3cos t + sin t). The higher-order version, the threshold 2D ≤ n, the common price formula, and the compactly supported later probe are also correctly proved. I reworked these and found no sign, factor or logical error.

The manuscript does not establish that any gravitational apparatus obeys the work law, that the resonance is derived rather than calibrated in, or that anything propagates. The text says each of these itself.

I found no P0 defect. The most important problem is in the companion checks. For this paper they compare hard-coded strings with the LaTeX rather than comparing computed tables, and they do not test uniqueness, the explicit receiver's work integral, or the gravity normalization.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The probe g = 2eˣ−15e²ˣ+30e³ˣ−17e⁴ˣ costs zero work, and f costs c/20 | PROVED | §3, eq. (3) | Correct. Uses only A[1]=B[1]=0 and m = a+cF at the rates used. |
| 2 | Theorem 1: c ≥ 0 and y(t) = −(c/10)(3cos t + sin t) for t > 0 | PROVED (conditional) | §4 | Complete. Hypotheses: linearity, causality, translation, calibration at s=1..4, y continuous on x>0 with finite right limit, exact local work with no switch payment, and nonnegativity for all real r and all t>0. The work law carries the conclusion, and this is admitted. |
| 3 | Theorem 2: the same for order-n drives with P of degree 2D ≤ n, using one probe on n+3 rates | PROVED (conditional) | §5 | Complete. Also needs m calibrated on the rates of A. |
| 4 | Proposition 3: no switch payment with p_D ≠ 0 forces 2D ≤ n | PROVED | §5.1 | Complete contradiction argument, for the stated even-polynomial family only. |
| 5 | A nonnegative price at every delay does not by itself force evolution | PROVED | §4.1 | The frozen price is well defined, nonnegative, and differs from the causal price (2c\|Z_A\|² against 0 at half a period). |
| 6 | Common price 𝒲(f) = (c/2)\|𝒵(f)\|² on finite sums, realized by an explicit receiver | PROVED; the receiver's work identity is stated without derivation | §6, eqs. (7), (8) | Correct. I supplied the missing integration by parts (Section 4 below). |
| 7 | Theorem 4: probes confined to (a, a+T) recover both state coordinates when c > 0 | PROVED (conditional) | §7 | Complete, for the price on the span of the §6 drives. |
| 8 | A unit real probe needs peak at least 1/T² | PROVED | §7.4 | Correct lower bound. Attainment is explicitly not claimed. |
| 9 | Work law, passivity, no payment at a switch, no other channel | ASSUMED | §2 | Tagged `[Assumed]` and described as "a restriction on the actual apparatus". |
| 10 | Under full passivity, singular Pick interpolation already gives a unique transfer function | ARGUED (standard result cited) | §2 | Correct. The ratio cs/(1+s²) has Pick kernel c(1+rs)F(r)F(s), of rank two. |
| 11 | y is metric shear, the supply is source power, and c = 1/b | IDENTIFIED | §§2, 8 | Supported by the particle-energy variation and an assumed linearized field equation. It would be tested by measuring shear response at several growth rates together with the full energy account. |
| 12 | b > 0 and a_r = −cM(r)/(16πr²) | PROVED, conditional on 9 and 11 | §8 | Signs and factors are correct. With 1/(2b)=8πG it reduces to −GM/r². |

**Prose against proofs.** I found no material overclaim in the title or abstract.
- The abstract says "we give a conditional answer" and "The work law is a physical premise". That matches the theorems.
- The title says "Wave", while the result concerns the time dependence of one standing-mode amplitude. The abstract ("a single spatial standing mode") and §9 ("A theory of propagation from one place to another must also specify the spatial modes…") state this limit.

## 3. Problems

**P0.** None found.

**P1-1. Companion coverage for this paper is weaker than its descriptions say.** (`check_paper.py`, `verify_part2.py`, `test_lock.py`)
- `check_paper.py` describes itself as "comparing regenerated tables against the six LaTeX manuscripts". The Paper 6 block uses only literal strings and never reads any `paper6_*` table. The LaTeX and the computed values are linked only because the same numbers were typed in both places.
- `verify_paper6` is documented as "Verify all mathematical claims in Paper 6", but several claims are not tested:
  - Uniqueness in Theorem 1. The code checks only that the coefficient vector is a left null vector of the error matrix, that is, that the constraint is preserved.
  - The local integral ∫f′y for the explicit receiver of §6.
  - The §8 chain c = 1/b, 2(r²Ψ′)′ = r²ρ/(2b), a_r = −cM/(16πr²). The last formula is only searched for as a string.
  - Theorem 2 with D ≥ 2 on the admissible side. Only D = 1 is run.
- Only one manuscript mutation test concerns this paper.

*Fix:* build the Paper 6 strings from the tables. Add an exact check of ∫f′y for a two-cut drive, a check of the transverse projection and static normalization, and a D=2, n=4 case. Otherwise, narrow the docstrings.

**P2-1. The receiver's work identity is asserted without derivation.** (`main.tex` §6)
The text says the receiver "has exact local work … proving consistency of all hypotheses" but gives no calculation. This statement also supplies the converse behind "exactly when" in §5.1. The identity is true.
*Fix:* add the two integrations by parts, note where 2D ≤ n is used, and cross-reference §6 from §5.1.

**P2-2. The role of the work law in §6 should be separated from Laplace uniqueness.** (`main.tex` §6)
§6 assumes the rate match "for every positive s". If the receiver is also a causal convolution, Laplace uniqueness fixes its kernel, and hence the future, with no positivity assumption. The work law is essential in Theorems 1 and 2, which use finitely many rates, or when no convolution representation is assumed. §2 compares only with full passivity.
*Fix:* one sentence saying this.

**P2-3. The interpolation references are imprecise.** (`main.tex` §2, refs. [1], [2])
The classical fact used is uniqueness for interior positive-real interpolation with a singular Pick matrix. Reference [2] is titled for boundary problems and generalized Schur functions. Reference [1] is a general theory of dissipative systems. The attribution itself is honest.
*Fix:* cite a standard source for the classical interior theorem.

**P2-4. "The first cut costs zero" can be misread.** (`main.tex` §7.2)
The zero-cost cut is the one at a+T, which is first in the sentence but later in time. The cut at a carries the state −z.
*Fix:* "The cut at a+T costs zero."

**P2-5. Symbols are heavily reused.** (`main.tex`, throughout)
- a is the instantaneous offset and the probe's start time.
- r is an amplitude, a rate and a radius.
- D is a polynomial degree, a derivative and a work reading.
- L is a train and a function.
- b is a moment and the gravitational coupling.
- z is a coordinate, a complex state and a residue variable.

The clash of a in Theorem 4 with a in eq. (1), and of r in §3, are the most likely to mislead.
*Fix:* rename at least those two.

**P2-6. The scope of "any further work test" is implicit.** (`main.tex`, Theorem 4)
The proof covers tests in the span of the §6 drives.
*Fix:* say so in the statement. It would also help to note that under the local work law D₁−D is exactly the work done during (a, a+T), so the later observer needs no access to the earlier work.

**P2-7. The background's own response is not discussed.** (`main.tex` §§2, 8)
§2 says a physical stress "needs a background with enough energy". It does not say that the background's response to the shear must be negligible, or included in the calibration and energy account. The theorem is protected, because a shifted resonance would fail eq. (1).
*Fix:* one sentence in §8.

**P2-8. "Referee reports" is unqualified in the manuscript.** (`main.tex`, "Calculations" line)
The README explains that these are clean-room reports and that the papers "have not undergone journal peer review". The manuscript does not.
*Fix:* add the same qualification.

**P2-9. The README overstates the manifest check.** (`README.md`, `reproduce.py`)
"Checks every distributed file against `SHA256SUMS`" is stronger than the code. The code checks every listed file and requires the core sources to be listed, but it does not detect unlisted files.
*Fix:* say "every listed file", or reject unlisted ones.

**P2-10. A dangling reference.** (`main.tex` §8)
"Let one metric describe both that shear and a static source": the preceding paragraph mentions no shear.
*Fix:* "the shear of Section 2".

## 4. What is solid

All of the following was reworked by hand from the definitions.

**Theorem 1, full rework. Every sign, factor and step holds.**
1. Multiplying eq. (3) by (1+r²)(1+s²) gives −(1+r²−rs+s²) on both sides. Hence 2W(A) = c|Z_A|² − aA[1]², which is c|Z_A|² for order one.
2. For f: A[F] = 1/2−1/5 = 3/10 and A[sF] = 1/2−2/5 = 1/10, so W = c/20.
3. For g: B[1] = 2−15+30−17 = 0, B[F] = 1−3+3−1 = 0, B[sF] = 1−6+9−4 = 0, and B[s] = 2−30+90−68 = −6.
4. For x < 0 the two cross integrals give −A_r[(r m(s)+s m(r))/(r+s)]e^{−st}. For 0 < x < t only the translated drive changes. This is eqs. (4) and (5).
5. Since W(g_t) = 0, nonnegativity of W(f)+rC(t) for all real r forces C(t) = B[R_s(t)] = 0.
6. With X′=Y and Y′=−X, R*′+sR* = YF(1+s²) − Y − sX = −sX. The initial value matches H_s because A[1]=0. B[R*]=0 follows from the three vanishing sums.
7. For the errors, B[E]=0 gives δ = B[sE]/B[s]. This is a constant-coefficient homogeneous linear system with zero initial limit, so E = 0 and δ = 0. Continuity of y on x>0 with a finite right limit is enough.
8. The values are y(π/2) = −c/10 and y(π) = 3c/10.

**Theorem 4, full rework. Every sign, factor and step holds.**
1. L has order n+1 and Z_L ≠ 0. Z_{L′} = L[sF] + iL[1−F] = −iZ_L, so real combinations of L and L′ reach every z, and both have order at least n.
2. Q(0)+iQ′(0) = z. Each term of (L+R)^{2n+3} has at least n+2 factors of one kind, so U vanishes to order n+2 at 0 and V does so at T.
3. B = (1+D_u²)V has order n at both ends, state z at 0 and state 0 at T.
4. Therefore 𝒵(p_z) = −e^{ia}z and 𝒲(A₀+p_z) = (c/2)|e^{−ia}Z_A − z|².
5. |w|²−|w−1|² = 2Re w − 1 and |w|²−|w−i|² = 2Im w − 1 give the boxed readout.

**Theorem 2.** The residue construction gives B[s^k]=0 for k<n, B[s^n]=(−1)^n and Z_B=0. For n=1 and rates 1, 2, 3, 4, six times the residues are (2, −15, 30, −17). The division identity follows from r² = s²+(r−s)(r+s), and it needs moments only up to 2D−1. The successive vanishing of M₁,…,M_{n−1} is correct.

**Proposition 3.** A[v]=B[sv] has order 2D−1 ≥ n and Z_A=0. H_s = −s p_D b is correct. B[s^{2D−1}R_s] is zero for t>0 but tends to −p_D b² ≠ 0. Scope: even polynomials with no payment at the cut.

**Explicit receiver, §6.**
- For 1 ≤ k ≤ D, ∫f′f^{(2k)} = 0, because derivatives of f through order 2k−1 ≤ n−1 are continuous. The k=0 term is an endpoint difference equal to zero.
- The oscillator term integrates by parts to (c/2)∬cos(x−u)f(x)f(u) = (c/2)|∫e^{ix}f|².
- So the hypotheses are consistent for every c ≥ 0.

**Frozen price, §4.1.** Grouping by endpoint is unambiguous, by independence of exponentials on the last interval. The values 2c|Z_A|² and 0 are correct.

**Short-pulse bound, §7.4.** ∫e^{i(x−a)}p = iz, whose imaginary part is Re z. The bound T² sup|p| follows.

**Gravity normalization, §8.**
- With signature (+−−−) and the stated Ricci convention, −2G⁽¹⁾ on the transverse mode is (s²+1) times the shear. The response is therefore −(1/b)/(1+s²) and c = 1/b.
- The source power f ẏ has the correct factor, from ½T^{μν}ḣ_{μν} with two equal contributions.
- The static equations give Ψ′ = cM/(16πr²) = Φ′.
- Scope: this follows from the assumed field equation and work premise.

**Agreement between files.** The displayed numbers in the manuscript, the extracted PDF text and the Paper 6 assertions in the code agree. All eight Paper 6 lockstep strings are present in the supplied source. Cross-references in the PDF text resolve.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| Zero-work probe and W(A)=c/20 | 0.99 | Checked arithmetically and through the kernel identity. |
| Theorem 1 | 0.99 | Existence and uniqueness reworked, and the explicit receiver agrees. |
| Theorem 2 | 0.98 | Every moment condition checked. |
| Proposition 3 | 0.98 | The contradiction was reworked, and it agrees with the direct D=1 calculation. |
| Frozen-price countermodel | 0.98 | Well-definedness and values checked. |
| Common price and receiver | 0.98 | Missing derivation supplied and consistent. |
| Theorem 4 | 0.98 | Construction and readout reworked. |
| Short-interval bound | 0.99 | One-line estimate. |
| Relation to Pick interpolation | 0.95 | The kernel was checked. The uniqueness theorem is standard, but the cited sources were not available. |
| c=1/b, b>0 and attraction, given the premises | 0.97 | Signs, conventions and the Newtonian limit all agree. |

**Work as a whole: 0.96.** This is the probability that every theorem, proposition and conditional calculation is correct as stated under its declared premises. It is not a probability that nature, or any real gravitational apparatus, satisfies the work law. The room gives no evidence on that.

## 6. What would change my mind

**Downward**
- A receiver meeting every §2 assumption and the four-rate calibration, with nonnegative work on f+rg_t for all r and t, but a different continuous reading after zero.
- An order-n drive with 2D ≤ n for which the explicit receiver's ∫f′y differs from (c/2)|𝒵(f)|².
- A prior source proving the same two-shape, relative-delay uniqueness result. This would reduce novelty but not correctness.
- Evidence that a real shear source must exchange energy at the switch, or through its background, in a way the calibration cannot detect. This would undercut the gravitational reading only.

**Upward**
- Exact code checks of the receiver's work integral, uniqueness and the §8 normalization, with LaTeX strings generated from the tables.
- A quantitative theorem bounding the error in y when the probe's work is small but nonzero and the calibration has errors. The manuscript says this is needed and does not supply it.
- An independent derivation of the full energy account for a concrete source with its background included.

## 7. Not checked

- **Execution.** I read the scripts and did not run them. A run would need the full package, including `verify_part1.py`, `SHA256SUMS` and the other five manuscripts, none of which is in the room.
- **Hashes and links.** I did not verify the manifest digests, the repository link, the DOIs or the arXiv identifiers.
- **Cited sources.** None was supplied. I judged references [1] and [2] from their titles and the use made of them. The content of [7], the author's own preprint, is unknown to me, but no theorem here depends on it.
- **Novelty.** I could not search the literature on passive systems, interpolation or convolution uniqueness.
- **Typesetting.** I saw extracted text, not rendered pages.
- **Physical premises.** Whether any realizable gravitational source satisfies the work law, linearity and the no-switch-payment condition cannot be decided from these texts. It would need a concrete apparatus model or data.
- **Other papers.** The Paper 4 and Paper 5 code was read only for context and is not reviewed here.
