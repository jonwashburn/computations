<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:13:17.792210+00:00, input_sha256=de3c47fd5c97bc18154d5a86282bf84caa8c564f906c168a2f425549a313a863 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes a substantial collection of conditional mathematical results about explicitly specified quantum models. The light-cone normalization, exchange-sector obstruction, vacancy criterion, two-photon rank criterion, and principal finite-preparation separation arguments withstand independent examination. The strongest result is the preparation-dependent distinction between norm convergence, convergence of position observables, and persistent separation on bounded coherent supports. The most important limitation is that the three investigations do not constitute a derivation of electromagnetic radiation, electron statistics, and continuum motion from one underlying finite dynamical law. The manuscript largely acknowledges this limitation, although several summary statements and descriptions of numerical verification need tightening.

## 2. Claims

I use the theorem numbering in the supplied PDF extraction. The two TeX fragments are treated as consecutive parts of one manuscript.

| ID | Claim | Support | Location and assessment |
|---|---|---|---|
| C1 | The finite generator is Hermitian, conserves total flow, and permits independent variation of direct transfer and radiation strength. | PROVED | Lemma 1 and Proposition 1, §§1.1, 2.4. Finite configuration list, additive abelian flow group, Hermitian single-particle matrices, real light energies, counter-push symmetry, and absorption given by the adjoint of emission. The three-state example establishes independent leading coefficients. |
| C2 | The spinor map pushes Lebesgue volume to \((\pi/4)d^3p/K\), and the stated invariant-measure and calibration conditions determine \(d^3p/(4\pi^2K)\). | PROVED | Theorems 1–2, §§2.1–2.2. Nonnegative Borel test functions, locally finite nonnegative invariant Borel measure, specified damped response, two-ordering prescription, unit Coulomb normalization, and equal-time decay. The last three conditions carry the normalization and removal of the atom. |
| C3 | The ordered response represents electrostatic energy, and the static coupling also determines the strength of transverse radiation. | IDENTIFIED | §§2.2–2.4. Explicit physical identifications. The correspondence with the Coulomb coefficient and the resulting radiation formula support consistency. Independent absolute static and radiation measurements for a calibrated current would test the correspondence. Static measurements alone cannot establish it. |
| C4 | Four transverse probes determine a rank-two isometry, and the periodic oscillator model gives the stated absolute pulse spectrum and averaged power. | PROVED | Theorems 3–4, §§2.3–2.4. Nonzero momentum, complex-linear transverse factorization, norm-squared intensity, four specified probe responses, periodic traveling waves, two polarizations per signed momentum, integrable independent vacuum oscillator drives, \(g=d\), prescribed neutral excursion with \(\Omega>0\), \(\kappa>0\), and \(|V|<c\). The mode-count limit requires bounded windows with negligible boundary. The periodic Coulomb calculation requires distinct positions modulo the lattice and self-energy subtraction. |
| C5 | Relabeling symmetry and the spinor rotation sign leave both exchange sectors available. The specified 24-state example gives the exact coincidence contrast and mixture law. | PROVED | Theorems 5–7, §§3.1–3.3. Injective permutation-closed page list, slot-independent couplings, commuting detectors, and the stated spinor rotation. The contrast requires the explicit six-state spin blocks, mirror symmetry, spin conservation, normalized two-writing inputs, and the stated inclusive detector. Strict contrast requires \(D\ne0\). Operational purity requires the full specified family of projectors and a single swap involution. |
| C6 | The weighted two-shear no-gain condition characterizes alternating arrays, and the unrestricted characterization fails without a vacant mode. | PROVED | Theorem 8, §3.4. Finite \(V,R\), \(n\ge2\), arbitrary complex amplitudes, one vacant mode, every distinct tested pair, both specified shears, and the specified occurrence-dependent normalization. The normalization and vacancy are essential structural assumptions. |
| C7 | The two-fresh-photon coefficient characterizes alternating inputs exactly when the recoil matrix has full column rank. | PROVED | Theorem 9, §3.4. Finite exchange-invariant system, \(n\ge2\), complete input space, nonempty old register, vacant spare mode, initially empty fresh channels with capacity at least two, momentum-compatible emission matrix, emission-path closure, absence of extraneous input emission vertices, momentum noncollision, and uninterrupted evolution. These hypotheses supply the required paths and exclude competing final configurations. The rank-deficient and noncollision counterexamples establish genuine limitations. |
| C8 | A fixed coherent aperture and height detector separate original motion from completed ordered motion uniformly in grid, cutoff, and overall flow. | PROVED | Theorem 10 and Proposition 2(1–2), §§4.2–4.3. The stated torus, \(a=\pi/6\), four specified recoil modes, \(\gamma=1/256\), idle reference, vacuum, positive \(z\)-spin, uniform coherent offer, \(f\in\mathcal E\), specified receiver, \(N\ge1\), \(K\ge0\), and completed stopping times. The blur claim concerns the continuous meter. |
| C9 | The reversible controller gives unit preparation yield and supports a conditional 6300-launch discrimination procedure. | PROVED | Proposition 2(3), §4.3, with the intended calibrated final coordinate reader. Requires \(N\ge64\), deterministic code-dependent translations, passive retained labels, uniform coherent input for the divided-rate convergence argument, completed late stopping times, stated spill and conditional fault bounds. The decision theorem is conditional. The final-reader calibration needs explicit clarification. |
| C10 | Dividing motion and transverse coupling by three produces continuum agreement in the two stated regularity regimes. | PROVED | Lemmas 2–3 and Theorem 11, §4.4. The specified vacuum and spin preparation, \(N,K\to\infty\), common Hilbert-space embeddings, and completed legs. The norm estimate requires \(1\le R\le K+1\). Fixed continuous periodic nonzero envelopes give norm convergence. Vanishing one-cell variation gives convergence for fixed continuous periodic position observables. The high-frequency lemma requires finite auxiliary cutoff, fixed Fourier shift, seam exclusions, and the stated gap bound. |
| C11 | For the calibrated lamp, plain coherent cubes agree exactly in the limit \(M\to\infty\). Bounded supports and certain unread records preserve a separation. | PROVED | Theorem 12 and Proposition 3, §4.4. Plain uniform cubes on sites \(1,\ldots,M\), \(1\le M\le N\), specified lamp tolerance, \(T=\pi/2\), and \(K(N)\to\infty\) for the equivalence. Bounded-support separation is uniform in finite cutoffs. Full-site records require \(M\le\lceil N/128\rceil\). The alternating-bit result has its own timing, spin measurement, \(M\ge180000\), and \(64M\le N\) assumptions. |
| C12 | The companion regenerates the displayed numerical tables and performs the documented consistency checks. | ARGUED | §5, README, runner, engine, checker, fixtures, tests, and receipt. The supplied implementation and stored results provide substantial supporting evidence. The numerical cells agree at the represented display precision on inspection. I could not independently execute the reproduction procedure. Several descriptions of coverage exceed what the scripts actually test. |

The independent oscillator drives, shared coupling, permitted physical preparations, availability of spare modes, passive records, and detector fault limits are **ASSUMED** premises. Most are explicitly admitted. None follows from Lemma 1.

## 3. Problems

### P1 — The final controller reader lacks an explicit calibration hypothesis

**Location:** `main_part2.tex`, Proposition 2(3), PDF pp. 23–24.

The preparation register satisfies

\[
|k_da/128-x_d|\le a/128.
\]

The final detector is introduced as

> “hit if any fresh final coordinate code obeys \(|\tilde k_d|\ge141\)”

and is explicitly distinguished from the retained preparation code.

The proof then uses

> “On any no-hit cell (\(|\tilde k_d|\le140\)), \(|x_d|\le141a/128\)”.

That implication requires a calibration bound on the **fresh final code**. The earlier definition of \(\tilde k_d\) in §4.1 actually denotes the centered lattice index, whose physical scale is \(a/N\).

The distinction matters. A threshold of 141 lattice cells has physical location \(141a/N\), which shrinks with refinement. It would invalidate the stated ordered-support argument.

The intended interpretation is evident from the proof, and the calibrated argument works.

**Fix:** Introduce a separate final code \(k_d^{\rm out}\) satisfying

\[
|k_d^{\rm out}a/128-x_d|\le a/128
\]

at every final site. Require the threshold on that code. State separately that the divided-rate conclusion uses the uniform coherent input and nondecreasing preparation codes.

### P1 — The overview does not consistently distinguish the different convergence conclusions

**Location:** `main_part1.tex`, Table 1 and abstract. `main_part2.tex`, Theorems 11–12 and §5.

Table 1 says

> “continuum agreement iff \(M\to\infty\) on plain cubes with \(K\to\infty\).”

The precise conclusion of Theorem 12 is

> “The divided-rate and ordered lamp probabilities agree in the limit”.

Theorem 11(2) concerns

> “every fixed continuous periodic position observable”.

Full-state norm convergence is established in Theorem 11(1) for fixed continuous envelopes, with an additional approximation argument for positive limiting cube width.

These distinctions are mathematically substantial. For example, near zero scaled momentum the ordered eigenphase satisfies

\[
\alpha_{\rm ord}(q)
=|q|-\frac{q_xq_yq_z}{|q|}+O(|q|^3).
\]

A coherent cube of width \(M\) cells has appreciable Fourier mass at \(|q|\asymp M^{-1}\). The accumulated eigenphase discrepancy can consequently be of order \(N/M^2\), even though the group velocities approach one another.

Thus \(M\to\infty\) does not by itself provide the argument needed for full-state norm convergence.

**Fix:** Name the calibrated lamp in Table 1. Use separate descriptions for vector convergence, continuous-position-observable convergence, and lamp convergence throughout the synthesis.

### P1 — The Dyson argument needs an operator-norm formulation

**Location:** `main_part2.tex`, Lemma 2, PDF p. 26.

The proof states

> “On any page with total photon count \(m\), applying the recoil interaction populates at most \(8\) neighbors”.

This is an accurate description of the bare interaction in its original spin basis. The proof has already passed to the interaction picture. Conjugation by the free divided spin evolution can produce both spin components in a given neighboring occupation block. Counting individual pages in that picture is insufficient justification for the claimed norm estimate.

The desired bound is nevertheless straightforward. Let \(P_{\le m}\) project onto total occupation at most \(m\). Each of the four creation terms has restricted norm at most \(\gamma\sqrt{m+1}\), and each annihilation term has restricted norm at most \(\gamma\sqrt m\). The free evolution preserves these occupation subspaces. Consequently,

\[
\|V_I(t)P_{\le m}\|
\le4\gamma(\sqrt{m+1}+\sqrt m)
\le8\gamma\sqrt{m+1}.
\]

This establishes the stated Dyson estimate directly for arbitrary superpositions and also covers the ordered interaction.

**Fix:** Replace the page-counting inference with this bound. Explain that terms of order \(K_1+1\) may reach the cutoff boundary, although they cannot cross it.

The lemma is sufficient for the vacuum-input applications in this manuscript. Its proof does not establish a unitary propagator on arbitrary initial vectors of the unrestricted Fock space.

### P1 — The weighted-overlap estimate is compressed at a consequential step

**Location:** `main_part2.tex`, Theorem 11 proof, PDF pp. 29–30.

The manuscript says that differentiation gives

> “commutators \([H_{\rm div},W]\) and \([H_d,W]\) plus the generator-difference swing”.

With its definition \(Y_d=(H_{\rm div}-H_d)W\), the exact derivative is

\[
F'(t)=i\langle V(t),
(Y_d+[H_d,W])\Psi_{K'}(t)\rangle.
\]

There is no additional \([H_{\rm div},W]\) term in this decomposition.

The subsequent argument also passes directly from cancellation of the three \(Y_d\) operators to the integrated cycle estimate. Cancellation requires comparing their matrix elements at a common time.

The conclusion survives. Freeze both vectors at the beginning of the cycle and use

\[
\left|\frac{d}{dt}\langle V,Y_e\Psi_{K'}\rangle\right|
\le \|H_{\rm div}Y_e-Y_eH_d\|\le L.
\]

The accumulated swing error over a cycle is at most \(9Lh^2/2\), which is below the manuscript's allowance \(6Lh^2\).

**Fix:** Write the derivative and freezing argument explicitly, including how \(H_{\rm div}(K)\) is extended when working in the larger cutoff space. The quoted constants have ample slack.

### P1 — The scope of the 3D cutoff comparison is overstated

**Location:** `main_part2.tex`, Remark 3 and §5. `README.md`, Part III coverage. `model/engine.py`, `part3_coupled_axial_and_3d_simulation`.

Remark 3 describes the 12 interacting comparisons across three refinements and two stopping offsets, followed by

> “while the \(K_0=0\) versus \(n_{\rm tot}\le2\) occupation-cap norm difference stays \(<10^{-4}\)”.

The engine conducts that particular cutoff comparison only at

```python
evolve_3d_block_vec(12, (24, 18, 14), occs, law, 0)
```

and its counterpart with `occs_ntot2`.

The two spaces are also nonnested. The \(K_0=0\) space permits four simultaneous single-mode occupations. The total-count-two space permits two quanta in one mode and excludes occupations of total count three or four.

The embedded-vector comparison is legitimate, and its stored values are approximately \(1.99\times10^{-6}\) and \(4.24\times10^{-7}\). It does not directly test the nested-cutoff sequence of Lemma 2.

**Fix:** Specify the single momentum block, refinement, and stopping offset for the comparison. Add a nested \(K=0\) versus \(K=1\) test and include the other stated refinements and trailing offsets if claiming that coverage.

### P1 — Reproduction and consistency checking are described too broadly

**Location:** `main_part1.tex`, abstract. `main_part2.tex`, §5. `README.md`, `check_paper.py`, `tests/test_adversarial.py`.

The abstract says

> “All displayed numerical tables and finite-matrix controls are reproduced from scratch”.

The engine computes the numerical tables. Its treatment of several mathematical controls is narrower.

- `_bare_6x6` enters the displayed matrix directly. It does not independently construct it from the page definitions, pair-transfer rules, and emission rules.
- The even and odd blocks are also entered directly. The engine compares selected transition probabilities against them without checking the entire transformed matrix.
- The isolated recurrence examples in Remarks 1–2 receive no direct numerical regression.
- The full interacting, three-dimensional aperture experiment is not simulated. The supplied controls separate the coupled axial case, the free three-dimensional case, and selected interacting momentum blocks. The body of the paper discloses these distinctions correctly.
- The alternating-layer-bit proposition has no dedicated numerical calculation.

The checker also calls its prose checks context-scoped, whereas the operative test is generally

```python
if frag not in tex:
    raise AssertionError(...)
```

This checks occurrence somewhere in the manuscript. It can miss an incorrect occurrence if a correct copy survives elsewhere. The provenance checks enforce minimum token counts, so moving a tag within a section can preserve every check while changing its scientific meaning.

The mutation tests are useful and substantially better than a bare fixture comparison. They do not establish semantic validation of the manuscript.

**Fix:** Describe the package as reproducing Tables 2–9 and checking selected finite examples and textual fragments. Construct at least one interacting Hamiltonian independently from the general page rules. Bind important formula and provenance checks to their specific theorem or equation environments.

### P1 — Provenance categories are inconsistently attached to premises

**Location:** `main_part1.tex`, §1.1, §§2.3–3.3. `main_part2.tex`, §§4.1–4.4. `model/fixtures.json`.

The notation key promises explicit provenance for numerical outputs, model inputs, derived bounds, and assumptions.

Several important choices are identifiable from the prose but lack matching tags at their introduction. Examples include the four normalized probe intensities, the particular 24-page truncation and its unit emission coupling, and several prescribed detector thresholds.

The fixture entry `part3_aperture` groups fixed parameters and theorem constants under

> “[Calculated] numerical quadrature and analytic constants”.

A floating-point evaluation of a theorem constant is distinguishable from the proof of that bound. Similarly, the absolute photon-density examples evaluate an assumed normalization formula.

**Fix:** Separate model parameters, conditional physical identifications, analytical bounds, and numerical evaluations in both manuscript and fixture metadata. Attach tags to the relevant quantities instead of relying on per-section counts.

### P2 — Static phase and self-energy subtraction

**Location:** `main_part1.tex`, Theorem 3(3).

For the opposite unit-charge pair, the self-subtracted mutual term in one opposite-wave pair is

\[
A_m\bigl(|e^{-i\theta}-1|^2-2\bigr)
=-2A_m\cos\theta.
\]

The subsequently displayed phase uses the unsubtracted expression \(A_m|e^{-i\theta}-1|^2\).

The difference is independent of separation. The relative phase comparison between \(\pi\) and \(\pi/2\) remains correct, and the inferred \(d\) is unchanged.

**Fix:** Use the self-subtracted phase or state explicitly that a separation-independent phase has been restored for convenience.

### P2 — The matter-transfer independence sentence is grammatically inaccurate

**Location:** `main_part1.tex`, Proposition 1.

The displayed limits \(1\) and \(b^2\) are followed by

> “independently of \(b\)”.

Only the first limit is independent of \(b\).

**Fix:** State that the transfer coefficient remains one for all real \(b\), while the emission coefficient varies as \(b^2\).

### P2 — Some numerical summaries obscure precision or exposure duration

**Location:** `model/engine.py`, `format_tests_summary`; `model/TESTS.txt`.

The summary places the 21-state noncollision result on a line introduced by \(t=0.002\). The actual 21-state calculation uses \(t=0.02\). The manuscript and fixture correctly specify the latter.

The summary also prints the original-group error bound as `<=0.005908`, although the fixture stores `0.00590823`. Rounding down a displayed upper bound loses the literal guarantee provided by that particular calculation.

The axial divided result is displayed as `0.000000` in the summary and \(10^{-8}\) in Table 7. These are compatible rounding choices.

**Fix:** Label each exposure duration separately and round upper bounds outward, or use approximation symbols.

### P2 — Minor notation and presentation issues

**Locations:** Both TeX fragments, PDF extraction, and `model/engine.py`.

- The proof of Theorem 2 should dispose separately of the identically zero measure before calling the lifted measure a Haar measure.
- Define \(J_\perp(p_m)\) explicitly as the time-transformed transverse current used in the oscillator drive.
- Specify whether the \(1/q^2\) push in Theorem 9 denotes the combined unordered-pair amplitude. That is how the code implements it.
- Figure 2 depicts the photon arrow diagonally even though its specified recoil is along \(+x\).
- The extracted PDF reproduction command contains `^--from-scratch`. The TeX source and README indicate the intended option is `--from-scratch`. I could not determine whether the caret is visible in the rendered PDF.
- Several engine docstrings call floating-point FFT and matrix calculations “Exact”. The manuscript's description of double-precision calculations is more accurate.
- The terms “book”, “page”, “writing”, and “hand” are internal terminology, although they are defined. Standard terminology would reduce the burden of translating the results into ordinary quantum-mechanical language.

I found no confirmed Lean or other proof-assistant references, AI-generation references, unexplained software-project instructions, or broken internal bibliography keys. No list of prohibited brand strings was supplied.

**P0 assessment:** I found no demonstrated fatal error in the principal mathematical conclusions under their intended hypotheses, and no confirmed numerical table discrepancy. The final-reader calibration must be made explicit before interpreting Proposition 2 as an independently implementable specification.

## 4. What is solid

### 4.1 Independent reconstruction of the light-cone normalization

Write

\[
a=\sqrt{x}e^{i\alpha},\qquad
b=\sqrt{y}e^{i\beta}.
\]

Then

\[
d^2a\,d^2b=\frac14\,dx\,dy\,d\alpha\,d\beta.
\]

The manuscript's sign convention gives \(p_3=y-x\) and azimuth \(\phi=\beta-\alpha+\pi\). The common phase contributes \(2\pi\).

With \(\mu=p_3/K\),

\[
x=\frac K2(1-\mu),\qquad
y=\frac K2(1+\mu).
\]

The absolute Jacobian is

\[
\left|
\begin{matrix}
(1-\mu)/2&-K/2\\
(1+\mu)/2&K/2
\end{matrix}
\right|=\frac K2.
\]

Therefore

\[
\frac14(2\pi)\frac K2\,dK\,d\mu\,d\phi
=\frac\pi4\frac{d^3p}{K}.
\]

There is one common-phase integral and no additional factor for opposite momenta.

The invariant-measure proof is also sound. The global section \(S(u)\) has determinant one. Left multiplication induces a translation on the complex fiber, so Haar uniqueness yields proportionality away from the origin. Local finiteness permits only a finite nonnegative atom at the origin.

For the static response, put \(s=\epsilon+it\). Direct angular integration gives

\[
G_\epsilon-a_0
=\frac{C\pi^2}{r}\int_0^\infty e^{-sK}\sin(Kr)\,dK
=\frac{C\pi^2}{r^2+s^2}.
\]

The imaginary part of the reciprocal is negative for \(t>0\). Consequently,

\[
-\Im G_\epsilon
=\frac{2C\pi^2\epsilon t}
{(r^2+\epsilon^2-t^2)^2+4\epsilon^2t^2}.
\]

Integrating gives

\[
2\int_0^\infty-\Im G_\epsilon\,dt
=\frac{2C\pi^2}{r}\arctan(r/\epsilon)
\longrightarrow \frac{C\pi^3}{r}.
\]

Hence \(C=\pi^{-3}\), and the pushforward is \(d^3p/(4\pi^2K)\) after clustering removes the atom.

**Result:** Every sign, Jacobian, and numerical factor in this derivation checks. The factor two remains a physical prescription. The proof correctly distinguishes this prescription from geometric invariance.

The test integral independently evaluates to

\[
4\pi^2
\left(\int_0^\infty x^2e^{-x}\,dx\right)
\left(\int_0^\infty e^{-y}\,dy\right)
=8\pi^2,
\]

consistent with the fixture.

### 4.2 Independent reconstruction of the radiation power

The retarded-time variable satisfies

\[
u=t-\mu z(t)/c,\qquad
B=\frac{du}{dt}=1-\mu\dot z/c>0.
\]

For \(h(u)=Q\dot z/B\),

\[
\frac{dh}{du}
=\frac1B\frac d{dt}\left(\frac{Q\dot z}{B}\right)
=\frac{Q\ddot z}{B^3}.
\]

The cancellation in the numerator follows from \(B+\mu\dot z/c=1\).

The endpoints have zero velocity. Extension by zero introduces no delta function in the first weak derivative. Positive-frequency Parseval therefore gives

\[
\int_0^\infty\omega^2|A|^2\,d\omega
=\pi Q^2\int_0^T\frac{\ddot z^2}{B^5}\,dt.
\]

The power formula now contains the factor

\[
\frac{\kappa}{4\pi^2c^3T}\,\pi Q^2(2\pi)
=\frac{\kappa Q^2}{2c^3T}.
\]

For the remaining angular integral, substitute \(v=(\mu-y)/(1-\mu y)\), with \(y=\dot z/c\). This gives

\[
\int_{-1}^{1}\frac{1-\mu^2}{(1-\mu y)^5}\,d\mu
=\frac1{(1-y^2)^3}\int_{-1}^{1}(1-v^2)(1+vy)\,dv
=\frac4{3(1-y^2)^3}.
\]

Thus

\[
\overline P
=\frac{2\kappa Q^2}{3c^3T}
\int_0^T\frac{\ddot z^2}{(1-\dot z^2/c^2)^3}\,dt.
\]

For the prescribed excursion and \(b=1-\beta^2\), the quarter-cycle integral becomes

\[
\int_0^\infty \frac{1+w^2}{(1+bw^2)^3}\,dw
=\frac{3\pi}{16\sqrt b}+\frac{\pi}{16b^{3/2}}.
\]

Combining all four quadrants yields

\[
\boxed{\overline P=
\frac{\kappa Q^2V^2\Omega^2(4-3\beta^2)}
{12c^3(1-\beta^2)^{3/2}}}.
\]

At \(\beta=0.6\), the dimensionless power is

\[
\frac{2.92}{12(0.64)^{3/2}}
=0.4752604167,
\]

matching Table 2 and its fixture.

The resonant broadside amplitude is \(i\pi QV/\Omega\), giving the stated per-hertz density \(q^2\beta^2/4\).

**Result:** The signs, frequency convention, transverse factor, Parseval factor, angular integral, and laboratory-unit normalization check. This verification is conditional on the prescribed-current oscillator model.

The manuscript credits the Kustaanheimo–Stiefel identity, coherent-state radiation calculations, and standard electrodynamics. I found no basis in the supplied texts for alleging misappropriation of those results.

### 4.3 The exchange calculation and its short-time coefficients

The six-state matrix follows from the given momenta and couplings. Both ordered pair contributions are accounted for. The spin blocks are identical.

Relabeling and reflection imply

\[
V_{21}=V_{30}=V_{20}.
\]

The antisymmetric outgoing combination decouples, while the antisymmetric incoming combination remains coupled to a photon state. This is enough to explain the simultaneous coincidence null and positive leading radiation probability.

I also independently checked the higher-order emission coefficients. Subtracting the incoming diagonal energy from either parity block gives the form

\[
B'=
\begin{pmatrix}
0&b&1\\
b&0&0\\
1&0&\delta
\end{pmatrix},
\]

where \(b=u\) in the even block, \(b=0\) in the odd block, and \(\delta_\pm=1/2\pm3u/4\).

The transition amplitude to the photon state is

\[
-it-\frac{\delta t^2}{2}
+\frac{i(1+b^2+\delta^2)t^3}{6}+O(t^4).
\]

Squaring gives

\[
\frac{P_{\rm emit}}{t^2}
=1-\left(\frac{1+b^2}{3}+\frac{\delta^2}{12}\right)t^2+O(t^4).
\]

The even-minus-odd correction is exactly

\[
-\left(\frac{u^2}{3}+\frac u8\right)t^2.
\]

For \(u=1\), the coefficients are \(51/64\) and \(65/192\), as printed. The nonzero cancellation point \(u=-3/8\) is correct.

The mixture formula \(P_\parallel=2wI\) follows from orthogonality of the two invariant sectors under every swap-commuting history. The operational-purity result depends on having access to the whole stated projector family. Restricting actual available measurements could change that conclusion.

### 4.4 Independent reconstruction of the two-photon criterion

The leading amplitude is

\[
\Pi_2U(t)F=-\frac{t^2}{2}\Pi_2H^2F+O(t^3).
\]

Only two fresh emissions contribute at this order.

For a fixed register and final writing, write \(B=MFM^{\mathsf T}\). The two assignments of distinct modes to the two emitting slots give \(B_{kj}\) and \(B_{jk}\). Each admits two temporal orders.

Consequently, for \(k<j\),

\[
(\Pi_2H^2F)_{kj}=2(B_{kj}+B_{jk})=2A_{kj}.
\]

For a repeated channel, the second creation contributes \(\sqrt2\), giving

\[
(\Pi_2H^2F)_{kk}=2\sqrt2 B_{kk}=\sqrt2 A_{kk}.
\]

Here \(A=M(F+F^{\mathsf T})M^{\mathsf T}\) is symmetric. Therefore

\[
\frac14
\left(4\sum_{k<j}|A_{kj}|^2+
2\sum_k|A_{kk}|^2\right)
=\frac12\|A\|_F^2.
\]

The transpose convention is correct even for complex \(M\). A conjugate transpose in this expression would generally give the wrong amplitude.

As an independent numerical check, the raw asymmetric state in `engine.py` has squared norm \(1.04\). Direct multiplication of the supplied complex matrices gives

\[
A=\frac1{\sqrt{1.04}}
\begin{pmatrix}
0.742+0.742i&-0.396+0.175i\\
-0.396+0.175i&0.476+0.990i
\end{pmatrix}.
\]

Hence

\[
\frac12\|A\|_F^2
=\frac{2.682686}{2.08}
=1.2897528846\ldots,
\]

in agreement with the fixture and manuscript.

A left inverse of \(M\) recovers every symmetrized two-slot slice. A nonzero kernel vector supplies a symmetric tensor power defeating the criterion. The separate rank-one example correctly yields the bright coefficient \(32\).

**Result:** All time-order, ladder, normalization, symmetry, and Frobenius factors check.

The all-time alternating null additionally uses exchange-sector preservation and the momentum-noncollision hypothesis. The 21-state countermodel correctly illustrates why that hypothesis matters.

### 4.5 Vacancy shear selection

The argument has a particularly clean structure.

With a vacant second mode, a \(k\)-fold repetition of the occupied mode receives mean squared weight

\[
\frac12\left(\frac23+\frac43+2^k-2\right)
=2^{k-1}.
\]

For \(k\ge2\) this exceeds one. All such fiber excesses are nonnegative, eliminating cancellation between different fibers or registers.

After repeats have been eliminated, the two-mode, two-slot excess is exactly

\[
\frac23|a+b|^2.
\]

Its vanishing enforces antisymmetry on every transposition. The four-slot product of two alternating tensors is a valid counterexample to omitting the vacancy in the general characterization.

This is a sound characterization of arrays under specially weighted nonunitary maps. It supplies no independent physical reason for imposing that norm constraint.

### 4.6 Uniform original-law separation

The plateau contains at least \(4N^3\) sites out of \(1728N^3\). Thus

\[
P_{\rm pass}\ge\frac1{432}.
\]

The normalized comparison slab contains \(288N^3\) sites. Positivity of the transmission amplitudes gives

\[
\langle v,u\rangle\ge\sqrt{\frac4{288}}
=\frac1{\sqrt{72}}.
\]

The free axial slab translates exactly by \(3a\) into the detector plateau. The four orthogonal one-photon channels give

\[
\|H_{\rm emit}v(t)\|=2\gamma,
\qquad
\|U_{\rm orig}v-w\|\le2\gamma T=\frac{\pi}{256}.
\]

Consequently, even the manuscript's deliberately weakened estimate gives

\[
P_{\rm orig}\ge
\left(\frac1{10}-\frac1{64}\right)^2
=\frac{729}{102400}
>\frac1{144}.
\]

Multiplication by \(1/432\) gives \(1/62208\).

The ordered evolution makes at most \(N\) completed vertical translations. Its maximal final height is \(5a/2\), and the receiver is dark there. No periodic wraparound spoils that argument.

**Result:** The separation is genuinely uniform over the specified grids, page cutoffs, and flow sectors. The distinction between completed and unfinished vertical legs is essential and correctly recognized.

### 4.7 High-frequency propagation and the shrinking-cube criterion

The principal analytical steps in Lemma 3 and Theorem 12 are convincing.

- The stated ordered cycle gives the positive sign on \(\sin q_x\sin q_y\sin q_z\).
- The spectral gap is \(2|\sin\alpha|\).
- The off-diagonal conjugation cancels the first-order interband term with the stated sign.
- Unitarity of the first-order diagonal correction permits accumulation over \(O(h^{-1})\) cycles with an \(O(h/g)\) error.
- The Fourier expectation has the correct conjugation and positive velocity-phase sign.
- Transverse seam exclusions are necessary for the divided generator. The supplied wrapped-momentum example demonstrates a real obstruction.
- The high-frequency tail estimate from one-cell variation follows directly from discrete Parseval.

For bounded supports, the compactness argument is especially strong. A nonzero trigonometric polynomial cannot vanish on the open momentum box. Its integrated squared modulus over that box therefore has a strictly positive minimum on the finite-dimensional unit sphere.

The smooth upper and lower lamp envelopes avoid any unjustified application of weak convergence directly to a discontinuous detector.

For the site-record result, I obtain

\[
\frac1{512\pi^3}\approx6.2991\times10^{-5},
\]

and

\[
\frac1{136^2}-\frac1{150^2}
\approx9.6213\times10^{-6}
>\frac1{105000}.
\]

Those constants agree with the stored margins. The unread-register averaging is justified by orthogonality and passivity.

The alternating-layer argument also survives examination. The ordered sign change at a completed leg is independent of spin probabilities. For the divided motion, the momentum shift creates the stated transverse-versus-longitudinal distinction. The pairing estimate can be made precise using a fixed three-cell momentum translation and excluding its wraparound strip.

These results are valuable mathematical statements about the specified lattice dynamics. They do not identify which evolution is realized experimentally.

### 4.8 Numerical companion

Static inspection confirms substantial agreement between the manuscript and companion.

| Check | Finding |
|---|---|
| Tables 2–3 | Spectrum ratios, power ratios, lattice densities, and three-state values agree with the fixture at displayed precision. |
| Tables 4–5 | The 24-state probabilities, short-time ratios, and mixture values agree. |
| Table 6 | The shear excesses, complex-matrix coefficient, two-photon values, and scientific-notation residuals agree. |
| Table 7 | Aperture, axial, and free three-dimensional values agree with the corresponding stored entries. |
| Table 8 | Controller intervals and decision expressions agree. The final interval uses ordinary floating-point formatting of half-way decimal values. |
| Table 9 | Lamp probabilities and differences agree at fixture display precision. The wider \(M>N\) examples are clearly disclosed. |
| Receipt | The listed engine, checker, runner, adversarial-test, fixture, and test-summary digest strings agree with the corresponding manifest entries. |
| Checker accounting | The implemented increments add to the reported 303 checks. |
| Dependencies | All supplied Python imports belong to the standard library. |

There is no substantive numerical conflict between the TeX and extracted PDF apparent from the supplied texts. Some extraction artifacts affect mathematical typography and column order.

The decision-tree argument is also valid under the stated conditional fault assumptions. It does not require independent identical detector faults. Its exponential bounds follow by conditioning successively on the recorded history.

## 5. Confidence

The probabilities below concern the claims within their stated mathematical or operational scope. They are referee judgments, not statistical estimates from experimental data.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 99.9% | Direct finite-matrix identities and an explicit countermodel. |
| C2 | 99.9% | Independent Jacobian, invariant-measure, antiderivative, and normalization checks. |
| C3 | 50% | Neutral assessment of the physical identification from these sources alone. The manuscript supplies no independent experimental discriminator. |
| C4 | 99.5% | The conditional oscillator calculation and radiation integral check independently. |
| C5 | 99.9% | Exact invariant-subspace arguments and independently reconstructed short-time coefficients. |
| C6 | 99.9% | Exhaustive fiber decomposition with nonnegative excesses and explicit counterexample. |
| C7 | 99.5% | Independent path counting, complex-matrix multiplication, and rank argument agree. |
| C8 | 99.8% | Exact support propagation and ample overlap and coupling margins. |
| C9 | 95% | Correct under the intended final-reader calibration, with the stated conditional assumptions. |
| C10 | 97% | The finite-cutoff, weighted-overlap, and bandwise arguments are sound after the identified clarifications. |
| C11 | 96% | The weak-limit and compactness arguments support the claimed detector-specific equivalence and record effects. |
| C12 | 94% | Strong static consistency and a supplied successful receipt, without independent execution or complete semantic coverage. |

**Confidence in the work as a whole: 93%.**

This is my probability that the principal conditional mathematical conclusions and reported finite numerical results survive careful independent verification after the specified scope and proof clarifications. It excludes the truth of the proposed physical identifications in nature.

## 6. What would change my mind

### Toward stronger acceptance

- An explicit final-reader calibration and a complete statement of the controller's input and register assumptions.
- The short operator-norm and weighted-overlap derivations identified above.
- An independently executed reproduction against the original unsplit manuscript, preferably with full-precision numerical outputs available before fixture rounding.
- An independent page-rule construction of the interacting matrices and nested occupation-cutoff comparisons at multiple genuinely three-dimensional momenta.
- A direct numerical check of the alternating-layer-bit bounds or a separately audited analytical derivation of the momentum-pairing estimate.
- Independent static and dynamic measurements testing the ordered-response normalization and shared-coupling identification.
- A physically specified experiment establishing the proposed preparation coherence, recoil channels, detector calibration, and fault assumptions.

The first five items would strengthen the mathematical and computational assessment. The last two would strengthen the physical interpretation.

### Toward rejection

- An admissible finite aperture or calibrated detector violating the uniform separation bound.
- A full-column-rank, emission-path-closed, momentum-noncolliding example with a nonalternating input having zero leading two-photon coefficient.
- A counterexample to the uniform \(O(h/g)\) propagation estimate satisfying its seam and gap restrictions.
- A normalized bounded-support sequence concentrating away from the asserted positive ordered-lamp contribution despite the finite-dimensional compactness argument.
- A reproducible discrepancy between the actual source-generated numerical values and the printed tables exceeding their declared rounding precision.
- A claim that the bare finite dynamics alone forces \(g=d\), electron antisymmetry, or a unique physical continuum motion law. The supplied countermodels already contradict those stronger interpretations.

## 7. Not checked

- I did not execute Python, regenerate fixtures, run mutation tests, compile TeX, or calculate file digests. Independent execution would require an executable environment and the original source package.
- The manifest supplies two TeX fragments, while the reproduction runner and receipt refer to `main.tex`. Establishing byte identity requires the original file or an unambiguous reconstruction and digest check.
- I did not independently recompute every FFT, matrix exponential, quadrature sample, or stored angular curve. The numerical audit consisted of source inspection, manuscript-to-fixture comparison, and independent analytical and arithmetic calculations.
- I could not verify the exact visual PDF rendering, including overbars, line breaks, command typography, and figure placement. The original PDF would be needed.
- I could not verify DOI resolution, the contents of the cited papers, the exact cited lemma numbers, or originality relative to the broader literature. The supplied bibliography provides reasonable attribution for the recognizable standard results.
- I could not evaluate compliance with an unspecified forbidden-brand list.
- No measurements, apparatus specifications, calibration records, or external empirical evidence were supplied. The physical identifications and achievable experimental performance remain unverified.
