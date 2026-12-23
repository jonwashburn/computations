# Referee report

**Manuscript** · *Why Light and Gravity Are the Only Long-Range Forces*, 22 December 2026

**Theory / Claims Verdict — MAJOR REVISION**

**Engineering / Mathematical Utility Verdict — DIAGNOSTIC ONLY**

The reproduction passed and reproduced a false classification exactly. All 20 surviving ternary tables have nonsingular Killing forms, including the 12 called degenerate solvable. There is also an unresolved incompatibility between the canonical undoing rule and reordering the same cubic vertex. These affect publishable claims. The four-point bounds, much of the soft analysis and the distinction between universal coupling and nonzero coupling are worth retaining.

This is a closed-package audit. I read the requested sources and tests, inspected the figure and table generators, and checked the supplied PDF text. The cited publications and experimental data are unavailable here. Bibliographic findings below concern attribution and support visible in the package. I cannot certify quotations, priority, DOI metadata, observational status or experimental confidence levels against originals.

Section numbers below identify the corresponding files in `paper/sections/`. A and B denote the appendix files. Line numbers refer to source files before expansion. Code paths are relative to `companion_code/` unless otherwise indicated.

## P0 · Blocking faults

### 1. The real Lie-algebra census is wrong

**§5, Theorem 5.6 proof, lines 99–103, 137.** See also `counts_engine.py` 657–690, `build_fixtures.py` 474–478, `tests/test_independent.py` 463–507 and README 36, 55.

In cyclic row order \(23,31,12\), take

\[
M=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix},
\qquad
B_{ij}=\operatorname{tr}(\mathrm{ad}_i\mathrm{ad}_j)
=\begin{pmatrix}2&0&0\\0&0&2\\0&2&0\end{pmatrix}.
\]

This table passes \(S=T-U\) and Jacobi. The Killing form has diagonal \((2,0,0)\), determinant \(-8\) and eigenvalues \(2,2,-2\). The three brackets already span the algebra, so even its first derived algebra is the whole space. It cannot be solvable.

I enumerated all \(3^9-1=19,682\) tables independently. All 20 survivors satisfy Jacobi, \(\operatorname{rank}M=3\), \(B^2=4I\) and \(\det B=-8\). Two have trace \(-6\) and 18 have trace \(2\). The correct real split is **2 compact \(\mathfrak{so}(3)\), 18 split \(\mathfrak{sl}(2,\mathbb R)\), 0 degenerate solvable**. Both programs classify by diagonal entries alone. Replace both tests, regenerate the fixtures, hashes and manuscript map, and distinguish the real bracket in this census from the compact real form selected in a Hermitian representation in Theorem 5.5.

### 2. The canonical signs do not yet define a consistent crossing prescription

**§2, Definition 2.3, lines 34–44. §3, Lemma 3.2 and Theorem 3.6, lines 35–49, 135–142, 166–171. A 10–40, 58–60, 67–73. §5, Theorems 5.1, 5.6 and count 3, lines 21–29, 38, 122, 164–168.**

* For the ordered vertices in A, I recover the three bracket products and the listed endpoints once the prescribed signs are inserted. The problem arises when identifying different descriptions of one vertex. Write the first-side counts as \((3,0,1)\), so \(K=2,\ c_b=-1\). Interchange the last two slots to describe the same all-incoming triple as \((3,1,0)\), now \(c_b=0\). The bracket monomial changes by \((-1)^K=+1\) on each side. The swap crosses one even and one odd leg, with no odd–odd exchange. Yet A 25 assigns \(-\bar g\) and \(+\bar g\) to the undone coefficients. A fixed orientation with an extra crossing phase might resolve this. The manuscript must define that phase and use it in every sewing and relabeling. D1 supplies only a little-group law. If the two ordered vertices are independent, the relabeling steps need a further hypothesis. Real three-point kinematics has no open noncollinear branch on which to determine the missing rule.
* There is a separate all-boson discrepancy. For \(++-\) at \(h=1\), A 25 gives \((-1)^{1+2}=-1\). The cyclic order \((e,3,4)\) in §5 line 122 adds no reversal. That line uses \(+1\). For \(\ell_1=(1,0),\ell_2=(0,1),\ell_3=\ell_4=(2,3)\) and dotted spinors \((2,0),(3,0),(1,5),(-2,-5)\), the stated normalized \(s\)-residue per unit \(S\) is \(5/6\). Sewing with A 25 gives \(-5/6\). Also \(\langle e1\rangle[4e]=+\langle1e\rangle[e4]\), with both sides \(-15\) in this example. A common rephasing of the normalized four-point function can preserve the homogeneous channel relations and sizes. Specify it.
* Supply a single rule for external permutations, internal odd lines, conjugation and outgoing spinors. For example, moving \(q\) across \(p,n\) in Lemma 3.2 has graded permutation factor \((-1)^{N(N+c)}\) before other sewing phases. Show where it goes. Explain how the continuation in §5 line 29 enters the actual \((\ell,-\tilde\ell)\) convention. Distinguish the raw quantum-first coefficient, the account-first coefficient and the coefficient of \(X^K Y^c\). In the ungraded rewrite the last equals \((-1)^c\) times the quantum-first coefficient. This matters when inserting universal gravity into \(X_S\).

The positive-norm exclusions only need a common nonzero phase within each fixed-count sum. The relative signs needed for the commutator, fermionic mirror interpretation and count-3 norm sum require more. With the stated endpoint convention and D8b the latter algebraically becomes a sum of norms. Its derivation as a consistent physical sewing law remains conditional. The 96 mirror comparisons test a bracket identity, with no graded crossing implementation (`build_fixtures.py` 387–405).

## P1 · Required narrowing and repairs

1. **Fourier projection and branch scope.** §2 Remark 2.7, 86–91, §3 lines 74–123, 127–164, abstract `paper/main.tex` 25. Uniform complex scaling gives a Laurent coefficient of degree \(2d\) off the poles. D4 projects to the sum over \(d_L+d_R-2=d\). A single degree does not generally satisfy D4 with the unprojected lower weights, or with both lower weights projected to that same degree. A pair of \(K=1\) cubics gives a \(d=0\) pole. The balanced four-point argument correctly isolates equal bracket counts. State this restricted result. Use signed first-side bounds and their conjugates, or absolute counts for the positive-helicity classification. Explicitly assume permutation covariance wherever the proof changes the distinguished leg.

2. **Soft hypotheses and quantifiers.** §4 Theorem 4.1, 8–51, README 3–7. I obtain \(g_a(\langle qa\rangle[ax]/[qx])^s/(\langle qa\rangle[qa])\) per hard leg for \(n=2s\ge2\). The \(+n\) factor with dotted reference, \([q,a]\) poles, weight \(t^{+n}\), \(\epsilon^{-(s+1)}\) and physical \(E_q^{-1}\) is correct for diagonal leading couplings. The residue in line 41 is a contribution. A first-side \(K\)-vertex contributes order \(\epsilon^{K-n}\) there. Invoke the global pair bound including D5 or explicitly exclude \(K<s\), sum the \(K=s\) species with their own hard weights, and retain the softer remainder. Local D1–D4 alone do not supply the cited bound. Exclude the complements of the soft two-leg channels from the nonvanishing condition in line 37. State reference independence for **all** generic soft directions. At §3 lines 131–135 with \(z=2,\ell_q=(1,3)\), the tuple \((-4,24,3,0)\) kills \(\sum g_aw_a\) at that direction but fails universal momentum conservation. Differentiating in the reference gives the converse with the correct quantifier. The first two references in §4 line 134 are parallel to hard dotted spinors and work by continuation.

3. **Generic ranks and deflection.** §4 Theorem 4.2, 66–77, Proposition 4.3, 109–134, Proposition 4.4, 185–207. The Veronese rank for the given distinct directions is \(\min(r,2m+1)\). The cited examples are sound. Only \(r=4,\ldots,8\) spinor lists are stored (`build_fixtures.py` 278–310). Finite samples cannot prove the unrestricted generic statement. For \(r\ge5\) choose generic paired projective directions. Bidegree \((m,m)\) evaluations reach maximal rank by a product interpolation grid. Generically every four momentum columns are independent, so their kernel contains a vector with no zero coordinate. Scale the dotted spinors by these coordinates to impose balance while preserving rank. Justify irreducibility in (d), for example by the full-row-rank spinor matrix chart with the other rows in its kernel and lower ranks obtained by closure. Line 131 gives the minimum eigenvalues \(2\sin^2\theta,6\sin^2\theta\) in place of squared misses \(8\sin^2\theta,24\sin^2\theta\). The normalized answers stand. Add the backscatter proof. The two longitudinal directions give two distinct projective momenta for equal masses and four for unequal masses, so the quadratic ranks are 2 and 3. Use consistent raised indices at 199–204.

4. **Gauge reality and gravity.** §5 Theorem 5.5, 70–92, §4 lines 67, 77, 189–212. Continuity on two separate single-pole branches alone cannot equate their residues. Use the common invariant scalar after stripping \(\alpha^{d-c}\) for account counts \(c,d\). In the dimension-zero vector exchange, both \(y\)-residues have the same remaining kinematic factor \(x^{1-d}\). Then the dual-functional argument works for independent matrices on a closed multiplet. Species independence alone does not ensure faithful action. Use a joint representation or quotient the kernel. At line 89 only an outgoing transition from the extremal participating state is excluded. Diagonal graviton uniqueness follows on a component linked by nonzero generic momentum-transferring amplitudes, with the soft rule applied separately to each graviton and Bose relabeling of the two positive legs. Theorem 5.4 alone assumes a restricted intermediate spectrum. Active diagonal gravity then excludes \(|c|\ge5\). Restrict the Boulanger extension to its local positive-metric, at-most-two-derivative deformation setting.

5. **Count-8 test has the wrong scalar slot.** §5 Theorem 5.5(c), line 91, `counts_engine.py` 548–568, `build_fixtures.py` 527–532, `tests/test_independent.py` 535–549, README 35, 76. For \((t_M,t_3,t_4)\) line 567 needs \((0,-8,-8)\). It evaluates \([M3]^8\) instead of \([34]^8\). The chosen spinors hide this. Doubling \(t_M\) and halving \(\ell_M\) multiplies the erroneous factor by 256. The second implementation uses the correct bracket at the same special point. The package evaluates one \(s\)-branch. The displayed \(++--\) examples survive my six-branch tests. For the additional \(+8,0,-8,0\) process I also checked \((\langle12\rangle[23])^8(1/s+1/t)\), \(t=(p_1+p_4)^2\). Limit the claim to specified four-point sectors unless a full completion is supplied.

6. **The missing axiom and D8.** §2 lines 41–44, §3 lines 127–149, §5 lines 164–168, §6 Definition 6.1, Theorem 6.2 and Corollary 6.3, 8–40, 105, §10 lines 24–25, 32. For a specified spinning species with diagonal helicity-preserving leading couplings, the precise extra premise is
   \[
   \mathrm{PAIR}(a)\quad\Longleftrightarrow\quad
   \exists Q\ \text{with}\ g_a(Q)+g_{a'}(Q)\ne0 .
   \]
   Given the mirror law, the only possible sums are \(0\) for count 2 and \(2g_a\) for count 4. This is necessary and sufficient locally. There is no uniqueness theorem for possible additional axioms or dynamical argument for imposing this one. Define the global test on additive diagonal readings and physical singlet states. A multiset of basis labels need not be a coherent singlet. The pair and room bounds alone allow a count-changing count-3 “reading act” in the terminology of §3. The corollary omits D8b. D8a gives the bosonic commutator sign. D8b gives the odd sum of norms only with consistent sewing. For universal \(X^2Y^c\) coupling, the raw phases give \((-1)^c X_S=-|\kappa|^2\) at \(n=3\). This yields the stated necessary partner condition. Equal gauge charges also need the charge Ward identity or covariance of the transition. The pair bound excludes a minimal \((2,3,-3)\) vertex. The four cases at line 105 compare admissible models. One cannot freely switch gravity on in a fixed component containing count 8, or off while retaining a nonzero count-3 reading under the partner argument.

7. **Six branches and shifts.** §6 Theorem 6.4, Definition 6.5 and Theorem 6.6, 44–69, 75–101, 109–116, B 6, 18–21, README 35–41, 52, 56, 74, `build_fixtures.py` 364–381, 547–582, 598–617, `tests/test_independent.py` 591–633. Both pure formulas work with the specified ordered products. Line 66 should read \((-x)F_{\rm light}=+|e|^2\alpha^{2-c}/(x-y)\). The final wrong-branch value \(-1\) at \(c=2\) is correct. Both light \(fn\) residues vanish because the denominator is regular there. The off-chart \(\langle fp\rangle=0\) residue vanishes by \(\langle pf\rangle^N\). The advertised 780 cases are \(30(2\cdot3+4\cdot5)\). Separate tests use one sixth-branch record for six counts and one scalar \(fn\) configuration for the mixed \(1\) versus bare \(0\). Add explicit bare-light checks on both \(fn\) branches for both counts. The 348 randomized soft tests use the positive hand only. Negative-hand samples are separate.

   The shift powers are \(N-2-c,N-2+c\), with minimum \(N-2-|c|\). Gravity at \(|c|=2\) tends to a constant in the better orientation. Require strict decay. The light \(c=2\) exponent is formal outside the bare sector. The Liouville argument works for an orientation with decay on a generic family. Line 96 needs \(h(y,y)\) for the second channel in addition to \(h(0,y)\), then relabeling for the opposite branches. Propagating zero through the component requires the diagonal universality hypotheses.

8. **Anomaly inputs and neutrality.** §7 Proposition 7.1 and Remark 7.2, 6–40, Proposition 7.3, 45–64, 85. D7 stops at tree level. Retain explicit external trace conditions, the weak step, 15 chiral states, vectorlike \(u,d,e\) charges, absence of a matching right-handed neutrino and no additional cancellation sector. Writing \(v=Q_\nu\), one obtains
   \[
   W=3(Q_u+Q_d)+v+Q_e=2(Q_p+Q_e),\qquad
   \operatorname{Tr}_{\rm chiral}(Q^3,Q)=(v^3,v).
   \]
   Thus \(W=0\) gives one-to-one cancellation. The light cubic alone fixes only \(v=0\). Correct line 40. Dividing the dynamical mixed amplitude by \(\kappa^2\) requires active gravity. Background anomaly cancellation can be imposed separately. With a matching right-handed state, \(Q_n=-v\) remains free.

   Write \(Q=T_3+Y\), since \(Q\) does not commute with the charged weak generators. With \(T_3=\pm1/2\) on doublets, \(2\operatorname{Tr}_L(T_3Q^2)=W\) and \(\operatorname{Tr}_{\rm chiral}Y^3=v^3-3W/4\). The \((1,0,0,-1)\) witness works for the reduced light and gravitational tests only. Other components of the full \(D_{abc}\) reinstate the weak constraint. Also, line 21's off-shell assertion fails. At \(x=y=1/3\) and squared invariants \((1,1,-2)\), \(\Delta=0\). Use a Euclidean domain. Anomaly absorption needs a suitably transforming field and counterterm. A dimensionful scalar vertex alone is insufficient.

9. **Physical scope and attribution.** `paper/main.tex` 11–25, §1 lines 4–10, 33–49, §4 lines 24, 176–182, 211–212, §5 lines 83, 162–168, §6 line 69, §8 lines 4–11, 53, §9 lines 4–26, 36–47, §10 lines 9–28, `paper/references.bib` 1–79, 89–114, 125–276, 356–426. Use the subtitle as the main claim. The scalar loophole alone defeats literal exclusivity. Confinement and macroscopic equivalence require outside physics. The sensitivity table appropriately acknowledges changes to multiple premises. Its D8a matrices anticommute as stated, which tests one relation only.

   The bibliography supports the division of subjects in §10 better than the grouped credits in §1. Separate Weinberg's 1964 soft constraints from 1965 infrared analysis, Grisaru–Pendleton's soft spin-\(3/2\) argument from the graded algebra, and Benincasa–Cachazo constructibility from McGady–Rodina pole counting. Give pinpoint support for the \(\mathcal N\le8\) representation result, distinguishing extended supersymmetries from real charge components. Eight helicity steps alone do not count generators. Derive the general \(K\) power locally. Identify where Elvang–Huang supports the exact matter content, crossing and all-multiplicity existence being invoked. Distinguish the historical axial triangle work from sources for the full chiral and mixed trace conditions. Retain the priority disclaimer.

   In §8 specify the retarded prescription and energy unit for “dimensionless” \(H\). Restrict the odd-count conclusion to the leading pole studied. The theory citations at line 53 do not establish current experimental status. Supply dated observational support and source locations for the five §9 inputs, including how the neutrality bound is inferred. The speed row tests a premise and the self-energy rows are indirect, as the text acknowledges.

10. **Provenance and manuscript coverage.** §1 lines 51–52, §4 lines 152, 163, 171, A 52, B 4–10, README 15–37, 62–67, `reproduce.py` 141–164, `check_paper.py` 382–389, 434–474, 563–597, 633–642, 691–790, 798–875, `tests/test_independent.py` 373, 494–500, 822–881. **Zero untagged fixture data components is accurate** with inherited and per-column tags. The count excludes 361 tolerances and two metadata numbers. Some CSVs use row provenance. §4 line 163 contains unkeyed \(180^\circ\) and zeros. Line 171 labels the figure calculated although the tipping parameter is an input (`build_fixtures.py` 443–452). Appendix A's analytical table has its own description. Narrow “every printed number” and “every caption.”

    In my in-memory mutation tests the checker caught a changed keyed fraction, displayed sign, table caption and altered `\val` renderer. It accepted deleting that renderer, changing `\half` to \(1/3\), breaking a citation, reversing the pinch qualification, changing a figure caption and inline proof coefficient, adding untagged \(7/8\), printing \(-0.33\) for \(-1/3\) and even printing `<1` for \(2/3\). Require exact equality for designated exact fractions, validate relation operators and macro presence, and check citations and figure captions. The tag counter accepts an unknown tag and silently skips surplus row cells via `zip`. `tag_of` returns calculated for the first input columns of the curve and sky tables. Validate shape and vocabulary and honor overrides. Visiting 319 leaves includes comparisons against constants such as 348 and reproduces the same Killing error.

11. **Engine boundary failures.** `counts_engine.py` 382–407, 503–529. For counts \((0,3,0)\), `act` gives zero while `takes_in` gives one in my example. Guard odd preserving counts before integer division in both helpers. `shift_degree_exact(4,4,2,1,1,1,reverse=True)` raises `AssertionError` because the eighth difference is legitimately nonzero. The degree is \(+6\). `shift_degree_exact(2,1,-1,1,1,1)` starts regular but hits a pole at \(z=1\). Clear denominators before evaluating and use enough samples to verify the degree bound.

## P2 · Presentation and packaging

1. `paper/main.tex` 2, 9, `paper/recognitionphysics-paper.sty` 6–9, `paper/figures/make_figures.py` 5, 18–24, 499–509. Supply or remove dependencies on the missing build script, mark and fonts. Remove the stale model path and machine-specific TinyTeX preference. The numerical reproduction does not rebuild the manuscript PDFs.
2. §9 lines 25–30 leave the table introduction isolated on PDF page 41. Keep it with the table. §6 lines 105, 109, 129 should use a keyed \(999\) and name the logarithmic axis \(1+z\) as in `paper/figures/make_figures.py` 369–384. Use conventional terms alongside “ledger,” “twin,” “nobody is a stranger” and “rings” (§5 lines 96, 168, §6 line 6, §7 line 2).
3. §5 line 155 and `build_fixtures.py` 490–500. The \(60^\circ,90^\circ\) values come from angular formulas. Reserve “spinor evaluations” for the direct computation. Update “Three worlds” at line 518 for the fourth example in Remark 5.7, lines 142–149. README 76 should call the Veronese directions pairwise distinct.

## Verification ledger

I ran both commands from the workspace root. Both exited 0. I left the audit script beside this report and changed neither source directory.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp>/ref_counts_r2_A --paper paper/main.tex
python3 -B referee_checks.py
```

**Supplied runner.** Python 3.14.6, Darwin arm64, single thread, 20 manifest matches. Two builds each passed 281 tests with zero failures. All three files agreed byte for byte across builds and with the published copies. The tolerance comparison passed too. Output included 28 CSVs and five SVGs. The independent suite passed 12 tests with 319 calculated leaves visited. Engine mutations passed 20, manuscript and README mutations 19, gate refusals 10. Each reported zero failures and zero omitted. Appendix B's eight batches report 156, 60, 348, 96, 240, 780, 200 and 20 cases in order. The run concluded `EVERYTHING PASSED  (3.5 s)`.

**Observed SHA-256 digests** for the distributed files, expanded source and audit script follow.

```text
published/fixtures.json  b6ff9cabb088b85b58d18989849517b3d841b8639dd48cdb8ac768c64de3d52c
published/TESTS.txt      315501e9ef89203bc752ca63601fdd39ddf64e8ab02e4ec6fe5ca40a9ecdd7e1
published/PAPER_KEYS.txt 78e198dfbef72290bb7e1b85896c52668dc5040c9e73bf24b3a0815a1883fdf8
SHA256SUMS               bfedddb3355d8c90345a5b45ec68a817150a283d5c3a07d93ae4189ce7003b4d
paper/main.tex           d239bd089e1cef652926dfd891d3f6fbc872dad0897bdcdbfae6ea8a9ad157e9
expanded, no comments    d1ec1f5e16d30eb0711f47cb964150216adda2d7c7cdae78ecf13fbf254ad9e5
paper/main.pdf           4114350e15d7f06e69924a9ba37bec2cc779520d184308821943d3f2d6de054a
referee_checks.py        a0964f8b1a50d163fba6a5a476977fc349282024869a961adc68181bab1decc5
```

**Independent checks.** I used separate rational algebra for the mathematics. I used the supplied code for direct API probes, manuscript mutations and in-memory table generation. Expected defects are reported by the script even when it exits successfully.

| Check | Observed result |
|---|---|
| Fixture traversal and CSV tags | 1,258 data components, 743 `[Calculated]` and 515 `[Model input / derived bound]`, zero untagged, zero numeric `[Estimated]` or `[Assumed]`. Value objects split 319 and 43. All 834 numeric CSV cells tagged, 639 and 195 respectively. |
| Manuscript | 360 printed occurrences, 300 keys, 10 tables and 10 table captions, 76 formula entries plus 29 statements, 36 required keys. 111 distinct labels, all 95 distinct reference targets resolved, 48 cited keys matching 48 entries. Text scan of 51 PDF pages found no `??` or `[?]`. No visual render or TeX rebuild. |
| Cubics and algebra | 224 candidates through count 8. 54 non-reading, 80 pair exclusions, 31 room exclusions, 24 excluded by exchange count, 24 by descent, 11 left in groups of 3, 3, 5. Full ternary enumeration and Killing forms as in P0. |
| Factorization | 504 ordered endpoint triples, a finite Laurent projection test, 50 normalized two-account residues, 180 six-branch tests across both pure sectors, 90 count-8 tests across three processes, 28 signed shift degrees. Branch tests use five changes of frame and little-group scale per representative. |
| Soft terms and ranks | 30 stored complex rational reference values reproduced, 192 scaling comparisons. Veronese subset determinants numbered 50 and 1,002 with minimum absolute values 4 and 10. Nullities at powers 1–3 were \((3,1,0)\) and \((7,5,3)\). 42 additional balanced ranks through 26 legs. |
| Deflection | 273 Gram comparisons. At cosine \(3/5\), raw squares \(128/25,384/25\) give normalized \(16/25,24/25\). Using 25 null probes per configuration gave interior \((3,1,0)\), equal-mass backscatter \((3,2,2)\), unequal \((3,2,1)\), including one massless body. |
| Charges and memory | 625 rational assignments. Supplied constants give \(938.783074782255400298\) MeV and force ratio approximately \(2.2686614314855568\times10^{39}\). Rechecked 20 sky directions, both symmetry exceptions and the stated view. Squared norms in order \(K_A,H_A,K_B,H_B\) are \(288/25,72/25,9/2,36/5\). Pulse balance and clock \(8\sqrt2\) agree. |

## What survives

* **Kinematics and exclusions.** §2 lines 55–84 and §3 lines 8–123, 153–172 give parity, the open-branch monomials, chart, isolated-pole extension and uniform circle bound. With relabeling and common positive norm up to a fixed phase, the first-side inequalities \(c_i\le2K,\ c_i\le K+2\) follow without joint regularity at the pinch. The projected degree \(K+2-n\), forbidden exchange and finite descent leave only \((2,1),(3,2),(4,2)\) as possible reading families. The high-count exclusion does not require choosing the odd exchange sign.
* **Conditional structure.** The corrected soft argument gives the four-leg dimensions \(3,1,0\) and the separate spinor-system dimension 2. The maximum-modulus separation in §5 lines 40–66 works with its restricted spectrum. With the normalized residues assumed, the fixed-\(s\) Liouville proof at §5 lines 98–139 gives \(h=1,2\), self-sourcing only at 2, and sizes \(5,5/4,25\) at cosine \(3/5\). The disconnected, ghost and rotated-basis examples work at their stated algebraic level, including the distinction between \(729/15625\) and \(81/625\). The fourth scalar example has limit \(7/2\), since the residual term is \(2/[t(t+2)]\). Boundedness permits it.
* **Existence remains open within the demands.** Zero gravity is allowed. The all-zero interactions already witness this, the light component supplies a nontrivial four-point example, and full tree QED is an external input. Universal diagonal coupling, when active, yields the component cutoff. PAIR selects nonzero coupling under its hypotheses. Strict one-sided decay excludes it on a universally linked component containing \(|c|\le2\). Neither the strength nor nature's choice follows. The charge and memory results remain conditional on their imported physics.

I would reconsider after both P0 issues are resolved and the scope and verification claims are corrected. The package is useful for reproducing examples and detecting regressions. Its present green result cannot certify the classification or crossing conventions.
