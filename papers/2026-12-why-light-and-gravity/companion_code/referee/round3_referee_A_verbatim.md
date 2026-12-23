# Referee report

**Manuscript** — *Why Light and Gravity Are the Only Long-Range Forces*, 22 December 2026

| Decision | Verdict |
|---|---|
| Theory / Claims Verdict | **MAJOR REVISION** |
| Engineering / Mathematical Utility Verdict | **BUILD ON** |

The signed four-point bounds and the finite algebra census withstand scrutiny. Publication should wait for a repaired soft proof, consistent graded residues, and correction of a numerical example that both verification routes currently certify with the wrong sign. The exact arithmetic and reproducible tests are worth building on. I would withhold reliance on the mixed-sector fixture and on blanket certification claims until retested.

I read the supplied manuscript, all twelve section and appendix files, bibliography, companion documentation, implementation and tests. References such as `04:41` give the unique file prefix in `paper/sections/` and its original line number. A and B denote `app_a_signs.tex` and `app_b_checks.tex`. Code paths are relative to `companion_code/`. The literature audit is internal. The supplied files permit checking attribution, dates, scope and consistency. They do not establish the contents of the cited publications, priority, or current experimental status. I used no external literature.

## P0 — Blocking faults

1. **Theorem 4.1 has three linked proof errors** (`04:9–24,37–59`). Put \(A=\langle a q\rangle\), \(\rho=\rho_a\), \(\omega=A/\rho\). By line 39 and \(2K=n+c_a-c_b\), the monomial on line 41 is
   \[
   (-1)^{K+c_b}\rho^{K-n}A^K
   =(-1)^{K+c_b}\omega^{n-K}A^{2K-n}.
   \]
   The two printed powers of \(A\) are interchanged. For \(n=2,K=1,c_a=c_b=0,A=2,\rho=1\), direct substitution gives \(-2\), while the two printed reductions give \(-1,-4\). At \(K=s\) the corrected expression supplies precisely the required power \(\omega^s\).

   Line 45 allows an error \(O(\epsilon^{-s})\) as large as the leading residue. Lines 49 and 55 need \(O(\epsilon^{1-s})\), available since \(K>s\) is integral and the hard subamplitudes are holomorphic near the generic record, so \(B(\epsilon)=B(0)+O(\epsilon)\). Division by \(z_a\), a nonzero constant times \(\epsilon\) for generic directions, then gives the stated remainder for the amplitude.

   Line 55 differentiates a sum with \(\langle qa\rangle\) where line 22 gives \(\langle qa\rangle^{s-1}\). With the paper's brackets, the correct variation is
   \[
   \delta_x S_q=\frac{s[x,\delta x]}{[q,x]^{s+1}}
      \sum_a g_a\langle qa\rangle^{s-1}[a,x]^{s-1}
   =\frac{s[x,\delta x]}{[q,x]^{s+1}}\sum_a g_a[x,w_a]^m .
   \]
   Line 57 has inconsistent signs. The leading formula, its positive overall sign and reference-independence criterion survive these repairs.

2. **The graded permutation in the \(U\) proof is wrong** (Theorem 3.6, `03:140–146`, A:30–40, `counts_engine.py:797–817`). Moving leg 4 past 2 and 3 gives \((-1)^{c(n+c)}\). The printed \((-1)^{n(n+c)}\) disagrees in 248 of the 504 sampled triples, including \(n=3,c=0,K=2\). Combining the corrected permutation with both internal swaps, D5 and \(\sigma(n-c-2K)\) gives the published final \((-1)^n\nu_{n,c}(-1)^K X_U\). Keep the endpoint table. At \(n=3,K=2\) this yields \(X_S=(-1)^{c(c+1)/2}(D_{\rm down}+D_{\rm up})\), hence \(D_{\rm down}+D_{\rm up}=|\kappa|^2\) under the single universal diagonal hypothesis.

3. **Theorem 5.5(a) gives incompatible vector-exchange residues** (`05:19–25,89–106`, A:65–71). Line 96 gives \((-1)^{cd}\), line 106 leaves a sign unspecified, and A gives \((-1)^{cd+1}\). After stripping \(\alpha^{d-c}\), the common factor multiplying the indicated **soft-normalized** matrix products on both branches is
   \[
   (-1)^{cd+1}\sigma(c)\sigma(d)x^{1-d}.
   \]
   The factors come from external reordering, \(\sigma(2)=-1\), and the two conversions \(g_+=-\sigma(c)g_{\rm soft}\). Unit soft strengths give \(-x\) for \((0,0)\) and \(+1/x\) for \((0,2)\). Equality of the branches survives. To prove the tensor identity, use independent outgoing flavors \(u,v\) with incoming labels \(a,b,u',v'\). A:66 literally takes only the mirrors of \(a,b\). Diagonal entries alone cannot prove adjoint closure. State full D8 for arbitrary fermionic multiplets or supply a derivation of the needed odd swaps under the weaker hypotheses. Split off the common kernel by a unitary change of species basis before applying dual functionals. Then adjoint closure and the mixed commutator give a real Lie subalgebra of \(\mathfrak u(H)\). In the abelian diagonal case, \(\bar q_a q_b=q_a\bar q_b\) fixes relative reality.

4. **The scalar–photon graviton residue is \(-1\)** (discussion after Theorem 6.4, `06:75`, `build_fixtures.py:665–681`, `tests/test_independent.py:1038–1043`). At \((1,0,1,1)\) and universal \(\kappa=1\), the scalar and photon have rescaled couplings \(-1,+1\) respectively by `05:25`. Both vertex ratios are unity, the vertices are \(+1,-1\), and \(\sigma(4)=+1\). Both implementations feed \(+1\) to both rescaled vertices. This changes the relative soft strength. The bare-light result remains zero. Correct `missing_rule.worlds.mixed_scalar_photon_fn_gravity`, derive each vertex independently from the same soft input, test both branches, and regenerate the publication artifacts and checksums.

5. **The Euclidean triangle identity has the wrong sign** (`07:21`, preceding Proposition 7.1). Write \(A,B,C=|k_1^2|,|k_2^2|,|k_3^2|\) respectively. With \(k_3=-k_1-k_2\), \(2k_1\cdot k_2=A+B-C\). Thus
   \[
   \Delta=-y(1-x-y)A-x(1-x-y)B-xyC<0.
   \]
   At \(A=B=C=1,\ x=y=1/3\), the answer is \(-1/3\), versus the printed \(-5/9\). The Lorentzian zero at \((1,1,-2)\) checks out. Simplex area alone supplies no regulated anomaly calculation. The subsequent trace results remain conditional on the stated inputs.

## P1 — Scope, proof detail and attribution

1. **State the scope in the title and summary** (`paper/main.tex:10–24`, `01:4–10,20–33,46–49`, `10:24–32`). The classification concerns nonzero leading helicity-preserving couplings on spinning massless sources, with positive count or its conjugate. It does not select electromagnetism among spin-1 theories. Count 0 on scalars, possible scalar forces on massive bodies, count 3, non-reading interactions and \(\kappa=0\) remain open. A nonzero count-3 **reading** forces count-4 exchange. The all-species partner conclusion uses a single active universal diagonal graviton on that component (`05:187–191`). Equal charges need the additional Ward identity. A two-dimensional spinor kernel alone establishes no supersymmetry algebra.

2. **Make the quantifiers explicit** (`04:9–24,49–59,74–85`, `03:132`, `08:4`). Require the construction for each generic \(\ell_q\), with the unscaled dotted direction off all hard poles. On the \(z=2\) family the proposed nonuniversal tuple gives zero at \((1,3)\) and \((-7,8)\) at \((1,4)\). The physical power \(K-1-n/2\) includes the propagator. State odd-count power counting separately from the even-count theorem. For Theorem 4.2(c), \(m=0\) makes \(b=1\) and repeats the exponent 1 in the balancing matrix. Use the constant row directly. For \(m\ge1\), generic four-column minors give a kernel contained in no coordinate hyperplane. Avoid their finite union. In (d), lower-rank \(L\) is approximated by perturbing its rows in \(\ker\tilde L\) of dimension at least two. Use the four-leg limit only for \(m>0\).

3. **Clarify projection and self-interaction** (`02:36–57,96–101`, `03:132–169`, `05:110,115–160`). D4 projects by dimension convolution on regular subrecords. Equal bracket counts follow here from the balanced four-point sector. A single projection need not satisfy the original unprojected D4 with unchanged lower amplitudes. Changing D8b while keeping the block-exchange identity requires revisiting the sewing convention. In Theorem 5.6 specify the \(++-\) sector and conjugate, or explicitly exclude other cubic contributions by projection or falloff. Explain the scalar species convention at \(h=0\). For general complex tables show both \(t\)-branch products equal by uniqueness of the invariant residue, then swap 3 and 4 on the opposite product to obtain \(U\). Real symmetric examples alone leave this step implicit. Restore \(|g|^2\) or specify unit coupling for \(8080\) on line 110.

4. **Keep PAIR and the shift obstruction local** (`06:8–40,49–58,72–75,79–111`, `02:59–60`). In Theorem 6.2 “couples” means a nonzero diagonal helicity-preserving soft coefficient. PAIR restates this property on a spinning species. No uniqueness of additional axioms follows. Corollary 6.3 uses positive energies, coherent matched singlets and connectivity through nonzero generic momentum transfer. With additive diagonal readings the singlet argument can omit count-3 transitions. Define 6.5 by actual decay. \(N-2-|c|<0\) diagnoses the displayed nonzero amplitudes, whereas zero amplitudes always decay and contacts can change growth. In 6.6, after \(h\equiv0\), relabel each conjugate pair independently to cover both branches. Bare light passes on \(|c|=1\) in opposite orientations, fails on charged scalars, and gives the spurious \(-1\) cut at \(c=2\). A charged scalar needs a distinct mirror. Gravity is constant in its better orientation at \(|c|=2\). Restrict the two-switch diagram to the specified low-count component and the shift imposed on gravity.

5. **Separate physical inputs** (`04:184–222`, `07:8–11,26–40,45–64`, `08:4–11,53`, `09:8–23`). Additional absence assumptions for free fall are sufficient modeling restrictions. The necessity of excluding every partner sector is unproved. Anomaly cancellation concerns chiral matter under the weak generators. With \(T_3=\pm1/2\), \(D_{Y33}=W/2\) and \(2\operatorname{tr}_L(T_3Q^2)=W\). State the rescaling at `07:61`. A charged right-handed neutrino is a weak singlet. Dynamical mixed cancellation requires \(\kappa\ne0\) or an independent background condition. Beta-decay conservation gives \(q_n=q_p+q_e-q_\nu\). Specify the neutrino assumption and the confidence convention behind the first observational bound. The five rows agree with `build_fixtures.py:855–864`.

   At `08:11` the listed prefactors already contain \(1/r\). Apply it once. Distinguish a field integral from a test-particle kick including its charge-to-mass ratio and sign convention, and metric strain \(4GE_0H/r\) from fractional separation response \(2GE_0H/r\).

6. **Narrow literature claims** (`06:75`, `08:53`, `09:39–46`, `10:9–14,27`, `paper/references.bib:1–18,89–115,143–150,296–319,338–399,409–426`). The separation of Weinberg 1964/1965, graded symmetry classification, soft spin-\(3/2\) arguments and four-point tests is useful. Specify the charged-state and stress-tensor matrix-element hypotheses of the current no-go results and the helicity cap for \(\mathcal N\le8\). Supply pinpoint support and convention matching for all-multiplicity QED and Einstein–Maxwell with matter. Give an actual extra-singularity example for the D3 citation. Limit memory nondetection to the cited first transient catalog and 12.5-year pulsar data. The laboratory status needs support. Describe \(|\kappa|^2s\) at fixed angle above the perturbative scale as a formal extrapolation.

7. **Strengthen tests and provenance** (`README.md:28,36–46,65–80`, B:4–6, `counts_engine.py:470–487,763–817`, `build_fixtures.py:63–80,89–140,163–199,716,875–887`, `tests/test_independent.py:501–508,1219–1231,1258–1330`). The relabel test commutes conjugation with the same real sign twice. Forcing the wrong sign for the \(0,1\) swap at \(K=2\) left every `graded_sew_verify()` failure counter zero. Assert the actual transformed coupling and monomial. The count-3 gate checks a coefficient sign. Add nonzero up/down examples. Document that `meeting` returns the stripped gravity expression. Correct “all \(|c|\ge1\)” for light, “used only” for Bose symmetry, and empirical absence claims in generated notes.

   The coverage gate tracks 340 calculated `value` objects, 325 with `exact` and 15 without. I counted 295 calculated components in column-tagged arrays outside that gate. Separate tests do exercise arrays. Removing the last sky row still passed the standalone sky test through `zip`. Enforce grid lengths and compare CSV values, beyond headers and tags. `make_tables.py:105–124,139` omits backscatter count 2 and the mixed witness from the corresponding summaries.

8. **Harden the checker or narrow its advertised guarantees** (`check_paper.py:176–222,648–657,706–841,846–985`, `reproduce.py:116–179`). My in-memory controls rejected a changed cell, table and figure captions, phase sign, display sign, negated `\val`, unknown citation, wrong fraction, malformed fraction and wrong relation. Accepted changes included `10^{-21}` to `10^-21` (TeX superscripts only the minus), deleting `\ii`, reversing `\ang`, `\let\half\pi`, appending a contradictory provenance tag, replacing Bressi by the defined Weinberg key and swapping figure files. Inline proof changes also pass, consistent with the disclosed scope. Require braced exponents, unique required macro definitions, exact tag expansions, and bindings of figure files and citations to their locations. Only 42 keys are mandatory.

   The tag walker skips numeric siblings of a column-tagged table. The fixture comparator accepted changing the zero count-6 miss in the \(180^\circ\) row to \(10^{-10}\) because tolerance scales with the whole row. Check all siblings and use per-component tolerances or exact zeros. These are isolated gate tests. The distributed package itself passed its manifest.

## P2 — Presentation

- Split `05:160` into the two-species proof, census, Killing example and unitary transformation. Define the cyclic \(M\) convention before using it. Distinguish helicity from the cleared function \(h\) and the carrier \(N\) from quantum count.
- Break the overwide displays at `03:38`, `04:23,114` and resize the A:52–62 table. Document the font fallback in `paper/recognitionphysics-paper.sty:6–15`. The rebuild used Latin Modern with small-cap substitutions.
- Change “exact comparisons” in `paper/figures/make_figures.py:54–58,546` to “numerical comparisons” with the \(10^{-9}\) tolerance. Replace “collinear Veronese spinors” in `README.md:79` with “pairwise distinct directions on a common Veronese family.”

## Verification ledger

I ran the requested command unchanged.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp>/ref_counts_r3_A --paper paper/main.tex
```

Exit 0, 5.0 s, Python 3.14.6, Darwin arm64. All 20 package files verified. Two runs each returned 295 passes and zero failures. Three output files were byte-identical across runs and to publication. I recounted 1,284 data components, 764 calculated and 520 model inputs or derived bounds, zero untagged. The run produced 28 CSVs and five SVGs. All 12 independent, 21 engine mutation, 19 manuscript/README mutation and 10 refusal tests passed with no skips. Direct source checking found 395 printed values, 324 distinct keys, ten tables and captions, five figures and captions, 86 formula entries and 29 statement entries. All 55 distinct cited keys resolve to the 55 bibliography entries.

In the run's `tex_run` copy I used `lualatex -interaction=nonstopmode -halt-on-error main.tex`, `bibtex main`, then LuaLaTeX twice. After directing the initially unwritable TeX cache into that copy, LuaHBTeX 1.24.0 and BibTeX 0.99e succeeded with the supplied figure PDFs. No unresolved citations or references remained. Six overfull boxes ranged from 9.18 to 29.06 pt. The rebuilt PDF has 61 pages and 601,475 bytes. The supplied PDF has 58 pages and 563,267 bytes. Separately, `python3 -B figures/make_figures.py ../out/fixtures.json` rebuilt five figures with 256 checks. The PDFs differ in bytes. I establish compilation and numerical checks, without claiming visual identity.

**SHA-256** — `run` denotes `<referee-tmp>/ref_counts_r3_A`.

```text
16458d34207e7860760779cb25fe2880b7e06b5027ead91f58e1591b30fab246  paper/main.tex
3f11b288015d359db5935dc3461b39ce8a5d43fca399b06014b1b9c445d708fe  paper/main.pdf
3c8b8f0f0f36038d9fe5557823bbb653ba5bf8d6d8964df612416555e1bfe69c  paper/references.bib
f37868b6bee3dc21d6b188c59565b63f9f657522cc9077707620c0cde3223657  companion_code/SHA256SUMS
cbd919a5234b0299632bbbd6a7be9336fde2728d4e754f45ee8c3d6108589fd1  run/paper/main.tex (expanded)
e9ec3e769088100d29a3bfbfdd369384a1d094bca4c94f987c55086f26adc8cc  run/out/fixtures.json
904b25cdde2f64c767a5cdc5172ebf10f2dee03db544e439d7fe3c0219a1a44f  run/out/TESTS.txt
01a31b12c328b48ed08f7f613f578218b6e4bb9a3a05c113e6d85d7ce20366c4  run/out/PAPER_KEYS.txt
8975ebeab65c0617ad2a3002dbc4e18ff14e3675f7dec1cf253aea2ba4ce3259  run/SHA256SUMS
71fd198831777c7b0835d316b9f137d58966b0f75aa3ec1c2d190dc9e0ab9744  run/tex_run/main.pdf
```

### Independent checks

I wrote and ran separate inline Python checks using rational brackets, ordered vertices, inversion signs, direct matrix contraction and elimination. The calculations below used no companion amplitude or rank routines. The mutation probes above exercised the actual checker and test functions.

- **Bounds and crossing.** All 3,757 signed \((N,c,K)\) trials with \(N,c=-8,\ldots,8\), \(K=-3,\ldots,9\) gave Lemma 3.2's \(\eta\). The 224 sorted candidates split into 54 non-reading, \(80+31+24+24\) eliminated and \(3+3+5\) surviving. All 504 final \(T,U,S\) triples passed. The \((3,0,1)\leftrightarrow(3,1,0)\) swap has sign \(+1\) on both hands.
- **Fresh sewing.** Seven balanced records per channel and hand gave 84 light and 168 signed gravity checks including the sixth branch. Each of \(888,880,8080\) passed 42 cuts, with 7, 7 and 14 nonzero respectively. The \(\epsilon_{abc}\) table passed 3,402 cuts over all 81 external assignments and one graviton passed 42. The stated witnesses are \(+5/6,+25/36\). At \(x=6\) both branches gave the corrected factors in 50 vector and 162 gravity trials. All 28 signed shift degrees matched by direct affine bracket counting.
- **Algebras.** I enumerated all 19,682 nonzero ternary tables and contracted \(S,T,U\). All 20 survivors obey Jacobi, \(M=M^T,\ M^2=I,\ B^2=4I,\ \det B=-8\). Traces \(-6,+2\) occurred 2 and 18 times, with zero degeneracies. Using \(2U=I+M+i(I-M)\) I checked unitarity and \(U\otimes U\otimes\bar U\) sending each table to \(\det(U)\epsilon\) by small Gaussian-integer contractions. Thus the real census is two compact \(\mathfrak{so}(3)\), eighteen split \(\mathfrak{sl}(2,\mathbb R)\) and zero degenerate, with a single unitary class up to phase. This preserves the distinction between the real brackets and complex coupling tensors.
- **Soft and rank tests.** The corrected monomial passed 2,304 substitutions and the derivative passed 64. Forty balanced Vandermonde examples with \(r=5,\ldots,12,\ m=0,\ldots,4,\ b=\max(2,m+1)\) achieved maximal rank. The \(r=5,6,10\) Veronese examples had respectively 20, 50, 1,002 nonvanishing proper channel subsets counting complements, and \((m=1,2)\) nullities \((2,0),(3,1),(7,5)\). Null-polarization evaluation on a 25-point grid gave massive per-leg nullities \((3,1,0)\) in the interior, \((3,2,2)\) at equal-mass backscatter and \((3,2,1)\) at unequal-mass backscatter.
- **Applications.** Forty-nine charge assignments verified \(W=2(Q_p+Q_e)\) and \(\operatorname{tr}_{\rm chiral}Y^3=v^3-3W/4\). The supplied constants gave \(938.7830747822554\) MeV and a force ratio \(2.26866143\times10^{39}\). Antipodal projections reproduced all 20 sky rows, transversality, tracelessness and the symmetry exceptions. At \((2,1,2)/3\) the squared push norms are \(288/25,9/2\) and shift norms squared are \(72/25,36/5\).

## What survives

The open three-point forms, signed pair and room bounds, and projected polynomial argument survive (`02:65–101`, `03:8–179`). The compact-circle bound avoids joint regularity at the pinch. Positivity and finite descent leave only \((n,K)=(2,1),(3,2),(4,2)\) as possible reading families. The repaired soft argument gives the four-leg nullities \(3,1,0\) for counts \(2,4,\ge6\) even. The open-family result, Gram minimization, and conditional massive universality including backward momentum transfer survive (`04:64–216`).

The mirror sign, isolated light/gravity self-coupling separation, compact-type faithful gauge image under full grading and two-account exchange, finite charge-raising argument, and diagonal single-graviton result survive (`05:29–110`). Two active diagonal gravitons on one connected component would require \(G_1G_2G_2'\), which by Bose exchange violates diagonality. Active universal diagonal gravity gives \(|c|\le4\) on its component. With the stated falloff and specified cubic sector, the \(h=1,2\) alternatives and angular sizes survive. Disconnected strengths, indefinite-metric cancellation, basis mixing, the bounded scalar amplitude and the count-8 sectors illustrate their respective limits (`05:115–173`). None supplies a general higher-point completion.

PAIR survives because the mirror multiplier is \((-1)^{N/2}\). The restricted Liouville argument forces zero coupling when \(|c|\le N-2\) under strict one-sided decay. Imposing it on gravity in a universally linked component with any \(|c|\le2\) forces \(\kappa=0\). The zero amplitude alone establishes that gravity is optional under the demands. With the imported one-family content, the weak trace fixes \(Q_p+Q_e=0\) and the reduced cubic fixes \(Q_\nu=0\), giving \((Q_u,Q_d,Q_e,Q_n)=(2/3,-1/3,-1,0)\). The weak-link counterexample passes only the reduced traces. Equal totals can give different directional marks and identical asymptotic ends give the same leading marks despite different clock times. The audit establishes no dynamical reason for nonzero gravity, exclusion of counts 0 or 3, confinement, exact macroscopic free fall, or observational discovery.
