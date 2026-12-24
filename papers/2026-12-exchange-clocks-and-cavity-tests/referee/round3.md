<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:14:45.061885+00:00, input_sha256=04b1f43d4e4272f5fe6abb19f20eee555d6610cbe261eb01f052430099a3619c -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The six principal mathematical theorems survive my examination under their stated mathematical hypotheses. The microwave count calculation is reproducible from the supplied CSV, and the optical mass calculation follows from the supplied graphical inputs under substantial additional physical assumptions. The most important problem is that the abstract's optical exclusion omits the restriction on access to dark contact histories, without which the exclusion can fail even when the optical winding requirement is satisfied. There is also a small but genuine directed-rounding error in the graphical lower bounds. The companion provides useful numerical verification, although its advertised coverage exceeds what its implementation actually checks.

## 2. Claims

I inspected all twenty source files enumerated in `MANIFEST.txt`, together with the manifest itself. The following assessments distinguish mathematical implications from claims about experimental apparatuses.

The common mathematical hypotheses for Claims 1–3 and 6 are those of Definition 1. The sets of rows, kinds and orthogonal configurations are finite, with at least two rows and one kind. Each configuration has positive total determinant. All ordered distinct-row pairs and kinds are included, the nonnegative kind weights sum to one at every squared area, and each contact has a unitary configuration matrix satisfying the spectator and two-row left-unitary support rules. The Kraus operators have the stipulated determinant probabilities. Different contact labels are exclusive classical alternatives. These are explicit model premises.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The instrument is normalized, preserves total four-momentum, allows only spacelike nonzero single-contact transfers across fixed cuts, and satisfies the excursion inequality. | PROVED | §2, Definition 1, Proposition 1, (1)–(4) | Correct under the common hypotheses. The transfer claim requires an active edge and fixed row subset. The excursion result requires a fixed credit \(P\), the stated orthogonal partition and finite unmeasured evolution. It does not prohibit composite timelike transfers. |
| 2 | One genuinely deflecting collision forces linear energy dependence of the universal row phase. Swaps alone permit quadratic dependence. | PROVED | §3, Theorem 1, Proposition 2, (5)–(10) | Correct. Requires a universal unit-modulus energy-only function, continuity in nonnegative energy, zero-energy normalization, identity at zero shift, composition for all real shifts, resolved covariance for every input matrix in every right \(\mathrm{SL}(2,\mathbb C)\) frame, an active edge with \(\alpha\beta\ne0\), and complete calibration at energy one. The relative-phase formula additionally requires equal total credit and the specified two subset shifts. The countermodel assumes row permutations up to phases on every active edge. |
| 3 | Adaptive first-access readout has the stated contrast ceiling, with a sufficient late-pulse reduction and a common-mixture correction. | PROVED | §4.1–4.2, Lemma 1, Theorem 2, Proposition 3, (11)–(17) | Correct. Requires \(Q=I\) on occupied configurations, fixed holdings and groups, opposite sharp branch energies with positive gaps, a common finite reader with exclusive histories, allowed history-dependent contacts, diagonal terminal scores in \([-1,1]\), and unit input phases. The general certificate requires \(0\le d<1,\ c\ge d\) and both hit-ratio inequalities. The numerical ceiling uses both gaps at most \(10^{-3}\) and both backgrounds at most half their gaps. Pointwise convergent limits are covered. The pulse and mixture extensions require the additional hypotheses examined below. |
| 4 | The selected microwave scan has half-range \(3961/5000\), with the stated ordered-pair Chernoff upper bound under its null. | PROVED | §4.3, Table 2, Theorem 3, (18), `engine.py` | The arithmetic and probability inequality are correct. The theorem assumes fifteen settings, 5,000 attempts each, scores in \(\{-1,0,1\}\), mutual independence of the 10,000 scores in every two-setting comparison, the paired expectation ceiling at every trial, nonnegative threshold, and tilt \(11/10\). No independence between different pair comparisons is needed. |
| 5 | The actual microwave implementation supplies the microscopic and sampling hypotheses needed to interpret that tail bound as a physical exclusion. | ASSUMED | Introduction, §4.2, Remark 2, Table 6 | Explicitly acknowledged as an exploratory conjunction. The archive establishes counts and denominators. It supplies neither the microscopic encoding and pulse intertwining nor the required independence. A randomized, independently calibrated stored-phase experiment with ordered trial records would test the bridge. |
| 6 | Passive offsets preserve the ceiling. The pricing family has the stated collective-background floor. Permanent records can coexist with \(99.6\%\) visibility. | PROVED | §5, Theorem 4, Proposition 4, (19)–(20) | Correct for an input-support identity \(E_U=b_0+E_S\), or for \(B>0,\epsilon>0\) and the stated valid pricing inequalities, with \(B\epsilon<2\) for the second rearrangement. The construction requires \(0<\epsilon<1/4\), the specified two configurations and three rows, balanced input, single kind, prescribed Hadamard/identity turns and signed diagonal score. The floor concerns the certificate family. |
| 7 | Two-disk geometry constrains coherence, accumulated principal angles, and the required carrier mass. | PROVED | §6.1, Theorem 5, (21)–(27), Corollary 1 | Correct for \(0<x\le y\le1\), real \(b\ge0\) and the two stated disk bounds on the actual phase-referenced multiplier. Physical realization requires normalized stationary levels, sharp determinant shares, scalar label updates and exclusive records. Accumulation requires a finite multiplicative reduced-coherence sequence, zero exterior phase in the fixed reference, a uniform positive fractional gap, and a fixed balanced history-blind analyzer scanned only in phase. The mass result additionally requires \((y_j-x_j)F=fy_j\), positive \(f,t\), full ensemble-angle winding and \(0<V<1\). |
| 8 | The Brandl graphical point represents at least \(50\%\) full-trial analyzer contrast at a delay of at least \(9\) ms, and the ion is the relevant carrier. | IDENTIFIED | §6.2, Corollary 1, Table 4, `brandl_fig18.json` | The supplied glyph geometry supports the conservative graphical numbers. Their connection to the theorem's density-matrix contrast and the physical carrier assignment is unverified. The manuscript acknowledges this. Trial-level normalization, analyzer characterization and an independent carrier model would test these identifications. The graphical point itself does not establish optical winding. |
| 9 | Independent uniform sampling of the readout delay gives the winding-free demodulation bound. | PROVED | §6.3, Theorem 6, (28) | Correct for \(T,\omega>0\), a finite nondecreasing schedule from zero to \(T\), a piecewise constant multiplicative coherence with \(\lvert A_0\rvert\le1\), the phase-referenced disk constraints with positive mass shares and \(0<\delta\le1\), and measurable mixtures independent of the sampled delay. The coherent comparator is exact. The proposed experiment remains unperformed. |
| 10 | The supplied Schug depletion coordinates distinguish the two fitted first-harmonic amplitudes under simultaneous bounded ordinate perturbations. | ARGUED | §6.4, Table 5, `schug_fig10.json`, `engine.py` | Valid numerical and deterministic sensitivity argument. It requires the supplied 49 phases and ordinates per scheme, a full-rank three-column design, fixed horizontal coordinates, and the specified independent coordinate bounds. The physical interpretation of later selected-photon interference comes from the cited experiment. It is not independently reconstructed here. |
| 11 | Operationally matched descriptions predict the same recorded histories, and the supplied comparisons establish no departure from ordinary quantum mechanics. | ARGUED | §7.2–7.3 | Valid within the stipulated matching of preparations, instruments, accessible records and readouts. The equivalence largely follows from those stipulations. It establishes no general equivalence theorem for arbitrary alternative microscopic dynamics. |
| 12 | The companion reproduces the numerical calculations and verifies the advertised exact manuscript coverage. | ARGUED | Data Availability, `README.md`, `reproduce.py`, `check_paper.py`, tests | Substantial computational support exists. The exact-grid coverage claim is too broad. The complete distribution needed for the advertised command is absent from the supplied room. |

## 3. Problems

### P0 — A certified graphical lower bound is rounded in the wrong direction

**Location:** `main.tex`, §6.2, paragraph preceding Corollary 1. Compare `brandl_fig18.json`, `engine.py::compute_brandl_fig18` and `results.json`.

The manuscript reports

> “whole-glyph plus \(0.2\,\mathrm{pt}\) margin lower bounds \((9.68764\,\mathrm{ms},\;0.502893)\).”

The actual vertical calculation is

\[
0.1+\frac{632.85-(572.905+0.2)}{148.29}
=0.502892979971677\ldots
\]

Consequently, \(0.502893\) exceeds the calculated lower bound by approximately \(2.003\times10^{-8}\). The lower-bound direction is literally false at the printed precision.

There is a related precision problem in the phrase

> “unrounded center \((9.99975\,\mathrm{ms},\;0.523565)\).”

The companion actually uses

\[
(9.999750809867933,\;0.5235653112145124).
\]

This distinction matters at the last claimed digit of the center mass certificate. With the companion's mass conversion constant, the displayed shortened coordinates give approximately \(21,955.19\,\mathrm u\), whereas the full coordinates give \(21,955.212538\ldots\,\mathrm u\). Only the latter supports the printed downward-rounded \(21,955.2\,\mathrm u\) lower bound.

**Fix:** Print \(0.502892\) as a six-decimal lower bound, or use more digits. Describe the center coordinates as approximate and explicitly state that the mass certificates use the full geometry conversion. Add a directed check of the graphical lower bounds themselves.

This is an isolated numerical certification defect. The conservative \(9\) ms, \(0.50\) comparison and its mass conclusion are unaffected.

### P1 — The optical abstract omits a mathematically essential reader restriction

**Location:** `main.tex`, abstract, compared with Theorem 5 and Remark 3. The omission also appears in `main_extracted.txt`.

The abstract says

> “assigning the \(729\,\mathrm{nm}\) transition ... to stationary levels whose exclusive internal contacts resolve every optical turn in ensemble overlap angles requires carrier mass equivalent \(\ge 4.1549\times10^{27}\,\mathrm{Hz}\) ...”

The actual theorem requires

> “a history-blind fixed balanced Ramsey analyzer whose scan varies only the analyzer phase \(\phi\) without access to the dark contact labels.”

The distinction is consequential even under full winding. The manuscript's own feedback example establishes the problem for a nonwinding sequence. The following extension shows why the abstract needs the restriction in the optical application itself.

Use the three-row construction of Proposition 4 with the second diagonal entry of the rotating two-row block equal to \(\sqrt{1-\lambda}\), spectator row \((0,\sqrt{\lambda})\), and variable rotation angles. Set

\[
\lambda=0.01,\qquad S=\{0,2\},\qquad
y^2=\lambda/2,\qquad x=(1-\delta)y,
\]

choosing the two angles to realize the respective internal probabilities \(x^2,y^2\). Set \(F=9\times10^{24}\,\mathrm{Hz}\) and \(\delta=f/F\) at the supplied calcium frequency, so \(\delta<5\times10^{-11}\).

For each dark opportunity, use \(\operatorname{diag}(1,i)\) on internal labels and identity otherwise. These are legal scalar stationary turns. The step overlap is

\[
z=1-\lambda+
\sqrt{(\lambda-x^2)(\lambda-y^2)}+i xy.
\]

The exterior contribution is real and positive. Since \(|z|\le1\), its principal angle is at least \(xy>0.00499\). Taking \(N=5\times10^{15}\) opportunities supplies more than the required ensemble-angle budget at \(9\) ms.

A reader with access to the count \(m\) of internal contacts can compensate their phase by \(i^{-m}\) in its final mutual-contact turn. The corrected single-step overlap is

\[
A=1-\lambda+
\sqrt{(\lambda-x^2)(\lambda-y^2)}+xy.
\]

Directly,

\[
1-A=\frac12\left[
(y-x)^2+
\left(\sqrt{\lambda-x^2}-\sqrt{\lambda-y^2}\right)^2
\right]\le (y-x)^2.
\]

The last inequality uses \(y^2=\lambda/2\). Hence \(N(1-A)<6.25\times10^{-8}\). The final mutual-contact Hadamard yields an all-trial half-range \((1-\lambda)A^N>0.98999\).

Thus the mass exclusion fails for this history-aware reader despite the stipulated optical winding and fractional gap. This construction lies outside Theorem 5 and leaves its proof intact.

**Fix:** State the history-blind, multiplicative-coherence and fixed-exterior-reference premises in the abstract's optical claim. Retain the explicit limitations already present in the body.

### P1 — The late-pulse condition is sufficient, while several passages imply necessity

**Location:** `main.tex`, §4.2 introductory paragraph, Remark 2, §7.1, and the microwave abstract.

Section 4.2 calls (16)

> “the exact microscopic condition under which a second-pulse scan reduces to Theorem 2.”

Proposition 3 correctly calls it

> “Sufficient microscopic covariance.”

The distinction is elementary. Replace every allowed \(U_t(k)\) satisfying (16) by \(e^{i\gamma_k(t)}U_t(k)\). These label-dependent scalar phases cancel from every resolved density-matrix map. All history probabilities and scores remain unchanged, while (16) generally fails.

Likewise, mutual independence and a paired-trial ceiling are sufficient conditions for the displayed Chernoff proof. They are not necessary conditions for obtaining that numerical tail inequality under every possible probability law. An expectation ceiling averaged over the entire two-setting comparison would also suffice for the same AM–GM bound under independence.

The abstract presents the microwave comparison without explicitly mentioning the microscopic second-pulse condition. The body explains that varying the second pulse can otherwise synthesize a fringe unrelated to the stored phase.

**Fix:** Consistently call (16) a sufficient reduction, allow the immaterial label phases if desired, and state that the experimental comparison assumes a phase-only input variation or a justified equivalent readout. Qualify the suggestion in §7.1 that the proposed controls would isolate the underlying physical law completely.

### P1 — The statement about spectroscopy and visibility is stronger than the construction establishes

**Location:** `main.tex`, paragraph following Proposition 4.

The manuscript says

> “transition spectroscopy alone cannot yield a visibility obstruction from permanent contact records without an independent physical identification of the mode's absolute background energy.”

The construction establishes that a strong, background-independent ceiling near \(75\%\) cannot hold generally, and permits visibility approaching one as the normalized gap tends to zero.

For a *fixed known normalized gap*, there is still a background-independent obstruction derivable directly from Definition 1. In the normalized rest frame, the probability that the first ordered endpoint lies in \(S\) is

\[
p(v_1\in S)
=\frac{p_{\rm hit}(S)+p_{\rm int}(S)}2
=\frac{2e-\det Q_S+\det Q_S}{2}=e.
\]

For the two sharp branches, coarse-graining the first label to this endpoint event therefore gives probabilities \(x\) and \(y=x+\epsilon\). Cauchy–Schwarz on the subsequent bounded-score readout gives

\[
V\le \sum_k\sqrt{P_kQ_k}
\le \sqrt{xy}+\sqrt{(1-x)(1-y)}
\le\sqrt{1-\epsilon^2}.
\]

Here \(P_k,Q_k\) are the first-label distributions of the normalized branches. The final inequality follows by squaring, or from the elementary two-outcome overlap identity.

This is very weak for microwave gaps. It is nevertheless strictly below one for every fixed positive normalized gap. Spectroscopy in ordinary frequency units does not independently supply the total apparatus energy needed to determine that gap.

**Fix:** Restrict the conclusion to the failure of a strong universal visibility ceiling from the transition frequency alone, or to the impossibility of obtaining a fixed deficit uniformly as \(\epsilon\) becomes small. Preserve the distinction between laboratory frequency and normalized energy gap.

### P1 — Exact-grid verification is overstated

**Location:** `README.md`, coverage inventory, `check_paper.py::check`, `engine.py::run_all`, `fixtures.json`, `test_mutations.py`.

The README advertises

> “exact-grid TikZ blocks”

and the checker describes the background and optical curves as exact grids.

For the background curve, the implementation checks only that it finds 24 coordinates and that each supplied ordinate agrees with the function at its supplied abscissa. For the optical curves, it similarly checks the count of 15 and the pointwise formula.

It never compares the ordered abscissas against an expected grid. Replacing one valid coordinate pair with another existing pair preserves the count and passes these particular checks despite leaving a duplicate and a missing sample.

Moreover, the exported grids and plotted grids differ.

| Curve | Manuscript | Exported results and fixtures |
|---|---|---|
| Background floor | 24 points, through \(B=3\), including \(0.60,1.20,1.40,1.60,1.80\) | 25 points, through \(B=5\), including \(0.59685,0.65,1.25,1.50,4,5\) |
| Optical mass curves | Includes \(18.0\) ms | Includes \(18.2\) ms instead |

These differences do not establish a wrong function value. They establish that the advertised correspondence of exact grids has not been verified.

Several summary and disposition checks are also substring-presence checks. For example, a summary inequality can be reversed while retaining the numerical substring the checker seeks.

**Fix:** Store canonical grids or explicitly distinguish plotting and exported grids. Check abscissas in order, uniqueness, all required coordinates and applicable inequality directions. Add mutations that preserve point counts while changing the grid.

### P1 — The Schug comparison establishes a narrower empirical result than the introduction suggests

**Location:** `main.tex`, Introduction, §6.4, Table 6, `schug_fig10.json`.

The introduction says

> “We confront these bounds directly with three published laboratory datasets.”

The Schug analysis computes two depletion harmonics. No exchange-apparatus encoding, predicted numerical depletion amplitude or exchange-specific null hypothesis is supplied for either configuration. The accompanying numerical source contains depletion ordinates and bars only.

The statement in §6.4 that

> “Both preparations can exhibit interference in a later mode-selected scattered photon”

may accurately describe the cited experiment, but it cannot be independently checked from these coordinates.

**Fix:** Describe Schug as a separate operational illustration and quantitative reanalysis of depletion data. Supply the relevant later-photon measurements and their normalization if the separation between both observables is to count as a directly reproduced experimental comparison.

### P1 — Some advertised tests exercise formulas without independently testing the asserted mechanism

**Location:** `test_model.py`, especially `test_history_aware_feedback_exceeds_reduced_coherence`, `test_legal_definition1_adaptive_tree_intertwining_and_mixture`, and `test_exported_curve_equations_consistent`.

The feedback test sets \(z=r\), evaluates the manuscript's feedback formula and checks that one scalar exceeds another. It does not construct the dark Kraus operators, enumerate the histories or compute the feedback measurement from those histories.

The adaptive-tree test is substantially better. It uses actual legal row configurations and Kraus actions. Its depth is two, its adaptive turn choice mainly depends on history length, and the explicit support-rule check runs only at the root. The exported-curve test regenerates fixtures and checks them using the same underlying functions that generated them.

**Fix:** Add an independent history enumeration for the feedback example, support checks at every visited node, outcome-dependent reader choices at equal depth, and independent numerical or algebraic reference values for exported curves. These are coverage limitations. They do not overturn the analytic proofs.

### P2 — The provenance labels mix some imported quantities with computations

**Location:** Tables 1, 3 and 4, `README.md`, `engine.py::run_all`, `results.json`.

Table 3 is labelled `[Calculated]` although its frequency column is imported. Table 4 contains the externally reported Chwalla contrast. Their captions provide useful source information, so the origin is recoverable.

The `[Calculated]` Schug result object includes the imported source attribution, PDF digest and chosen digitization margin. The claimed Schug maximum tick residual of \(0.0178\) pt is absent from the supplied digitization JSON. The Brandl geometry file includes an additional text residual that is not discussed or propagated.

**Fix:** Label imported columns or metadata separately. Record the calibration-residual calculations and distinguish selected perturbation allowances from measured errors. Retain the explicit warning that glyph geometry carries no statistical coverage.

### P2 — Two statistical explanations need qualification

**Location:** `main.tex`, §4.3 and Remark 2.

The statement that unconditional scoring ensures failed preparations

> “cannot bias the result upward”

is too general. With identical positive conditional means at two settings and different preparation success rates, zero-scoring failures can create a nonzero unconditional range. For the particular observed positive and negative extremes, unconditional scoring does reduce the range relative to initialized normalization.

The Walsh-sign illustration correctly identifies a mechanism by which pairwise independence is insufficient, but it specifies only one of the two compared settings. Its numerical half-range example can be completed by taking the other setting to have independently generated scores of mean \(-0.8\), giving a true half-range of \(0.4\).

**Fix:** State the observed normalization comparison directly and complete the second-setting distribution in the Walsh example.

## 4. What is solid

### 4.1 Independent rederivation of the spacelike transfer and phase-selection result

I checked the signs, factors and domain restrictions in Proposition 1 and Theorem 1.

**Step 1.** For an ordered crossing contact, write \(B\) for the incoming pair and \(l=(\alpha,\beta)\) for the first row of the row unitary. Then

\[
\Delta Q_S=B^\dagger
\begin{pmatrix}
-|\beta|^2&\bar\alpha\beta\\
\alpha\bar\beta&|\beta|^2
\end{pmatrix}B.
\]

The inner determinant is

\[
-|\beta|^4-|\alpha|^2|\beta|^2=-|\beta|^2.
\]

Therefore

\[
\det\Delta Q_S=-|\beta|^2|\det B|^2.
\]

An active edge has invertible \(B\). A nonzero transfer then requires \(\beta\ne0\). Reversing the cut negates the matrix and preserves its two-dimensional determinant. The negative sign and the absence of a factor of four are correct.

**Step 2.** Resolved covariance evaluated on matrix units shows that every active edge has the same ratio \(D_j/D_i=u(t)\) in a fixed frame. Unitarity and probability preservation guarantee successors of active configurations. Finiteness supplies a cycle of length \(m\), giving \(u(t)^m=1\).

Since the same cycle exists at shift \(t/m\),

\[
u(t)=u(t/m)^m=1.
\]

This eliminates the apparent phase ambiguity without temporal continuity. The reasoning would fail if the covariance premise concerned only diagonal probabilities.

**Step 3.** Set \(D=\det B\) and \(d=|D|^2/4\). For \(0<a<b\) with \(ab\ge d\), choose

\[
r=\sqrt{2a},\qquad w=D/r,\qquad
s=2b-|w|^2\ge0.
\]

Take \(y\) with \(|y|^2=s\) and \(\beta y\) in quadrature with \(\alpha r\), as in the manuscript. Then

\[
F=\begin{pmatrix}r&0\\y&w\end{pmatrix},
\qquad g=B^{-1}F
\]

has \(\det g=1\). The outgoing energy is

\[
\frac{|\alpha r+\beta y|^2+|\beta w|^2}{2}
=|\alpha|^2a+|\beta|^2b.
\]

This verifies both the threshold \(d\) and the normalization \(E=\|u\|^2/2\).

**Step 4.** At fixed midpoint \(m\), the split radius contracts by

\[
q=\big||\alpha|^2-|\beta|^2\big|<1.
\]

The feasibility product increases under contraction. Iteration and continuity in energy give the midpoint identity above threshold. This is equivalent to the manuscript's compactness argument.

For arbitrary positive \(a<b\), the four pairs constructed with \(h\ge d/a\) all remain feasible. The two equal-sum identities multiply to cancel the auxiliary phase factors. Continuity at zero then gives energy multiplicativity on the entire nonnegative half-line.

**Step 5.** For integers \(p\ge0,\ q\ge1\),

\[
\chi_t(p/q)
=\chi_{t/q}(p/q)^q
=\chi_{t/q}(p)
=\chi_{t/q}(1)^p
=e^{i\kappa tp/q}.
\]

Continuity in energy finishes the result. Equal total energy supplies the minus sign in the complementary energy difference, yielding \(T-R\).

Every substantive step holds. Complete calibration supplies the time dependence at one energy. The deflecting collision and all-frame covariance supply the nontrivial extension in energy.

### 4.2 Independent rederivation of the adaptive ceiling

Cauchy–Binet gives

\[
p_{\rm outside}=\det(I-Q_S)
=1-2e+\det Q_S.
\]

The two nonnegative eigenvalues of \(Q_S\) sum to \(2e\). Thus \(0\le\det Q_S\le e^2\), giving the stated hit bounds. Outside contacts preserve every individual row in \(S\), which is sufficient to preserve sharpness even along adaptive histories.

For the induction, put \(R^2=(1+c)(1-d)\). The products of the two pricing weights in the four first-touch cases are

\[
1,\quad R^2,\quad R^2,\quad(1+c-d)^2.
\]

The simultaneous case works because

\[
1+c-d-R^2=cd\ge0.
\]

The terminal difference vanishes with any untouched mode. Otherwise its absolute value is at most \(4\|a\|\|b\|\), since \(|z-z'|\le2\).

At an internal node, weighted AM–GM gives the upper bound

\[
\begin{aligned}
2\|a\|\|b\|\sum_k
R^{\alpha_k+\beta_k}\|K_ka\|\|K_kb\|
&\le 2\|a\|^2\|b\|^2\\
&\quad+i_S\left[cH_S(a)\|b\|^2-dH_S(b)\|a\|^2\right]\\
&\quad+i_T\left[cH_T(b)\|a\|^2-dH_T(a)\|b\|^2\right].
\end{aligned}
\]

Both bracketed terms are nonpositive by the respective sharp-sector hit bounds. The induction therefore closes, including simultaneous touches. Disjointness of the groups is unnecessary.

At the root,

\[
\frac{|\Delta\mathcal M|}{2}
\le\frac{2\|a\|\|b\|}{R^2}
\le\frac{\|a\|^2+\|b\|^2}{R^2}.
\]

For the numerical choice, write the ratio as

\[
\frac{x}{x+\epsilon}\frac{2}{2-x-\epsilon}
\le\frac13\frac{2}{2-3/2000}
=\frac{4000}{11991}<\frac{167}{500}.
\]

Consequently,

\[
\frac1{R^2}=\frac1{2(333/500)}=\frac{250}{333}.
\]

The factors of two are correct throughout. This is a rigorous upper bound. Optimality is not established.

The pulse reduction is correct under unchanged probabilities, corresponding tree nodes and terminal scores, and the local intertwining equation. The mixture bound also follows directly for common qualifying masses totaling at most \(1-\eta\) and the stipulated exceptional and error contribution at most \(\eta+\delta\).

### 4.3 Independent count and probability calculation

The selected row of `chou_counts.csv` agrees with the reported fifteen-setting count table and the corresponding entries of both frozen JSON outputs.

The two decisive signed counts are

\[
3969-81=3888,\qquad31-4065=-4034.
\]

The failed-preparation counts sum to \(2,234\), leaving \(72,766\) initialized attempts from \(75,000\).

Thus

\[
V_{\rm obs}=\frac{3888+4034}{10000}=0.7922.
\]

The alternative initialized statistic is

\[
\frac12\left(\frac{3888}{4855}+\frac{4034}{4859}\right)
=\frac{19238431}{23590445}.
\]

The code correctly uses the raw count columns. The archive's precomputed logical observable has a different sign convention and normalization.

For the tail bound, with \(t=1.1\),

\[
\frac{t^2-1}{2}=\frac{21}{200}.
\]

The chord inequality on the three permitted exponents is correct. Applying AM–GM to the two factors for each paired attempt gives the stated squared growth factor. Mutual independence justifies multiplication over all attempts.

The observed exponent is

\[
B=10000+3888+4034=17922.
\]

At \(U=250/333\), the exact expression becomes

\[
210\left(\frac{26281}{22200}\right)^{10000}
\left(\frac{10}{11}\right)^{17922}.
\]

This is consistent with the recorded \(2.353064155\ldots\times10^{-7}\). The rational block calculation also has the right direction, since \(80\cdot125=10000\) and \(80\cdot224=17920\le17922\).

The manuscript correctly discloses the scope of the union bound. For perspective, applying an additional eleven-delay union bound under corresponding null hypotheses at every delay would give at most \(2.5894\times10^{-6}\) for this threshold. That calculation would still leave publication selection and the physical sampling premises unresolved.

### 4.4 Collective background and explicit counterexample

The passive-offset proof is exact because the two phase-encoded vectors differ by a single global phase on the preparation support.

For the pricing floor, the hypotheses imply \(cB\le d(B+1)\). Therefore

\[
B(1+c)+(B+1)(1-d)\le2B+1.
\]

AM–GM yields

\[
U\ge\frac{4B(B+1)}{(2B+1)^2}.
\]

The relaxed crossing \(B=0.5968499827\ldots\) and both microwave mass-scale deficits agree with the companion values.

For Proposition 4, the two rotating rows contribute \(\operatorname{diag}(1,1-4\epsilon)\) to total credit, and the third row supplies the missing \(4\epsilon\). The mutual ordered labels have combined probability \(1-4\epsilon\). Their Hadamard readout supplies exactly \((1-4\epsilon)\Re z\). The remaining labels have equal total probability on the two configurations and contribute zero signed expectation in aggregate.

The example is a valid existence result within Definition 1.

### 4.5 Independent rederivation of the optical inequalities and mass budget

Let

\[
a=xy,\quad D=y^2-x^2,\quad
L=x^2+y^2-2x^2y^2,
\quad u=\Re z-b,\quad v=|\Im z|.
\]

The key identity follows from

\[
L-D=2x^2(1-y^2),\qquad
L+D=2y^2(1-x^2).
\]

Multiplication gives

\[
L^2-D^2=4a^2(1-x^2)(1-y^2)\ge4a^2b^2.
\]

Cauchy–Schwarz and \(u^2+v^2\le a^2\) now imply

\[
2abu+Dv\le aL.
\]

Also,

\[
|z|^2=b^2+2bu+u^2+v^2\le1-L+2bu.
\]

Combining the inequalities in the correct direction gives

\[
D v\le a(L-2bu)\le a(1-|z|^2).
\]

This establishes (22), including \(|z|\le1\). Dividing the weaker inequality obtained from \(D\ge2x(y-x)\) and \(1-|z|^2\le2(1-|z|)\) gives (27).

For the angle estimate, the manuscript's division into small modulus, right half-plane with larger modulus, and left half-plane is exhaustive. On the left half-plane, the nonnegative disk center implies \(|z|\le xy\le x\). The chord inequality follows from the same estimates. The convention at \(z=0\) causes no gap.

Under multiplicative evolution, the angle inequality implies

\[
\prod_j|z_j|
\le \exp\left[-\frac{\delta}{\pi}\sum_j|\Arg z_j|\right].
\]

The initial density matrix has \(|\rho_{ba}(0)|\le1/2\). A balanced analyzer's signed contrast is \(2|\rho_{ba}|\), so the normalization is correct.

Substitution of \(\delta=f/F\) and the winding premise gives the exponent \(-2f^2t/F\). At the conservative inputs,

\[
2f^2t=2(4\times10^{14})^2(0.009)
=2.88\times10^{27},
\]

and hence

\[
F_{\min}=\frac{2.88\times10^{27}}{\ln2}
=4.1549617178\ldots\times10^{27}\,\mathrm{Hz}.
\]

Using the supplied mass conversion gives \(18,447.2890\ldots\,\mathrm u\). The two conservative downward-rounded certificates are valid independently.

The reverse cycle-share limit is

\[
\frac{\ln2}{288}=0.0024067610\ldots<\frac1{400}.
\]

At \(5\) ms and \(F=10^{25}\,\mathrm{Hz}\), the exponent is \(-160\). At \(1\) ms it is \(-32\). These values and the reported exponential magnitudes are correct.

### 4.6 Uniform-window theorem

The chord inequality gives the exact variation estimate

\[
\delta\sum_{j=0}^{n-1}|A_j-A_{j+1}|
\le3(|A_0|-|A_n|).
\]

The primitive in the manuscript has the correct negative-frequency sign. Its modulus is bounded by \(2/(\omega T)\). Summation by parts gives the endpoint \(F(T)A_n\) with positive sign and the differences \(A_j-A_{j+1}\).

The resulting constant is \(3\cdot2=6\). The numerical bound is

\[
\frac6{320\pi}=0.0059683104\ldots<\frac1{160}.
\]

Repeated contact times do not create an integrability problem. Finite piecewise constant paths are integrable, and boundedness permits the stipulated measurable classical averaging. Schedule independence is essential to the mixture argument.

The experimental feasibility of sampling the necessary optical phases is a separate question.

### 4.7 Schug regression and deterministic separation

The supplied OLS implementation constructs the correct design matrix using phases expressed in units of \(\pi\). The inverse formula and coefficient ordering are correct.

Writing \(P=(X^\top X)^{-1}X^\top\), the allowed perturbations satisfy

\[
|\Delta\beta_j|\le \sum_k|P_{jk}|b_k.
\]

The Euclidean combination of the cosine and sine bounds controls the amplitude by the reverse triangle inequality. This is a conservative enclosure. Simultaneous attainment of the two separate coefficient extrema is unnecessary.

I also checked separation independently using a looser estimate. For the 49 phase indices \(k=0,\ldots,48\), the supplied phases differ from \(0.07+0.08k\) by less than \(0.011\). The corresponding complete 50-point reference design has Gram eigenvalues \(50,25,25\). Removing one row lowers its smallest eigenvalue by at most two. The actual design therefore satisfies

\[
\sigma_{\min}(X)\ge\sqrt{23}-7\pi(0.011)>4.55.
\]

Using the supplied ordinates, the approximate reference signal

\[
5.2-3.8\cos(2\pi(k-8)/25)
\]

has squared residual sum below \(16\) for the \(\Lambda\) data. The constant \(3.1\) has squared residual sum below \(9\) for the \(V\) data. The largest supplied half-bars plus the chosen margin are below \(0.55\) and \(0.38\) pp respectively.

Accounting also for the phase-grid approximation, these estimates give a perturbed \(\Lambda\) amplitude above \(1.87\) pp and a perturbed \(V\) amplitude below \(1.25\) pp. Even this deliberately loose independent calculation separates the schemes.

The frozen output's sharper intervals are consistent with the stated algorithm. Their interpretation as deterministic sensitivity bounds is appropriate. They do not constitute confidence intervals.

### 4.8 Attribution, presentation and source consistency

The manuscript attributes the principal standard ingredients to identifiable sources and names the elementary inequalities it uses. The specialized proofs are supplied explicitly. I found no demonstrated instance of a standard result dishonestly represented as an original discovery.

The extracted text is substantially consistent with the TeX source. Several conjugation marks, fractions and superscripts become displaced in extraction. The TeX resolves those ambiguities.

I found no Lean or proof-assistant references, AI-generation remnants, unresolved internal citation commands or unexplained project terminology that changes the mathematics. The named institutional style package and reproducibility references are identifiable publication infrastructure. No list of forbidden brand strings was supplied.

## 5. Confidence

The following probabilities express my assessment of the individual claims as scoped in Section 2. They are judgments from the supplied evidence, not formal posterior probabilities or experimental significance levels.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Instrument and spacelike-transfer mathematics | 99.99% | Direct determinant identities and a valid positive-map norm argument. |
| 2. Phase selection and swap countermodel | 99.9% | The cycle, quadrature, threshold-removal and rational-extension arguments all check. |
| 3. Adaptive contrast and pulse/mixture implications | 99.8% | The induction closes with correct normalization and explicit sufficient hypotheses. |
| 4. Selected counts and conditional Chernoff inequality | 99.99% | Direct CSV arithmetic and a valid moment-generating-function bound. |
| 5. Actual microwave experiment satisfying the complete physical and sampling null | 1% | The observed statistic strongly challenges this conjunction, and the microscopic premises have no independent certification here. |
| 6. Background floor and high-visibility existence construction | 99.9% | Correct constrained AM–GM argument and explicit legal apparatus. |
| 7. Optical inequalities and conservative conditional mass budget | 99.9% | Independent algebraic and numerical reconstruction succeeds. |
| 8. Brandl graphical point being a valid lower input for the theorem's full-trial contrast | 65% | The geometry supports it, while normalization, pointwise uncertainty and analyzer access are insufficiently documented here. |
| 9. Uniform continuous-window theorem | 99.9% | A finite variation estimate and exact summation by parts suffice. |
| 10. Deterministic separation of the supplied Schug depletion fits | 99.8% | The algorithm is sound and an independent weaker separation estimate succeeds. |
| 11. Operational equivalence under matched instruments and absence of demonstrated departure | 99% | The equivalence follows directly under the stipulated matching. No distinguishing prediction is demonstrated. |
| 12. Complete advertised exact-grid and manuscript verification coverage | 1% | Static inspection establishes that several advertised checks have materially weaker implementations. |

**Confidence in the work as a whole: 96%.** This means the probability that the principal conditional mathematical results and the qualitative numerical comparisons survive independent reproduction after the identified corrections. It excludes the proposition that the microscopic model describes the actual laboratory systems, and excludes literal correctness of every printed bound or advertised software-coverage claim.

## 6. What would change my mind

**Toward a stronger verdict**

- A corrected manuscript with directed graphical rounding and explicit history-blind and second-pulse qualifications in the abstract.
- A complete independently reproducible distribution, with canonical grid checks and numerical tests that reconstruct the feedback mechanism from individual Kraus histories.
- Original figure geometry or extraction scripts sufficient to reproduce the Brandl and Schug calibrations without trusting the imported coordinates.
- A preregistered microwave trial with randomized phase settings, independently recorded preparation outcomes, ordered shots, and a fixed final recombiner. A calibrated stored-phase intervention and appropriate negative controls would help isolate the challenged physical assumptions.
- An independently justified relation between microscopic contact overlap, the optical carrier, the accessible detector records and the reported experimental contrast.
- A randomized delay-window experiment with a measured timing distribution and calibrated reference-phase partial sums satisfying the actual bound.

**Toward rejection**

- A legal finite apparatus satisfying all hypotheses of Theorem 2 that exceeds its normalized half-range certificate.
- A phase function satisfying all four hypotheses of Theorem 1 that evades linearity.
- An admissible two-disk multiplier violating (22), (23) or (24), or a history-blind multiplicative sequence violating the resulting optical bound.
- Evidence that the archived count denominators or digitized coordinates differ materially from the original experimental sources.
- A reproducible discrepancy in the major numerical results when evaluated from the original input files using an independent implementation.

A failure of a laboratory identification would weaken the corresponding experimental conclusion without refuting a valid conditional theorem.

## 7. Not checked

- **Execution and hashes.** I could not execute Python, regenerate the JSON outputs, recompute file digests or independently confirm the reported 24 passing tests. `TESTS.txt` is a supplied record of execution. The overlapping digest strings in the two supplied manifests appear consistent.
- **Complete distribution.** `SHA256SUMS` includes `recognitionphysics-paper.sty` and three files under `referee/` that are absent from the inline materials. The room also uses flattened filenames for several inputs. The exact advertised reproduction command requires the original directory structure and all manifest-listed files. Its success in the published distribution remains unverified.
- **Original PDFs and graphical extraction.** I had neither experimental source PDF nor the vector-extraction process. The supplied Brandl calibration and Schug coordinates could be analyzed, but their fidelity to the original plots, error bars, tick residuals and scheme assignments could not be independently established.
- **Experimental acquisition details.** The Chou files contain aggregated outcomes. I could not establish shot independence, temporal drift, randomization, preparation equivalence, microscopic pulse covariance or the actual status of persistent contact records.
- **Optical physical assumptions.** The evidence does not determine whether the reported Ramsey contrast is exactly the stipulated full-trial signed contrast, whether the carrier is exclusively the ion, whether exterior phase is absent, or whether the principal overlap angles resolve the optical cycle count.
- **External references and novelty.** I could not authenticate the cited publications, repository, DOI destinations, physical reference constants, licenses or priority claims against external records. An independent literature search and inspection of the cited experiments would be required.
- **Rendered publication quality.** The extracted text cannot establish the absence of visual overlap, clipping, missing glyphs or defective hyperlink destinations in the compiled PDF. The actual PDF and its build dependencies would be required.
