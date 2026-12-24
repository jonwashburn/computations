<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:07:53.269535+00:00, input_sha256=7a089234639698933d756664aafb010fcaa01d06264b1f1d086ec20e496f42a0 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

I reworked both theorems line by line and found no sign, factor or logical error. The paper establishes that a separately quadratic reading of the six-row exchange data lies in a five-dimensional space. It also proves a sharp injectivity criterion for the first probability table, and shows that four linear conditions single out the linearized Einstein symbol up to a real multiple.

It does not establish that exchanges produce gravity. The tensor form, the two-derivative order, the link between row totals and field arguments, the four zeros and the coupling to matter are all inputs. The text mostly says so.

The most important problem is in §5. The 24-row preparation contains reference rows with total T, and these supply exactly the "outside clock" that §4 warns about. The five-term result therefore survives there only because the detector is restricted by stipulation to six ratios, and the paper does not say this plainly. The remaining problems concern attribution, clarity and presentation. None is stop-ship.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The process is well defined: probabilities sum to one, R is conserved, and mark probabilities are valid. | PROVED | §2, eqs. (area), (table) | Correct. The rule itself is a model input taken from the author's cited preprint. |
| 2 | Every separately quadratic H readable from the complete six-row data lies in span{I, A, C, D, W}. | PROVED | §3 (Theorem 1, upper bound) | Complete. Hypotheses: H is quadratic in each argument; one function of the data returns H on all preparations with R>0; H depends only on totals; no external frame. The second and third carry real weight and are marked [Assumed]. |
| 3 | All five terms are obtainable from the complete data. | PROVED | §4, eq. (fourpairs) | Correct. The instrument w=(1,a)/(1+a) is among those allowed. |
| 4 | For any nonzero member of the span, the first table at one fixed instrument suffices if and only if w is injective on a>0. | PROVED | §4 and five-row table | Correct in both directions. It covers the first step only, as the text states. |
| 5 | Three-step matching probabilities, divided by a reference, give I, A, C, D, W, W for any type rule. | PROVED | §5, eq. (matchings) | Correct. It needs 24 rows and a reference with T²=1. See Problem 1. |
| 6 | The four zeros hold if and only if H=bℰ, with b=−4H(N,M,J), and the conditions are independent. | PROVED | §6, Theorem 2 | Correct for the two stated data classes. b=0 and b<0 are included. |
| 7 | The first three zeros plus the shift condition also suffice. They follow from invariance under u→u+k and v→v+k. | PROVED | §6.1 | Correct. |
| 8 | ℰ is the symbol of −2G⁽¹⁾. | PROVED | §7 | Correct in the stated conventions. |
| 9 | A single determinant, or a positive average of them, cannot serve as a scalar Lorentzian wave operator in k. | PROVED (brief) | §6.2 | Correct. |
| 10 | Row totals k, u, v act as the wave covector and the field and receiver factors of a tensor equation. | ASSUMED / IDENTIFIED | §1.1, §2.2 | Admitted in compressed form. No supporting argument and no observation is offered. See Problem 2. |
| 11 | G_N=1/(16πb), and positive b gives attraction. | IDENTIFIED (algebra correct) | §7 | The physical premises are marked [Assumed]. An independent measurement of field work would test it, and the paper says this is missing. |
| 12 | The exchange rule by itself leaves all four readings free. | PROVED | §§4, 6 | Follows from the rank-5 evaluation table. |

**Prose against proof.** The abstract says "We derive the five possible terms of a second-order tensor response from a probability law of exchanges." What is derived is the list of Lorentz-invariant terms. The "second-order tensor" form is assumed. The abstract's third sentence discloses the quadratic assumption, so I do not count this as a misleading overclaim.

## 3. Problems

**Problem 1 (P1): the reference rows in §5 are themselves an outside clock, and this is not stated.**
*Location:* main.tex, §5 (`\label{match}`), Theorem 2, abstract.

- The 24-row preparation includes groups with total T=(1,0,0,0) in the same column frame as k, u, v. A first contact between a k-group and a T-group has probability k·T/R. Dividing by the reference 1/R gives k·T, and likewise u·T and v·T.
- Together with the products of k, u, v, these determine the Gram determinant of (T,k,u,v), which equals −d². Here d is the triple product of §4.2.
- So the full 24-row table makes ℰ+λd² readable for every λ. By the paper's own §4.2, d² vanishes in all five calibration trials. This family passes all four tests with the same b and is not the Einstein symbol when λ≠0.
- Theorem 2 remains true because it restricts the second case to "the six ratios". The text says only that "A clock or extra row available in other ways could yield further quantities." The phrase "in other ways" suggests the paper's own reference is harmless, and it is not.
- The abstract says the five terms are built "by matching groups of rows in three successive contacts" and mentions neither the reference groups nor the extra rows.

*Fix:* State in §5 that the full 24-row table contains k·T, u·T and v·T, that Theorem 1's upper bound fails for it, and that restricting to the six ratios is an extra stipulation. Give ℰ+λd² as the example. Mention the reference in the abstract.

**Problem 2 (P1): the central identification is not unpacked and is missing from the closing list of open steps.**
*Location:* §1.1, §2, final paragraph of §7.

- The argument needs three identifications: the Minkowski form on 2×2 Hermitian matrices with the spacetime background η; the additive total of one pair of rows with a derivative covector k; and the other two totals with the factors of h=uu and s=vv.
- These sit inside the notation and inside "One function of these data returns H(k,u,v)."
- The closing paragraph lists what a physical explanation must supply: insensitivity to splitting, differential order, the four zeros, and calibration. It omits why a row total should be a wave covector or a polarization factor at all. For a gravitational reading this is the largest assumption.

*Fix:* State the three identifications as separate [Assumed] items and add them to the closing list.

**Problem 3 (P1): standard results are not clearly labelled as standard.**
*Location:* §6.1, §7, bibliography.

- It is textbook material that two-derivative Lorentz-invariant operators on a symmetric tensor form this short list. It is also textbook that gauge invariance together with conservation fixes the linearized Einstein operator up to scale. The displayed form of G⁽¹⁾ is textbook too.
- The paper cites two modern spin-two papers for context but never says that the endpoint of Theorem 2 is a known uniqueness result. A reader could take the selection itself as new.
- The new parts appear to be the injectivity criterion, the finite evaluation tests and the matching construction.

*Fix:* Add one sentence stating what is standard, with an original or textbook reference for Fierz–Pauli and linearized gravity.

**Problem 4 (P2): the stated reason for avoiding classical invariant theory is weak.**
*Location:* §3, paragraph citing \cite{brauer}.

- The text says a direct argument is needed because rank-one preparations are undefined and only attainable preparations are tested. Neither is an obstacle.
- H is a polynomial, and invariance on the open set of timelike triples extends to all triples. The first fundamental theorem then gives the five products immediately.

*Fix:* Say the direct proof is given to be self-contained.

**Problem 5 (P2): the fourth zero has no stated motive.**
*Location:* Theorem 2 and §6.1.

- The first three zeros follow directly from the two shift identities starting at a zero argument. H(N,T,T)=0 receives no comparable explanation, only a replacement condition.
- One available reading is that G₀₀ does not depend on h₀₀.

*Fix:* Add a sentence on its meaning.

**Problem 6 (P2): "up to scale" hides b=0 and b<0 in the abstract.**
The zero operator passes all four tests, and so does the repulsive sign. The body handles both.
*Fix:* Write "up to a real multiple, possibly zero or negative".

**Problem 7 (P2): notation collisions.**
Several symbols carry more than one meaning:
- A: the function A and the matrices A_ℓ.
- D: the function D and the matrices D_±.
- R: the total area and the Ricci tensor R_ab.
- w: the type law and the coefficient of W.
- b: a second area value and the scale of ℰ.
- a: an area, a coefficient and a tensor index.
- P: the amplitude matrix and the probabilities.

*Fix:* Rename at least A_ℓ, D_±, the coefficient w and the area value b.

**Problem 8 (P2): provenance and presentation.**
- The exchange rule in §2 is a model input but carries no tag, while other premises are marked [Assumed].
- The closing link advertises "independent referee reports". Nothing supplied supports the word "independent". I suggest dropping it or saying who wrote them.
- Theorem 1 has no proof environment. Its proof runs across §§3–4.
- "Live pair" is undefined, and H is only implicitly real-valued.
- Many hard `\newpage` commands force page breaks.
- The Álvarez et al. entry has no page number.

I found no broken internal references.

## 4. What is solid

**Calculation 1: upper bound of Theorem 1. Every step holds.**
- For X=L(p)+L(q), the determinant gives X²=2L(p)·L(q)=|[p,q]|². The factor of 2 in eq. (area) is right.
- Under P→Pg, products scale by δ=|det g|². The matrix δ^(−1/4)g has unit |det|². It rescales each total by δ^(−1/2), so total degree 6 gives H(k_g,u_g,v_g)=δ³H.
- Row updates act on the left and commute with g. Mark probabilities depend only on Z and the writing matrices. All finite histories therefore agree at δ=1.
- The cone lemma q(x)=q(T)x² is correct.
- N=(½,0,0,½), M=(½,0,0,−½), J=(1,1,0,0). All pair products are ½, so W(N,M,J)=1/8 and the coefficient 8 is right.
- The identity [q,r]p−[p,r]q=−[p,q]r is correct, so F vanishes on all null triples. The coincident case follows by continuity of a polynomial.
- With two null arguments, δF(T,n,m)=δ³F(T,N,M) and δ=2n·m. This gives the coefficient 4F(T,N,M). The assignments to A, C and D are right, and no subtraction disturbs another.
- With one null argument, S(T,T,n)=δS(T,T,N). Taking g=diag(1,2) gives δ=4, so S(T,T,N)=0 and then S(T,T,n)=0 for every n.
- The remainder is S(T,T,T)I.

*Scope:* real separately quadratic forms, six labelled rows, no external frame. The conclusion holds on all vectors, including spacelike ones.

**Calculation 2: injectivity criterion.**
- All 25 entries of the five-row table are correct and the table has rank 5.
- Every area in the five experiments is 0 or 1, and R>0 in each. Rescaling amplitudes by a^(1/4) multiplies areas by a and H by a³.
- If w(a)=w(b), the two first tables coincide, so a³H=b³H and all five readings vanish.

*Scope:* first contact only. For non-injective w with longer histories, the paper makes no claim.

**Calculation 3: matching probabilities.**
- Each step contributes (1/2R)·2X_i·X_π(i)=X_i·X_π(i)/R.
- The endpoints are untouched rows and R is conserved, so the product over R³ is exact.
- The permutation table is correct.

*Scope:* any type rule, disjoint groups, with a reference of unit square in the same preparation.

**Calculation 4: Theorem 2 and the shift version.**
- The four zeros give a=c=d, w=−2a, i=−a, which is aℰ.
- ℰ=−det G is correct. At (N,M,J), det G=1/4, so ℰ=−1/4 and b=−4H(N,M,J).
- The shift differences 1/4, 1/2 and 3/8 are correct, as is 2a+4c+3w=0.
- I also checked that invariance in u alone leaves a two-dimensional space, spanned by ℰ and D−I. The second identity really is needed.

**Calculation 5: Einstein tensor and Newton constant.**
- Deriving R_ab from the stated Christoffel convention reproduces every term of the displayed −2G⁽¹⁾. Contraction gives A−2W+C+D−I.
- b(−2G⁽¹⁾)=−T_m gives G⁽¹⁾=T_m/(2b), hence G_N=1/(16πb).
- In the static limit with h₀₀=2Φ and h_ij=2Φδ_ij, I get G₀₀=2∇²Φ. Positive b is therefore attractive.

**Also sound:** the identity D₊†D₊+D₋†D₋=2I; the semidefinite rank-two form of det G in k; and the d² counterexample when an outside clock is supplied.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| Process well defined (1) | 0.99 | Short identities, all checked. |
| Upper bound (2) | 0.98 | Reworked fully; also agrees with classical invariant theory. |
| Five terms obtainable (3) | 0.99 | Explicit inversion. |
| Injectivity criterion (4) | 0.98 | Both directions reworked. |
| Matching ratios (5) | 0.98 | Direct product calculation. |
| Theorem 2 (6) | 0.98 | Linear algebra reworked; true for the stated data classes only. |
| Shift version (7) | 0.98 | Recomputed. |
| ℰ is the symbol of −2G⁽¹⁾ (8) | 0.99 | Rederived from the stated convention. |
| Scalar interpretation fails (9) | 0.98 | Orthogonal decomposition checked. |
| Totals are field arguments (10) | Not assigned | An assumption. The room gives no evidence for or against it. |
| G_N=1/(16πb), given the premises (11) | 0.98 | Algebra and sign checked; the premises themselves are not evaluated. |
| Four readings left free (12) | 0.98 | Rank-5 table. |

**Work as a whole: 0.95.** This is the probability that all the mathematical theorems and identities are correct as stated under their stated hypotheses. It is not a probability that exchange data describe gravity.

## 6. What would change my mind

**Downward:**
- A separately quadratic H outside the five-term span that is constant on preparations with identical complete six-row data.
- A non-injective w for which some nonzero H can still be read from the first table alone.
- An error in the cited exchange rule that changes the column covariance or the conservation of R.
- Evidence that the paper is presented elsewhere as deriving the four zeros, or gravity, from exchanges.

**Upward:**
- An explicit statement in §5 of the clock issue, with the ℰ+λd² example.
- The three identifications in Problem 2 listed as separate assumptions.
- A physical argument, independent of general relativity, for any of the four zeros or for reading a row total as a wave covector.
- An independent determination of b.

## 7. Not checked

- **Companion calculations.** The linked repository was not supplied. I would need its scripts and outputs to compare them with the text.
- **The source of the exchange rule.** I could not check that §2 matches the cited Exchange Physics preprint. I would need that document.
- **Bibliographic details.** Titles, DOIs, the arXiv number and the characterization of the cited papers were not verified. I would need the references.
- **Novelty.** My statements about which results are standard rest on general knowledge, not on the room. A literature search is needed, especially for the injectivity criterion and the matching construction.
- **Compilation and layout.** I read the source only and did not build it. The institute style file was not supplied.
- **Longer histories under a non-injective w.** The paper leaves this open and I did not try to settle it.
