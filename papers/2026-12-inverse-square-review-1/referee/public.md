# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: N/A (pure theory)

**Established.** The mathematics is correct under its stated hypotheses. I rederived the numbered identities, the four propositions and the theorem by hand and found no sign or normalization error. The main result is conditional. Suppose the assumed local work, Eq. (9), is at equilibrium for every light direction, and the assumed reading, Eq. (13), holds for one metric. Then a static, spherical, weak, pressureless source with the stated boundary conditions gives Φ′ = Ψ′ = κM(r)/(8πr²), for either sign of κ.

**Not established.** The paper does not show that ordered exchanges cause the inverse-square exponent. Nor does it show that they produce the neighbor cost in (9) or the metric reading in (13). The motion of slow massive bodies rests on one more assumption, which is not labelled. The paper itself leaves open the sign, the strength and the tides in empty space.

**Most important problem.** The title credits ordered exchanges with the inverse-square law. The exponent comes from the postulates (9) and (13), which Proposition 3 shows are together equivalent to Einstein's equation up to a scalar term. Ordering is not needed even for the source, because a single turn gives the same signal from its weights alone (Problem 1). I would accept the work as a conditional weak-field theorem that holds for both signs, with the exchange detector as one possible model of the source.

## 2. Claims

Equation numbers follow the order of the 21 labelled equations in `main.tex`: (9) is `work`, (10) `focus`, (13) `reading`, (14) `einstein`, (16) `mass`, (18) `tworays`, (20) `profile`. No formal, machine-checked declarations were supplied, so nothing is marked PROVED.

| # | Claim | Location | Support | Independent assessment |
|---|---|---|---|---|
| 1 | The two orders give equal weights, and the phase signal is J = 2q, with q the squared modulus of z | Sec. 2, Eqs. (1)–(3), Table 1 | ARGUED | Correct at every finite z. The raw phase difference is 2 arctan q, so exact proportionality to q comes from the chosen normalization. |
| 2 | Signal times crossing rate gives Q(K) = α T_ab K^a K^b, with α four times the squared modulus of β | Sec. 3, Prop. 1 | ARGUED from an ASSUMED detector (one β for all matter) and stream model | Correct. |
| 3 | Local equilibrium is equivalent to Δ⊥S = κ T_ab K^a K^b | Sec. 4, Prop. 2 | ARGUED from the ASSUMED work (9) | Correct. The physical content sits in (9), as the paper says. |
| 4 | Second derivatives of S are curvature components of one metric | Sec. 5, Eq. (13) | ASSUMED, and labelled so | Not derived. The rational-function example correctly shows that this is a real restriction. |
| 5 | Equilibrium in all null directions is equivalent to (14) for some Λ(x) | Sec. 5, Prop. 3 | ARGUED, given claim 4 | Correct. The null-direction argument is credited to Jacobson. |
| 6 | f = g = κM(r)/(8πr²) | Sec. 6, Theorem 4 | ARGUED, given claims 3 and 4, linearization and boundary conditions | Correct. |
| 7 | A slow body accelerates at −f | Sec. 6, after Theorem 4 | IDENTIFIED physically, not labelled | Correct if massive bodies follow geodesics of the same metric (Problem 3). |
| 8 | Both signs of σ have regular, decaying solutions for one source | Sec. 7, Prop. 5 | ARGUED by explicit example | Correct with (13) held fixed. |
| 9 | The inverse-square law follows from ordered exchanges | Title | Not supported | In tension with Sec. 8 (Problem 1). |
| 10 | The calculation files test the algebra | Sec. 8 | Code read, not run | Largely fair, with the gaps in item 5. |

**Inputs.**
- The detector form with one gain for all matter, the stream model and the phase readout.
- The work (9), including its mixed term and area weighting, and the reading (13).
- Three spatial dimensions, linearization, the boundary conditions, and geodesic motion of slow bodies.

**Consequences.** Eqs. (5), (10), (14) and (16), the equality of the two gradients, and the two-sign example.

## 3. Problems

I found no fatal flaw (P0).

### Problem 1 (P1). The title credits ordering with a result that does not use it

- **Location:** title; Section 2 after Eq. (3); Section 8.
- **Issue with the source:** Apply one turn to the paper's own starting state. U(z)e = (1, z)/√(1+q), so twice the second weight divided by the first is exactly 2q = J(z). This needs no second turn, no ordering and no phase reference. The paper fixes the arm order by convention, so J only ever enters as +2q. Using the one-turn readout instead leaves (5), (10), (14), (16) and (20) unchanged.
- **Issue with the wording:** "The two weights alone cannot implement it" is true of the two-turn outputs, where q = 2 and q = 1/2 give the same weights. It still suggests that phase is essential to the signal, which it is not.
- **Issue with the exponent:** It follows from (10), (13) and three spatial dimensions (calculation E). For matter at rest, K·P is the same for every ray direction at fixed K⁰. The exterior ratio therefore does not test even the double factor of K·P.
- **Effect:** No proposition changes, but the headline does. Section 8 already says the exponent "has a different origin", so the title and Section 8 disagree.
- **Minimal fix:** Retitle, for example "An Inverse-Square Law from an Assumed Optical Equilibrium". Add the one-turn equivalence to Section 2. Answer the abstract's opening question in the abstract: the ratio comes from the assumed neighbor cost and metric reading in three dimensions.

### Problem 2 (P1). Neighboring rays cannot share the field S

- **Location:** abstract, "differences between neighboring rays"; Section 4, Eq. (9); Section 5, Eq. (13).
- **Issue:** Take the paper's exterior solution, Φ = Ψ = −μ/r with μ = κM/(8π), and parallel rays along z crossing the plane z = 0. At distance ϱ from the center, (13) requires second derivatives of −3μ/ϱ³ along the radius and +3μ/ϱ³ across it. A rotationally symmetric S with S′/ϱ = 3μ/ϱ³ has S″ = −6μ/ϱ³, so it fails. In general (13) requires

```
∂_i∂_j S = ∂_i∂_j(Φ+Ψ) + δ_ij ∂_z²Ψ      (i, j transverse to z)
```

  The right side is the Hessian of one function on an open patch only if ∂_z²Ψ is constant there. S must therefore be chosen afresh for each central ray. The neighbor values S_j in (9) are not values that the neighboring rays hold for themselves.
- **Effect:** None on Propositions 2, 3 and 5 or Theorem 4, which use only central second derivatives at one event. It does undercut the picture of a cost paid between neighboring rays. The paper calls its argument pointwise but does not say that sharing is impossible.
- **Minimal fix:** State in Section 4 that S is an auxiliary function attached to one event and one ray direction, and reword the abstract. A stronger repair exists for static linear fields. The ray integral of Φ+Ψ is one function on the plane, and its Hessian gives the integrated tide for all parallel rays.

### Problem 3 (P1). The step to falling bodies is an unlabelled assumption

- **Location:** abstract, "the resulting acceleration"; Section 1; the paragraph after Theorem 4; the `[Assumed]` list in `optics.py`.
- **Issue:** Eq. (13) concerns light. The formula a_r = −f also needs slow massive bodies to follow geodesics of the same metric. Suppose they instead follow (1+2χ) times that metric, with χ small and static. Sections 2 to 5 and Theorem 4 still hold, but the acceleration becomes −(f+χ′), which need not drop to a quarter. The abstract's "common metric interpretation" may be meant to cover this, but the labelled assumption does not.
- **Effect:** Theorem 4 concerns f and g and is unaffected. The headline about acceleration depends on one more premise.
- **Minimal fix:** Add an "[Assumed] Test bodies" line to Section 6 and to the code's list.

### Optional improvements

**4. Say that the condition at infinity sets Λ to zero.** Without it, (18) allows f = κM/(8πr²) + Λr/3 and g = κM/(8πr²) − Λr/6, where Λ is the scalar in (14). The condition therefore removes the quantity that Section 5 says is undetermined. The text mentions only a term in f−g, but f itself changes, so the quarter depends on it. In this signature the paper's Λ also has the opposite sign to the usual cosmological constant.

**5. Correct what the code says it tests.**
- `check_paper.py` compares the 21 equations with typed copies in `EXPECTED`. It does not generate them from the SymPy results, although its docstring says "freshly regenerated expressions" and `reproduce.py` prints that 21 equations agree. An error typed into both copies would pass. The mutation tests mostly exercise this string comparison.
- `results()` writes the exterior ratios directly as 1/i² and labels them `[Calculated]`. They are not evaluated from the radial solution.
- No function evaluates (13). The sign linking it to +Ric(K,K), which decides which σ attracts, is therefore untested. Calculation B confirms it by hand.
- The fix is to contract the Riemann tensor of the on-axis metric with the two rays, evaluate the ratio from the exterior solution, and reword the two messages.

**6. Weaken the assumptions in (9).** Charging the full price at each crossing, not only the mixed part, gives Δ⊥S = σQ + σ²S(0) Σ n_p K·P_p. Eq. (13) reads only second derivatives, so one may choose S(0) = 0 and recover (10). The area weighting is also less arbitrary than the text suggests. Q is a signal per area, and in two transverse dimensions the edge costs need no extra power of h.

## 4. What is solid

**A. The source, Eqs. (5) and (6).** The matrices kk† and uu† have rank one, so det(kk† + uu†) = |det[k,u]|². The left side is the squared length of K + K(u), which is 2K·K(u) because both vectors are null. With J = 2|z|², each spinor contributes 4|β|² times its own product with K, and the pair contributes αK·P. For the rate, the number current is nP^a. The number crossing a null sheet of transverse area dA over affine length dλ is nK·P dA dλ, obtained without the paper's Jacobian. Scope: free streams with one β.

**B. Tides directly from the Riemann tensor.** I used the linearized Riemann tensor in the paper's convention, at a point on the first axis, with the paper's A, B, C, D. The values of −R(K,E,K,E) are:

| Ray | First transverse direction | Second transverse direction | Sum |
|---|---|---|---|
| Radial | B+C+D | B+C+D | 2(B+C+D) |
| Tangential | A+C+D (along the radius) | B+2D | A+B+C+3D |

The sums reproduce (18) without using (17). This also checks the sign in (13) and the null-frame contraction for signature (+,−,−,−). A positive value means neighboring rays converge, so κ > 0 is attraction. Outside the source the radial entries vanish and the tangential ones are ∓3μ/r³. The trace is zero while the tide is not, as Section 8 says.

**C. General solution of (18).**

```
f = κM/(8πr²) + C/r² + Λr/3
g = κM/(8πr²) + C/r² − Λr/6
```

Regularity at the center removes C, and the condition at infinity removes Λ. A ray at angle θ to the radius gives cos²θ times the radial equation plus sin²θ times the tangential one, so these two rays cover all directions.

**D. The two-sign example.** The enclosed mass is 8πr³/(1+r)³, so f = κr/(1+r)³ and f′ + 2f/r = 3κ/(1+r)⁴ = κρ/2. The central potential has size α/2, so small α is a weak field. Theorem 4 is linear in κ, so the same reversal holds for any allowed source.

**E. Origin of the exponent.** From the same trace equation in N ≥ 3 spatial dimensions, I get f = (N−2)g and (r^(N−1) f)′ = κ(N−2)/(N−1) · r^(N−1) ρ. The exponent is N−1, whatever supplies the source.

**Strongest counterexample.** This is the one-turn detector of Problem 1. It reproduces everything after Eq. (3) without ordering. The theorems survive it, and the title's attribution does not. I also tried to break Theorem 4 itself. Calculation C shows that its boundary conditions remove exactly the two free constants, so I found no counterexample within its hypotheses.

**Code, by reading only.** The functions `pair`, `sources`, `balance`, `geometry` and `radial` implement the identities they are meant to check. I found no algebra error in them. `balance` tests the difference limit only on polynomials up to degree four, and Taylor's theorem covers the general case.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| 1. Signal and Table 1 | 0.99 | Direct multiplication, general and at z = 1 |
| 2. Proposition 1 | 0.99 | Second route for both factors |
| 3. Proposition 2, as mathematics | 0.99 | Elementary minimization and Taylor expansion |
| 4. Common reading | None given | It is an assumption. The example showing that it restricts S is correct (0.99). |
| 5. Proposition 3 | 0.99 | Short linear algebra, redone |
| 6. Theorem 4 | 0.98 | Ricci and Riemann routes agree |
| 7. a_r = −f, given geodesic motion in the same metric | 0.98 | Standard slow-motion limit |
| 8. Proposition 5 | 0.99 | Explicit solution verified |
| 9. Ordering is the reason for the exponent | 0.03 | Explicit replacement without ordering |
| 10. Files test the algebra as described | 0.90 | Reading only, with the gaps in item 5 |

**Overall assessment.** I define this as the probability that Propositions 1, 2, 3 and 5 and Theorem 4 are all correct under their stated hypotheses. I put it at 0.97. It is not a probability that (9) and (13) describe nature. The paper does not claim to show that, and I give no number for it.

## 6. What would change my mind in either direction

**Toward a stronger verdict**
- A derivation of (9) and (13) from the exchange rules, or of three spatial dimensions and a second-order neighbor rule, so that the exponent becomes an output.
- Any result after Eq. (3) that fails when the ordered readout is replaced by the one-turn weight ratio.
- A formulation with one S shared by neighboring rays, or the ray-integrated version.
- A rule for motion taken from the same work as the source. As an extension of my own, take (9) with one shared S held at zero on a distant circle of radius L. The least work then contains approximately (σ²Q₁Q₂/2π) ln(d/L) for two crossing regions with total signals Q₁ and Q₂ at separation d. This falls as they approach, for either sign of σ. The sign is free in the paper because (13) ties S to motion separately. This may be a lead on the open problem in Section 8.

**Toward rejection**
- A static spherical pair f, g that meets the hypotheses of Theorem 4 and violates (16).
- A metric for which the sum of −R(K,E,K,E) over the two transverse directions differs from Ric(K,K) in the paper's conventions.
- A revision that presents the title's attribution, the sign or the strength as derived without new input.

## 7. Not checked

- **Execution.** I ran nothing. `reproduce.py` needs a `SHA256SUMS` file that is not among the supplied files. A clean run from the tagged release, with the Python version recorded, would settle whether the checks pass.
- **Typesetting.** The style file `recognitionphysics-paper` was not supplied, so I could not judge the compiled paper. Building it with that file would settle this.
- **File integrity.** I computed no hashes. The hash pinned in `check_paper.py` is the same string as the one printed for `main.tex` in the packet. Recomputing the hashes would settle the rest.
- **Public release.** I did not confirm that the repository, tag or DOIs match these files. Comparing them directly would settle it.
- **Citations.** I did not check Eq. (51) of the kinetic-theory reference, the two cited preprints by the author, or the descriptions of the other sources. The paper restates the definitions it uses, so its proofs do not depend on them. Reading the sources would settle it.
- **Beyond the stated regime.** Second-order fields, pressure, binding stresses and time dependence are not treated in the paper, and I did not examine them. Each needs a separate calculation.
- **Physical truth of (9) and (13).** Nothing supplied tests these postulates. A derivation from the exchange rules, or a prediction that differs from standard weak-field gravity, would be needed.