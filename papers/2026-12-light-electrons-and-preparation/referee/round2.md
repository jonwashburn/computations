<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:44:48.791545+00:00, input_sha256=eea379316a6e9e03a97faed2f6a2e1095b4816d6e031ef7457a336e6d149e635 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial conditional mathematical results, including the light-cone normalization, the vacancy-shear characterization of antisymmetry, and a uniform finite-resolution separation between two specified motion laws. It supplies useful countermodels to claims that conservation and permutation symmetry alone determine radiation strength or exchange statistics. The most important problem is that the continuum agreement argument in Theorem 11 contains a false norm inequality and an inadequately controlled spectral approximation, affecting the subsequent shrinking-cube results. I also find an explicit counterexample to the claimed simultaneous radiation and coincidence contrast, a missing hypothesis in the general two-photon criterion, and a false assertion about the reversible controller. Much of the work appears recoverable, but the present manuscript does not establish its full advertised collection of theorems.

## 2. Claims

The classifications below concern the arguments actually supplied. Where an attempted mathematical proof fails, I classify the remaining support as ARGUED and identify the failure explicitly.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The finite generator is Hermitian and flow-preserving. Slot-independent dynamics preserve both exchange signs, and the single-spinor rotation sign selects neither. | PROVED | Lemma 1, Theorem 5 | Correct for a finite page list, Hermitian propagation, real light energies, counter-push symmetry, and adjoint absorption. Exchange invariance additionally requires a permutation-closed injective list and slot-independent couplings. The rotation statement assumes the specified spinor representation. |
| 2 | The spinor map gives the stated cone measure, and invariant entry weights have a unique calibrated normalization after removing the zero atom. | PROVED | Theorems 1–2 | Correct for nonnegative Borel test functions and locally finite nonnegative invariant Borel measures. The normalization additionally requires the stipulated two-ordering static-response integral, unit interaction energy and equal-time decay. These are genuine inputs. |
| 3 | The ordered response describes electrostatic energy, transverse radiation factors through a complex-linear current response, and the radiative coupling equals the static coupling. | IDENTIFIED / ASSUMED | §§2.2–2.4, Theorem 3 | Admitted explicitly in substantial part. The manuscript supplies no independent experimental evidence for these identifications. Independent static and absolute radiative measurements would test the shared normalization. |
| 4 | Four calibrated probes fix the accessible transverse Gram matrix. The prescribed pulse then has the stated spectrum and Liénard average, while a general finite generator leaves emission strength free. | PROVED | Theorems 3–4, Proposition 1 | Correct under the specified complex-linear response, probe intensities, periodic traveling-wave normalization, independently driven vacuum oscillators with integrable drives, shared coupling and prescribed subluminal neutral trajectory. The static phase convention needs clarification. The three-state counterexample is sound. |
| 5 | The 24-page model has exact coincidence contrast and a continuous mixture law, with positive radiation for both signs whenever the direct amplitude is nonzero. | PROVED in part / ARGUED in part | Theorems 6–7, §5 | The coincidence, mixture, purity and short-time results hold for the specified matrices, inputs and detector family. The unrestricted simultaneous-radiation assertion is false. |
| 6 | The calibrated mean of two shears characterizes alternation in the presence of one vacant mode. | PROVED | Theorem 8 | Correct for finite \(V,R\), arbitrary complex arrays, \(n\ge2\), the prescribed initially empty extra mode, both shears, the specified occurrence-dependent divisor, and every tested pair. The no-vacancy counterexample is valid. |
| 7 | The universal two-photon leading-coefficient null characterizes alternation precisely at full column rank. | ARGUED | Theorem 9 | The coefficient and rank argument work on a sufficiently complete retained space. Exchange closure and occupation caps alone do not ensure the required intermediate and final pages. The specific 15-state countermodel is sound. |
| 8 | A coherent finite-width aperture and one height measurement separate the original and completed ordered laws uniformly. | PROVED | Theorem 10, Lemma 2, Proposition 2(1–2) | Correct for the stated relative chart, four recoil modes, \(\gamma=1/256\), initial positive spin and vacuum, admissible real aperture, specified readers, integer \(N\ge1\), cutoff \(K\ge0\), and completed-leg times as specified. The fixed-total interpretation needs explicit bookkeeping. |
| 9 | The reversible controller gives the claimed localization and decision guarantees, including eventual low divided-rate probability. | ARGUED | Proposition 2(3) | The permutation, dimension bound, original-law estimate, spill algebra and conditional decision calculation are sound. The asserted uniform lower bound on code-fiber widths is false. |
| 10 | The divided-rate law converges in norm for fixed continuous preparations and agrees on continuous position observables for arbitrary vanishing-variation preparations. | ARGUED | Theorem 11 | The cycle-average identity is exact. The norm proof contains an incorrect inequality with a straightforward repair. The high-frequency argument requires additional uniform estimates and correct treatment of incomplete cycles. |
| 11 | The lamp gives the exact \(M\to\infty\) criterion, bounded cubes remain separated, and unread site or layer records can restore separation. | ARGUED in part / PROVED in part | Theorem 12, Proposition 3 | The lamp geometry and finite-dimensional positivity argument are substantial. The continuum claims inherit gaps from Theorem 11 and need further limit arguments. The separate alternating-layer spin calculation is sound under its stated large-grid hypotheses. |
| 12 | The companion reproduces and checks every displayed numerical cell at its stated precision. | ARGUED | §5, README, Python package, receipt | The supplied fixtures agree with the displayed table bodies at the inspected precision. The claimed exhaustive precision checking exceeds what the checker implements. Execution and byte-for-byte regeneration could not be independently verified. |

## 3. Problems

### P0 — Theorem 11 uses a false Hilbert-space inequality

**Location:** `main.tex`, §4.4, Theorem 11, immediately before the conclusion of the norm estimate. Also `pdf_text.txt`, page 24.

The manuscript asserts that for unit vectors \(V,\Psi\) and \(0\le W\le I\),

\[
\begin{aligned}
\|V-\Psi\|^2
&\le \|\sqrt W(V-\Psi)\|^2
+\|\sqrt{I-W}V\|^2
+\|\sqrt{I-W}\Psi\|^2\\
&=2(1-\Re\langle V,W\Psi\rangle).
\end{aligned}
\]

The inequality is false. Take a unit vector \(v\in\ker W\), \(V=v\), and \(\Psi=-v\). The left side is \(4\), and the proposed upper bound is \(2\).

The equality on the second line is correct. The omitted cross term in the complementary subspace can have either sign.

**Fix.** Use

\[
\begin{aligned}
\|V-\Psi\|^2
&=\|\sqrt W(V-\Psi)\|^2
+\|\sqrt{I-W}(V-\Psi)\|^2\\
&\le \|\sqrt W(V-\Psi)\|^2
+2\|\sqrt{I-W}V\|^2
+2\|\sqrt{I-W}\Psi\|^2\\
&\le4(1-\Re\langle V,W\Psi\rangle)
\le4z.
\end{aligned}
\]

This recovers the advertised \(\|V-\Psi\|\le2\sqrt z\). The manuscript's parenthetical assertion that \(4z\) is conservative does not supply this missing argument.

The error invalidates the printed proof of the stronger intermediate bound. It does not disprove the final advertised bound.

### P0 — The high-frequency convergence proof uses nonuniform estimates and an incorrect propagation formula

**Location:** `main.tex`, Theorem 11(2), equations (28)–(32), especially the paragraph following (31). Also `pdf_text.txt`, pages 25–26.

There are three connected issues.

**First, spectral projections at neighboring momenta are different.** The text states that

> “the cross-band products vanish by \(P_+P_-=0\)”

but the expression being evaluated contains

\[
P_+(q+h\ell)P_-(q),
\]

which generally does not vanish.

For the free divided law,

\[
\Pi_+(q)=\frac{I+\widehat q\cdot\sigma}{2}.
\]

Taking \(q=(r,0,0)\) and \(\ell=e_y\) gives a projection difference of order \(h/r\). The distinction matters because the intermediate region allows \(r\to0\).

**Second, the claimed Taylor remainders are not uniform.** The manuscript uses

\[
A_\sigma(q+h\ell)=A_\sigma(q)+O(h|\ell|)
\]

and

\[
m[\alpha(q+h\ell)-\alpha(q)]
=mh\,\ell\cdot\nabla\alpha(q)+O(h|\ell|^2).
\]

For the divided phase \(\alpha(q)=|q|\), the same example gives

\[
m[\alpha(q+he_y)-\alpha(q)]
=m\frac{h^2}{\sqrt{r^2+h^2}+r}.
\]

With \(m\asymp h^{-1}\) and \(r\asymp\sqrt h\), the error is of order \(\sqrt h\), although the asserted uniform remainder is \(O(h)\).

The ultimate error expression in (32) already contains \(h/g(q)\), which could accommodate these corrections. The proof has not derived this expression correctly.

**Third, equation (31) omits trailing legs.** The theorem covers any completed leg, including \(T-2h\), but the matrix element uses only \(C(q,h)^m\). At \(T-2h\), there is a completed \(z\)-leg after the last full cycle. Its free factor is \(\exp(-iq_z\sigma_z)\), whose deviation from the identity is generally \(O(|q_z|)\). The assertion that trailing legs change states by \(O(h)\) near \(q=0\) is not uniform over the intermediate momenta.

**Fix.** Prove estimates on gap-separated regions, including

\[
\|\partial_qP_\sigma\|,\quad
\|\partial_qA_\sigma\|,\quad
\|\partial_q^2\alpha\|
\le \frac{C(K_0)}{g(q)}
\]

where needed, with comparable gaps along the short segment joining the two momenta. Control the nonzero cross-band terms explicitly. Insert the residual-leg propagator \(R_s(q,h)\) into (31) and estimate

\[
R_s(q+h\ell,h)^\dagger R_s(q,h)-I
\]

directly. This product can be small even when the individual residual-leg propagators are far from the identity.

The proposed convergence result remains plausible. The proof as printed is incomplete at a central step.

### P0 — Positive radiation whenever \(D\ne0\) is false

**Location:** `main.tex`, Theorem 6(3), conclusion after equation (20), introduction overview, abstract wording and §5 synthesis.

The theorem says that the strict coincidence contrast holds

> “alongside positive radiation for both signs at all sufficiently small nonzero \(t\) (and whenever \(D(u,t)\ne 0\)).”

The synthesis is particularly explicit:

> “both signs radiate while giving exact \(0:2:4\) coincidence contrast whenever \(D(u,t)\ne 0\).”

The proof establishes leading emission limits at \(t=0\). A leading limit gives no exclusion of later recurrences.

An exact counterexample follows from the manuscript's own equation (18). Set \(u=-2/3\). In the even block, the three diagonal elements are \(5/6\). Removing that scalar leaves

\[
\begin{pmatrix}
0&-2/3&1\\
-2/3&0&0\\
1&0&0
\end{pmatrix}.
\]

Putting \(R=\sqrt{13}/3\) gives

\[
D(u,t)=-ie^{-5it/6}\frac{u}{2R}\sin(Rt).
\]

The active odd block has diagonal entries \(7/6,13/6\) and coupling one. Its exact photon probability is

\[
P_{\mathrm{emit},-}(t)
=\frac45\sin^2\left(\frac{\sqrt5}{2}t\right).
\]

At

\[
t_*=\frac{2\pi}{\sqrt5}
\]

the odd parallel-spin state has zero photon probability. Meanwhile,

\[
\frac{Rt_*}{\pi}=\sqrt{\frac{52}{45}}\notin \mathbb Z,
\]

so \(D(u,t_*)\ne0\).

This is a counterexample within the stated real-coupling domain.

**Fix.** Restrict simultaneous positive radiation to sufficiently small nonzero durations, or specify separately the times at which both emission probabilities are positive. Preserve the all-time coincidence identities.

The notation \(P_{\rm emit}(u,t;z)\) also needs a spin qualifier. The opposite-spin emission probability is generally the average of the even and odd parallel-spin emission probabilities.

### P0 — The general two-photon rank theorem needs closure under emission paths

**Location:** `main.tex`, §1.1 definition of the finite list, Theorem 9(1–2), equation (22).

The general framework permits an arbitrary finite page list. Theorem 9 requires an exchange-invariant retained system, a spare mode and fresh channels with sufficient occupation caps.

Its proof additionally requires every relevant intermediate one-photon page and every relevant final two-photon page to be present. The rank converse requires the stated family of input tensors to be available.

Consider the two-spin resting apparatus with \(M=I_2\). Retain all four vacuum pages, all eight one-photon pages and the two repeated-channel final pages. Omit only the final page with one photon in each channel. This is an exchange-invariant, momentum-conserving finite list allowing two photons in either channel.

For the normalized symmetric input

\[
F=\frac1{\sqrt2}
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

two successive fresh emissions would populate the omitted mixed-channel page. The retained system therefore has zero \(t^4\) coefficient, while equation (22) predicts

\[
\frac12\|2F\|_F^2=2.
\]

This objection disappears if adjoining the channels is defined to mean the complete tensor-product extension with all required transitions. The theorem needs to say so.

**Fix.** Specify the retained input space, all intermediate and final pages required through second order, the fresh emission vertices, and the absence of other accessible fresh emission paths. State the momentum noncollision condition as an explicit implication for the retained pages. Cardinality alone does not characterize a suitable abelian group with torsion.

The actual 15-state implementation includes the required pages and survives this objection.

### P0 — The reversible controller's fiber-width assertion is false

**Location:** `main.tex`, Proposition 2(3), divided-rate paragraph. Also `pdf_text.txt`, page 22.

The proof states:

> “each of the \(1539^3\) fibers is a rectangular box of at least \(\lfloor N/128\rfloor\) sites per axis”

under nondecreasing codes satisfying the stated calibration tolerance.

Monotonicity gives interval fibers. It gives no such lower bound on their lengths.

For one coordinate, write \(y=128x/a\). The following calibrated nondecreasing code is admissible:

\[
k(y)=
\begin{cases}
\lfloor y\rfloor,&y<0,\\
0,&y=0,\\
\lceil y\rceil,&y>0.
\end{cases}
\]

Its zero-code fiber is the singleton \(x=0\) on every grid. Using this code on all three axes gives a singleton three-dimensional fiber with variation \(6\), independent of refinement.

Some nominal code values can also have empty fibers.

**Fix.** The probability is explicitly a mass-weighted average. For a uniform initial state, let \(w_k\) denote the mass of a nonempty code fiber and \(V_N(k)\) its normalized shift variation. Rectangular interval fibers obey

\[
\sum_k w_kV_N(k)
\le \frac{6\cdot1539}{12N}.
\]

This follows by counting the two boundary faces per interval along each axis. Conditional translations preserve variation. Separate fibers with large variation using this weighted bound, and apply a corrected continuum theorem to the remaining fibers.

This supplies a promising recovery of the averaged conclusion without the false uniform assertion.

### P0 — The shrinking-cube proof requires additional limit arguments

**Location:** `main.tex`, Theorem 12 and Proposition 3(1), pages 27–29 of the extracted text.

The exact growth criterion depends on equation (32), whose derivation has the defects identified above. There are also independent omissions.

1. For positive limiting physical width, the text invokes Theorem 11(1) on a smooth approximation to an arbitrary cube. Theorem 11(1) is stated only for \(f\in\mathcal E\), which requires a particular plateau and support. An approximation to a small cube need not belong to this class. The norm-estimate argument can be extended to fixed nonzero continuous envelopes, but this extension should be stated and justified.

2. In the shrinking-width case, radial group velocity alone is insufficient to establish the asserted support of the limiting position distribution. The Fourier-character argument must control the initial products \(\overline{\hat u(p+\ell)}\hat u(p)\). The missing estimate is available from localization:

   \[
   \sum_p\left|
   \overline{\hat u(p+\ell)}\hat u(p)-|\hat u(p)|^2
   \right|
   \le\|(e^{i\ell\cdot x}-1)u\|
   \le\sqrt3|\ell|Mh.
   \]

3. In the bounded-\(M\) ordered lower bound, positivity of the position observable alone does not permit dropping the complement of the selected momentum box from the prelimit Fourier expression. The proof needs a global limiting formula outside negligible crossing and boundary sets, or a justified momentum localization argument.

4. For moving marked sites, the Fourier product contains the phase \(e^{i\ell\cdot x_0}\). The cited fixed-\(m\) polynomial argument does not apply “verbatim” to site indices growing with \(N\). The phase must be retained to obtain the translated limiting positions.

**Fix.** Establish a separate weak-limit lemma with explicit gap excision, uniform estimates for fixed finite support, the localization estimate above, and translation of the initial site. For the ordered law, the crossing set can be controlled using the explicit nonconstant analytic expression in (29).

I found no counterexample to the claimed growth criterion itself.

### P0 — One strict numerical inequality in the lamp proof is wrong

**Location:** `main.tex`, Theorem 12, divided-rate limiting sphere.

The text gives

\[
2-2\cos(0.5200)>0.2644.
\]

In fact,

\[
2-2\cos(0.5200)\approx0.2643616406<0.2644.
\]

The companion uses the more accurate radius \(a-\sqrt3a/256\) and obtains the fixture value \(0.264417\). That calculation is compatible with the intended geometric argument.

**Fix.** Retain the exact radius or replace \(0.2644\) in the displayed chain by \(0.2643\). Either preserves the necessary separation from \(0.240\) and \(0.2099\).

### P1 — The fixed-total-flow and relative-coordinate descriptions need reconciliation

**Location:** `main.tex`, §§4.1 and 4.4, Lemma 2, equations (28)–(31). `model/engine.py`, `evolve_1d_coupled`.

The paper specifies an idle reference and a fixed overall total \(P\), yet subsequently says that the position Fourier character shifts

> “total flow \(P\mapsto P+\ell\)”

and sums over the initial vacuum momenta. Taken literally for a one-charge fixed-total system, the vacuum charge momentum is fixed, precluding the localized initial states.

A consistent relative-coordinate construction is available. Write \(B\) for charge-plus-light momentum and \(W(n)=\sum n_qw_q\). The fixed-total basis can be written

\[
|B-W(n),s\,;\,P-B\,;\,n\rangle.
\]

Here the second momentum belongs to the idle reference. The relative position character shifts \(B\) by \(\ell\) and the reference momentum by \(-\ell\), preserving the overall \(P\).

The companion's summation over `Pz` is compatible with this interpretation.

**Fix.** Define the relative-coordinate isometry, distinguish \(B\) from \(P\), and specify the detector action. This would substantiate the repeated uniformity-in-\(P\) statements.

### P1 — The signed-mode Coulomb phase convention is insufficiently explicit

**Location:** `main.tex`, Theorem 3(3).

The nonconstant Coulomb coefficient per signed wave is correctly calculated as \(A_m=4\pi/(L_{\rm box}^3K_m^2)\).

For the opposite-charge density \(\rho_m=e^{-i\theta}-1\), the conventional double-counting correction gives a contribution

\[
\frac12 A_m|\rho_m|^2
\]

per signed wave, apart from position-independent terms. The combined \(\{m,-m\}\) pair contributes \(A_m|\rho_m|^2\).

The paper says that “each signed wave \(p_m\) enters once” and subsequently matches the phase difference to \(2A_m\). That difference is consistent with the combined opposite-wave pair. The distinction is important because the oscillator count is subsequently stated per signed wave.

**Fix.** Derive the phase starting from the two-charge interaction energy, identify the combined wave pair explicitly, and exhibit the factor \(1/2\) in the full signed-wave energy sum.

I do not find a demonstrated factor-of-two error in the resulting radiation spectrum. The ambiguity concerns how the calibration is motivated.

### P1 — The companion's exhaustive precision-checking claim is overstated

**Location:** `README.md`, coverage list, `main.tex` §5, `check_paper.py`, `tests/test_adversarial.py`.

The README promises:

> “Exact string match of every numerical table cell across Tables 2 through 9, unrounded short-time ratios in Table 4's caption”

The implementation differs in several ways.

- Several scientific-notation entries in Tables 6 and 7 are compared by absolute tolerances. For example, changing \(2.371\times10^{-5}\) to \(2.372\times10^{-5}\) changes a displayed digit while satisfying the checker's \(10^{-7}\) tolerance.
- The Table 4 short-time ratios are rounded to ten decimal places in the fixtures, formatted to six places in the checker, and searched anywhere in the manuscript. The engine separately checks the unrounded numerical quantities against the Taylor formulas.
- The provenance test checks that each macro occurs somewhere in the document body. It cannot establish correct classification of individual premises or results.
- Several prose checks search for literal constants without deriving the expected value from the corresponding fixture.
- The purported one-ULP tests change a decimal display digit. They do not test a one-unit change in the floating-point representation.
- The reflection-breaking mutation also breaks relabeling symmetry. It does not isolate reflection's role.

The 271 reported checks are consistent with the increments in the checker. This count does not remedy the coverage limitations.

**Fix.** Check significant digits using formatting rules appropriate to each cell, bind caption checks to their actual captions, compare derived prose values against fixtures, and describe the mutation suite accurately.

### P1 — Finite floating-point controls are repeatedly described as exact

**Location:** `main.tex`, Tables 3–7 and 9, §5. `README.md`, `model/engine.py`.

The manuscript describes an “Exact \(24\times24\) matrix exponential” and an “exact 15-state interacting matrix exponential.” The engine explicitly implements a

> “Scaling-and-squaring degree-20 Taylor matrix exponential in double precision.”

Likewise, the free three-dimensional simulations use floating-point FFTs and discard sufficiently small amplitudes or probabilities.

The paper eventually acknowledges the lack of interval arithmetic. Its captions remain misleading. In particular, the very small nonzero dark-state probabilities in Table 6 are numerical residuals for mathematically zero probabilities.

The velocity code samples \(21^3\) points. The statement

\[
\max_{\overline{\mathcal B_*}}|\nabla\alpha_{\rm ord}|=0.393045
\]

does not follow from such sampling. The separate analytic bound below \(0.68\) is sufficient.

**Fix.** Distinguish exact finite models, analytic identities, approximate numerical evolution, sampled extrema and observed residuals. State the reference floating-point environment if exact fixture-byte agreement is a distribution requirement.

### P1 — Apparatus premises and numerical provenance are incompletely marked

**Location:** `main.tex`, §1.1 provenance policy, §§3.4, 4.1–4.4. `model/fixtures.json`.

The manuscript promises systematic use of `[Calculated]`, `[Model input / derived bound]` and `[Assumed]`. It uses the latter two inconsistently.

Examples include the calibrated shear divisor, availability of the vacancy and fresh channels, the choice \(\gamma=1/256\), the motion-law comparison, maintained preparation coherence, passive records, and conditional detector-fault bounds.

The fixture groups also carry a blanket `[Calculated]` tag while combining numerical evaluations, input parameters, and directly inserted theorem constants.

The shear test deserves particular care. The two weighted transformations are generally nonunitary. Supplying external momentum recoil alone does not implement them as deterministic physical quantum operations.

**Fix.** Identify the physical and apparatus premises at their points of use, separate inputs from calculated quantities in the fixture metadata, and explain any proposed operational realization of the shear norms, including calibration and success probabilities.

### P1 — The controller decision theorem needs an explicit operating regime

**Location:** `main.tex`, Proposition 2(3). `README.md`, Part III coverage.

The 6300-launch decision bound requires the low-rate hypothesis as a conditional bound following every observed history. For divided rates, the paper supplies only an asymptotic assertion, with no certified finite onset in \(N,K\).

The controller tests at \(N=64,80,96,128\) concern coordinate permutations. They do not establish the required divided-rate detector probability at those grids.

There is also a scope issue with spill. The spill calculation establishes a lower bound for the original-law probability. Exact ordered darkness generally relies on exact core support.

**Fix.** State the decision guarantee conditionally on independently established per-launch bounds for each group. Distinguish exact-support and spill-tolerant versions, particularly if spill is common to both hypotheses.

### P1 — Published-result context is incomplete for the continuum analysis

**Location:** `main.tex`, §§3.2–3.3 and 4.4, bibliography.

The manuscript explicitly credits the Kustaanheimo–Stiefel identity, driven-oscillator analysis, classical radiation formula, spin-statistics context and product-formula result. I found no basis for accusing it of concealing these standard results.

The spectral group-velocity method for repeated translation-invariant unitary steps and the exchange interference calculation deserve appropriate prior-work citations. The Trotter reference alone does not cover the high-frequency weak-limit argument.

**Fix.** Cite relevant spectral propagation and quantum-walk limit results, identify which estimate is specific to the recoil model, and distinguish the standard direct/exchange calculation from the particular finite example.

### P2 — Smaller wording, notation and packaging issues

- **`main.tex`, abstract.** “A single unitary generator” should read “a single Hermitian generator of unitary evolution.”
- **`main.tex`, §2.2.** “\(1/r\) Coulomb force” confuses potential energy with force. The radial force magnitude scales as \(1/r^2\).
- **`main.tex`, Table 3.** “Direct transfer rate stays pinned at \(1\)” is exact only for the leading limit. The fixture gives finite-duration values ranging from \(0.99999858\) to \(0.99999933\).
- **`main.tex`, Theorem 6 and Figure 2.** The proof uses both relabeling and mirror reflection to obtain \(D=X\). Mirror reflection alone relates the two outgoing rows.
- **`main.tex`, §4.3.** A nonzero fractional-shift kernel establishes loss of the exact support guarantee. Individual superpositions can exhibit cancellations. The universal wording about unfinished legs should be narrowed.
- **`main.tex`, Proposition 3(1).** The condition \(M\le\lceil N/128\rceil\) permits initial coordinates exceeding \(a/128\) by less than \(h\). The strict score margins accommodate this additional distance eventually.
- **`main.tex`, §4.1.** Define the stated “line weight” \(1/32768=2\gamma^2\) and its role.
- **`README.md`, controller coverage.** The list omits \(N=80\), which is present in the engine and fixtures.
- **`model/fixtures.json`.** The unused `one_over_124416_window` and dimension-ratio quantities have no clear connection to the current stated results. Remove them or document their purpose.
- **`REPRODUCE_RECEIPT.json`, `tests/test_adversarial.py`.** The `ep4` output-directory and temporary-directory names are residual internal project identifiers.
- **`pdf_text.txt`, §5.** The extracted reproduction command contains a stray caret before the option. Check the rendered command for copy-and-paste usability.

## 4. What is solid

### 4.1 Independent derivation of the cone measure and static normalization

I reworked both calculations.

Set \(x=|a|^2\), \(y=|b|^2\), and write the two phases as \(\alpha_1,\alpha_2\). Then

\[
d^2a\,d^2b=\frac14\,dx\,dy\,d\alpha_1\,d\alpha_2.
\]

The minus sign in the definition of \(p\) gives

\[
p_3=y-x,\qquad
\phi=\alpha_2-\alpha_1+\pi.
\]

Integrating out the common phase gives \(2\pi\). With \(\mu=(y-x)/(x+y)\),

\[
x=\frac K2(1-\mu),\qquad
y=\frac K2(1+\mu),
\]

and

\[
\left|\frac{\partial(x,y)}{\partial(K,\mu)}\right|
=\frac K2.
\]

Consequently,

\[
\frac14(2\pi)\frac K2\,dK\,d\mu\,d\phi
=\frac{\pi}{4}\frac{d^3p}{K}.
\]

The excluded axes are null sets. Tonelli applies to the nonnegative Borel integrands in the theorem.

For the numerical test function, the cone calculation gives

\[
\frac{\pi}{4}(2\pi)
\int_0^\infty K^3e^{-K}\,dK
\int_{-1}^1(1+\mu^2)\,d\mu
=8\pi^2.
\]

The invariant-measure proof correctly uses a determinant-one completion and a fiber translation to reduce uniqueness to Haar uniqueness. The zero measure on the nonzero orbit is the trivial separate case.

For the response, write \(s=\epsilon+it\). Angular integration gives

\[
G_\epsilon-a_0
=\frac{C\pi^2}{r}\int_0^\infty e^{-sK}\sin(Kr)\,dK
=\frac{C\pi^2}{r^2+s^2}.
\]

In particular,

\[
-\Im\frac1{r^2+(\epsilon+it)^2}
=\frac{2\epsilon t}{(r^2+\epsilon^2-t^2)^2+4\epsilon^2t^2},
\]

with the positive sign stated in the manuscript.

The antiderivative has endpoint difference \(\arctan(r/\epsilon)/r\). Thus

\[
2\int_0^\infty-\Im G_\epsilon\,dt
=\frac{2C\pi^2}{r}\arctan(r/\epsilon)
\longrightarrow\frac{C\pi^3}{r}.
\]

Unit Coulomb energy fixes \(C=\pi^{-3}\). Equal-time decay removes the real zero atom.

**Result:** Every sign, Jacobian and numerical factor in this derivation holds. The physical identification of the integral remains a premise.

### 4.2 Independent derivation of the pulse power

For the transverse probes, the inner-product convention correctly gives

\[
\|v_1+iv_2\|^2=2-2\Im\langle v_1,v_2\rangle.
\]

Together with the real superposition probe, this fixes the two-vector Gram matrix to the identity. It fixes the responding two-dimensional image. Additional uncoupled output degrees of freedom remain possible.

For the pulse, the retarded variable has derivative

\[
B=1-\mu\dot z/c>0.
\]

Writing \(h(u)=Q\dot z/B\),

\[
\frac{dh}{du}
=\frac1B\frac{d}{dt}\left(\frac{Q\dot z}{B}\right)
=\frac{Q\ddot z}{B^3}.
\]

The endpoint values vanish. The zero extension has a square-integrable weak derivative, and the piecewise smooth interior permits the stated high-frequency decay estimate.

With the manuscript's Fourier convention, the real-valued function gives the half-line Parseval identity

\[
\int_0^\infty\omega^2|A|^2\,d\omega
=\pi Q^2\int_0^T\frac{\ddot z^2}{B^5}\,dt.
\]

The power prefactor after frequency integration and the azimuthal integral is

\[
\frac{\kappa Q^2}{2c^3T}.
\]

The remaining angular integral contributes

\[
\int_{-1}^1\frac{1-\mu^2}{(1-\mu y)^5}\,d\mu
=\frac4{3(1-y^2)^3}.
\]

For \(b=1-\beta^2\), the quarter-cycle integral becomes

\[
\begin{aligned}
\int_0^\infty \frac{1+w^2}{(1+bw^2)^3}\,dw
&=\frac1{\sqrt b}\frac{3\pi}{16}
+\frac1{b^{3/2}}\frac{\pi}{16}\\
&=\frac{\pi(3b+1)}{16b^{3/2}}.
\end{aligned}
\]

Multiplying by four quadrants and the cycle-average prefactor gives

\[
\overline P=
\frac{\kappa Q^2V^2\Omega^2(4-3\beta^2)}
{12c^3(1-\beta^2)^{3/2}}.
\]

At \(\beta=0.6\), the dimensionless coefficient is

\[
\frac{2.92}{12(0.64)^{3/2}}
=0.4752604167,
\]

in agreement with the fixture.

At broadside resonance, \(A=i\pi QV/\Omega\), giving the reported \(D_*\) and the per-hertz factor \(2\pi\).

**Result:** The radiation calculation holds under the stated external-current and oscillator assumptions. The paper recovers the specified classical power average. It does not derive the shared coupling from the finite charged generator.

### 4.3 Exchange contrast, mixtures and short-time coefficients

Direct examination of equation (17) confirms the six-state matrix entries and the two blocks in equation (18). The equality follows through

\[
V_{21}=V_{30}=V_{20}.
\]

The coincidence projection sums two equal outgoing contributions with the required input factor \(1/\sqrt2\). Parallel spins give \(|D+zX|^2\), and orthogonal final spin strings give \(2|D|^2\).

For an additional check, subtract the common initial diagonal energy in each block. The even active matrix becomes

\[
C_+=
\begin{pmatrix}
0&u&1\\
u&0&0\\
1&0&\delta_+
\end{pmatrix},
\qquad
\delta_+=\frac12+\frac{3u}{4}.
\]

Then

\[
(C_+^2)_{20}=\delta_+,\qquad
(C_+^3)_{20}=1+u^2+\delta_+^2.
\]

Expanding the exponential gives

\[
\frac{P_{\mathrm{emit},+}}{t^2}
=1-\left(\frac{1+u^2}{3}+\frac{\delta_+^2}{12}\right)t^2+O(t^4).
\]

For the odd block, remove \(u^2/3\) from the correction and use \(\delta_-=1/2-3u/4\).

At \(u=1\), the correction coefficients are exactly

\[
\frac{51}{64},\qquad \frac{65}{192}.
\]

The even coincidence correction is \(2/3\), and the opposite-spin correction is \(1/3\). These agree with the engine and fixtures.

The mixture identity follows from orthogonality of the two sign sectors under any swap-commuting measurement history. The operational purity converse correctly uses the availability of the rank-one state projection within a fixed joint sector.

**Result:** The scattering contrast and mixture laws are valid at all durations within the specified model. The positive-emission result has the short-time scope identified in Section 3.

### 4.4 Vacancy-shear equivalence

The proof has a useful nonnegative decomposition.

On a fiber with \(k\ge1\) copies of a mode and a genuinely vacant partner, the mean output norm is

\[
\frac12\left(\frac23+\frac43+2^k-2\right)|a|^2
=2^{k-1}|a|^2.
\]

The excess is zero for \(k=1\) and strictly positive for \(k\ge2\) whenever the amplitude is nonzero. The \(k=0\) case has unchanged norm.

After eliminating repeated inputs, the one-slot fiber identity follows from

\[
|a+b|^2+|b-a|^2=2|a|^2+2|b|^2.
\]

The two-slot excess is

\[
\frac23|a+b|^2.
\]

Summing these nonnegative quantities forces every transposition relation separately, including each spectator-register component.

The four-slot product of alternating two-tensors has four nonzero entries of modulus \(1/2\). It is unchanged by determinant-one transformations on the two occupied modes, and its vacancy-pair excess is

\[
4(2^{2-1}-1)\frac14=1.
\]

**Result:** The equivalence and the counterexample are mathematically sound. The choice of weighted shear test carries substantial physical content.

### 4.5 Independent derivation of the two-photon coefficient

Assume all required pages and their transitions are retained.

From the exponential expansion,

\[
\Pi_2U(t)F=-\frac{t^2}{2}\Pi_2H^2F+O(t^3).
\]

Fix the two final spare slots and old register. Put \(B=MFM^{\mathsf T}\) and \(A=B+B^{\mathsf T}\).

For distinct photon channels \(k,j\), the two possible slot assignments and two emission orders give

\[
(H^2F)_{1_k1_j}=2A_{kj}.
\]

For a repeated channel, the second ladder factor is \(\sqrt2\), giving

\[
(H^2F)_{2_k}=\sqrt2 A_{kk}.
\]

Consequently,

\[
\begin{aligned}
\lim_{t\to0}\frac{P_2(t)}{t^4}
&=\frac14\left(4\sum_{k<j}|A_{kj}|^2+
2\sum_k|A_{kk}|^2\right)\\
&=\frac12\|A\|_F^2.
\end{aligned}
\]

The ordinary transpose is correct even for complex emission amplitudes. Both steps in \(H^2F\) are creations.

I also recalculated the companion's asymmetric complex example. The squared norm of the unnormalized input is \(1.04\). Before division by its normalization factor, the final symmetric matrix is

\[
A_{\rm raw}=
\begin{pmatrix}
0.742+0.742i&-0.396+0.175i\\
-0.396+0.175i&0.476+0.990i
\end{pmatrix}.
\]

Thus the coefficient is

\[
\frac{1.101128+0.374882+1.206676}{2(1.04)}
=1.2897528846\ldots,
\]

matching the fixture's \(1.28975288\).

With full column rank, taking a left inverse on both sides proves \(J=0\). With dependent columns and available product inputs, a normalized kernel vector produces the symmetric counterexample.

For the supplied rank-one resting pair, the dark vector is annihilated by the emission matrix and the vacuum block vanishes. The bright coefficient is \(2\|Mv\|^4=32\).

**Result:** Every combinatorial factor and complex transpose in equation (22) checks under the required retained-space hypothesis.

### 4.6 Uniform aperture separation and unrestricted occupation limit

Theorem 10 is particularly solid.

The plateau has at least \(4N^3\) sites in a grid of \(1728N^3\) sites, so

\[
P_{\rm pass}\ge\frac1{432}.
\]

The comparison slab has \(288N^3\) sites. Positivity and \(f\le1\) imply

\[
\langle v,u\rangle
\ge\sqrt{\frac{4}{288}}=\frac1{\sqrt{72}}.
\]

The free slab has zero horizontal Fourier momentum. Its positive-spin component translates by exactly \(3N\) cells at the specified final time.

The four vacuum-to-one-photon output channels are mutually orthogonal. Each recoil is a permutation and each polarization matrix is unitary. The norm of the interaction on the free vacuum trajectory is therefore \(2\gamma\), giving

\[
\|U_{\rm orig}(T)v-U_0(T)v\|
\le2\gamma T=\frac{\pi}{256}<\frac1{64}.
\]

The detection amplitude is at least

\[
\frac1{10}-\frac1{64}=\frac{27}{320}>\frac1{12}.
\]

Squaring and multiplying by the acceptance lower bound gives

\[
P_{\rm orig}>\frac1{144},\qquad
P_{\rm pass}P_{\rm orig}>\frac1{62208}.
\]

The ordered support bound follows from exactly \(N\) completed vertical translations and transverse legs diagonal in vertical position. The stated support does not wrap around the periodic boundary.

For unrestricted occupations, the creation and annihilation operators restricted to the sector with at most \(m\) quanta have the required ladder norm bound. Summing the eight interaction terms and integrating over the time simplex gives

\[
\frac{(8\gamma t)^r}{\sqrt{r!}}.
\]

This series converges for every fixed nonnegative duration. Its tail establishes the asserted strong limit on vacuum inputs, uniformly over grids.

**Result:** The uniform separation, vacuum occupation-tail estimate, blur margin and completed late-window extension hold with the specified apparatus and relative-coordinate interpretation.

### 4.7 Controller algebra, decision calculation and alternating-layer control

The reversible controller stores sufficient information to invert the conditional translation. The dimension bound \(Am^3\ge(12N)^3\) follows from orthogonality of the input columns.

The original-law outside-box estimate uses a valid radial finite-difference bound. The useful identity is

\[
r'-r=\frac{p_d}{r}+
\frac{1-(r'-r)^2}{2r},
\]

which implies the manuscript's upper and lower bounds away from the excluded momentum region.

The spill identity expands correctly:

\[
9|U|^2+72|U-V|^2-8|V|^2=|9U-8V|^2.
\]

For the binary decision calculation, the stated conditional bounds imply

\[
\Pr_{\rm orig}(S<21)
\le(2e^{-15/16})^{21}\approx0.005908,
\]

and

\[
\Pr_{\rm low}(S\ge21)
\le(e^{1/4}/2)^{21}\approx0.000091.
\]

The exponential-moment induction permits history-dependent conditional faults. Independence of detector errors is unnecessary once those uniform conditional bounds hold.

The alternating-layer argument also checks. Translation by half the reciprocal lattice produces the stated scalar sign on a completed axial motion factor. The interaction on that leg commutes with its motion factor in the specified model. Tracing out the binary label produces the equal mixture claimed.

The momentum-pairing method, using a fixed shift of three cells in momentum index and excluding the wraparound strip, gives a free \(x\)-modulated flip probability exceeding \(0.46\). The \(z\)-modulated bound is below \(0.006\). Applying the two recoil-probability errors of less than \(0.009\) leaves a setting-averaged excess above \(0.109\).

**Result:** The conditional statistical calculation and Proposition 3(2) survive independently of the disputed continuum proof.

### 4.8 Numerical cross-checks against the supplied fixtures

I compared the displayed table bodies with `model/fixtures.json` and inspected their generation and checking routines.

| Table | Finding |
|---|---|
| 2 | Spectrum, power ratios and polarized lattice densities agree with the supplied fixtures at the displayed precision. |
| 3 | All displayed numbers agree. The caption overstates the finite-duration invariance. |
| 4 | The coincidence and emission rows agree. The unrounded Taylor checks in the engine are consistent with the analytic coefficients. |
| 5 | The mixture values agree with \(2wI\) and the fixtures. |
| 6 | The shear excesses, dark-state residuals, bright coefficients and full-rank controls agree with the fixtures. |
| 7 | The aperture, axial recoil and free three-dimensional controls agree with the supplied fixture values. The axial test uses a common finite cutoff as disclosed. |
| 8 | Controller ranges and decision bounds agree, including the additional \(N=80\) case. |
| 9 | The displayed admissible and wider cube controls agree with the fixtures. Some rounded differences differ from subtraction of the already rounded columns, as expected. |

I found no demonstrated table-body numerical mismatch. The incorrect lamp inequality identified in Section 3 occurs in the prose proof.

The engine's separation of the coupled axial control from the free three-dimensional controls is appropriately disclosed. Neither calculation independently verifies the interacting three-dimensional asymptotic theorem.

## 5. Confidence

These are judgments about the claims under their stated mathematical scope. They distinguish the likelihood of a conclusion being correct from the completeness of its printed proof.

| # | Probability | Reason |
|---|---:|---|
| 1 | 99.99% | Direct Hermiticity, flow conservation and permutation-commutation arguments. |
| 2 | 99.9% | Independently verified Jacobian, invariant-measure reduction and damped-response integral. |
| 3 | 99.9% | The characterization of these choices as additional physical inputs is supported explicitly. This is no empirical probability for their realization in nature. |
| 4 | 99% | The conditional spectral and power calculations agree analytically. The signed-wave calibration convention needs clarification. |
| 5 | 0% | The combined unrestricted claim has an exact recurrence counterexample. The coincidence and mixture components alone receive 99.99%. |
| 6 | 99.99% | Direct nonnegative fiber decomposition and independently checked counterexample. |
| 7 | 0% under the general arbitrary-list reading | An omitted final page defeats sufficiency. With complete emission-path closure, my confidence is 99.9%. |
| 8 | 99.5% | The support, overlap and Duhamel inequalities work uniformly with substantial margin. |
| 9 | 95% | The averaged controller conclusion appears recoverable. The stated universal fiber-width premise is false. |
| 10 | 96% | The norm estimate has a direct repair, and the spectral errors appear controllable with additional gap-dependent estimates. |
| 11 | 94% | The proposed limiting geometry and finite-dimensional positivity are convincing, subject to the missing propagation and localization arguments. The independent layer-bit result receives 99%. |
| 12 | 0% for exhaustive precision checking | Explicit checker tolerances admit changes in displayed digits. The supplied table values themselves appear consistent. |

**Work as a whole: 0%.** This is the probability that all the principal mathematical assertions and verification guarantees are correct as submitted. The explicit radiation counterexample and the false verification guarantee settle that conjunction. It is not an estimate of the proportion of useful material.

## 6. What would change my mind

### Toward acceptance

1. Remove the all-duration positive-radiation overclaim and include an explicit recurrence example.
2. Define the retained-space extension in Theorem 9 sufficiently to guarantee every path used in equation (22).
3. Correct the weighted-overlap proof and supply a uniform spectral propagation lemma handling neighboring projections, shrinking gaps, residual legs and momentum wrapping.
4. Derive the lamp limits from that lemma with explicit localization, crossing-set and translated-site arguments.
5. Replace the controller's uniform fiber-width assertion with a valid weighted estimate or impose a genuinely sufficient coding hypothesis.
6. Correct the numerical inequality and distinguish exact analytic results from numerical controls throughout the manuscript and README.
7. Supply a reproducible companion run with stronger precision checks and tests specifically targeting the newly identified failures.

With these changes, I would expect the conditional mathematical work to merit a substantially better verdict.

An independent measurement of static energy followed by absolute photon counts, polarization-resolved intensities and vacuum probabilities for independently characterized currents would improve the physical case. A calibrated realization of the preparation and detector apparatus would improve the engineering case.

### Toward a more adverse assessment

I would lower confidence in the recoverable continuum claims if a correctly constructed sequence with \(V_N\to0\) exhibited a persistent continuous-position discrepancy, or if the interacting band transport retained a momentum-dependent contribution of order one in the neighboring-momentum matrix elements.

I would lower confidence in the finite-system results if independent reconstruction from the elementary page rules disagreed with the supplied matrices, particularly for complex emission amplitudes or occupation boundaries.

A failure to regenerate the reference fixtures in the declared reference environment, or systematic discrepancies between the rendered manuscript and regenerated results, would also reduce the engineering assessment.

## 7. Not checked

I inspected all twelve files listed in `MANIFEST.txt`, together with the manifest itself, exclusively through the supplied inline texts.

I could not independently verify the following.

- **Execution and file integrity.** I did not execute Python, regenerate the fixtures, recompute hashes, or run the mutation suite. The receipt and manifest agree on their recorded fixture and test-summary hashes. Independent execution would require the actual files and a Python runtime.
- **Rendered PDF.** I inspected the extracted text alongside the TeX source. Formula positioning, missing extraction overbars, visual clipping, hyperlink targets and the precise appearance of the reproduction command require the compiled PDF.
- **External references.** The bibliography keys used in the TeX have corresponding entries. I could not verify DOI resolution, the cited lemma numbers, the contents of the standalone studies or publication priority without their source texts.
- **Declared referee archive.** The README and manuscript refer to published referee reports and a revision history. Those files are absent from the supplied manifest. I could not verify their existence, completeness or provenance.
- **Forbidden strings.** No forbidden-brand list was supplied. I found no explicit Lean or proof-assistant references and no explicit AI attribution in the delivered scientific material. The internal identifiers mentioned in Section 3 are observable directly.
- **Physical realization.** No experimental measurements, apparatus specifications sufficient for construction, or independently established detector error distributions were supplied.
- **Full interacting asymptotics.** The companion contains finite controls and arithmetic examples. Establishing the interacting continuum claims requires the missing analytical estimates identified above. Finite simulation alone would not settle them.
