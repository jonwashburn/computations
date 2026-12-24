<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:32:09.772984+00:00, input_sha256=537799aaa413ab10ece67be38857129e4c9e4bdaee642b4d93c3d907e27ae7fa -->

# Referee report

## 1. Verdict

- `Theory / Claims Verdict: ACCEPT`
- `Engineering Utility Verdict: N/A (pure theory)`

Both theorems are correct under their stated hypotheses. I reworked the proofs line by line and found no sign, factor or domain error.

**Established:**
- The complete marked history of six rows determines exactly the five-dimensional span of I, A, C, D, W among separately quadratic readings.
- The first six-row table suffices if and only if the type law is injective on positive areas.
- Four zeros within that span leave only real multiples of −det G, which is the contracted linearized Einstein operator.

**Not established:** anything about nature. The identification of pair totals with a wave covector and polarization factors, the quadratic form of the response, the four zeros and the matter coupling are all inputs. The manuscript says so.

**Most important problem:** the gravitational content rests entirely on these inputs. The "four tests" constrain a chosen function of the exchange data; they do not report anything the exchange model measures. This is a disclosed limit of scope, not an error. The most important item to fix is the companion code, which does not test the hard half of Theorem 1 and does not link its computed tables to this manuscript's text.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The exchange rule is a normalized process: probabilities sum to one, R is preserved, mark probabilities sum to one | PROVED, for a model tagged `[Model input]` | §2, §2.1 | Correct. The choice of model itself is imported from ref. [1]. |
| 2 | Complete six-row histories are unchanged by P→Pg with \|det g\|=1, so H(k_g,u_g,v_g)=δ³H | PROVED | §3 | Correct. It uses only homogeneity of H and commutation of left and right actions. No regularity of the decoder is needed. |
| 3 | Every separately quadratic reading lies in span{I,A,C,D,W} | PROVED | §3.1–3.4, Theorem 1 | Complete. Hypotheses: H is separately quadratic, depends only on the totals, and is a function of the complete six-row data for all R>0. |
| 4 | All five terms are readable, and the first table suffices if and only if w is injective on a>0 | PROVED | §4, §4.1 | Correct in both directions. Scope is the first contact of the six rows only, as stated. |
| 5 | Three successive contacts on 24 rows give ratios I,A,C,D,W,W for any type rule | PROVED | §5 | Correct. The unit of scale is supplied by the reference groups with T²=1. |
| 6 | The upper bound fails if the full 24-row table is available, with d² as counterexample | PROVED | §4.2, §5 | Correct. The restriction to six ratios is an admitted stipulation. |
| 7 | The four zeros hold if and only if H=bℰ, with b=−4H(N,M,J) | PROVED | Theorem 2, §6 | Correct. This is rank-four linear algebra on the five-dimensional class. |
| 8 | A shift condition can replace the fourth zero, and gauge invariance plus conservation imply that version | PROVED | §6.1 | Correct. |
| 9 | −2G⁽¹⁾ contracted with uu and vv equals A+C+D−I−2W | PROVED | §7, eq. (15) | Correct with the stated Ricci convention. |
| 10 | The pair totals are a wave covector and dyad factors, and the spinor metric is the spacetime metric η | ASSUMED / IDENTIFIED | §1.1 `[Assumed]`, §7 | Openly assumed. Nothing in the room supports it physically. A test would need an independent measurement of field response against prepared totals, which the paper does not propose. |
| 11 | G_N=1/(16πb), with positive b attractive | ASSUMED coupling, then correct algebra | §7 `[Assumed]` | The conditional formula is right. |
| 12 | A scalar wave reading of det G fails, being semidefinite of rank two in k | PROVED | §6.2 | Correct for fixed independent future u, v. |

## 3. Problems

I found no P0 defect.

**P1. Companion checks do not cover the main theorem and are only loosely tied to this paper.**
*Files: `verify_part2.py` (`verify_paper4`), `check_paper.py` (Paper 4 block), `test_lock.py`.*

- The reconstruction check starts from an H already built as a combination of the five terms. It cannot detect a sixth invariant, so the upper bound of Theorem 1 is untested.
- No type law w is ever instantiated. The recovery of a_ij by w=(1,a)/(1+a) and the injectivity criterion are therefore untested. The "collision" check compares pair probabilities only.
- Invariance of multi-step marked histories under P→Pg is not tested. The three-step matching test uses one unitary and omits types and marks.
- The `check_paper.py` docstring says it compares "regenerated CSV tables and key formulas" with the manuscripts. For this paper it searches only for hand-typed strings and never uses the computed `paper4_*` tables. The matching-ratio table and eq. (15) are not searched for at all. There is one mutation test for this paper.

This does not affect the results, because the written proofs are complete.

*Fix:*
- Compute the nullspace of the infinitesimal sl(2,ℂ) action on the 1000-dimensional space of separately quadratic forms and confirm dimension five.
- Add a two-step marked-history test with an explicit w.
- Generate the LaTeX table rows from the computed table.

**P2. The attribution of the five-term list is imprecise.**
*File: `main.tex`, abstract and §6.1.*

The abstract says "We derive the five possible Lorentz-invariant terms". Section 6.1 says "The five-term Lorentz-invariant list and the uniqueness of the linearized Einstein operator … are standard results in Fierz--Pauli spin-two theory". A symmetric quadratic action identifies C with D and so has four two-derivative terms, not five. Five appear only when field and receiver are not assumed reciprocal, which the paper itself allows.

*Fix:* say that four terms are standard for a reciprocal action, that the fifth comes from splitting C and D, and cite a source for the equation-level list. Signal in the abstract that the list is standard and the route is new.

**P2. The restriction to six ratios is left as a bare stipulation when a principled condition is available.**
*File: `main.tex`, §5 and Theorem 2.*

The ratios depend on the reference only through T²=1, not through its direction. Suppose the same H(k,u,v) must be returned for every unit future timelike reference total. Moving all rows by a common g with |det g|=1 leaves the data unchanged, so H is invariant and Theorem 1's upper bound applies, even with the full 24-row table.

*Fix:* add this remark, or replace the stipulation with it.

**P2. The attainable domain is not connected to the physical use.**
*File: `main.tex`, §3.4 and §7.*

Preparations realize only future causal totals. A static source, the natural setting for G_N and attraction, has spacelike k. Values there follow from the assumed quadratic form, not from any direct preparation. Section 3.4 states the algebraic extension to "spacelike inputs", but the closing list of missing physical steps does not mention this.

*Fix:* add one sentence in §7.

**P2. Symbols are used before definition.**
*File: `main.tex`, §5.*

The statement that ℰ+λd² "would pass all four tests below with the same scale b" appears before ℰ, the tests and b are defined in §6.

*Fix:* add a forward reference, or move the sentence to follow Theorem 2.

**P2. Notation is overloaded.**
*File: `main.tex`, throughout.*

- a and b are areas in §4.1, then a coefficient and the coupling scale in §6.
- R is both the area sum and the Ricci tensor.
- G is the Gram matrix, the Einstein tensor and Newton's constant.
- P is both a matrix and a probability.
- A and D name invariants as well as writing matrices.

*Fix:* rename at least the colliding areas in §4.1 and the Gram matrix.

**P2. "Attraction" is stated without derivation or citation.**
*File: `main.tex`, §7.*

*Fix:* add the one-line static limit given in Section 4 below.

**P2. Presentation.**
*File: `main.tex`.*

- Hard-coded `\newpage` commands appear throughout the body.
- "Section~4.2" is typed by hand instead of cross-referenced.
- The classical invariant-theory fact is cited to a 2015 category paper; a classical source would serve readers better.
- The closing note advertises "independent clean-room referee reports" without saying who or what produced them. That is process language, and readers may misjudge its weight. State the nature of the reports or remove the phrase.

## 4. What is solid

**Theorem 1, upper bound (reworked in full).**

1. For P→Pg, every a_ij is multiplied by δ=|det g|². Left unitaries commute with g. At δ=1 all pair, type and mark probabilities and all Z states agree along every branch.
2. Replacing g by δ^{-1/4}g gives |det|²=1 and scales totals by δ^{-1/2}. Degree six in the totals gives the factor δ³. Correct.
3. A quadratic form that vanishes at (1,±n) for all unit n has no mixed terms and has spatial part −q(T) times the identity. Hence q(x)=q(T)x². Correct.
4. N·M=N·J=M·J=1/2, so W(N,M,J)=1/8 and the factor 8 in F is right.
5. The identity [q,r]p−[p,r]q=−[p,q]r holds. Rescaling representatives extends the zero to all triples of distinct null directions, and polynomial continuity covers coincident ones.
6. (n+m)²=2n·m=δ gives F(T,n,m)=δ²F(T,N,M)=4(n·m)²F(T,N,M). Correct.
7. A, C and D vanish when k, u and v respectively are null, so no subtraction spoils another.
8. For one null slot, δ²S(T,T,n)=δ³S(T,T,N). With n=N, m=4M and δ=4, this gives 16S=64S, so S(T,T,N)=0 and then S(T,T,n)=0 for all n.
9. Three uses of step 3 leave a multiple of I.

Every preparation at which eq. (5) is applied has R>0. Scope: exact probabilities, six rows, separately quadratic H.

**Theorem 1, sharp criterion (reworked).**
- All 25 table entries are correct.
- The five values of R are 9, 6, 6, 6 and 3.
- The determinant is −1/256, matching the code.
- Rescaling amplitudes by a^{1/4} and b^{1/4} turns unit areas into a and b and multiplies H by a³ and b³. All five readings must then vanish, so H=0.

Scope: first contact only.

**Matching construction.** The step probability is Σa_ij/(2R)=X·Y/R. Successive steps use disjoint groups and preserve R. All six permutation assignments are correct.

**The d² counterexample.** det G(T,k,u,v)=−d². The term d² vanishes on all five trial triples.

**Theorem 2 (reworked).**
- det G=I+2W−A−C−D, so ℰ=−det G.
- ℰ vanishes on the four repeated triples, and ℰ(N,M,J)=−1/4.
- The kernel of the four conditions is spanned by (−1,1,1,1,−2) in the order (I,A,C,D,W). Hence b=−4H(N,M,J).

**Shift version.** At (T,T+N,N): u²=2, k·u=3/2, and k·v=u·v=1/2. The differences are A=1/4, C=1/2 and W=3/8. The solution a=c=d=−i, w=2i is correct. The h₀₀ decomposition is also correct.

**Einstein identification (reworked).**
- From the stated Ricci convention, −2G⁽¹⁾ has exactly the displayed form. Contraction gives A, −2W, C, D and −I term by term.
- B=−T_m:s then gives G⁽¹⁾=T_m/(2b).
- With g₀₀=1+2Φ, the static limit is ∇²Φ=ρ/(4b)=4πG_Nρ. Hence G_N=1/(16πb), attractive for b>0 and ρ>0.

**Semidefiniteness.** det G=((u·v)²−u²v²)(−k_⊥²)≥0, with rank two in k.

**Consistency.** The numbers in the manuscript, the PDF text and the Paper 4 code agree wherever I compared them. All ten Paper 4 search strings in `check_paper.py` occur in `main.tex`.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Process well defined | 0.99 | Direct identities, reworked |
| 2. History invariance and δ³ weight | 0.99 | Short exact argument |
| 3. Five-term upper bound | 0.98 | Every step reworked; agrees with classical invariant theory |
| 4. Readability and injectivity criterion | 0.98 | Both directions reworked; table recomputed |
| 5. Matching ratios | 0.99 | Direct product of step probabilities |
| 6. d² counterexample | 0.99 | One-line determinant identity |
| 7. Four-zero theorem | 0.99 | Explicit linear algebra |
| 8. Shift version | 0.99 | System solved independently |
| 9. Einstein tensor identity | 0.99 | Rederived from the convention |
| 10. Physical identifications | Not scored | Assumed, not asserted as fact; the room contains no evidence for or against |
| 11. G_N formula, given the coupling | 0.98 | Rederived in the static limit |
| 12. Scalar interpretation fails | 0.99 | Orthogonal decomposition |

**Work as a whole: 0.96.** This is the probability that every mathematical statement in the manuscript is correct under its stated assumptions. It says nothing about whether the exchange model describes gravity, nor about novelty.

## 6. What would change my mind

**Downward:**
- A separately quadratic function of the complete six-row data lying outside the five-term span.
- A nonzero separately quadratic H readable from the first six-row table with a noninjective w.
- Evidence that the rule in ref. [1] differs from §2, for example in how marks or unitaries act on the light rows. That could break the invariance argument's relevance to that model.
- A published source already containing the injectivity criterion or the matching construction. This would affect the novelty claim, not correctness.

**Upward:**
- A derivation, from the exchange rule or an independent principle, of any of the four zeros or of the identification of totals with k, u and v.
- A proposed measurement that fixes H independently of the chosen decoder.
- An independent computation confirming that the invariant space has dimension five.

## 7. Not checked

- **Code execution.** I read the Paper 4 parts of the code and compared key values by hand, but ran nothing. `verify_part1.py`, `SHA256SUMS`, the CSV files and the other five manuscripts are not in the room, so the full pipeline cannot be reproduced from it. I would need the complete repository.
- **Papers 5 and 6 code.** Outside the scope of this manuscript; not reviewed.
- **Fidelity to ref. [1].** I could not confirm that §2 reproduces the model in the cited preprint. I would need that text.
- **Citations.** I did not verify bibliographic details, DOIs or links against outside sources, or whether refs. [2], [3], [5] and [6] state exactly what is attributed to them. My comment on four versus five terms rests on the algebra and general knowledge, not on those texts.
- **Novelty.** Not assessable from the room. It would need a literature search.
- **File hashes and typeset layout.** I could not verify the manifest hashes. I saw extracted PDF text, not the typeset pages.
