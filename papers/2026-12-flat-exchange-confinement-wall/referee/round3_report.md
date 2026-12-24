<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:06:00.686166+00:00, input_sha256=7496bfcd2f3e4bfd7e4b5d51d9019f09f8d2f0fee22c732f3e51087bb825c341 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The principal mathematical results are sound conditional statements about finite conserved networks, a prescribed class of axial stress tensors, and restricted microscopic readouts. The strongest result is the discrete momentum-transport bound, supported by explicit saturation constructions. The manuscript establishes neither a physical realization of its counterflow carriers nor a microscopic law selecting and stabilizing a confinement scale. The most important problem is that the abstract omits a boundary causality hypothesis essential to the ordinary-transport obstruction. There is also a false geometric assertion in Theorem 3 and a demonstrable numerical limitation in the companion engine. These defects are repairable without abandoning the central mathematical results.

## 2. Claims

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The incompatibility deficit determines physical invariant mass, the Gram matrix represents physical energy-momentum, and the standing probe measures the stated mass-dependent optical response. | IDENTIFIED | §1, Eq. (1), §3.1 | Imported explicitly. The algebraic consequences follow from the proposed identifications. No independent physical validation is supplied. Independent measurements of four-momentum, calibrated flight parameters, contact frequencies and optical intensity would test them. |
| C2 | The determinant-weighted contact rule, mass-blind joint history kernel, convex branch mixing, two-arm extension, saturated strip budgets and additive reduced action are available model premises. | ASSUMED | §§3–5, JSON provenance sections | Explicitly admitted, although some are designated imported model inputs. The joint kernel carries the passive blindness conclusion. The strip budgets carry the saturation conclusion. The linear reduced action carries the timing degeneracy. |
| C3 | Finite conserved webs obey the exact ledger, negative-moment floor, ordinary and separate-cone bounds, and displacement-bundle closure. | PROVED | Lemma 1, Theorems 1–2, Eqs. (2)–(11) | Correct under the full cut and transport hypotheses. The ordinary bound excludes a persistent positive lower bound on \(L/t\) at fixed radius and fixed or sublinearly growing energy. The abstract omits an essential hypothesis. |
| C4 | The ordinary and separate-cone bounds are attainable, and separately causal counterflow permits persistent confined light in the defined algebraic class. | PROVED | Theorem 3, Table 2, `model/engine.py` | The constructions establish the advertised numerical sharpness and repeatability. The stronger assertion that every vertex of the capped construction lies within the smaller bridge radius is false. |
| C5 | Spatially separated occupied accounts force a positive probability of cross-site selection, with an exact general-frame formula and a center-frame lower bound. | PROVED | Theorem 4, Eqs. (12)–(14) | Correct for a finite rank-two holding under the stipulated determinant law. Convex branch mixing preserves positivity. No spacetime propagation mechanism follows. |
| C6 | A passive two-account record cannot determine the mass-dependent first dark scale, although swaps preserve distinct underlying readings. | PROVED | Theorem 5 | Correct under full joint conditional mass blindness, common initialization, deterministic record updates and row permutations. The correlated-bit counterexample correctly shows why symmetric marginals are insufficient. |
| C7 | A nominally dark schedule has a uniform fractional timing and phase perturbation margin exactly when it is bounded. | PROVED | Definition 3, Theorem 6, Eqs. (15)–(17) | Correct for fixed \(q>0\), nonnegative nominally dark schedules and the assumed two-arm diagnostic with \(b>0\). This is a diagnostic equivalence. It supplies no stabilization mechanism. |
| C8 | A saturated connected axial strip must have uniform tension \(e=-p=m/D\) and zero flux. | PROVED | Theorem 7, Eqs. (18)–(19) | Correct for finite positive-area constant-state cells, specified total area, both exact budgets, axial null inequalities and connected flux-matched interfaces. The budgets are essential premises. |
| C9 | Constant traction and the specified endpoint balances determine the yo-yo trajectory, duration and equal integrated contributions from stored energy and inward force moment. | PROVED | Theorem 8, Eqs. (20)–(23) | Correct for one excursion with \(m,f>0\), symmetric launch, the center-cut balances and null endpoint condition. The prescribed-diamond converse also holds with its stated launch and reversed-return conditions. |
| C10 | Pinch conservation admits arbitrary next tension, the proposed reduced action leaves meeting time free, bounded trains are equivalent to a tension floor, and reversible drift can escape. | PROVED | Theorems 9–10, Definition 4, Eqs. (24)–(25) | Correct for initialized, common-mass trains with prescribed diamond geometry, one positive constant traction per excursion, the cut laws and reversed returns. The action result is conditional on its assumed functional form. Infinite-time continuation additionally requires divergent total duration. |
| C11 | Closed row-unitary holdings cannot fund an additional strip, analytic finite-generator readouts cannot reproduce an open nonconstant affine segment, and differentiable empty amplitudes cannot reproduce linear onset. | PROVED | Theorems 11–13, Corollary 1 | Correct within the stated external-energy accounting, global analyticity, fixed-generator and differentiability hypotheses. The corner obstruction also holds independently of the launch argument. |
| C12 | The illustrative two-level evolution has continuous maximum mismatch \(0.1052568\,m\), while several constructions outside the regularity hypotheses reproduce triangular readouts. | ARGUED | §6, Figure 3, §6.1, `model/engine.py` | The extremum formula and explicit examples check out independently. The manuscript states the extremum without a complete global-maximization proof. The examples establish readout possibilities only. |

## 3. Problems

### P0 — The abstract omits essential causal boundary conditions

**Location:** `main.tex`, abstract, Definition 1, Theorem 1. Also present in `pdf_text.txt`.

The abstract states:

> “in any finite four-momentum-conserving exchange web between simultaneous constant-time cuts separated by duration \(t\) inside radius \(R\)”

and concludes:

> “\(L+A=B\) with \(|B|\le 2RM\)”

The theorem instead requires:

> “a finite conserved flat web with simultaneous causal cuts at \((t,R)\)”

Definition 1 imposes \(-b_v\in\mathcal C_+\) on the incoming boundary and \(b_v\in\mathcal C_+\) on the outgoing boundary. Simultaneity, bounded boundary positions and conservation alone do not imply these conditions.

There is a counterexample even with positive edge energies and ordinary auxiliary spatial moment.

Take \(k\) consecutive bare light diamonds with half-duration \(1\), inside \(R=1\). Add a stationary carrier of energy \(1\) at each of \(x=\pm1\), extending from the initial cut to the final cut. Initialize both stationary momenta at zero. At each reversal, let the right carrier acquire momentum \(+2\) and the left carrier acquire momentum \(-2\), exactly absorbing the respective light momentum residuals.

Every interior event now conserves four-momentum. All stationary auxiliary contributions to \(A\) vanish. Nevertheless,

\[
M=4,\qquad t=2k,\qquad L=4k,\qquad C=4k,\qquad A=0,\qquad B=4k.
\]

For \(k>2\), both \(B\le 2RM\) and \(L\le 2RM\) fail. The outgoing stationary flows \((1,\pm2k)\) violate precisely the omitted causal boundary condition.

Theorem 1 survives this counterexample because its actual hypotheses exclude it.

**Fix:** State the causal net-flow conditions explicitly in the abstract and every independent summary of the ledger theorem. Preserve the distinction between causal cuts and individually causal edges.

### P0 — Theorem 3 asserts a false radius bound

**Location:** `main.tex`, Theorem 3(3) and its proof, `pdf_text.txt`, corresponding arbitrary-radius witness and test.

The statement says that the bridged construction:

> “keeps every vertex inside \([-s,s]\subseteq[-R,R]\)”

The proof repeats:

> “keeps every vertex within \(|\mathbf{x}_v|\le s\le R\)”

The construction explicitly places its initial and final vertices at \(\pm R\). Whenever \(s<R\), the assertion about every vertex is false.

The companion test itself supplies a counterexample. In `test_finite_radius_caps_and_growing_energy`, the arbitrary construction uses

\[
R=\frac32,\qquad t=11,\qquad M=5.
\]

The engine chooses

\[
\ell=8,\qquad k=3,\qquad s=\frac43.
\]

The outer vertices have squared radius \(9/4\), exceeding \(s^2=16/9\).

The actual construction still fits inside radius \(R\), and its sharpness calculation remains correct:

\[
L=35,\qquad C=20,\qquad A=-20,\qquad B=15,
\]
\[
2L=70=Mt+2RM.
\]

The code checks `all_vertices_within_R`, which is the correct weaker conclusion.

**Fix:** Restrict the \(s\)-radius assertion to the bridge vertices. State that all vertices of the complete construction lie within radius \(R\). Add a regression test explicitly distinguishing the two radii.

### P0 — Arbitrarily large dark-index evaluation is numerically false

**Location:** `model/engine.py`, `two_arm_intensity_dark_reduced` and `dark_train_comparison`. See also `tests/test_model.py`, `test_dark_trains_indexing_and_reversible_drift`.

The documentation claims numerical evaluation is:

> “valid for arbitrarily large n”

The implementation computes:

```python
shift = (odd_idx * delta) % 2.0
```

The integer is converted to binary floating point before modular reduction. This loses the parity information the routine is intended to preserve.

Take the valid arguments

\[
j=2^{54}-1,\qquad \delta=1,\qquad b=1,\qquad h=0.
\]

Exactly, \(j\) is odd, so

\[
I=\frac{1-\cos(j\pi)}8=\frac14.
\]

Binary64 rounds \(j\) to \(2^{54}\) in multiplication by `1.0`. The computed remainder is zero, giving intensity zero.

There is a second limitation. `dark_train_comparison` explicitly computes `idx * a` and `f_ref / idx`. These operations cannot represent arbitrarily large indices and radii, even when nominal darkness is established correctly by integer parity.

The supplied eight-turn table is unaffected. The sixteen-turn test does not exercise the demonstrated failure.

**Fix:** Perform modular reduction with exact integer arithmetic on the numerator and denominator of the fractional perturbation before converting the bounded remainder to floating point. Preserve symbolic or rational representations for large schedule indices. Alternatively, document and enforce a supported numerical range. Add tests beyond the integer precision limit.

### P1 — The physical meaning of the ledger is broader in some prose than in its definitions

**Location:** `main.tex`, abstract, Definitions 1–2, title, §7.

Definition 2 correctly admits:

> “Without individual causality, \(c_e\in\mathbb R\) is unrestricted and \(L,C\) are signed algebraic quantities”

The abstract calls \(L\):

> “the integrated lightlike energy-time”

and describes the consequence as:

> “excluding persistent light at fixed \((M,R)\)”

The mathematical conclusion is exact for the signed quantity \(L\). Interpreting it as accumulated physical light energy requires positive-energy, forward-transport conditions on the designated light edges, or an equivalent physical accounting assumption.

Likewise, \(M\) is defined by net boundary flow. Complete physical accounting is a premise about how a physical system is represented by the web.

The title is defensible as shorthand for the technically defined ordinary class. The manuscript should make the operational meaning of persistent confinement explicit at first use.

**Fix:** Define persistent positive light energy by a positive lower bound on \(L/t\), identify when \(L\) has that physical interpretation, and distinguish boundary localization from localization of the complete web.

### P1 — Strip rigidity and endpoint dynamics have different premises

**Location:** `main.tex`, abstract, Table 1, §§4.1–4.2, Figure 3 caption.

The abstract describes a strip that:

> “rigidifies uniquely to uniform tension \(e=-p=f=m/D\) and \(j=0\), driving a kick-free yo-yo orbit”

Theorem 7 assumes the diamond area and integrated strip budgets. Theorem 8 separately assumes:

> “center-cut energy balance \(E(t)+fX(t)=m/2\), impulse balance \(P(t)-m/2=-ft\), and the null-tip condition \(E(t)=|P(t)|\)”

The interface argument alone establishes none of those endpoint conditions. Theorem 7 also begins with a specified diamond of duration \(D\), whereas Theorem 8 determines \(D\) from a granted \(f\).

There is no circular mathematical proof when these are treated as separate conditional results. The compressed presentation obscures their logical independence.

The description of Table 1 as giving “exact premises” is therefore too strong.

**Fix:** State the endpoint balances and initialization separately in the abstract and scope table. Explain that the two propositions give mutually consistent conditional descriptions. Neither proposition derives the physical origin of traction.

### P1 — The discussion overstates the exhaustiveness of the alternatives

**Location:** `main.tex`, §7, items 1–3.

Item 1 says the dynamics must supply negative auxiliary moment:

> “or exit the flat finite-web class via genuinely dynamical spacetime geometry.”

The discussion elsewhere explicitly leaves continuum fields open. Flat continuum descriptions and other departures from finite-web assumptions also fall outside the theorem. Dynamical curvature is one possible departure.

Item 2 says generation of the strip profile:

> “cannot arise from closed row-unitary holdings”

Theorem 11 establishes the narrower assertion:

> “Closed row-unitary holdings cannot fund an external strip”

The distinction matters. For example, put \(s(t)=S(t)/m\) and consider the enlarged holding

\[
H(t)=\sqrt m
\begin{pmatrix}
\sqrt{1-s(t)}\,I_2\\
\sqrt{s(t)}\,I_2
\end{pmatrix}.
\]

It has \(H(t)^\dagger H(t)=mI_2\) at every time. Two independent row rotations implement this redistribution, and the lower pair of rows carries energy \(ms(t)=S(t)\). This construction uses nonsmooth, time-dependent rotations and supplies no axial stress mechanism. It illustrates exactly why the external-sector qualification is indispensable.

Item 3 states that a physical law enforcing the floor:

> “would need to break pinch decoupling”

A constitutive restriction independently permitting \(f_n\in[c,2c]\) at each pinch enforces bounded radii and divergent elapsed time without any dependence on the preceding tension. A restriction on admissible tensions is necessary. Inter-excursion memory or junction coupling has not been proved necessary.

**Fix:** Qualify the alternatives by the precise failed hypothesis. Preserve the external-strip qualification throughout. Distinguish restricting the admissible tension set from coupling successive excursions.

### P1 — The numerical verifier has significant coverage gaps

**Location:** `check_paper.py`, `model/results.py`, `model/engine.py`, `tests/test_model.py`, `tests/test_mutations.py`.

The existing mutation tests are useful. Several substantive changes can nevertheless pass the verifier.

- `required_formulas` counts literal substrings throughout the manuscript. An intact occurrence in prose can mask a corrupted occurrence in a theorem when the minimum count remains satisfied.
- The reversed-inequality guards recognize only five exact character strings. Equivalent LaTeX spacing and command variants can evade them.
- The inline verifier checks nine selected outputs. It does not independently bind all the quoted input values, including \(q\), \(\varepsilon\), the test mass, the physical widths, the drift ratio and the cycle count.
- The bare and zero-relay web labels are checked by substring. Their printed half-duration can change without detection.
- The web evaluator checks the ordinary bound under `ordinary`, but does not separately assert it whenever the broader condition `A >= 0` holds.
- `evaluate_web` computes `rays_valid`, maximum vertex radius and complete-web localization. `_serialize_web` omits these fields from both stored datasets.
- The TikZ spike checks round the horizontal coordinate to select a turn. They do not enforce the actual expected abscissa sequence, distinctness or coverage. Repeated points can satisfy the minimum count.

These limitations do not demonstrate corruption in the supplied tables. They constrain the evidential value of a successful verifier run.

**Fix:** Check labeled theorem blocks, enforce expected parameter values and abscissae, require exact witness labels and valid Boolean tokens, serialize validity and localization fields, and add mixed-sign auxiliary-moment tests.

### P1 — Additional numerical domain limitations are undocumented

**Location:** `model/engine.py`, `holding_cut_analysis`, `nonsmooth_unitary_loophole`, `witness_finite_radius_ordinary_cap`.

The contact routine describes an “exact cross-cut probability” while evaluating complex binary floating-point Gram matrices. Positive mathematical mass does not guarantee successful evaluation.

For example, take

\[
H=\begin{pmatrix}1&1\\0&2^{-30}\end{pmatrix}
\]

and split the two rows. The exact determinant of \(H^\dagger H\) is \(2^{-60}>0\), and the exact cross probability is \(1\). Binary64 rounds the Gram entry \(1+2^{-60}\) to \(1\), making the computed Gram determinant zero. The absolute tolerance in the Cauchy–Binet check can accept this discrepancy, after which the formula divides by zero.

The nonsmooth readout routine similarly evaluates `acos(cos(...))` near an endpoint. With \(t=10^{-10}\), \(D=f=1\), the cosine rounds to one, so the computed readout vanishes while the target is \(2\times10^{-10}\). The routine's assertion fails.

Finally, the ordinary-cap helper accepts \(R=0\) with positive duration but creates nonzero designated light flows on zero displacements. Those flows fail Definition 2. Its ledger assertions are then skipped because `rays_valid` is false.

**Fix:** Document the supported numerical domains, use scale-sensitive and conditioning-aware determinant calculations, provide an endpoint-stable angular readout, and implement the separate stationary \(R=0\) construction given in the manuscript.

### P1 — The optical summary omits the actual perturbation parameters

**Location:** `main.tex`, §8, marked inline summary. Compare `model/results.py`, `additive_test`.

The manuscript reports:

> “a shared additive perturbation gives identical response \(6.812\times10^{-7}\)”

The actual calculation uses all three changes simultaneously,

\[
u=10^{-4},\qquad b=1+10^{-4},\qquad h=10^{-4}.
\]

The timing-only result in `model/results.json` is approximately \(6.400\times10^{-7}\). The combined result is approximately \(6.812493\times10^{-7}\).

The printed number is correctly rounded, but its inputs cannot be determined uniquely from the manuscript summary.

**Fix:** State \(u,b,h\) explicitly for both the imbalance-only and combined examples.

### P1 — Provenance summaries incompletely describe the assumptions

**Location:** `README.md`, `model/results.py`, `model/results.json`, `model/fixtures.json`.

The three provenance categories are present and generally used honestly. The following details warrant correction.

- The README identifies the symmetric directed orientation convention among imported inputs. The substantially stronger joint mass-blind kernel should be listed explicitly there.
- The JSON statement that “Theorem 4(3) assumes the center frame” describes only the reduced formula and lower bound. The first formula of that part is valid in a general frame.
- The endpoint balances, null-tip condition and repeated fixed-mass initialization deserve explicit entries in `[Assumed]`. They are indispensable to Theorems 8 and 10.
- The summary of Theorems 11–13 understates the mathematical scope of Theorem 11, which permits any finite holding, and the norm-differentiability result of Theorem 13, which also applies in infinite-dimensional Hilbert spaces.

**Fix:** Make the provenance entries correspond to the individual theorem premises. Keep the calculated witnesses and imported physical assumptions separate.

### P2 — Several precision and presentation issues

**Locations:** `main.tex`, §§1, 4–6, `model/engine.py`, `tests/test_model.py`.

- State the action-unit convention, such as \(\hbar=1\), if \(m\) and the physical coordinates have their usual dimensions. Setting \(c=1\) alone does not make \(m^2r=mX_{\max}\) dimensionless.
- Define \(W\) operationally or explicitly identify it as an undefined imported calibration variable.
- Restrict the physical right-tip solution in Theorem 8(1) to the first excursion. The algebraic expression for \(X(t)\) becomes negative beyond \(D\).
- The table's \(O(t^2)\) onset follows immediately from right differentiability and empty occupation. Adding the one-line norm expansion would establish the advertised order explicitly.
- The docstring for `finite_hermitian_continuous_max_gap` extends the expression \(\lvert2x-\sin^2(\pi x)\rvert\) to the whole unit interval. The full-interval expression requires \(2\min(x,1-x)\).
- The repeated-diamond test comment says “strictly inside” radius \(R=s\). Its tips attain equality.
- The drift helper's argument-dependent assertion \(2<\lambda^{\mathrm{steps}}<3\) is specific to the selected witness. Document that restriction or move the assertion into the witness test.

## 4. What is solid

### 4.1 Independent reconstruction of the finite-web theorem

For a finite directed multigraph with the manuscript's incoming-minus-outgoing convention,

\[
\sum_e\beta(p_e,x_{\tau(e)}-x_{s(e)})
=\sum_v\beta(b_v,x_v).
\]

This follows by expanding each edge exactly once at its target and once with negative sign at its source. Interior conservation removes all interior terms. No continuity, integrability or limiting assumption is needed.

For a designated null proportional light edge,

\[
\mathbf p_e\cdot\Delta\mathbf x_e
=c_e|\Delta\mathbf x_e|^2
=c_e(\Delta x_e^0)^2
=p_e^0\Delta x_e^0.
\]

The equality holds even for signed \(c_e\).

Using the time-component bilinear form gives

\[
L+C=t\sum_{v\in V_{\rm out}}b_v^0=Mt.
\]

Using the Euclidean spatial bilinear form gives

\[
L+A=B.
\]

The sign of the incoming boundary term is correct because \(b_v\) is defined as incoming minus outgoing flow. Causality of \(-b_v\) on the initial cut and \(b_v\) on the final cut implies

\[
|B|
\le R\sum_{\rm in}(-b_v^0)+R\sum_{\rm out}b_v^0
=2RM.
\]

The accumulated negative moment satisfies

\[
N\ge -A=L-B\ge L-2RM.
\]

For any real \(\kappa\) with \(A\ge-\kappa C\),

\[
2RM\ge L+A
\ge L-\kappa(Mt-L)
=(1+\kappa)L-\kappa Mt.
\]

Therefore,

\[
(1+\kappa)L\le\kappa Mt+2RM.
\]

The fraction ceiling additionally requires \(1+\kappa>0\), \(Mt>0\) and \(C\ge0\), exactly as stated.

For individually causal edges,

\[
|\mathbf p_e\cdot\Delta\mathbf x_e|
\le|\mathbf p_e|\,|\Delta\mathbf x_e|
\le p_e^0\Delta x_e^0.
\]

Summation over auxiliary edges yields \(A\ge-C\), hence

\[
2L\le Mt+2RM,\qquad C\ge Mt/2-RM.
\]

All signs, factors and inequality directions check.

The center-frame calibrated substitution in Theorem 1(5) is also correct given its additional premises \(\mathbf P_{\rm tot}=0\), \(t=TM\) and the imported mass identity.

### 4.2 Bundle closure and counterflow

For a common displacement \(d\), bundle compatibility gives

\[
d^0\mathbf P\cdot\mathbf d=E|\mathbf d|^2.
\]

The proof correctly handles \(d^0=0\) separately. For a positive-duration bundle without designated light, its spatial contraction is nonnegative. If the bundle contains a designated light edge, the displacement is null, so the contraction is \(Ed^0\), which dominates its light contribution because each energy is nonnegative.

Thus the summed bundle estimates give \(L\le B\le2RM\). There is no hidden requirement that all members share the same starting position.

In the counterflow diamond, each leg carries combined four-flow \((2,0)\) in axial coordinates. Each internal vertex receives and emits that same flow. Each light leg contributes \(s\) to \(L\), and each auxiliary leg contributes \(s\) to \(C\) and \(-s\) to \(A\). Consequently,

\[
M=4,\qquad t=2s,\qquad L=C=4s,\qquad A=-4s.
\]

The repetition and the finite-radius cap calculations are correct, subject to the geometric correction in Section 3.

The counterflow carrier has momentum opposite to its assigned null displacement. Separate cone membership indeed permits this. The example demonstrates the weakness of that algebraic admissibility condition. Its physical implementability remains open.

The continuum stress comparison is also arithmetically sound. An auxiliary density \(u/3\) with three pressures \(-u/3\) has spatial stress trace \(-u\), giving the stated ratio \(\kappa=3\) and auxiliary energy fraction \(1/4\).

### 4.3 Independent reconstruction of the contact law

For a finite holding with \(\det G=M^2>0\), Cauchy–Binet partitions the sum of squared minors into the two within-group terms and the cross-group term:

\[
M^2P_\times=\det(G_1+G_2)-\det G_1-\det G_2.
\]

Using the Pauli determinant formula,

\[
\begin{aligned}
M^2P_\times
&=(E_1+E_2)^2-|\mathbf p_1+\mathbf p_2|^2\\
&\quad-E_1^2+|\mathbf p_1|^2-E_2^2+|\mathbf p_2|^2\\
&=2E_1E_2-2\mathbf p_1\cdot\mathbf p_2.
\end{aligned}
\]

This is exactly Eq. (13). In the center frame, \(\mathbf p_2=-\mathbf p_1\), giving

\[
P_\times=\frac{2E_1E_2+2|\mathbf p_1|^2}{M^2}.
\]

The factor of two, denominator and momentum signs are correct. The equality characterization follows immediately.

The three reported center-frame examples at \(M=2\) give

| Group data | Recalculated \(P_\times\) |
|---|---:|
| \(E_1=E_2=1,\ |\mathbf p_1|=0\) | \(2/4=0.5\) |
| \(E_1=E_2=1,\ |\mathbf p_1|=0.6\) | \(2.72/4=0.68\) |
| \(E_1=0.5,\ E_2=1.5,\ |\mathbf p_1|=0\) | \(1.5/4=0.375\) |

These agree with the manuscript and both JSON files.

The rank argument for cross-site positivity is complete. The convex-mixture conclusion requires nonnegative normalized branch weights with positive weight on a split branch. The assumed convex probability mixing supplies that condition.

### 4.4 Passive histories and optical margin

The passive theorem follows by multiplying the common conditional transition kernels along each finite history. Positive determinant is preserved by swaps. The writing table is determined by its common initial value and the history.

The direction-bit correlation example is valid because \(b\oplus d\) reveals the mass class even though both individual bits have fair marginals. The code implements this distinction correctly.

For a nominally dark point, the intensity difference from the threshold is

\[
I-\frac18
=-\frac{b}{4(1+b^2)}
\cos(2qr_n\delta+h).
\]

For \(b>0\), its sign is controlled exactly by the cosine. The manuscript's choice

\[
\varepsilon=\frac{\pi}{4(2Bq+1)}
\]

keeps the phase magnitude at most \(\pi/4\) whenever \(r_n\le B\).

For an unbounded schedule one can choose \(r_n>\pi/(2q\varepsilon)\), followed by

\[
\delta=\frac{\pi}{2qr_n}<\varepsilon.
\]

At \(b=1,h=0\), the phase shift is \(\pi\) and the intensity reaches \(1/4\). Both directions hold, including the strict inequality and the quantification over every positive arm ratio.

At turn eight of the escaping schedule,

\[
I_{\rm fix}
=\frac{1-\cos(\pi/255)}8
\approx9.48624\times10^{-6},
\]

in agreement with the text, Table 3 and stored results.

### 4.5 Independent reconstruction of strip rigidity and dynamics

For the stated finite tiling,

\[
0=\sum_i w_i(e_i+p_i)
\ge 2\sum_iw_i|j_i|\ge0.
\]

Since every weight is positive and every \(e_i+p_i\) is nonnegative, each cell satisfies \(e_i+p_i=0\) and \(j_i=0\).

Flux matching then reduces to

\[
a(e_i-e_k)=0,\qquad -b(e_i-e_k)=0.
\]

A nonzero normal suffices, including a null normal. Connectivity propagates equality through the entire tiling. The common density is

\[
e=\frac{mD/2}{D^2/2}=\frac mD.
\]

The rigidity proof is complete.

For the free-boundary problem, write

\[
P(t)=\frac m2-ft,\qquad
E(t)=\left|\frac m2-ft\right|.
\]

Energy balance determines

\[
X(t)=\frac{m/2-|m/2-ft|}{f}.
\]

On the outward leg this is \(t\). On the inward leg it is \(m/f-t\). The first return therefore occurs at \(D=m/f\), with maximum radius \(D/2\).

For the integrated budget,

\[
\int_0^D X(t)\,dt
=2\int_0^{D/2}t\,dt
=\frac{D^2}{4}.
\]

Hence

\[
\int_0^D S(t)\,dt
=2f\frac{D^2}{4}
=\frac{mD}{2}.
\]

The signed force moment is \(-2fX\). Its inward magnitude is \(2fX=S\). This confirms the sign convention in the payment calculation.

An independent virial check gives, away from the fold,

\[
\frac{d}{dt}(2PX)=2E-2fX.
\]

The product \(PX\) is continuous and piecewise differentiable, vanishing at both ends of the excursion. Integration gives

\[
\int_0^D2E\,dt=\int_0^D2fX\,dt=\frac{mD}{2}.
\]

Together with \(\int S\,dt=mD/2\), this yields the reported \(mD=Tm^2\).

All signs and factors hold. The fold has zero endpoint energy and momentum. The manuscript appropriately acknowledges the unresolved microscopic interpretation of that event.

### 4.6 Pinches, initialized trains and drift

At collapse the strip stores zero energy, and the two incoming endpoint momenta can be matched to the outgoing opposite-side endpoints. Any new positive tension is consistent with those matching data.

For the assumed action,

\[
mu+m(T_{\rm tot}-u)=mT_{\rm tot}.
\]

The zero derivative follows exactly. This calculation establishes degeneracy of the specified reduced action.

For initialized trains,

\[
f_nD_{n+1}=m,\qquad D_{n+1}=2mr_{n+1}
\]

give

\[
r_{n+1}=\frac1{2f_n}.
\]

The uniform-floor equivalence follows directly. Using one common mass is essential when translating this result to physical radius \(mr_{n+1}\).

The escaping dark sequence has cumulative duration

\[
D_{\rm ref}\sum_{k=1}^{n}(2^k-1)
=(2^{n+1}-2-n)D_{\rm ref}.
\]

The geometric drift map is reversible under the stated involution, and \(\lambda>1\) yields escape. This drift example does not generally preserve exact darkness, and the theorem does not require it to do so.

The finite-time accumulation qualification is correct because the full elapsed duration is \(m\sum_n1/f_n\).

### 4.7 Microscopic obstructions and continuous extremum

Theorem 11 is an exact Gram-matrix invariance calculation under left-unitary updates.

Theorem 12 correctly applies real-analytic continuation on the connected domain \(\mathbb R\). The contradiction at \(t_*=(-1-b)/k\) has the correct sign. Nonnegativity is sufficient, although stronger than necessary in finite dimensions, where continuity on the compact unitary group already bounds the readout.

For Theorem 13, right differentiability and empty occupation imply

\[
\psi(t)=t\psi'(0^+)+o(t),
\qquad
\|\psi(t)\|^2=t^2\|\psi'(0^+)\|^2+o(t^2).
\]

The initial slope therefore vanishes. The incompatible one-sided fold slopes are \(+2f\) and \(-2f\). Both obstructions are sound.

I independently checked the continuous two-level mismatch. On \(0\le x\le1/2\), set

\[
g(x)=2x-\sin^2(\pi x).
\]

Then

\[
g'(x)=2-\pi\sin(2\pi x).
\]

Its two critical points are

\[
x_*=\frac{\arcsin(2/\pi)}{2\pi},
\qquad \frac12-x_*.
\]

The endpoints give zero, and \(g(1/2-x)=-g(x)\). Reflection about \(1/2\) covers the second half of the full profile. The global absolute maximum is therefore

\[
\frac{\arcsin(2/\pi)}{\pi}
-\frac{1-\sqrt{1-4/\pi^2}}2
\approx0.1052568312.
\]

The stored grid maximum \(0.1045084972\) is correctly distinguished from the continuous maximum.

The clipped inverse-cosine readout and discrete cyclic-shift examples are mathematically valid. For the continuous translation example, translating the indicator of \([0,D/2]\) into the observation interval \([D/2,D]\) gives overlap length \(\min(t,D-t)\) for \(0\le t\le D\). Its squared \(L^2\) displacement under a sufficiently small translation is \(2|t|\), preventing strong differentiability.

### 4.8 Companion and manuscript consistency

I inspected every supplied source, including both manuscript representations, packaging files, engine, generator, verifier, stored outputs, fixtures and tests.

The following quantities agree by static comparison and independent arithmetic.

| Material | Finding |
|---|---|
| Table 2 | All seven printed web ledger rows agree with the stored results and witness constructions. |
| Table 3 | All eight indices, tension ratios, cumulative durations and displayed intensities agree at printed precision. |
| Table 4 | All five smooth-onset rows agree with \(4z/(1+z^2)^2\) and the stated upper bound. |
| Rational yo-yo cells | The three tractions and budgets agree with \(f=m/(2X_{\max})\) and \(mD\). |
| Reversible drift | The stored gain \(2.7179500811896657\) rounds correctly to \(2.7180\). |
| Optical summary | The reported values agree with the actual combined inputs used in the generator. |
| Hermitian mismatch | Exact extremum formula, stored continuous maximum, separate grid maximum and printed rounding agree. |
| Test inventory | The supplied files contain fourteen model tests and twelve mutation tests, consistent with the stored count of twenty-six. |

I found no numerical mismatch in the three published numerical tables.

The manuscript names Cauchy–Binet, Lagrange's identity and the real-analytic identity theorem. It expressly attributes the historical stress-balance and yo-yo constructions. I found no clear instance in the supplied material of a standard result being falsely presented as an original discovery.

## 5. Confidence

The probabilities below concern the claims with their stated conditional scope. For the physical identifications, the probability is a subjective assessment under severe evidential uncertainty.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 0.50 | The physical calibration and measurement identifications are imported and empirically unevaluated here. |
| C2 | 1.00 | The specified model premises are explicitly adopted. This assesses their status as premises. |
| C3 | 0.9999 | Direct finite-sum reconstruction establishes the theorem under its full hypotheses. |
| C4 | 0.999 | Explicit constructions establish sharpness and confined repetition. The separate all-vertices-within-\(s\) assertion is false. |
| C5 | 0.9999 | The result follows from rank and a direct determinant expansion. |
| C6 | 0.9999 | Common joint kernels and common deterministic updates force identical passive-history laws. |
| C7 | 0.9999 | Both directions reduce to elementary cosine phase inequalities. |
| C8 | 0.9999 | Positive weights, exact saturation and connected flux matching force the result cell by cell. |
| C9 | 0.9999 | Independent trajectory, conservation and integral calculations agree. |
| C10 | 0.9999 | The characterization, action derivative, reciprocal floor and drift calculations are exact. |
| C11 | 0.9999 | Gram invariance, real-analytic continuation and elementary differentiability establish the respective obstructions. |
| C12 | 0.999 | The extremum and explicit mathematical escape examples can be independently reconstructed. |

For completeness, my probability that the literal universal boundary estimate in the abstract holds without causal cuts is **0.00**. The probability that the complete capped construction always lies within radius \(s\) is **0.00**. The probability that the present floating-point implementation is valid for arbitrarily large dark indices is **0.00**.

**Overall confidence: 0.98.** This is my probability that the central conditional mathematical results and published numerical tables remain valid after the identified scope and geometric corrections. It does not include empirical validity of the imported physical model or unrestricted correctness of the companion software.

## 6. What would change my mind

### Toward acceptance without qualification

- Correct the omitted causal-cut hypothesis in the abstract and the false radius claim in Theorem 3.
- Distinguish the separate assumptions underlying strip rigidity, endpoint dynamics and pinch continuation in the scope table and discussion.
- Correct or explicitly restrict the numerical implementation's large-index and conditioning-sensitive behavior.
- Supply a clean reproduction run with the added boundary, geometric, large-index and conditioning regression tests.
- For a stronger physical conclusion, derive or independently validate the proposed energy-momentum identifications, contact kernel, strip budgets and traction-selection mechanism. Demonstrate how the physical model transfers recoil and preserves information through the zero-energy fold.

### Toward rejection

- A conserved web satisfying the actual causal-cut and ordinary hypotheses that exceeds \(2RM\).
- A positive-area connected tiling satisfying all three hypotheses of Theorem 7 that nevertheless admits a nonuniform state.
- A finite globally analytic nonnegative unitary readout reproducing a nonconstant affine interval while satisfying all hypotheses of Theorem 12.
- A reproducible discrepancy between the supplied source computations and any reported central numerical table.
- Evidence that the claimed imported physical premises are absent from, or contradicted by, the cited sources would substantially weaken the proposed physical interpretation, although the independent conditional mathematics would remain assessable.

## 7. Not checked

- **Execution and integrity.** No execution tools were available. I could not run `reproduce.py`, execute the twenty-six tests, regenerate the JSON files, recompute the SHA-256 digests or verify byte-for-byte provenance. The stored test report is evidence of a claimed run. Independent confirmation requires the original files and a supported Python interpreter.
- **PDF rendering.** I inspected the supplied extracted PDF text against `main.tex`. I could not inspect the rendered equations, typography, figure geometry or font fallback. That would require the PDF itself or a LuaLaTeX compilation.
- **External references.** The bibliography contains entries for all cited works, and I found no unresolved citation key in the supplied manuscript. I could not verify DOI resolution, bibliographic accuracy, priority, or whether the cited preprints establish the imported identities and joint kernel. Those checks require the referenced texts.
- **Physical applicability.** No experimental data, calibrated apparatus description, independently derived microscopic stress carrier or dynamical tension-selection law was supplied.
- **Generality of computation.** The static audit establishes several numerical boundary failures and checks the published examples. It does not exhaust all inputs, platforms or floating-point implementations.
- **Internal references and branding.** I found no evident Lean, proof-assistant or AI-generation references in the manuscript. The package contains institutional style names, an optional brand asset path, a release-repository referee reference and a fixture slug. No list of forbidden brand strings was supplied, so compliance with an unspecified blacklist cannot be determined.
