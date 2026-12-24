<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:24:18.369653+00:00, input_sha256=1f79be60e4062861f2bba0676d7170845055fa0e09f31d76b744cb139ad2f802 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The two theorems are correct. I reworked the five-term classification, the first-table injectivity criterion, the 24-row matching formula, the four-zero selection and the linearized Einstein identity by hand, and found no error in any of them. All are conditional. The paper assumes that a reading exists, that it depends only on three pair totals, that it is quadratic in each, and that those totals are a derivative covector and two polarization factors. It says so.

No gravitational equation is derived from the exchange rule. The four zeros are imposed, and the paper states that the rule leaves them free. The most serious problem is a false sentence in §6.1 about what the fourth test means. It attributes to the fourth zero a property that is exactly the first zero. No theorem depends on that sentence, but it misdescribes one of the four tests in the title and must be corrected.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | All finite marked histories are unchanged under P → Pg with \|det g\| = 1, so any reading satisfies H(k_g,u_g,v_g) = δ³H | PROVED | §3, Eq. (5) | Correct. It needs the stated [Assumed] premise that one function of the data returns H on every preparation with R > 0, and that no external frame is available. That exclusion, together with a rule built from \|[p,q]\|², supplies the Lorentz invariance. |
| 2 | Separately quadratic readings from the six-row complete data are exactly span{I, A, C, D, W} | PROVED | Theorem 1; §§3–4 | Correct and complete. Hypotheses: quadratic in each total; dependence on totals only; six participating rows only. |
| 3 | For any nonzero member of the span, the first table at one fixed instrument suffices iff w is injective on a > 0 | PROVED | Theorem 1; §§4, 4.1 | Correct in both directions for the six-row table without a reference preparation. |
| 4 | A frame-dependent term d² is missed by all five evaluations | PROVED | §4.2 | Correct. |
| 5 | Six three-contact ratios r_π give I, A, C, D, W, W for any type rule | PROVED | §5, Eq. (10) | Correct. It needs a reference preparation with total T in the same column frame. |
| 6 | With the full 24-row table the five-term bound does not hold, so the detector is restricted by stipulation | PROVED (the failure); ASSUMED (the restriction) | §5 | Correct and openly admitted in the text and the abstract. |
| 7 | Four zeros hold iff H = bℰ, with b = −4H(N,M,J), and the five conditions are independent | PROVED | Theorem 2, §6 | Correct. The real b may be zero or negative, as stated. |
| 8 | The fourth zero can be replaced by the shift condition (14) | PROVED | §6.1 | Correct. |
| 9 | The fourth zero is "equivalently" the absence of a ∂₀²h₀₀ term in G⁽¹⁾₀₀ | ARGUED (one sentence) | §6.1 | **False as written.** See Problem 1. |
| 10 | ℰ is the reading of −2G⁽¹⁾ for h = uu, s = vv | PROVED by direct contraction; formula (15) is stated, not derived | §7 | Correct. I rederived (15) from the stated Ricci convention. |
| 11 | Pair totals are a derivative covector k and dyad factors u, v; the Hermitian inner product is the spacetime metric | IDENTIFIED | §1.1 (i)–(iii), tagged [Assumed] | Nothing in the room supports it, and §7 says an explanation is missing. A test would need an independent measurement of a metric response in preparations with known contact statistics, including the four zeros. |
| 12 | G⁽¹⁾ = T_m/(2b), G_N = 1/(16πb), with b > 0 attractive | ASSUMED coupling, then algebra | §7, Eq. (16), tagged [Assumed] | The algebra and sign are correct given B = −T_m:s. The value depends on that normalization. |

**Prose compared with proofs.** The abstract and title are broadly faithful. The abstract calls the tensor response "assumed", discloses the detector restriction, says the multiple is "possibly zero or negative", and says "The exchange rule by itself leaves all four readings free." Two passages exceed what is proved:

- **The §6.1 gloss on the fourth zero.** This is Problem 1.
- **The unqualified introduction sentence.** The paper says "one such failure eliminates every nonzero reading of the proposed field from the first probability table." The theorem proves this only for the six-row table. This is Problem 3.

## 3. Problems

**1. P0 — `main.tex`, §6.1: the physical meaning given for the fourth zero is false.**

The text reads: "The fourth zero H(N,T,T)=0 expresses that a purely spatial trace component at rest does not couple to a purely temporal perturbation along N (equivalently G⁽¹⁾₀₀ has no ∂₀²h₀₀ term)."

Take u = v = T in the general five-term form with coefficients (i,a,c,d,w). This is the h₀₀ contribution to the 00 equation:

H(k,T,T) = (i+a)k² + (c+d+w)k₀², with k² = k₀² − |**k**|².

- The coefficient of k₀² is i+a+c+d+w, which is H(T,T,T). "No ∂₀²h₀₀ term" is therefore the **first** zero.
- The fourth reading is H(N,T,T) = (c+d+w)/4, a different condition.
- The equivalence fails in both directions. H = I satisfies the fourth zero but gives k₀² − |**k**|², which contains ∂₀²h₀₀. H = I − C has no ∂₀²h₀₀ term, since it gives −|**k**|², yet H(N,T,T) = −1/4.
- Every form that passes the first three zeros already lacks a ∂₀²h₀₀ term, so this cannot be what the fourth adds.
- The first half of the sentence is also wrong. Both tensor arguments are TT, which is purely temporal. No spatial trace appears.

The sentence could be rescued only by first separating off a □h₀₀ term and then speaking of the remaining ∂₀² coefficient. The text does not say this.

*Severity note:* I tag this P0 because the rubric places false mathematical statements there. It is local, and no theorem uses it.

*Fix:* Replace it with, for example: "In the class (4), the h₀₀ part of the 00 equation is (i+a)k² + (c+d+w)k₀². The first zero removes its ∂₀² term. Given that, the fourth zero removes its spatial second derivatives, so h₀₀ is absent from the 00 equation."

**2. P1 — `verify_part2.py` and `check_paper.py`: the companion checks do not test the central theorem, though a docstring says they do.**

`verify_paper4` is described as "Verify all mathematical claims in Paper 4". It does not do the following:

- **Upper bound.** The reconstruction test uses a form already in the five-term span, so it cannot detect a sixth invariant.
- **Injectivity criterion.** No type distribution w appears in the Paper 4 code. Only the amplitude rescaling is checked.
- **Complete-history invariance.** No marked multi-step history is compared before and after a column transformation.
- **The 24-row caveat.** Neither det G(T,k,u,v) = −d² nor the claim that ℰ + λd² passes the tests is checked.
- **Eq. (15).** It is coded directly, not derived from the Ricci convention. The Bianchi and gauge checks do not fix its overall sign or factor.

In `check_paper.py`, the Paper 4 comparison is against hard-coded strings, not the regenerated tables. The README is more careful and says the code does not replace the proofs.

*Fix:* Correct the docstring. Add an exact calculation of the invariant subspace of Sym²⊗Sym²⊗Sym² (expected dimension five), a marked-history comparison under a determinant-one g, a collision test with an explicit noninjective w, and a derivation of (15) from Christoffel symbols.

**3. P2 — `main.tex`, §1 and abstract: scope of the injectivity obstruction.**

The end of §5 shows that a first-contact table with reference rows recovers every X·Y "even with one contact type". The obstruction is therefore specific to six rows with no reference.

*Fix:* Add "for the six rows alone, without a reference preparation" to the introduction, and similar words to the abstract.

**4. P2 — `main.tex`, §7: calibration conventions.**

- G_N = 1/(16πb) relies on pairing with −T_m:s at unit weight. If s is a metric variation in the usual action sense, the matter term is −½T_m:s, and the same b would give 1/(32πb). The assumption is stated, but its effect on the number is not.
- §1.1 calls k the "derivative covector", with derivatives replaced "without a factor of i". §7 calls it a "spacetime wave covector". For a real plane wave these differ by an overall sign in a quadratic symbol, and that sign is the sign of b.

*Fix:* Add one sentence on each point.

**5. P2 — `main.tex`, §5: wording and tags.**

- "The upper bound of Theorem 1 therefore fails" should read "does not extend to the 24-row table". Theorem 1 is about six-row data and does not fail.
- The restriction to six ratios is called a stipulation but carries no [Assumed] tag, unlike the paper's other premises. The four zeros also have no tag where they enter.

**6. P2 — `main.tex`: references.**

- "Section 4.2" is typed by hand in §5 and should use a label.
- The attribution of uniqueness to [2, 3] has no page or section, and Wald's book is long.
- A classical invariant-theory source would suit the five-term list better than a paper on the Brauer category alone.

## 4. What is solid

**Rework A: the upper bound in Theorem 1.** Every step holds.

- *Weight.* The matrix δ^(−1/4)g has |det|² = 1. Totals scale by δ^(−1/2), and H has total degree six, so H(k_g,u_g,v_g) = δ³H. ✓
- *Null-cone lemma.* If q vanishes at (1,±n), the mixed terms cancel and the spatial part equals −q(T) times the identity. So q(x) = q(T)x². ✓
- *Three null arguments.* N = (½,0,0,½), M = (½,0,0,−½) and J = (1,1,0,0) have all pair products ½, so W(N,M,J) = 1/8. This gives the factor 8. The identity [q,r]p − [p,r]q = −[p,q]r is the Plücker relation with the correct signs. ✓
- *Two null arguments.* With δ = 2n·m, F(n+m,n,m) = δF(T,n,m) = δ³F(T,N,M), so F(T,n,m) = 4(n·m)²F(T,N,M). The slot assignments for A, C and D are right, and no subtraction spoils another. ✓
- *One null argument.* δ²S(T,T,n) = δ³S(T,T,N). Taking n = N, m = 4M gives δ = 4 and 16S = 64S, so S = 0. ✓
- *No null arguments.* S = S(T,T,T)I. ✓
- *Domain.* Every point where (5) is applied has R > 0. ✓

*Independent check.* Under the Lorentz group Sym²V = 1 ⊕ 9. The invariants in its triple product number 1 + 3 + 1 = 5. This matches and needs no parity assumption.

**Rework B: the selection and the Einstein identity.** Every step holds.

- *Table.* I recomputed all 25 entries of the §4.1 table and they are correct. The determinant is −1/256, matching the code.
- *Kernel.* The four zeros give c = d = a, w = −2a, i = −a. This is ℰ with b = a. Since ℰ(N,M,J) = −1/4, b = −4H(N,M,J). ✓
- *Ricci convention.* With R_ab = ∂_cΓ^c_ab − ∂_bΓ^c_ac, I get R⁽¹⁾_ab = ½[k_a(hk)_b + k_b(hk)_a − k²h_ab − k_ak_b tr h] and R⁽¹⁾ = h(k,k) − k² tr h. This reproduces (15) exactly. ✓
- *Contraction.* Contracting with uu and vv gives A − 2W + C + D − I = −det G. ✓
- *Coupling.* b(−2G⁽¹⁾) = −T_m gives G⁽¹⁾ = T_m/(2b). With G⁽¹⁾ = 8πG_N T_m this is G_N = 1/(16πb). The sign is right for signature (+−−−) and this Ricci convention. ✓

**Other results checked by hand:**

- **Process definition (§2).** The area identity, R = det(P†P), normalization of the table, preservation of R, and D₊†D₊ + D₋†D₋ = 2I with mark probabilities summing to one.
- **Injectivity criterion (§4).** If w(a) = w(b), scaling amplitudes by a^(1/4) and b^(1/4) gives identical first tables but readings a³H and b³H. Independence then forces H = 0. The converse follows from (9), including the case X = Y. Scope: the six-row first table, optionally with the first mark and resulting Z.
- **Matching formula (§5).** Each ordered group contact has probability X·Y/R. Later endpoints are untouched, and R cancels. All six permutation labels are correct.
- **24-row caveat (§5).** det G(T,k,u,v) = −d², and d² vanishes on all five test triples.
- **Shift condition (§6.1).** The differences are 1/4, 1/2 and 3/8, giving 2a + 4c + 3w = 0 and the stated solution. The statements about u → u+k and v → v+k are also correct.
- **Semidefiniteness (§6.2).** The decomposition, sign and rank two are correct.
- **Attribution.** The paper openly credits the five-term list and the uniqueness of the linearized operator as standard, and it limits its novelty claim accordingly.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. History invariance and weight δ³ | 0.99 | Short argument, fully checked |
| 2. Exactly five readings | 0.99 | Proof reworked; confirmed by representation count |
| 3. Injectivity criterion (six rows) | 0.99 | Both directions checked |
| 4. d² missed by the five evaluations | 0.99 | Direct evaluation |
| 5. Matching ratios | 0.99 | Direct calculation |
| 6. Failure of the bound for the full 24-row table | 0.98 | Gram identity checked by hand; not in the code |
| 7. Four zeros select bℰ | 0.99 | Linear algebra reworked |
| 8. Shift replacement | 0.99 | Reworked |
| 9. Stated meaning of the fourth zero | 0.02 | Explicit counterexamples in both directions |
| 10. Identity with −2G⁽¹⁾ | 0.99 | Rederived from the stated convention |
| 11. Pair totals are physically k, u, v | 0.03 | No evidence in the room; the paper offers it only as an assumption |
| 12. G_N = 1/(16πb), given the stated coupling | 0.97 | Algebra and sign checked; depends on the assumed normalization |

**Work as a whole: 0.97.** This is my probability that Theorems 1 and 2, the matching construction and the Einstein identity are all correct as conditional mathematical statements. It excludes the false sentence in §6.1. It is not a probability that the exchange model describes gravity.

## 6. What would change my mind

**Upward, to unqualified acceptance:**

- Correcting the fourth-zero sentence and qualifying the injectivity statement in the introduction.
- Adding checks that test the five-dimensional bound and the history invariance directly.

**Upward, on physical significance:**

- A derivation, from the exchange rule or an independently motivated principle, of why pair totals act as k, u and v, or why any of the four readings vanish.
- A way to exclude the reference cross-contacts other than by stipulation.

**Downward:**

- A separately quadratic reading from six-row data outside the five-term span. My representation count says there is none.
- A noninjective w whose six-row first table still determines a nonzero H.
- Evidence that the process in [1] differs from §2, for example if later transformations depend on the marks or on an external frame. The theorems would then not apply to that model.
- Any use of this paper as evidence that exchanges imply Einstein's equation. The material does not support that.

## 7. Not checked

- **Code execution.** I ran nothing. I read the Paper 4 parts of `verify_part2.py`, `check_paper.py` and `test_lock.py`, and compared their hard-coded values with the manuscript. The full suite cannot be run from this room, because `verify_part1.py`, the other five manuscripts and `SHA256SUMS` are absent.
- **Papers 5 and 6.** I did not referee that code or those manuscripts, which are outside this submission.
- **The source model.** I could not check that §2 represents reference [1] faithfully. I would need that preprint.
- **Citations.** I could not verify bibliographic details, DOIs or the content attributed to references from the room. I would need the cited works.
- **File hashes and repository.** I could not verify the manifest hashes, the linked repository or the referee reports mentioned in the README.
- **Typeset layout.** I saw only extracted PDF text, so I cannot judge page layout. I would need the PDF.
- **Physical premises.** Nothing supplied allows an empirical test of the identifications in §1.1 or the coupling in §7.
