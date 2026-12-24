<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:28:40.379541+00:00, input_sha256=d08dd739d8e7da24e89d76949f16d7228f93b7a482b2e76dfb4ca1e4a1431b6c -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The six principal mathematical theorems are substantially sound under their detailed hypotheses. The supplied cavity counts support the reported contrast and conditional statistical calculation, and the optical mass bound follows from the stated coherence assumptions. The most important problem is that the introductory cavity verdict omits common preparation, an indispensable premise for applying the contrast theorem to the experimental scan. The abstract also omits an essential phase normalization, and the companion's adaptive-tree simulation violates the apparatus definition it purports to test. The material establishes useful conditional obstructions and numerical comparisons, without establishing a new physical clock law or an experimental departure from quantum mechanics.

## 2. Claims

For brevity, the **apparatus hypotheses** below mean Definition 1 in full. There are finite row, kind and configuration sets with at least two rows and one kind, complex two-component rows, positive total determinant, nonnegative normalized kind weights, both orders of every distinct row pair, the determinant probabilities (1), unitary configuration turns satisfying spectator invariance and the left-unitary two-row support rule, and exclusive Kraus labels as in (2). Duplicate configuration holdings are permitted.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The contact instrument preserves probability and total four-momentum. Nonzero single-contact transfers across fixed cuts are spacelike, with an excursion bound for multistep transfers. | PROVED | §2, Definition 1 and Proposition 1 | Complete under the apparatus hypotheses, a fixed cut, active edges, and the stated orthogonal partition for the excursion inequality. Applies to individual configuration transitions and the specified unread evolution. |
| C2 | One deflecting collision selects a linear energy phase, and equal total momentum gives the stated relative phase. Permutation-only contacts admit quadratic phases. | PROVED | §3, Theorem 1 and Proposition 2 | Requires a universal unit-modulus energy-only row phase, continuity in energy including zero, \(\chi_t(0)=1\), identity at zero time, composition over all real times, resolved covariance for every input matrix in every right \(\mathrm{SL}(2,\mathbb C)\) frame, one active edge with \(\alpha\beta\ne0\), and calibration at unit energy for every time. The relative formula additionally requires equal total credit and the specified complementary shifts. The abstract drops an essential hypothesis. |
| C3 | The first-access bound holds for arbitrary finite adaptive contact trees, including the ceiling \(250/333\) in the small-background regime. | PROVED | §4.1, Lemma 1 and Theorem 2 | Requires the apparatus hypotheses at every node, fixed holdings and row groups, \(Q=I\) on occupied configurations, opposite sharp rail energies \((x,x'+\epsilon')\) and \((x+\epsilon,x')\), positive gaps, a common tree, unit input phases, exclusive histories and diagonal scores in \([-1,1]\). The general result requires both displayed ratio conditions and \(0\le d<1,\ c\ge d\). The numerical specialization requires both backgrounds at most half their gaps and both gaps at most \(10^{-3}\). Unit total branch mass gives the quoted numerical ceiling. The proof extends to pointwise convergent finite-tree limits. The companion simulation is defective. |
| C4 | A suitable second-pulse covariance reduces a reader scan to an input-phase scan. Common exceptional weight and bounded mean error weaken the ceiling by the stated amount. | PROVED | §4.2, Proposition 3 | Requires the sharp sectors of C3, unchanged probabilities, terminal scores and corresponding reader structure, and \(D U_t=U_0D\) at every node. The mixture result requires setting-independent qualifying component masses totaling at most \(1-\eta\), componentwise ceilings, and combined residual half-difference at most \(\eta+\delta\). This last bound is explicitly assumed. |
| C5 | The selected cavity scan has attempted-shot half-range \(0.7922\), with the reported ordered-pair Chernoff upper bounds. | PROVED | §4.3, Table 2 and Theorem 3 | The counts support the statistic. The probability inequality requires 15 settings, 5,000 scores per setting in \(\{-1,0,1\}\), mutual independence of each combined pair of 10,000 scores, and the per-paired-trial expectation ceiling. It uses tilt \(11/10\), threshold \(b\ge0\), and a union over ordered pairs. The experimental application remains conditional. |
| C6 | The cavity scan implements a common qualifying preparation, microscopic phase-only readout variation and the requisite independent sampling. | ASSUMED | §§4.2–4.3, Remark 2 and §7.1 | Explicitly admitted in the detailed discussion. Aggregate counts cannot establish these premises. The three-premise summary in §1 is insufficient. A fixed-reader, randomized stored-phase experiment with preparation controls and ordered shot records would test the bridge. |
| C7 | Passive offsets preserve the original phase scan. The specified certificate family has a background-dependent floor, and a three-row construction achieves near-unit visibility. | PROVED | §5, Theorem 4 and Proposition 4 | The offset must be constant on prepared support. The floor requires \(B,\epsilon>0\), the stated pricing domain and either pricing inequality, with \(B\epsilon<2\) for the second derivation. The construction requires \(0<\epsilon<1/4\), the specified two configurations, single kind, turns, balanced input and signed score. The floor limits the proof method. It does not determine physical visibility. |
| C8 | The two-disk geometry bounds phase and chord length by coherence loss, yielding the optical mass and reverse cycle-share inequalities. | PROVED | §6.1, Theorem 5 and §6.2, Corollary 1 | Requires \(0<x\le y\le1\), a real nonnegative center \(b\le\sqrt{(1-x^2)(1-y^2)}\), and \(|z-b|\le xy\). Accumulation requires finitely many actual disk factors in a fixed reference, positive uniform fractional gap, multiplicative reduced coherence, a normalized two-level state and history-blind fixed balanced phase-only readout. The mass bound additionally assumes the invariant mass-gap identification, \(f,t>0\), full ensemble-angle coverage and \(0<V<1\). The reverse inequality dispenses with full coverage. Numerical rounding defects are listed below. |
| C9 | The calcium ion supplies the relevant carrier mass, the experimental contrast is the theorem's full-trial contrast, and exclusive stationary internal contacts resolve all optical turns. | IDENTIFIED | §§6.1–6.2 | The isotope and transition inputs motivate the mass assignment. Sharp mass shares, levelwise scalar updates, zero exterior phase, product evolution, history blindness and full angle coverage are explicitly assumed. The supplied figure cannot establish this complete identification. Independent analyzer characterization and the proposed delay-window measurement would test important parts of it. |
| C10 | A uniform delay-window measurement suppresses the specified internal-contact coherence even without assuming optical winding. | PROVED | §6.3, Theorem 6 | Requires \(T,\omega>0\), finite nondecreasing contact times covering the window, piecewise-constant multiplicative coherence with \(|A_0|\le1\), actual factors satisfying C8's disk condition, and \(0<\delta\le1\) with the stated uniform gap. Mixtures must be measurable and independent of the sampled delay. The comparator is a separate coherent evolution. The proposed measurement has not been performed here. |
| C11 | The digitized Schug depletion harmonics are robustly separated, and selected-photon interference addresses a distinct observable. | ARGUED | §6.4, Table 5, `engine.py` | The least-squares and sensitivity calculation is mathematically valid for the supplied fixed phases and ordinate perturbation box. Its operational interpretation is reasonable. The supplied coordinates concern depletion alone. The later photon observable and the experimental identification of the paths require external evidence. |
| C12 | Matching preparations, operations and readout access makes the three descriptions operationally equivalent for finite recorded histories. | ARGUED | §7.2 | Valid when the actual instruments and their conditional composition coincide. This is an operational identity. The further discussion of how physical individuals are identified does not establish a general theorem about returning bodies. |

## 3. Problems

### P0 — The introductory cavity challenge omits a necessary experimental premise

**Location:** `main.tex`, §1 item 2, Table 1, Table 6 and abstract, compared with §4.3 Remark 2. The same discrepancy appears in `main_extracted.txt`.

The introduction says the result:

> challenges the conjunction of three concrete assumptions

It enumerates small-background encoding, microscopic second-pulse covariance and mutual independence.

Remark 2 correctly states that the comparison requires:

> the conjunction of the small-background encoding, microscopic second-pulse covariance, common preparation, and mutual independence

The distinction is substantive. Consider the sharp small-background configurations constructed in `test_model.py`, retaining identity turns for every contact and the diagonal score \((+1,-1)\). Let one setting prepare the first configuration and another prepare the second. The reader is unchanged and satisfies the microscopic intertwining condition. The scores can be deterministic, hence mutually independent. Their half-range is one.

All three listed assumptions can therefore hold while the claimed expectation ceiling fails across settings.

The theorem compares a common pair of branch vectors under phase variation. It supplies no bound connecting arbitrary setting-dependent preparations.

**Fix:** Include common qualifying preparation, or an explicitly bounded departure from it, in every experimental summary and provenance list. State separately that Theorem 3 needs the expectation ceiling for each comparison and that the physical assumptions are sufficient conditions for obtaining it.

### P0 — The abstract's phase-selection claim is false under its enumerated premises

**Location:** `main.tex`, abstract versus Theorem 1 (H1). Also the abbreviated assumption list in `engine.py`, `results.json` and `fixtures.json`.

The abstract claims:

> for universal continuous row phases \(\chi_t(E)\) composing over real shifts with \(\chi_t(1)=e^{i\kappa t}\) ... resolved-map covariance ... forces \(\chi_t(E)=e^{i\kappa t E}\)

The theorem additionally requires:

> \(\chi_t(0)=1\)

This normalization is essential. For any real \(\lambda\), take

\[
\chi_t(E)=\exp\{it[\lambda+(\kappa-\lambda)E]\}.
\]

This is continuous, composes over all real shifts and obeys the unit-energy calibration. Its configuration phase depends only on the fixed row count and total energy. It therefore satisfies resolved covariance for every allowed contact in every frame, including deflections.

For \(\lambda\ne0\), it generally violates the claimed conclusion. Its relative clock coupling is \(\kappa-\lambda\).

The detailed proof uses the missing condition exactly where it takes the energy argument to zero.

**Fix:** Add the zero-energy normalization to the abstract and assumption summaries. Retain the detailed theorem and proof.

### P0 — The adaptive-tree test implements forbidden operations

**Location:** `test_model.py`, `test_adaptive_tree_late_pulse_intertwining_and_mixture`, especially `H0`, `H1` and `eval_tree`. Related coverage claims occur in `README.md` and `main.tex` §1.

All four rows differ between the test's two configurations. Every two-row contact consequently has at least two changing spectators if it connects the configurations. Definition 1 prohibits every such off-diagonal transition.

The test nevertheless applies a Hadamard whenever both hit flags become true. It also inserts a Hadamard at terminal leaves without a permitted contact. A terminal score in Theorem 2 must be diagonal.

There is a separate local covariance error. With
\(D=\operatorname{diag}(e^{itx},e^{ity})\), \(\theta=t(y-x)\), and \(U_0=H\), Proposition 3 requires

\[
U_t=D^{-1}HD
=\frac1{\sqrt2}
\begin{pmatrix}
1&e^{i\theta}\\
e^{-i\theta}&-1
\end{pmatrix}.
\]

The test implements

\[
\frac1{\sqrt2}
\begin{pmatrix}
1&e^{i\theta}\\
1&-e^{i\theta}
\end{pmatrix}
\]

and then resets `t_shift` to zero. These matrices are different for generic settings. The end-to-end equality tested can hold because the phase has been manually inserted once.

The reported passing test supplies no valid apparatus-level verification of the advertised adaptive construction. The mathematical induction in Theorem 2 survives this defect.

**Fix:** Construct configurations with identical spectators and exchanged rail rows. Permit mixing only on labels satisfying the support rule. Check every nonzero edge, implement \(D^{-1}U_0D\) at every node, and use genuinely diagonal terminal scores. Include histories that first reach the two rails separately and simultaneously.

### P0 — The optical corollary contains a false numerical equivalence

**Location:** `main.tex`, Corollary 1, marked `ca_mass` block.

The manuscript prints

\[
F\ge4.1549\times10^{27}\ {\rm Hz}
\quad\Longleftrightarrow\quad
M_{\rm high}\ge18{,}447.2\ {\rm u}.
\]

Using the package's own conversion constant,

\[
\frac{4.1549\times10^{27}}
{2.2523427218570323\times10^{23}}
\simeq18{,}447.015\ {\rm u}.
\]

Thus \(18{,}447.1\ {\rm u}\) satisfies the displayed frequency threshold and fails the displayed mass threshold.

Both printed bounds are individually valid downward roundings of the stronger unrounded calculation. Their claimed numerical equivalence is false.

**Fix:** Replace the biconditional with two separately rounded consequences of the original exact formula. Add a test for consistency of unit conversions whenever an equivalence sign is used.

### P0 — Premature rounding invalidates the claimed certified glyph-center lower bounds

**Location:** `engine.py`, `compute_brandl_fig18` and `run_all`, `brandl_fig18.json`, `main.tex` Corollary 1 and Table 4.

The JSON geometry gives the following center directly:

\[
t_c=\frac{168.218-87.96}{8.026}
=9.999750810\ldots\ {\rm ms},
\]

\[
V_c=0.1+\frac{632.85-570.0395}{148.29}
=0.523565311\ldots.
\]

The engine first rounds these to \(9.9998\) and \(0.52357\), both upward, and feeds the rounded values into the mass calculation.

The raw-coordinate calculation instead yields approximately

\[
F_{\min}=4.945066\times10^{27}\ {\rm Hz},
\qquad M_{\min}=21{,}955.21\ {\rm u}.
\]

The corollary claims certified lower bounds of \(4.9451\times10^{27}\) Hz and \(21{,}955.6\) u at the glyph center. Both exceed the corresponding minima calculated from the supplied original coordinates.

The tabulated values agree with the intermediate rounded inputs used by the code. The problem is the direction and timing of rounding when claiming certification. The conservative \(9\) ms, \(0.50\) result remains valid.

**Fix:** Propagate the unrounded calibrated coordinates through the calculation, round at the final reporting stage, and distinguish nominal graphical estimates from directed bounds. Regenerate Table 4, the affected figure annotation and both JSON exports.

### P1 — The verification coverage is overstated

**Location:** `check_paper.py` module description, `README.md` coverage inventory, `main.tex` §1 and Data Availability.

The checker claims:

> Any mismatch, sign error, swapped row, flipped inequality, mis-rounded bound, altered displayed-equation coefficient, or missing marker raises Mismatch.

That assertion is demonstrably too broad.

- The cavity equation check looks for the fraction and decimal strings. Reversing the displayed inequality preserves both.
- The mass equation check does not inspect the direction of the first inequality involving \(V\).
- The two mass thresholds in the `ca_mass` block are tested separately. Their biconditional is ignored.
- Figure 1's marked block contains several coordinates that the checker never examines. Figure 1(b) has no corresponding exhaustive coordinate check.
- The overlaid cavity markers and several annotated coordinates are outside the checked plot blocks.
- The floor and optical curve checks admit deletion of some data points because they require minimum counts and evaluate the remaining ordinates at their supplied abscissae.

The supplied mutation tests cover useful particular changes. Their success cannot establish the universal coverage claim.

**Fix:** Publish an exact field-by-field coverage inventory, require the intended plot grids, validate relevant operators as well as coefficients, and add mutations for these specific omissions.

### P1 — Calibration recovery and provenance are described imprecisely

**Location:** `main.tex` §1 and §§6.2–6.4, `README.md`, `engine.py`, `brandl_fig18.json`, `schug_fig10.json`, `results.json`.

The introduction says the companion:

> recomputes the Brandl Fig. 18 axis calibration

The engine reads a supplied origin and scale and applies them to a supplied bounding box. It contains no tick-coordinate fit. The Brandl maximum tick residual is imported metadata. The Schug residual of \(0.0178\) pt cannot be reconstructed from its JSON.

The `[Calculated]` Brandl block also includes the reported Gaussian decay and its error, copied directly from the input file, alongside genuinely calculated coordinates. The conservative inputs are likewise copied.

The README properly acknowledges the absence of independent PDF re-extraction. The stronger calibration claim conflicts with that limitation.

**Fix:** Supply the calibration tick pairs, residual calculation and extraction procedure, or describe the operation as coordinate conversion using a supplied calibration. Move imported experimental quantities into `[Model input / derived bound]`. Include common preparation and the invariant mass-gap identification explicitly among relevant assumptions.

### P1 — The exact Chernoff block flags are detached from the general function arguments

**Location:** `engine.py`, `chernoff_ordered_pair_tail`.

The numerical tail calculation uses `observed_B` and `n_shots`. The exact block flags always use exponents \(125,224,80\), regardless of those arguments.

For example, setting `observed_B=0` leaves the exact-block flags unchanged at the nominal ceiling, although the tail event then has probability one. The flags cannot serve as general certificates for the requested tail.

The published application uses \(2n=10{,}000=125(80)\) and \(b=17{,}922\ge224(80)\), so its block argument is valid.

**Fix:** Restrict these flags to their certified parameter domain or derive the block count and remainder from the actual arguments. Test thresholds below the block requirement.

### P1 — The optical experimental bridge remains partly undocumented

**Location:** `main.tex` §§6.1–6.2 and Table 6.

Theorem 5 defines \(V\) as the unconditional signed-population half-range returned by a fixed history-blind balanced analyzer. A plotted experimental quantity called contrast need not have that normalization or trial-selection rule.

The supplied Brandl geometry establishes where the printed marker lies. It supplies no experimental account of normalization, fluorescence processing, calibration corrections, discarded trials or analyzer dependence on hidden records.

The manuscript correctly acknowledges the lack of statistical coverage and the winding assumption. Table 6's instruction to:

> Reject ion-only full-turn internal-contact rule.

needs the other measurement and dynamical hypotheses in its immediate scope.

**Fix:** Give the original experimental contrast definition and its mapping to \(2|\rho_{ba}|\). Describe the result as an incompatibility of the complete specified model with the adopted graphical input.

### P1 — A floating-point threshold failure excludes a legitimate nominal boost witness

**Location:** `engine.py`, `quadrature_boost_collision`, and `results.json`, `boost_phase`.

The reference matrix is intended to have \(d=2\). The exported calculation reports `threshold_d` equal to `2.0000000000000004`. The strict floating-point comparison therefore rejects the nominal boundary pair \(a=1,b=2\), although the mathematical construction permits equality.

The exported boost calculations use \(a=1,b=3\), so this does not corrupt their reported results. The separate phase comparison hardcodes the \(1,2,1.5\) energies and never exercises this boundary.

**Fix:** Handle roundoff at the feasibility boundary explicitly and add a boundary regression test alongside genuine below-threshold rejection tests.

### P1 — The manuscript and package promise more comprehensive integrity checking than is demonstrated

**Location:** `README.md`, `reproduce.py`, `SHA256SUMS`, `MANIFEST.txt`.

The README says the verifier checks every distributed file. `verify_manifest()` checks listed files and a required subset. It does not establish that the list exhausts the distribution. The README's `referee/` materials are absent from the supplied checksum list.

The inline collection also omits the listed license, style file and requirements file. That establishes a limitation of this review collection, without establishing that the original distribution is incomplete.

**Fix:** Make the inventory and documented coverage coincide. Supply a complete reproducible distribution for independent execution.

### P2 — The certificate crossing needs a more precise label

**Location:** `main.tex` §5 and Figure 2(b).

The value \(B_{\rm cross}=0.59684998\ldots\) is the exact crossing of the relaxed certificate floor with the observed point estimate. It need not be the exact loss-of-exclusion threshold at fixed positive \(\epsilon\).

For identical rails, write

\[
r=\frac{2x}{2y-y^2}.
\]

When \(0<r<1\), maximizing \((1+c)(1-d)\) subject to \(d\ge rc\) gives the optimal certificate

\[
U_{\min}=\frac{4r}{(1+r)^2}.
\]

At positive gap, \(r>B/(B+1)\), making this certificate strictly larger than the relaxed floor.

The manuscript's one-sided statement about backgrounds beyond the crossing is sound.

**Fix:** Consistently call this the relaxed-floor crossing.

### P2 — Minor numerical and presentation issues

**Locations:** `main.tex` §§2, 5 and Table 1, `results.py`, `test_model.py`, `test_mutations.py`.

- At \(B=0.6\), the exact product is \(0.00096242944\). Use an approximation sign before \(0.00096243\).
- Table 1 places \(0.00597\) immediately after \(1/160\). The former approximates the calculated window bound, while \(1/160=0.00625\).
- In Proposition 1, selecting the other member of the same conserved pair negates the increment. Merely reversing the order of an independently specified contact label need not do so.
- The fixture key `counterexample_visibility_1e3` is potentially misleading for \(\epsilon=10^{-3}\).
- The test comments retain internal revision identifiers such as `P0-2`, `P0-6`, `P1-1`, `P0-5` and `P0-3`. Replace them with descriptions of the tested properties.

I found no Lean or proof-assistant references, explicit AI-generation leakage, or unresolved internal citation keys. No list of prohibited brand strings was supplied. The institutional and package names are visible throughout.

## 4. What is solid

### 4.1 Independent reconstruction of the contact and phase results

For an unordered pair, Cauchy–Binet gives

\[
\det(H^\dagger H)=\sum_{v<w}|\det B_{vw}|^2.
\]

Summing the kind weights gives one. Summing the two orders contributes a factor of two, exactly canceled by the denominator in (1). Consequently,

\[
\sum_kK_k^\dagger K_k
=\operatorname{diag}_i\sum_kp_k(i)=I.
\]

For a crossing contact, the first-row credit increment is

\[
\Delta Q=B^\dagger
\begin{pmatrix}
-|\beta|^2&\bar\alpha\beta\\
\alpha\bar\beta&|\beta|^2
\end{pmatrix}B.
\]

The determinant of the middle matrix is

\[
-|\beta|^4-|\alpha|^2|\beta|^2=-|\beta|^2.
\]

Thus

\[
\det\Delta Q=-|\beta|^2|\det B|^2.
\]

Activity guarantees invertibility. A vanishing \(\beta\) leaves the credit unchanged. Otherwise the determinant is negative. The sign and normalization are correct.

The excursion proof also works in the presence of coherent superpositions. The forbidden block \(\Pi_{\mathcal B}K_k\Pi_{\mathcal A}\) vanishes, and trace preservation bounds the next \(\mathcal B\) weight by the current combined \(\mathcal B,\mathcal C\) weight. Telescoping gives (4).

For Theorem 1, I reconstructed the argument as follows.

1. Applying covariance to matrix units forces every active edge of the chosen label to have the same phase ratio \(u(t)\).
2. Preservation of \(p_k\) and unitarity ensure an infinite succession of active edges within a finite set. A cycle of length \(m\) gives \(u(t)^m=1\).
3. The real-shift composition law gives \(u(t)=u(t/m)^m=1\). No time continuity is needed.
4. For \(ab\ge|\det B|^2/4\), the triangular target matrix in the proof has the required determinant and row energies. The complex quadrature choice makes the mixed real term vanish, yielding
   \[
   c=|\alpha|^2a+|\beta|^2b.
   \]
5. At fixed midpoint, the split contracts by
   \[
   \bigl||\alpha|^2-|\beta|^2\bigr|<1.
   \]
   Iteration stays above the determinant threshold and converges to zero split. Energy continuity gives the midpoint equation.
6. The four auxiliary pairs have equal sums in the indicated pairings and products above threshold. Cancellation is legal because the phases have unit modulus.
7. Continuity at zero and \(\chi_t(0)=1\) give energy additivity. Composition at time \(t/q\) transfers the unit-energy calibration to every nonnegative rational energy. Continuity completes the result.
8. Equal total credit makes the complementary energy difference the negative of the clock energy difference. The relative exponent is therefore \(+i\kappa(T-R)\Delta E_S\).

Every sign, determinant factor, contraction step and limiting operation holds in the detailed proof. Neither the value of \(\kappa\) nor the physical origin of the displacement follows from it.

The quadratic swap countermodel also works. Permutation preserves the energy multiset in every right frame.

### 4.2 Independent reconstruction of the adaptive ceiling

For a sharp sector of energy \(e\) in the normalized rest frame,

\[
p_{\rm hit}=1-\det(I-Q_S)=2e-\det Q_S.
\]

The eigenvalues of \(Q_S\) are nonnegative with sum \(2e\). Their product lies in \([0,e^2]\), yielding

\[
2e-e^2\le p_{\rm hit}\le2e.
\]

Let \(A=\|a\|\), \(B=\|b\|\), and

\[
P_k=\frac{\|K_ka\|^2}{A^2},\qquad
Q_k=\frac{\|K_kb\|^2}{B^2}
\]

when both branch norms are positive. Both distributions sum to one.

For the first-hit flags, set

\[
R^2=(1+c)(1-d),\qquad
w_a=1+c\alpha-d\beta,\quad
w_b=1+c\beta-d\alpha.
\]

For zero or one first hit, the asserted weight product is exact. For simultaneous hits,

\[
1+c-d-(1+c)(1-d)=cd\ge0.
\]

Therefore

\[
2R^{\alpha+\beta}\sqrt{P_kQ_k}
\le w_aP_k+w_bQ_k.
\]

Summing gives a baseline of two plus the two hit-rate differences. An untouched \(S\) contributes at most

\[
2cx-d[2(x+\epsilon)-(x+\epsilon)^2]\le0.
\]

The \(T\) contribution has the same orientation with the branches exchanged. Thus

\[
\sum_kR^{\alpha_k+\beta_k}\sqrt{P_kQ_k}\le1.
\]

This is exactly the inequality needed to propagate the terminal interference estimate up the tree.

At a leaf with an untouched rail, disjoint support eliminates phase dependence. At a leaf with both rails touched, the elementary cross-term bound is \(4AB\). At the root,

\[
\frac{|\mathcal M(a+zb)-\mathcal M(a+z'b)|}{2}
\le \frac{2AB}{R^2}
\le\frac{A^2+B^2}{R^2}.
\]

The numerical substitution can be checked without any ambiguous denominator comparison:

\[
\frac{2x}{2(x+\epsilon)-(x+\epsilon)^2}
=\frac{x}{x+\epsilon}\frac{2}{2-x-\epsilon}
\le \frac13\frac{2}{2-3/2000}
=\frac{4000}{11991}.
\]

This is below \(167/500\), and hence

\[
R^{-2}=\frac{1}{2(1-167/500)}
=\frac{250}{333}.
\]

The factors of two and four are correct throughout. No disjointness of the row groups is needed beyond the stated sharp-sector conditions. Adaptive history dependence is genuinely included in the proof.

### 4.3 Independent cavity count and statistical calculation

The supplied CSV has eleven delays and fifteen phases. The selected row agrees with Table 2's counts. Summing the failed preparations gives \(2,234\), leaving \(72,766\) initialized shots out of \(75,000\).

The extreme signed counts are

\[
3969-81=3888,\qquad 31-4065=-4034.
\]

Thus

\[
V_{\rm obs}=\frac{3888+4034}{10000}
=\frac{3961}{5000}=0.7922.
\]

The initialized statistic is separately

\[
\frac12\left(\frac{3888}{4855}+\frac{4034}{4859}\right)
=\frac{19238431}{23590445}.
\]

The manuscript correctly distinguishes the two denominators. The supplied CSV's logical observable uses a different scoring convention.

For the ordered-pair test,

\[
B=10000+3888+4034=17922.
\]

Let \(t=1.1\). The endpoint chord for \(t^u\) on \([0,2]\) has slope

\[
\frac{1.1^2-1}{2}=0.105=\frac{21}{200}.
\]

Applying the chord to \(1+X_i\) and \(1-X_j\), multiplying expectations and using AM–GM gives the per-pair factor

\[
[1+0.105(1+U)]^2.
\]

Mutual independence gives exponent \(10,000\). Markov's inequality and the 210 ordered comparisons give

\[
210\frac{[1+0.105(1+U)]^{10000}}{1.1^{17922}}.
\]

The reported evaluations, \(2.353064\ldots\times10^{-7}\) and \(0.005042763\ldots\), agree with the formula and exports. The rational block decomposition has the correct exponents, including the harmless two extra powers in the observed denominator.

The simultaneous Hoeffding calculation also checks:

\[
\sqrt{\frac{2\ln6000}{5000}}
\simeq0.05898988,
\]

giving the attempted-shot lower endpoint \(0.73321012\).

As an additional descriptive check, I obtained the attempted-shot half-ranges across the eleven delay rows directly from the supplied count vectors:

\[
0.8185,\ 0.8137,\ 0.8198,\ 0.8176,\ 0.8104,\ 0.8024,
\ 0.8046,\ 0.7991,\ 0.7900,\ 0.7843,\ 0.7922.
\]

The reported final row is consequently neither the largest nor the smallest observed effect.

A union bound incorporating selection among these eleven scans would give approximately \(2.59\times10^{-6}\) at the primary ceiling, provided the necessary null and sampling hypotheses hold throughout. It would give approximately \(0.0555\) at \(U=0.762\). The manuscript properly calls its within-scan comparison exploratory.

### 4.4 Background, counterexample and feedback

The spectator result follows immediately from the global phase on prepared support.

For the collective certificate,

\[
cB\le d(B+1)
\]

implies

\[
B(1+c)+(B+1)(1-d)\le2B+1.
\]

AM–GM therefore gives precisely

\[
U\ge\frac{4B(B+1)}{(2B+1)^2}
=1-\frac1{(2B+1)^2}.
\]

The stated crossing and both nominal one-unit mass conversions agree with the supplied constants. The \(1-U\) bounds are rounded upward correctly.

For the three-row construction,

\[
Q=\operatorname{diag}(1,1-4\epsilon)
+\operatorname{diag}(0,4\epsilon)=I.
\]

The two rail energies exchange between the configurations. Their mutual contact has combined weight \(1-4\epsilon\). The Hadamard produces signed difference \(\Re z\), while the remaining labels have canceling aggregate signed contributions. The result is exactly

\[
s(z)=(1-4\epsilon)\Re z.
\]

At \(\epsilon=10^{-3}\), this gives \(B=498.5\) and visibility \(0.996\). This is a valid existence result within Definition 1.

The history-aware feedback example in Remark 3 is also consistent. The negative internal overlap and positive compensating exterior overlap cancel in the unread one-step factor. Parity correction restores the corresponding unsigned overlap, producing the stated two-step expression. The companion test checks the resulting scalar inequality only.

### 4.5 Independent reconstruction of the optical and window inequalities

Write \(a=xy\), \(D=y^2-x^2\), \(u=\Re z-b\), \(v=|\Im z|\), and \(L=x^2+y^2-2x^2y^2\). Then

\[
L^2-D^2=4a^2(1-x^2)(1-y^2).
\]

The disk-center constraint implies

\[
(2ab)^2+D^2\le L^2.
\]

Since \(u^2+v^2\le a^2\), Cauchy–Schwarz gives

\[
2abu+Dv\le aL.
\]

Independently,

\[
|z|^2=b^2+2bu+u^2+v^2
\le1-L+2bu.
\]

Combining the two gives

\[
Dv\le a(L-2bu)\le a(1-|z|^2).
\]

The final inequality direction is correct. In particular, \(|z|\le1\).

Using \(D\ge2x(y-x)\) and \(1-|z|^2\le2(1-|z|)\) yields

\[
(y-x)|\Im z|\le y(1-|z|).
\]

For right-half-plane points with modulus above \(1/2\), the sine chord gives \(|\Arg z|\le\pi|\Im z|\). Smaller moduli are covered directly. In the left half-plane, the nonnegative disk center ensures \(|z|\le xy\le x\). These cases give the claimed angle inequality, including the stated zero convention.

The chord estimate follows from the triangle inequality in the right half-plane and the bound \(|1-z|\le2\) in the left half-plane. The coefficient three is valid.

With multiplicative factors and normalized two-level input,

\[
V\le\prod_j|z_j|
\le\exp\left(-\frac{\delta}{\pi}\sum_j|\Arg z_j|\right).
\]

Substituting \(\delta=f/F\) and the full-turn requirement gives

\[
V\le e^{-2f^2t/F}.
\]

The two factors of \(\pi\) cancel correctly. The conversion from angular phase to frequency introduces no missing \(2\pi\).

For the conservative graphical inputs,

\[
2f^2t=2.88\times10^{27}\ {\rm Hz},
\]

\[
F_{\min}=\frac{2.88\times10^{27}}{\ln2}
=4.1549617\ldots\times10^{27}\ {\rm Hz},
\]

\[
M_{\min}=18{,}447.289\ldots\ {\rm u}.
\]

At \(F=10^{25}\) Hz, the allowed angle fraction is

\[
\frac{\ln2}{288}=0.002406761\ldots<\frac1{400}.
\]

The full-turn exponents at the two shorter delays are \(-160\) and \(-32\), as reported.

The uniform-window proof independently checks. The chord bound telescopes to

\[
\delta\sum_j|A_j-A_{j+1}|
\le3(|A_0|-|A_n|).
\]

For the normalized oscillatory primitive,

\[
F(t)=\frac{e^{-i\omega t}-1}{-i\omega T},
\qquad |F(t)|\le\frac2{\omega T}.
\]

Discrete summation by parts gives the endpoint \(F(T)A_n\) and the successive differences with the stated positive sign. The endpoint and variation together yield

\[
\left|\frac1T\int_0^T e^{-i\omega t}A(t)\,dt\right|
\le\frac6{\delta\omega T}.
\]

The numerical denominator here is \(320\pi\), giving \(0.00596831\ldots\). The piecewise-constant functions are bounded and integrable. Measurable schedule mixtures independent of delay preserve the result. I found no missing regularity premise in this argument.

### 4.6 Schug sensitivity calculation

The supplied design has distinct phases sufficient for rank three. For \(P=(X^\top X)^{-1}X^\top\), the harmonic coefficients are linear in the ordinate vector.

If \(|\Delta Y_k|\le B_k\), then

\[
|\Delta c_1|\le\sum_k|P_{1k}|B_k,\qquad
|\Delta s_1|\le\sum_k|P_{2k}|B_k.
\]

The reverse triangle inequality for the Euclidean norm bounds the amplitude displacement by the hypotenuse of these two quantities. This is exactly the construction in `engine.py`.

The exported coefficients give amplitudes \(3.837696\) and \(0.159510\) pp. Applying the exported radii gives the reported intervals, including truncation of the second lower endpoint at zero.

These are conservative simultaneous ordinate-perturbation bounds. They confer no statistical coverage, exclude no phase-coordinate errors, and establish no exact zero amplitude. The manuscript correctly acknowledges the principal limitations.

### 4.7 Attribution and manuscript consistency

The manuscript explicitly credits the standard spinor representation, quantum instruments, visibility–distinguishability literature and bounded-variable concentration results. Cauchy–Binet, AM–GM, Cauchy–Schwarz, Markov's inequality and elementary summation by parts are used conventionally.

I found no evidence in the supplied texts of a textbook result being passed off as a newly discovered physical law. Priority for the specialized inequalities would require an external literature review.

The extracted manuscript substantially matches the TeX source. Several overbars, matrix layouts and fraction structures are degraded in text extraction. The corresponding TeX resolves those ambiguities.

## 5. Confidence

These probabilities express my assessment of the claims as specified in Section 2. For C6 and C9, they concern the complete proposed laboratory conjunction. They are subjective assessments, without treating a frequentist tail bound as a posterior probability.

| ID | Probability | Reason |
|---|---:|---|
| C1 | 99.99% | Direct determinant calculation and complete trace-preservation argument. |
| C2 | 99.9% | Complete functional-equation proof with the zero-energy normalization restored. |
| C3 | 99.8% | The weighted induction closes under all first-hit cases, independently of the invalid simulation. |
| C4 | 99.9% | Direct intertwining and triangle inequalities under explicit common-mixture assumptions. |
| C5 | 99.9% | Raw count reconstruction and independently checked concentration derivation. |
| C6 | 1% | The joint assignment is unsupported experimentally and strongly challenged by the selected data under its own sampling premises. |
| C7 | 99.9% | Elementary certificate optimization and a valid explicit Kraus construction. |
| C8 | 99.9% | The disk inequalities, accumulation and conservative numerical mass result check independently. |
| C9 | 0.1% | The complete ion-only, full-turn identification is incompatible with the adopted contrast input by an enormous margin. |
| C10 | 99.9% | The finite-variation argument and numerical constant check directly. |
| C11 | 97% | Sound sensitivity method and consistent supplied coefficients. Full numerical refitting and experimental source verification remain outstanding. |
| C12 | 99% | Operational identity follows from matching the actual instruments and interventions. |

**Work as a whole: 97%.** This means the probability that the six detailed conditional theorems and the principal numerical comparisons survive independent mathematical and computational reproduction after the explicitly identified statement, rounding and test corrections. It measures the narrowed scientific contribution. The broader physical identifications receive their separate assessments above.

## 6. What would change my mind

**Toward acceptance without the present qualifications**

- Correct the phase normalization and common-preparation omissions throughout the manuscript and provenance records.
- Replace the invalid adaptive simulation with a legal instrument and verify all support and intertwining identities node by node.
- Recompute the optical quantities from unrounded geometry and correct the mass-conversion equivalence.
- Supply independently reproducible calibration inputs and a checker whose documented coverage matches its actual tests.
- Obtain ordered cavity shot records with randomized settings, fixed-reader stored-phase scans and preparation controls.
- Establish the optical contrast normalization and perform the independently randomized delay-window experiment with an explicitly characterized reference and timing distribution.

**Toward rejection of the retained mathematical results**

- A valid finite exchange tree meeting every hypothesis of Theorem 2 and exceeding its certified expectation bound would overturn a central result.
- A universal normalized phase satisfying all four hypotheses of Theorem 1 while violating linearity would overturn the phase argument.
- An actual two-disk factor violating the angle or chord inequality, or an admissible independent schedule violating the window bound, would invalidate the corresponding optical theorem.
- A discrepancy between independently recovered experimental data and the supplied coordinate or count tables would materially reduce confidence in the empirical comparisons.

**Toward a stronger physical conclusion**

A predictive microscopic assignment of the clock rows, absolute background energies, physical shifts, contact opportunities and accessible records would change the scientific status substantially. It would need to make advance predictions across independently controlled experiments. The present framework leaves enough of these assignments open that the reported observations cannot select it over ordinary quantum mechanics.

## 7. Not checked

I inspected all supplied inline texts, including the TeX, extracted manuscript, manifests, README files, Python modules, tests, stored results, fixtures, count and phase CSVs, and both digitized figure JSON files.

The following matters could not be verified from those texts alone.

- **Executable reproduction.** I did not run Python, the 24 listed tests, the mutation suite or the manuscript checker. `TESTS.txt` is a supplied execution record.
- **File integrity.** I could compare corresponding recorded digest strings, but could not independently compute byte-level digests or verify the original distribution.
- **Complete package contents.** The listed style file, license, requirements file and described referee materials were unavailable for inspection.
- **Original laboratory sources.** The original Brandl and Schug PDFs, vector objects, fitted axis ticks, Chwalla measurement description, cavity pulse implementation and independent source archives were unavailable.
- **Full numerical refitting.** I inspected the Schug coordinates, regression implementation, exported coefficients and sensitivity arithmetic without independently evaluating every trigonometric matrix entry and all 98 ordinate contributions.
- **Experimental sampling.** Shot order, timing, acquisition randomization, drift, correlations and setting-dependent preparation histories cannot be recovered from the supplied aggregate counts.
- **External references and priority.** DOI resolution, cited physical constants against their original publications, bibliographic completeness, licenses, repository availability and independent novelty claims require external access.
- **Physical realization.** No supplied laboratory record establishes the exchange-row mapping, microscopic resolved covariance, permanent contact labels, optical ensemble-angle winding or realization of the proposed uniform-window protocol.
