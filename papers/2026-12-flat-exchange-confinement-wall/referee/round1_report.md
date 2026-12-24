<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:34:46.258209+00:00, input_sha256=d06027b8c41ec1e5a1643542bd4b02095defd3724811dffefd7dcd522f88458b -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The finite-web conservation identities, conditional transport bounds, optical perturbation theorem, conditional strip rigidity theorem, and microscopic differentiability obstructions are mathematically sound. The manuscript does not establish the general impossibility of flat-web light confinement advertised by its title. The most important defect is that the definition of a valid fixed-mass train omits the initial energy and momentum conditions needed for its central characterization theorem, making the stated characterization and tension-floor equivalence false. There are also explicit discrepancies between the mathematical definitions, numerical tables, and claimed computational verification. Much of the mathematics is recoverable through precise changes to the hypotheses, conclusions, and numerical reporting.

## 2. Claims

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Operational incompatibility determines physical invariant mass, and the native optical response determines a physically meaningful first-dark scale. | IDENTIFIED | Introduction, conventions, Eq. `native-response` | The mass calibration and optical response are imported from two unavailable preprints. The first zero follows algebraically once the response is granted. The physical identification remains unverified. Independent mass measurements and optical response measurements as functions of calibrated flight parameter would test it. |
| 2 | Finite conserved webs satisfy exact energy-time and spatial-moment identities, conditional upper bounds, and sharpness examples. | PROVED | Lemma 1, Theorems 1–3 | Requires finite sets, interior four-flow conservation, disjoint simultaneous cuts with future-causal signed boundary flows inside radius \(R\), and designated null proportional light edges. The stress-ratio bound additionally requires \(A\ge-\kappa C\). The ordinary bound requires \(A\ge0\), or individual causality and the stated compatible bundle partition. The separate-cone result requires future-causal displacement and momentum on every edge. The proofs work under these conditions. |
| 3 | Flat exchange webs cannot confine light. | ARGUED | Title, abstract, discussion | False without additional transport restrictions. The manuscript's own counterflow construction can be repeated indefinitely inside a fixed positive radius with fixed total energy and sustained light occupation. |
| 4 | The determinant contact law forces positive probability of separated contact and gives an exact center-frame cross-cut formula. | PROVED | Theorem 4 | Requires a finite two-column complex holding of rank two, the specified normalized determinant law, and separated occupied sites for the positivity conclusion. The displayed cut formula requires vanishing total spatial momentum. The branch assertion additionally assumes convex probability mixing. The formula is correct. The scope table and minimum-attainment language require qualification. |
| 5 | Passive two-account histories cannot distinguish positive masses, although full swaps preserve distinct readings. | ASSUMED / PROVED | Theorem 5 and preceding paragraph | Mass-independent directed selection, mass-independent writing-table updates, and a common initial book supply the passive-blindness premise. These are imported or asserted. Conditional on identical passive histories, the decision-rule impossibility is proved. Full swaps preserve inequality by permutation. |
| 6 | Bounded nominally dark schedules are exactly those admitting a uniform fractional timing and phase margin. | PROVED | Theorem 6 | Requires fixed \(q>0\), the stated two-arm diagnostic, nominal darkness at every positive-index turn, \(r_0=0\), nonnegative flight parameters, arbitrary \(b>0\), and the strict threshold \(I<1/8\). The proof is complete. The margin is diagnostic and supplies no restoring dynamics. |
| 7 | A connected axial strip rigidifies uniquely to constant tension \(m/D\). | PROVED | Theorem 7 | Requires \(m,D>0\), finitely many positive-area constant-state cells totaling \(D^2/2\), zero transverse stresses, both exact integrated budgets, pointwise axial null inequalities, and connectivity through nonzero normal covectors satisfying both flux equations. The integrated budgets carry the saturation step. The abstract omits them. |
| 8 | Constant traction and null endpoint balance give a unique triangular yo-yo trajectory and equal integrated contributions to the virial budget. | PROVED / ARGUED | Theorem 8 | The forward solution follows for \(m,f>0\), the specified center-cut energy and impulse equations, and \(E=|P|\), up to the first return. The integral identities are correct. The separately stated converse lacks sufficient explicit trajectory and endpoint hypotheses. |
| 9 | A zero-width pinch permits arbitrary next tension, and the additive reduced action leaves the meeting time undetermined. | PROVED | Theorem 9 | Requires fixed \(m>0\), consecutive balanced diamonds with \(fD=m\), the stated exchange of endpoint momenta, and an additive on-shell action \(\mathcal A(m,D)=mD\) without a junction term. The conclusion holds for this matching prescription. The action form is assumed and carries the timing result. |
| 10 | Valid fixed-mass trains are characterized by \(2f_nr_{n+1}=1\), giving a tension-floor equivalence, dark escaping trains, and reversible drift. | ARGUED, with partial proofs | Definition preceding Theorem 10, Theorem 10 | The characterization and floor theorem fail under the written definition. The explicit periodic, escaping, and multiplicative examples work with properly initialized cells. The reversibility calculation is correct. |
| 11 | Closed unitary holdings cannot fund an additional positive strip, and fixed analytic finite-generator readouts or differentiable empty channels cannot reproduce the specified ramp. | PROVED | Theorems 11–13, Corollary 1 | Requires the stated complete holding energy, row-unitary updates, or a finite time-independent Hermitian generator with fixed globally real-analytic readout nonnegative on unitaries. The onset result requires norm right-differentiability and empty occupation, with fixed finite weights for sums. The fold result requires midpoint differentiability. All three arguments are valid within their domains. |
| 12 | The companion package reproduces and checks every reported numerical result, equation, plotted curve, and provenance classification. | ARGUED | Verification section, `README.md`, `reproduce.py`, `check_paper.py` | Substantial finite-witness verification is implemented. The universal verification claim is false. The checker accepts significant semantic errors, and the supplied distribution lacks files required by its advertised reproduction command. |

## 3. Problems

### P0 — Stop-ship

#### P0.1. The valid-train definition does not enforce the declared mass

**Location:** `main.tex`, definition immediately preceding Theorem 10, Theorem 10(1) and (3).

The definition requires a solution satisfying the cut law and reversed return. It never requires
\[
E_n(0)=P_n(0)=m/2.
\]

The proof invokes Theorem 8(2), which explicitly requires those initial data.

This omission has a direct counterexample. Set \(m=1\), choose arbitrary \(r_{n+1}>0\) and \(f_n>0\), and write \(D=2r_{n+1}\). On each excursion define
\[
X(t)=\min(t,D-t),\qquad
E(t)=f_n(D/2-X(t)),\qquad
P(t)=f_n(D/2-t).
\]

Then
\[
E(t)=|P(t)|,\qquad
E(t)+f_n(X(t)-x)=f_n(D/2-x),
\]
and
\[
P(b)-P(a)=-f_n(b-a),\qquad P(D)=-E(D).
\]

These cells satisfy even the null-tip condition and the intended diamond geometry. They satisfy every explicit requirement of the train definition.

Choose \(f_n=1\) and \(r_{n+1}=n+1\). The tensions have a uniform positive floor, while the return parameters are unbounded. Also,
\[
2f_nr_{n+1}=2(n+1)\ne1.
\]

The actual initial energy in these cells is inconsistent with the declared mass, precisely because the definition neglects to enforce it.

**Fix:** Require the same initial tip data \(E_n(0)=P_n(0)=m/2\) on every excursion, together with explicit launch and return geometry and the null-tip condition. State whether the entire train must extend through arbitrarily large physical times. Reprove the characterization using that definition.

#### P0.2. The title's general impossibility claim is contradicted by an explicit confined family

**Location:** `main.tex`, title, Theorems 2–3, discussion.

The title reads:

> Why Flat Exchange Webs Cannot Confine Light

The actual ordinary-transport theorem says:

> If \(A \ge 0\) (in particular, if \(\mathcal W\) is ordinary), then \(L \le 2 R M\).

These statements have different scopes.

Take the counterflow diamond of Theorem 3 with \(s=R>0\), and concatenate \(k\) copies by identifying successive central endpoints. Every joining vertex conserves four-momentum. Every edge and event remains within the spatial ball of radius \(R\).

The resulting finite web has
\[
M=4,\quad t=2kR,\quad L=C=4kR,\quad A=-4kR,\quad B=0.
\]

Consequently,
\[
\frac Lt=2,\qquad \frac{L}{Mt}=\frac12
\]
for arbitrarily large \(k\).

This is a fixed-energy, spatially confined family of individually causal conserved flat webs with persistent positive light occupation. Its counterflow edges violate momentum-velocity compatibility, exactly as the manuscript acknowledges.

The introduction expressly disclaims a universal impossibility theorem. That qualification is scientifically appropriate and should govern the title.

**Fix:** Restrict the headline claim to ordinary transport or compatible coincident bundles. State explicitly that separate causality and conservation alone permit the confined counterflow family.

#### P0.3. The dark-train table uses the wrong tension index

**Location:** `main.tex`, Theorem 10, Table `dark-trains`; `model/engine.py`, `dark_train_comparison`; `model/results.json`, `dark_trains`; `check_paper.py`.

The theorem defines
\[
2f_nr_{n+1}=1,\qquad
\frac{f_n^{\mathrm{esc}}}{f_0}=\frac1{2^{n+1}-1}.
\]

The table labels its third column \(f_n^{\mathrm{esc}}/f_0\), yet reports the values
\[
1,\quad \frac13,\quad \frac17,\quad\frac1{15},\dots
\]
starting at \(n=1\).

The actual discrepancy is:

| Turn \(n\) | Printed \(f_n/f_0\) | Theorem's \(f_n/f_0\) |
|---:|---:|---:|
| 1 | \(1\) | \(1/3\) |
| 2 | \(1/3\) | \(1/7\) |
| 3 | \(1/7\) | \(1/15\) |
| 8 | \(1/255\) | \(1/511\) |

The implementation computes `f_esc = f0 / idx` with `idx = 2**n - 1`. It is computing the tension used during excursion \(n\), which the theorem denotes by \(f_{n-1}\).

The checker reproduces this indexing discrepancy because it checks the numerical cells without checking the mathematical meaning of the column heading.

**Fix:** Relabel the column \(f_{n-1}^{\mathrm{esc}}/f_0\), consistently distinguish the first duration \(D_1\) from the reference scale called \(D_0\), and add a test relating every table row to the theorem's indexed recurrence.

#### P0.4. The reported maximum Hermitian mismatch is numerically false

**Location:** `main.tex`, Figure `yoyo` caption and verification summary; `model/results.py`, `max_hermitian_gap`; `model/results.json`, `hermitian_demo`.

The manuscript reports:

> the matched analytic two-level curve \(m\sin^2(\pi t / D)\) deviates from \(S(t)\) by a maximum of \(0.1045\,m\).

The code evaluates:

```python
hermitian_samples = [
    e.finite_hermitian_two_level_demo(k / 20.0, 1.0, 1.0)
    for k in range(21)
]
max_hermitian_gap = max(pt["abs_diff"] for pt in hermitian_samples)
```

This measures a maximum over 21 samples.

For the continuous maximum, put \(x=t/D\). On the first half-cycle the signed normalized discrepancy is
\[
h(x)=2x-\sin^2(\pi x).
\]
Its derivative is
\[
h'(x)=2-\pi\sin(2\pi x).
\]
The first interior maximum occurs at
\[
x_*=\frac{\arcsin(2/\pi)}{2\pi}.
\]
Substitution gives the absolute maximum over the full cycle,
\[
\max_{0\le x\le1}|h(x)|
=
\frac{\arcsin(2/\pi)}{\pi}
-\frac{1-\sqrt{1-4/\pi^2}}2
\approx0.1052568.
\]

Even the simple test point \(x=1/9\) gives approximately \(0.1052444\), exceeding the reported maximum.

**Fix:** Report \(0.1053m\) to four decimal places, or explicitly identify \(0.1045m\) as the sampled maximum on a grid with spacing \(D/20\). Update the checker and add an extremum test independent of the grid.

#### P0.5. The abstract omits the decisive hypotheses of strip rigidity

**Location:** `main.tex`, abstract, scope table, Theorem 7, Figure `yoyo` caption.

The abstract says:

> Under finite positive-area tiling, axial null inequalities \(e+p\ge2|j|\), and source-free interface flux matching, the strip rigidifies uniquely to uniform tension \(e=-p=f=m/D\) and \(j=0\).

The theorem additionally assumes
\[
\sum_iw_ie_i=mD/2,\qquad
\sum_iw_ip_i=-mD/2,
\]
as well as connectedness.

The proof's first step requires the sum of these two budgets to vanish. Without that equality, the claimed rigidity does not follow.

For example, a constant state on every cell with
\[
e=2m/D,\qquad j=0,\qquad p=-m/D
\]
obeys the axial null inequalities, matches every interface, and even has the indicated compensating traction magnitude \(m/D\). It fails the claimed energy-density conclusion.

**Fix:** Include both integrated budgets and connectivity in the abstract and the scope table. Describe the theorem as rigidity conditional on exact integrated saturation. The result does not derive the saturation budget from local null inequalities.

#### P0.6. The converse free-boundary theorem lacks sufficient explicit hypotheses

**Location:** `main.tex`, Theorem 8(2).

The converse claims:

> any solution \((E,P)\) satisfying [the cut law] on \([0,D]\) with \(E(0)=P(0)=m/2\) and reversed return ray \(P(D)=-E(D)\) forces \(fD=m\) and agrees identically with [the yo-yo solution].

The proof additionally uses \(X(D)=0\). It also needs either the null-tip relation throughout the interval or the already prescribed triangular geometry to establish uniqueness.

For instance, take \(m=2\), \(f=1\), \(D=2\), and set
\[
X(t)=\tfrac12\min(t,2-t),\qquad
E(t)=1-X(t),\qquad P(t)=1-t.
\]
Both cut equations hold exactly. The initial data and reversed return hold, and the strip launches and collapses at zero width. Nevertheless, \(X(1)=1/2\), whereas the asserted solution has \(X(1)=1\).

If the term “solution” implicitly includes a null tip and the full return geometry, the intended result is recoverable. The converse as written does not specify this.

**Fix:** State all trajectory, nullity, nonnegative-width, and endpoint conditions in the converse. Distinguish a free-boundary uniqueness theorem from an identity on a prescribed diamond.

#### P0.7. The claimed exhaustive list of microscopic escape mechanisms is incorrect

**Location:** `main.tex`, discussion, requirement 2.

The discussion says that the ramp mechanism

> must use infinite-mode non-differentiable transport, discrete-tick switching, a moving readout, or a different localization geometry.

There is a simple additional possibility within a finite time-independent unitary evolution. Take the scalar evolution
\[
U(t)=e^{-2\pi it/D}
\]
and use the fixed nonnegative readout on the unit circle
\[
\Phi(z)=\frac{fD}{\pi}\arccos(\operatorname{Re}z).
\]
Then, throughout \(0\le t\le D\),
\[
\Phi(U(t))=2f\min(t,D-t).
\]

This readout is fixed, finite-dimensional, and continuous. It fails the analyticity and differentiability requirements at the relevant points.

The construction supplies no physical strip or energy-conserving binding mechanism. It directly demonstrates that the stated escape list is incomplete.

**Fix:** Include fixed nonsmooth readouts explicitly and present all surviving mechanisms as examples. Any claim of exhaustive alternatives requires additional constitutive restrictions.

#### P0.8. The scope table states unconditional cross-cut positivity

**Location:** `main.tex`, Table `scope`, cross-cut row.

The table gives \(P_\times>0\) under the premise of a finite holding with positive total determinant. This does not suffice for an arbitrary partition.

Take
\[
H=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix},
\qquad S=\{3\}.
\]
Then \(H^\dagger H=I\), so \(M^2=1\), but all cross determinants vanish and \(P_\times=0\).

The exact formula also requires the center-frame condition, which the table omits.

**Fix:** Require occupied rows on both sides and specify the center frame. Alternatively give the general-frame expression already implemented by `holding_cut_analysis`.

### P1 — Important revisions

#### P1.1. The verification claim exceeds the implementation

**Location:** `main.tex`, verification section; `README.md`; `check_paper.py`; `reproduce.py`.

The manuscript claims:

> Every rational witness, cross-cut probability, optical perturbation table, yo-yo integral, drift gain, smooth-onset bound, and TikZ curve coordinate in this paper is regenerated from scratch

and says the suite verifies

> consistency between every printed table/plot in this manuscript and the equations.

The checker actually does the following:

- Parses three marked numerical table bodies, excluding column headings and the scope table.
- Checks selected inline numbers and two hard-coded rational strings.
- Searches for selected formula substrings and forbidden reversals.
- Checks six marked curve blocks at the supplied abscissas, with absolute ordinate tolerance \(0.002\).
- Does not check all unmarked coordinates, figure geometry, formulas, captions, or numerical prose.

For example, changing the plotted point `(1.00,1.000)` to `(1.00,1.001)` would still satisfy the stated plot tolerance. The wrongly indexed tension header also passes.

`reproduce.py` uses relative tolerance \(10^{-9}\) and absolute tolerance \(10^{-11}\) for numerical JSON comparison, despite the README's claim of exact numerical agreement.

**Fix:** Describe the actual coverage and tolerances. Check headers, indexing, independent mathematical extrema, and the correspondence between claimed assumptions and checked formulas. Reserve “exact” for the rational comparisons that are genuinely exact.

#### P1.2. The supplied reproduction package is incomplete

**Location:** `MANIFEST.txt`, `README.md`, `reproduce.py`.

The advertised command requires `SHA256SUMS` and a shipped `model/fixtures.json`. Neither is among the supplied files. The program explicitly exits when `SHA256SUMS` is absent.

The README also lists a style file, license file, and referee directory absent from the supplied manifest.

**Fix:** Supply the complete distribution required by the command, or provide a self-contained verification mode for the distributed subset. The absence of these files from this room prevents verification of the advertised complete reproduction.

#### P1.3. Several provenance claims are incomplete or misleading

**Location:** `main.tex`, verification section; `README.md`; `model/results.py`; `model/results.json`.

The broad division into `[Calculated]`, `[Model input / derived bound]`, and `[Assumed]` is useful. There are specific classification failures.

- `passive_pair["directed_odds"] = 0.5` is a hard-coded transition premise. The code does not derive it.
- `sqrt_onset_ratio = 1.0` is stored as a literal and then tested against the same literal. The analytic identity is valid, but the implementation supplies no independent numerical verification.
- The reduced-action assumption \(\mathcal A=mD\) is absent from the explicit assumption list.
- The branchwise convex mixing rule and passive writing-table assumptions also lack explicit provenance entries.
- `build_fixtures` exports numerical data without the two provenance sections.
- The manuscript's principal model inputs are generally cited or named in prose without the promised explicit tags.

The integrated stress split is appropriately identified as a model input in `results.json`.

**Fix:** Attach provenance to each imported or stipulated quantity, preserve it in fixtures, and distinguish a stored analytic identity from a numerical calculation.

#### P1.4. The passive-history premise is insufficiently defined

**Location:** `main.tex`, passive-controller subsection and Theorem 5.

Having one unordered pair establishes probability one for that unordered pair. Equal probability for its two orientations requires a directed-selection convention.

The writing-table update rule is absent. The proof starts with:

> Since \(\mathcal P(H_0,H_1)\) is constant across all positive-mass pairs

which is the substantive premise in question.

The conclusion about decision rules follows immediately if the passive records really are identical. Nothing supplied establishes that arbitrary writing-table updates cannot record mass-dependent observables.

**Fix:** Define directed transition probabilities, allowed record contents, and the writing update. Prove equality of finite-history distributions by induction, or explicitly designate it as an imported hypothesis.

#### P1.5. Cross-cut minimum attainment requires a feasible partition

**Location:** `main.tex`, Theorem 4(3).

The formula proves
\[
P_\times\ge\frac{2E_1E_2}{M^2}
\]
with equality exactly when both partial momenta vanish.

It does not establish that this equality is attainable for every fixed partition and energy pair. A singleton occupied group has rank-one Gram matrix and necessarily satisfies \(|\mathbf p_i|=E_i>0\).

For two single-row groups with \(H=I_2\), the actual cross probability is one and the displayed product lower bound is \(1/2\).

**Fix:** Describe the expression as a lower bound with an equality criterion. Specify feasibility conditions when claiming attainment.

#### P1.6. Physical interpretation exceeds the discrete hypotheses

**Location:** `main.tex`, Definitions 1–2, Theorem 1, fixed-energy remark, discussion.

Four distinctions require explicit treatment.

1. The web definition constrains only boundary positions. Such cuts do not establish confinement of the interior history.
2. Light-edge proportionality permits arbitrary real \(c_e\), and the basic theorem does not require future-directed internal edges. Consequently, \(L\) and \(C\) can be signed algebraic quantities outside the individually causal class.
3. \(N=\sum(-\mathbf p_e\cdot\Delta\mathbf x_e)_+\) is the accumulated negative part. The net negative moment is \(-A\). They differ when positive and negative auxiliary contributions coexist.
4. \(L/t\) has units of energy. Calling it average light power is dimensionally inaccurate.

The growing-energy witness also holds a nonzero spatial momentum on a stationary displacement. That is allowed by its transport class but provides no ordinary particle realization. The claim that fixing \(M\) is necessary is too strong in literal form, since \(M(t)=o(t)\) also forces \(L/t\to0\) at fixed \(R\).

**Fix:** Separate algebraic transport bounds from physical interpretation, use “average light energy,” distinguish \(N\) from \(-A\), and identify the additional hypotheses needed for physical carrier models.

#### P1.7. The calibrated bound should retain the cone hypothesis explicitly

**Location:** `main.tex`, Theorem 1(5).

The calibrated inequality is a substitution into part (4). Center-frame total momentum and a mass calibration alone do not imply the separate-cone inequality.

For example, replace the auxiliary flows of the counterflow diamond by \((\eta,-\sigma,0,0)\) with \(0<\eta<1\). Local four-flow conservation and causal boundary flows still hold. The total momentum vanishes, while
\[
L=4s,\quad C=4\eta s,\quad M=2(1+\eta),\quad R=0.
\]
Therefore \(2L>Mt\).

**Fix:** Begin part (5) with “Under the hypotheses of part (4)” and clarify that any enlarged mass requires its own calibration.

#### P1.8. The general stress-ratio plotting helper has an unstated domain

**Location:** `model/engine.py`, `kappa_light_fraction_bound`.

The implementation returns
\[
\min\left(1,\frac{\kappa+2R/t}{1+\kappa}\right).
\]

The theorem permits any real \(\kappa\) satisfying its linear hypothesis. Division to obtain an upper bound requires \(1+\kappa>0\), and clipping at one requires \(C\ge0\) when \(Mt>0\).

The unrestricted helper divides by zero at \(\kappa=-1\) and gives an unjustified ceiling for more general signed webs. The supplied plotted parameter range avoids these problems.

**Fix:** Restrict and validate the intended domain, and document the nonnegative-energy premise for clipping.

#### P1.9. The bundle checker implements a narrower grouping than the theorem

**Location:** `main.tex`, Theorem 2; `model/engine.py`, `evaluate_web`.

The theorem allows any partition with common displacements. The code groups by the ordered pair of endpoint indices.

Two spatially translated stationary segments with identical duration and equal opposite spatial momenta can form a compatible aggregate under the theorem's stated displacement criterion. If they have different endpoint identifiers, the code tests them separately and can declare them incompatible.

The reported witnesses are unaffected.

**Fix:** Either require truly coincident segments in the theorem and specify their identity convention, or implement arbitrary supplied bundle partitions or displacement grouping in the engine.

#### P1.10. The numerical illustrations are presented with unsupported optimality language

**Location:** `main.tex`, smooth-onset paragraph and Figure `yoyo`; `model/engine.py`, `smooth_onset_rational`, `finite_hermitian_two_level_demo`.

The rational rotation is described as “the most favorable real two-page rotation.” The numerical engine calls the sine-squared example “optimal matched.”

No optimization problem, generator norm constraint, rate constraint, or optimality proof is supplied. A differentiable empty channel has \(O(t^2)\) onset, but the coefficient has no universal upper bound without additional restrictions.

The caption also says that any smooth finite-Hermitian quadratic readout starts quadratically and rounds off at the midpoint. This requires suitable initial occupation and midpoint matching conditions. A general quadratic readout can have nonzero initial value or nonzero midpoint slope.

**Fix:** Present both examples as illustrations. Define the energy normalization connecting \(z=t/R\) to \(2ft\), specify the initial and midpoint conditions, and remove optimization claims unless proved.

#### P1.11. The reduced action and broader design requirements carry more assumptions than acknowledged

**Location:** `main.tex`, Theorem 9 and discussion, requirements 3–4.

The timing identity
\[
mu+m(T_{\rm tot}-u)=mT_{\rm tot}
\]
is correct. It follows entirely from the assumed additive on-shell action with identical coefficient \(m\).

The manuscript supplies no underlying action derivation ruling out junction terms, retained state, or additional matching conditions. Likewise, the reciprocal tension bound alone does not establish that a particular state-retention mechanism or an active probe is necessary.

**Fix:** Identify the precise matched quantities at a pinch, explicitly assume additivity without a junction term, and distinguish the derived numerical floor from proposed mechanisms for enforcing it.

#### P1.12. Test coverage is weaker than the test descriptions suggest

**Location:** `tests/test_model.py`, `tests/test_mutations.py`, `model/TESTS.txt`.

The 18 listed tests exercise useful examples. Several important failure modes are absent.

- No test checks the missing fixed-mass initialization in the train definition.
- No test checks the theorem-to-table tension index.
- No test distinguishes continuous and sampled extrema.
- No implementation tests tile rigidity or passive-history equivalence.
- `test_engine_rejects_negative_traction_or_mass` tests negative traction and negative arm amplitude, with no negative-mass case.
- `test_engine_catches_spacelike_ray_and_unconserved_cut` constructs a graph with no interior vertex. Its checks concern causality and ray validity, rather than an interior conservation failure.
- The mutation tests do not exercise semantic changes to table headings or most theorem statements.

**Fix:** Add adversarial witnesses for these cases and narrow test descriptions to the properties actually checked.

### P2 — Minor polish

#### P2.1. The escaping-train figure lacks a consistent spatial scale

**Location:** `main.tex`, Figure `trains`.

The successive escaping diamonds have duration ratios \(1:3:7\), but their drawn half-heights are \(0.55:1.15:1.85\). The trajectory model requires spatial half-widths in the same \(1:3:7\) ratio.

**Fix:** Label the drawing as schematic with varying vertical scale, or draw all diamonds using one spacetime scale.

#### P2.2. Several symbols and imported terms remain undefined

**Location:** `main.tex`, introduction, passive subsection, microscopic section.

The quantities \(W,\Delta\), “writing table,” “book,” “page dressing,” and “momentum push” lack adequate standalone definitions. The distinction between \(D_0\) as a normalization and the first indexed duration \(D_1\) should also be made consistent.

**Fix:** Supply short operational definitions or replace project-specific vocabulary with the mathematical objects actually used.

#### P2.3. Project-specific strings and packaging references remain in the companion

**Location:** `model/results.py`, `build_fixtures`; `README.md`; `model/engine.py`.

The source contains:

> Shared numeric truth exported to both the Teller Magic web page and the 4K mechanism film.

Other remnants include the mechanism-film references, a referee-report directory description, and internal phase labels.

No explicit forbidden-string list was supplied, so I cannot determine whether a particular brand string is prohibited. “Teller Magic” is plainly unrelated to the scientific calculation and should be removed from the scientific distribution.

I found no explicit Lean, proof-assistant, or AI-generation reference in the supplied manuscript.

#### P2.4. The localization-gap remark should specify its integration domain

**Location:** `main.tex`, remark following Theorem 7.

The compactly supported perturbation preserves full-diamond integrated energy and pressure. An instantaneous spatial integral of \(\delta T^{11}=\phi_{tt}\) can change with time.

**Fix:** Replace “every integrated energy and pressure” with an explicit statement about the full spacetime integrals used in Theorem 7.

## 4. What is solid

### 4.1. Independent rederivation of the finite-web ledger

For each edge define \(\Delta x_e=x_{\tau(e)}-x_{s(e)}\). For any bilinear form \(\beta\),
\[
\begin{aligned}
\sum_e\beta(p_e,\Delta x_e)
&=\sum_e\beta(p_e,x_{\tau(e)})
-\sum_e\beta(p_e,x_{s(e)})\\
&=\sum_v\beta\left(
\sum_{\tau(e)=v}p_e-\sum_{s(e)=v}p_e,x_v
\right)\\
&=\sum_{v\in V_{\rm in}\cup V_{\rm out}}\beta(b_v,x_v).
\end{aligned}
\]

The sign of the boundary term agrees with the manuscript's incoming-minus-outgoing convention.

For \(\beta(p,x)=p^0x^0\), the initial cut contributes zero and the final cut contributes \(Mt\). Hence
\[
L+C=Mt.
\]

For a designated light edge,
\[
\mathbf p_e\cdot\Delta\mathbf x_e
=c_e|\Delta\mathbf x_e|^2
=c_e(\Delta x_e^0)^2
=p_e^0\Delta x_e^0.
\]
The spatial form therefore gives
\[
L+A=B.
\]

The signed boundary cone conditions yield
\[
|B|\le R\sum_{\rm in}(-b_v^0)
+R\sum_{\rm out}b_v^0=2RM.
\]

Finally, if \(A\ge-\kappa C\),
\[
2RM\ge B=L+A
\ge L-\kappa(Mt-L),
\]
which rearranges to
\[
(1+\kappa)L\le\kappa Mt+2RM.
\]

Every sign and factor is correct. The proof involves finite sums and requires no hidden integrability or continuity assumptions.

The individually causal specialization follows from
\[
|\mathbf p_e\cdot\Delta\mathbf x_e|
\le|\mathbf p_e||\Delta\mathbf x_e|
\le p_e^0\Delta x_e^0.
\]

Also,
\[
N\ge -A=L-B\ge L-2RM.
\]
This last inequality actually follows without the separate-cone hypothesis.

### 4.2. Sharpness and finite-radius witnesses

The crossing rays satisfy \(M=2\), \(t=2\), \(R=1\), \(L=4\), so equality holds in the ordinary bound.

For a counterflow diamond, each leg has combined flow \((2,0,0,0)\). Both internal vertices balance. The four light legs give \(L=4s\), while the four auxiliary legs give \(C=4s\) and \(A=-4s\). Thus
\[
M=4,\qquad Mt=8s,\qquad B=0.
\]

Removing auxiliary momentum produces the correctly signed residuals \(+2\) and \(-2\) at the two opposite tips.

The finite-radius ordinary witness has
\[
(M,t,R,L,C,A,B)=(2,6,1,4,8,0,4),
\]
and the finite-radius cone witness has
\[
(M,t,R,L,C,A,B)=(4,6,1,16,8,-8,8).
\]

These agree with the manuscript, generating code, and supplied JSON. The counterexamples establish sharpness within the specified algebraic web classes.

The bundle proof also handles its zero-duration case correctly before dividing by \(d_i^0\).

### 4.3. Independent rederivation of the contact formula

Write \(G=G_1+G_2\). Cauchy–Binet partitions all pair determinants into the two internal groups and the cross group. Thus the cross determinant sum is
\[
W_\times=\det G-\det G_1-\det G_2.
\]

Using the Pauli decomposition,
\[
\begin{aligned}
W_\times
&=(E_1+E_2)^2-|\mathbf p_1+\mathbf p_2|^2\\
&\quad -(E_1^2-|\mathbf p_1|^2)
-(E_2^2-|\mathbf p_2|^2)\\
&=2E_1E_2+|\mathbf p_1|^2+|\mathbf p_2|^2
-|\mathbf p_1+\mathbf p_2|^2.
\end{aligned}
\]

Dividing by \(M^2=\det G>0\) and setting \(\mathbf p_1+\mathbf p_2=0\) gives exactly the manuscript's expression.

The implementation correctly retains the general-frame subtraction term.

The three numerical examples give
\[
\frac{2}{4}=0.5,\qquad
\frac{2+2(0.6)^2}{4}=0.68,\qquad
\frac{2(0.5)(1.5)}4=0.375.
\]

The Pauli-coordinate sign convention in `gram_energy_momentum` agrees with the usual matrix representation. The spatial-separation rank contradiction is complete.

### 4.4. Optical margin and aliasing

At a dark point, \(2qr=(2k+1)\pi\), so
\[
I(q,r+u,b,h)
=\frac{1+b^2-2b\cos(2qu+h)}{8(1+b^2)}.
\]

This establishes common additive-shift aliasing.

For bounded \(r_n\le B\), choosing
\[
\varepsilon=\frac{\pi}{4(2Bq+1)}
\]
ensures
\[
|2qr_n\delta+h|\le\pi/4.
\]
The cosine is strictly positive and therefore \(I<1/8\) for every \(b>0\).

For unbounded \(r_n\), choose \(r_n>\pi/(2q\varepsilon)\) and set
\[
\delta=\frac{\pi}{2qr_n}.
\]
Then \(0<\delta<\varepsilon\), and at \(b=1,h=0\),
\[
I=\frac{2-2\cos\pi}{16}=\frac14.
\]

Every normalization and inequality direction is correct.

The word “uniform” refers to the allowable input perturbation. The theorem does not guarantee an intensity gap bounded away from \(1/8\) uniformly over all \(b>0\), since \(b\to0\) or \(b\to\infty\) approaches that threshold.

The reported eighth-turn fixed-orbit intensity,
\[
\frac{1-\cos(\pi/255)}8
\approx9.48624\times10^{-6},
\]
agrees with the supplied numerical result.

### 4.5. Independent rederivation of strip rigidity and yo-yo payment

The diamond area is
\[
\int_0^D2\min(t,D-t)\,dt=\frac{D^2}{2}.
\]

Under the two integrated budgets,
\[
0=\sum_iw_i(e_i+p_i)\ge2\sum_iw_i|j_i|\ge0.
\]
Strict positivity of every weight implies
\[
e_i+p_i=0,\qquad j_i=0
\]
cell by cell.

The interface equations reduce to
\[
a(e_i-e_k)=0,\qquad -b(e_i-e_k)=0.
\]
Since the normal is nonzero, \(e_i=e_k\) across every matched interface. Connectivity forces a common value, and the energy budget then gives
\[
e\frac{D^2}{2}=\frac{mD}{2}
\quad\Longrightarrow\quad e=\frac mD.
\]

All factors and signs are correct. Null interface normals cause no exception.

For the free-boundary solution, take
\[
P(t)=m/2-ft,\qquad E(t)=|P(t)|.
\]
The balance equation gives
\[
X(t)=\frac{m/2-|m/2-ft|}{f}.
\]
Consequently,
\[
X(t)=
\begin{cases}
t,&0\le t\le m/(2f),\\
m/f-t,&m/(2f)\le t\le m/f.
\end{cases}
\]

The positive return time is \(D=m/f\). The right-half energy is
\[
E(t)+f(X(t)-x)=m/2-fx,
\]
independent of time, and the momentum difference is \(-f(b-a)\). These equations hold across the fold.

Now
\[
\int_0^D X(t)\,dt
=2\int_0^{D/2}t\,dt
=\frac{D^2}{4}.
\]
Therefore
\[
\int_0^D S(t)\,dt
=2f\frac{D^2}{4}
=\frac{fD^2}{2}
=\frac{mD}{2}.
\]

Since \(2Xf=S\),
\[
\int_0^D2Xf\,dt=\frac{mD}{2}.
\]
Pointwise conservation gives
\[
\int_0^D2E(t)\,dt
=mD-\frac{mD}{2}
=\frac{mD}{2}.
\]

All three reported half-budget integrals are correct. Adding the stored-energy contribution and force moment gives exactly \(mD=Tm^2\).

For \(m=5/3\) and physical half-widths \(1,3,7\), the reported tractions \(5/6,5/18,5/42\) and total budgets \(10/3,10,70/3\) also agree.

### 4.6. Pinch freedom, explicit escaping examples, and drift

Under the intended fixed-mass initialization, the zero-width endpoint data are independent of the previous tension. The exchange of opposite momenta preserves total four-momentum at the junction.

The reduced-action derivative vanishes under its assumed form:
\[
\frac{d}{du}\{mu+m(T_{\rm tot}-u)\}=m-m=0.
\]

For correctly initialized cells,
\[
f_nD_{n+1}=m,\qquad D_{n+1}=2mr_{n+1}
\]
imply
\[
2f_nr_{n+1}=1.
\]
The reciprocal tension-floor result then follows immediately, with no continuity assumption.

The escaping schedule satisfies
\[
\sum_{k=1}^n(2^k-1)=2^{n+1}-2-n.
\]
At \(n=8\), this gives \(502\), agreeing with the table.

The multiplicative update obeys
\[
IFI(r,\lambda)=(r/\lambda,\lambda)=F^{-1}(r,\lambda).
\]
Its forward growth for \(\lambda>1\) is genuine. The reported gain \(2.7179500811896657\) is consistent with the stated rational power and rounds to \(2.7180\).

The drift example establishes that reversibility alone does not guarantee stability. It does not establish instability of every reversible return law.

### 4.7. Microscopic obstructions

For a row-unitary update \(H\mapsto UH\), with the unitary embedded in the full row space,
\[
(UH)^\dagger(UH)=H^\dagger H.
\]
Thus the entire Gram matrix is preserved. The energy result follows immediately. A separate positive energy sector cannot be funded while simultaneously retaining the entire unchanged holding as the tip sector.

The finite-Hermitian no-ramp proof correctly uses real analyticity on the connected domain \(\mathbb R\). Equality with a nonconstant affine function on an open interval extends globally, contradicting nonnegativity somewhere. In fact, continuity of the fixed readout on the compact unitary group already supplies boundedness once analytic continuation has been established.

For the empty-channel result, right-differentiability in norm gives
\[
\psi(t)=t\psi'(0^+)+o(t).
\]
Therefore
\[
\|\psi(t)\|^2=t^2\|\psi'(0^+)\|^2+o(t^2).
\]
A finite weighted sum has the same \(O(t^2)\) behavior and cannot equal \(2ft\) near zero for \(f>0\).

The crease obstruction follows from unequal one-sided slopes \(+2f\) and \(-2f\). No additional smoothness is required.

The rational rotation calculation
\[
\frac{\sin^2\theta}{z}=\frac{4z}{(1+z^2)^2}\le4z
\]
is correct. The discrete shift example also gives the claimed sequence \(0,1,2,3,4,3,2,1,0\).

### 4.8. Attribution

The manuscript explicitly attributes its historical negative-stress motivation to Poincaré and von Laue, and the classical yo-yo string to Artru and Mennessier. It names Cauchy–Binet, Lagrange's identity, and the real-analytic identity theorem where used.

I found no demonstrated instance of a standard result being falsely claimed as an original discovery. The elementary identity-theorem and smooth-onset arguments should be understood as applications of standard mathematics. Their originality or priority cannot be established from the supplied bibliography alone.

## 5. Confidence

The probabilities below refer to the corresponding claim at its stated scope. For claims containing an explicit false generalization, the probability concerns that generalization even where a narrower result survives.

| No. | Probability | Reason |
|---|---:|---|
| 1 | 50% | Neutral assessment of the physical identification in the absence of the imported derivations or observational evidence. The conditional first-zero calculation is certain. |
| 2 | 99.99% | Independent derivation confirms the conservation identities and conditional inequalities, including all factors and signs. |
| 3 | 0% | Repeated counterflow diamonds give a direct confined family in the unrestricted class. |
| 4 | 99.9% | The conditional rank argument and center-frame formula are correct. Unrestricted positivity and unconditional attainability are false. |
| 5 | 99.9% conditional | Identical passive records imply indistinguishability. The physical and operational completeness of those records is unverified. |
| 6 | 99.99% | Both directions follow from elementary trigonometry with correct quantifiers. |
| 7 | 99.99% | Positive-weight saturation and connected interface matching force the claimed state under all the theorem's hypotheses. |
| 8 | 99.99% forward, 0% for the unrestricted converse | The trajectory and budget integrals are correct. The cut law alone admits explicit alternative trajectories. |
| 9 | 99.9% | The specified matching quantities agree identically, and the assumed additive action is independent of the split. |
| 10 | 0% as defined | Explicit admissible cells violate the recurrence and floor equivalence. The corrected algebraic result has confidence above 99.99%. |
| 11 | 99.99% | Unitary invariance, analytic continuation, and local differentiability establish the stated restricted obstructions. |
| 12 | 0% | The universal verification claim is contradicted by the indexing error, sampled maximum, and static inspection of checker coverage. |

**Overall confidence: 1%.** This is my probability that the manuscript's complete advertised package of mathematical claims, numerical reporting, and verification assertions is correct without substantive revision. It is not an estimate of the fraction of individual derivations that survive review. Most individual derivations do survive.

## 6. What would change my mind

### Toward acceptance

1. Correct the fixed-mass train definition and explicitly restate the free-boundary converse with sufficient hypotheses.
2. Narrow the title and abstract to the actual transport classes and integrated strip budgets.
3. Correct the tension indexing and continuous Hermitian maximum throughout the manuscript, code, and generated outputs.
4. Replace the exhaustive microscopic design claims with statements supported by the actual no-go hypotheses.
5. Supply the complete reproducible package and demonstrate tests that reject the specific semantic and numerical errors identified here.
6. Define the passive record dynamics sufficiently to establish the premise of Theorem 5 independently.
7. Separate empirical physical identifications from conditional mathematical results, with explicit proposed measurements.

These changes would support acceptance with narrowed scope. A stronger physical verdict would require an independently justified connection between the formal edge classes, passive contact laws, stress carriers, and observable dynamics.

### Toward a more negative assessment

I would lower the engineering verdict if a complete reproduction run disagreed with the stored rational witnesses, if the manifest omitted substantive computational dependencies, or if the numerical engine failed basic conservation checks on independently constructed instances satisfying its documented hypotheses.

I would lower the scientific assessment if the claimed physical conclusions continued to rely on excluded counterflow carriers, unstated matching laws, or a presumed integrated stress split presented as a dynamically derived result. Evidence that the imported passive law actually retains mass-dependent information would also invalidate its intended application.

## 7. Not checked

I read all ten supplied source files listed in `MANIFEST.txt`, together with the manifest itself. No executable tools or external sources were used.

The following could not be verified from the supplied room:

- **Actual execution.** The Python scripts and tests were inspected statically. I could not independently reproduce the claimed 18 passing tests or confirm the execution environment.
- **Distribution integrity.** The required `SHA256SUMS`, shipped `model/fixtures.json`, license, style file, and referee directory were absent. Raw-file hashes and complete package reproducibility remain unchecked.
- **Compiled manuscript.** No PDF or extracted PDF text was supplied. I could not inspect typesetting, rendered references, overflows, final figure placement, or the behavior of `recognitionphysics-paper.sty`.
- **External citations.** The supplied citation keys have corresponding bibliography entries. DOI resolution, bibliographic accuracy, the contents of the two imported preprints, and historical priority were not independently checked.
- **Physical calibration.** No independent derivation or observational data were supplied for the operational mass formula, native contact law, directed transition convention, optical flight calibration, or reduced strip action.
- **Physical realizability.** The existence of a local material, field, or autonomous microscopic dynamics implementing the required stress and pinch rules remains open. Establishing it would require additional constitutive equations, junction dynamics, and a complete energy-momentum accounting for that proposed realization.
- **Forbidden-string compliance.** No authoritative forbidden-string list was supplied. I identified visible project-specific strings but could not certify compliance against an unspecified list.
