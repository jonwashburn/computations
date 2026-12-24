<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:37:36.266910+00:00, input_sha256=327e9fa09c6d8dcc00a81a94147a4a7b5c23be828981de1587e70964dbe0ae60 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a substantial collection of conditional mathematical results, including the linear phase theorem, the adaptive contrast ceiling, and the two-disk inequalities. The principal numerical comparisons are broadly consistent with the supplied inputs. The most important problem is that the advertised sampling assumption for the cavity experiment is mathematically insufficient for the reported significance bound, although the formal theorem states a sufficient stronger assumption. The manuscript also overstates what the collective-background calculation establishes and what the companion software independently reproduces. I would retain the mathematical core, require the P0 corrections below before publication, and restrict the experimental conclusions to explicitly conditional tests of particular microscopic assignments.

## 2. Claims

The following assessment covers `main.tex`, `main_extracted.txt`, and all the supplied companion files. The classification PROVED applies to the mathematical implication under the hypotheses specified in the corresponding row. It does not establish those hypotheses experimentally.

| ID | Claim | Support | Location and assessment |
|---|---|---|---|
| C1 | The contact instrument preserves probability and total four-momentum. Every nonzero single-contact transfer across a fixed cut is spacelike, and access to causally separated sectors requires intermediate excursions. | PROVED | Definition 1 and Proposition 1, equations (1)–(4). Requires finite configuration and row sets, positive total determinant, normalized kind weights, the complete ordered-pair label set, unitary tables with the stated support rule, and active edges for the strict determinant result. The excursion proof additionally uses an exhaustive orthogonal sector decomposition and trace preservation. The label-set completeness condition needs explicit insertion in the definition. |
| C2 | One deflecting contact forces linear energy dependence of the universal row phase. Permutation-only contacts admit nonlinear alternatives. | PROVED | Theorem 1 and Proposition 2. Requires a universal unit-modulus row function, energy continuity including zero, normalization at zero energy and zero shift, composition over all real shifts, covariance of the resolved map for every matrix input, frame and shift, an active edge with \(\alpha\beta\ne0\), finite configuration space, and calibration at energy one for every real shift. The relative-phase formula additionally requires equal total credit and the specified partition into two shifted groups. The calibration and covariance are substantial independent premises. The quadratic example works as illustrated. |
| C3 | Sharp small-background dual rails impose a \(250/333\) unconditional half-range ceiling even under adaptive contact readout. A covariant late pulse and common mixtures have the stated extensions. | PROVED | Lemma 1, Theorem 2 and Proposition 3. Requires \(Q=I\) on occupied configurations, fixed groups and holdings, opposite sharp energies with \(0<\epsilon,\epsilon'\le10^{-3}\), \(0\le x\le\epsilon/2\), \(0\le x'\le\epsilon'/2\), only unit-phase input variation, exclusive label histories, allowed contact steps and diagonal terminal scores in \([-1,1]\). The general bound uses the two stated rate inequalities and \(0\le d<1,\ c\ge d\). The late-pulse extension requires unchanged probabilities, scores and node structure, with intertwining at every node. The mixture bound requires setting-independent qualifying masses and the specified residual budget. These assumptions are used correctly. |
| C4 | The displayed Chou counts yield an unconditional half-range of \(3961/5000\), and the ordered-pair tail bound is approximately \(2.3531\times10^{-7}\) at the proposed ceiling. | PROVED | Table 2 and Theorem 3, equation (18), conditional on the displayed counts. The probability theorem requires 15 settings, 5,000 attempts each, scores in \(\{-1,0,1\}\), mutual independence of all 10,000 scores for each two-setting comparison, and the expectation ceiling for every paired trial. The tilt is \(11/10\). The mathematical argument works under that complete specification. The original archive was unavailable for independent verification. |
| C5 | Pairwise-independent sampling of the individual attempts suffices for the advertised cavity significance. | ASSUMED | Abstract, introduction, Remark 2, README, `engine.py` epistemic notes and `fixtures.json`. The weaker assumption is explicitly advertised. Its sufficiency is false. The formal statement of Theorem 3 is stronger. The actual microscopic encoding and late-pulse interpretation are also expressly assumed. |
| C6 | A constant spectator offset preserves the ceiling. The specified pricing certificates have a background-dependent floor, and a three-row apparatus realizes visibility \(1-4\epsilon\). | PROVED | Theorem 4 and Proposition 4. The offset must be constant on the prepared support, with the same reader. The floor requires \(B>0,\epsilon>0,\ x=B\epsilon,\ y=(B+1)\epsilon\), the specified \(c,d\) conditions, and \(B\epsilon<2\) for the second version. The stated absence of a smaller sharp pair is unused in the algebra. The construction requires \(0<\epsilon<1/4\), the specified two rotations and spectator, both mutual Hadamard turns, identity turns elsewhere, balanced input and diagonal difference score. The construction checks out. |
| C7 | Increasing the background beyond approximately \(0.597\) quanta restores near-unit visibility. | ARGUED | Introduction and Table 6. Invalid as written. The calculation establishes a limitation of one family of certificates. The explicit high-visibility construction has \(B=498.5\) at the numerical example. It does not establish the advertised implication at the crossing. |
| C8 | The two-disk constraints imply the imaginary-part, angle, chord and accumulated coherence inequalities, hence the conditional mass formula. | PROVED | Theorem 5, equations (21)–(27), with the zero-argument qualification below. Requires \(0<x\le y\le1\), a real nonnegative exterior center satisfying its disk bound, and the internal disk bound. Products require finitely many such factors with a uniform positive fractional gap. The contrast application requires \(V\le|\prod z_j|\). The mass formula additionally requires \((y_j-x_j)F=fy_j\), positive frequency and duration, the specified full angular budget, and \(0<V<1\). The final physical inference depends critically on these added premises. |
| C9 | The calcium observations exclude an ion-only, full-turn internal-contact mechanism in the specified model. | IDENTIFIED | Section 6.2 and Corollary 1. The manuscript uses a graphical Ramsey input, a spectroscopic frequency floor, a mass ceiling, sharp mass shares, stationary scalar updates, absence of exterior phase, multiplicative coherence, the angular-budget identification and an appropriate phase analyzer. The numerical separation is enormous given these identifications. The observations supplied here do not establish the winding, microscopic mass assignment or analyzer mapping. A calibrated delay-window measurement would test a related prediction without the winding assumption. |
| C10 | A uniform continuous delay window bounds the demodulated coherence by \(6/(\delta\omega T)\). | PROVED | Theorem 6. Requires \(T>0,\omega>0\), a finite nondecreasing schedule from zero to \(T\), piecewise constant coherence, \(|A_0|\le1\), multiplicative updates satisfying the disk constraints with \(0<\delta\le1\), and uniform readout time. Mixtures must be measurable and independent of sampled readout time. The summation-by-parts proof works. No experiment implementing this protocol is supplied. |
| C11 | The Schug depletion harmonics are separated under the stated deterministic ordinate perturbations, and later photon selection addresses a different observable. | ARGUED | Section 6.4, Table 5 and `schug_harmonic_summary()`. The arithmetic from supplied coefficients and radii is consistent. The fits, digitization and radii themselves cannot be checked. The operational distinction is reasonable, but the data provided here cannot establish a unique microscopic explanation of the difference. |
| C12 | The companion package independently reproduces every numerical result and verifies every printed digit, inequality and curve. | ARGUED | Introduction, data-availability statement, README, `reproduce.py`, `check_paper.py`, `engine.py` and tests. False as a description of the supplied implementations. Selected calculations and manuscript blocks receive substantive verification. Several important quantities are imported summaries, and substantial portions of the manuscript are outside the checker. |

## 3. Problems

### P0-1. The advertised sampling assumption does not imply the reported tail bound

**Locations:** `main.tex`, abstract, introduction item 2, Theorem 3 proof and Remark 2. Also `README.md`, `engine.py` and `fixtures.json`.

The abstract reports:

> “\(p = 2.35\times 10^{-7} < 10^{-6}\) under pairwise-independent sampling”

The formal theorem instead assumes:

> “all \(2n=10{,}000\) random variables […] are mutually independent”

The proof subsequently says:

> “Multiplying over \(k=1,\dots,n\) using pairwise independence”

This multiplication requires a joint factorization that pairwise independence of individual scores does not provide. The companion explicitly repeats the weaker wording as “pairwise-independent sampling across the 10,000 attempts.”

Here is a counterexample satisfying even independence between whole setting vectors.

Take a uniform random \(R\in\mathbb F_2^{13}\). Choose 5,000 distinct nonzero binary vectors \(a_k\) and set the first setting's scores to
\[
X_{1,k}=(-1)^{a_k\cdot R}.
\]
Each score is fair and any two are independent. With probability at least \(2^{-13}\), all 5,000 are \(+1\).

Independently, give setting 2 mutually independent scores with probabilities \(0.9\) for \(-1\) and \(0.1\) for \(+1\). Give the remaining settings independent fair scores. Every individual pair of scores is independent. The greatest expected half-difference is \(0.4\), comfortably below \(250/333\).

Let \(Y\) count the positive scores at setting 2. On the all-positive event at setting 1,
\[
B_{12}=20000-2Y.
\]
Since \(\mathbb EY=500\), Markov's inequality gives
\[
\Pr(Y\le1039)\ge1-\frac{500}{1040}.
\]
Consequently,
\[
\Pr\{\max B_{ij}\ge17922\}
\ge 2^{-13}\left(1-\frac{500}{1040}\right)
>6.3\times10^{-5}.
\]

This exceeds the advertised bound by more than two orders of magnitude.

**Fix.** Use the exact mutual-independence hypothesis from Theorem 3 throughout the manuscript and companion. Explicitly distinguish joint independence within each two-setting comparison from independence of individual pairs of observations. Report an upper bound on the tail probability, with appropriate rounding, and retain the exploratory qualification.

### P0-2. Table 6 converts a limitation of the certificate into a physical visibility claim

**Locations:** `main.tex`, introduction item 2, Section 5 after equation (19), and Table 6. The discrepancy survives in `main_extracted.txt`.

Section 5 correctly states:

> “a lower bound on the ceiling that the first-access method can prove”

and explicitly disclaims a lower bound on visibility.

Table 6 subsequently says:

> “background \(B>0.597\) quanta or Prop. 4 restores near-unit visibility.”

The latter claim is false. In fact, the general form of Theorem 2's own argument still excludes near-unit visibility for some backgrounds above that threshold.

Take both rails with \(B=0.6\) and \(\epsilon=10^{-3}\). Then
\[
x=0.0006,\qquad y=0.0016.
\]
Choose \(c=0.8,\ d=0.301\). The required rate comparison holds since
\[
2cx=0.00096
<0.301(0.0032-0.0016^2)
=0.00096242944.
\]
The same induction therefore gives
\[
V\le\frac1{1.8(1-0.301)}
=\frac1{1.2582}\approx0.7948.
\]
Here \(B>0.597\), yet the ceiling remains far below unity.

Proposition 4 establishes the existence of a quite different large-background apparatus with high contrast.

**Fix.** State that the indicated pricing family loses the ability to exclude the observed point estimate beyond the crossing. Present the near-unit construction separately as an existence result. Remove the general restoration claim.

### P0-3. The claimed scope of independent numerical reproduction is materially overstated

**Locations:** `main.tex`, introduction and Data Availability and Reproducibility. `README.md`, `reproduce.py`, `check_paper.py`, `engine.py`, `test_model.py`.

The data-availability statement promises that the software:

> “recomputes every bound, table, counterexample, and curve offline, and checks every printed digit in this manuscript”

The README further promises verification of:

> “every printed table cell, displayed number, inequality direction, and TikZ plot coordinate”

The implementation does considerably less.

* `check_paper.py` checks four numerical tables. It does not check Table 1, despite its marker, or Table 6.
* It checks eight selected inline blocks and four selected plot blocks. It does not verify the general algebraic equations, most prose numbers, Figure 1, many annotations, or the Schug bar geometry.
* A change from \(2f^2t/F\) to \(3f^2t/F\) in equation (26) would evade the scientific consistency checker if the marked numerical blocks stayed unchanged.
* `SCHUG_FIG10_INPUT` supplies the fitted coefficients, sensitivity radii and reference intervals. `schug_harmonic_summary()` recomputes amplitudes and interval endpoints from these summaries. It contains no least-squares fit or pseudoinverse sensitivity calculation.
* `BRANDL_FIG18_INPUT` supplies the graphical coordinates, residuals and conservative inputs. The software does not reproduce their extraction.
* `boost_threshold_removal_demo()` initializes the phase to the linear answer and checks its midpoint identity. This is a consistency example, with no independent computational derivation of uniqueness.
* Manifest verification establishes equality with frozen files. It cannot establish the correctness of an unexamined formula.

The test transcript lists 18 successful tests, consistent with the supplied test method names. Those tests cannot establish the universal coverage claimed.

**Fix.** Publish an accurate coverage inventory. Either narrow the reproduction claim to the implemented calculations or add the digitized observations, extraction procedures, fitting routines, sensitivity calculations, and missing manuscript checks. Distinguish numerical regression tests from mathematical proofs and independent data reconstruction.

### P0-4. The contact-label definition does not explicitly ensure normalization

**Locations:** `main.tex`, Definition 1(2), the paragraph following equation (2), Proposition 2(1).

Definition 1 specifies:

> “A finite collection of contact labels \(k=(v_1,v_2,n)\)”

The normalization argument then sums over both orders of every pair and every kind.

If the collection can be a proper subset, the claimed normalization is false. Take two rows with \(H=I\), one configuration, one kind of unit weight, one ordered label \((0,1,n)\), and identity turn. The displayed contact formula gives total probability \(1/2\).

The intended convention is apparent from the subsequent calculation. It is a necessary mathematical hypothesis. The existence witness also specifies only the forward ordered turn explicitly.

**Fix.** Define the label set to contain every ordered pair of distinct rows and every kind, or explicitly require all omitted labels to have zero weight. Specify the reverse-order turn and kind in the existence witness.

### P0-5. Several strict numerical bounds are rounded in the wrong direction

**Locations:** `main.tex`, Section 4.2, Table 3, Corollary 1, abstract and summary. Compare `engine.py` and `fixtures.json`.

The following are small numerical defects with no material effect on the large physical separations. They nevertheless affect statements presented as mathematical inequalities.

| Quantity | Manuscript formulation | Value from the stated formulas or fixtures |
|---|---|---|
| Conservative calcium frequency floor | \(F\ge4.1550\times10^{27}\) Hz | \(4.1549617177602146\times10^{27}\) Hz |
| Conservative calcium mass floor | \(M\ge18447.3\,\mathrm u\) | \(18447.289026842653\,\mathrm u\) |
| Glyph-center frequency floor | \(F\ge4.9452\times10^{27}\) Hz | \(4.9451590806907147\times10^{27}\) Hz |
| Alice deficit upper bound | \(2.526\times10^{-28}\) | \(2.526370865244547\times10^{-28}\) |
| Exceptional fraction to reach \(0.7922\) under equation (17) | \(\eta>16.63\%\) | Threshold \(16.62963855\ldots\%\) |
| Error budget to reach \(0.7922\) | \(\delta>4.145\) percentage points | Threshold \(4.14492492\ldots\) percentage points |
| Error budget to exceed \(0.762\) | \(\delta>1.125\) percentage points | Threshold \(1.12492492\ldots\) percentage points |

The reverse cycle-share expression also substitutes an upward-rounded frequency floor into a denominator to obtain a slightly too restrictive upper bound. The claimed \(1/400\) conclusion remains valid using the unrounded values.

`check_rounded()` implements nearest rounding. This is appropriate for approximate numerical displays and insufficient for certification of one-sided inequalities.

**Fix.** Retain exact expressions, including the exact mixture thresholds, and use approximate equality for nearest-rounded evaluations. Round certified lower bounds downward and upper bounds upward. Use non-strict inequalities when describing the minimum budget necessary to reach a target through equation (17).

### P0-6. A generated background fixture contains an inconsistent coordinate pair

**Locations:** `engine.py`, `run_all()` construction of `bg_curve`, and `fixtures.json`, `background_floor_curve`.

The fixture contains
\[
(B,\mathrm{floor})=(0.5968,\ 0.7922000065627394).
\]
Substitution of its stored abscissa gives
\[
1-\frac1{(2(0.5968)+1)^2}\approx0.79218106.
\]

The ordinate was evaluated at \(0.59685\), while the abscissa was separately rounded to four decimal places. The printed analytical crossing and the headline fixture value are consistent. The curve record is not.

**Fix.** Store the original abscissa, or evaluate the ordinate at the stored abscissa. Add a test that substitutes every exported curve coordinate into its governing equation.

### P1-1. The optical contrast inference needs explicit restrictions on access to histories

**Locations:** `main.tex`, Section 6.1, Theorem 5 and its final proof paragraph. `engine.py` epistemic notes.

The theorem includes
\[
V\le\left|\prod_j z_j\right|
\]
in its statement. Its proof attributes the analyzer bound to Cauchy–Schwarz on the summed history overlap.

For a fixed, history-independent Ramsey analyzer acting on the reduced two-level state, the inference is sound. Counting all trials by itself does not impose that restriction. Earlier sections expressly permit adaptive use of contact histories.

There is a concrete distinction within the supplied apparatus formalism. Use Proposition 4 with \(\epsilon=10^{-3}\) and choose the ion-like group \(S=\{0,2\}\). Its two configurations have internal probabilities \(\epsilon\) and \(3\epsilon\). On each of two dark steps let the turn be \(\operatorname{diag}(1,-1)\) for internal labels and identity otherwise. Both levels are stationary scalar eigenstates. Put \(r=1-4\epsilon\).

The internal overlap per step is \(-\sqrt3\epsilon\), and the exterior overlap is \(r+\sqrt3\epsilon\), real and positive. Thus \(z=r\). The history-averaged dark coherence is \(r^2\).

A reader retaining the history can correct the parity of the internal signs before its mutual-contact Hadamard turn. Summing over every history and every final label gives a signed half-range
\[
r(r+2\sqrt3\epsilon)^2>r^2.
\]
No trials have been discarded.

This example concerns the analyzer inference. It does not satisfy the full optical winding condition and does not refute the two-disk inequalities.

**Fix.** State that the analyzer has no access to the dark contact record, the dark factors form a single specified multiplicative evolution, and the scanned setting changes only the analyzer phase. Derive the contrast bound from the reduced density matrix and specify the conversion from the published contrast observable. Alternatively, retain \(V\le|\prod z_j|\) explicitly as a separate physical premise without claiming general derivation from unconditioned counting.

### P1-2. The optical phase variable requires a sharper physical interpretation

**Locations:** `main.tex`, abstract, Sections 6.1–6.3 and Table 6.

The quantity \(\arg z_j\) is the principal argument of a sum of complex overlap terms. It need not equal an accumulated microscopic angle along any individual exclusive history. It also discards whole \(2\pi\) windings.

The manuscript explicitly introduces the inequality
\[
\sum_j|\arg z_j|\ge2\pi ft
\]
and correctly observes that ordinary fixed-delay Ramsey measurements do not establish it. This is a substantial merit. The abstract's wording about contacts resolving every optical turn should make clear which angles are being constrained.

The invariant mass-gap identification and the removal of exterior phase are equally important. Rotating a complex overlap to make its exterior contribution real is a mathematical operation. Its physical interpretation requires a specified reference.

**Fix.** Define full resolution in terms of the ensemble overlap angles wherever the exclusion is summarized. Supply a model of the phase reference, the carrier mass assignment, and the measured analyzer observable. Retain the distinction between the actual fixed-delay comparisons and the proposed uniform-window experiment.

### P1-3. Some probability and rate descriptions are inaccurate

**Locations:** `main.tex`, introductory paragraph of Section 6 and Theorem 4(2).

Section 6 says:

> “every internal contact carries probability \(x^2\) or \(y^2\)”

The subsequent derivation correctly establishes these probabilities for the total event consisting of all internal labels. Individual labels have the probabilities in equation (1).

Theorem 4 calls \(x(2-x)\) an “exact rest-frame” hit rate. In the total rest frame the exact rate is
\[
2x-\det Q_S.
\]
The expression \(x(2-x)\) is attained when \(Q_S=xI\). For a single nonzero row with energy \(x\), the determinant vanishes and the hit rate is \(2x\).

The algebraic implication of the stated pricing inequality remains correct.

**Fix.** Replace the first statement with the probability of the union of internal labels. Specify the additional group-rest condition for equality in the second expression, or retain the expression solely as the lower bound from Lemma 1.

### P1-4. Domain qualifications are missing at several endpoints

**Locations:** `main.tex`, Proposition 2(2), Theorems 5 and 6.

* The two-disk conditions permit \(z=0\). Its principal argument is undefined. Equation (23) and the accumulated angular expression require an explicit convention or a separate zero-factor case.
* The delay-window formula divides by \(T\) and \(\omega\). Positive values should appear in the theorem's hypotheses. The physical application supplies them.
* The quadratic swap proposition says the alternative disagrees at \(E=2\) while quantifying over every real \(\kappa\). The two phases have ratio \(e^{2i\kappa t}\) there. They agree whenever \(\kappa t\in\pi\mathbb Z\), and the two proposed functional laws coincide identically for \(\kappa=0\). The displayed example at \(\kappa=\pi/2,\ t=1\) is correct.

**Fix.** Separate the case of vanishing coherence, require positive window length and frequency, and formulate the swap disagreement as an existence statement or use the explicit condition \(\kappa t\notin\pi\mathbb Z\).

### P1-5. Empirical provenance is insufficiently granular

**Locations:** `main.tex`, Table 1, Tables 3–5, Figure 3, Sections 4.3 and 6.2–6.4. `engine.py`, `results.py`, `fixtures.json`, README.

The paper promises provenance for every quantitative entry. The actual classification is mostly at the row or block level.

* The Schug sensitivity radii and fitted coefficients are external inputs to the supplied software. They are repeated inside `[Calculated]`, including fields copied directly from `SCHUG_FIG10_INPUT`.
* The Brandl graphical lower bounds and tick residuals are entered constants. Recorded PDF hashes identify proposed source files but do not verify the stated readings.
* The Chwalla contrast is likewise an external input.
* The cavity comparison depends on microscopic covariance and sharp fixed-group encoding in addition to the sampling assumption identified in Table 1.
* `results.py` exports the NIST neutral-atom value as `calcium_ion_mass_u`. The manuscript correctly identifies the underlying number as a neutral isotope mass. Its use as an approximate comparison is harmless at the displayed mass scale, but the fixture's high-precision label is misleading.
* The statement that every quantitative entry is marked conflicts with the absence of such classifications in the disposition table.

**Fix.** Distinguish supplied measurements, imported graphical or fitted summaries, reproducibly calculated quantities, and physical assumptions at field level. Supply the 49 phase values, ordinates and uncertainty half-widths for each Schug scheme, the Brandl axis calibration and glyph coordinates needed to reconstruct the graphical bounds, and the precise experimental contrast definitions.

### P1-6. The statistical comparison has additional limitations beyond sampling independence

**Locations:** `main.tex`, Section 4.3 and Remark 2.

The Chou comparison correctly distinguishes all-attempt and initialized-shot denominators, uses every attempted shot for its primary statistic, and acknowledges the exploratory selection.

Three qualifications should be clearer.

1. Theorem 3 assumes the expectation ceiling for every paired trial. Theorem 2 supplies such a bound only with the corresponding common preparation and reader assumptions. Setting-dependent preparation failures or drift can violate that bridge.
2. The initialized-shot Hoeffding calculation uses the actual initialized counts, as the code correctly implements. A confidence interpretation requires suitable conditional sampling assumptions for those retained shots.
3. The ordered-pair union bound covers the 210 comparisons within the selected scan. It provides no adjustment for scans or experimental publications selected after inspection.

**Fix.** State the required sampling and preparation model explicitly. Retain the exploratory description throughout the abstract and disposition. For a confirmatory experiment, specify the delay and statistic in advance, randomize settings, retain timestamps and failed preparations, and test the fixed-final-pulse route proposed in Section 7.1.

### P1-7. The numerical test suite leaves important claims untested

**Locations:** `reproduce.py`, `check_paper.py`, `engine.py`, `test_model.py`, `test_mutations.py`.

The quadrature, contact counterexample and several numerical regression tests are useful. Important limitations remain.

* `compare_tree()` uses an absolute tolerance of \(10^{-12}\). At that tolerance a deficit of order \(10^{-28}\) is numerically indistinguishable from zero in the JSON comparison.
* The purported exact rational block certificate is converted through `Decimal` and then `float` before the test compares it to \(0.78\) and \(0.88\). The rational inequalities could be tested directly.
* The two-disk sweep takes only `rho_frac=1.0`, sampling the internal circle boundary. It omits the disk interior and the zero-coherence case.
* No supplied test evaluates the adaptive-tree induction, the late-pulse intertwining identity or the common-mixture bound on explicit reader trees.
* The Schug separation test calls the same summary routine whose inputs already include the fitted results and radii.
* `test_swapped_schug_schemes_rejected` changes one amplitude cell. It does not swap the schemes as its name suggests.
* The boost solver assumes a unitary \(L\) without checking that precondition and allows an absolute threshold slack of \(10^{-12}\). Its tests use a small set of real rotations and diagonal reference matrices.

**Fix.** Use scale-sensitive tolerances and exact rational comparisons where available. Add property and boundary tests, numerical tests of actual adaptive readers, independent reconstruction of the graphical analyses, and mutations of presently unexamined equations and summaries.

### P1-8. Standard mathematical and physical context needs clearer attribution

**Locations:** `main.tex`, Sections 2–4, 6.1 and 7.2.

The paper names Cauchy–Binet, Cauchy–Schwarz, AM–GM, Chernoff, Markov and Hoeffding. Its elementary uses of those inequalities are sufficiently transparent. The spinor representation of four-momentum, quantum-instrument description, relation between inaccessible marker overlap and interference, and visibility versus path-information framework receive little standard background attribution.

The supplied texts give no basis for accusing the manuscript of appropriating a particular published theorem. They also give no basis for independently establishing priority for the more specialized new-looking inequalities.

The equivalence of finite recorded histories in Section 7.2 follows directly when the same instruments, initial state and accessible measurements are stipulated. It should be characterized as an operational identity under matched descriptions.

**Fix.** Add standard references for the Lorentz-spinor convention, quantum instruments, interferometric distinguishability and the quoted concentration bounds. Identify precisely which restricted collision, adaptive-readout and two-disk results are claimed as contributions.

### P2-1. The figures and summary use inconsistent notation or imply stronger bounds

**Locations:** `main.tex`, Table 1 and Figures 2–3.

* Table 1 uses \(d\) in the delay-window expression where Theorem 6 uses \(\delta\).
* Figure 2(a)'s dashed lines at \(\pm75.08\%\) suggest a bound on individual signed means. Theorem 2 bounds half-range. A constant score of \(+1\) is permitted by the theorem. A centered or explicitly annotated range comparison would be more accurate.
* Figure 2(b) places its \(B=1/2\) marker at \(0.7508\), while equation (19) gives a floor of exactly \(0.75\). Label the marker separately if it denotes the chosen small-background certificate.
* Figure 3(a) titles its axis as \(\log_{10}(M_{\min}/\mathrm u)\) but labels ticks by \(10^k\). Use either a logarithmic mass axis or numerical logarithms as tick labels.

**Fix.** Make the notation and graphical quantities correspond directly to their governing formulas.

### P2-2. Internal project language and extracted-text artifacts remain

**Locations:** `main.tex`, Section 7.2 and Data Availability. `README.md`, `engine.py`, `results.py`, `main_extracted.txt`.

The references to a “single universal subject or felt experience,” “verbatim isolated clean-room referee reports,” the interactive page, and the “4K Executable Cinema mechanism film” do not contribute to the scientific verification here. `engine.py` also refers to an undefined `Split(x, y, z)` in a docstring.

The extracted text corrupts some mathematical typography and the reproduction command. In particular, it displays `^--fromscratch` where the source contains `--from-scratch`. The extracted Chou article DOI also loses a hyphen present in the TeX source.

All eleven bibliography keys referenced in the supplied TeX have corresponding entries. I found no explicit Lean or proof-assistant reference and no explicit AI-generation statement in the manuscript. No forbidden-brand list was supplied. The affiliation, domain and custom package names are visible, but I cannot establish that any of them violate a specified restriction.

**Fix.** Remove unrelated project references from the scientific description, clean up undefined implementation terminology, and verify copyable commands, DOI strings and mathematical accessibility against the actual rendered document.

## 4. What is solid

### 4.1. Independent reconstruction of the boost theorem

The central uniqueness proof withstands rederivation.

**Step 1. Resolved-map covariance.** For two active edges, evaluation on a matrix unit gives
\[
K_{ji}\overline{K_{j'i'}}D_i\overline{D_{i'}}
=
K_{ji}\overline{K_{j'i'}}D_j\overline{D_{j'}}.
\]
Division is legitimate because both entries are nonzero. Unit modulus then gives a common ratio \(D_j/D_i=u(t)\).

The active graph contains a directed cycle. Unitarity supplies a successor to each active column, and preservation of the contact probability keeps that successor active. On a cycle of length \(m\),
\[
u(t)^m=1.
\]
Composition over real shifts implies \(u(t)=u(t/m)^m=1\). This argument correctly avoids assuming continuity in time.

**Step 2. Frame construction.** Write \(D=\det B\), \(d=|D|^2/4\). For \(0<a<b\), \(ab\ge d\), choose
\[
r=\sqrt{2a},\qquad w=D/r,\qquad q=2b-|w|^2.
\]
The threshold guarantees \(q\ge0\). With
\[
y=i\frac{\alpha}{\beta}
       \sqrt{\frac{|\beta|^2q}{|\alpha|^2}},
\qquad
F=\begin{pmatrix}r&0\\y&w\end{pmatrix},
\]
one has \(|y|^2=q\) and \(\det F=D\). Hence \(g=B^{-1}F\) has determinant one.

The cross term in \(|\alpha r+\beta y|^2\) vanishes. Therefore
\[
\frac{|\alpha r+\beta y|^2+|\beta w|^2}{2}
=|\alpha|^2a+|\beta|^2b.
\]
The phase choice and factor of two are correct, including complex \(\alpha,\beta\).

**Step 3. Contraction.** Write \(a=m-s,\ b=m+s\). The new radius is
\[
s'=\big||\alpha|^2-|\beta|^2\big|s<s.
\]
The product \(m^2-(s')^2\) remains above the threshold. Iteration, followed by energy continuity, gives
\[
\chi_t(a)\chi_t(b)=\chi_t(m)^2.
\]
This independently confirms the manuscript's compactness argument.

**Step 4. Threshold removal.** For arbitrary \(0<a<b\), let \(s=(b-a)/2\), \(m=a+s\), and \(h\ge d/a\). The pairs \((a,h+s)\) and \((m,h)\) have equal sums and products above threshold. The same is true of \((b,h)\) and \((m,h+s)\). Multiplication of their two phase identities cancels the auxiliary factors exactly.

Continuity at zero and \(\chi_t(0)=1\) then give energy additivity on the nonnegative half-line.

**Step 5. Calibration.** For integers \(p\ge0,\ q\ge1\),
\[
\chi_t(p/q)
=\chi_{t/q}(p/q)^q
=\chi_{t/q}(p)
=\chi_{t/q}(1)^p
=e^{i\kappa tp/q}.
\]
Energy continuity extends this identity to every nonnegative real energy. Equal total credit makes the complement energy difference the negative of the clock energy difference, producing the sign \(T-R\).

**Finding.** All substantive signs, factors and inference steps hold. The proof establishes a functional law for already stipulated shifts and universal row phases. It leaves the physical clock assignment, elapsed displacement, calibration scale and origin of the covariance premise open.

### 4.2. Spacelike transfer and probability conservation

Under the complete label convention, Cauchy–Binet gives the unordered determinant sum \(\det Q\). Counting both orders supplies the factor two in the denominator of equation (1).

For a crossing contact, direct calculation gives
\[
\det\left[
\begin{pmatrix}
-|\beta|^2 & \bar\alpha\beta\\
\alpha\bar\beta&|\beta|^2
\end{pmatrix}
\right]
=-|\beta|^4-|\alpha|^2|\beta|^2=-|\beta|^2.
\]
Congruence by \(B\) multiplies this by \(|\det B|^2\). Activity guarantees invertibility, and changing which contacting row belongs to the cut negates the increment without changing its determinant.

The excursion estimate correctly uses \(\Pi_{\mathcal B}K_k\Pi_{\mathcal A}=0\), contractivity of projection and trace preservation. It does not require an intermediate measurement of the three sectors.

**Finding.** The determinant sign, normalization factor and telescoping argument are correct under the intended instrument definition.

### 4.3. Independent reconstruction of the first-access ceiling

For a sharp group with \(E_S=e\), the complement probability is
\[
\det(I-Q_S)=1-2e+\det Q_S.
\]
The group hit probability is thus \(2e-\det Q_S\). Positivity and fixed trace give \(0\le\det Q_S\le e^2\). These inequalities also hold after averaging with the squared state amplitudes because the individual \(K_k^\dagger K_k\) are diagonal.

Let \(R^2=(1+c)(1-d)\). The product of the two pricing weights is respectively
\[
1,\quad R^2,\quad (1+c-d)^2
\]
for zero, one or two newly touched groups. For simultaneous access,
\[
1+c-d-R^2=cd\ge0.
\]
Thus the required product inequality holds in all cases.

For each child, weighted AM–GM gives the bound
\[
2\|a\|\|b\|R^{\alpha_k+\beta_k}\|K_ka\|\|K_kb\|
\le
w_a\|b\|^2\|K_ka\|^2+
w_b\|a\|^2\|K_kb\|^2.
\]
After summation, the excess term for the untouched \(S\) group is at most
\[
\|a\|^2\|b\|^2
\left[2cx-d\{2(x+\epsilon)-(x+\epsilon)^2\}\right]\le0.
\]
The \(T\) term has the corresponding reversed branch roles and the same sign. The surviving term is \(2\|a\|^2\|b\|^2\). Division gives precisely the inductive estimate used in the paper.

At the root, the factor \(4\|a\|\|b\|\) from the score difference becomes \(2\|a\|\|b\|\) for half-range and is bounded by \(\|a\|^2+\|b\|^2\).

Finally,
\[
\frac{2x}{2(x+\epsilon)-(x+\epsilon)^2}
=\frac{2x}{x+\epsilon}\frac1{2-x-\epsilon}
\le\frac{2/3}{2-3/2000}
=\frac{4000}{11991}<\frac{167}{500}.
\]
Consequently,
\[
\frac{1}{(1+1)(1-167/500)}
=\frac{250}{333}.
\]

**Finding.** The induction, simultaneous-access case, score normalization, numerical ratio and final factor are correct. The proof is stronger than the abstract in one respect. Its mathematical argument does not require disjointness of the two sharp groups.

The late-pulse identity follows from \(D K_{t,k}=K_{0,k}D\) and leafwise cancellation of diagonal phases. The common-mixture inequality follows by linearity and the triangle inequality, with substantially all of the exceptional-component control carried by its explicit premise.

### 4.4. Independent reconstruction of the Chou statistic and tail calculation

The 15 failure counts in Table 2 sum to 2,234, giving 72,766 initialized attempts out of 75,000. The extreme signed counts are
\[
3969-81=3888,\qquad 31-4065=-4034.
\]
The unconditional half-range is
\[
\frac{3888-(-4034)}{10000}
=\frac{3961}{5000}=0.7922.
\]
The initialized-shot statistic is separately
\[
\frac12\left(\frac{3888}{4855}+\frac{4034}{4859}\right)
=\frac{19238431}{23590445}.
\]
Both agree with the stated fractions.

For the ordered-pair statistic,
\[
B_{12,7}=2(5000)+3888+4034=17922.
\]
Let \(t=1.1\). Convexity on \([0,2]\) gives
\[
t^u\le1+\frac{1.1^2-1}{2}u
=1+\frac{21}{200}u.
\]
For one paired trial the two expectation bounds have arithmetic mean at most \(1+\frac{21}{200}(1+U)\). Their product is at most the square of this mean. Mutual independence of the 10,000 scores for that comparison permits multiplication.

There are \(15\cdot14=210\) ordered pairs. The resulting expression at the proposed ceiling is
\[
210\left(\frac{26281}{22200}\right)^{10000}
\left(\frac{10}{11}\right)^{17922},
\]
consistent with the fixture's \(2.35306415516\times10^{-7}\). At \(U=0.762\), the growth factor is \(1.18501\), consistent with the reported \(0.00504276255\).

**Finding.** The score signs, denominators, exponent, chord slope and union-bound multiplier are correct. The formal result requires the stronger sampling assumption described in P0-1. The archive-level and shot-level premises remain unverified.

### 4.5. Collective-background floor and three-row construction

From \(cB\le d(B+1)\), one obtains
\[
B(1+c)+(B+1)(1-d)\le2B+1.
\]
AM–GM therefore implies
\[
B(B+1)(1+c)(1-d)\le\frac{(2B+1)^2}{4}.
\]
Taking reciprocals of positive quantities yields the claimed floor with the correct inequality direction.

The crossing is
\[
B_{\rm cross}=\frac12\left(\sqrt{\frac{5000}{1039}}-1\right)
\approx0.59684998.
\]

For Proposition 4, the first two rows contribute \(\operatorname{diag}(1,1-4\epsilon)\) and the spectator supplies \(\operatorname{diag}(0,4\epsilon)\). The two mutual labels have combined probability \(1-4\epsilon\). For the normalized balanced input the Hadamard output has population difference
\[
\frac{|1+z|^2-|1-z|^2}{4}=\Re z.
\]
The other labels have equal summed probability on the two configurations and cancel in the signed expectation. The result is \((1-4\epsilon)\Re z\).

At \(\epsilon=10^{-3}\), the background is \(498.5\) quanta and the amplitude is \(0.996\). These values agree with the companion.

**Finding.** Both results are mathematically sound within their distinct scopes.

### 4.6. Independent reconstruction of the optical inequalities and mass scale

Set \(a=xy\), \(D=y^2-x^2\), \(L=x^2+y^2-2x^2y^2\), \(u=\Re z-b\), \(v=|\Im z|\). Direct expansion gives
\[
L^2-D^2=4a^2(1-x^2)(1-y^2).
\]
The exterior disk then implies \(4a^2b^2+D^2\le L^2\). Cauchy–Schwarz with \(u^2+v^2\le a^2\) yields
\[
2abu+Dv\le aL.
\]
Meanwhile,
\[
|z|^2=b^2+2bu+u^2+v^2\le1-L+2bu.
\]
Combining the inequalities gives
\[
Dv\le a(L-2bu)\le a(1-|z|^2).
\]
Both inequality directions are correct.

Since \(D\ge2x(y-x)\) and \(1-|z|^2\le2(1-|z|)\),
\[
(y-x)|\Im z|\le y(1-|z|).
\]
For the left half-plane, \(b\ge0\) gives \(|z|\le xy\le x\). For the right half-plane, splitting at radius \(1/2\) and using the sine chord on \([0,\pi/2]\) gives the claimed angle inequality. The chord bound follows from the same imaginary-part estimate and the triangle inequality. I find no factor error in either constant.

For nonzero successive factors and the stated fractional gap,
\[
|z_j|\le1-\frac{\delta}{\pi}|\arg z_j|
\le e^{-\delta|\arg z_j|/\pi}.
\]
Under the explicit contrast and winding premises, the product therefore gives
\[
V\le e^{-2f^2t/F}.
\]

Substituting the conservative inputs,
\[
F_{\min}
=\frac{2(4\times10^{14})^2(0.009)}{\ln2}
=\frac{2.88\times10^{27}}{\ln2}
\approx4.15496172\times10^{27}\ {\rm Hz}.
\]
Using the supplied atomic mass conversion gives approximately \(18447.289\,\mathrm u\). At \(F=10^{25}\) Hz the full-turn exponents at delays of one, five and nine milliseconds are respectively \(-32,-160,-288\). The reverse angular fraction at nine milliseconds is
\[
\frac{10^{25}\ln2}{2.88\times10^{27}}
\approx0.002406761<\frac1{400}.
\]

**Finding.** The mathematical tradeoff, reversal of the logarithmic inequality, frequency units, factors of \(2\) and \(\pi\), and physical scale are correct under the stated identifications. The coverages of the graphical inputs and the history-access restriction are separate issues.

### 4.7. Uniform-window bound

The normalized primitive is correctly signed,
\[
F(t)=\frac{e^{-i\omega t}-1}{-i\omega T},
\qquad |F(t)|\le\frac2{\omega T}.
\]
The chord inequality telescopes to
\[
\delta\sum_j|A_j-A_{j+1}|
\le3(|A_0|-|A_n|).
\]
Discrete summation by parts gives the endpoint term \(F(T)A_n\) and the terms \(F(t_{j+1})(A_j-A_{j+1})\). Their sum is bounded by
\[
\frac{2}{\delta\omega T}
\left[\delta|A_n|+3(|A_0|-|A_n|)\right]
\le\frac6{\delta\omega T}.
\]
At the quoted numerical inputs the denominator \(\delta\omega T\) is \(320\pi\), giving
\[
\frac6{320\pi}\approx0.00596831<0.00625.
\]

**Finding.** Correct for the stipulated continuous uniform timing distribution and independent mixtures of schedules. The text appropriately recognizes that a finite timing grid needs its own partial-sum bound.

### 4.8. Schug summary arithmetic

Using the supplied coefficients,
\[
\sqrt{2.56072^2+(-2.85843)^2}\approx3.83769579,
\]
\[
\sqrt{(-0.03118)^2+0.15643^2}\approx0.15950717.
\]
Adding and subtracting the supplied radii, with the lower endpoint clipped at zero, gives the reported intervals to the displayed precision.

The gap between the two intervals exceeds 2.24 percentage points. The separation is consequently robust **if** the supplied sensitivity radii are valid bounds on the stated perturbation sets.

The text correctly avoids claiming a confidence level, exact zero modulation in the \(V\) scheme, or irreversible microscopic records from this calculation.

## 5. Confidence

These are subjective probabilities of the respective claims at the scopes specified in Section 2. They do not represent estimated experimental confidence levels.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 99.9% | The determinant and projector calculations are complete with the intended full label set. |
| C2 | 99.9% | Independent reconstruction confirms the cycle, frame, contraction, threshold-removal and calibration arguments. |
| C3 | 99.8% | The weighted induction and normalization check out, including simultaneous first contacts. |
| C4 | 99.9% | The displayed counts and formal independence hypothesis give the stated statistic and conditional tail bound. |
| C5 | 0% | An explicit pairwise-independent counterexample violates the advertised bound. |
| C6 | 99.9% | The pricing-floor algebra and explicit Kraus construction are independently checkable. |
| C7 | 0% | The stated general restoration implication fails even within the manuscript's own pricing framework. |
| C8 | 99.8% | The two-disk calculation and product implication are sound once the argument domain and contrast premise are specified. |
| C9 | 97% | The conditional exclusion has a very large numerical margin. The original graphical observation and precise analyzer definition remain unavailable. |
| C10 | 99.9% | The variation estimate and summation-by-parts identity directly establish the bound for the specified protocol. |
| C11 | 80% | The summary arithmetic and operational distinction are credible. The underlying point extraction and deterministic radius calculations are unavailable. |
| C12 | 0% | Static inspection directly disproves the claimed universal verification coverage. |

**Work as a whole — 0% as submitted**, where “the work as a whole” means that all central mathematical, empirical and reproduction claims are simultaneously correct at their advertised scopes. This conjunction includes demonstrably false claims about sampling sufficiency, background restoration and verification coverage. The individual probabilities above distinguish those failures from the substantial mathematical results that survive.

## 6. What would change my mind

### Toward acceptance without narrowing

1. Correct the independence language everywhere and supply a justified experimental sampling model. A preregistered, independently reproduced comparison with randomized settings and shot-level records would materially strengthen the cavity result.
2. Remove the implication from the certificate crossing to near-unit visibility. Alternatively, provide an actual attainability theorem with precise parameter ranges.
3. Complete Definition 1, state the optical analyzer restrictions and endpoint conventions, and repair the directed rounding errors.
4. Provide the original graphical observations in reusable numerical form, together with axis calibration, extraction and fitting procedures. Recompute the Schug uncertainty bounds independently from the pointwise perturbation budgets.
5. Make the reproduction claims match the implemented coverage, with successful independent execution against the complete frozen package.
6. For a stronger physical conclusion, derive or experimentally constrain the microscopic row assignment, resolved covariance, exterior phase contribution and access to contact records. Performing the proposed uniform-delay protocol with a calibrated timing distribution would be especially informative.

### Toward rejection of the retained mathematical core

1. An admissible finite apparatus satisfying all four boost hypotheses with a genuinely nonlinear phase would overturn the phase theorem.
2. A valid sharp-sector adaptive reader exceeding \(250/333\) with unchanged input masses, exclusive histories, phase-only variation and diagonal scoring would overturn the first-access theorem.
3. A valid disk point violating equations (22)–(24), or a valid multiplicative schedule exceeding the uniform-window bound, would overturn the corresponding optical results.
4. Evidence that the Chou outcome definitions or published ion contrast observables do not correspond to the quantities used here would invalidate the affected empirical comparisons.
5. Independent reconstruction showing substantial graphical extraction errors or sensitivity radii too small to cover the prescribed perturbations would invalidate the Schug robustness claim.

None of the identified defects currently supplies a counterexample to the retained boost theorem, adaptive-tree induction or two-disk geometry.

## 7. Not checked

I read the supplied `MANIFEST.txt`, `main.tex`, `main_extracted.txt`, `README.md`, `reproduce.py`, `check_paper.py`, `engine.py`, `results.py`, `fixtures.json`, `TESTS.txt`, `test_model.py` and `test_mutations.py`. The review was limited to those texts.

I could not independently verify the following.

* **Original Chou archive.** The two CSV files and upstream data README were absent. I need those files to verify the archive hashes, delay selection, phase ordering, outcome definitions and raw count extraction.
* **Executable reproduction.** I did not run the Python programs or tests. The complete `SHA256SUMS`, `results.json`, raw data directory and package structure are needed to test the advertised command. The supplied test transcript is evidence of a reported run.
* **Figure provenance.** The original Brandl and Schug PDFs, graphical extraction procedures, axis calibration data and individual digitized observations were missing. PDF digest strings alone cannot establish the graphical readings.
* **Published physical inputs.** The original experimental papers, frequency recommendations, isotope tables and constants references were unavailable. I checked the calculations using the supplied values. I could not verify the sources' precise statements or uncertainties.
* **Experimental assumptions.** There are no shot timestamps, acquisition schedules, drift diagnostics, microscopic contact records or independent determinations of physical row holdings. The independence, covariance, winding and carrier assignments cannot be inferred from the supplied aggregate summaries.
* **External citations and priority.** I checked internal citation correspondence. I could not authenticate external identifiers, establish historical originality or conduct a literature comparison.
* **Rendered document.** The actual PDF and `recognitionphysics-paper.sty` were unavailable. I could compare the TeX with the extracted text but could not establish whether apparent extraction defects occur visually in the rendered document.
* **External repository contents.** I could not verify the archive location, claimed supplementary reports, web page, film, licensing files or other materials outside the supplied room.
