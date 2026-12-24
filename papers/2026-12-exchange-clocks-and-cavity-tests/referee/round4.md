<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:58:54.870091+00:00, input_sha256=117f2548b8e220fa93dd48d25c73091fa7495d393218ef1d911495815db298c6 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes substantial conditional results about phase selection, adaptive interference measurements, and coherence loss in a precisely defined finite mathematical apparatus. I find the principal derivations sound, subject to an important clarification of the phase reference in the delay-window theorem. The supplied cavity counts support the reported half-range, and the optical mass calculation follows from the stated mathematical and physical premises. The most important unresolved problem is the identification of the mathematical apparatus with the experimental systems, particularly the premise that optical carrier turns must be accumulated in ensemble contact-overlap angles. The companion calculations are useful and unusually inspectable, although the supplied materials do not permit an independent execution of the complete advertised reproduction procedure.

## 2. Claims

I inspected all 22 supplied textual blocks, including the manuscript, extracted text, style file, documentation, verification scripts, tests, numerical outputs, manifests, and experimental inputs.

Throughout the table, **finite apparatus** means Definition 1 in full. The row, kind, and configuration sets are finite, with at least two rows and one kind. Configuration indices are orthogonal, total credit matrices have strictly positive determinant, all ordered distinct row pairs and kinds are included, the nonnegative kind weights sum to one at every determinant value, and each contact has a unitary configuration matrix satisfying the two-row support rule. Contact probabilities and Kraus operators are exactly equations (1) and (2). Exclusive classical labels are a physical modeling premise.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The contact instrument is normalized and preserves total four-momentum. Every nonzero active-edge transfer across a fixed cut is spacelike, with a corresponding excursion bound. | PROVED | §2, Definition 1, Proposition 1 | Correct for the finite apparatus. The transfer statement requires an active edge, a fixed subset of rows and the specified two-row unitary relation. The excursion bound requires the stated three orthogonal configuration sectors, fixed reference credit \(P\), and evolution by the permitted instruments. The determinant sign and probability normalization are correct. |
| 2 | One deflecting collision with resolved covariance in all Lorentz frames forces the linear energy phase. Swap-only dynamics admit a quadratic alternative. | PROVED | §3, Theorem 1, Proposition 2 | Correct for a universal unit-modulus row function continuous in energy on \([0,\infty)\), normalized at zero, satisfying real-shift composition and \(\chi_0(E)=1\), with fixed Kraus maps across every right \(\mathrm{SL}(2,\mathbb C)\) frame, covariance on every input matrix for the stipulated label, one active edge with \(\alpha\beta\ne0\), and \(\chi_t(1)=e^{i\kappa t}\) for every real \(t\). The relative-phase conclusion requires equal total four-momenta and the specified complementary shifts. The all-frame covariance and calibration carry substantial physical content. No continuity in time is needed. |
| 3 | A fixed adaptive readout has unconditional half-range at most \(250/333\) for the stated small-background encoding. | PROVED | §4.1, Lemma 1, Theorem 2 | Correct with \(Q=I\) on occupied configurations, fixed subsets \(S,T\), branches sharp in the two opposite low/high assignments, strictly positive gaps, \(x\le\epsilon/2,\ x'\le\epsilon'/2\), both gaps at most \(10^{-3}\), unit input phases, permitted history-dependent contacts on fixed holdings and terminal diagonal scores in \([-1,1]\). The numerical ceiling requires unit total input mass. The general bound requires \(0\le d<1,\ c\ge d\) and both stated hit-rate inequalities. Pointwise convergent limits are covered. |
| 4 | A microscopically intertwined second-pulse scan inherits the ceiling, with an explicit bound for common mixtures and exceptional components. | PROVED | §4.2, Proposition 3 | Correct assuming corresponding reader trees, unchanged probabilities and terminal scores, \(D_j(t)U_t(k,j,i)=U_0(k,j,i)D_i(t)\) at every node, and the sharp sectors of Theorem 2. The mixture result requires setting-independent qualifying masses totaling at most \(1-\eta\) and the stipulated residual pairwise half-difference bound \(\eta+\delta\). The latter is a substantive premise. |
| 5 | The selected Chou scan has half-range \(3961/5000\), with the reported conditional Chernoff upper bounds. | PROVED | §4.3, Table 2, Theorem 3, `chou_counts.csv`, `engine.py` | The count arithmetic is correct. The probability theorem requires 15 settings, 5,000 scores in \(\{-1,0,1\}\) per setting, mutual independence of the 10,000 scores for each ordered pair, the paired expectation ceiling at every trial index, and the stated tilt. The union bound covers the ordered settings within the selected scan. |
| 6 | The actual cavity experiment satisfies the mathematical and sampling premises needed to apply that null model. | ASSUMED | §4.2, Remark 2, §7.1, Tables 1 and 6 | Explicitly admitted. The archive establishes neither the microscopic encoding nor the setting-by-setting preparation equivalence, intertwining or mutual independence. This conjunction is what the exploratory comparison challenges. |
| 7 | Passive offsets preserve the original ceiling. Collective backgrounds limit what the pricing proof can certify, and a three-row example permits \(99.6\%\) visibility. | PROVED | §5, Theorem 4, Proposition 4 | Correct. The passive result requires a constant energy difference on the prepared support and the same subsequent reader. The floor requires \(B>0,\epsilon>0,\ x=B\epsilon,\ y=(B+1)\epsilon\), admissible \(c,d\), and either stated pricing inequality, with \(B\epsilon<2\) for the second derivation. The example requires \(0<\epsilon<1/4\), exactly the specified two configurations, unitaries, balanced input and diagonal score. The floor concerns the certificate family. |
| 8 | The two-disk geometry bounds phase accumulation, coherence loss, required carrier mass and the reverse cycle share. | PROVED | §6.1–6.2, Theorem 5, Corollary 1 | Correct in the real-centered disk coordinates, \(0<x\le y\le1,\ b\ge0,\ b^2\le(1-x^2)(1-y^2),\ |z-b|\le xy\), with the stated argument convention. Accumulation requires finite steps, a common phase reference with zero exterior phase, a uniform positive fractional gap, a single multiplicative reduced coherence map, a normalized two-level density matrix and a fixed history-blind balanced phase-scanned analyzer. The mass result additionally requires \((y_j-x_j)F=fy_j\), positive \(f,t\), full ensemble-angle resolution and \(0<V<1\). The reverse bound dispenses with full winding. |
| 9 | The digitized calcium contrast can be treated as the full-trial \(V\) appearing in the optical theorem, with the ion supplying the relevant invariant mass gap. | IDENTIFIED | §6.2, Corollary 1, Table 4, `brandl_fig18.json` | The supplied geometry supports the adopted graphical coordinates. The contrast normalization and carrier identification are additional experimental and theoretical identifications. Raw Ramsey outcomes, detection calibration, the participation of the reference field and independently characterized phase evolution would test them. No statistical coverage follows from the glyph. |
| 10 | A uniformly randomized delay gives a winding-free demodulated-amplitude bound of \(6/(\delta\omega T)\). | PROVED | §6.3, Theorem 6 | Correct for \(T,\omega>0\), finite nondecreasing contact times spanning the window, \(|A_0|\le1\), piecewise constant propagation \(A_{j+1}=A_jz_j\), the real-centered disk constraints on the actual multipliers, \(0<\delta\le1\) with \(y_j-x_j\ge\delta y_j\), and measurable mixtures of whole trajectories independent of the sampled delay. The coordinate qualification needs to be explicit. This protocol has no supplied experimental result. |
| 11 | The Schug digitized depletion harmonics remain separated under the prescribed simultaneous ordinate perturbations. | ARGUED | §6.4, Table 5, `schug_fig10.json`, `engine.py` | The computational argument is valid. It uses the 49 supplied phase/ordinate/bar triples per scheme, fixed phases, the specified first-harmonic model, ordinary least squares, and a coordinatewise perturbation allowance of each half-bar plus \(0.01\) pp. The deterministic separation survives an independent coarser check below. The physical explanation requires additional assumptions about excitation and detection. |
| 12 | Matched exchange, restricted-global-state and conventional quantum-instrument descriptions give identical recorded-history probabilities. | ARGUED | §7.2 | Valid as an operational identity if the prepared state, instruments including updates, controls, available records and final measurements all match. The stipulation supplies the equivalence. It establishes no general dynamical equivalence between independently specified theories. |

## 3. Problems

### P1 — The delay-window theorem needs an explicit common phase-reference condition

**Location:** `main.tex`, §6.1 equation (21), Theorems 5 and 6. The distinction also matters in `engine.py::verify_two_disk_inequalities`.

Equation (21) is initially stated for a rotated quantity,

> “the rotated coherence factor \(\tilde z := w z\) satisfies the two-disk conditions”

Theorem 5 subsequently specifies

> “in a fixed phase reference with \(w_j=1\)”

Theorem 6 instead says

> “where each \(z_j\) obeys the two-disk constraint (21)”

The proof of Theorem 6 uses the chord inequality on the actual complex multiplier in \(A_{j+1}=A_jz_j\). Existence of a separate rotation putting that multiplier into the disk is insufficient.

A concrete example shows why the distinction matters. Set \(x=0.1,\ y=0.2,\ \delta=1/2,\ b=0.97\) and \(z=-0.99\). Choosing \(w=-1\) gives
\[
b^2=0.9409\le0.9504,\qquad |wz-b|=0.02=xy.
\]
Nevertheless the unrotated multiplier violates the required chord inequality,
\[
(y-x)|1-z|=0.199>0.006=3y(1-|z|).
\]
For 20 equal intervals, \(A_j=(-0.99)^j\) and \(\omega T=20\pi\), the demodulated amplitude is
\[
\frac{2}{20\pi}\sum_{j=0}^{19}0.99^j
\approx0.580,
\]
whereas the proposed bound is approximately \(0.191\).

The natural reading of the theorem is that \(z_j\) itself belongs to the real-centered disk. Under that reading the proof is complete. The example rules out a broader reading suggested by the referenced equation.

**Fix:** State \(|z_j-b_j|\le x_jy_j\) with real \(b_j\ge0\) directly in Theorem 6, in a single specified physical phase reference. Require the entire random coherence trajectory to be independent of the sampled delay. Add the rotated-multiplier example as a regression test.

### P1 — The optical comparison tests a particularly strong phase-generation hypothesis

**Location:** `main.tex`, abstract, §1, §6.1–6.3, Table 6.

The introduction describes the optical result as

> “The strongest negative verdict is the optical calcium test”

The mathematical requirement is

> “\(\sum_{j\in J}|\Arg z_j|\ge 2\pi f t\)”

The manuscript later correctly concedes that

> “An optical Ramsey fringe measured against a continuous laser at discrete detunings or fixed delays does not by itself unwrap the total number of internal phase turns.”

The absolute-angle sum is a property of a particular microscopic decomposition of the reduced channel. A measured Ramsey contrast and transition frequency do not determine it. Even the phase of a final complex coherence factor would leave its decomposition into principal angles undetermined.

Furthermore, assigning zero exterior phase in the optical reference frame is physically consequential. A mathematical rotation that removes the exterior phase can also remove phase relevant to comparison with the laser.

The manuscript recognizes these qualifications. Its prominent exclusion language should consistently carry them. The reverse cycle-share bound is particularly useful precisely because it avoids imposing full winding.

**Fix:** Present the optical result as an incompatibility among the adopted contrast, the carrier identification and the specified internal phase-generation mechanism. State the full-winding exclusion and the winding-free reverse bound separately in the summary. Reserve an experimentally established limit on internal phase production for a protocol that independently constrains that production.

### P1 — The archive establishes a cavity statistic, while application of the microscopic null remains unresolved

**Location:** `main.tex`, §§4.2–4.3 and 7.1, `chou_README.md`, `chou_counts.csv`.

The manuscript correctly describes the comparison as exploratory. The aggregate data cannot determine how a correspondence between attempts at distinct settings should be constructed, whether preparation conditions were common over those attempts, or whether the stipulated independence held.

There is also an important distinction between the sufficient assumptions in the proof and necessary conditions for a tail estimate. Remark 2 says

> “the moment-generating factorization requires mutual independence”

and describes the per-trial ceiling as following

> “only under setting-independent common preparation and microscopically covariant second-pulse readout”.

Mutual independence suffices for the displayed factorization. Particular dependent distributions can have the same moment-generating function for their sum. Likewise, the general probability bound can be obtained under an aggregate expectation ceiling, as shown in Section 4 of this report. The intertwining condition is a sufficient microscopic route to that ceiling.

These points do not invalidate Theorem 3.

**Fix:** Distinguish sufficient conditions, necessary conditions and conditions actually established experimentally. Report the aggregate-mean version of the tail bound. The original dataset documentation states that labeled shot-by-shot outcomes can be provided upon request. Obtaining ordered outcomes and acquisition metadata would materially improve the empirical assessment.

### P1 — Complete offline reproduction cannot be established from the supplied distribution

**Location:** `README.md`, `SHA256SUMS`, `MANIFEST.txt`, `reproduce.py`, `recognitionphysics-paper.sty`.

The README describes a

> “One-Command From-Scratch Offline Reproduction”

and the manuscript states that the command

> “exhaustively verifies SHA-256 digests of all distributed files”.

The supplied `SHA256SUMS` includes four files under `referee/` absent from the supplied source inventory. The inline data and code are also presented under shortened names rather than the directory structure required by `reproduce.py`. The verifier rejects missing listed files before numerical recomputation.

Separately, the style file requires fonts under `fonts/` and a PDF under `brand/`, absent from this inventory and from `SHA256SUMS`. Thus the README description of `main.tex` as a standalone manuscript source is incomplete.

This establishes a limitation of the supplied materials. I cannot infer whether the separately referenced public repository has the same deficiencies.

**Fix:** Distribute a complete machine-reconstructible directory tree with a corresponding manifest. Separate numerical reproduction from document compilation, and list or supply the latter's dependencies. Make clear which files are intentionally outside the numerical verification package.

### P1 — The adaptive-tree test exercises a weak instance of the principal induction

**Location:** `test_model.py::test_legal_definition1_adaptive_tree_intertwining_and_mixture`.

The four-row construction is legal, and its intertwining checks are useful. Its single-rail contact probabilities, however, give disjoint branch support for each such label.

For instance, on contact \(\{0,2\}\), the two selected rows are parallel in configuration 0 and orthogonal in configuration 1. The reverse occurs for \(\{0,3\}\). Consequently, those separate-rail histories immediately eliminate one branch. The simultaneous mutual-contact probability is only
\[
4xy=3\times10^{-6}.
\]

This test is therefore far from the regime in which both branches survive successive separate first contacts and the pricing argument does substantial work. Moreover, `seen_paths` is populated before checking branch weights.

The proof itself handles these cases correctly.

**Fix:** Add examples with nonparallel spectators in which both branches survive separate first contacts, followed by legal recombination. Track positive branch weights and verify the weighted induction inequality at internal nodes. Include a case with different rail gaps and a case with overlapping row subsets.

### P1 — The Schug interpretation exceeds what a harmonic fit alone identifies

**Location:** `main.tex`, §6.4 and Table 6.

The manuscript says

> “the former tests whether paths have already recombined”

and describes a

> “Confirmed observable distinction.”

What the supplied numerical data establish is a difference between fitted total-depletion harmonics under two preparations. Interpreting the difference as evidence of common versus orthogonal excitation pathways requires a physical model of the preparation, excitation amplitudes, phase dependence and detection.

No later mode-selected photon data are included in the companion materials, so the second observable cannot be independently compared here.

The manuscript explicitly avoids claiming that the small \(V\)-scheme harmonic establishes an irreversible record or exact zero modulation. That qualification is correct.

**Fix:** Separate the fitted depletion result from the interpretation supplied by the original experiment. Cite the particular independent photon-interference measurements supporting the latter interpretation and provide the associated numerical inputs if presenting a joint experimental reanalysis.

### P2 — The abstract's transfer statement should specify individual active edges

**Location:** `main.tex`, abstract and Proposition 1.

The abstract says

> “Any nonzero single-contact transfer across a fixed cut is strictly spacelike.”

Proposition 1 proves the result for

> “an active edge \((j,i)\) of contact \(k\)”.

The distinction matters for expectation values. For example, two equally weighted incoming configurations can give transfer matrices \(\operatorname{diag}(-1/2,1)\) and \(\operatorname{diag}(1,-1/2)\) under the same row-swap label. Each determinant is negative. Their average is \(I/4\), with positive determinant.

Such configurations can be realized with total \(Q=I\) by adding a spectator supplying the missing credit and interchanging the two spinor coordinates between configurations.

**Fix:** Say “every nonzero fixed-cut transfer along an active configuration edge”. No change to Proposition 1 is required.

### P2 — The general domain of Theorem 2 should be stated independently

**Location:** `main.tex`, Theorem 2 and §5.

The formulation first imposes the small-background conditions and then says “More generally” before stating the pricing inequalities. The proof establishes the general bound without the small-background restrictions, provided the sharp sectors, positive gaps and pricing inequalities remain valid.

The use at \(B=0.6\) relies on this general reading.

**Fix:** Give the general theorem first and the numerical small-background specialization as a corollary. Explain that using \(x(2-x)\) as the low-sector rate in Theorem 4 requires the corresponding group-at-rest condition when constructing an actual visibility certificate.

### P2 — Two statistical arithmetic descriptions need clarification

**Location:** `main.tex`, Theorem 3 proof and Remark 2.

The exact 80-block certificates establish the loose thresholds \(10^{-6}\) and \(10^{-2}\). Specifically,
\[
210(0.78)^{80}\approx4.90\times10^{-7},\qquad
210(0.88)^{80}\approx7.60\times10^{-3}.
\]
They do not themselves establish the tighter displayed decimal bounds \(2.354\times10^{-7}\) and \(5.043\times10^{-3}\). Those follow from the full expression (18), which the engine evaluates separately.

Also, the Hoeffding radius written with denominator 5,000 applies to attempted shots. Reproducing the initialized endpoint \(0.7557\) requires the setting-specific initialized denominators used in the code.

**Fix:** Identify the two different levels of Chernoff certification and display the general Hoeffding radius \(\sqrt{2\ln(6000)/n_i}\).

### P2 — Checker coverage is described inconsistently

**Location:** `README.md`, `check_paper.py`, `test_mutations.py`.

The README first claims nine marked inline blocks and later claims ten. The checker implements ten, including `brandl_geom`, which its opening inventory omits.

Some checks establish the presence of selected literal strings rather than numerical or symbolic equivalence of the complete marked equation. For example, the cavity-equation check requires the inequality fragment and decimal constant, while it does not validate the entire left-hand normalization or the branch-norm expression.

The mutation tests demonstrate several useful rejection cases. They do not establish exhaustive mathematical agreement of the marked material.

**Fix:** Use one accurate coverage inventory, distinguish literal checks from recomputed numerical checks, and add mutations of the half-range denominator, exponent and branch-normalization factors.

### P2 — Numerical provenance and terminology could be more precise

**Location:** `engine.py`, `results.py`, `results.json`, `fixtures.json`, §6.4.

- The Schug routine describes its OLS calculation as “exact”, although it uses binary floating-point trigonometry, matrix inversion and summation.
- The manuscript's Schug extraction residual of \(0.0178\) pt does not appear in `schug_fig10.json`. It cannot be recovered from the supplied calibration parameters and already-converted coordinates alone.
- The fixture fields named `cavity_chernoff_p_at_ceiling` and `cavity_chernoff_p_at_0762` contain upper bounds.
- The final `[Assumed]` entry in `results.json` is the paper's overall scientific assessment, rather than a premise of a calculation.
- The printed summary interval \([3.05,4.62]\) is nearest-rounded. The computed upper endpoint is approximately \(4.624286\). A directed two-decimal enclosure would end at \(4.63\).

**Fix:** Label numerical calculations, imported extraction diagnostics, physical premises, probability upper bounds and scientific conclusions separately. Use outward rounding where an interval is intended as a certified enclosure.

### P2 — Editorial residue and attribution

**Location:** `recognitionphysics-paper.sty`, `main.tex` introduction and data-availability statement, `README.md`.

The style-file comment

> “Official Recognition Science loop in cyan, from wubbushi.com/logo.”

is unrelated to the mathematical content and uses a different institutional name from the manuscript. The verification package also contains explicit development and prior-review bookkeeping.

I found no Lean or proof-assistant references, no explicit AI-generation residue, and no unresolved numbered citation in the extracted manuscript. No list of prohibited brand strings was supplied, so I cannot certify compliance with such a list.

Cauchy–Binet, standard spinor kinematics, instrument theory, complementarity and Hoeffding concentration are identified as standard material. The Chernoff argument is recognizable as a standard exponential-moment construction with a specialized numerical application. I found no affirmative evidence that a textbook theorem is being misrepresented as an original discovery.

**Fix:** Remove obsolete branding comments, distinguish the scientific archive from development records, and add a direct methodological reference for the Chernoff construction if desired.

**P0 assessment:** I found no demonstrated stop-ship mathematical error or numerical mismatch in the principal results under the stated narrow mathematical interpretation. The broader phase-reference interpretation of Theorem 6 is false, as the explicit example above demonstrates.

## 4. What is solid

### 4.1 Independent rederivation of the boost phase theorem

I obtain the claimed result without introducing a logarithm of the phase or assuming continuity in time.

**Step 1.** Write the diagonal configuration entries as \(D_i(t)\). Applying covariance to the matrix unit \(|i\rangle\langle i'|\) gives, for any two active entries of the same contact,
\[
D_i(t)\overline{D_{i'}(t)}
=D_j(t)\overline{D_{j'}(t)}.
\]
Consequently \(D_j/D_i\) is one common unit scalar \(u(t)\).

Unitarity and preservation of \(p_k\) ensure an active successor for every active column. Finiteness supplies a directed cycle of some length \(m\), so \(u(t)^m=1\). Composition of real shifts gives
\[
u(t)=u(t/m)^m=1.
\]
This step is valid even for an initially discontinuous time character.

**Step 2.** Put \(D=\det B\), \(d=|D|^2/4\). For \(0<a<b\) and \(ab\ge d\), choose
\[
r=\sqrt{2a},\quad w=D/r,\quad
|y|^2=2b-|w|^2,
\]
with the phase of \(y\) chosen so that \(\beta y\) is in quadrature with \(\alpha r\).

Then
\[
F=\begin{pmatrix}r&0\\y&w\end{pmatrix},
\qquad g=B^{-1}F
\]
has \(\det g=1\). In the first outgoing row,
\[
\begin{aligned}
2c
&=|\alpha r+\beta y|^2+|\beta w|^2\\
&=2|\alpha|^2a+|\beta|^2(|y|^2+|w|^2)\\
&=2|\alpha|^2a+2|\beta|^2b.
\end{aligned}
\]
Thus \(c=|\alpha|^2a+|\beta|^2b\). The factor of two and determinant threshold are correct.

**Step 3.** At fixed midpoint \(m\), the split radius contracts by
\[
\lambda=\bigl||\alpha|^2-|\beta|^2\bigr|<1.
\]
The product \((m-r)(m+r)=m^2-r^2\) increases under this contraction. Every iterate remains in the feasible region. Invariance and energy continuity therefore give
\[
\chi_t(a)\chi_t(b)=\chi_t((a+b)/2)^2
\]
above the threshold.

**Step 4.** For arbitrary \(0<a<b\), define \(s=(b-a)/2\), \(m=a+s\), and choose \(h\ge d/a\). The four pairs in the manuscript have adequate products, and the equal-sum identities are correct. Their multiplication cancels \(\chi_t(h)\chi_t(h+s)\), proving the midpoint identity everywhere on the positive domain.

Continuity at zero and \(\chi_t(0)=1\) give multiplicativity in energy.

**Step 5.** For nonnegative rational \(p/q\),
\[
\chi_t(p/q)
=\chi_{t/q}(p/q)^q
=\chi_{t/q}(p)
=e^{i\kappa tp/q}.
\]
Continuity extends this to all nonnegative energy. Equal total credit gives \(\Delta E_{S^c}=-\Delta E_S\), hence the relative phase has the claimed \(T-R\) sign.

**Finding:** Every substantive step, factor and sign holds. The swap-only counterexample works, with the expected degeneracy when \(\kappa=0\).

### 4.2 Independent rederivation of the adaptive ceiling

In the normalized rest frame, summing the probabilities of contacts wholly outside \(S\) gives
\[
p_{\rm outside}=\det(I-Q_S).
\]
For \(\operatorname{tr}Q_S=2e\), this yields
\[
p_{\rm hit}=2e-\det Q_S.
\]
The eigenvalue product is between zero and \(e^2\), proving the two hit-rate bounds.

For the tree induction, abbreviate \(A=\|a\|\), \(B=\|b\|\), \(A_k=\|K_ka\|\), \(B_k=\|K_kb\|\). The proposed weights satisfy
\[
w_aw_b\ge R^{2(\alpha+\beta)},\qquad R^2=(1+c)(1-d).
\]
The simultaneous case is the potentially delicate one. It gives
\[
1+c-d-R^2=cd\ge0.
\]
There is no missing correction for contacts touching both groups.

Weighted AM–GM gives
\[
2AB R^{\alpha_k+\beta_k}A_kB_k
\le B^2w_a A_k^2+A^2w_b B_k^2.
\]
Summing and applying completeness leaves the base term \(2A^2B^2\), plus the two untouched-rail corrections. For \(S\), the correction is bounded by
\[
A^2B^2
\left[2cx-d\{2(x+\epsilon)-(x+\epsilon)^2\}\right]\le0.
\]
The \(T\) correction is the same with branch roles reversed.

Thus
\[
\sum_k R^{\alpha_k+\beta_k}A_kB_k\le AB.
\]
At termination, an untouched sharp rail makes the branch supports disjoint. Otherwise the maximum interference difference for a diagonal score is \(4AB\). Induction therefore yields
\[
\frac{|\Delta\mathcal M|}{2}
\le \frac{2AB}{R^2}
\le\frac{A^2+B^2}{R^2}.
\]

The numerical maximum follows by factoring the rate ratio,
\[
\frac{2x}{(x+\epsilon)(2-x-\epsilon)}
=\frac{2x}{x+\epsilon}\frac1{2-x-\epsilon}.
\]
Both factors increase with \(x\). At \(x=\epsilon/2\) the expression increases with \(\epsilon\), giving
\[
\frac{4000}{11991}<\frac{167}{500}.
\]
Finally,
\[
\frac1{2(1-167/500)}=\frac{250}{333}.
\]

**Finding:** The induction, simultaneous-access case, terminal factor four, half-range factor two and exact numerical constant all hold. The proof does not require independence of successive contacts.

### 4.3 Independent cavity-data and tail calculation

The supplied count CSV contains eleven delays from \(0\) through \(20\,\mu\mathrm{s}\) in increments of \(2\,\mu\mathrm{s}\). The phase CSV contains fifteen settings.

I checked the selected count vectors against Table 2, including the initialization and failed-preparation totals. The 15 failed-preparation entries sum to 2,234, leaving 72,766 initialized attempts.

The two extreme signed counts are
\[
3969-81=3888,\qquad31-4065=-4034.
\]
The unconditional contrast statistic is therefore
\[
\frac{3888-(-4034)}{10000}
=\frac{3961}{5000}=0.7922.
\]
Using the initialized denominators instead,
\[
\frac12\left(\frac{3888}{4855}+\frac{4034}{4859}\right)
=\frac{19238431}{23590445}
\approx0.815518.
\]
The distinction is correctly maintained in the manuscript and the engine.

For the Chernoff calculation,
\[
B_{12,7}=10000+3888+4034=17922.
\]
For \(Y\in\{0,1,2\}\) and \(t=11/10\), convexity gives
\[
t^Y\le1+\frac{21}{200}Y.
\]
The endpoint coefficient \(21/200\) is correct.

In fact, applying AM–GM directly over the \(2n\) independent transformed scores gives
\[
\begin{aligned}
\mathbb E[t^{B_{ij}}]
&\le\prod_{\ell=1}^{2n}
 \left(1+\frac{21}{200}\mathbb E Y_\ell\right)\\
&\le\left(1+\frac{21}{200}
 \frac{\mathbb E B_{ij}}{2n}\right)^{2n}.
\end{aligned}
\]
Thus the weaker condition
\[
\frac1{2n}\sum_k(\mathbb EX_{i,k}-\mathbb EX_{j,k})\le U
\]
already suffices. Markov's inequality and 210 ordered comparisons finish the calculation.

For \(U=250/333\), the growth factor is exactly \(26281/22200\). For \(U=0.762\), it is \(1.18501\). The resulting expressions agree with the reported \(2.353064\times10^{-7}\) and \(5.042763\times10^{-3}\) values.

I also recomputed the unconditional half-ranges across the other supplied delays.

| Delay (\(\mu\mathrm{s}\)) | Half-range |
|---:|---:|
| 0 | 0.8185 |
| 2 | 0.8137 |
| 4 | 0.8198 |
| 6 | 0.8176 |
| 8 | 0.8104 |
| 10 | 0.8024 |
| 12 | 0.8046 |
| 14 | 0.7991 |
| 16 | 0.7900 |
| 18 | 0.7843 |
| 20 | 0.7922 |

Every supplied delay exceeds the proposed ceiling in point estimate. The selected delay is among the least favorable to the claimed statistical discrepancy.

A further union bound over these eleven delays, assuming the same null and sampling conditions throughout, would give an upper bound below \(2.59\times10^{-6}\) for the selected threshold. It would still leave publication selection and experimental dependence unresolved.

**Finding:** The empirical arithmetic is sound. The significance is conditional and exploratory.

### 4.4 Material background and large-background construction

The certificate inequality follows immediately after establishing \(cB\le d(B+1)\). Setting
\[
X=B(1+c),\qquad Y=(B+1)(1-d)
\]
gives \(X+Y\le2B+1\). Therefore
\[
(1+c)(1-d)\le\frac{(2B+1)^2}{4B(B+1)}.
\]
Taking reciprocals has the correct direction, giving
\[
U\ge1-\frac1{(2B+1)^2}.
\]

The crossing is \(B\approx0.59684998\). At \(B=0.6,\epsilon=10^{-3}\), the proposed parameters give
\[
2cx=0.00096,\qquad d(2y-y^2)=0.00096242944,
\]
and \(U=1/1.2582\approx0.7948\).

For the three-row construction, the two contacting rows contribute \(\operatorname{diag}(1,1-4\epsilon)\) and the spectator contributes \(\operatorname{diag}(0,4\epsilon)\). The two ordered mutual labels have combined probability \(1-4\epsilon\). Their Hadamard outcomes contribute \((1-4\epsilon)\Re z\), while the remaining identity-turn contributions sum to zero.

At \(\epsilon=10^{-3}\), the low energy is \(0.4985\), the background is \(498.5\) gap units, and the visibility is \(0.996\).

**Finding:** Both results are correct. The distinction between the limitations of a certificate and an achievable physical visibility is essential and generally well maintained.

The additional weak bound \(V\le\sqrt{1-\epsilon^2}\) mentioned after Proposition 4 is also sound under the phase-only, normalized sharp-sector assumptions. The first ordered endpoint belongs to \(S\) with probability \(E_S\) in the normalized rest frame. Coarse-graining that endpoint gives a classical overlap at most
\[
\sqrt{x(x+\epsilon)}
+\sqrt{(1-x)(1-x-\epsilon)}
\le\sqrt{1-\epsilon^2}.
\]
The manuscript could include this short justification.

### 4.5 Independent optical inequality and mass calculation

Write \(a=xy,\ D=y^2-x^2,\ L=x^2+y^2-2x^2y^2\), and \(z=b+u+iv\), using \(|v|\) where necessary.

Direct expansion gives
\[
L^2-D^2=4a^2(1-x^2)(1-y^2).
\]
Hence
\[
(2ab)^2+D^2\le L^2.
\]
Applying Cauchy–Schwarz to the vectors \((2ab,D)\) and \((u,|v|)\) gives
\[
2abu+D|v|\le aL.
\]
Also,
\[
|z|^2=b^2+2bu+u^2+v^2\le1-L+2bu.
\]
Combining these in the correct direction yields
\[
D|v|\le a(L-2bu)\le a(1-|z|^2).
\]
Since \(a>0\), this proves \(|z|\le1\).

Using \(D\ge2x(y-x)\) and \(1-|z|^2\le2(1-|z|)\), the factors of two cancel, giving
\[
(y-x)|\Im z|\le y(1-|z|).
\]
The manuscript's separate arguments for \(\Re z\le0\), small modulus, and the remaining right-half-disk case establish the angle and chord inequalities. They cover the origin with the stipulated convention.

For multiplication across steps,
\[
|z_j|\le1-\frac{\delta}{\pi}|\Arg z_j|
\le\exp\left(-\frac{\delta}{\pi}|\Arg z_j|\right).
\]
The balanced analyzer gives \(V=2|\rho_{ba}|\), and density-matrix positivity supplies \(2|\rho_{ba}(0)|\le1\). Therefore full winding and \(\delta=f/F\) give
\[
V\le\exp(-2f^2t/F).
\]
The \(2\pi\) from optical angular frequency cancels the \(\pi\) in the angle inequality as required.

At the conservative calcium inputs,
\[
2f^2t=2(4\times10^{14})^2(0.009)
=2.88\times10^{27}\ \mathrm{Hz}.
\]
Consequently,
\[
F_{\min}=\frac{2.88\times10^{27}}{\ln2}
\approx4.1549617\times10^{27}\ \mathrm{Hz}.
\]
Using the supplied conversion \(2.2523427218570323\times10^{23}\ \mathrm{Hz/u}\) gives approximately \(18{,}447.289\ \mathrm u\).

The corresponding reverse fraction at the conservative mass upper bound is
\[
\frac{10^{25}\ln2}{2.88\times10^{27}}
\approx0.002406761<\frac1{400}.
\]

The exponents at \(1\), \(5\) and \(9\) ms are respectively \(-32,-160,-288\). The reported exponential ceilings and directions of the logarithmic mass bounds agree.

The graphical calculation can also be checked directly from `brandl_fig18.json`. For example,
\[
t_{\rm center}=\frac{(165.913+170.523)/2-87.96}{8.026}
\approx9.99975081\ \mathrm{ms},
\]
and
\[
V_{\rm lower}=0.1+
\frac{632.85-(572.905+0.2)}{148.29}
\approx0.50289298.
\]
The downward-rounded graphical bounds and the separate nearest-rounded mass table are consistent.

**Finding:** The signs, factors, normalization and dimensional conversions hold. This is a valid conditional exclusion of the stipulated ion-only mechanism.

### 4.6 Uniform delay-window calculation

The chord inequality gives
\[
\delta\sum_{j=0}^{n-1}|A_j-A_{j+1}|
\le3(|A_0|-|A_n|).
\]
Using
\[
F(t)=\frac{e^{-i\omega t}-1}{-i\omega T}
\]
gives \(|F(t)|\le2/(\omega T)\) and \(F(0)=0\).

Summation by parts produces exactly
\[
F(T)A_n+\sum_{j=0}^{n-1}F(t_{j+1})(A_j-A_{j+1}).
\]
The endpoint \(A_n\) term cancels appropriately against the last increment in the identity. Bounding its modulus alongside the variation gives
\[
\delta|I|\le\frac{2}{\omega T}
\left[\delta|A_n|+3(|A_0|-|A_n|)\right]
\le\frac6{\omega T}.
\]
The constant six is correct. Repeated contact times cause no problem because their integration intervals have zero length.

For the proposed numerical parameters,
\[
\frac6{\delta\omega T}=\frac6{320\pi}
\approx0.00596831<0.00625.
\]

The finite step paths are measurable and bounded. Ordinary integration and averaging over independent measurable trajectory mixtures are justified.

**Finding:** The theorem is sound with the coordinate qualification in Section 3. It establishes a potentially useful experimental discriminator conditional on the specified timing and phase-access model.

### 4.7 Independent Schug sensitivity check

The engine constructs
\[
P=(X^\mathsf TX)^{-1}X^\mathsf T,
\qquad
X_{j,:}=(1,\cos(\pi\varphi_j),\sin(\pi\varphi_j)).
\]
For ordinate errors satisfying \(|e_j|\le B_j\), the coefficient changes obey
\[
|\Delta c|\le\sum_j|P_{2j}|B_j,\qquad
|\Delta s|\le\sum_j|P_{3j}|B_j.
\]
The reverse triangle inequality for the harmonic coefficient vector then gives the radius used in `engine.py`. This is a conservative enclosure. Simultaneous attainment of the two coordinatewise extrema is unnecessary.

The stored coefficients give
\[
\sqrt{2.56071558^2+2.85843415^2}\approx3.837696,
\]
\[
\sqrt{0.03117711^2+0.15643305^2}\approx0.159510.
\]
The stored radii yield the displayed Table 5 intervals.

I additionally checked separation without relying on the stored pseudoinverse. Use the neighboring regular phase grid
\[
\varphi_j^0=0.07+0.08j,\qquad 0\le j<49.
\]
The supplied phases differ from this grid by less than \(0.011\) in units of \(\pi\). The corresponding design matrices therefore satisfy
\[
\|X-X_0\|_2\le7\pi(0.011)<0.242.
\]
The complete 50-point regular grid has Gram matrix \(\operatorname{diag}(50,25,25)\). Removing one row decreases its smallest eigenvalue by at most two. Hence
\[
\sigma_{\min}(X)\ge\sqrt{23}-0.242>4.55.
\]

For the supplied \(\Lambda\) ordinates, comparison with the simple regular-grid curve
\[
5.2+3.8\cos\bigl(\pi(\varphi_j^0+0.25)\bigr)
\]
gives a squared residual sum of approximately \(12.4<16\). For the \(V\) ordinates, comparison with the constant \(3.1\) gives approximately \(5.8<9\).

The largest allowed ordinate perturbations are below \(0.55\) and \(0.38\) pp respectively. Thus even this deliberately loose independent estimate gives
\[
\widehat A_\Lambda
\ge3.8-\frac{4+3.8(0.242)+7(0.55)}{4.55}
>1.87\ \mathrm{pp},
\]
\[
\widehat A_V
\le\frac{3+7(0.38)}{4.55}
<1.25\ \mathrm{pp}.
\]

**Finding:** The separation is robust to the specified perturbations even under substantially looser estimates than those reported. This independently supports the qualitative numerical result. It does not establish the statistical meaning of the printed experimental error bars.

## 5. Confidence

The probabilities below are my assessments of the claims as defined in Section 2. The physical-identification probabilities are judgments under substantial missing information. They are not posterior probabilities calculated from the reported Chernoff bound.

| # | Probability | Reason |
|---|---:|---|
| 1 | 0.999 | Direct determinant algebra, Cauchy–Binet normalization and projector contraction establish the stated edge and excursion results. |
| 2 | 0.998 | The finite-cycle argument, all-frame construction, threshold removal and rational transfer all close. |
| 3 | 0.998 | The weighted induction works for all four first-access cases, including simultaneous access. |
| 4 | 0.999 | Intertwining telescopes exactly, and the mixture result follows by the triangle inequality under its explicit residual premise. |
| 5 | 0.999 | The original supplied counts reproduce the statistic, and the exponential-moment bound has the correct factors and union count. |
| 6 | 0.02 | Low credibility for the entire microscopic and sampling conjunction holding in the actual cavity experiment. The data challenge that conjunction without locating its failure. |
| 7 | 0.999 | The certificate floor and constructive high-visibility example follow by independent elementary calculations. |
| 8 | 0.998 | The geometric identity, angle estimate, analyzer normalization and optical arithmetic are consistent. |
| 9 | 0.65 | The supplied glyph supports the numerical input. The precise full-trial contrast interpretation and participating mass identification lack direct experimental documentation here. |
| 10 | 0.995 | The summation-by-parts argument is complete under a common real-centered phase convention. The present wording admits a consequential ambiguity. |
| 11 | 0.995 | An independent coarse bound confirms deterministic harmonic separation from the supplied coordinates. |
| 12 | 0.999 | Matching the full operational instruments and access rules directly supplies the claimed equality of history probabilities. |

**Confidence in the work as a whole: 0.96.**

Here “the work as a whole” means that the central conditional mathematical results, interpreted in their necessary phase coordinates, and the headline numerical conclusions drawn from the supplied inputs are substantially correct. This number excludes the empirical truth of the microscopic premises, independent authentication of the external data, novelty and successful execution of the distributed package.

## 6. What would change my mind

### Toward a stronger acceptance

- An explicit common-phase-reference statement in the window theorem and a test demonstrating failure when independent phase rotations are allowed.
- A complete executable archive reproducing the published numerical outputs and test inventory from authenticated inputs.
- A preregistered microwave experiment with randomized interleaving, a fixed final pulse, independently calibrated dark-phase generation, complete preparation records and ordered individual outcomes.
- An independent physical derivation of the row groups, their absolute background energies and the relevant detector operations.
- A randomized optical delay-window experiment with calibrated timing-distribution partial sums, documented full-trial normalization and independently characterized reference-field participation.
- Original figure geometry or raw measurement values supporting the Brandl and Schug digitizations, together with the separately claimed photon-interference measurements.

### Toward rejection

- A finite apparatus satisfying all four hypotheses of Theorem 1 while admitting a genuinely nonlinear calibrated phase.
- A legal adaptive tree with the stated sharp sectors, fixed phase-independent reader and bounded diagonal scores exceeding the weighted induction bound.
- A real-centered two-disk multiplier violating the angle or chord inequality, or an admissible common-reference trajectory violating the delay-window bound.
- A discrepancy between authenticated experimental inputs and the supplied count or digitization files that changes a headline result.
- Evidence that the claimed optical contrast had been normalized or selected in a way incompatible with the adopted Ramsey observable, without a valid replacement analysis.
- Promotion of the present conditional exclusions into a claim of experimentally established failure of standard quantum mechanics or a general exclusion of all exchange-based clock dynamics.

## 7. Not checked

- **Execution.** I did not run Python, regenerate the JSON outputs, execute the 24 reported tests or independently compute any file digest. `TESTS.txt` is evidence of a recorded test run. An executable environment and complete directory tree would be required for independent reproduction.
- **External provenance.** I could compare the digest strings repeated across the supplied texts, but could not authenticate them against Zenodo, the original publications or the referenced repository. I could not verify the licensing history or completeness of those external archives.
- **Original experimental figures.** The Brandl and Schug PDFs were unavailable. The supplied coordinates permit downstream calculations, while independent verification of marker identity, axis calibration, tick residuals and error-bar extraction requires the source PDFs or original numerical data.
- **Shot-level behavior.** Acquisition order, temporal correlations, drift, randomized settings, pairing conventions and preparation correlations are unavailable. The aggregate CSVs cannot resolve these questions.
- **Experimental meaning.** The supplied texts do not establish the actual microscopic row assignment, absolute mode background, exterior optical phase, ensemble-angle winding, true detector normalization or absence of history-dependent feedback.
- **Detailed numerical replication.** I checked the supplied calculation methods, output consistency and selected independent calculations. I did not independently recompute every floating-point trigonometric sum, pseudoinverse entry, numerical sweep or mutation-test result.
- **Literature and priority.** The supplied bibliography permits an internal citation audit. Verification of DOI destinations, publication contents, historical priority and possible prior mathematical results requires external literature access.
- **Typesetting and branding.** The extracted text permits comparison of substantive manuscript content. Independent compilation, inspection of rendered equations and plots, and verification against any institutional branding restrictions require the missing graphic and font assets, a compiled PDF and an explicit branding specification.
