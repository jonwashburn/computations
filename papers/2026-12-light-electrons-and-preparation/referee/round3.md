<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:35:24.934623+00:00, input_sha256=b2827703ea2f1420023e84aa087736ac7619def3d22596ffb7acfe9c75ac1878 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial conditional results, including the light-cone normalization, the finite exchange-interference example, the vacancy criterion, the two-photon coefficient under the full apparatus hypotheses, and the uniform separation of the original motion laws. It does not derive the radiative coupling or electron statistics from the bare dynamics. The most important problem is that Lemma 3, the principal high-frequency propagation estimate, is false on its stated domain because it overlooks transverse momentum wraparound. I give an explicit counterexample that survives the specified nonzero interaction. The subsequent continuum conclusions appear recoverable with a restricted lemma, and the numerical package provides useful finite controls, but the manuscript requires mathematical correction before acceptance.

## 2. Claims

I use the theorem numbering in `pdf_text.txt`. For a claim accompanied by an unsuccessful purported proof, I use ARGUED and identify the failure explicitly. PROVED means that the supplied argument establishes the indicated scope, allowing ordinary elementary intermediate calculations.

For Part III, the common hypotheses throughout the table are the periodic relative chart of §4.1, \(a=\pi/6\), \(h=a/N\), \(T=3a\), \(N\ge1\), the idle reference, an arbitrary fixed total-flow sector, initial positive \(z\)-spin and vacuum, the specified four unit-frequency recoil modes, \(\gamma=1/256\), and no pair interaction. A finite cap \(K\ge0\) permits occupations through \(K+1\) per mode. Ordered evolution uses the unrestricted vacuum-input limit unless indicated otherwise.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The finite generator conserves total flow and generates unitary evolution. Slot-independent dynamics preserve both exchange signs. Neither the spinor rotation phase nor fixed direct transfer selects the missing physical law. | PROVED | Lemma 1, Proposition 1, Theorem 5 | Requires finite pages, Hermitian single-particle matrices, real light energies, counter-push symmetry and adjoint absorption. Exchange invariance further requires an injective permutation-closed list and slot-independent couplings. The rotation calculation assumes the spin-\(\tfrac12\) representation. The three-state example works for real \(b\). |
| 2 | The spinor map pushes forward planar volume with factor \(\pi/4\). Invariant entry measures have only a Lebesgue component and an origin atom. The specified normalization and decay fix both. | PROVED | Theorems 1–2 | The pushforward holds for every nonnegative Borel test function. Classification requires a locally finite nonnegative Borel measure invariant under all of \(\mathrm{SL}(2,\mathbb C)\). The response calculation requires \(r,\epsilon>0\), the stated ordered integral, unit Coulomb normalization and equal-time decay at fixed positive damping. |
| 3 | The ordered response represents electrostatic energy, and the coupling measured statically can be used for transverse photon emission. | IDENTIFIED / ASSUMED | §§2.2–2.4, Theorem 3(3), §5 | Explicit physical inputs. The static calibration fixes the coefficient within the chosen prescription. The equality \(g=d\) is independent additional information. The three-state example demonstrates the freedom. Independent absolute photon-count and vacuum-probability measurements would test the shared coupling. |
| 4 | Four probe intensities fix a rank-two response. Periodic-box matching and independent oscillator driving give the stated photon spectrum and averaged Liénard power. | PROVED | Theorems 3–4 | Requires \(p\ne0\), transverse complex-linear factorization, intensity given by squared norm, the four specified probe values, signed periodic traveling waves with two polarizations, bounded counting windows with negligible boundary, the specified signed Coulomb coefficients, independent integrable linear drives from vacuum, and \(g=d\). The pulse additionally requires \(\Omega>0,\ |V|<c,\ \kappa>0\) and the prescribed neutral trajectory. The point-charge energy sum needs a regularization clarification. |
| 5 | The 24-page model exhibits exact \(0:2:4\) coincidence contrast, leading radiation for both signs, and continuously variable partial suppression at identical initial page probabilities. | PROVED | Theorems 6–7 | Requires precisely the six momentum-photon pages, four spin strings, real \(u\), the displayed spin-preserving Hamiltonian, the specified normalized inputs and inclusive detectors. Strict contrast requires \(D\ne0\). Small-time strict contrast requires \(u\ne0\). Operational purity requires access to the full stated family of projectors and a single swap involution. |
| 6 | The vacancy shear criterion characterizes alternating tensors. The universal short-time two-photon criterion characterizes them exactly when the emission matrix has full column rank. | PROVED | Theorems 8–9 | For shears, \(n\ge2\), finite mode and spectator sets, an initially vacant mode, both specified shears on every pair, and the occurrence-dependent divisor are essential hypotheses. For photon counting, the proof uses a finite exchange-invariant system, complete input space, spare mode, fresh vacuum channels of capacity at least two, momentum-compatible common vertices, emission-path closure, and momentum noncollision. The abbreviated summary drops an important hypothesis. |
| 7 | A fixed aperture and a height detector uniformly separate original and completed ordered motion, with the claimed acceptance and per-offer bounds. | PROVED | Theorem 10, Proposition 2(1)–(2) | Requires a real nonnegative transmission function in \(\mathcal E\), coherent uniform illumination, the specified meter or calibrated binary reader, and completed stopping times. The blur result uses the continuous meter and displacement bound \(a/1152\). The late-window result uses the binary reader and the stated completed-leg interval. |
| 8 | The reversible controller localizes the preparation, the proposed high-rate and low-rate thresholds can distinguish the laws, and 6300 launches suffice under the fault assumptions. | PROVED / ARGUED | Proposition 2(3) | Localization and the original/ordered bounds hold for \(N\ge64\), the stated coordinate errors, retained passive registers, core support and spill assumptions. The statistical result follows under the per-history probability and fault bounds. The asymptotic divided-rate part uses uniform illumination, nondecreasing axis codes, \(N,K\to\infty\) and Theorem 11(2). Its supporting lemma needs correction. |
| 9 | The unlimited vacuum evolution exists, and the divided and ordered vectors converge in norm for fixed continuous preparations. | PROVED | Equation (25), Lemma 2, Theorem 11(1) | Requires nonnegative durations within the specified experiment, vacuum input, the stated occupation truncations, \(1\le R\le K+1\) for the quantitative estimate, and normalized samples of a fixed nonzero continuous periodic envelope for the limit. Both \(N\) and \(K\) diverge, at arbitrary relative rates. |
| 10 | The uniform adiabatic group-velocity estimate (29) holds on the entire domain specified in Lemma 3. | ARGUED | Lemma 3 | **False.** Fixed finite cap, fixed Fourier shift, completed \(t\in[a,3a]\), the stated \(z\)-boundary exclusion and the band-gap inequality do not suffice. Transverse wraparound invalidates the proof and conclusion. |
| 11 | Vanishing variation gives agreement for continuous position observables. The calibrated lamp on plain cubes agrees exactly when \(M\to\infty\). Unread site or alternating-layer records can restore separation. | ARGUED / PROVED | Theorem 11(2), Theorem 12, Proposition 3 | The continuum arguments use a restricted form of Lemma 3 that appears valid. The variation result needs \(V_N\to0\) and joint divergence of \(N,K\). The cube equivalence requires \(1\le M\le N\), uniform coherent amplitudes, no site record, \(K\to\infty\), and the specified lamp at \(T\). Bounded support gives uniformity in \(K\). The full-site result requires orthogonal passive marks and \(M\le\lceil N/128\rceil\). The separate alternating-bit proof works directly for \(M\ge180000,\ 64M\le N\), at \(T-2h\), with the stated randomized spin reading. |
| 12 | The companion regenerates the tabulated numerical results and checks the claimed manuscript-to-fixture correspondence. | ARGUED | Abstract, §5, `README.md`, companion package | The visible numerical entries are consistent with the supplied fixtures. The engine contains substantive independent numerical calculations. The receipt records a successful run. I could not execute it, and the claimed coverage of prose values and exact arithmetic exceeds what the code implements. |

## 3. Problems

### P0 — Lemma 3 is false at transverse Brillouin-zone boundaries

**Files and location:** `main.tex`, §4.4, Lemma 3, especially equations (29)–(31). `pdf_text.txt`, pp. 25–26.

The lemma excludes only the slices

> “\(|B_z\pm 6N|\le 4(K_0+1)+|\ell|\)”

and then claims the estimate whenever the band-gap condition holds.

The proof uses

> “Now evaluate \(M_{\rm law}(B,\ell)\) at \(q'=q+h\ell\).”

This is invalid for divided-rate motion when \(B+\ell\) wraps in \(x\) or \(y\). The divided spin matrix
\[
D_{\rm spin}^{\rm div}(q)=e^{-i q\cdot\sigma}
\]
is generally discontinuous across those identified faces when the other momentum components are nonzero.

Here is a counterexample satisfying the printed hypotheses.

1. Take \(N=4j+2\), fixed finite \(K_0\), \(t=T\), \(\ell=e_x\), and
   \[
   B=(6N-1,9N/2,0).
   \]
   Then
   \[
   q=(\pi-h,3\pi/4,0),\qquad
   q'_{\rm actual}=(-\pi,3\pi/4,0).
   \]
   Both blocks are far from the excluded \(z\)-slices.

2. The limiting divided phase is \(5\pi/4\), with limiting band gap \(\sqrt2\). The gap hypothesis therefore holds for all sufficiently large \(N\).

3. In the free divided evolution the spin matrices at \(T\) are
   \[
   U(q)=e^{-iNq\cdot\sigma},\qquad
   U(q'_{\rm actual})=e^{-iNq'_{\rm actual}\cdot\sigma}.
   \]
   The limiting axes are
   \[
   n=(4/5,3/5,0),\qquad n'=(-4/5,3/5,0).
   \]
   Write \(\phi=N|q|\), \(\phi'=N|q'_{\rm actual}|\). Then
   \[
   \phi'=5N\pi/4,\qquad
   \phi=\phi'-2\pi/15+O(N^{-1}).
   \]
   Along this subsequence \(\cos\phi'=0\).

4. The Pauli product formula gives
   \[
   \Re\langle U(q'_{\rm actual})\chi_+,U(q)\chi_+\rangle
   =\cos\phi'\cos\phi+\sin\phi'\sin\phi\,n'\cdot n+o(1).
   \]
   Since \(n'\cdot n=-7/25\), this tends to
   \[
   -\frac7{25}\cos(2\pi/15).
   \]

5. The proposed group-velocity expression in (29) tends instead to
   \[
   \cos(2\pi/15).
   \]
   The band weights are equal because \(n_z=0\).

6. The limiting discrepancy in the real parts is consequently
   \[
   \frac{32}{25}\cos(2\pi/15)>1.16.
   \]

The counterexample survives the required coupling. For each of the two vacuum-input blocks the divided interaction changes the free state by at most \(2\gamma T/3\), by the same Duhamel argument employed in the manuscript. The change in their inner product is therefore at most
\[
4\gamma T/3=\pi/384.
\]
The discrepancy remains bounded away from zero, whereas the right side of (29) tends to zero.

There is also an endpoint defect for \(\ell=0\). The printed gap condition then permits \(g=0\), where the right side of (29) and the band projections used there are undefined.

**Fix.** Require that the entire displacement segment avoid all three centered-coordinate seams, with the additional recoil margin in \(z\). State the zero-shift identity separately. Reprove the estimate on this restricted domain.

This correction appears compatible with the subsequent applications. The intermediate region in Theorem 11 stays near the origin, and Theorem 12 already intends to remove boundary neighborhoods. The counterexample refutes the stated lemma without refuting those limiting conclusions.

### P0 — The summarized two-photon selection criterion omits a necessary apparatus restriction

**Files and location:** `main.tex`, abstract, Table 1 and Theorem 9. `pdf_text.txt`, §5.

The abstract characterizes the selection test as operating

> “on an emission-path-closed apparatus”

with universality equivalent to full column rank.

The theorem itself separately requires

> “(ii) momentum noncollision”

and explicitly imposes
\[
\#\{i:v_i=z\}=n_{\rm fresh}.
\]

The distinction changes the leading coefficient. Emission-path closure as defined in (i) forbids extraneous fresh vertices **out of the input space**. It does not forbid a second emission by an electron already occupying the spare mode.

A counterexample to the abbreviated claim uses two occupied modes of momenta \(+1,-1\), one spare mode of momentum zero, and fresh channels of recoil \(+1,-1\). Use a common spin and \(M=I_2\), with each initial mode emitting into the spare. Include all required paths and also permit the spare electron to emit a \(-1\) photon and return to momentum \(+1\).

Start in the normalized alternating state
\[
F=\frac{|+1,-1\rangle-|-1,+1\rangle}{\sqrt2}.
\]
The additional two-emission path returns the emitting electron to its original mode and produces one photon in each channel. Its two ordered electron writings give an alternating final matter state with unit norm in \(\Pi_2H^2F\). The associated contribution to the coefficient is \(1/4\), despite \(F+F^{\mathsf T}=0\).

The system can be finite, permutation invariant and momentum conserving. It satisfies the specified first-stage closure while violating noncollision.

**Fix.** Include both apparatus hypotheses in the abstract, summary table and synthesis. Alternatively, impose explicitly that every relevant fresh emission at either stage takes a previously occupied input mode into the spare mode. Preserve noncollision for the all-time null conclusion.

The full Theorem 9 is sound under its stated restrictions.

### P0 — Incorrect single-channel emission normalization

**Files and location:** `main.tex`, §4.1, immediately before equation (24). `pdf_text.txt`, p. 18.

The manuscript specifies

> “single-channel emission rate factor \(2\gamma^2=1/32768\)”.

For one of the four modes \(q\), the emission vertex from vacuum is
\[
\gamma \sigma_{x\text{ or }y}S_{-w_q}.
\]
The Pauli matrix and shift are unitary, and the creation factor is \(\sqrt1\). Consequently
\[
\lim_{t\to0}\frac{P_q(t)}{t^2}
=\gamma^2=\frac1{65536}
\]
for original motion, or an active undivided axial leg.

The proof of Theorem 10 correctly says

> “Within each channel \(q\) … the Pauli factor \(\sigma_{x,y}\) is unitary on spin”

and obtains the four-channel total \(4\gamma^2\). The corresponding engine implementation also uses one coefficient \(\gamma\) per channel.

The number \(2\gamma^2\) is the leading probability coefficient for two such channels combined. It is also the second derivative at zero of the single-channel probability, if that different convention is intended.

**Fix.** Replace the single-channel factor with \(\gamma^2\), or explicitly define a second-derivative convention. Add a per-mode short-time assertion in the engine. The subsequent Duhamel bounds already use the correct normalization.

### P1 — The local spectral estimates need a more explicit proof

**Files and location:** `main.tex`, §4.4, Lemma 3 and Theorem 11(2).

Two steps carry substantial weight.

First, the proof states

> “Differentiating \(\lambda_\sigma=\Tr(P_\sigma D)/\dim P_\sigma\) twice yields \(\|\nabla^2\alpha(q)\|\le4/g(q)\).”

The calculation supplying this particular operator-norm constant is absent. The componentwise bounds immediately preceding it do not establish that constant by themselves.

A less ambitious constant suffices. For the ordered phase write \(F=\cos\alpha\). Away from crossings,
\[
\nabla^2\alpha
=-\frac{\nabla^2F+F\,\nabla\alpha\,\nabla\alpha^{\mathsf T}}
{\sin\alpha}.
\]
Bounding the individual second derivatives of the explicit \(F\) by one and using \(\|\nabla\alpha\|\le\sqrt3\) gives a conservative \(12/g\) bound. For the divided phase the Hessian can be bounded directly from \(\alpha=|q|\).

Second, Theorem 11 infers the projection estimate from

> “\(\cos\alpha_{\rm ord}(q)=1-\frac12|q|^2+O(|q|^3)\)”.

A trace expansion controls eigenphases. Eigenprojections also depend on the spin axis. The required result follows by expanding the actual matrix:
\[
D_{\rm ord}(q)=I-iq\cdot\sigma+O(|q|^2).
\]
Its Pauli-vector component is \(q+O(|q|^2)\), so the normalized axis differs from \(q/|q|\) by \(O(|q|)\). Differentiating the smooth matrix expansion provides the corresponding gradient estimate.

**Fix.** Supply these arguments, state all derivative bounds away from crossings, and use conservative constants where their numerical values have no effect on the limit.

### P1 — The claimed common generator obscures the change of physical model in Part I

**Files and location:** `main.tex`, Introduction, §§2.3–2.4, opening of §4.

The Introduction describes results

> “that act on the same charged exchange generator.”

Part III begins

> “In the first two parts, the charged book ran under a single continuous-time generator \(H\).”

The absolute spectrum calculation actually introduces an

> “independent integrable interaction-picture linear drive \(f(t)\)”

and prescribes the source trajectory. The oscillator has an unbounded occupation ladder. Its prescribed current is external to the finite matter dynamics.

The distinction matters because the most physically recognizable result, the absolute radiation power, uses those additional assumptions. The manuscript correctly acknowledges the freedom of \(g\), but its account of the common mathematical construction is too strong.

**Fix.** Identify Part I's driven-source calculation as an auxiliary oscillator model and state exactly what is shared with the finite generator. A derivation of that model as a limit of the finite matter dynamics would support the stronger wording.

### P1 — The static point-charge energy requires a summation prescription

**Files and location:** `main.tex`, Theorem 3(3), §2.3.

The nonzero Gaussian-layer coefficients are correctly calculated. The expression
\[
E_{\rm stat}=\frac12\sum_{m\ne0}A_m|\rho_m|^2
\]
is divergent for point charges as an ordinary nonnegative series.

The qualification

> “apart from position-independent self-energy”

recognizes part of the issue. Removing that term still leaves a generally non-absolutely-convergent interaction Fourier series. The zero mode also requires treatment before integrating the periodic Gaussian layers.

**Fix.** Define a zero-mode-subtracted periodic Green function with a specified regularization, for example heat damping, subtract self-energies consistently, and restrict the finite interaction energy to distinct charge positions. The individual nonzero-mode matching argument survives.

### P1 — Input and output indices are insufficiently specified for complex couplings

**Files and location:** `main.tex`, §1.1, definition of \(H_{ab}\). `model/engine.py`, `build_rest_H`.

The text introduces a page \(a=(p,s,n)\) and subsequently writes \(H_{ab}\) with matrix entries indexed by \(s'_i,s_i\), without explicitly assigning the primed and unprimed configurations to the row and column.

The engine uses the convention
```python
H[i][j] += amp
H[j][i] += amp.conjugate()
```
where \(i\) is the emitted output and \(j\) is the input.

This convention matters for Theorem 9's complex \(M\). Reversing it conjugates the emission matrix acting on the input and can change which complex state is dark.

**Fix.** Define \(b=(p,s,n)\) as the input, \(a=(p',s',n')\) as the output, and \(H_{ab}=\langle a|H|b\rangle\). State whether quoted two-body amplitudes are total amplitudes or one ordered-pair contribution.

### P1 — Verification coverage and exact-arithmetic descriptions are overstated

**Files and location:** `pdf_text.txt`, §5. `README.md`. `check_paper.py`. `model/engine.py`.

The synthesis claims that the checker handles

> “every displayed fixed-decimal and scientific-notation table cell, Table 4 caption short-time ratio, fixture-derived prose number, and targeted equation/inequality substring”.

The tabulated output checks are extensive. Several broader claims fail inspection.

- `derived_prose` contains eleven selected fragments. It omits the two printed pushforward quadrature results, the two printed maximum method discrepancies, the calculated divided score \(0.264417\), and other fixture-derived values.
- Several prose checks search the entire TeX source for an unscoped number. Another occurrence can satisfy the check after the intended assertion changes.
- The provenance test requires one occurrence each of `\calc`, `\given`, and `\assumed` in the document body. The paragraph defining the tags already satisfies that condition. Individual mislabeling can escape detection.
- The paper and README describe exact integer-arithmetic aperture acceptance and overlap calculations. The taper uses floating-point coordinates, floating-point transmission weights and floating-point accumulation. The screen count is integer arithmetic, while its normalized overlap uses a floating-point square root.
- The controller test checks injectivity and inversion for the exact floor code. For perturbed codes it checks the coordinate range. It does not separately check inversion for each perturbation or enumerate every permitted shift within the stated translation tolerance.
- The spill identity is sampled on a finite set of complex values using floating-point arithmetic. Its exactness follows from algebra.
- The three evaluations of the weighted-overlap drift illustrate decay. They evaluate only the drift terms and omit \(\mathrm{loss}(u,R)\).

**Fix.** Narrow the descriptions to the actual checks or extend the checker. Store full-precision numerical results before final formatting, scope prose checks to specific claims, test removal or alteration of individual provenance tags, and use rational taper weights if integer-exact evaluation is claimed.

### P1 — The external-record example needs an explicit symmetry qualification

**Files and location:** `main.tex`, §3.2, paragraph following Remark 1.

The statement that orthogonal route records remove the interference term is correct after tracing out the record.

However, the two incoming parallel-spin writings are related by the very slot permutation imposed as a symmetry earlier. An apparatus that leaves those writings unchanged while assigning distinct spectator records cannot commute with that permutation when the spectator register is invariant under relabeling.

Indeed, if
\[
A|0,r\rangle=|0,r_0\rangle,\qquad
A|1,r\rangle=|1,r_1\rangle,
\]
and \(A\) commutes with the swap, then \(r_0=r_1\).

**Fix.** Explain what physical route degree of freedom is being recorded, how the swap acts on it, or explicitly admit a preparation operation outside the original class of name-blind operations.

### P1 — The static identification is only partially tested by the proposed measurements

**Files and location:** `main.tex`, §2.2.

The text says

> “Independent measurements of the \(1/r\) Coulomb potential … and large-distance clustering test this identification.”

The static measurement calibrates a product of the assumed response prefactor and the unknown entry-measure normalization. Changing the two-ordering prefactor can be compensated by rescaling \(C\). Clustering removes \(a_0\), independently of that degeneracy.

**Fix.** Distinguish calibration from an independent test of the ordered-response prescription. A separate measurement fixing the normalization of the dynamical response, together with the static potential, would test their proposed relationship.

### P2 — Several precision and presentation qualifications

**Files and locations:** `main.tex`, §§2.4, 3.2, 4.1, 4.3–4.4. `pdf_text.txt`, §5. `README.md`.

- The Table 2 remainder \(4|z|^{27}/27!\) is the amplitude remainder in the engine. Define \(z=(\omega/\Omega)\beta\mu\) and distinguish it from the propagated intensity error.
- The Table 4 numerical caption describes radiation on an interval. The code checks sampled times. State which assertion is numerical and which follows analytically.
- Theorem 6's description of differing \(O(t^2)\) corrections should distinguish amplitude corrections from the probability ratios used as examples. The latter can agree at a nonzero coupling.
- The assertion that ordered darkness holds “strictly at completed legs” is overly restrictive for a height-only detector. Unfinished \(x\)- and \(y\)-legs preserve vertical support as well. Unfinished \(z\)-legs are the identified problem.
- The reference to “a common scalar phase from the one-charge push” is unexplained in a model defined to have no pair term.
- The paper uses “pages,” “hands,” “charged book,” and “rank wall.” The first two are defined. More standard terminology would make the remaining model-specific language easier to interpret.
- The synthesis and README describe an archive of isolated referee reports and a revision log. These materials are absent from the supplied manifest. The manuscript's scientific conclusions do not require this publication-process discussion.

## 4. What is solid

### 4.1 Independent reconstruction of the light-cone normalization

Theorem 1 and the calculation in Theorem 2 check out.

Set
\[
a=\sqrt{x}e^{i\alpha},\qquad b=\sqrt{y}e^{i\beta}.
\]
Then
\[
d^2a\,d^2b=\frac14\,dx\,dy\,d\alpha\,d\beta.
\]

The momentum map gives \(K=x+y\), \(p_3=y-x\), and azimuth \(\beta-\alpha+\pi\). With \(\mu=p_3/K\),
\[
x=\frac K2(1-\mu),\qquad y=\frac K2(1+\mu).
\]
The absolute Jacobian is \(K/2\).

Integrating out the common phase yields
\[
\frac14(2\pi)\frac K2\,dK\,d\mu\,d\phi
=\frac{\pi}{4}\frac{d^3p}{K}.
\]
There is no extra factor for the antipodal partner. It is already included in the momentum integral. The omitted axes are null sets, and Tonelli applies under the theorem's nonnegative Borel hypothesis.

For the numerical test function, the right side becomes
\[
\frac{\pi^2}{2}
\left(\int_0^\infty K^3e^{-K}\,dK\right)
\left(\int_{-1}^1(1+\mu^2)\,d\mu\right)
=\frac{\pi^2}{2}\cdot6\cdot\frac83
=8\pi^2.
\]

The invariant-measure proof also works. The first-column completion has determinant one, and the extra complex coordinate transforms by a translation on each fiber. The lifted invariant measure is therefore proportional to the Lebesgue lift by Haar uniqueness. The zero-measure case is immediate separately. The origin is a fixed point and permits precisely an additional atom.

For the response,
\[
G_\epsilon-a_0=\frac{C\pi^2}{r^2+(\epsilon+it)^2}.
\]
Expanding the denominator gives
\[
-\Im(G_\epsilon-a_0)
=\frac{2C\pi^2\epsilon t}
{(r^2+\epsilon^2-t^2)^2+4\epsilon^2t^2}.
\]
The sign is positive for \(t>0\). Integrating the stated arctangent derivative gives
\[
2\int_0^\infty-\Im G_\epsilon\,dt
=\frac{2C\pi^2}{r}\arctan(r/\epsilon)
\longrightarrow \frac{C\pi^3}{r}.
\]

Thus \(C=\pi^{-3}\). Equal-time decay sets \(a_0=0\), and
\[
d\mu=\frac{d^3p}{4\pi^2K}.
\]

**Result:** Every Jacobian, sign and normalization factor in this calculation holds. The factor of two in the physical response integral remains an explicit identification.

### 4.2 Independent reconstruction of the pulse spectrum and power

Theorem 3's fourth probe uses the correct inner-product sign:
\[
\|v_1+iv_2\|^2
=2-2\Im\langle v_1,v_2\rangle.
\]
Together with the third probe it determines both parts of the off-diagonal Gram entry. The conclusion is an isometry onto a two-dimensional image. Uncoupled additional output directions remain possible.

The oscillator calculation gives
\[
\mathbb E[N_m]
=\frac{g}{2K_m}|J_\perp|^2.
\]
With \(g=4\pi/L_{\rm box}^3\) and \(\Delta=2\pi/L_{\rm box}\),
\[
\frac{g}{2K_m}=\frac{\Delta^3}{4\pi^2K_m}.
\]
Both polarizations have already been summed.

Using the laboratory charge conversion and transverse projection gives
\[
D=\frac{\kappa\omega(1-\mu^2)}
{4\pi^2\hbar c^3T}|A|^2.
\]

At resonance and broadside,
\[
A=QV\int_0^{2\pi/\Omega}\sin(\Omega t)e^{i\Omega t}\,dt
=\frac{i\pi QV}{\Omega}.
\]
This yields the printed \(D_*\), including the conversion \(2\pi D_*=q^2\beta^2/4\).

For the integrated power, introduce \(B=1-\mu\dot z/c\) and \(du=B\,dt\). Since \(|V|<c\), the substitution is regular. With \(h=Q\dot z/B\),
\[
\frac{dh}{du}
=\frac1B\frac{d}{dt}\left(\frac{Q\dot z}{B}\right)
=\frac{Q\ddot z}{B^3}.
\]
The zero extension of \(h\) is continuous and has square-integrable weak derivative. The endpoint jumps of \(h'\) do not create delta terms in that first derivative.

Positive-frequency Parseval therefore gives
\[
\int_0^\infty\omega^2|A|^2d\omega
=\pi Q^2\int_0^T\frac{\ddot z^2}{B^5}dt.
\]

For the angular integral, put \(v=(\mu-y)/(1-\mu y)\). Direct substitution gives
\[
\int_{-1}^1\frac{1-\mu^2}{(1-\mu y)^5}d\mu
=\frac1{(1-y^2)^3}\int_{-1}^1(1-v^2)(1+yv)\,dv
=\frac4{3(1-y^2)^3}.
\]
The azimuthal factor \(2\pi\), the Parseval factor \(\pi\), and the spectral prefactor \(1/(4\pi^2)\) give the required coefficient \(2/3\).

Finally, with \(b=1-\beta^2\),
\[
\int_0^{\pi/2}
\frac{\cos^2x}{(1-\beta^2\sin^2x)^3}dx
=\int_0^\infty\frac{1+w^2}{(1+bw^2)^3}dw
=\frac{\pi(3b+1)}{16b^{3/2}}.
\]
Consequently
\[
\overline P=
\frac{\kappa(QV\Omega)^2(4-3\beta^2)}
{12c^3(1-\beta^2)^{3/2}}.
\]

**Result:** The signs, angular factors, frequency convention, powers of \(c\), and low-speed limit hold. This is a conditional driven-source result.

### 4.3 Exchange interference and its short-time coefficients

I reconstructed the six-state block from the displayed pages. The relevant squared transfers are \(4,2,1\), and the corresponding total pair amplitudes are \(u/4,u/2,u\). The radiating pages have energy \(3/2\). The two emission edges have unit amplitudes.

The relabeling and mirror permutations give
\[
V_{21}=V_{30}=V_{20}.
\]
The even and odd blocks in equation (18) follow. The outgoing odd state decouples, although the incoming odd state couples to its photon state.

For the emission expansions, subtract the common matter diagonal within each block. The relevant matrix has the form
\[
A=\begin{pmatrix}
0&v&1\\
v&0&0\\
1&0&\delta
\end{pmatrix},
\]
where
\[
(v,\delta)=
\begin{cases}
(u,\frac12+\frac34u)&\text{even},\\
(0,\frac12-\frac34u)&\text{odd}.
\end{cases}
\]
Using \(A_{20}=1\), \((A^2)_{20}=\delta\), and \((A^3)_{20}=1+v^2+\delta^2\),
\[
(e^{-itA})_{20}
=-it-\frac{\delta t^2}{2}
+\frac{i(1+v^2+\delta^2)t^3}{6}+O(t^4).
\]
Hence
\[
\frac{P_{\rm emit}}{t^2}
=1-\left(\frac{1+v^2}{3}+\frac{\delta^2}{12}\right)t^2+O(t^4).
\]
At \(u=1\) the two coefficients are exactly \(51/64\) and \(65/192\). This agrees with the engine and fixtures. The difference between those correction coefficients at general \(u\) is \(u^2/3+u/8\), explaining the qualification in Section 3.

The mixture law also follows directly from orthogonality of the two invariant sectors:
\[
P_\parallel=w\,4|D|^2=2wI.
\]
The purity proof is valid for the full permitted projector family. It would require reconsideration for a smaller experimentally accessible measurement algebra.

### 4.4 Vacancy selection and the two-photon coefficient

The vacancy argument has a useful feature. Each relevant fiber has nonnegative excess, so a whole-state norm comparison cannot hide forbidden configurations through cancellation between fibers.

For \(k\) copies of an occupied mode paired with the vacancy, the mean output norm on that fiber is
\[
\frac12\left(\frac23+\frac43+2^k-2\right)|a|^2
=2^{k-1}|a|^2
\]
for \(k\ge2\). This eliminates repeats. For an occupied pair the remaining excess is precisely
\[
\frac23|a+b|^2.
\]
It forces the transposition relation. The four-slot counterexample is invariant under the two-mode determinant-one action, and its excess after adjoining the vacancy is one.

I also rederived the two-photon normalization. Write \(J=F+F^{\mathsf T}\) on a fixed final writing and \(A=MJM^{\mathsf T}\).

- The projected second-order time-evolution amplitude carries \(-t^2/2\).
- For distinct channels, the two possible assignments and two time orders give \(2A_{kj}\) in \(H^2F\).
- For a repeated channel, the second creation contributes \(\sqrt2\), giving \(\sqrt2A_{kk}\).
- There is one final Fock occupation for each unordered channel pair.

Therefore
\[
\lim_{t\to0}\frac{P_2(t)}{t^4}
=\frac14\left(4\sum_{k<j}|A_{kj}|^2+
2\sum_k|A_{kk}|^2\right)
=\frac12\|A\|_F^2
\]
per retained register and writing. The transpose, absence of conjugation in the two emission factors, bosonic ladder factor and factorial are all correct under the engine's input-output convention.

For an independent check of the complex example, the raw state in `model/engine.py` has squared norm \(1.04\). Direct multiplication before state normalization gives
\[
M_cJ_{\rm raw}M_c^{\mathsf T}
=\begin{pmatrix}
0.742+0.742i&-0.396+0.175i\\
-0.396+0.175i&0.476+0.990i
\end{pmatrix}.
\]
Its squared Frobenius norm is \(2.682686\). The normalized coefficient is
\[
\frac{2.682686}{2(1.04)}
=1.2897528846\ldots,
\]
in agreement with the fixture value \(1.28975288\).

Full column rank gives the necessary left inverse. Rank deficiency supplies a symmetric tensor power of a null vector. In the specific resting apparatus the dark product state is stationary because the zero-photon block vanishes and the first emission annihilates the state. The distinction between leading-order darkness and all-time stationarity is correctly made.

### 4.5 Uniform original-law separation

The proof of Theorem 10 withstands independent reconstruction.

The plateau contains at least \(4N^3\) sites, against total volume \(1728N^3\). Thus
\[
P_{\rm pass}\ge\frac1{432}.
\]

The normalized comparison slab has \(288N^3\) sites. Nonnegative transmission bounded by one gives
\[
\langle v,u\rangle
=\frac{\sum f}{\sqrt{A\,288N^3}}
\ge \sqrt{\frac{A}{288N^3}}
\ge\frac1{\sqrt{72}}>\frac1{10}.
\]

The free slab has only axial momenta. Its positive-spin evolution translates by exactly \(3N\) cells at \(T\), including the centered Fourier endpoint.

The four one-photon outputs of the vacuum interaction are orthogonal. Each has norm \(\gamma\), so the total interaction norm on the free trajectory is \(2\gamma\). Therefore
\[
\|U_{\rm orig}(T)v-w\|\le2\gamma T
=\frac{\pi}{256}<\frac1{64}.
\]
Unitarity and the slab overlap imply
\[
\Re\langle w,U_{\rm orig}(T)u\rangle
>\frac1{10}-\frac1{64}=\frac{27}{320}>\frac1{12}.
\]
Because the meter is one on the comparison output,
\[
P_{\rm orig}>\frac1{144},\qquad
P_{\rm pass}P_{\rm orig}>\frac1{62208}.
\]

Ordered motion has at most \(N\) completed vertical translations. The transverse legs preserve vertical support. The ordered ceiling is \(5a/2\), where both designated readers vanish.

**Result:** The separation, sign of the translation, overlap argument, occupation-cap uniformity and per-offer normalization hold. This result is independent of the defective high-frequency lemma.

### 4.6 Restricted continuum and preparation results

The following components are sound within their specified scopes.

- The entrywise identity \(H_z+H_x+H_y=3H_{\rm div}\) includes the correct factor for the light-number term.
- The Dyson estimate follows by bounding the eight creation/annihilation contributions on successively larger total-occupation subspaces. The \(r\)-fold product contributes at most \((8\gamma)^r\sqrt{r!}\), and the simplex volume supplies \(t^r/r!\). The cutoff evolutions agree through order \(K_1+1\). This establishes the claimed vacuum-input limit.
- For the weighted-overlap argument one can use the exact derivative
  \[
  \frac d{dt}\langle V,W\Psi\rangle
  =i\langle V,((H_{\rm div}-H_d)W+[H_d,W])\Psi\rangle.
  \]
  The three generator differences cancel at a common cycle reference state. Their variation across the cycle is controlled by the stated generous drift constants. The subsequent weighted-norm identity and factor \(4z\) are correct.
- For continuous envelopes, the chosen \(R(N)\) diverges and satisfies \(hR(N)^2\to0\). Approximation by a fixed trigonometric polynomial, together with convergence of the sampled squared errors as Riemann sums, controls the initial tail.
- The ordered eigenphase has the correct positive triple-sine sign for the specified \(z,x,y\) ordering. The four-cosine identity and the conservative velocity bound on the open momentum box are consistent.
- The lamp's total calibration tolerance is \(0.0009\). The score margins leave genuine room for smooth lower and upper envelopes.
- The compactness argument for bounded \(M\) is valid once the restricted weak limit is available. A nonzero finite trigonometric polynomial cannot vanish on the entire open momentum box. The resulting positive lower bound can depend badly on \(m\), as the theorem permits.
- Orthogonal site marks reduce the observable to a mixture of single-site launches. The phase translation argument for uniformity in the starting site is correct.
- The alternating-layer calculation uses a different observable and a different stopping time. Its ordered modulation symmetry, shift-variation bound, momentum-weight comparison and recoil estimate support the stated finite separation. It does not require Lemma 3.

The main outstanding task in the continuum analysis is to make the restricted spectral proof valid and explicit.

### 4.7 Reversible control, decision bounds and numerical consistency

The reversible translation and retained-register inverse are valid. The memory lower bound is the elementary dimension bound for a unitary embedding with the specified target degrees of freedom.

The spill identity expands correctly:
\[
9|U|^2+72|U-V|^2-8|V|^2=|9U-8V|^2.
\]
For \(b\le10^{-4}\), the resulting lower bound on the original hit probability exceeds \(1/125\).

The conditional statistical calculation also holds. The high-rate observed hit probability is at least \(0.8/125>1/160\). The low-rate observed hit probability is at most \(10^{-4}+1/2000<1/1200\). Applying the conditional generating-function bounds at \(r=1/2\) and \(r=2\) gives
\[
\Pr_{\rm high}(S<21)\le(2e^{-15/16})^{21},
\qquad
\Pr_{\rm low}(S\ge21)\le(e^{1/4}/2)^{21}.
\]
Both are below \(0.8^{21}\simeq0.00922337\). Independence is unnecessary under the specified conditional bounds. The manuscript supplies no finite operating threshold for the divided-law low-rate condition.

I compared the numerical entries of Tables 2–9 against the supplied fixture records. I found no definite displayed-cell discrepancy. In particular:

| Control | Fixture | Printed result | Assessment |
|---|---:|---:|---|
| Pushforward integral | 78.956835208715 | 78.95683521 | Agrees |
| Resonant \(30^\circ\) spectrum | 0.2335922094302881 | 0.233592 | Agrees |
| Maximum spectrum discrepancy | \(3.7097547\times10^{-12}\) | \(3.71\times10^{-12}\) | Agrees |
| \(P_{+,\parallel}\), \(u=1,t=0.5\) | 0.2113833516 | 0.211383 | Agrees |
| Rank-one bright coefficient at \(t=0.02\) | 31.943334 | 31.943334 | Agrees |
| Full-rank dark-input \(P_2(1)\) | 0.432878 | 0.432878 | Agrees |
| Coupled axial divided meter, \(N=4\) | \(10^{-8}\) | \(1\times10^{-8}\) | Agrees |
| Open-box sampled maximum | 0.39304512 | 0.393045 | Agrees |
| Unread-site separation constant | \(9.6213\times10^{-6}\) | \(9.6213\times10^{-6}\) | Agrees |

Some Table 9 differences are calculated before final display rounding. Subtracting two already-rounded printed cells need not reproduce the independently rounded difference. That is appropriate.

The engine uses only standard-library imports. Its matrix exponential, Hermiticity tests, unitarity residuals, independent block comparisons and FFT control are meaningful numerical checks. The supplied receipt agrees with the manifest's fixture and test-summary hash strings. The checker’s accumulation of 272 checks is consistent with its source.

The manuscript acknowledges the Kustaanheimo–Stiefel identity, driven-oscillator literature, classical radiation result, exchange interference, spin-statistics distinction, product formulas and quantum-walk weak limits. I found no clear instance of a standard result being falsely claimed as an original discovery. The visible citation numbers resolve to bibliography entries.

## 5. Confidence

Probabilities refer to the claims as delimited in Section 2. For an identification, I distinguish confidence in its logical status from confidence in its empirical validity.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Finite dynamics and underdetermination | 99.99% | Direct finite-matrix identities and explicit independent coupling parameter. |
| 2. Pushforward and conditional measure uniqueness | 99.9% | Independent Jacobian and response reconstruction agree. |
| 3. Physical identifications are additional inputs | 99.99% | They are explicitly introduced, and the finite counterexample demonstrates coupling freedom. No empirical probability for their realization can be inferred from these sources. |
| 4. Conditional spectrum and power | 99.8% | Independent derivation agrees through the final angular and trajectory integrals. |
| 5. Finite exchange contrast and mixtures | 99.9% | Exact block calculation and short-time coefficients agree with the fixtures. |
| 6. Vacancy and rank characterizations under the complete hypotheses | 99.8% | Fiber positivity, left-inverse argument and complex coefficient calculation check out. |
| 7. Uniform original-law separation | 99.9% | Exact support and vacuum perturbation bounds leave a positive margin. |
| 8. Controller and conditional decision result, including the eventual divided-rate bound | 97% | Finite inequalities and decision argument hold. The asymptotic component depends on repairing the spectral estimate. |
| 9. Vacuum limit and fixed-envelope norm convergence | 99% | Uniform Dyson tails and weighted-overlap cancellation provide independent support. |
| 10. Lemma 3 on its printed domain | 0% | Explicit counterexample with a nonvanishing discrepancy at the specified coupling. |
| 11. Preparation-dependent continuum and unread-record conclusions | 97% | The necessary local estimate appears recoverable, and the remaining geometric and compactness arguments are strong. The alternating-bit result has an independent proof. |
| 12. Numerical regeneration and complete stated coverage | 0% for the joint claim | Complete prose checking and exact-arithmetic descriptions are contradicted by source inspection. I assign 95% to successful numerical regeneration in the specified reference environment considered separately. |

**Work as a whole: 0%**, where this means the probability that all central mathematical assertions and verification claims are correct on their printed domains without revision. One explicit counterexample settles that conjunction. This number does not measure the fraction of the manuscript that is useful or correct.

## 6. What would change my mind

### Toward acceptance

1. Restrict Lemma 3 to blocks avoiding all relevant momentum seams, handle zero shift separately, and provide a complete local spectral proof with justified constants.
2. Carry those revised exclusions explicitly through Theorem 11, Theorem 12 and Proposition 3. Bound the discarded Fourier mass uniformly in the preparations actually considered.
3. Restore the noncollision or equivalent emission-vertex restriction wherever the two-photon selection theorem is summarized.
4. Correct the single-channel normalization and disambiguate the generator indices.
5. Define the periodic Coulomb regularization and clearly separate the externally driven oscillator calculation from finite charged-matter evolution.
6. Align the numerical coverage statements with the actual tests. Add a transverse wraparound regression case and a two-emission counterexample with an allowed spare-mode outgoing vertex.

These changes could support acceptance of the conditional mathematical results. An independent absolute radiation measurement and a calibrated apparatus implementing the proposed preparation and readout would be required to support stronger physical claims.

### Toward a more adverse assessment

- A counterexample to the repaired propagation estimate strictly inside a noncrossing momentum chart would put the shrinking-cube and site-mark results at serious risk.
- A nonalternating input with zero coefficient under a genuinely full-column-rank, path-closed and noncolliding apparatus would invalidate the rank characterization.
- Failure of an independent implementation to reproduce the tabulated finite-matrix or FFT outputs at their displayed precision would substantially reduce confidence in the numerical package.
- Evidence that the intended physical apparatus permits uncontrolled preparation records, extraneous fresh emission paths or faults exceeding the conditional assumptions would remove the proposed engineering guarantees in that apparatus.

## 7. Not checked

I read the supplied manifest, the available portion of `main.tex`, all of `pdf_text.txt`, `reproduce.py`, `check_paper.py`, `README.md`, `LICENSE`, `requirements.txt`, `REPRODUCE_RECEIPT.json`, `model/engine.py`, `model/fixtures.json`, `model/TESTS.txt`, and `tests/test_adversarial.py`.

The following could not be verified from the supplied material.

- **Complete TeX source.** The inline `main.tex` is explicitly truncated after 140000 characters. I used the extracted PDF text for the remaining synthesis and bibliography. The untruncated source is needed to check the complete TeX and its precise correspondence with the extracted document.
- **Execution and reproducibility.** No code execution was available. I could not regenerate floating-point outputs, run the mutation tests, establish actual byte equality, recompute file hashes, or test portability across Python and mathematical-library versions. An executable copy of the complete package and its reference environment would permit those checks.
- **Independent large-grid computation.** The supplied three-dimensional FFT illustrations use zero coupling, and the coupled axial controls use a uniform horizontal profile and \(K=0\). They do not directly simulate the fully interacting three-dimensional shrinking-cube or marked-source asymptotics. A separate implementation with increasing grid sizes and occupation caps would provide useful additional evidence.
- **Bibliographic accuracy and novelty.** The cited works themselves were unavailable. Their precise contents, priority, DOI resolution, and the extent of overlap with the dedicated photon manuscript could not be established.
- **Referee archive and presentation assets.** The advertised `referee/` directory, revision log, optional house-style file and rendered PDF were unavailable. I found no visible Lean or proof-assistant references and no explicit AI attribution in the supplied scientific text. No forbidden-brand list was supplied, so compliance with such a list cannot be certified.
- **Empirical interpretation.** No laboratory data, detector characterization, independent response normalization, physical realization of the vacancy filter, or engineering demonstration of the recoil apparatus was supplied. The physical identifications and fault assumptions remain experimentally unverified here.
