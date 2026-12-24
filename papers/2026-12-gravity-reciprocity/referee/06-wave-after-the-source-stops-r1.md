<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:10:37.748111+00:00, input_sha256=41f27b6418db1eaf44a9569ff853b82ced277dd1bce12f63f1d71bb0f1d563fd -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

Every theorem and proposition in the manuscript is proved from its stated hypotheses. I re-derived all of them by hand and found no sign, factor or logical error, so I raise no P0 defect. The established result concerns one linear, causal channel with one spatial mode. If the response to four growing exponentials has the form a + c/(1+s²), and the work ∫f′y is nonnegative on one pair of drives at every amplitude and delay, then the post-switch signal is a fixed unit-frequency sinusoid.

The paper does not establish wave propagation in space, the oscillation frequency, the scale of c, or that a real apparatus obeys the work law. The body admits all four. The most important problem is that the abstract never says the four calibrated responses must already have the one-oscillator form a + c/(1+s²). That form supplies the frequency, and a reader of the abstract could think the sinusoid comes from the work condition alone. One sentence in the gravity section also calls the result a "moving wave", but the mode treated is a standing one.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The probe g = 2eˣ−15e²ˣ+30e³ˣ−17e⁴ˣ costs zero work, and on common-endpoint drives 2W(A) = c\|Z_A\|² | PROVED | "Why this probe costs zero", Eq. (ker) | Correct. Hypotheses: A[1]=0 and m = a+cF on the rates used. |
| 2 | Theorem 1: c ≥ 0 and y(t) = −(c/10)(3cos t + sin t) for t>0 | PROVED | Theorem `first`; "Determining the future" | Correct. Hypotheses: linearity; causality; time translation; the form (four) at s=1,2,3,4; y continuous for t>0 with a finite right limit; work exactly ∫f′y with no switch payment; nonnegativity for all real r and all t>0. The form (four) supplies the frequency, and the work law supplies the time evolution. |
| 3 | A nonnegative price alone, even at all delays, does not force the rotation (the "frozen" price) | PROVED | "What the sign condition adds" | Correct. The price is well defined on finite sums and disagrees with the causal rule at half a period. |
| 4 | Theorem 2: the same conclusion for order-n drives with an even polynomial instantaneous term, 2D ≤ n | PROVED | "More derivatives at the switch" | Correct. The hypothesis 2D ≤ n is stated just before the theorem, not in it. |
| 5 | Proposition 3: 2D ≤ n is necessary for the no-switch-payment law in this family | PROVED | Proposition `edge` | Correct within the polynomial family. |
| 6 | All pair prices equal (c/2)\|e^{−it}Z_A + rZ_B\|², and one quadratic form realizes them | PROVED | "A common price on actual drives" | Correct. It uses the rate match at every positive s, which is stated. The text realizes the price but does not display a receiver that realizes it (see P1-3). |
| 7 | Theorem 4: a compactly supported later probe p_z gives (c/2)\|e^{−ia}Z_A − z\|²; three runs recover the state | PROVED | "A probe that starts later" | Correct for a ≥ 0 and T>0. Recovery needs c>0 and repeated identical preparations. |
| 8 | A unit real probe of duration T needs peak ≥ 1/T² | PROVED | "The cost of a short reading" | Correct and not sharp (2/T² also follows). The text calls it conservative. |
| 9 | The work law (passivity, complete energy accounting) holds for the apparatus | ASSUMED | "The experiments and the work law" | Admitted explicitly and tagged. |
| 10 | y is the metric shear, ∫f′y is the energy supplied to it, and c = 1/b | IDENTIFIED | Sections 2 and "Which part is gravity?" | The algebra is correct given the assumed linearized equation. A test would compare the shear response at several growth rates with the static force. |
| 11 | b>0, hence positive mass attracts, with the same c | PROVED conditionally on 10 | "Which part is gravity?" | Correct signs and factors. The physical content rests on the assumed field equation. |
| 12 | "The applied stress leaves a moving wave" | ARGUED | "Which part is gravity?" | Not valid as written. The result is y(t)cos z, a standing mode. |

## 3. Problems

**P0.** None found.

**P1-1. The abstract omits the decisive calibration hypothesis.** (`main.tex`, abstract)
- The abstract says: "Calibrate four rising exponential stresses. Form a drive from them that costs zero work. … It is a sinusoid with both coefficients fixed."
- Theorem 1 requires the four responses to satisfy m(s) = a + c/(1+s²) with the natural frequency already equal to one. Generic calibration data need not admit a zero-work probe, and the sinusoid's frequency is the pole placed in F(s).
- "Unknown instantaneous response" also needs care. Given the form (four), the calibration data determine a. What is meant is that a may be arbitrary.
- Fix: state the form in the abstract, and say that the frequency is an input while the work law fixes the continuation in time.

**P1-2. "Moving wave" is not what is shown.** (`main.tex`, "Which part is gravity?")
- The text says "The applied stress leaves a moving wave." The source is f(x)cos z, so the surviving field is −(c/10)(3cos t + sin t)cos z, which is a standing oscillation.
- The final section itself says that "A theory of propagation from one place to another must also specify the spatial modes, their phases and their common clock."
- The abstract's opening question, "how a gravitational wave moves through the empty interval", has the same problem in milder form.
- Fix: write "leaves a freely oscillating standing mode", and adjust the abstract to "evolves".

**P1-3. No explicit receiver is shown to satisfy the hypotheses.** (`main.tex`, "A common price on actual drives")
- The converse shows that a nonnegative quadratic form has the required prices. It does not display a causal reading y whose local work ∫f′y equals that form, which is what makes the premises non-vacuous.
- The gap closes in one line. Take y = −P(∂ₓ)f − c∫_{−∞}^x sin(x−u)f(u)du. It has the right exponential response. For 2D ≤ n its work is (c/2)|∫e^{ix}f dx|².
- Fix: add this example.

**P1-4. Attribution of standard material is thin.** (`main.tex`, Section 2, "Which part is gravity?", and bibliography)
- For a receiver passive on all inputs, the classical theory of positive-real (Nevanlinna–Pick) interpolation says that data with a singular Pick matrix have a unique interpolant. Here the kernel is c(1+rs)F(r)F(s), of rank two for c>0. The manuscript mentions "a connection" but does not say the classical theory already gives uniqueness under full passivity. The paper's distinction is its much smaller test family, and it should say so.
- The reference offered, by its title, treats *boundary* interpolation for *generalized Schur* functions. The problem here has interior points and positive-real functions. The entry also lacks a venue and year.
- The linearized Einstein equation, the static weak-field solution, and the link between positive field energy and attraction are standard and carry no citation.
- Fix: cite a standard positive-real interpolation source and a standard relativity text, and state what is new relative to them.

**P2-1. The abstract understates the frozen-state example.** The abstract says "A nonnegative price at one common endpoint allows the state to remain frozen." The body shows more: a price nonnegative at *every* delay also allows it. The missing ingredient is the local work integral, not merely extra delays.

**P2-2. The gravity assumption is stronger than needed.** Assuming the full linearized equation already implies the free oscillation. The text concedes this ("its vacuum part gives the oscillator equation directly"). Stating the assumption only for the growing-exponential and static sectors would remove the redundancy.

**P2-3. The abstract omits conditions on the later pulses.** State reconstruction also needs a baseline run, c>0, and separate runs with identical preparation.

**P2-4. Hypotheses sit outside theorem statements.** Put 2D ≤ n in Theorem 2, and a ≥ 0, T>0 in Theorem 4.

**P2-5. Notation is overloaded.**
- x is time, while the static metric uses t.
- z is a coordinate, a Laplace variable and a target state.
- r is an amplitude, a rate and a radius.
- L is a train and a function.
- R is R_s and R(u).
- D is a degree, a derivative and an energy.
- C is a drive and the mixed coefficient C(t).
- T is a duration and the stress tensor.
- The rates r_k in W(A,B) are never introduced, and "the earlier integral" should read "the integral up to the common cut".

**P2-6. Undefined or uncheckable wording.** "Exchange Physics" and "the exchange mechanism" are used without definition, and no proof needs them. The provenance tags are not defined. "Positive mass attracts in this experiment" describes an inference, not an experiment. The closing link advertises "independent referee reports", which a reader cannot assess from the paper.

**P2-7. Source tidiness.** Several macros are defined but unused (`\Ric`, `\tr`, `\diag`, `\cH`), and page breaks are forced throughout. I found no broken internal references.

## 4. What is solid

I reworked the following by hand. I ran no code.

**Kernel identity and prices.**
- rF(s)+sF(r) = [(r+s)+(r³+s³)]F(r)F(s) = (r+s)(1+r²+s²−rs)F(r)F(s). The left side of (ker) is therefore −(1+r²+s²−rs)F(r)F(s), and the right side expands to the same expression.
- With A[1]=0 this gives 2W(A) = c(A[F]²+A[sF]²). The factor of two holds.
- For f: A[F] = 1/2−1/5 = 3/10 and A[sF] = 1/2−2/5 = 1/10. So Z_A = (3+i)/10 and W = c/20.
- For g: B[1] = 2−15+30−17 = 0; B[F] = 1−3+3−1 = 0; B[sF] = 1−6+9−4 = 0; B[s] = 2−30+90−68 = −6. All match the text.

**Theorem 1, full proof.**
- *Mixed work.* The two past cross terms combine to e^{−st}H_s. The interval (0,t) contributes ∫₀ᵗ s e^{s(x−t)}y dx. Hence R_s′+sR_s = sy and R_s(0)=H_s.
- *Zero mixed term.* Since W(g_t)=0, nonnegativity for all real r forces B[R_s(t)]=0.
- *Candidate.* X′=Y and Y′=−X. So R*_s′+sR*_s = Y(1+s²)F(s) − Y − sX = −sX, and R*_s(0)=H_s.
- *Uniqueness.* E_s′ = s(δ−E_s), B[E]=0 and B[s]=−6 give δ = B[sE]/B[s]. The result is a homogeneous constant-coefficient system with E(0⁺)=0, so E=0 and δ=0.
- *Result.* Re[e^{−it}(3+i)] = 3cos t + sin t. The values −c/10 at a quarter period and 3c/10 at half a period are correct.
- *Independent check.* The retarded solution of y″+y = −cf for this f gives the same formula.

Every sign, factor and step holds.

**Theorem 2.** The residue construction gives B[s^k]=0 for k<n, B[s^n]=(−1)ⁿ and Z_B=0. For rates 1,2,3,4 the residues are 1/3, −5/2, 5, −17/6, which are the coefficients of g divided by six. The recursion H_s(r²Q)=s²H_s(Q)+s²A[Q]−sA[rQ] is correct and uses moments only up to order 2D−1. The successive vanishing of M₁,…,M_{n−1} is valid and never differentiates y.

**Proposition 3.** The drive A[v]=B[sv] has order 2D−1 and Z_A=0. Then R_s(0) = −s p_D b, and the limit −p_D b² ≠ 0 contradicts B[s^{2D−1}R_s]=0. The proof is correct. The example −p₁f′(0⁻)²/2 is also correct.

**Common price.** i/(s+i) = (1+is)F(s), so Z(A_t)=e^{it}Z_A. The mixed term is X Re Z_B + Y Im Z_B, matching the boxed formula.

**Theorem 4.**
- Z_{L′} = −iZ_L with Z_L≠0, so every z is reachable.
- Each term of (L+R)^{2n+3} has at least n+2 factors of one kind, so the split Q=U+V works.
- B has order n at both ends, with coordinates z at 0 and 0 at T. This gives Z(p_z) = −e^{ia}z and Eq. (subtract).
- The three-run reconstruction formula and the bound |Re z| ≤ T² sup|p| are correct.

**Gravity algebra, conditional on the assumed equation.**
- In signature (+−−−) with the stated Ricci convention, −2G⁽¹⁾ on the transverse trace-free mode is (s²+1) times the shear, so c=1/b.
- The matter power fẏ has the right sign and factor.
- The static equations give a_r = −cM/(16πr²). This is Newton's law when c = 16πG.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Zero-cost probe and price formula | 0.99 | Direct arithmetic, all checked |
| 2. Theorem 1 | 0.98 | Complete proof, reworked, and matches an explicit model |
| 3. Frozen price shows the sign alone is insufficient | 0.96 | Simple explicit counterexample |
| 4. Theorem 2 | 0.97 | Each algebraic step checked |
| 5. Proposition 3 | 0.96 | Contradiction argument checked, including orders and moments |
| 6. Common price | 0.97 | Follows from Theorem 2 and a one-line integral |
| 7. Theorem 4 | 0.97 | Construction verified at both endpoints |
| 8. Short-pulse bound | 0.99 | Elementary estimate |
| 9. The work law holds for a real complete apparatus | Not scored | A premise; the text gives no evidence and claims none |
| 10. Identification c = 1/b within linearized gravity | 0.95 | Signs and factors checked; relies on the assumed equation |
| 11. b>0 and attraction, conditional on 10 | 0.95 | Same |
| 12. "Leaves a moving wave" | 0.05 | The mode shown is a standing one |

**Work as a whole: 0.95.** Here this means the probability that all numbered theorems and the proposition are correct as conditional mathematical statements about a single linear mode. It does not cover the physical premise, novelty, or any claim about spatial propagation.

## 6. What would change my mind

**Toward a stronger verdict:**
- An abstract that states the form a + c/(1+s²) and the supplied frequency, with the "moving wave" sentence corrected. That would justify a plain ACCEPT.
- An explicit receiver satisfying all the hypotheses, added to the text.
- A quantitative version with finite errors in the calibration and work values. The unknown signal enters through a first-kind integral equation, so small work errors do not by themselves bound the signal pointwise.
- A treatment of many spatial modes that recovers propagation.

**Toward a weaker verdict:**
- A causal, linear, translation-invariant receiver that meets every hypothesis of Theorem 1 but has a different continuous y.
- An error in the residue construction or in the two-endpoint splitting for some n that my general check missed.
- An earlier publication containing the same finite-family uniqueness result without acknowledgment here.

## 7. Not checked

- **Companion calculations.** The linked repository was not supplied, so I could not check any script, test or stated reproducibility. I would need the code and its output.
- **References.** I could not open any cited work. The relevance concern about the interpolation reference rests on its title and on the manuscript's description. I would need the papers, and the missing publication details for that entry.
- **The Exchange Physics preprint.** I could not verify what it says or whether the state described here matches its notion of "evidence".
- **Novelty.** I could not search the literature on passive systems, interpolation or inverse Volterra problems.
- **Physical realizability.** I did not assess whether a source with this stress history and a complete energy account can be built. That needs a model of the source, support, controller and losses.
- **Typeset output.** I read the source only, so I did not check layout or compilation.
