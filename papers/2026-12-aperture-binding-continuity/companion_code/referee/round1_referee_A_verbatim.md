# Referee report on *The Aperture Law, Conscious Binding, and Continuity*

**Submission dated 22 December 2026 · Independent first-round review**

| Decision | Verdict |
|---|---|
| Theory / Claims | **MAJOR REVISION** |
| Engineering / Mathematical Utility | **DIAGNOSTIC ONLY** |

The general optimized-score identity in Theorem 5.1(c) is false, even for CHSH on a single Bell pair. The reported ten-exchange numbers survive. The distinction is whether both sectors have a common optimizer at the unflagged party. The finite-history construction has useful, reproducible mathematical content. Its scores distinguish the specified directed schedules. They cannot identify a subject or establish physical continuity without additional premises.

The submitted run exited successfully. I independently recovered the reported matched scores and all six continuity rows. I also obtained a forbidden two-account score from the submitted independent verifier and an incorrect bottleneck from the main engine on rational input. The code is useful for reproducing the supplied cases. I would withhold reliance on it as a general exact reference until the discrepancies below have regression tests.

**Scope of review.** I read `paper/main.tex`, its preamble, all 18 section and appendix files, `references.bib`, the local style, the companion README, engine, fixture builder, checker, runner and all six files in `tests/`. I also examined the figure and table generation paths, map, published data, run outputs and selected embedded PDF text. All evidence comes from this workspace and the requested reproduction. I checked attribution against the mathematical content and the supplied bibliography. The cited publications themselves are absent. Bibliographic metadata, priority and the empirical literature have no independent external verification in this report. I did not rebuild TeX or visually certify every PDF page.

Citations such as `05_dial:19–45` refer to one-based lines of `paper/sections/05_dial.tex`. Code references are relative to `companion_code/`. “Engine” means `aperture_binding_engine.py` and “Builder” means `build_fixtures.py`. The accompanying [checks](referee_checks.py) and [transcript](referee_checks.txt) leave both submitted directories unchanged.

## P0 · Blocking faults

### P0.1 · The optimized dial identity fails in its named example class

**Theorem 5.1(c), Eq. (5.2), `05_dial:7–24,37–45`, PDF pp. 11–12.** Also `00_title:19`, `01_introduction:14,31,40`, `13_scope:8,27` and `README.md:74`.

Write $q=\sin^2t$. Only $A$ can read the sector. For an ordinary linear Bell payoff with arbitrary local POVMs, let $f_i(Y)$ be the best payoff in sector $i$ with the entire family of $R$ measurements fixed at $Y$. Compressing the aperture measurements to their blocks and taking direct sums gives

$$
F(q)=\max_Y\big[(1-q)f_0(Y)+q f_1(Y)\big]
\le (1-q)\max_Y f_0(Y)+q\max_Y f_1(Y).
$$

For $0<q<1$ and attained maxima, equality requires and is implied by a common maximizing $Y$. Line 45 proves the upper bound but lets the unflagged party optimize twice. Giving $R$ the flag changes the experiment.

**Counterexample.** Take $A_0,O'$ trivial or fixed pure spectators, and prepare
$$
\frac{|0\rangle_R|10\rangle_O+|1\rangle_R|01\rangle_O}{\sqrt2}.
$$
The outsider has exactly one unit, the receivers are empty, and $S(R)=1$. After the turn the erased block is $I_R/2$ times a vacuum flag, and the transmitted block is a Bell pair. Their CHSH maxima are $2$ and $2\sqrt2$ under `04_sides:78–95`, which allows deterministic readings. At an extremum each qubit reading on $R$ is constant or a traceless Pauli direction. A constant among the two bounds the entire score by $2$, attainable by constants. If both are traceless, the erased block contributes zero and the transmitted block attains $2\sqrt2$. Therefore

$$
F(q)=\max\{2,2\sqrt2\,q\},\qquad F(1/2)=2
\quad\text{versus the claimed}\quad 1+\sqrt2.
$$

This is an exact optimization. The numerical angle sweep in the checks only illustrates it. The share here is exactly $q$.

**Repair.** Keep (a) and (b). State the displayed optimization and its equality condition for local scores. Give Theorem 5.2(d) its own proof. Its two sectors have correlation tensors equivalent to $\operatorname{diag}(V,-V,1)$ and $\operatorname{diag}(1,-1,1)$ with the same $R$ axes $Z,X$. The aperture can use the two different optimal angles. In fact, invert the mark on receivers $(4,5)$ controlled by account 2 using the three turns of line 62 with $s$ negated. It fixes empty receivers and unmarks a transmitted unit to $|10\rangle$. Occupation readout can then select the angle without measuring which rail carried the mark. This also avoids assuming a nondestructive two-rail particle-count measurement. I simulated this readout on all 66 settings. Engine lines 313–342 optimize only the aperture for fixed far-side questions. Builder lines 301–312,323–345 check a special family that admits common optimizers.

### P0.2 · Full share does not force a tensor factorization of the physical aperture

**After Theorem 3.2, `03_share:7–17,37`.** The claim concerns any finite dimension. Take $\dim A=8$, $\dim R=4$, $\dim O=2$, and
$$
|\psi\rangle=\frac1{\sqrt6}\sum_{i=0}^2\sum_{j=0}^1 |i\rangle_R|2i+j\rangle_A|j\rangle_O .
$$
Then $\rho_{RO}=(I_3/3)\otimes(I_2/2)$ on its support, so the share is one. A split of all of $A$ needs factor dimensions at least 3 and 2. No factor pair of 8 qualifies. A unitary on $A$ preserves its dimension. The example uses only powers of two for physical dimensions.

Replace the claim with a tensor identification of the **support** of $\rho_A$, or a decoding isometry into a suitably enlarged output. The product-marginal conclusion and Theorem 3.2 are intact. Likewise $2S(R)$ is a universal upper bound, attainable with enough room for a purifier. A specified small $X$ can have a smaller maximum.

### P0.3 · The independent scorer sometimes changes the anchor between returns

**Definition 8.1, `08_coherence:25–36`, Theorem 8.2, lines 60–69. `tests/test_independent.py:176–224` versus Engine 404–431.**

The second `trace_return(r1[2])` takes its hub from the source of the next exchange. If this exchange enters the original hub, it can begin a valid excursion from a different hub. The routine combines the two anyway and records the first hub. The main engine checks the source of both legs.

* On eight rounds $P(0,1;\alpha_j)P(2,0;\beta_j)$, the main engine finds no key. The test routine gives $\phi(\{0,1\})=1/8$, violating the minimum-size theorem.
* Even on the manuscript's own 16-round reference, the independent scorer gives $1/8$ instead of zero on $\{3,5\}$, $\{0,2,3,5\}$, and $\{0,1,2,3,5\}$. On all 1,530 nonempty subsets of the six histories my separate implementation agreed with the main engine.

Pass the original anchor into both calls, reject an incoming second launch and assert disjoint interiors excluding the anchor. Test these examples and rerun the exhaustive comparison. The published six-account comparisons alone missed the error.

### P0.4 · Rational scores can be ordered incorrectly and strict perspectives lost

**Postulate 2, `07_postulate:19–26`, `08_coherence:49–54`, Engine 29–47,435–505, `README.md:8,85`.** Fractions survive the determinant, but edge ordering converts them to 50-digit numbers. The cut scan assumes that ordering is exact. Perspective extraction also imposes an absolute $10^{-40}$ gap.

Here are reproducible cases from `referee_checks.py`. Start with $h_3(0,1,2;8)$ followed by $h_3(3,2,4;8)$. Replace the opening $3\to2$ swap of one zero-based round of the second triple by the rational orthogonal matrix

$$
\begin{pmatrix}d&s\\s&-d\end{pmatrix},
\qquad d=\frac{2N}{N^2+1},\qquad s=\frac{N^2-1}{N^2+1}.
$$

* $N=10^{30}$, round 0. The shifted key skips that opening and still weighs $1/8$. The correct five-account bottleneck is $1/8$. The engine selects the lighter key, undershooting by $d^2/32\approx1.25\,10^{-61}$.
* $N=10^{22}$, round 1. The full score is strictly below $1/8$ by $d^2/32\approx1.25\,10^{-45}$. The original triple is a strict perspective. The engine returns only the full set.

Use exact comparisons for rational edges and strict superset decisions. Document any approximate policy for mixed arithmetic and report unresolved near ties. These are counterexamples to general exactness. They do not change any published rational score I checked.

## P1 · Required scope, proof, attribution and verification repairs

### P1.1 · Specify the entropy hypotheses

**Remark 3.6, `03_share:75–77`, `13_scope:8`, `14_related:6`, `references.bib:120–135`.** Vanishing on pure states alone is insufficient for arbitrary spectral functions. Complementary reductions share nonzero eigenvalues and may have different zero multiplicities. For $D(\rho)=\dim(\rho)(1-\operatorname{tr}\rho^2)$, a Bell pair $RA$ and a pure qubit $O$ give $D(R)=D(A)=1$, $D(RO)=2$, $D(O)=D(RA)=0$. The purported sum is $1/2$. Require zero-padding invariance and a nonzero denominator. The trace-form uniqueness statement is defensible with continuity on $[0,1]$ and product additivity on all finite distributions. State these quantifiers and distinguish the entropy characterization from conservation alone. Linear entropy really can violate the required strong subadditivity. Take $RA_1$ Bell and $A_2$ independently maximally mixed, purified outside. The two sides of the inequality in line 44 become $1$ and $3/4$.

### P1.2 · State the actual preparation and measurement restrictions

**`02_setting:26–28,45–49`, Corollaries 4.2–4.3 and Theorem 4.4, `04_sides:5–13,44–53,82,101–110`, `05_dial:50,108–116`.**

* The two-sided formula assumes conditional product vectors across $A,O$. Nondemolition of the side alone does not imply this factorization if the markers started entangled. $V_O$ attenuates the joint branch coherence. With $V_A=0$, raw interference at $R$ alone is zero even for $V_O=1$. Identify the interferometer, erased record and prior weights before calling an overlap fringe visibility.
* The dial conditions are sufficient. “Every condition … is necessary” is false. Start both receivers **full** in $|11\rangle$. In each outside basis branch one pair is full-full and the other is empty-full. The latter supplies the amplitude $-\sin t$ to fill the empty outsider rail. The erased receiver flag is $|11\rangle$ and the transmitted receiver qubit carries the original rail with a common minus sign. The same affine share follows. Even mixed inputs admit the flagged entropy argument. Builder 336,348–352 tests one unequal-angle example at $V=1/\sqrt2$ only.
* Proposition 5.3 needs separate number-incoherent ancillas and no shared phase resource, as used in its proof. Number conservation on the enlarged space alone does not force the effective signal observable to be diagonal with coherent ancillas. The unrestricted CHSH convention allows constant readings. Engine 345–354 omits their floor of 2 and returns 0 for a purified maximally mixed pair. Use $\max(2,2\sqrt{\lambda_1+\lambda_2})$ or narrow the helper's contract. The reported marked pairs already meet that floor.

### P1.3 · Repair causality and communication-cost language

**Theorems 6.1, 6.3 and 6.4, `06_silence:7–17,43–57,61–79,98–100`, `14_related:6`, `references.bib:245–253`.**

* Theorem 6.1 is correct for the stated unitary acts. Distinguish an instantaneous $RO$ operation from an $R$-only act that commutes past all later $AO$ gates. The latter gives the late-act result. State that the simultaneous reduced state in Theorem 6.3 is evaluated at a common time or on a compatible circuit cut. Arbitrary output points outside the cone can lie on one another's causal paths. An account sampled early can interact again before another selected output. Then line 54 cannot trace all subsequent operations over the complement. For arbitrary multi-time outcomes, include explicit local measurement records, compare their joint distribution, and require the same spacetime schedule with causal time order. The light-cone proof then works on their joint output. A speed bound, coincident meetings and local control are inputs.
* Theorem 6.4 bounds $\Delta\mathrm{share}\,S(R)=I(R:C\mid A)/2$ and allows equality. In the stated asymptotic redistribution interpretation specify the sender holding $CO'$, receiver holding $A$, inaccessible reference $R$, and rate in **qubits per copy**. The expression $(1-\mathrm{share}(A))S(R)$ on line 79 applies when the final share is one, for example when transferring all outside systems. Table 4's second-copy example has initial share $1/2$, final share $1/2$ and zero gain. It disproves the general identification with remaining deficit. The elementary dimension bound does not establish an exact single-use communication rate.
* The CHSH classical ceiling assumes local responses, setting independence and shared classical randomness. The winning probability formula also assumes uniform question pairs. “Any shared past” includes a shared entangled state unless qualified. Replace the blanket statement about published Bell experiments with the conditional identification problem for a single score and unknown $V$. Fitting an optimum additionally assumes the implemented settings realize the optimum.

### P1.4 · Keep the two postulates and the mathematical predicates distinct

**`00_title:21`, Proposition 7.1 and Postulates 1–2, `07_postulate:7–45,73–86`, `13_scope:9,15–22,35`, `12_continuity:34–41,79`, `c_checks:9–15`.**

The constant felt predicates show that exchange symmetry does not entail feeling. The two equivalence relations show that universal feeling does not determine a flat partition. Part (c) is definitional uniqueness. These arguments do not establish the abstract's full mutual-independence wording. Universal feeling itself entails the stated end symmetry. The flat relation has no axiom relating it to the nested predicate. State the one-way non-entailments, or give a common formal language and models for each claimed independence. Chalmers supplies motivation only.

The C4 flag test is a mathematical definition with a calculable verdict. Identifying it with experiential continuity would be an extra bridge premise. If intended, write that premise explicitly as [Postulate], specify whether it is necessary or sufficient, and include it in §13. Otherwise label the criterion a chosen definition and the evaluations [Calculated]. C1 alone does not even check Postulate 2's strict-superset condition. A successor that satisfies C1–C4 need not be a perspective on that basis alone.

### P1.5 · Strict supersets and one-account additions are inequivalent

**`07_postulate:19–26,85–86`, `09_histories:85–89`, `11_whole:52`, `13_scope:18`, Engine 502–505, Builder 540.** The equation requires **every strict superset**. In the two-window example, $\{0,1,2\}$ scores $1/8$, adding 3 or 4 alone yields zero, and adding both restores $1/8$. A one-account test invents a perspective. In the embedded example, adding either 4 or 5 alone to the inner set yields **zero** at both reported horizons. Both are necessary for $(3,[4],[5])$ to lie inside. The all-supersets rule and the reported two-step hierarchy survive.

### P1.6 · Close the all-horizons proof and state the exact invariance tests

**Theorems 8.2–8.4 and 9.1, `08_coherence:36–49,69–104`, `09_histories:29–56`, `a_streams:28–41,44–71`, Builder 524–534,588–637.**

Appendix A.3 evaluates one stream. Exhibiting connected edges establishes a lower bound. An upper bound needs to exclude heavier alternatives. The missing enumeration is short.

* On the standalone triple, the other key has coordinates $(\beta_j,\alpha_{j+1})$, $M=m-1$, $n=2k$, $L=2k+1$. Its lag pairs are $(0,1/2)$ and $(-1,1)$ for odd $k$. It ties the named key. For a leaf, any excursion must use the hub first, so two excursions cannot have disjoint interiors.
* In the reference, the two within-round keys at 0 use $(\alpha,\beta)$ and $(\beta,\alpha)$. Its wraparound key uses $(\alpha_j,\alpha_{j+1})$ and is zero. Hub 3's internal pair is $(4,5)$. The incoming bridge interrupts a wraparound there, and launching back toward 0 cannot close through distinct interiors. The embedded schedule adds bath keys excluded by the support restriction on $M$. Specify the ordered reciprocal bath pairs as in Engine 618–627. This proves the required upper bounds and applies to the four-account blocks of Appendix B.
* In lockstep the wraparound stream satisfies $y=-x$, so “every … $y=x$” is erroneous. Affine dependence still kills it. For streams of length below five set area to zero by convention or restrict claims involving $C_t$ to $M\ge5$. In A.2 line 37 the next-contact identity holds for indices in account $c$'s own list. It fails for a disjoint event that swaps past a contact with $c$. All uses in the proof are on the own list.
* The companion tests relabelling, swaps, account phases and central phases. Builder 588–637 does not directly apply the post-extraction $U(2)$ frame change of 8.3(c). The telescoping proof works. Correct line 88 or add that test. In 9.1(d) the reference value 1 is the maximum over basis inputs, times and output accounts. It is absent at many prefixes including the end of each completed bridge.

### P1.7 · Correct the ping and lift conventions

**`09_histories:7–11`, `10_obstructions:23–30,36–59`, Engine 375–377,519–533,557–559,680–689,708–717, Builder 760–768.** In fixed order $(a,b)$ a ping is $(XU_sX)X=XU_s=\operatorname{diag}(s,1)$. The negative ping maps $(1,2)$ to $(-1,2)$ and its square is $I$. It never flips both amplitudes. The four-round products are still identity. At 8 and 16 rounds the uniformly reversed triple alone scores zero. Concatenation with its reverse scores $1/16$ and $3/32$ in either order, so the concatenation itself supplies an example whose uniform reversal stays positive. Say which history is reversed.

In the listed basis $(00,01,10,11)$ the middle block of the lifts is $XUX$ for the paper's $(10,01)$ convention. Reorder the basis or the block. The swap singular values survive. The calculation separates two possible full-pair phases and does not classify particle statistics. In the upward fixture the displayed letter `F` with `turned over` requires $XFX=-F$. Document the fourth field or encode the matrix faithfully so a reader following the three-field legend recovers the same amplitudes.

### P1.8 · Correct the continuity logic and its quantifiers

**`01_introduction:24`, `12_continuity:7,31–48,66–75,79–114,124–144`, `b_continuity_proofs:28–52`, Builder 692–727.**

* Reversing composition changes the evolution for noncommuting gates but still preserves disjoint-swap equivalence. The argument against list-tail slicing is valid.
* C2 identifies an isometry onto an encoded subspace of $B_{\rm post}$. A unitary there can decode to designated output coordinates after identifying a copy of the input space. It cannot repopulate the disjoint original accounts. Specify normalized inputs for the table extrema. “End” is a **minimum**, so zero in the sent-off row means some input is lost. “Met” is a maximum, which cannot certify C4.
* The four criteria are not independent. C4 implies C1 by choosing any nonzero input. C3 implies C2 at the final prefix. Table 9 lists seven of twelve ordered pairwise directions. All six histories have C1 true. For a complete result add the three C1-false cases in the ledger below. Counterexamples at $1/12$ disprove universal implications over all thresholds. They do not establish separation at every fixed threshold, particularly $\theta\ge1$.
* Appendix B line 52 incorrectly claims every surviving stream meets the occupied leaf every round. For input on 4, key $(3,[5],[6])$ misses it. For each occupied leaf the **two** keys incident to it cover all vertices, and both are clean after insertion. This proves the intended $\forall\delta\,\forall S\,\exists w$ assertion. The inactive-side example is sound. For the weak case, restrict “every spanning key” to the four heavy keys. For instance $(3,[9],[4])$ has zero weight and misses pure $z$. Each heavy triple sees $x,y,z$ via the hub, the 5 or 8 leaf, and a copy of $y$. The first block restores the small coordinates before parking. Only the **scored** interactions have arbitrarily small norm, since the middle swaps move the large component.
* O2 needs “at least one endpoint outside” to describe Builder 722. Half the indicated pings have the destination inside. O5 is an injectivity statement on formal vectors. The positive multiples represent a single normalized ray and supply no operational capacity guarantee. O6 should specify two distinct nonorthogonal rays. Its majority bound concerns disjoint recipients at the same time.

### P1.9 · State the numerical domain of continuity and independent verification

**Engine 465–483,771–827, Builder 692–720, `tests/test_independent.py:1–7,298–346,379–398,428–461`.** The main C4 basis argument is valid for the submitted histories because no pre-event row mixes input coordinates. The engine explicitly rejects such mixtures. It is not a general complex-input solver. The norm helpers lack that guard. For orthogonal output rows $(3,4)/5$ and $(-4,3)/5$ on accounts 3 and 4, the minimum on $\{3\}$ over basis inputs is $9/25$, while the unit input $(4,-3)/5$ gives zero. Use a minimum eigenvalue of the compressed Gram matrix for a general norm minimum. The analogous maximum needs the top eigenvalue. The bottleneck implementation also refuses nontrivial sets larger than 14.

The independent suite checks the fixture's C4 **string** against an expected string at line 461. It never extracts activity flags there. Its Bell grid compares the formula column to the formula, and large $k$ coverage varies by family. Builder 718–720 hard-codes the implication rows. Replace “every mathematical claim” with a list of tested properties. Add independent flagged probes, including the three degeneracies, and the Bell-pair counterexample.

### P1.10 · Reconcile provenance and the actual checker contract

**`01_introduction:44`, `13_scope:15–22`, `c_checks:3–19`, `README.md:3,21–31,39–57,79,89–94`, `check_paper.py:360–420,485–518,554–563,602–637,655–734`, `paper_map.json:219–220`.**

The map checks normalized source fragments. Its 43 statement entries retain inline mathematics and omit statement prose. Its 71 formula entries count labels or generated names. The map requires 46 keys by presence. Small integers and fractions are often deliberately exempt. Tags are checked mostly as a set across table rows and text. Reference resolution, rendered macros, semantic alignment of a key with a row, and proof validity are outside this contract.

Five separate in-memory edits to the actual expanded source each returned **zero defects** with the supplied map and numbers.

| Edited source | Mutation |
|---|---|
| `paper/preamble.tex:115` | Make `\val` print the negative of its second argument |
| `05_dial:119` | Change the 66-case statement to 65 |
| `11_whole:32` | Replace the perspective [Postulate] tag by [Assumed] |
| `07_postulate:10` | Negate the entire felt-interiority postulate |
| `05_dial:119` | Remove the less-than sign from the keyed agreement bound |

The last edit is especially relevant to the advertised inequality check. The equality path accepts a printed upper limit as a number. Require a relation on every bound leaf. Freeze the critical macro definitions and bind semantic captions, postulate wording and table verdicts if claiming protection for them. Table 3's step-zero value uses the unrelated `aperture.even.points.V_0.signature` key (`05_dial:125`). Table 8 uses literal C4 answers and literal long-window norm cells (`12_continuity:85–93`). Table 9's verdicts are map literals. A literal can match the map without depending on a calculation.

**Provenance findings.** The five labels are defined in `paper/preamble.tex:114–120` and Builder 22,815–826. I found 440 [Calculated] and 140 [Model input / derived bound] numeric leaf objects, 86 [Calculated], three [Postulate] and one [Assumed] text leaves, 18 [Calculated] tables, one input table and one input group. [Estimated] is unused, consistent with the declared absence of estimates. The runner counts tagged numeric occurrences including table cells, **not** distinct results. Its 6,365 count excludes the two untagged `meta.tests` integers printed in Appendix C (Builder 811–812,846 and `reproduce.py:158–171`).

* [Calculated] is appropriate for acceptance of a specified predicate on a history. [Postulate] belongs on the experiential interpretation. Builder 771–777 tags statements about the physical unknowns as calculated. The statement about “what would have to go on” in particular needs a conditional qualifier.
* Tag $1/12$ once as [Model input / derived bound] for the chosen setting. Any claim about its real-world meaning would be [Assumed]. `README.md:49–55` calls the labels non-overlapping while naming the same choice twice.
* Builder 108–139,219,244,344,521–522,748–757 and `make_tables.py:18–28,46–68,115–120` convert table fractions to floats and inherit a table-wide tag. Thus chosen $p,V$ in the uneven grid become [Calculated] even though the corresponding point leaves are inputs. The ladder CSV gives decimals where the source score was rational. Several identifier columns lack tags. Distinguish exact named leaves from rounded numeric exports, and give mixed tables per-column provenance.

### P1.11 · Correct reproducibility, precision and figure claims

**`c_checks:3–6,19`, `README.md:3,24–31,39–45,90`, `reproduce.py:102–122,127–155,226–244,258–292`.**

* A 50-digit arithmetic context differs from verification to 40 places. Builder 192,195,206,229,289,312 uses tolerances including $10^{-24},10^{-14},10^{-15},2\,10^{-14},10^{-22}$. Other direct tests do demand $10^{-40}$. Builder 108–113 rounds values below $10^{-30}$ to zero in JSON. The test log retains more information. The public $10^{-13}$ ceiling is supported for the checked cases. The suite does not test every general formula that way.
* Writing EXPECTED before invoking a comparison callback is weaker than writing it before the underlying calculation. See Builder 80–95,198–206,325–335,705–709. The two generations run in concurrent subprocesses with per-process thread limits. Version mismatch is warned about. The repeated byte match on this machine is evidence of local reproducibility. A specific pseudorandom integer sequence does not guarantee cross-machine identity of all numerical libraries and outputs.
* The manuscript uses four composite PDFs (`05_dial:137–138`, `06_silence:121–122`, `09_histories:94–95`, `12_continuity:118–119`). `companion_code/make_figures.py:103–212` produces six different SVGs. The separate `paper/figures/make_figures.py:1–36,140,222–223,282–283,297–302,349–358` uses NumPy, Matplotlib and LuaLaTeX, defaults to an unsupplied `model/fixtures.json`, hard-codes some labels and sets all six C1 entries to one. The values happen to agree here. The supplied tree lacks the `paper/fonts/` assets required by `paper/recognitionphysics-paper.sty:5–9` and the brand asset required by `00_title:3`. The provided PDF is readable. The advertised one-command run neither builds nor checks it. Provide a portable build or narrow the promise to the numeric fixtures, CSV exports, alternate SVGs and source checks.

### P1.12 · Give standard results their precise credit

**`03_share:44–54,76`, `04_sides:97–110`, `06_silence:76–100`, `07_postulate:86`, `14_related:5–12` and `references.bib:61–135,137–253,275–335`.**

The paper substantially acknowledges standard quantum information theory. Retain the explicit credit to strong subadditivity, the Horodecki criterion, CHSH, Tsirelson, erasure channels, Helstrom discrimination and state redistribution. The share sum is pure-state entropy duality. The disjoint-share inequality is weak monotonicity, equivalent to strong subadditivity via purification. CKW and Koashi–Winter are related monogamy results. Cite them as context. Credit the exact maximization to the correlation-tensor derivation. Cite Gisin and Popescu–Rohrlich for pure-state nonlocality without implying priority for the precise optimum unless separately sourced. The carrier theorem here is a direct entropy bound. Distinguish it from an asymptotic coding theorem.

Single linkage explains the hierarchy of threshold components. Gluing **plus the chosen strict-superset rule** excludes partial overlap. Gluing alone permits overlapping passing subsets. Describe the IIT comparison by version and avoid calling exclusion “ad hoc” while leaving this paper's selection rule postulated. Do not attribute a particular distance, uniqueness claim or clinical claim to all versions collectively. No supplied evidence establishes priority for the particular return-stream recipe. Its exhibited construction and analysis are the defensible contribution.

## P2 · Minor corrections

| Source | Correction |
|---|---|
| `02_setting:8,13–28` | Mark the matrix action as applying to distinct endpoints. Self-exchanges use the identity convention. A generic $U(2)$ block is excitation preserving. A bare fixed $XY$ interaction alone does not generate the entire family. The dial also uses the gate rule. |
| `04_sides:44,48,101` | Typeset $H(\ell(p,V_A))/(2H(p))$ unambiguously. This outside-record share decreases with $V_A$. To make the outside overlap real, rephase the outside vector with the compensating aperture phase. |
| `05_dial:41,64,121–124` | Cite invariance under a unitary on the complement of $R$ for the dial. The last mark exchange acts nontrivially on the transferred branch even when account 0 was initially full. The table declares six columns for five cells. |
| `05_dial:101–103,138`, `06_silence:36,122`, Builder 378–389, `paper/figures/make_figures.py:89–93` | Use $o_0=u\lvert10\rangle-v\lvert01\rangle$ consistently for the unswapped input, and call the eigenvalues “possibly nonzero” at $V=1$. The code inserts a signed quarter-turn, not literal $X$. Both yielded the same six plotted biases in my direct check. Figure 1 uses dashed for the even outside curve, dotted for $9/10$, dash-dot for $99/100$. Match the caption. |
| `07_postulate:45`, `09_histories:59`, `10_obstructions:3`, Builder 4, Engine 651,746–749 | Replace “head-lookup,” “honesty points” and editorial self-assessments with the actual conditions. Remove the stray “page and film” reference and explain unused names such as `two_mirrors(price)` or omit them from the public interface. |
| `08_coherence:36,43–49`, `README.md:8` | A contact interrupts the relevant next-contact interval, not every interval involving a previously visited vertex. Use “uncentered lag cross-products” consistently instead of “lag-covariance.” |
| `06_silence:111–112`, `README.md:65,68–69`, Builder 164–176,453–462 | The nats rival mixes log bases. A consistent base change cancels. The observed minimum omitted-subsystem gap was 0.32976002135856997, so use “approximately 0.3298” or a downward-rounded lower bound. Qualify $k\ge3$ by the proved odd-$k$ domain. |
| `11_whole:55`, `12_continuity:141,146`, `13_scope:34` | Define $K$'s role or drop the unused cosmological inequality. Call $(x,y,z)$ a local input. Separate the open physical problem from extending the numerical definition beyond four-round identities, which it already handles. |
| `paper/main.tex:6–28`, `paper/references.bib:1–335` | The source scan found 125 distinct labels, 95 distinct reference targets, no missing target, no duplicate label, and 34 distinct cited keys matching all 34 entries. No internal broken citation was found. External DOI resolution was outside scope. |

## Verification ledger

I ran the requested command once from the workspace root.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp> --paper paper/main.tex
```

The runner reported **EVERYTHING PASSED (9.3 s)** and exited 0 on Darwin arm64 with Python 3.14.6 and mpmath 1.3.0. I read the generated `REPORT.txt` and `SHA256SUMS`, checked all 20 supplied and 58 generated manifest entries with SHA-256, and examined the fixtures, selected tables and test log.

| Check | Observed result |
|---|---|
| Fixture builds | 163 passed, 0 failed in each of two builds |
| Outputs | `fixtures.json`, `TESTS.txt` and `PAPER_KEYS.txt` byte-identical across both builds and the published copies |
| Tagged numeric occurrences | 6,365 total, comprising 2,613 [Calculated] and 3,752 [Model input / derived bound] |
| Additional suites | 8 independent, 26 paper/README, 23 engine and 11 runner checks. All 68 passed, none skipped |
| Paper | 352 keyed occurrences, 262 distinct keys, 9 tables, 71 formula map entries and 43 statement entries |
| Generated exports | 29 CSV files and 6 SVG files |

**SHA-256 ledger.** The [runner transcript and both manifests](referee_run_ledger.txt) include all 20 supplied and 58 regenerated digests. Below, `run/` is the requested reproduction directory and `out/` is its output subdirectory. The expanded manuscript is the runner's comment-stripped, input-expanded source.

```text
18764dcb224148ba25a7a8ed417dfaf4dbe3e5a645c6d6350277fc769d70f2ab  companion_code/SHA256SUMS
0325e66bc0c36cecf3cbbaf17df1a6965de1922d6def116c7f09efbd515e83a8  run/SHA256SUMS
053fa1e90b79e21c68a70d46fc3f212bcf6cc00e5af0dfa1cc5e973b4cf27ff9  run/REPORT.txt
f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55  paper/main.tex
8cd8e7f6c870fce3ec86579e3af855a8a76fd0db7f9fe96ab623fd143a92770a  run/paper/main.tex
3968d57a7431df02ab23330129b6bca7fd2a62d9b0b63a79628d9dee43dc7e5e  paper/main.pdf
497f3fb109272e11aa66dbd8e112fe4cc81123217ddc4c4ea72eb352f7011626  paper/references.bib
2a31abfb5c17f282578b62797457a9cf5680a49f1de52fc4b61e240456b7ad89  companion_code/paper_map.json
92f99beb0e8ac4a1d607251fd03dd2d9f44448d05c62c9b081a12fc6c792cefb  out/fixtures.json
9425594ce32b9f6f7712f18b7a44735c776367d94325159c5801396c83882e53  out/TESTS.txt
108559828255eb7df5f17877f4216da0987ae3504b9dc05849c36fe7a496dcc7  out/PAPER_KEYS.txt
a1ace32bb883a75d9385f00d43f65a671c9c532eaa3c2d3dd1acc8031e7458e8  referee_checks.py
0f9ed8f443d137988be3e56291aae9a6d74fb015b973af1442e1979cd1b33102  referee_checks.txt
```

**Additional checks run with `python3 -B referee_checks.py > referee_checks.txt`.** The independent parts construct circuits and histories without importing the engine or loading fixtures. The final comparison section deliberately imports submitted routines to test them. Discrepancies are printed as findings, so a successful script exit does not certify the submitted code.

1. I propagated all 256 real amplitudes, unmarked locally, and evaluated four measurement correlations at each of 66 $(V,q)$ settings. The largest absolute discrepancy with Theorem 5.2(d) was $1.3322676295501878\times10^{-15}$. Separately I compared a literal account swap with the builder's signed rotation at steps 5–10. Both gave biases approximately $(0.2442993844810685,0.1727457514062631,0.2444796234031291,0,0,0)$.
2. I scanned windows of four consecutive hub contacts, reconstructed the two excursions by interval scans, computed half-difference lag products with exact fractions, and connected hyperedge supports in descending threshold order. This avoids the engine's successor-pointer extraction and cut-index scan. At $k=1,3,5,7,257,2049$ the reference scores were $1/12,1/8,5/36,7/48,257/1548,683/4100$. All five matched decoys gave zero each time. All lengths, end counts and standalone triple scores matched. I separately compared every nonempty subset of the six eight-account histories at $k=3$ with both submitted scorers.
3. I used the engine to inspect the two bath single additions, both orders of reversal concatenation, the negative ping, and the exact comparison and helper failures above. My checks include five in-memory checker mutations and the reference scan. No manuscript or package file was edited.
4. For the signed-permutation post histories I tracked each of the seven nonempty supports of a three-component input, testing whether every occurrence of a usable key touched that support. A nonzero component can change sign or move but cannot cancel with another. Thus these support checks cover arbitrary complex inputs for these schedules. I tested the weak example by support for $0<\varepsilon<1$, with both copies of the second input present. This is an exact support argument, not a floating-point limit test.

### Continuity results and the complete implication test

These are values at $\theta=1/12$ and 16 rounds for the active blocks. The final three cases are referee controls for the missing C1-false situations. The double parking control uses $P_{\rm park}P_{\rm park}$ with no active triple.

| Case | $\phi$ | New ends in target | C1 | C2 | C3 | C4 |
|---|---:|---:|:---:|:---:|:---:|:---:|
| Witness | $3/16$ | 128 | Yes | Yes | Yes | Yes |
| Dead wire | $3/16$ | 128 | Yes | No | No | No |
| Parked outside | $2/11$ | 134 | Yes | Yes | No | No |
| Parked inside | $12/97$ | 390 | Yes | Yes | Yes | No |
| Fetched back first | $2/11$ | 134 | Yes | Yes | No | Yes |
| Sent off at end | $12/65$ | 129 | Yes | No | No | Yes |
| Swap, empty post-history | 0 | 0 | No | Yes | Yes | No |
| Dead wire, empty post-history | 0 | 0 | No | No | No | No |
| Swap, double parking only | 0 | 6 | No | Yes | No | No |

These nine rows realize every truth assignment consistent with **C4 ⇒ C1** and **C3 ⇒ C2**. This establishes completeness of those implications for the stated general domain, including implications involving combinations of the four predicates.

**Degeneracy checks.** For the prefix of `b_continuity_proofs:46–52`, the input on leaf 5 alone fails before insertion. The weights in order $(4,5),(5,6),(6,4)$ are $(12/143,1/11,1/11)$ before and $(1/11,1/11,2/11)$ after. The stream lengths change from $(29,28,28)$ to $(28,28,27)$. The bottleneck remains $1/11$ and C4 flips to true. The inactive-side cycles give $1/8$ with 128 ends, and the weak case gives $12/97$ with 390 ends. Both pass all four predicates. None demonstrates a positive uniform norm floor or transfer across each cut.

## What survives the audit

* **Finite-dimensional information theory.** Lemma 2.3 (`02_setting:68–76`), Theorems 3.2, 3.3 and 3.5 and Proposition 3.4 (`03_share:22–73`) follow from disjoint commutation, purity, strong subadditivity, conditional entropy concavity and unitary invariance. The stated noisy Bell mixture has eigenvalues $0.55,0.15,0.15,0.15$ and a negative partial-transpose eigenvalue $-0.05$. It refutes the converse. Remark 3.7 correctly separates quantity from basis-specific usefulness.
* **Marks, dial and causality.** The two-eigenvalue computation, orthogonal-record corollaries and correlation-tensor optimum in §4 hold on the stated product-branch family. Theorem 5.1(a,b) follows from the orthogonal flag and cancellation of its binary entropy. Theorem 5.2 survives by common readings. The worked shares are $1,0.699561981653572,0.8033607641140967$, with final CHSH $2.5804093883494232$. The local silence theorem, pre-visit Helstrom bias $q\sqrt{1-V^2}$, common-cut causal argument and dimension inequality survive under the stated repairs. There is no new empirical departure from quantum mechanics established here.
* **Directed histories.** Theorem 7.2 and Corollary 7.3 (`07_postulate:49–83`) hold for a common weighted family even at different thresholds. Any union cut separates the shared vertex from a vertex of at least one member. Strict drop then excludes crossing perspectives. The four-contact bound, trace argument, gauge telescoping, weak-route determinant bound and directed-cut zero in §8 and Appendix A survive. The matched formulas and six passing sets with the reported two nested sets survive for the tested bath histories. The threshold and recipe are choices. Neither uniqueness nor a generic classification of other networks follows.
* **Obstructions and the whole.** Propositions 10.1–10.2 and Theorem 10.3 (`10_obstructions:9–28,36–57,65–78`) retain orientation sensitivity at identical dynamics, the two swap-transfer spectra and the private-endpoint lift proof for unrestricted merging. Theorems 11.1–11.2 (`11_whole:5–28`) are finite cut and concatenation results. Vanishing refers to the future window. Ledger retention means that old list entries remain. The two-window example and the conditional cosmological discussion give no physical mechanism that creates a cut, preserves a mind or makes past entries accessible.
* **Continuity.** Definition 12.1, Proposition 12.2, Theorem 12.3 and Appendix B.1–B.2 (`12_continuity:9–27,44–48`, `b_continuity_proofs:5–24`) give a valid endpoint-based future, disjoint ownership and trace-invariant flags. Theorem 12.4's externally scheduled witness works for every $m=8(r+1)$, including $m=8$. The six rows, the substantive obstruction arguments and the three support degeneracies survive with the qualifications above. Positive score alone makes no claim about retention, and participation need not imply recovery.
* **Empirical boundaries.** I found **no claim of clinical EEG equivalence, demonstrated biological or post-biological implementation, or personal survival**. The strongest safeguards are `00_title:21–23`, `01_introduction:42`, `09_histories:98`, `11_whole:55`, `12_continuity:144–146`, `13_scope:33–40`, `c_checks:19` and `README.md:72–79`. Retain them. “Biological input” and “genuine active continuation” should be replaced by operational language about a prescribed input and a support test. No theorem turns the diagnostic into an empirical assay of consciousness.

**Recommendation.** Re-review after correcting the general dial statement and full-share factorization, repairing both exact comparison paths and the independent anchor check, and aligning the public verification promises with the tested domain. The surviving finite mathematics warrants revision and a new verification run.
