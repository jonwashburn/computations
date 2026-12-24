# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial conditional mathematical results about distinguishability, energy storage, phase response, and the resource requirements of particular signal transformations. I found no fatal error in the numbered mathematical theorems. The physical interpretation requires the specified storage architecture, coupling laws, and preparation conditions, none of which has been experimentally established here. The most important problem is that the companion verification material describes a necessary pulse-count bound as the actual minimum, and a stronger elementary estimate proves that interpretation false. There are also demonstrable defects in the numerical simulator, the stray-light limit calculator, and several statements about test coverage.

## 2. Claims

I distinguish mathematical statements about the specified apparatus from claims that an actual physical apparatus satisfies its assumptions. The classifications below concern the support supplied in the room.

| ID | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Separate stores pay local energy increases, receive decreases, and retain their balances without the controller transmitting the earlier order. | ASSUMED | §1.1, §3, Appendix B.3 | Explicitly admitted. Linear energy, adequate storage capacity, aligned phases, and the external schedule are additional premises where used. These premises supply the physical memory mechanism. |
| C2 | The two orders have identical ideal signal maps, different local expenditures, and distinguishable fourth responses. Pooling removes the distinction under the specified state description. | PROVED | §§1–4, Proposition 3, Appendix B | Correct for the stated letters, funded initial histories, dark outer ports, lit inner seed, and appropriate stores. The endpoint equivalence additionally uses the specified gain law. Pooling requires that future responses depend exclusively on the common signals, balance, and next input. |
| C3 | The threshold-width calibration characterizes linear energy, and matched matrix orders obey an extreme-work identity. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires additive component energies from strictly increasing \(h\), \(h(0)=0\), equal lit inner inputs, dark outer inputs, and the width law at every \(x>0,g>1\). Theorem 10 requires complex two-by-two contact matrices, matched full maps, \(|\det P|=1\), linear intensity energy, and unit total input intensity. Both proofs hold. |
| C4 | Remaining right supply completely orders continuation sets, and unlimited binary queries identify precisely the accessible normalized energy increments. | PROVED | Theorems 2 and 11, Appendix C | Requires fixed lit inner signals, dark outer signals, \(g>1\), strictly increasing \(h\) with zero origin, positive supplies, unlimited left deposit capacity as needed, and the same completion convention. Identification further requires equal initial inner intensity, reproducible preparations, and unbounded finite query lengths. No missing continuity assumption emerged. |
| C5 | A canonical phase derivative recovers store work, and the complete derivative field determines the quadratic work form. | PROVED | Theorem 4, Corollary 5, Appendix B | Requires differentiable canonical dynamics on a funded neighborhood, the specified symplectic normalization, zero reference conjugates, radial output scaling, quadratic action debit, fixed outgoing angles on radial variation, and identity first-order angle response. The corollary further requires common invertible linear position maps and the stated linear contacts. The assumptions are strong and explicit. |
| C6 | There are \(4^n\) distinguishable histories with common ideal maps, including identity maps, and complementary histories implement post-return threshold questions. | PROVED | Theorems 6 and 7, §§6–7 | Correct for integer \(n\ge0\), linear energy, gain four in intensity, the unit seed, adequate left capacity, and the prescribed right supplies. The identity construction adds the outer swap. The precision lower bound requires a fixed cost span and a single accessible remaining-supply coordinate. |
| C7 | The added phase meter has an exact worst-case error threshold and an optimal binary digit procedure on the constructed grids. | PROVED | Theorem 8, Corollary 9 | Requires a known descending finite supply list with \(M\ge2\), minimum gap \(d\), reproducibility, arbitrary phase origin, slopes in \([0,T]\), the meter of (20), closed independently variable errors satisfying (21), \(0\le\rho\le1/2\), \(b,e,T\ge0\), and \(v_{M-1}-\rho d>3\). The corollary requires the equally spaced grids with \(M=4^n,\ n\ge1\), and (23). The minimax proof holds. |
| C8 | The optimal stray-light scale for exact identity comparisons is \(M^{-3/2}\), with the stated extension to bounded final gain. | PROVED | Theorem 12, Appendix D | Requires \(M=4^n,\ n\ge6\), the four specified letters, linear energy, supplies \((5,21)\), unit inner intensities, independently uncertain outer intensities, common ideal maps, the ideal outer gain cap \(F\ge1\), prefix funding, and fixed finite tests separating each ordered pair throughout the uncertainty box. The analytical bounds hold. The numerical general-purpose limit calculator has a separate defect. |
| C9 | A fixed positive log contrast is achievable asymptotically exactly when \(u<D\), with \(N_*L(D-u)\to H\). | PROVED | Theorem 13, Lemma 14, Appendices E and F.1 | Requires the returned seed, dark outer ports, the original three letters, ample left capacity, fixed \(H>0\), \(u=4^{-n}\), bounded \(V\ge1\), \(D\downarrow0\), a single predetermined sequence, the full operating ranges including their boundaries, and the monotone \(C^1\) response class in (40). The exponential specialization requires (9). The finite-count interpretation in the companion log is erroneous. |
| C10 | Intermediate brightness, optimal contrast, and outer darkness have the asymptotic limits stated in the last three theorems. | PROVED | Theorems 15–17, Appendices F–I | Requires the smooth response (9), \(D=2\beta,\ u=\beta=4^{-n}\), fixed positive \(H\), bounded \(V\ge1\), and the corresponding test restrictions. Theorem 16 uses rounded intensity, \(\alpha\) in a fixed positive compact interval, fixed \(0<T\le\infty\), and fixed comparison margins. Theorem 17 instead permits independently uncertain outer intensities at test start, left supply five, both local drives, and no intermediate brightness floor. The qualifications concerning margins and equality are important. |
| C11 | The experimentally measured quantities can be identified with the modeled local work and storage mechanism. | IDENTIFIED | §§5, 8, 10–11 | Supported by an internally consistent Hamiltonian realization and proposed controls. Independent measurements of store energy, quadratures, funded gain, cutoff behavior, and pooled/fresh-store controls would test the identification. No experimental evidence is supplied. The conservation claim in §10 goes too far. |
| C12 | The supplied calculations reproduce all designated numerical content and substantiate the stated verification coverage. | ARGUED | Calculations section, `README.md`, `checks.py`, `check_paper.py`, `TESTS.txt` | The principal tables and example values agree on inspection. The unrestricted coverage claim is false. Several tests have descriptions that exceed what their code establishes, and parts of the advertised reproduction package are absent. |

## 3. Problems

### P0 — The reported minimum pulse count is a necessary lower bound, and the distinction changes the answer

**Files:** `checks.py`, function `visible()`; `TESTS.txt`, VISIBLE; `engine.py`, `fewest_pulses()`; compare `main.tex`, Appendix E.2, equation (42).

The test log states

> “the least pulse count is where the direct sum of losses first reaches log 2”

and

> “least pulse count over exp(M/2)/(2e) approaches 1”.

The engine's own description is more accurate.

> “Least N not excluded by the ceiling.”

The manuscript proves the necessary inequality

\[
H\le \sum_{j=0}^{N-1}L\bigl(D-u(1-4^{-j})\bigr).
\]

It never proves finite attainability of that sum. In fact, the reported first flat-response lower bound of 411 cannot be the minimum.

Take the supplied case

\[
D=\frac18,\qquad u=\frac1{16},\qquad H=\log 2.
\]

Let \(\lambda\) be the ideal input intensity of the last right pulse. The final brightness requirement implies \(\lambda\ge u/4\). The ideal cost of that pulse is \(3\lambda\).

At the low boundary, immediately before this pulse, the deficit is at most \(D-3\lambda\). During its first half, the intensity can grow by at most a factor of two, since \(f(t)\le t\log4\). Its actual increase during that half is therefore at most \(\lambda\). Consequently the deficit during the first half is bounded by

\[
D-2\lambda\le D-u/2=\frac3{32}.
\]

During the second half it is bounded by \(D\). Integration gives the stronger last-pulse bound

\[
\ell_{\rm last}\le
\frac{L(3/32)+L(1/8)}2.
\]

For the other pulses retain (42). Direct upper estimates from (9) give

\[
\begin{array}{c|c}
d&\text{Upper bound on }L(d)\\ \hline
1/8&0.091\\
3/32&0.023\\
5/64&0.008\\
17/256&0.0024\\
65/1024&0.0017\\
257/4096&0.00152
\end{array}
\]

For 411 pulses the total log loss is thus at most

\[
\frac{0.091+0.023}{2}
+0.008+0.0024+0.0017+407(0.00152)
=0.68774
<\log2.
\]

This excludes 411 pulses directly. The same estimates exclude up to 414 pulses.

The result does not invalidate Theorem 13, which establishes a leading asymptotic law. It invalidates the companion's interpretation of the finite calculation.

**Fix:** Consistently identify these values as necessary lower bounds, including in the result field names and test descriptions. Give the constructed pulse counts separately as upper bounds. Add a regression test incorporating the stronger final-pulse estimate.

### P0 — The general stray-light limit calculator can certify an incorrect safe intensity

**File:** `engine.py`, `stray_limits()`.

The function promises

> “Below `yes` every pair m <= k still completes.”

Its loop examines only \(m=k\) and \(m=k+1\). There is no general reason for the worst left-store exposure among successful comparisons to occur at \(m=k\).

Here is a counterexample using the manuscript's own identity loops \(X_A,Y_A\). Set \(n=1\) and define the four histories

\[
F_0=X_A^8,\quad F_1=Y_A^3,\quad
F_2=Y_A^4,\quad F_3=Y_A^5.
\]

Their inner costs are \(6,9,12,15\). Thus their complementary comparisons have exactly the desired dark-input rule.

For intensity \(x\) at \(A\), one \(X_A\) changes the left balance by \(3/4-3x\), while one \(Y_A\) changes it by \(3-3x/4\).

Among the successful boundary comparisons examined by the function, the limiting left constraint comes from the first eight \(X_A\) loops in \(F_0F_3\):

\[
5+8(3/4-3x)=11-24x\ge0.
\]

The reported successful threshold is therefore \(11/24\).

But \(m=0,k=3\) is also a required successful comparison. It runs \(F_0F_0\), whose final ideal left balance is

\[
5+16(3/4-3x)=17-48x.
\]

At \(x=2/5<11/24\), this is negative. The comparison fails.

This is a counterexample to the documented function contract. It does not refute the independent analytical construction in Appendix D.

**Fix:** Examine all required pairs, or restrict the function to specific families and prove the reduction to adjacent comparisons for each family. Include this counterexample in the solver tests. Recalculate the published ancillary stray-light limits using exhaustive comparisons or an independently justified optimization.

### P0 — The numerical pulse solver can cross the supposedly impenetrable energy cutoff

**Files:** `engine.py`, `pulse()`; `test_engine.py`, `balances_never_pass_the_cutoff()`.

The mathematical ODE has an invariant lower boundary at \(v=-1/2\). Fixed-step classical Runge–Kutta integration does not automatically preserve that boundary.

A particularly simple admissible input is

```python
pulse(1.0, 1024.0)
```

with the default 64 steps and the stated smooth response.

On the first step, of duration \(1/64\),

\[
k_1=K,\quad k_2=0,\quad k_3=K,\quad k_4=0.
\]

The intermediate evaluations giving zero are already beyond the cutoff. The resulting first-step gain is

\[
f=\frac{K}{128}.
\]

The computed balance becomes

\[
v_{\rm out}=1-1024\bigl(e^{K/128}-1\bigr)
<1-8K<-10.
\]

All subsequent derivative evaluations vanish. The simulation leaves even the actual store energy \(v+2\) negative.

The supplied cutoff test uses much smaller incident intensities and 2048 integration steps. Its success cannot establish the advertised invariant for the default solver.

**Fix:** Use a numerical integration method that respects or rigorously brackets the cutoff, with adaptive resolution and explicit error control. Add tests spanning large incident intensities, near-cutoff starting balances, and default solver settings. Keep the mathematical uniqueness argument separate from numerical guarantees.

### P0 — The physical threshold claim exceeds what energy conservation establishes

**File:** `main.tex`, §10, with the same wording in `pdf_text`.

The manuscript says

> “Energy conservation fixes the thresholds in any apparatus that meets the calibration.”

The actual endpoint proof in Proposition 3 uses

> “Conversely \(f(1)=K\) forces \(\dot f=K\) throughout by continuity and the upper bound.”

It additionally uses the response law's strict reduction at every positive deficit. Energy conservation alone supplies neither this dynamical condition nor the sufficiency of a funded balance for full gain.

For example, replacing the loss function by

\[
\widetilde L(d)=K S(4d-1)
\]

preserves the nominal gain, the half-unit terminal cutoff, and the exact energy accounting. It has a full-drive region extending to deficit \(1/4\). Relative to an independently specified reference zero, its full-gain thresholds differ from those of (9).

If “usable zero” is calibrated operationally as the exact boundary of full drive, that additional property is already included in the calibration. It should then be acknowledged as a response premise.

Similarly, a fourth-output difference alone cannot uniquely locate the memory in the proposed store. Section 11 correctly admits that depletion by itself leaves the mechanism undetermined.

**Fix:** State that the predictions follow from local energy accounting *and* the independently verified full-gain criterion, with the specified state variables and coupling restrictions. Give the control experiments their appropriate role in discriminating among mechanisms.

### P0 — The test log claims correctness at endpoints where the code verifies failures

**Files:** `checks.py`, `histories()`; `TESTS.txt`, HISTORIES; compare Theorem 6.

The log reports, for several depths,

> “all ... comparisons complete exactly when m <= k, also at both ends of the supply margin”.

Theorem 6 correctly uses the open interval

\[
|R-21|<\frac9{2M}.
\]

The exhaustive numerical trials use points \(10^{-6}\) inside its endpoints. The separate `edge` calculation verifies ambiguity at the actual endpoints.

For example, with \(n=1\), the upper endpoint is \(R=21+9/8\). The comparison \(m=1,k=0\) costs exactly that amount and succeeds under ordinary completion, despite \(m>k\). At the lower endpoint, \(m=k=0\) fails under strict completion.

The mathematics and the actual edge-check logic agree. The published description reverses the significance of those endpoint checks.

**Fix:** Report successful comparisons immediately inside the open interval and convention-dependent failures at the exact endpoints.

### P1 — Floating-point underflow defeats the long-test implementation in its advertised asymptotic regime

**File:** `engine.py`, `smooth_step()`, `fewest_pulses()`, `long_test()`.

The implementation explicitly returns zero when its exponential argument exceeds 700. Mathematically, (9) is strictly positive at every positive deficit.

For \(M=4096\), the estimated loss at \(d=1/M\) becomes exactly zero in the code. `fewest_pulses()` can return `None`, and `long_test()` attempts a division by zero.

The intensity construction also squares an already extremely small value. At \(M=1024\), \(L(1/M)^2\) underflows in ordinary binary floating-point arithmetic. The loop can reduce \(y\) to zero, after which multiplying it repeatedly by four cannot reach a positive final intensity.

The supplied flat-response simulation stops at \(M=16\). The larger entries in `pulse_counts` are evaluations of a bound.

**Fix:** Represent small intensities and losses logarithmically or with suitable arbitrary precision. Explicitly reject unsupported parameter ranges before entering the loops. Explain numerical feasibility limits in the README.

### P1 — Several verification claims exceed actual test coverage

**Files:** `checks.py`, `check_paper.py`, `TESTS.txt`, `README.md`, `main.tex` Calculations section.

Specific examples follow.

- For \(n=4,5\), `histories()` reports testing all 65,536 and 1,048,576 pairs. Its generator examines only the diagonal and its immediate neighbors, amounting to 766 and 3,070 distinct pairs respectively. Monotonicity of the formula supports the larger assertion analytically.
- `metering()` describes 300 random lists as identified, although it skips trials having negligible computed margin and records no number of surviving cases.
- The checks attributed to Theorem 17 use `quadratic(1.0)` in `visible()`. The theorem specifies the smooth response (9). These are useful auxiliary tests of the construction, with different hypotheses.
- The Appendix I.5 numerical recursion sets \(\beta=2\times10^{-4}\) and \(l=10^{-4}\). These do not satisfy \(l=L(\beta)\). The code tests a rescaled surrogate recurrence and does not directly simulate that stated physical response at that \(\beta\).
- The Calculations section promises reproduction of “every number, table and plotted point labeled [Calculated].” The Figure 4 sampled TikZ curves and Figure 5 schematic coordinates are not comprehensively reconstructed and compared by the supplied checker.
- `check_paper.py` says a changed digit or reversed inequality in the paper makes it fail. Numerous expressions are outside its selected substring tests. One could change the Figure 4 plotted sine coefficient without triggering the corresponding numerical checks.

These limitations matter because the advertised scope of verification is itself a claim of the submission.

**Fix:** Print actual trial and comparison counts, distinguish analytical consequences from numerical enumeration, document surrogate responses, and generate or validate the complete plotted datasets. Narrow the checker description to its actual coverage.

### P1 — The supplied reproduction package is incomplete

**Files:** `README.md`, `MANIFEST.txt`, `test_engine.py`.

The documented entry point is

```text
python3 reproduce.py --from-scratch fresh
```

There is no supplied `reproduce.py`. The advertised `model/fixtures.py` and `model/fixtures.json` are also absent. Their absence is particularly consequential because two solver tests explicitly depend on the runner.

The supplied `TESTS.txt` records the 113 calculation checks. It does not contain execution results for the separate solver and mutation suites. I counted 29 model mutations and 29 manuscript mutations in `test_mutations.py`, consistent with the advertised total of 58.

**Fix:** Supply the missing runner, fixture files, required package structure, and separate clean-run, solver-test, and mutation-test logs.

### P1 — Some engine interfaces silently implement the wrong operation or accept an inadmissible initial state

**File:** `engine.py`.

- `quadratures()` treats every letter other than `p` and `q` as the inner swap. In particular, `s` should leave the inner quadratures unchanged. For the word `qs`, this changes which port carries the conjugate response.
- `ideal_map()` and `exposures()` silently interpret unrecognized letters as `s`.
- `drive()` interprets any letter other than `p` and `r` as `q`, despite its stated three-letter domain.
- `run()` checks balances after the first letter and omits the initial strict-positivity check. For example, an initial zero left balance followed by a depositing `p` can be accepted under strict completion. Section 3 explicitly requires positive initial balances.
- `exposures()` accepts a `right0` argument that it never uses.

These defects do not change the opening examples with valid inputs.

**Fix:** Validate the alphabet and initial balance domain explicitly, implement `s` correctly in the quadrature model, and remove or implement unused parameters.

### P1 — The abstract needs the actual precision and contrast restrictions

**File:** `main.tex`, abstract; compare §§6.3 and 9, Appendix E.1.

The abstract says

> “Asking only whether a request completes demands an initial supply set to within order \(1/M\), and a loss of fixed size in the final signals demands many more pulses”.

The precision proof states its scope more accurately.

> “This is an optimum in the worst case, for this span and this one accessible supply coordinate.”

The pulse theorem requires

> “the final intensity product is at most \(e^{-H}\) times its ideal value.”

This is fixed relative contrast. In the principal construction, the final ideal intensity at the dim port is \(1/M\), so a factor-of-two change there has absolute size \(1/(2M)\).

The abstract leaves readers without the conditions needed to distinguish the precision packing bound, the relative-contrast asymptotic, and a fixed absolute detector requirement.

**Fix:** Specify bounded cost span, worst-case supply uncertainty, the single-coordinate observation model, fixed relative contrast, final intensity floor, and dependence on the chosen drive.

### P1 — Provenance categories do not distinguish evaluated bounds from simulated outcomes

**Files:** `main.tex`, §1 and figure captions; `checks.py`; `TESTS.txt`; `results.json`.

The manuscript defines `[Calculated]` and `[Assumed]`. The calculations uniformly apply `[Calculated]` even when the reported quantity is a necessary bound, a prescribed mathematical parameter, a schematic illustration, or a numerical integration.

There is no `[Model input / derived bound]` category. The distinction becomes material in the pulse-count entries and the tests attributed to Theorem 17.

The supplied materials contain no laboratory measurement. The README states this correctly.

**Fix:** Introduce a separate derived-bound designation, identify simulated trajectories and limiting-formula evaluations, and record the response law used for each simulation.

### P1 — The uniform-error probability needs a preparation qualification

**File:** `main.tex`, §6.3, “Supply uncertainty.”

The probabilities

\[
\frac12\pm\frac9{4M\epsilon}
\]

are correct for unconditional completion of the combined word under the specified uniform supply distribution.

For large enough \(\epsilon\), some sampled preparations cannot complete the first history. The probability conditional on having observed the promised return then uses a truncated distribution and generally differs from the displayed expression.

**Fix:** State that the probabilities concern the combined request, or restrict the uncertainty interval so that all first histories complete throughout it.

### P2 — Mutation detection and numerical labels could be more precise

**Files:** `test_mutations.py`, `checks.py`, `curve.py`.

A model mutation counts as detected whenever the subprocess terminates unsuccessfully. A numerical exception, failed import, or failed mathematical check can all cause that result. The clean baseline helps, but it does not identify the reason for each detection.

The statement that rational quantities are evaluated using exact fractions “wherever the quantity is rational” is also too broad. Some rational-valued phase results are recovered by floating-point central differences or trigonometric evaluation.

**Fix:** Record the failed assertion or exception for each mutation and describe exact arithmetic by computational component.

### P2 — Source and presentation hygiene

**Files:** `main.tex`, `pdf_text`, `README.md`.

The manuscript contains explicit organizational branding and a custom optional style named `recognitionphysics-paper.sty`. The README additionally mentions a film and independent referee reports outside the supplied package. These references are extraneous to checking the mathematical results.

I found no Lean references, proof-assistant residue, or explicit AI-generation commentary in the manuscript. All ten bibliography keys have corresponding entries, and I found no visibly unresolved numerical cross-reference in the extracted PDF text.

No list of prohibited brand strings was supplied. I cannot classify the organizational names as forbidden.

**Fix:** Remove irrelevant project references if a self-contained verification release is intended. Supply the style file or demonstrate compilation through the fallback.

## 4. What is solid

### 4.1 Independent calculation of the opening experiment and calibration

Applying the letters in time order gives

\[
\begin{aligned}
prq:\quad
(a,b,c,d)&\mapsto(2a,b/2,c,d)\\
&\mapsto(2a,c,b/2,d)\\
&\mapsto(2a,c,b,d/2),
\end{aligned}
\]

while

\[
\begin{aligned}
qrp:\quad
(a,b,c,d)&\mapsto(a,b,2c,d/2)\\
&\mapsto(a,2c,b,d/2)\\
&\mapsto(2a,c,b,d/2).
\end{aligned}
\]

This establishes equality on the entire ideal amplitude space.

At the seed, the right debit after \(X\) is

\[
4(1/4)-1/4=3/4.
\]

After \(Y\), it is \(4-1=3\). The left deposits are equal to the corresponding right debits. Initial supplies of five therefore give

\[
X:(23/4,17/4),\qquad Y:(8,2).
\]

The next \(q\) costs three units, producing the combined thresholds

\[
T_X=15/4,\qquad T_Y=6.
\]

Ordinary completion includes the lower endpoint of the separation interval and excludes its upper endpoint. Strict completion reverses those endpoint inclusions. The manuscript has both conventions correct.

For general linear energy,

\[
T_Y-T_X=cx(g+g^{-1}-2).
\]

Division by \(2cx\) gives \(J(g)\), with \(J(4)=9/8\).

The converse in Theorem 1 is also valid. Its functional equation gives

\[
\left|\frac{h(t)}t-\frac{h(x)}x\right|
\le \frac{h(x)}t
\]

for every fixed \(x>0\) and \(t>x\). Taking the limit forces \(h(x)/x\) to be independent of \(x\).

**Finding:** Every sign, factor, normalization, and endpoint convention in this calculation holds.

The example paths and balances agree with `engine.py` and `results.json`. The simulated fourth output of \(3.37428\) is consistent with the analytical upper bound \(7/2\).

### 4.2 Independent derivation of the canonical work identity

Let \(A\) denote the variation of the initial store angle \(\theta_i\), and \(B\) the radial input variation.

The initial symplectic pairing vanishes because the variations act on separate coordinates.

At the output, write the two variations in the order \((z,y,\theta,I)\):

\[
A'=(Z_{\theta_i},Y_i,e_i,I_{\theta_i}'),
\qquad
B'=(Z,0,0,-2W).
\]

The signal contribution is

\[
2\bigl(\langle Z_{\theta_i},0\rangle
-\langle Z,Y_i\rangle\bigr)
=-2\langle Z,Y_i\rangle.
\]

The store contribution is

\[
e_i\cdot(-2W)-0\cdot I_{\theta_i}'=-2W_i.
\]

Canonicity implies

\[
0=-2\langle Z,Y_i\rangle-2W_i,
\]

so

\[
W_i=-\langle Z,Y_i\rangle.
\]

The negative sign and both factors of two are correct.

Independently rotating the input into the store frame, stretching, and rotating back yields

\[
B(\theta)=-\frac32\sin\theta\cos\theta,
\qquad B'(0)=-\frac32.
\]

The two orders consequently give the conjugate slopes

\[
X:(0,-3/4),\qquad Y:(-3,0).
\]

Their projections recover the independently calculated right debits.

Appendix B's canonical change of coordinates has the correct compensating sign. The extra term \(-d\theta\wedge d\mathcal E\) cancels the corresponding term from \(d\theta\wedge dJ_{\rm tot}\). The Hamiltonian produces amplitude growth rate \(K/2\), hence intensity growth rate \(K\).

**Finding:** The derivation is complete under the stated differentiability, funding, scaling, and angle-response hypotheses. Canonicity by itself would be insufficient. The manuscript supplies the additional hypotheses explicitly.

### 4.3 Independent derivation of the history grid

The base cost is

\[
C_{\varnothing}=3(3/4)+2(3)=33/4.
\]

At a digit \(j\), the leading four loops cost

\[
3j+\frac34(4-j)=3+\frac94j.
\]

The descent costs zero at the right, the nested history costs \(C_s/4\), and the ascent costs \(3/2\). Hence

\[
C_{js}=\frac92+\frac94j+\frac14 C_s.
\]

Substituting the induction hypothesis with suffix value \(a\) gives

\[
\begin{aligned}
C_{js}
&=\frac92+\frac94j+
\frac14\left(6+\frac9{4^{n-1}}(a+1/4)\right)\\
&=6+\frac9{4^n}\left(j4^{n-1}+a+\frac14\right).
\end{aligned}
\]

The asserted cost grid follows. Complementary digits give

\[
C_m+C_{M-1-k}
=21+\frac9M\left(m-k-\frac12\right).
\]

Thus the closest successful and unsuccessful costs are separated from 21 by exactly \(9/(2M)\).

For \(n=2\),

\[
C_6=609/64,\quad
C_{10}=753/64,\quad
C_9=717/64.
\]

The two combined costs differ from 21 by \(+9/32\) and \(-9/32\), respectively. These values agree with the manuscript, figure, code, and JSON.

The common amplitude map has the indicated outer exponents and one inner swap. Applying \(H_ms\) twice cancels both outer gains and both swaps. The identity costs are \(2C_m\), and their union over depths is dense in the claimed interval.

**Finding:** The recurrence, digit indexing, letter counts, ideal maps, comparison margin, and identity construction all hold.

### 4.4 Continuation ordering and inverse identification

Theorem 2 uses a positive sequence of withdrawal increments whose partial sums telescope:

\[
\sum_{j=0}^{N}\delta_j
=h(x)-h(x/g^{N+1})\le h(x).
\]

Therefore \(\delta_j\to0\), even if \(h\) is discontinuous at zero.

For \(v'<v\), choosing \(\delta_j<v-v'\) and \(a=\lfloor v'/\delta_j\rfloor+1\) gives

\[
v'<a\delta_j\le v'+\delta_j<v.
\]

This separates the continuation sets under both conventions.

The ceiling-count argument in Appendix C has the correct strict inequality. For the final table row,

\[
\left\lceil\frac5{3/256}\right\rceil=427,\quad
\left\lceil\frac{17/4}{3/256}\right\rceil=363,\quad
\left\lceil\frac2{3/256}\right\rceil=171.
\]

All four rows of Table 1 agree with the supplied JSON.

The identification theorem appropriately restricts its conclusion to accessible normalized energy increments. The example \(h(u)=u,g=4\) versus \(h(u)=u^2,g=2\) demonstrates a genuine nonidentifiability of the gain before calibration.

### 4.5 Exact phase-meter threshold

The meter normalization follows from

\[
4\cos^2\theta+\frac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos2\theta.
\]

For nominal supply separation \(d\), the maximum useful phase separation modulo the period is

\[
q_*=\min(Td,\pi/2).
\]

The closest pair can have its phase separation reduced by the supply errors to \((1-2\rho)q_*\), and by the opposite phase errors by another \(2b\). The remaining guaranteed separation is

\[
w=\max(0,(1-2\rho)q_*-2b).
\]

The largest guaranteed energy separation is twice the one-sided margin,

\[
\frac{15}{4}\sin w.
\]

Closed measurement errors permit a common midpoint exactly when \(2e\) is at least this separation.

The upper and lower arguments in Theorem 8 match, including the equality case. Its adversarial common-answer argument remains valid for adaptive real-valued readings. The corollary's dyadic slopes recover successive low-order bits, and the binary decision-tree lower bound is appropriate.

The value \(0.641288\) in `results.json` agrees with the stated evaluation of \((15/8)\cos(7\pi/18)\).

### 4.6 Matched matrices and the determinant residual

In Appendix A, the vanishing determinant of the three-coordinate Hermitian difference form follows from \((w-1)b_0=0\). The sum of its principal two-coordinate minors is

\[
-|b_0|^2|\zeta|^2
-k^2(1-|w|^2)|\zeta|^2
-k^2|w|^2|\zeta|^2
=-(|b_0|^2+k^2)|\zeta|^2.
\]

Writing \(s=1+k\), the Gram determinant identity gives

\[
|b_0|^2+k^2=2\pi(P)s+1-|\det P|^2.
\]

For matched orders, \(s|\zeta|^2=|\gamma|^2\). The result follows with the claimed sign.

The six-preparation polarization formulas also have the correct complex conjugations and imaginary-part signs. Their residual identity covers unmatched matrices subject to the stated preparation and separate debit-reading requirements.

### 4.7 Stray-light theorem

The key refund argument in Appendix D is sound.

The common final map implies

\[
E_j-E_i=C_j-C_i,\qquad U_j-U_i=G_j-G_i.
\]

Setting \(z=(C_j-C_i)/G_j\) equalizes the relevant right balances. The left-balance difference at that same \(z\) becomes

\[
(C_j-C_i)-z(G_j-G_i)=zG_i\ge0.
\]

This provides the contradiction required to establish (36).

The subsequent use of the power-of-four intensity lattice, the invariant \(abcd=1\), and the upper bounds on available energy correctly yields (37). I checked the constants \(600\), \(1600\), and \(201600\), including the use of \(n\ge6\).

The alternating construction doubles \(2x+y\) at each nested level. Its outer expenditure is consequently of order \(2^n\eta=\sqrt M\,\eta\). Comparing this with the \(1/M\) funding margin gives the claimed \(M^{-3/2}\) scale.

The routed-block table and letter counts also agree with direct application of the defined operations.

### 4.8 Asymptotic pulse cost

The backward energy lemma is correct. The last amplification must supply at least \(3u/4\), the preceding amplification at least \(3u/16\), and so on. Their sum is

\[
u(1-4^{-j}).
\]

This establishes the deficit ceiling used in (42).

Since \(L\) is \(C^1\) and vanishes on the nonpositive half-line, \(L'(0)=0\). For sufficiently small \(D\), the argument in Appendix E yields

\[
H\le NL(D-u)+2D.
\]

When \(u\ge D\), the corresponding bound \(H\le2D\) rules out a fixed positive contrast.

For \(d=D-u>0\), putting \(l=L(d)\) gives \(l=o(d)\). The mean value theorem verifies

\[
\frac{L(d-3l)}{l}\to1.
\]

The construction uses \(J\sim H/l\) probe repetitions and only \(O(V+\log(1/l))\) additional right pulses. Its funding allowance, untouched-unit step, and final raising stage account for the required energy.

For the flat response,

\[
L(\beta)
=\frac{\log4}
{1+\exp\!\left(\frac1{2\beta}-\frac1{1-2\beta}\right)}
\sim e(\log4)e^{-M/2}.
\]

Consequently

\[
N_*\sim
\frac{\log2}{e\log4}e^{M/2}
=\frac{e^{M/2}}{2e}.
\]

**Finding:** The exponent and leading constant are correct under the specified fixed-relative-contrast experiment. The finite-count defect identified in Section 3 leaves this asymptotic result intact.

### 4.9 Intermediate brightness, optimal contrast, and darkness

I checked the critical reductions in Appendices F–I.

- The exponential majorant in (49) has the correct factor \(3b/(2a^2)\). The optimal-speed restriction \(b=o(\beta^2L(\beta))\) follows from the stated geometric-sum estimate.
- The marked-signal argument correctly uses the remaining nominal energy to exclude significant active losses on the second signal.
- The finite-walk bound accounts for previously saved energy. The concavity argument gives the claimed ordering of \(w_i-cg(x_i)\).
- The integral in (56) differentiates to \(1/(v+cg(x))\). Combining its endpoint identity with the bound on \(B\) gives \(\log v+c\tau\le E_0\) with the correct sign.
- Substitution of the maximal allowed auxiliary rate yields the function \(F\) in (51). The construction's rate bounds and induction have the correct factors of \(\theta\).
- Differentiation with respect to \(k=at\) gives the displayed \(f_a(k)\). Its derivative bound holds on the specified interval, establishing the unique maximum.

The seven rows of Table 2 and the 56 listed solid-curve coordinates agree with `results.json` on textual inspection. The critical coefficients satisfy the necessary conversion

\[
\frac23(1.053751695)=0.702501130.
\]

The interval-arithmetic approach in `curve.py` is appropriate for certifying these rounded values. Independent execution would still be needed to certify the actual run.

For Theorem 17, the invariant \(\eta4^N\) on the funded trial and the dark-input lower bound give the claimed necessary scale. The sufficiency proof correctly tracks \(v+I_D\) and uses the difference \(P-N=n\). The result concerns the test starting from the specified state, with no outer swap and no intermediate brightness requirement.

### 4.10 Attribution and agreement between supplied texts

The manuscript expressly acknowledges sequential-machine distinguishability, dissipative storage, work stores, driven transport, finite-energy amplification, scattering derivatives, quantitative languages, and phase estimation.

The elementary uses of Cauchy–Schwarz, the spectral theorem, polarization, monotone additivity, geometric sums, and binary decision-tree counting are recognizable standard mathematics. I found no instance in which those elementary results are explicitly claimed as original discoveries.

The extracted PDF and TeX agree on the substantive statements and principal numerical material I compared. Flattened superscripts, fractions, and conjugation marks in the extracted text are consistent with extraction artifacts. I found no demonstrated equation discrepancy attributable to the rendered manuscript itself.

## 5. Confidence

These probabilities express my assessment of the stated claims using only the supplied material. For the physical premises, they distinguish internal mathematical consistency from empirical confirmation.

| ID | Probability | Reason |
|---|---:|---|
| C1 | 0.99 | The storage premises admit the supplied classical mathematical realization. This assigns no probability to their occurrence in an unspecified laboratory device. |
| C2 | 0.999 | Direct composition, energy accounting, and the endpoint proof agree. |
| C3 | 0.998 | Independent functional-equation and Gram-matrix calculations support both results. |
| C4 | 0.999 | The telescoping, separation, and normalized-count arguments are complete under the stated query model. |
| C5 | 0.998 | The symplectic calculation and explicit oscillator realization agree in sign and normalization. |
| C6 | 0.999 | The recurrence, map, complement arithmetic, and identity construction check directly. |
| C7 | 0.997 | Matching constructive and adversarial arguments establish the threshold, including closed-error boundaries. |
| C8 | 0.98 | The analytical upper and lower bounds check independently of the defective general numerical calculator. |
| C9 | 0.992 | The asymptotic lower bound and constructive upper bound agree. Finite optimality is a separate question. |
| C10 | 0.96 | The longer proofs withstand the principal algebraic, limiting, and uniformity checks, with limited independent computational confirmation. |
| C11 | 0.10 | The unconditional experimental inference exceeds the available calibration and evidential support. The conditional predictions have much stronger support. |
| C12 | 0.001 | Explicit counterexamples and coverage discrepancies contradict the unrestricted verification claim. |

**Overall confidence: 0.93.** This is my probability that the numbered mathematical results, interpreted with their actual model restrictions and asymptotic qualifications, survive independent expert scrutiny without substantive mathematical correction. It excludes the stronger engineering, finite-optimality, and empirical-identification claims identified above.

## 6. What would change my mind

### Toward stronger acceptance

- A corrected companion package with all advertised files, reproducible execution logs, and explicit separation of necessary bounds, achievable upper bounds, and exact optima.
- Independent enumeration of all relevant stray-light comparison pairs at tractable depths, or a proved reduction establishing when adjacency is sufficient.
- A cutoff-preserving numerical solver with error estimates and tests covering the counterexample and the extreme dynamic ranges.
- A second implementation of the optimal-contrast calculation, independently computing the limiting curve and critical intensity.
- A controlled physical demonstration that directly measures store depletion, returned complex signals, phase derivative, and fourth-pulse output, with pooled and fresh-store controls.
- Explicit amendments to the abstract and experimental discussion stating the detector, calibration, and resource restrictions.

### Toward rejection of the mathematical core

- A funded history pair satisfying the stated hypotheses but violating the cost recurrence, continuation ordering, or identity comparison.
- A differentiable canonical transformation satisfying all of Theorem 4's radial and angular hypotheses while violating its work projection.
- A valid adaptive meter protocol that separates the closest pair at the claimed impossibility boundary.
- An admissible family of tests violating the asymptotic lower bound in Theorem 13, the stray-light envelope in Theorem 12, or the finite inequality (58).
- A demonstrated failure of the marked-signal reduction or of the uniform limiting passage in Appendix I.

An experimental failure in an apparatus lacking the specified coupling would primarily weaken the physical identification. A violation under independently verified model conditions would be considerably more consequential.

## 7. Not checked

I inspected all supplied inline sources, including `MANIFEST.txt`, `main.tex`, `pdf_text`, `README.md`, `engine.py`, `curve.py`, `checks.py`, `check_paper.py`, `test_engine.py`, `test_mutations.py`, `TESTS.txt`, and `results.json`.

The following remain unverified.

- **Execution and integrity.** I could not execute the Python programs, recompute the manifest hashes, verify the advertised runtime, or independently reproduce the 113 successful calculation records.
- **Missing files.** The reproduction runner, additional fixture files, full package structure, and separate solver and mutation execution logs were unavailable.
- **Numerical certification.** I did not independently evaluate every decimal curve coordinate or recompute the complete interval-arithmetic certificates. That requires executable calculations or independently supplied interval brackets.
- **External references.** I could not retrieve the cited publications, inspect the referenced earlier exchange construction, resolve URLs and DOIs, assess priority against the literature, or establish that every bibliographic detail is accurate.
- **Typesetting.** The actual PDF, TeX compilation environment, and optional style package were unavailable. The extracted PDF text permits substantive comparison but cannot establish visual correctness or standalone compilation.
- **Physical realization.** No apparatus specification beyond the mathematical model, measured data, calibration records, error distributions, switching-energy analysis, or laboratory controls were supplied.
- **Editorial prohibitions.** No authoritative list of forbidden brand strings or required provenance categories beyond the manuscript's own definitions was provided.
