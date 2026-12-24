<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:20:17.203247+00:00, input_sha256=8bb099a7fd5fd287929604b86b742707cbb09f2f9b6b2c7afb27a7da111455df -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a substantial collection of correct conditional mathematical results, including the finite-web conservation bounds, the counterflow construction, saturated-strip rigidity, the initialized train characterization, and the microscopic regularity obstructions. It establishes neither a universal prohibition on light confinement nor a physical mechanism selecting the proposed return scale. The most important problem is that the abstract and summary omit a hypothesis essential to the displacement-bundle obstruction, making their stated implication false. The passive-controller proof also requires a stronger probabilistic premise than its formal model specifies. The companion contains useful reproducible calculations, but the supplied package cannot complete its advertised reproduction procedure, and one general-purpose numerical routine returns an incorrect bound on admissible inputs.

## 2. Claims

I distinguish the mathematical implications from the physical applicability of their premises.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Operational incompatibility determines invariant mass, the standing probe has the stated cosine response, and holding Gram matrices and determinants represent physical energies, momenta and contact probabilities. | IDENTIFIED | Introduction, Eq. (1), §3.1 | Imported model identifications. The algebra following them is checkable. Their physical validity requires independent mass, interference and conditional contact-frequency measurements. |
| 2 | A finite conserved web obeys the two exact accounting identities, the boundary bound, the negative-moment floor and the stress-ratio bounds. | PROVED | Definitions 1–2, Lemma 1, Theorem 1 | Requires finite directed edges, disjoint simultaneous boundary sets, vanishing interior net four-flow, future-causal signed boundary flows, boundary radius \(R\ge0\), and designated null displacements with proportional flows. The stress bound additionally assumes \(A\ge-\kappa C\). The fractional ceiling requires \(1+\kappa>0,\ Mt>0,\ C\ge0\). The cone specialization requires individually causal flows and displacements. The calibrated specialization additionally assumes zero total three-momentum, \(t=TM\), and the imported mass identity. Correct. |
| 3 | Compatible displacement bundles exclude persistent positive average light energy, while separate causality permits a confined counterflow family. | PROVED | Theorems 2–3 | The bundle theorem requires all hypotheses of Theorem 1, individual causality, a partition into equal-displacement bundles and Eq. (10). The counterflow construction requires \(s>0\) and positive integer repetition count. The principal witnesses are correct. The abstract drops individual causality. The arbitrary-duration cap construction is only sketched. |
| 4 | Separated occupied sites have positive cross-contact probability, with the stated exact general-frame and center-frame formulas. | PROVED | Theorem 4 | Requires a finite complex two-column matrix of rank two, the determinant probability law, and separated nonzero rows for the positivity assertion. The center-frame bound requires zero total three-momentum. The branch extension requires normalized nonnegative probability mixing of positive-mass branches. The formulas are correct. One additional assertion about equality is false for an empty side. |
| 5 | Symmetric directed selection and passive updating make every finite event-bit history independent of mass. | ARGUED | §3.2, Theorem 5 | The attempted induction assumes equality of the joint event-bit transition probabilities. Directional symmetry alone does not imply that equality. With an explicitly mass-independent joint transition kernel and common initial record, the induction works. Preservation of distinct readings under permutations is proved. |
| 6 | A nominally dark schedule has a uniform fractional timing and phase margin exactly when it is bounded. | PROVED | Definition 3, Theorem 6 | Requires fixed \(q>0\), nonnegative return parameters, \(r_0=0\), exact nominal darkness for every positive index, the assumed diagnostic (15), arbitrary \(b>0\), and the threshold \(1/8\). Correct, including the order of the quantifiers. |
| 7 | Saturated axial strip budgets force a uniform tension state. | PROVED | Theorem 7 | Requires \(m,D>0\), a finite positive-area constant-state tiling of total area \(D^2/2\), axial symmetric stress with zero transverse stresses, cellwise \(e+p\ge2|j|\), both exact integrated budgets, and connectivity through matching interfaces with nonzero normals. Correct. Exact saturation supplies the decisive premise. |
| 8 | Constant traction and null endpoints determine the yo-yo excursion, its energy profile and the two equal integrated contributions. | PROVED | Theorem 8 | Requires \(m,f>0\), symmetric endpoints, the stated center-cut energy and impulse balances, and \(E=|P|\) for the free-boundary derivation. The prescribed-geometry converse requires the complete finite-cut laws, initialization and reversed return. The forward cut identity uses \(D=m/f\). Correct under that interpretation. |
| 9 | The relevant reduced action is additive, equals \(mD\) on each excursion and has no junction contribution. | ASSUMED | Theorem 9(2), provenance lists | Explicitly admitted. The timing degeneracy follows immediately from this premise. No physical variational principle establishing the premise is supplied. |
| 10 | Pinches permit arbitrary subsequent positive tensions, initialized trains satisfy \(2f_n r_{n+1}=1\), and bounded excursions are equivalent to a positive tension floor. Reversible drift can escape. | PROVED | Theorems 9–10, Definition 4 | Requires common fixed \(m>0\), prescribed diamond geometry, positive traction on each excursion, the cut laws, launch initialization, null tips and reversed return. The action result additionally requires claim 9. The optical examples use \(q=m^2\). The drift requires \(\lambda>0\), with \(\lambda>1\) for escape. Correct as a characterization of excursion sequences. Infinite physical duration is a separate condition. |
| 11 | Closed row-unitary updates cannot pay for an additional strip, analytic finite Hermitian readouts cannot trace an open affine ramp, and smooth empty amplitudes cannot realize the required onset and fold. | PROVED | Theorems 11–13, Corollary 1 | Requires left unitary updates of a fixed finite holding with the specified energy accounting, or a finite time-independent Hermitian generator and fixed globally real-analytic readout nonnegative on unitaries, or right norm-differentiability at launch and initially empty channels with fixed finite weights. The fold result requires differentiability at the midpoint. Correct within these classes. |
| 12 | The supplied companion regenerates the reported outputs from scratch and checks the advertised manuscript content and numerical types. | ARGUED | §8, README, `reproduce.py`, `check_paper.py` | The stored numerical examples substantially agree with the manuscript. The reproduction path is blocked by missing manifest entries, and several advertised checks are weaker than described. |

## 3. Problems

### P0-1. The abstract omits an essential hypothesis of the bundle theorem

**Location:** `main.tex`, abstract, Table 1, concluding paragraph of §1 and §7(1). Repeated in `pdf_text.txt`.

The abstract states:

> “or whenever edges grouped into displacement bundles obey local momentum-velocity compatibility, \(L\le 2RM\) independently of \(t\)”

Theorem 2 actually begins:

> “Let \(\mathcal W\) be an individually causal finite conserved flat web”

This omission changes the truth value of the assertion. Definition 2 expressly allows signed flows outside the individually causal class.

A counterexample uses the manuscript's own diamond geometry. On each leg with displacement \(s(1,\sigma)\), place a designated light flow \((1,\sigma)\) and an auxiliary flow \((-1,-\sigma)\), suppressing the two transverse coordinates. Add a stationary edge from the initial center to the final center carrying \((4,0)\).

Each two-edge leg bundle has zero total flow and satisfies Eq. (10). The stationary bundle also satisfies Eq. (10). Every interior vertex conserves four-flow, and the boundary flows are future causal.

Concatenate \(k\) copies with \(s=R>0\). Then

\[
M=4,\qquad t=2kR,\qquad L=C=4kR,\qquad A=-4kR,\qquad B=0.
\]

All events remain within radius \(R\). Yet \(L>2RM=8R\) whenever \(k>2\).

The negative-energy auxiliary edges violate individual causality, precisely the hypothesis missing from the summary claim. This counterexample leaves Theorem 2 intact.

**Fix:** Carry the individual-causality hypothesis into every summary of the bundle result. Distinguish the aggregate sufficient condition \(A\ge0\) from the stronger edgewise definition of ordinary transport.

### P0-2. The passive-controller proof assumes an unspecified joint probability law

**Location:** `main.tex`, §3.2, Theorem 5. Related implementations in `model/engine.py`, `model/results.py`, and `tests/test_model.py`.

The model specifies:

> “each directed contact ... occurs with probability \(1/2\), independent of \(m\)”

The induction then asserts:

> “By the symmetric directed-selection law, the step transition probability \(\Pr(e_{k+1},b_{k+1}\mid h)\) takes the same value”

The second statement does not follow from the first. The distribution of the swap bit conditional on the direction and history has never been specified.

For example, encode the two directions by a fair binary variable \(d\). Let the swap bit be

\[
b=d\mathbin{\mathrm{XOR}}\mathbf1_{\{m^2>100\}}.
\]

Both marginals are fair at both example masses. Every swap or identity update preserves the determinant magnitude. A passive observer reading only the event and bit can distinguish the two mass classes in a single step by comparing them.

This example is excluded if full joint mass blindness is imposed. The abstract gestures toward that stronger premise, and the JSON provenance mentions mass-independent passive transitions. The formal model and proof need to state exactly what this means.

The companion's `passive_two_account_distribution` generates \(2^h\) direction strings of probability \(2^{-h}\). It does not enumerate joint event-bit histories or implement the writing-table update. The stored claim `identical_horizon3_tables` therefore concerns a narrower object.

**Fix:** Specify a common conditional kernel \(K(e,b\mid h)\) independent of the holding, or define the bit as a fixed function of already mass-blind observations. State this as an explicit premise. Test the resulting joint histories and record updates, including a counterexample with mass-dependent event-bit correlations.

### P0-3. The contact theorem contains a false assertion about equality

**Location:** `main.tex`, Theorem 4(3), immediately after Eq. (14).

The manuscript says:

> “Attaining equality requires both \(H_S\) and \(H_{S^c}\) to have rank \(2\)”

The same paragraph supplies an exception:

> “an empty side such as \(H_3=0\) with \(S=\{3\}\) gives \(E_1=0\) and \(P_\times=0\).”

Take the rows of \(I_2\) and append a zero row. Select the zero row as one side. The total holding is rank two and in the center frame. Both momenta vanish and

\[
P_\times=0=\frac{2E_1E_2}{M^2}.
\]

One side has rank zero. The asserted necessity is false under the theorem's stated hypotheses. The companion's empty-side test already contains this counterexample.

**Fix:** Qualify the rank-two necessity by requiring positive energy on both sides. The preceding characterization of equality by \(\mathbf p_1=\mathbf p_2=0\) is correct without that qualification.

### P0-4. The numerical contact routine can report a false lower bound

**Location:** `model/engine.py`, `holding_cut_analysis`.

The routine assigns

```python
product_floor = (2.0 * E1 * E2) / detG if p_tot_sq < 1e-12 else None
```

Theorem 4 requires exactly zero total momentum for this floor. The absolute threshold is not invariant under rescaling the holding.

For an explicit counterexample, let each side have Gram matrix

\[
G_1=G_2=\alpha\begin{pmatrix}4&0\\0&1\end{pmatrix},
\qquad \alpha=2^{-24}.
\]

These matrices can be realized by duplicating the two rows \((2^{-11},0)\) and \((0,2^{-12})\), assigning one copy to each side.

Then

\[
E_1=E_2=\frac52\alpha,\qquad
|\mathbf p_{\mathrm{tot}}|^2=9\alpha^2<10^{-12},\qquad
M^2=16\alpha^2.
\]

The correct cross probability is \(1/2\), since each within-side determinant is \(4\alpha^2\). The routine reports a purported floor of

\[
\frac{2E_1E_2}{M^2}=\frac{25}{32}>\frac12.
\]

The supplied numerical examples are unaffected. The general routine is mathematically wrong on valid inputs.

**Fix:** Report this exact floor only for a certified center-frame calculation. Otherwise retain the general-frame expression and, if desirable, an explicitly error-adjusted lower bound. Add the scaled non-center-frame example as a regression test.

### P0-5. The discussion misidentifies the reference radius by a factor of two

**Location:** `main.tex`, §7(3), also `pdf_text.txt`.

The discussion says:

> “restoring a specific radius such as \(D_{\mathrm{ref}}=\pi/m\)”

The conventions instead establish:

> “\(X_{\max}=D/2\) for the maximum physical tip radius”

At the first dark return,

\[
D_{\mathrm{ref}}=\frac{\pi}{m},
\qquad X_{\max,\mathrm{ref}}=\frac{\pi}{2m}.
\]

The proof, the introductory definitions and the companion use the correct normalization.

**Fix:** Replace “radius” with “cycle duration,” or replace the displayed reference scale by \(\pi/(2m)\).

### P0-6. From-scratch reproduction fails for the supplied file set

**Location:** `MANIFEST.txt`, `SHA256SUMS`, `README.md`, `reproduce.py`, §8.

`SHA256SUMS` requires two files absent from the supplied manifest and inline sources:

- `referee/CHANGELOG_REFEREE.md`
- `referee/round1_report.md`

`verify_manifest()` checks every listed path and terminates on a missing file before beginning regeneration.

The README additionally advertises `referee/round2_report.md`, which appears in neither supplied manifest.

This is a deterministic blocker for the exact source set under review. It is possible that the review-room preparation intentionally omitted referee materials. I cannot establish whether a separate public distribution has the same defect.

**Fix:** Supply a self-contained verification manifest matching the files actually distributed. Keep optional referee documents in a separate manifest if they are intentionally absent from isolated review packages.

### P1-1. The forward prescribed-diamond statement needs an explicit duration constraint

**Location:** `main.tex`, Theorem 8(2).

The statement says that the functions of Eq. (20) satisfy the cut equations on the prescribed diamond “with \(D>0\).” The proof substitutes \(X_D=X\), which requires the duration inherited from part (1), namely \(D=m/f\).

If \(D\) is independently quantified, the assertion fails. Take \(m=f=1,\ D=1/2,\ a=0,\ b=D,\ x=0\). Equation (20) gives \(E(b)=0\), whereas \(X_D(b)=0\). The claimed conserved right-hand energy changes from \(1/2\) to zero.

The intended inherited-duration reading is clear from the surrounding argument.

**Fix:** Start the forward implication with “Set \(D=m/f\).” Quantify arbitrary positive \(D\) separately in the converse.

### P1-2. Bounded excursions and confinement for arbitrarily long physical time are conflated

**Location:** `main.tex`, abstract, Definition 4, Theorem 10(3), §7.

The abstract says:

> “uniform confinement across any family of fixed-mass initialized trains is equivalent to a uniform positive tension floor”

The theorem precisely proves bounded return parameters. Definition 4 permits accumulation of infinitely many excursions within finite physical time.

For example, choose \(f_n=2^nf_*\) with \(f_*>0\). The algebraic train criterion holds with \(r_{n+1}=1/(2f_n)\), and there is a positive floor. Nevertheless,

\[
\sum_{n=0}^\infty D_{n+1}
=\sum_{n=0}^\infty \frac{m}{2^nf_*}
=\frac{2m}{f_*}<\infty.
\]

The manuscript recognizes this issue after Theorem 10. The abstract needs the same qualification.

**Fix:** Use “uniformly bounded excursion radii” throughout, or impose \(\sum_n1/f_n=\infty\) when claiming confinement through arbitrarily long physical time. An upper tension ceiling is sufficient for this additional condition and is not necessary.

### P1-3. Smooth reversal language contradicts the proved trajectory

**Location:** `main.tex`, opening of §5 and §7(3).

The prose states that traction “turns the light rays back smoothly.” Equation (20) gives one-sided derivatives of \(X\) equal to \(+1\) and \(-1\) at the fold. Theorem 13 explicitly establishes the resulting differentiability obstruction.

Momentum evolves continuously through zero. The trajectory has a corner, and the endpoint carries zero four-momentum at that instant.

**Fix:** Describe the reversal as continuous in momentum and free of an impulsive kick. State the loss of trajectory differentiability explicitly. Any interpretation as continuously persisting physical light signals across zero energy needs additional physics.

### P1-4. The verification coverage is overstated

**Location:** `check_paper.py`, `reproduce.py`, §8, `README.md`, tests.

Several discrepancies are directly visible in the code.

- `compare_tree` uses `math.isclose` for integers as well as floats. It also accepts matching integer and floating-point values of different types. The advertised exact integer comparison is absent. For example, \(10^9\) and \(10^9+1\) pass its relative tolerance.
- The dark-train header check verifies three of eight headers. The onset header check verifies two of five. The web header check is complete.
- The inline yo-yo tractions and budgets are checked against hard-coded TeX strings. The checker never compares those strings to `data["yoyo_cells"]`.
- The plot checker evaluates the printed coordinates at their printed abscissae and imposes a minimum point count. It does not establish completeness or uniqueness of the intended sampling grid.
- The named repeated-diamond test evaluates individual diamonds. The finite-radius cap test exercises two consecutive diamonds, but the package has no general check that every interior event lies within the claimed confining radius.
- The uninitialized-train test checks two unequal numbers. It does not exercise the alleged counterexample's cut equations and endpoint conditions.

These weaknesses do not demonstrate an error in the printed tables.

**Fix:** Implement the advertised exact comparisons, compare all headers, construct the inline rational expectations from the generated data, and add tests for the omitted mathematical properties. Narrow the documentation where deliberately partial checking is intended.

### P1-5. The optical implementation has an avoidable precision limit

**Location:** `model/engine.py`, `dark_train_comparison`.

The routine tests nominal exact darkness by evaluating a large floating-point angle and asserting an intensity below \(10^{-28}\). The mathematical construction guarantees darkness through the odd-integer multiplier.

For \(m=1\) and the ninth turn, the angle used in the squared cosine is the floating-point representation of \(511\pi/2\). Ordinary binary64 rounding gives a phase error of approximately \(8.3\times10^{-14}\), corresponding to an intensity around \(1.7\times10^{-27}\). The assertion is therefore expected to fail already at that turn under standard binary64 evaluation.

The supplied eight-turn calculation avoids this threshold.

**Fix:** Reduce the phase symbolically using the integer multiplier before floating-point evaluation. Test longer schedules and distinguish exact algebraic darkness from numerical residuals.

### P1-6. Provenance is incomplete and occasionally misleading

**Location:** `main.tex`, §3 and §8, `model/results.py`, `model/results.json`, `model/fixtures.json`, `README.md`.

Section 8 promises:

> “All outputs carry explicit provenance sections separating direct computations ... imported identities and conventions ... and explicit premises”

`model/fixtures.json` has provenance entries for `[Assumed]` and `[Model input / derived bound]`, with its numerical data at the top level. It contains no `[Calculated]` designation.

The imported determinant selection law and the physical Gram-matrix interpretation also deserve explicit provenance treatment. The passive-history calculation warrants a precise description of the restricted history space it actually generates.

The saturated strip target is appropriately described as a derived target and separately assumed in Theorem 7. That distinction should be retained.

**Fix:** Give the fixtures an explicit calculated-data designation and align every modeled physical law and history type with its actual implementation.

### P1-7. The finite-radius sharpness proof is incomplete as written

**Location:** `main.tex`, Theorem 3(3) and its proof.

The assertion covers arbitrary \(t>2R\). The proof details the individual diamond and its repetition, leaving the cap weights and arbitrary-duration subdivision to the reader. The code verifies one particular finite-radius cone cap.

The missing argument is straightforward and works for \(R>0\), as shown in Section 4 below.

**Fix:** Supply the explicit weights, the number of middle diamonds, and the corresponding half-duration. Treat zero cut radius separately.

### P1-8. The operational calibration requires a domain statement

**Location:** `main.tex`, Introduction.

The equivalence

\[
\frac{\Delta(2W+\Delta)}4>0
\quad\Longleftrightarrow\quad
\Delta>0
\]

does not follow from \(W\ge0\) alone. For example, \(W=1,\Delta=-3\) makes the expression positive.

The imported operational definition of a deficit may exclude this case. That definition is unavailable here.

**Fix:** State the allowed range of \(\Delta\), or explicitly import the condition \(\Delta\ge0\) if that is part of the calibration. This issue does not affect the purely conditional web inequality.

### P1-9. The typesetting source is incomplete in the supplied package

**Location:** `recognitionphysics-paper.sty`, `MANIFEST.txt`, `README.md`.

The style loads font files from `fonts/` and a graphic from `brand/recognition-physics-mark.pdf`. Neither set of assets is supplied. Consequently the manuscript source cannot be rebuilt with the specified design from this file set.

**Fix:** Supply the required assets and their licensing information, or provide a portable compilation fallback. Distinguish numerical reproduction from PDF reproduction in the README.

### P2-1. Several scope and notation corrections are warranted

**Location:** `main.tex`, §§2–6.

- Theorem 1(3) says the ordinary bound “fails once \(t>2RM/E_0\).” The bound remains true. The attempted positive lower bound on average light energy becomes incompatible with it.
- “Coherent multi-branch mixtures” describes an explicitly convex mixture of probabilities. Phase independence follows from this mixing assumption. The wording suggests a stronger result about interference.
- The numerical examples following Theorem 4 need their remaining parameters stated. The \(0.68\) example uses \(E_1=E_2=1\) and opposite momenta. The \(0.375\) example uses zero group momenta.
- The exact drift factor is approximately \(2.7180\). The printed equality to the rounded decimal should use \(\approx\).
- The fixed nonsmooth arccosine readout in §6.1 is real-valued on the unit circle. If a continuous function on all of \(\mathbb C\) is intended, specify an extension, such as clipping the real part to \([-1,1]\).
- The smooth compact-support perturbation in Remark 2 is a valid continuum observation. It leaves the finite constant-state tiling class. A two-cell example within that class would make the necessity discussion more direct.

### P2-2. Residual production terminology and extracted command text

**Location:** `model/engine.py`, `recognitionphysics-paper.sty`, `pdf_text.txt`.

The onset routine refers to a “two-page real rotation,” where the paper describes a two-state rotation. The style file retains the comment “Official Recognition Science loop in cyan, from wubbushi.com/logo.” These are residual production details worth cleaning.

The extracted PDF command appears as `reproduce.py ^--from-scratch <outdir>`. The TeX source and README give the intended option. The rendered command should be checked for copyability.

I found no Lean or proof-assistant references, explicit AI-generation references, or unresolved citation keys in the manuscript. No list defining forbidden brand strings was supplied.

## 4. What is solid

### A. Independent rederivation of the web identities and bounds

Let \(b_v\) be incoming minus outgoing flow. For an arbitrary bilinear form,

\[
\begin{aligned}
\sum_e\beta(p_e,\Delta x_e)
&=\sum_e\beta(p_e,x_{\tau(e)})
-\sum_e\beta(p_e,x_{s(e)})\\
&=\sum_v\beta(b_v,x_v).
\end{aligned}
\]

Interior conservation removes the interior sum. Summing the net flows themselves gives zero, so each boundary has the same total energy \(M\) with the appropriate orientation.

For the temporal product, the initial coordinates are zero and the final coordinates are \(t\). Thus

\[
L+C=Mt.
\]

For a light edge,

\[
\mathbf p_e\cdot\Delta\mathbf x_e
=c_e|\Delta\mathbf x_e|^2
=c_e(\Delta x_e^0)^2
=p_e^0\Delta x_e^0.
\]

This argument permits either sign of \(c_e\). Applying the spatial bilinear form gives \(L+A=B\).

The boundary signs are important. On the initial cut the future-causal vector is \(-b_v\), and on the final cut it is \(b_v\). Consequently,

\[
|B|
\le R\sum_{\mathrm{in}}(-b_v^0)
+R\sum_{\mathrm{out}}b_v^0
=2RM.
\]

The negative part satisfies

\[
N\ge-A=L-B\ge L-2RM.
\]

For \(A\ge-\kappa C\),

\[
L-\kappa(Mt-L)\le L+A=B\le2RM,
\]

hence

\[
(1+\kappa)L\le\kappa Mt+2RM.
\]

Under separate future causality,

\[
\mathbf p_e\cdot\Delta\mathbf x_e
\ge-|\mathbf p_e|\,|\Delta\mathbf x_e|
\ge-p_e^0\Delta x_e^0.
\]

It follows that \(A\ge-C\) and therefore

\[
2L\le Mt+2RM,\qquad C\ge Mt/2-RM.
\]

**Check result:** Every sign, factor and inequality direction holds. The bound on \(B\) needs only the boundary assumptions. The separate-cone specialization requires the additional edge hypotheses. The statements about time-averaged physical energy require an appropriate nonnegative interpretation of the designated light flows.

### B. Bundle closure and sharpness

For a bundle with common future displacement \(d\), summed energy \(E_i\), and spatial momentum \(\mathbf P_i\), compatibility gives

\[
d^0\mathbf P_i\cdot\mathbf d=E_i|\mathbf d|^2.
\]

When \(d^0=0\), future causality implies \(\mathbf d=0\). When \(d^0>0\), the right-hand spatial moment is nonnegative. If the bundle contains a designated light edge, its common displacement is null and its total spatial moment equals \(E_i d^0\). Nonnegative individual energies ensure this dominates the designated light contribution.

Summation gives \(L\le B\le2RM\). The omitted condition identified in P0-1 is exactly what justifies this comparison.

For the counterflow diamond, each paired leg carries total flow \((2,0)\). The four light contributions are each \(s\), and the four auxiliary contributions are each \(s\) temporally and \(-s\) spatially. Therefore

\[
M=4,\quad t=2s,\quad L=C=4s,\quad A=-4s,\quad B=0.
\]

The bare-diamond residuals are \(+2\) and \(-2\) with the manuscript's net-flow convention. Concatenation preserves the total flow and confines all straight segments within the chosen positive radius.

For the missing arbitrary-duration sharpness argument, assume \(R>0\) and set \(\ell=t-2R>0\). Send two inward rays of energy \(M/2\) each for duration \(R\), and use the same total energy for the outward rays. The two end intervals contribute \(2RM\) to \(L\).

- A stationary middle carrier of energy \(M\) gives \(L=2RM\).
- Choose an integer \(k\ge\ell/(2R)\) and middle diamond half-duration \(s=\ell/(2k)\). Rescale all diamond flows by \(M/4\). The middle interval contributes \(M\ell/2\) to \(L\), so
  \[
  L=2RM+\frac{M(t-2R)}2=\frac{Mt}2+RM.
  \]

The separate-cone bound is attained, and every middle diamond lies within radius \(R\). At zero cut radius the original center-to-center construction suffices for boundary saturation.

**Check result:** The sharp constants and principal counterexample are genuine within the stated algebraic classes. The counterflow carrier is a permitted flow assignment with momentum opposite to displacement. No material realization of such transport is established.

### C. Independent rederivation of the contact probability

Cauchy–Binet partitions the determinant sum into three disjoint classes of unordered pairs. Hence the cross numerator is

\[
\begin{aligned}
Q_\times
&=\det(G_1+G_2)-\det G_1-\det G_2\\
&=(E_1+E_2)^2-|\mathbf p_1+\mathbf p_2|^2\\
&\quad-E_1^2+|\mathbf p_1|^2-E_2^2+|\mathbf p_2|^2\\
&=2(E_1E_2-\mathbf p_1\cdot\mathbf p_2).
\end{aligned}
\]

Division by \(M^2\) gives Eq. (13). In the center frame \(\mathbf p_2=-\mathbf p_1\), so

\[
P_\times=\frac{2E_1E_2+2|\mathbf p_1|^2}{M^2}.
\]

In particular, for the momentum-split fixture,

\[
P_\times=\frac{2+2(0.6)^2}{4}=0.68.
\]

For the asymmetric zero-momentum fixture,

\[
P_\times=\frac{2(0.5)(1.5)}4=0.375.
\]

The balanced spectator case gives \(1/2\).

The code's Pauli-coordinate sign for the second spatial component agrees with the usual decomposition \(G_{01}=p_1-ip_2\). The positivity proof by proportionality of separated nonzero rows is sound.

**Check result:** Every factor and sign in the exact formulas holds. The empty-side qualification and numerical center-frame test require the corrections already identified.

### D. Independent rederivation of strip rigidity and the yo-yo budget

Adding the two strip budgets gives

\[
\sum_i w_i(e_i+p_i)=0.
\]

Every term is nonnegative because \(w_i>0\) and \(e_i+p_i\ge2|j_i|\). Therefore \(e_i+p_i=0\) and \(j_i=0\) cellwise.

The two flux equations reduce to

\[
a(e_i-e_k)=0,\qquad -b(e_i-e_k)=0.
\]

At least one coefficient is nonzero, including for a null interface. Connectivity forces a common density \(e\). Its normalization is

\[
e\frac{D^2}{2}=\frac{mD}{2}
\quad\Longrightarrow\quad
e=f=\frac{m}{D}.
\]

A finite-cell illustration of the role of the null inequality is available directly. Split the diamond into two equal-area cells at \(x=0\), take \(j=0,\ p=-f\) on both sides, and use densities \(f+\eta\) and \(f-\eta\) with \(0<\eta<f\). Both integrated budgets and interface fluxes match. One cell violates the null inequality. Uniformity is lost.

For the right endpoint, the momentum flux is \(-f\), giving

\[
P(t)=\frac m2-ft.
\]

Nullity and center-cut energy balance then give

\[
fX(t)=\frac m2-\left|\frac m2-ft\right|.
\]

The two branches are \(X=t\) and \(X=m/f-t\). The fold occurs at \(m/(2f)\), and the first positive return is \(D=m/f\).

Integrating the triangular profile,

\[
\int_0^D X(t)\,dt
=2\int_0^{D/2}t\,dt
=\frac{D^2}{4}.
\]

Thus

\[
\int_0^D S(t)\,dt
=2f\frac{D^2}{4}
=\frac{fD^2}{2}
=\frac{mD}{2}.
\]

The inward force moment has the same value because \(2Xf=S\) pointwise. Finally,

\[
\int_0^D2E(t)\,dt
=mD-\frac{mD}{2}
=\frac{mD}{2}.
\]

**Check result:** The traction sign, endpoint normalization, area, turnaround, duration and all factors of two are correct. The two strip contributions enter distinct accounting identities. The calculation does not introduce a second independent energy reservoir.

### E. Pinch freedom, optical margin and drift

At collapse the strip energy vanishes, and the two incoming momentum values are \(\pm m/2\). The outgoing tips possess exactly the same unordered four-momenta for every positive new tension. The external conservation conditions therefore leave that tension free.

For the assumed action,

\[
mu+m(T_{\mathrm{tot}}-u)=mT_{\mathrm{tot}}.
\]

The derivative vanishes identically. The linear on-shell premise carries the entire timing conclusion.

Initialization and reversed return impose

\[
f_nD_{n+1}=m,\qquad
2f_nr_{n+1}=1.
\]

The tension-floor equivalence follows by reciprocation. The escaping dark sequence has cumulative duration

\[
D_{\mathrm{ref}}\sum_{k=1}^n(2^k-1)
=(2^{n+1}-2-n)D_{\mathrm{ref}},
\]

which diverges. The multiplicative update satisfies \(IFI=F^{-1}\). Its escaping trajectories are valid initialized trains. Generic multiplicative drift is not claimed to remain nominally dark.

For the optical margin, at an exact dark point define \(\theta=2qr_n\delta+h\). Then

\[
I-\frac18=-\frac{b\cos\theta}{4(1+b^2)}.
\]

A bounded schedule permits the manuscript's choice of \(\varepsilon\), ensuring \(|\theta|\le\pi/4\). For an unbounded schedule choose \(\delta=\pi/(2qr_n)\), which is arbitrarily small along a subsequence. At \(b=1,h=0\), the intensity becomes \(1/4\).

Every sign and factor holds. The strict inequality is uniform in the permitted perturbation radius. The intensity gap itself approaches zero as the arm ratio tends to zero or infinity.

### F. Microscopic obstructions and numerical checks

The row-unitary identity follows immediately from \(\widetilde U^\dagger\widetilde U=I\). The external-strip conclusion is valid when the complete original holding remains included in the energy total. Redistribution within an enlarged holding remains possible under the stated accounting argument.

The real-analytic identity theorem applies on the connected domain \(\mathbb R\). Agreement on an open interval would extend the nonconstant affine function globally, contradicting nonnegativity. In fact, compactness of the finite unitary group and continuity of the readout provide a boundedness contradiction even without the nonnegativity premise.

For the empty-channel result, norm differentiability gives \(\psi(t)=t\psi'(0^+)+o(t)\). Therefore

\[
\|\psi(t)\|^2=t^2\|\psi'(0^+)\|^2+o(t^2).
\]

The finite-sum assertion follows. The midpoint obstruction follows from the incompatible derivatives \(+2f\) and \(-2f\).

For the illustrative continuous Hermitian maximum, on \(0\le x\le1/2\) set

\[
g(x)=2x-\sin^2(\pi x).
\]

Then \(g'(x)=2-\pi\sin(2\pi x)\). The first stationary point is

\[
x_*=\frac{\arcsin(2/\pi)}{2\pi}.
\]

The other stationary point on the first half is \(1/2-x_*\), with opposite signed deviation. Reflection supplies the remaining extrema. The endpoints give zero deviation. Consequently the continuous maximum is

\[
\frac{\arcsin(2/\pi)}{\pi}
-\frac{1-\sqrt{1-4/\pi^2}}2
\approx0.1052568312.
\]

This agrees with the stored continuous result and exceeds the grid maximum \(0.1045084972\).

The following manuscript-to-data comparisons also agree.

| Quantity | Independent check | Manuscript and stored data |
|---|---:|---|
| Finite-radius ordinary cap | \(M=2,\ L=4,\ C=8,\ B=4\) | Agree |
| Finite-radius cone cap | \(M=4,\ L=16,\ C=8,\ A=-8,\ B=8\) | Agree |
| Escaping eighth cumulative duration | \(2^9-2-8=502\) reference cycles | Agree |
| Fixed-orbit eighth spike response | \((1-\cos(\pi/255))/8\approx9.48624\times10^{-6}\) | Agree, including six-decimal table rounding |
| Arm imbalance floor | \(10^{-8}/[8(1+1.0001^2)]\approx6.24938\times10^{-10}\) | Agree |
| Rational strip tractions | \(5/6,\ 5/18,\ 5/42\) | Agree |
| Rational total budgets | \(10/3,\ 10,\ 70/3\) | Agree |
| Reversible drift gain | Approximately \(2.71795008\) | Agree |
| Smooth onset at \(n=4\) | \(4(1/16)/(1+1/256)^2\approx0.24805826\) | Agree |
| Eight-mode cyclic shift | \(0,1,2,3,4,3,2,1,0\) | Agree |

I found no numerical discrepancy in the three marked tables against the supplied JSON values at their displayed precision. The extracted PDF text reproduces the principal mathematical statements and numerical tables consistently with the TeX.

The manuscript credits the historical negative-stress argument and the classical yo-yo string. Cauchy–Binet and the real-analytic identity theorem are named. Several results are elementary applications of standard mathematics, particularly the analytic and differentiability obstructions. I found no evidence in the supplied texts that a standard result was dishonestly attributed.

## 5. Confidence

These probabilities concern the specific claims in Section 2. For untested physical premises, the numbers are subjective assessments of evidential support from the supplied material.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Physical calibrations and identifications | 0.30 | The imported formulas are mathematically usable, but their empirical and operational foundations are absent. |
| 2. Finite-web identities and bounds | 0.9999 | Direct finite summation and elementary inequalities establish all principal formulas. |
| 3. Causal bundle closure and counterflow witnesses | 0.999 | The formal theorem and witnesses survive independent checking. The scope-expanded abstract implication is false. |
| 4. Exact contact formulas and positivity | 0.999 | Determinant partitioning establishes the result. The separate empty-side rank assertion is false. |
| 5. Passive blindness from the formally specified directional law | 0.001 | A joint event-bit counterexample exists. Confidence exceeds 0.999 with the missing mass-independent joint kernel imposed. |
| 6. Optical margin equivalence | 0.9999 | Both directions follow from the exact phase-shift identity. |
| 7. Saturated finite-strip rigidity | 0.9999 | Positive weights and flux connectivity establish the result without hidden limiting arguments. |
| 8. Constant-traction yo-yo solution and budget | 0.999 | Direct solution and integration agree, with \(D=m/f\) understood throughout the forward implication. |
| 9. Physical applicability of the assumed reduced action | 0.25 | Its linearity and lack of junction contributions are postulated without an independent derivation. |
| 10. Pinch freedom, initialized train criterion and bounded-excursion equivalence | 0.9999 | The algebra is exact. Physical-time completeness requires its own condition. |
| 11. Microscopic regularity and accounting obstructions | 0.9999 | The proofs use sufficient, explicit hypotheses and standard mathematical arguments. |
| 12. Advertised reproduction and checking as supplied | 0.001 | The required files are absent and the advertised comparison semantics exceed the implementation. |

**Work as a whole: 0.98.** This is my probability that the main conditional mathematical program survives the specified corrections without a substantive change to the finite-web bounds, counterflow example, strip rigidity, initialized train results or microscopic obstructions. It excludes empirical validation of the imported model and the assertion that the present distribution successfully reproduces itself.

## 6. What would change my mind

**Toward acceptance without qualification**

- Restore the missing causal hypotheses in all summaries and correct the rank and radius statements.
- Specify the full stochastic transition law for the passive observer and verify joint event-bit histories.
- Separate excursion boundedness from completeness in physical time.
- Correct the numerical center-frame classification and demonstrate the new regression tests.
- Supply a matching, self-contained verification manifest and demonstrate clean regeneration of both JSON files and the complete test report.
- Provide the operational definitions and independent evidence needed to assess the imported physical identifications.

A physical derivation of the saturated integrated budgets, the endpoint traction law and the pinch action from one consistent microscopic model would substantially increase the scientific significance of the work.

**Toward rejection of the conditional mathematical core**

- A conserved web satisfying every hypothesis of Theorem 2 while exceeding \(2RM\).
- A connected positive-area tiling satisfying both exact budgets, the cellwise null inequalities and all required interface matches while remaining nonuniform.
- A fixed-mass initialized excursion satisfying the stated cut equations and reversed return with \(fD\ne m\).
- A finite time-independent Hermitian evolution with a fixed globally real-analytic readout satisfying the theorem's positivity condition and matching a nonconstant affine function on an open interval.

A failure of an imported physical identification would undermine the corresponding physical interpretation while leaving the independent mathematical implications available.

## 7. Not checked

I inspected all sixteen supplied source files, including both manuscript representations, the manifests, README, license, requirements, style file, Python engine and generator, both JSON datasets, verification scripts, test listing and both test modules.

The review was entirely textual and mathematical. I did not execute Python, recompute file digests, compile LaTeX or render the figures.

The following remain unverified:

- The actual results of a clean execution of the 23 listed tests. This requires an executable environment and a complete verification manifest.
- Byte-for-byte correspondence between the inline texts and their claimed digests. This requires the original files and digest computation.
- Exhaustive independent recalculation of every floating-point fixture coordinate. The formulas, marked tables and selected numerical values were checked.
- The rendered PDF's graphical layout, equation placement, font availability and command copyability. This requires the PDF or all missing compilation assets.
- The contents and correctness of the cited external preprints, the historical references and their bibliographic identifiers. Their source texts were unavailable.
- Empirical validity of the operational mass calibration, contact probability law, optical identification, negative-stress carrier and reduced pinch action. These require independent experimental evidence or an independently justified physical derivation.
- Whether any brand string is prohibited under an external publication rule. No such rule or exclusion list was supplied.
