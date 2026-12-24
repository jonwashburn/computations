<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T07:26:38.831789+00:00, input_sha256=2ab751f46c375e5ae88777ef53ee9f64733c293e6607907992ed5350461468a3 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial conditional mathematics concerning light-cone measures, exchange-sector invariance, finite scattering models, antisymmetry tests, and the comparison of three specified motion laws. The principal normalization and interference calculations survive independent reconstruction. The most important problem is that the claimed counterexample establishing the necessity of momentum noncollision violates another explicit hypothesis of the theorem it is supposed to test. There are also a false inequality in the high-frequency proof, an incomplete electrostatic convergence argument, and several smaller discrepancies in the verification claims. The principal mathematical conclusions appear recoverable, but the present manuscript requires correction before publication, and no supplied evidence establishes that the proposed dynamics describe nature.

## 2. Claims

The classifications below distinguish mathematical consequences from physical premises. A PROVED classification applies to the stated scope in the assessment column. Where a proof contains a defective intermediate assertion, I identify whether the conclusion independently follows from other arguments actually supplied.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Finite charged exchange evolution is unitary, conserves total flow, and preserves both exchange signs under slot-independent dynamics. A spinor turn does not select either sign. | PROVED | Lemma 1, Theorem 5 | Requires a finite page list, Hermitian one-body matrices, real light energies, the counter-push identity, and emission paired with its adjoint. Exchange invariance additionally requires an injective permutation-closed list, slot-independent couplings, and commuting detector projections. The spin conclusion assumes the stated spinor representation. These conclusions follow directly. Neither exchange sector is guaranteed to be nonempty on arbitrary restricted lists. |
| 2 | The spinor map pushes planar volume to \((\pi/4)d^3p/K\), and invariant entry measures have only a Lebesgue component and an origin atom. | PROVED | Theorems 1–2 | The pushforward holds for every nonnegative Borel integrand. The classification requires a locally finite, nonnegative Borel measure invariant under the full left \(\mathrm{SL}(2,\mathbb C)\) action. Haar uniqueness supplies the classification, with the zero-measure case immediate. |
| 3 | The calibrated positive-energy response measure is \(d^3p/(4\pi^2K)\), and the electrostatic calibration can be shared with radiation. | IDENTIFIED | §2.2, Theorem 2, Theorem 3(3) | The measure follows mathematically after imposing the two-ordering response prescription, unit Coulomb normalization, and equal-time decay. The prescription and \(g=d\) are explicitly acknowledged physical identifications. Independent static and dynamical response measurements would test them. The finite exchange generator supplies neither identification. |
| 4 | The four transverse probes establish a rank-two isometry, and the specified oscillator model yields the pulse spectrum and averaged Liénard power. Direct transfer alone leaves the emission strength free. | PROVED | Theorems 3–4, Proposition 1 | Requires complex-linear transverse factorization, a squared-norm intensity, the four specified intensities, signed periodic traveling waves with two polarizations, vacuum oscillators with integrable linear drives, \(g=d\), and the prescribed neutral trajectory with \(\Omega>0,\ |V|<c\). Mode counts require bounded windows with negligible boundary. The per-mode and final pulse calculations hold. The auxiliary electrostatic Green-function limit needs additional justification. The three-state countermodel correctly separates the leading coefficients. |
| 5 | The 24-page model exhibits exact coincidence ratios \(0:2:4\), positive leading radiation for both parallel signs, and the two-writing family obeys \(P_\parallel=2wI\). | PROVED | Theorems 6–7 | Requires exactly the specified six momentum-photon configurations, four spin strings, spin-preserving couplings, real \(u\), normalized two-writing inputs and the stated inclusive detector. Strict contrast requires \(D\ne0\). Simultaneous short-time contrast requires \(u\ne0\). The purity characterization requires the full family of commuting, total-preserving projections for a single swap involution. The exclusion consequences additionally impose antisymmetry. |
| 6 | The weighted two-shear norm condition characterizes alternating tensors, and omitting the vacant mode can destroy the characterization. | PROVED | Theorem 8 | Requires \(n\ge2\), finite occupied modes and retained registers, a zero-extended vacant mode, the two particular shears, the specified occurrence-dependent divisor, and the whole-state mean constraint for every pair. The counterexample and the excess \(+1\) check out. This is a structural characterization using a deliberately chosen nonunitary test. |
| 7 | A universal short-time two-photon null characterizes antisymmetry exactly when the emission matrix has full column rank. | PROVED | Theorem 9(1)–(3) | Requires the exchange-invariant finite system, \(n\ge2\), full input space, nonempty old register, vacant spare mode, fresh vacuum, capacity at least two, the stated emission-path closure with the same one-body matrix on both stages, momentum compatibility, accessible-page noncollision, and uninterrupted evolution. Under these hypotheses the Frobenius formula and rank argument hold. The rank-one example establishes all-time silence for its particular symmetric state. |
| 8 | The supplied 10-state example establishes that momentum noncollision cannot be dropped while retaining the other hypotheses. | ARGUED | §3.4 following Remark 2, `model/engine.py` | Invalid as written. The example has the stated leading coefficient, but its page list omits required input and emission-path pages. A straightforward enlargement repairs the argument. |
| 9 | The original and ordered laws are uniformly separated by the specified finite opening and detector. The blur, completed-window, controller and decision bounds follow. | PROVED | Theorem 10, Proposition 2 | Requires the specified periodic chart, \(N\ge1,\ K\ge0\), idle reference, vacuum, positive \(z\)-spin, four unit-frequency recoil modes, \(\gamma=1/256\), no pair interaction, the stated real coherent aperture and readouts, and completed stopping times. The controller additionally needs \(N\ge64\), calibrated nondecreasing codes, passive retained registers and conditional translations. The decision guarantee requires the stated conditional per-launch and fault bounds. The divided-rate controller conclusion is asymptotic and uses Theorem 11. |
| 10 | The divided generator is the cycle average, and the divided and ordered laws agree in norm for fixed continuous preparations and weakly for vanishing one-cell variation. | PROVED | Equation (25), Lemmas 2–3, Theorem 11 | Requires the same chart and couplings, vacuum input, finite comparison caps, \(1\le R\le K+1\) for the quantitative norm bound, and \(N,K\to\infty\) for the stated limits. The norm result uses a fixed nonzero continuous periodic envelope. The weaker result uses \(V_N\to0\), fixed continuous periodic position observables, and completed times in \([a,3a]\). The high-frequency argument requires the explicit seam and gap exclusions. Its needed derivative estimate follows from a separate valid inequality in the manuscript, despite the false subsidiary inequality identified below. |
| 11 | For the calibrated binary lamp, plain coherent cubes agree in the limit exactly when \(M\to\infty\). Bounded cubes and unread records give specified separations. | PROVED | Theorem 12, Proposition 3 | Requires the specified chart, initial spin and vacuum, \(T=\pi/2\), cube sites \(1,\ldots,M\), \(1\le M\le N\), uniform coherent amplitudes and the stated lamp tolerance, with \(K(N)\to\infty\) for the equivalence. Bounded-support separation extends to arbitrary amplitudes and passive registers. Full site records require \(M\le\lceil N/128\rceil\). The separate layer-bit result requires the two-setting spin reader, \(t=T-2h,\ M\ge180000,\ 64M\le N\). These are mathematically distinct experiments. |
| 12 | The companion regenerates the numerical results and checks the manuscript at displayed precision. | ARGUED | Abstract, §5, `README.md`, verification package and receipt | The supplied fixtures substantially agree with the printed tables. The implementation is inspectable and the receipt reports success. Independent execution was unavailable. Several coverage claims exceed the checks actually implemented, and the supplied split manuscript requires assembly. |

The physical premises concerning calibrated filters, supplied apparatus, orthogonal unread records, and detector faults in Claims 6, 7, 9 and 11 are **ASSUMED**. The manuscript generally acknowledges these explicitly. None is established experimentally by the companion.

## 3. Problems

### P0 — The noncollision counterexample violates emission-path closure

**Location.** `main_part2.tex`, §3.4, Theorem 9 and the paragraph following Remark 2. `model/engine.py`, `part2_vacancy_and_rank_one`, variable `nc_basis`. The same claim appears in the extracted PDF and `README.md`.

Theorem 9 requires that the finite list contain

> “the complete input space \(V^n\times R\) together with every intermediate one-fresh-photon page ... and every final two-fresh-photon page”

The subsequent claim is

> “To verify that momentum noncollision (ii) cannot be dropped from Theorem 9, consider a finite 10-state ... system”

For the proposed two-mode, two-electron example, the complete zero-photon input space has four ordered writings. The code includes only

```python
(0, 1, (0, 0)),
(1, 0, (0, 0)),
```

The mandatory repeated inputs `(0,0)` and `(1,1)` are absent. Their associated one-photon intermediate pages and two-photon final pages are also absent.

Calling this system “first-stage emission-path-closed” does not satisfy the theorem's actual hypothesis.

The \(1/4\) result itself is correct. The defect concerns which assertion the example establishes.

**Fix.** Append the two missing zero-photon pages, four missing one-photon pages and two missing repeated-channel final pages. This produces an 18-state extension with the required emission paths. The eight added pages belong to total-flow sectors \(+2\) and \(-2\), so they leave the existing zero-total calculation unchanged. Verify closure explicitly and rerun the example.

### P0 — False inequality in the high-frequency propagation proof

**Location.** `main_part2.tex`, §4.4, Lemma 3, divided-law derivative bounds. `pdf_text_part2.txt`, corresponding proof.

The manuscript states

> “\(\sin |q|\ge\frac{2}{\pi}|q|\) gives \(1/|q|\le4/(\pi g_{\rm div})<2/g_{\rm div}\)”

With \(r=|q|\) and \(g_{\rm div}=2\sin r\) for \(0<r\le\pi/2\), the asserted premise implies

\[
g_{\rm div}\ge\frac{4r}{\pi}
\quad\Longrightarrow\quad
\frac{4}{\pi g_{\rm div}}\le\frac1r.
\]

The displayed inequality has been reversed.

For example, at \(r=0.1\), the manuscript's alleged upper bound is approximately \(6.38\), whereas \(1/r=10\).

The estimate actually needed is correct. The same proof subsequently uses the valid inequality \(r\ge|\sin r|\), which gives directly

\[
g_{\rm div}=2|\sin r|\le2r,
\qquad
\frac1r\le\frac2{g_{\rm div}}.
\]

Consequently the projector and Hessian estimates survive. The supporting argument still contains an explicit mathematical error.

**Fix.** Delete the erroneous parenthesis and use \(|\sin r|\le r\) throughout the noncrossing chart.

### P0 — Incorrect numerical rounding in the seam example

**Location.** `main_part2.tex`, Remark 3 following Lemma 3, and corresponding PDF text.

The manuscript gives

\[
-\frac7{25}\cos(2\pi/15)=-0.255792.
\]

The value is approximately

\[
-0.25579272814,
\]

which rounds to **−0.255793** at six decimal places.

The accompanying discrepancy \(1.169338\) is correctly rounded. This defect affects one printed numerical value and has no substantive effect on the seam counterexample.

**Fix.** Correct the last digit, use approximate-equality notation, and derive this displayed value from the fixture alongside the discrepancy.

### P1 — The periodic electrostatic interaction limit is asserted without a convergence proof

**Location.** `main_part1.tex`, Theorem 3(3).

The theorem asserts that after subtracting self-energies, the finite interaction energy of distinct charges is

\[
\lim_{\epsilon\downarrow0}
\frac12\sum_{m\ne0}
A_me^{-\epsilon K_m^2}
\left(|\rho_m|^2-\sum_aq_a^2\right).
\]

The proof computes the nonconstant Fourier coefficient correctly, then proceeds directly to phase matching. It never establishes existence of the displayed limit. The unregularized three-dimensional coefficient sum is not absolutely convergent.

The omission is repairable. For the periodic heat kernel \(H_s\), one has

\[
G_{\rm per}^{(\epsilon)}(x)
=4\pi\int_\epsilon^\infty
\left(H_s(x)-L_{\rm box}^{-3}\right)\,ds.
\]

For \(x\) distinct from zero modulo the period lattice, the Gaussian image representation gives integrability at small \(s\). The nonzero spectral gap gives integrability at large \(s\). Expanding the charge density then establishes the mutual-energy limit.

The factor \(1/2\) is correct. Its origin would be clearer if derived from the two charge orderings before combining opposite Fourier modes.

**Fix.** Supply this convergence argument or a precise standard reference, define \(\rho_m\) for the general charge configuration, and specify distinctness modulo the period lattice. Explain the zero-mode convention for nonneutral systems.

### P1 — The generic momentum-noncollision assertion needs additional hypotheses

**Location.** `main_part2.tex`, Theorem 9, hypothesis (ii) and its proof.

The manuscript says that noncollision

> “holds for torsion-free \(Q\) whenever \(p_0\) avoids finitely many linear combinations of mode momenta”

and writes

\[
\mathrm{Total}(b)=u(b)+m(b)p_0,
\qquad
m(b)=\#z-n_{\rm fresh}.
\]

This argument requires \(u(b)\) to be independent of the variable spare momentum. That follows when every fresh recoil is of the form \(d_k-p_0\) for a fixed \(d_k\), and the remaining momentum data are fixed independently of \(p_0\).

The stated condition \(M_{kx}=0\) unless \(p_x-p_0=w_k\) only guarantees this for rows having a nonzero entry. It imposes no such restriction on an entirely zero row. Additional accessible vertices involving those channels also need control.

Moreover, in a general torsion-free abelian group the exceptional equations have the form \(mp_0=d\). Torsion-freeness guarantees at most one solution for each nonzero integer \(m\), without guaranteeing that arbitrary divisions exist in the group.

**Fix.** State the fixed-data and channel assumptions needed for this genericity argument. Describe the exceptional set through the finite collection of integer-multiple equations. The theorem with noncollision imposed directly remains valid.

### P1 — The exact cycle expansion is stated on too large a chart

**Location.** `main_part2.tex`, Lemma 3, equation (31).

The manuscript describes the expansion of the

> “exact interacting one-cycle operator of either law”

with uniform smoothness on all of \((-\pi,\pi)^3\).

At finite \(h\), the actual divided operator uses the centered representative of \(B-W(n)\). An interior \(q\) sufficiently close to the \(z\)-face can have an occupied recoil component crossing that face. The resulting scaled momentum changes by \(2\pi\), and the divided spin exponential generally changes by order one.

For instance, take \(B_z=-6N+1\), a retained occupation with \(W_z=2\), and nonzero transverse scaled momentum. The charge momentum wraps even though \(q_z\) itself lies in the open chart.

The lemma's explicit seam exclusion prevents this problem at the points where the approximation is used. The stronger global wording is unnecessary.

**Fix.** Define a smooth *unwrapped* finite-dimensional extension using \(q-hW(n)\), establish the uniform Taylor bounds for that extension, and identify it with the actual operator only where the stipulated seam margins hold.

### P1 — The oscillator construction needs a precise ultraviolet scope

**Location.** `main_part1.tex`, §§2.3–2.4, Theorems 3–4.

The per-mode coherent-state calculation is correct, and the completed pulse gives finite integrated radiation. Independent integrability of each oscillator drive does not by itself establish a simultaneous unitary evolution in the vacuum Fock representation over infinitely many modes.

This matters for the specified point-current pulse. Stop at an intermediate time \(t_0\) with \(\dot z(t_0)\ne0\). Integration by parts in retarded time gives the leading endpoint contribution

\[
A_{t_0}(\omega,\mu)
=
\frac{Q\dot z(t_0)}
 {i\omega[1-\mu\dot z(t_0)/c]}
e^{i\omega(t_0-\mu z(t_0)/c)}
+O(\omega^{-2}).
\]

Away from the axis, the photon-count integral then has a logarithmic high-frequency divergence. At the completed pulse both endpoint velocities vanish, removing that term.

The manuscript explicitly distinguishes the auxiliary model from the finite charged system. That distinction is sound. It should additionally distinguish individual oscillator solutions and final pulse observables from existence of the entire intermediate-time Fock evolution.

**Fix.** State the per-mode and final-time scope, or introduce an ultraviolet cutoff or spatially regularized current and prove the relevant limit.

### P1 — The assertion that one-cell regularity is essential is too broad

**Location.** `main_part2.tex`, Remark 4 following Theorem 11.

The manuscript states

> “The one-cell regularity hypothesis in Theorem 11 is essential”

and supports this with an alternating calibrated screen violating \(V_N\to0\).

Violating a sufficient hypothesis alone establishes no failure of convergence. Theorem 12 supplies an actual failure example for unrestricted localized preparations through its single-site result and continuous lamp envelopes.

Conversely, individual preparations can agree while having nonvanishing variation. Consider a regular narrow momentum distribution modulated to concentrate at

\[
q_*=(\pi/2,0,0).
\]

At this point the two free cycle operators, their spectral projectors and their group velocities coincide. Both gaps are nonzero. Lemma 3 then gives agreement for fixed continuous position observables for such concentrating preparations, while their one-cell variation approaches \(2\).

**Fix.** State that a regularity restriction cannot be omitted from a general guarantee over arbitrary preparations. Avoid suggesting that \(V_N\to0\) is a necessary condition for each individual sequence. Keep the exact necessity statement restricted to the plain-cube family of Theorem 12.

### P1 — The synthesis overstates the necessity of the radiation model

**Location.** `main_part2.tex`, §5, item 1.

The synthesis states

> “Linking electrostatic force to absolute photon counts requires independent oscillator drives and the explicit shared-coupling identification \(g=d\)”

Theorem 3 instead establishes the conditional statement

> “if each signed-mode transverse oscillator ... is driven from vacuum by an independent integrable ... drive ... and shares the static coupling \(g=d\) ... then each signed wave cell carries exact mean photon count”

The conditional calculation establishes sufficiency within the chosen auxiliary model. Proposition 1 establishes underdetermination within the general finite model. Neither establishes that every possible static-to-radiative connection must use independent oscillator drives.

**Fix.** Restrict the necessity language to this derivation and its normalization conventions.

### P1 — Reproduction coverage is overstated

**Location.** `main_part2.tex`, §5; `README.md`; `check_paper.py`; `tests/test_adversarial.py`.

The manuscript says that the checker

> “checks every displayed cell of Tables 2–9”

The checker covers the main numerical data columns extensively. It does not check every displayed cell or all associated numerical semantics.

Specific examples follow.

- Table 6's descriptive columns contain times, mode counts, and tested pairs that are not validated against the fixture. Altering the printed exposure time in such a label can leave the numerical checks intact.
- Table 8's decision-expression column is not checked against the numerical decision bound.
- The Table 2 continuum row's infinity label is not checked.
- Most section-wide formula checks use unrestricted substring existence. An unchanged copy elsewhere or a matching comment can satisfy such a check.
- The alleged 19 fixture-derived prose checks include a hard-coded string for \(\gamma^2=1/65536\) and \(4\gamma^2=1/16384\).
- Provenance checking counts macros globally. It cannot detect moving an assumption tag from the relevant physical premise to an unrelated sentence while preserving the count.
- The mutation suite uses nonzero exit status as evidence for some expected refusals, without checking the actual failure reason.

I independently counted the checker increments and obtained the reported 282 checks. That figure is consistent with the source. It measures the implemented comparisons, without establishing complete semantic coverage.

**Fix.** Narrow the coverage statement or validate the missing labels, parameters and expressions in their actual environments. Add mutations covering these omissions and verify expected error messages for refusal tests.

### P1 — The supplied reproduction layout is incomplete as an executable package

**Location.** `MANIFEST.txt`, `reproduce.py`, `README.md`, `REPRODUCE_RECEIPT.json`.

The runner requires `main.tex`. The supplied manifest lists `main_part1.tex` and `main_part2.tex`, with the split occurring inside Theorem 8.

The two parts appear textually joinable. A literal execution against the supplied file layout would nevertheless encounter a missing required file.

The receipt's fixture and test-summary hashes agree textually with the manifest. The receipt does not bind the manuscript or engine source hashes to that reported run.

**Fix.** Supply the canonical assembled manuscript or an explicit assembly instruction and expected digest. Record source hashes and the exact reference interpreter environment in the reproduction receipt.

This finding applies to the supplied room. I cannot establish whether the upstream distribution has the same packaging issue.

### P1 — Important continuum mechanisms have little direct numerical coverage

**Location.** `model/engine.py`, Part III; Tables 7–9; `README.md`.

The numerical experiments include a coupled axial model at \(K=0\) and \(N=2,4\), and fully three-dimensional free evolutions at very small grids. They do not directly exercise the central interacting high-frequency mechanism with nonzero transverse momentum and multiple occupation caps.

The sampled Floquet gradient verifies a free dispersion calculation. The seam regression also uses free spin evolution. The drift examples evaluate a formula for the non-loss terms.

These are legitimate controls, and the manuscript generally describes their finite scope accurately. The coverage remains weak for the mathematically most substantial new argument.

**Fix.** Add fixed-block interacting comparisons of equation (30) away from crossings and seams, varying \(h\), the gap, \(\ell\), the trailing-leg count and the occupation cap. Also test the cutoff-tail comparison and include actual finite differences between the two laws against the claimed scaling.

### P2 — The emission-series cancellation statement needs qualification

**Location.** `main_part1.tex`, Theorem 6 proof.

After displaying

\[
P_{\rm emit,+}/t^2-P_{\rm emit,-}/t^2
=-(u^2/3+u/8)t^2+O(t^4),
\]

the text says this “vanishes at \(u=-3/8\)”.

The displayed quadratic coefficient vanishes there. The full difference need not vanish. Direct expansion gives a nonzero next coefficient at that coupling.

**Fix.** Write “the coefficient of \(t^2\) vanishes at \(u=-3/8\)” and separate that observation from the \(u=1\) example.

### P2 — Controller calibration ranges and readout registers need clearer labeling

**Location.** `main_part2.tex`, Proposition 2 and Table 8; `model/engine.py`, `part3_controller_tree_and_margins`.

The numerical calibrated ranges are accumulated using `sh_cal`, the floor translation. The additional permitted translations `sh_tol` are checked for containment and invertibility but do not contribute to the reported extrema.

At \(N=128\), the full allowed shift tolerance can attain the wider endpoints \(1/128\) and \(7/128\). The displayed calibrated floor-translation range is narrower.

The proof also reuses \(k_d\) for the retained preparation code and the final coordinate reading. These must be operationally distinct for the proposed detector to work.

**Fix.** Label the reported range as the calibrated-code range with floor translation and identify the final reader as a fresh coordinate encoding.

### P2 — Provenance and terminology require minor cleanup

**Location.** Both manuscript parts, `model/engine.py`, `model/TESTS.txt`.

- The \(\beta=0\) normalized power ratios in Table 2 should be identified as continuous extensions, since their literal physical denominators vanish.
- Table 4's assertion that both signs radiate across the sampled grid should exclude the included \(t=0\) sample.
- `model/TESTS.txt` calls the displayed short-time values “unrounded”. The underlying assertions use unrounded values, but the summary reads rounded fixture entries.
- The comparison of several physical and numerical inputs under a single `[Calculated]` caption obscures which constants were supplied. The model inputs and derived bounds could be distinguished locally more consistently.
- “Book”, “pages”, “hands”, and “writings” are internal vocabulary. They are defined, so they cause no mathematical ambiguity, although standard terms would improve portability.
- The abstract repeats “emission-path-closed” in the same sentence.

I found no Lean or proof-assistant references, AI-generation leakage, or unresolved internal citation keys in the supplied manuscript. The author, institute, house-style identifiers and repository references are explicit. No list of forbidden brand strings was supplied.

## 4. What is solid

### 4.1 Independent reconstruction of the light-cone normalization

Write

\[
a=\sqrt{x}\,e^{i\alpha},\qquad
b=\sqrt{y}\,e^{i\beta}.
\]

The planar measures give

\[
d^2a\,d^2b=\frac14\,dx\,dy\,d\alpha\,d\beta.
\]

The manuscript's sign convention gives

\[
K=x+y,\qquad p_3=y-x,\qquad
\phi=\beta-\alpha+\pi.
\]

Integration over the common phase contributes \(2\pi\). Setting \(\mu=p_3/K\) gives

\[
x=\frac K2(1-\mu),\qquad
y=\frac K2(1+\mu).
\]

The absolute Jacobian is \(K/2\). Hence

\[
\frac14(2\pi)\frac K2\,dK\,d\mu\,d\phi
=\frac{\pi}{4}\frac{d^3p}{K}.
\]

The omitted axes are null sets. The common phase is counted once. The partner column does not create another multiplicity.

For the numerical test integrand,

\[
\begin{aligned}
\frac{\pi}{4}
\int_0^\infty K^3e^{-K}\,dK
\int_{S^2}(1+\mu^2)\,d\Omega
&=\frac{\pi}{4}\cdot6\cdot\frac{16\pi}{3}\\
&=8\pi^2.
\end{aligned}
\]

This agrees with the formula and fixture.

The invariant-measure lifting argument is also sound. The determinant of the stated completion \(S(u)\) is one. The fiber coordinate transforms by translation, and the lifted measure is left invariant. Haar uniqueness classifies the nonzero-orbit measure up to scale.

For the static response, independent angular integration gives

\[
G_\epsilon-a_0
=\frac{C\pi^2}{r}
\int_0^\infty e^{-(\epsilon+it)K}\sin(Kr)\,dK
=\frac{C\pi^2}{r^2+(\epsilon+it)^2}.
\]

The imaginary-part sign is positive after applying the specified minus sign,

\[
-\Im(G_\epsilon)
=\frac{2C\pi^2\epsilon t}
{(r^2+\epsilon^2-t^2)^2+4\epsilon^2t^2}.
\]

The proposed arctangent primitive differentiates to this expression divided by \(C\pi^2\). Thus

\[
2\int_0^\infty-\Im(G_\epsilon)\,dt
=\frac{2C\pi^2}{r}\arctan(r/\epsilon)
\longrightarrow\frac{C\pi^3}{r}.
\]

Consequently \(C=\pi^{-3}\), and the pushforward coefficient becomes \(1/(4\pi^2)\). The constant atom disappears from the imaginary part and is independently excluded by equal-time decay.

**Finding.** Every sign, Jacobian and factor in this reconstruction holds. The physical factor of two is supplied by the response identification.

### 4.2 Independent reconstruction of the transverse response and pulse power

Let \(v_i=Le_i\) and \(c_{12}=\langle v_1,v_2\rangle\). With the manuscript's antilinear first argument,

\[
\|v_1+v_2\|^2=2+2\Re c_{12},
\]

\[
\|v_1+iv_2\|^2=2-2\Im c_{12}.
\]

Both normalized probe intensities equal two, forcing \(c_{12}=0\). Together with the unit individual intensities this establishes \(L^\dagger L=I\).

This fixes the dimension of the responding subspace. It imposes no restriction on additional unexcited output degrees of freedom.

The Gaussian-layer coefficient calculation gives

\[
\frac{2\pi}{L^3}\int_0^\infty
s^{-3}e^{-K^2/(4s^2)}\,ds
=\frac{4\pi}{L^3K^2}.
\]

With \(g=4\pi/L^3\),

\[
\frac{g}{2K}=\frac{\Delta^3}{4\pi^2K}.
\]

The polarization sum is already incorporated.

For the pulse, the natural-unit current amplitude converts through

\[
|J_\perp|^2
=\frac{\kappa}{\hbar c^3}(1-\mu^2)|A|^2.
\]

Using \(d^3p=\omega^2d\omega\,d\Omega\) gives equation (14). At broadside resonance,

\[
A(\Omega,0)
=\frac{QV}{\Omega}\int_0^{2\pi}\sin x\,e^{ix}\,dx
=\frac{i\pi QV}{\Omega}.
\]

Substitution gives

\[
D_*=\frac{\kappa Q^2V^2}{8\pi\hbar c^3}.
\]

Conversion from angular frequency to hertz multiplies by \(2\pi\), yielding \(q^2\beta^2/4\). Both quoted examples, \(0.09\) and \(0.18\), follow.

For the integrated power, put \(B=1-\mu\dot z/c\). Since \(du=B\,dt\),

\[
\frac{d}{du}\left(\frac{Q\dot z}{B}\right)
=\frac{Q\ddot z}{B^3}.
\]

The completed-pulse endpoint conditions permit zero extension in the relevant first-order Sobolev space. The derivative is interpreted almost everywhere. Half-line Parseval therefore gives

\[
\int_0^\infty\omega^2|A|^2\,d\omega
=\pi Q^2\int_0^T\frac{\ddot z^2}{B^5}\,dt.
\]

The angular integral can be checked by expanding \((1-\mu y)^{-5}\). The coefficient of \(y^{2j}\) is

\[
\binom{2j+4}{4}
\frac{4}{(2j+1)(2j+3)}
=\frac23(j+1)(j+2).
\]

Summing gives \(4/[3(1-y^2)^3]\). Including the azimuthal integral and spectral prefactor gives

\[
\overline P=
\frac{2\kappa Q^2}{3c^3T}
\int_0^T
\frac{\ddot z^2}{(1-\dot z^2/c^2)^3}\,dt.
\]

Writing \(b=1-\beta^2\), the quarter-period integral becomes

\[
\int_0^\infty\frac{1+w^2}{(1+bw^2)^3}\,dw
=\frac{3\pi}{16\sqrt b}
+\frac{\pi}{16b^{3/2}}.
\]

The four quadrants and time average yield

\[
\boxed{
\overline P=
\frac{\kappa(QV\Omega)^2(4-3\beta^2)}
{12c^3(1-\beta^2)^{3/2}}
}.
\]

At \(\beta=0.6\), the dimensionless factor is \(0.4752604167\), matching the fixture.

**Finding.** The spectrum, broadside normalization, polarization count and completed-pulse power are correct under the specified auxiliary model.

### 4.3 Independent reconstruction of the exchange contrast and emission corrections

The ordered pair contributions each carry half of the intended transfer. The six-state matrix therefore correctly contains \(u/4,\ u/2,\ u\) for squared transfers \(4,2,1\).

Transforming the three swap-related pairs into symmetric and antisymmetric combinations gives the two printed blocks. In the odd block the outgoing coincidence state decouples exactly.

The commuting swap and mirror give

\[
V_{21}=V_{30}=V_{20}.
\]

Thus the two parallel-spin detector writings yield

\[
P_\parallel=2\left|\frac{D+zX}{\sqrt2}\right|^2
=(1+z)^2|D|^2.
\]

For opposite spins, the final spin strings are orthogonal and the cross term vanishes, giving \(2|D|^2\).

I also recomputed the short-time emission coefficients. Remove the initial scalar energy from each block and write the remaining matrix as

\[
H'=
\begin{pmatrix}
0&g&1\\
g&0&0\\
1&0&\delta
\end{pmatrix},
\]

with \((g,\delta)=(u,1/2+3u/4)\) in the even case and \((0,1/2-3u/4)\) in the odd case.

For the radiating transition,

\[
H'_{20}=1,\qquad
(H'^2)_{20}=\delta,\qquad
(H'^3)_{20}=1+g^2+\delta^2.
\]

Hence

\[
A_{20}
=-it-\frac{\delta t^2}{2}
+\frac{i(1+g^2+\delta^2)t^3}{6}
+O(t^4)
\]

and

\[
\frac{|A_{20}|^2}{t^2}
=1-\left(\frac{1+g^2}{3}
+\frac{\delta^2}{12}\right)t^2+O(t^4).
\]

At \(u=1\) the coefficients are \(51/64\) and \(65/192\), as printed. Their difference is \(u^2/3+u/8\) with the manuscript's negative sign.

The fixture's four short-time ratios agree with these expansions.

**Finding.** The exact contrast and leading radiation are sound. The mixture identity follows from sector orthogonality and the specified coincidence projection. A general intervening measurement history preserves cross-sector orthogonality, while its conditional coincidence probabilities require separate normalization.

### 4.4 Independent reconstruction of the shear and two-photon criteria

For the vacuum shear test, a fiber containing \(k\) repeated copies of one occupied mode has only one possible nonzero input.

For \(k\ge2\), the two squared norms on that fiber are

\[
\frac23|a|^2,\qquad
\left(\frac43+2^k-2\right)|a|^2.
\]

Their mean is \(2^{k-1}|a|^2\). All fibers have nonnegative excess, so cancellations between distinct fibers cannot conceal repeated modes.

After excluding repeats, a two-slot fiber with amplitudes \(a,b\) has mean excess

\[
\frac23|a+b|^2.
\]

The condition therefore enforces alternation on each transposition. For the normalized symmetric two-slot example the excess is \(4/3\). For the four-slot determinant-product example it is zero without a vacancy and one with the indicated vacancy. These values agree with the companion.

For the two-photon experiment, let \(F\) denote one fixed two-slot slice and put

\[
B=MFM^{\mathsf T},\qquad A=B+B^{\mathsf T}.
\]

The projected amplitude begins with \(-t^2\Pi_2H^2F/2\).

For \(k<j\), two time orders exist for each assignment of the photons to the slots. The \(H^2\) amplitude is

\[
2B_{kj}+2B_{jk}=2A_{kj}.
\]

For a repeated channel the two time orders and bosonic ladder factor give

\[
2\sqrt2 B_{kk}=\sqrt2 A_{kk}.
\]

The probability coefficient is consequently

\[
\begin{aligned}
\frac14\left(4\sum_{k<j}|A_{kj}|^2+
2\sum_k|A_{kk}|^2\right)
&=\frac12\sum_{k,j}|A_{kj}|^2\\
&=\frac12\|A\|_F^2.
\end{aligned}
\]

The ordinary transpose is essential here. Both vertices are emission vertices.

A left inverse of \(M\) recovers \(F+F^{\mathsf T}\) from \(A\) when the columns are independent. Conversely, \(v^{\otimes n}\) for a unit kernel vector \(v\) is a normalized symmetric counterexample at deficient rank.

For the companion's unequal complex matrix and raw input, the input squared norm is \(1.04\). Direct multiplication gives the unnormalized symmetric output

\[
A_{\rm raw}=
\begin{pmatrix}
0.742+0.742i & -0.396+0.175i\\
-0.396+0.175i & 0.476+0.990i
\end{pmatrix}.
\]

Its squared Frobenius norm is \(2.682686\). Therefore the normalized coefficient is

\[
\frac{2.682686}{2(1.04)}
=1.2897528846\ldots,
\]

agreeing with the fixture and the paper's \(1.289753\).

In the rank-one bright example, \(\|Mv\|^2=4\) gives \(2\|Mv\|^4=32\). For \(M=I_2\) the corresponding result is two.

**Finding.** The shear theorem and the rank theorem under their explicit hypotheses are sound. The missing input pages in the separate noncollision example do not affect this reconstruction.

### 4.5 Independent reconstruction of uniform finite-resolution separation

The plateau contains at least \(4N^3\) sites out of \(1728N^3\). Thus

\[
P_{\rm pass}\ge1/432.
\]

Each completed ordered \(z\)-leg translates the relevant spin components by one cell. All transverse motion and recoil during the other legs preserve vertical support. The maximal vertical displacement is therefore \(Nh=a\). The initial upper endpoint \(3a/2\) becomes at most \(5a/2\), where both stated readers vanish.

For the original law use the horizontally constant slab of \(288N^3\) sites. Its normalized overlap with the transmitted wave satisfies

\[
\langle v,u\rangle
=\frac{\sum f}{\sqrt{A\,288N^3}}
\ge\sqrt{\frac{4N^3}{288N^3}}
=\frac1{\sqrt{72}}.
\]

The nonnegative real transmission condition is important in this step.

The free axial comparison wave translates by \(3a\). Its final support lies where the detector is one. Each of the four vacuum emission channels has norm \(\gamma\), and their occupation labels are orthogonal. Consequently

\[
\|H_{\rm emit}v(t)\|=2\gamma.
\]

Duhamel's formula gives

\[
\|U_{\rm orig}(T)v-w\|
\le2\gamma T=\frac{\pi}{256}<\frac1{64}.
\]

The retained amplitude is bounded below by

\[
\frac1{10}-\frac1{64}=\frac{27}{320}.
\]

Squaring gives

\[
\frac{729}{102400}=0.007119140625
>\frac1{144}.
\]

Multiplication by the acceptance floor gives \(1/62208\).

The blur loss in each law is at most \(1/576\), leaving \(1/288\). The late-window argument works at completed legs because the comparison slab remains entirely inside the binary reader's guaranteed bright region.

**Finding.** Every factor and inequality in this separation proof holds. The result is a genuine uniform distinction between the two specified motion laws. The factor-of-three difference in their effective motion rates is central to that distinction.

### 4.6 Controller and decision estimates

The controller's location estimate follows by adding the code error \(a/128\) and displacement error \(a/64\) around \(a/32\). The memory bound follows from dimension counting.

The high-momentum estimate in Proposition 2 is conservative but consistent. In particular,

\[
\frac3{192}+\left(\frac{39}{192}\right)^3<0.025,
\]

and

\[
\sqrt{0.975(1.44)}-0.0567>1.128.
\]

The spill identity expands exactly to

\[
9|U|^2+72|U-V|^2-8|V|^2=|9U-8V|^2.
\]

At \(b=10^{-4}\) the resulting lower bound for the original probability exceeds \(1/125\).

The conditional decision analysis is valid. Under the stated fault assumptions, each observed conditional probability is bounded below by \(1/160\) in the high-rate group and above by \(1/1200\) in the low-rate group. The exponential-moment induction does not require independence of the recorded bits.

For \(m=6300,\ k=21\), the two bounds are approximately \(0.005908\) and \(0.000091\), below the common bound \(0.009223\).

**Finding.** The statistical guarantee is conditional on per-history probability bounds. No finite grid onset for the divided-rate guarantee is provided, and the manuscript admits this.

### 4.7 The continuum comparison

Several technically important components withstand scrutiny.

**Occupation tails.** The interaction can be decomposed into at most eight creation or annihilation operators with unitary spin and recoil factors. On the subspace of total occupation at most \(r-1\), each has norm at most \(\sqrt r\) before multiplying by the coupling. The product bound and simplex volume yield

\[
\frac{(8\gamma t)^r}{\sqrt{r!}}.
\]

Terms through order \(K_1+1\) can reach the lower cap but cannot exceed it, so the difference starts at order \(K_1+2\). The vacuum-input limit and inherited closed support bounds follow. The lemma does not establish a full unrestricted unitary group on arbitrary Fock inputs.

**Weighted-overlap comparison.** With the manuscript's inner-product convention, the relevant derivative is

\[
\frac{d}{dt}\langle V,W\Psi\rangle
=i\langle V,(H_{\rm div}W-WH_d)\Psi\rangle
=i\langle V,(Y_d+[H_d,W])\Psi\rangle.
\]

This gives the required commutator estimate using a single commutator. The first-order terms cancel because \(\sum_dY_d=0\). The stated second-order constants are sufficiently generous.

The weighted norm identity is exact, and the complementary-subspace inequality gives the factor \(4z\) in the squared norm bound. The cutoff choice

\[
R=\min(K+1,\lfloor N^{1/4}\rfloor)
\]

does drive both \(R^{-1/2}\) and \(hR^2\) to zero. For continuous envelopes the transfer of fixed trigonometric approximation to sampled norms follows from convergence of the corresponding Riemann sums.

**High-frequency comparison.** Multiplying the three free Pauli rotations in the stipulated order gives

\[
\cos\alpha_{\rm ord}
=\cos q_x\cos q_y\cos q_z
+\sin q_x\sin q_y\sin q_z.
\]

The plus sign is correct. The quadratic Pauli-vector correction is

\[
(q_yq_z,-q_xq_z,-q_xq_y),
\]

also as printed.

The off-diagonal elimination solves \([D,X]=-E_{\rm off}\). Unitarity at first order makes the stated \(X\) anti-Hermitian and the within-band generators anti-Hermitian. The conjugation remainder has order \(h^2/g\) because the first commutator already removes the inverse-gap denominator. Accumulation over \(O(1/h)\) cycles gives the required \(O(h/g)\) error.

The neighboring-block overlap has the positive phase in equation (30), consistent with antilinearity in the first argument. The low-, intermediate- and high-momentum decomposition is appropriate. The one-cell variation controls the high-momentum mass, while compact fixed momentum blocks admit ordinary finite-dimensional product comparison.

These conclusions require the seam-domain clarification and corrected subsidiary inequality in Section 3.

### 4.8 Shrinking cubes and unread records

The lamp tolerance is correctly bounded by \(0.0009\).

The ordered open-box derivative identity can be obtained directly by writing

\[
\cos\alpha_{\rm ord}
=\frac1{\sqrt2}\left[
\cos\delta_x\cos(\delta_y-\delta_z)
+\sin\delta_x\sin(\delta_y+\delta_z)
\right].
\]

It gives the printed derivative bound. The numerical inequality is close but valid,

\[
\frac{\sin(1/4)+\sin(1/8)}{\sqrt2}
<0.2631.
\]

The normalized open-box volume is \(1/(512\pi^3)\), and the two score margins separate the limiting divided sphere from the ordered low-velocity region.

For bounded support, a normalized finite trigonometric polynomial cannot vanish on a nonempty open box. The compactness argument yielding a uniform positive minimum for each fixed \(m\) is sound. It gives no useful uniform lower bound as \(m\) grows, and the manuscript does not claim one.

For growing cubes of shrinking physical width, the variation and localization estimates together remove both very high and bounded momenta. The remaining limiting velocities approach the sphere where the upper lamp envelope vanishes. For positive limiting width, approximation by continuous preparations gives the stronger norm comparison.

The orthogonal site records correctly reduce the inclusive observable to a mixture. The stated asymptotic difference satisfies

\[
\frac1{136^2}-\frac1{150^2}
=9.6213\ldots\times10^{-6}
>\frac1{105000}.
\]

For the alternating-layer experiment, the unread binary record produces the equal mixture of \(u\) and \(Z_du\). The completed ordered leg acquires only a global sign under the corresponding momentum shift. For the divided law, the phase-pairing estimate and momentum-weight translation estimate provide sufficient margin for the claimed spin contrast.

These results establish detector-specific distinctions between preparations with different coherence.

### 4.9 Numerical correspondence and attribution

I found no clear mismatch between the numerical data columns of Tables 2–9 and the supplied fixture values at their printed precision.

A further independent finite-grid check is possible for Table 9 at \(N=2,\ M=1\). After two free ordered cycles, the lamp accepts the final sites with all three coordinates equal to \(\pm1\) in cell units. The second \(z\)-leg must be downward, which has probability \(1/2\). Conditional paths ending at horizontal coordinate \(3\) contribute excluded masses \(1/8\) and \(1/16\), with intersection \(1/32\). The allowed total is

\[
\frac12-\frac18-\frac1{16}+\frac1{32}
=\frac{11}{32}=0.343750.
\]

This agrees with the table and fixture.

The coupled axial implementation uses a finite cap for all three laws. The full three-dimensional FFT examples set \(\gamma=0\). Both distinctions are disclosed in the manuscript.

The manuscript explicitly attributes the Kustaanheimo–Stiefel identity, coherent oscillator solution, Liénard radiation formula, exchange interference, spin-statistics context, product-formula background, and quantum-walk weak-limit background. I found no demonstrable instance of an established result being represented as an original discovery without acknowledgment. The periodic Green-function construction would benefit from a standard reference or the missing direct proof.

## 5. Confidence

These probabilities are judgments of truth within the scopes specified in the claims table. The empirical identification receives a separate assessment because the supplied mathematical calculations do not constitute physical observations.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Unitarity, conservation and exchange-sector invariance | 99.99% | Direct finite-dimensional algebra with explicit symmetry hypotheses. |
| 2. Pushforward and invariant-measure classification | 99.9% | Independent Jacobian calculation and a valid Haar-measure argument. |
| 3. Physical static-to-radiative identification | 50% | A neutral assessment of the untested empirical premise. The conditional normalization calculation itself exceeds 99.9% confidence. |
| 4. Transverse response, pulse formulas and free coupling | 99% | Independent reconstruction confirms the central formulas. The auxiliary Green-function and global oscillator scope need clarification. |
| 5. Exchange contrast and mixture formulas | 99.9% | Independent block reduction and short-time expansions agree with the text and fixtures. |
| 6. Vacancy-shear characterization | 99.9% | The fiberwise excess argument is exact and prevents cancellation across fibers. |
| 7. Two-photon rank theorem under explicit noncollision | 99.5% | The ordered-path multiplicities, complex transpose and left-inverse argument check out. |
| 8. The supplied 10-state example meets all other hypotheses | 0.1% | Its enumerated basis visibly omits mandatory input pages. The repaired necessity claim exceeds 99% confidence. |
| 9. Original-law separation and conditional controller bounds | 99% | The slab, recoil, spill and decision calculations are consistent. The controller's divided-rate conclusion inherits the continuum proof's dependencies. |
| 10. Divided-rate continuum agreement | 96% | The main perturbative cancellation and momentum decomposition are convincing. The proof contains a false auxiliary inequality and an overbroad chart statement, both locally repairable. |
| 11. Shrinking-cube criterion and unread-record separation | 95% | The spectral geometry, compactness and detector margins are sound, subject to the high-frequency propagation estimate. |
| 12. Complete reproduction and checking as described | 75% | Strong static numerical correspondence and a consistent receipt, with incomplete supplied packaging and identifiable coverage limitations. |

**Overall confidence: 92%.**

This is my probability that the principal conditional mathematical conclusions of all three parts survive a careful revision correcting the identified defects, without a substantive change to the main theorem conclusions. It excludes the unsupported empirical identification, the defective 10-state hypothesis claim as presently written, and certification of the reported software execution.

## 6. What would change my mind

### Toward acceptance without qualification

- An enlarged noncollision counterexample satisfying the complete input-space and emission-path requirements, with explicit computational verification of those requirements.
- Correction of the reversed inequality, a precise unwrapped-chart construction for Lemma 3, and a short derivation of its uniform cycle expansion.
- A proof of the regularized periodic Coulomb limit and a precise statement of the auxiliary oscillator model's ultraviolet domain.
- A canonical executable package with source-bound reproduction receipts and stronger semantic checks.
- Independent interacting three-dimensional block tests covering nonzero transverse momentum, recoil, several occupation caps and residual legs.
- For the physical interpretation, absolute photon-count measurements for independently electrostatically calibrated charges, including the angular, spectral and vacuum-probability predictions. A separate polarization experiment should vary the longitudinal current contribution while preserving the transverse component.

### Toward rejection

- An accessible final state satisfying the literal hypotheses of Theorem 9 but receiving an additional two-fresh-emission contribution omitted from equation (22).
- A seam-free, gap-controlled sequence of interacting blocks for which the error in equation (30) fails to scale as \(O(h/g)\).
- A fixed continuous preparation exhibiting persistent divided-versus-ordered norm disagreement along a sequence with both \(N,K\to\infty\).
- A growing plain coherent cube satisfying the given lamp calibration and cutoff assumptions but retaining a nonzero probability discrepancy.
- Independent regeneration showing a materially different numerical result, or evidence that reported reference results depend on undisclosed inputs.

Failure of an empirical identification would change the physical assessment. It would leave the corresponding conditional mathematical identities intact.

## 7. Not checked

I inspected all supplied source texts, including both manuscript parts, both PDF text extractions, the manifest, reproduction runner, manuscript checker, engine, fixtures, test summary, adversarial tests, receipt, README, requirements and license.

The following checks could not be completed from the supplied material.

- **Actual execution.** I could not run Python, regenerate the fixtures, execute the mutations, or independently recompute the reported file digests. This requires an executable environment and the assembled manuscript.
- **Full numerical precision.** I did not independently evaluate every FFT, matrix exponential, angular sample or quadrature panel. The fixture comparisons and independent calculations reported above are static and analytical checks.
- **Reference environment.** I could not establish exact reproducibility across interpreter, operating-system and mathematical-library versions. The reference execution environment and source-bound build records would be needed.
- **External literature and priority.** I could not inspect the cited publications, verify DOI resolution, establish the correctness of specific external lemma references, or conduct a novelty search.
- **Rendered PDF.** The supplied extracted text agrees with the manuscript on the principal statements and tables. Some conjugation bars and other mathematical typography are lost in text extraction. The rendered PDF would be required to distinguish extraction artifacts from typesetting defects.
- **Forbidden terminology.** No external prohibition list was supplied, so compliance with an unspecified brand-string policy cannot be certified.
- **Experimental realization.** No laboratory observations, apparatus implementations, independently established coupling equality, preparation-fidelity measurements or detector-fault data were supplied. The physical identification and practical feasibility of the proposed experiments remain unverified.
