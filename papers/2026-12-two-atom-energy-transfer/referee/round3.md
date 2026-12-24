# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes the principal transfer, escape and uniform weak-coupling theorems for its specified mathematical models. The hydrogen calculation supports the existence of both transition matrix elements, conditional on the stated atomic and optical premises. The most important problem is that the argument concerning a persistent bound state does not establish the claimed failure of convergence of the receiver’s lower-level probability, although that claim can be established by a separate argument. I also found a small, definite factor error in the companion’s calculation of the bound-state contribution to the receiver’s upper-level probability. The numerical companion is useful for investigating these models, but the supplied material does not establish a practicable hydrogen device or a complete reproducible distribution.

## 2. Claims

I inspected `MANIFEST.txt`, `main.tex`, `pdf_text`, `README.md`, `reproduce.py`, `check_paper.py`, `model/engine.py`, `model/fixtures.py`, `model/fixtures.json`, `model/TESTS.txt`, `tests/test_engine.py` and `tests/test_guards.py`.

The common hypotheses for the line results are the specified one-excitation Hamiltonians, fixed sites, \(N\ge1\), \(D=N+1\), \(J>0\), \(0<\Delta<E\), and the initial upper excitation at A with B in its ground state and no photon. The manuscript takes \(2J<E-\Delta\) for positive photon frequencies. The mathematical propagation arguments themselves do not require that last inequality.

| # | Claim | Support | Location and assessment |
|---|---|---|---|
| 1 | The physical system can be idealized by the stated levels, supported sites, matched contacts, restricted modes and protected intermediate level. | ASSUMED | §§2, 7, 9. Explicitly admitted. Excitation-number conservation, suppression of other decay channels and matching carry substantial physical content. The Hamiltonian does not establish their realizability. |
| 2 | The open line has the exact Bessel propagator, positive initial currents, the quarter floor after \(2(N+2)/J\), and final receiver probability \(1/2\). | PROVED | Theorem 1 and Lemma 2, §3. All links must be unity and both arms unlimited. Strict signs hold for \(0<Jt\le1/2\). The proof is complete. Matching supplies the uniform chain structure, from which the conclusions follow. |
| 3 | A single weakened link gives the receiver share \(\kappa^2/(1+\kappa^2)\) in B’s arm and \(1/(1+\kappa^2)\) in A’s arm. Transmitted amplitudes have the asserted position independence. | PROVED | Theorem 3, §4. Exactly one defect, \(0\le\kappa\le1\), at \(m\ge D\) in B’s arm or the reflected position in A’s arm. All other links have strength one. The result includes a sealed contact. The definition of \(\rho\) is specific to this scattering problem. |
| 4 | Finite closed systems recur, and finite arms approximate the open line with the stated factorial error bound. | PROVED | Proposition 4, §4. Part 1 requires a fixed self-adjoint Hamiltonian on a finite-dimensional space and observables of norm at most one. Part 2 requires the open matched line cut after \(M\) red cells on each side, \(M\) a nonnegative integer, and \(x=Jt\ge0\). The comparison is with the restriction of the unlimited state. |
| 5 | Including the other transitions and frequency-dependent contacts preserves uniform-in-time proximity to the matched line for sufficiently weak coupling. The stated probability, energy and fixed-cut consequences follow. | PROVED | Theorem 5 and Corollary 6, §5. Fix \(N,E,\Delta\), real continuous \(r_{cd}\) on a common neighborhood of zero, \(r_{cc}(0)=1\), and a finite bound \(b\ge1\). Use open arms or one fixed mirror with \(\kappa<1\). Take \(2J\le y_0\). The comparison concerns the specified initial state. The positive floor requires open arms. The derivative assertion fixes \(x\in(0,1/2]\) and the cut before taking weak coupling. The energy identity and interaction bound hold throughout the stated contact domain. The proof supplies the claimed quantifiers. |
| 6 | A coupling threshold for each fixed cut need not work simultaneously for every cut. | ARGUED | §5 following Corollary 6 and `FarCuts` in `tests/test_engine.py`. The three rational examples demonstrate reversals at particular couplings. They do not establish the assertion about arbitrarily weak coupling. I obtain the missing general argument in Section 4 below. |
| 7 | The full model can support a persistent upper-level component, and its receiver \(2s\) probability need not converge. | ARGUED | §5, “A small bound part,” Eq. (21). The bound-state calculation is essentially sound for \(N=1\), constant \(r_{00}=r_{11}=1\), \(0<r_{01}<r_{10}\), open arms and sufficiently small \(J/\Delta\). Its implication for convergence of \(p^B_{2s}\) is missing. The companion’s exact upper-level contribution also needs correction. |
| 8 | In the delay network, B settles with positive stored probability exactly when its red exit is open. The stated delay, floor, resonant drainage and trapped-state example hold. | PROVED | Theorem 7 and following example, §6. The contacts are identical, \(P,R>0\), \(Q=1-2P-R\ge0\), \(s=\sin\theta\ne0\), \(c=\cos\theta\), positive integer delays and path lengths, unit-modulus phases, \(0\le\beta_i\le1\), zero prior histories and the stated initial excitation. Part 3 additionally requires \(Q>0\) or \(\beta_A<1\). Part 4 requires upper-level emptying in its definition of settling. These qualifications matter. |
| 9 | The two specified Dirac hydrogen currents are continuous and strictly positive throughout the stated range. | PROVED | Proposition 8, §7. Fixed Coulomb center, normalized listed states with the specified projections, axial circular polarization, local standing-wave profile \(\cos kz\), \(0<\alpha\le0.01\) and \(0<k\le0.01\). The angular reduction and moment bounds establish the result. |
| 10 | The currents determine the proposed contact ratios in a suitable host, and their weak-binding limit gives the quoted free-space branching ratio. | IDENTIFIED | §7, Eqs. (35)–(38). The contact identification assumes local mode normalization, wave number equal to frequency and constant effective volume within each band. The branching identification uses the stated dipole emission rule. The algebra checks. Measurements of the four contact strengths, their detuning dependence and the two partial emission rates would test these identifications. |
| 11 | Constant loss of the intermediate state leaves the stated finite retention window. | PROVED | §7, Eq. (39), conditional on the specified effective no-decay evolution \(H_0-i\Gamma\Pi/2\), irreversible loss into distinguishable external histories, \(\Gamma\ge0\), and the matched open line. A nonempty window for \(\Gamma>0\) additionally needs \(J\ge16(N+2)\Gamma\). The effective loss model is a physical premise. |
| 12 | Antisymmetrizing the two electrons leaves the specified dynamics and readings unchanged. | PROVED | Proposition 9, §8. Orthogonal one-electron site spaces, one electron per site, the stated shared photon space, bounded self-adjoint site-preserving one-electron dynamics, a field-only term, and bounded site-preserving observables summed symmetrically over electrons. The isometry and intertwining argument are complete. Orthogonality excludes exchange effects from orbital overlap by hypothesis. |

## 3. Problems

### P0 — The bound-state probability calculation omits one upper-level configuration

**Location:** `model/engine.py`, `bound_part()` return value, `check_paper.py`, `formulas().bound()`, `model/fixtures.json`, `bound.average`, and `main.tex` §5.

The manuscript defines atomic probabilities as probabilities of the level “whatever the state of the rest.” In the full space this gives

\[
p^B_{3p}=|\psi_{B;0}|^2+|\psi_{B;1}|^2.
\]

`FullHost.readings()` implements that definition correctly.

The bound-state routine constructs an unnormalized symmetric eigenvector with upper amplitudes \(1,v\) at each atom. Writing its squared norm as \(S\), it returns

```python
"weight": 1 / size, "average": 1 / size ** 2
```

The initial state overlaps the normalized eigenvector with amplitude \(1/\sqrt S\). The squared norm of that eigenvector’s B-upper projection is \((1+v^2)/S\). Consequently its diagonal contribution to the long-time average is

\[
\boxed{\frac{1+v^2}{S^2}},
\]

whereas the code calculates \(1/S^2\), the contribution from \(\ket{B;0}\) alone.

Using the fixture values,

\[
v=0.00270950938018,\qquad S^{-1}=0.00509587870086,
\]

the corrected result is approximately \(2.5968170\times10^{-5}\), compared with the recorded \(2.5967980\times10^{-5}\).

The manuscript’s rounded value \(2.6\times10^{-5}\) survives. The underlying observable is nevertheless calculated incorrectly, and the corresponding guard explicitly enforces the incorrect identity.

**Fix:** Multiply the returned average by \(1+v^2\), regenerate the fixture, and check the contribution against the full upper-level projector applied to the constructed eigenvector. Alternatively, relabel the existing quantity throughout as the contribution to \(\ket{B;0}\) specifically.

### P1 — The bound-state argument does not establish failure of convergence of the stated observable

**Location:** `main.tex` §5, immediately before and within “A small bound part.”

The manuscript says

> “Item 2 is a statement about limits superior, and it cannot be sharpened to an exact limit in general.”

The calculation that follows concludes

> “B’s \(3p\) amplitude contains a term that never decays.”

These are different propositions. A single persistent eigencomponent contributes a constant diagonal probability. It need not generate any persistent oscillation in \(p^B_{2s}\). In particular, the argument does not establish a nonzero interference term between distinct bound energies for the \(2s\) projector.

There is also no displayed derivation of the reduced determinant in Eq. (21). The companion supplies enough information to reconstruct it, which I do below.

**Fix:** Display the reduced equations and distinguish persistent upper-level occupation from failure of convergence of lower-level occupation. Supply a separate nonconvergence example. Section 4 gives one within the permitted contact class.

### P1 — The far-cut examples do not prove the stated quantifier

**Location:** `main.tex` §5 following Corollary 6, `tests/test_engine.py`, `FarCuts`, and `model/TESTS.txt`.

The manuscript says

> “one \(J_*\) serves any finite set of cuts, but it need not serve all of them.”

The companion tests three inverse couplings, \(50,90,110\). The test named `test_no_single_coupling_serves_every_cut` therefore does not by itself establish that every proposed positive threshold fails somewhere below it.

The distinction matters because the theorem is explicitly an asymptotic weak-coupling statement.

**Fix:** Give an infinite sequence of couplings tending to zero with a reversing cut for each coupling. The same quadratic contact used in the manuscript provides such a sequence, as shown in Section 4.

The nearby sentence about the derivative falling faster than any power should explicitly refer to the matched-line derivative. Continuity of arbitrary spectral contact functions does not itself imply such a spatial decay rate for their full-model contact vectors.

### P1 — The numerical reproduction package supplied here is incomplete

**Location:** `README.md`, `reproduce.py`, `MANIFEST.txt`.

The README advertises a from-scratch command that first verifies the distributed package. `read_package()` requires `SHA256SUMS`, `LICENSE` and `requirements.txt`. None is supplied inline. The room’s `MANIFEST.txt` is in a different format and is not accepted as that manifest. The extracted PDF text is also outside the script’s allowed package layout.

Consequently the advertised reproduction procedure cannot run against the supplied collection as distributed here.

This finding concerns the inline collection. I cannot establish whether the externally linked distribution has the missing files.

**Fix:** Supply the exact verification manifest and required ancillary files alongside the computational sources, or provide a documented reproduction mode for the scientific source subset.

### P1 — The numerical guards exercise narrower claims than the documentation suggests

**Location:** `README.md`, `check_paper.py`, `tests/test_engine.py`, `tests/test_guards.py`, `model/TESTS.txt`.

The comparison infrastructure is substantial, but several checks are weaker than their descriptions.

- The reader validates 81 keyed numerical entries. The integer-valued far-cut results in the manuscript have no such keys. Their separate physics tests do not check that the manuscript prints the corresponding integers.
- `tables()` checks the row name and ordered list of numerical keys. It does not parse the actual column boundaries containing those keys.
- The provenance check counts marks. It does not verify that a particular mark is attached to an appropriate claim.
- The fixed-cut guard checks selected currents and upper-level derivatives. It does not check all the level and energy derivatives named in Corollary 6(3).
- The delay-grid test compares a finite-time stored probability with an asymptotic lower bound. Stored probability includes light still on the return loop. A stronger test would compare the escaped probability directly or bound the remaining uncertainty using the internal weight.
- The guard for the late pulse integrates the actual pulse only over a finite interval. The integration of the analytical majorant is separate.
- The README’s statement that two mirrors introduce position dependence has no accompanying two-partial-mirror calculation in the supplied fixtures or tests.

The README appropriately acknowledges that numerical tests do not prove the theorems. Its descriptions should be equally precise about which numerical comparisons actually occur.

**Fix:** Bind the remaining reported numerical examples to their text, check table cells structurally, verify the omitted derivative observables, and compare asymptotic claims with certified residual weights where available.

### P1 — The public numerical functions admit inputs outside their mathematical guarantees

**Location:** `model/engine.py`, `Circuit.__init__()`, `circuit_floor()` and `FullHost.__init__()`.

For example,

```python
Circuit(0, .25, .25, 1)
```

is accepted. It has \(s=0\), so the initially excited atom cannot transfer anything. Yet `circuit_floor(0, .25, .25)` returns

\[
\frac{4}{289}>0.
\]

Theorem 7 correctly excludes this case. The numerical helper does not enforce the exclusion or document it in its own interface.

The circuit constructor also lacks the stated range checks for the return fractions and positive loop lengths. `FullHost` does not enforce its mirror-strength interval, although its propagator’s spectral enclosure uses the bounded-link model.

**Fix:** Validate the hypotheses of the bound-producing helpers and distinguish unrestricted exploratory parameters from the certified physical parameter range. Add negative-input tests for these cases.

This issue does not invalidate the supplied numerical examples, whose relevant parameters are admissible.

### P1 — The physical loss premise should specify the effective decay operator

**Location:** `main.tex` §7, “How long is lasting?”

The text assumes a constant rate per configuration and then writes

\[
H_{\rm eff}=H_0-i\Gamma\Pi/2.
\]

That operator is appropriate for the specified independent, irreversible loss model. Equal individual decay rates alone do not determine the off-diagonal entries of the decay operator when different configurations can couple coherently to a common environment.

The subsequent mathematical estimate is valid with the displayed effective Hamiltonian.

**Fix:** Explicitly include \(\sum_\nu L_\nu^\dagger L_\nu=\Gamma\Pi\), absence of coherent feedback and the treatment of escaped histories in the assumed loss model. Attach the assumption mark directly to those premises.

### P2 — Several physical and spectral qualifications should be more local

**Location:** `main.tex` abstract, §§4–5, 7 and 9, and `README.md`.

- The abstract’s “a weak fixed coupling stays uniformly close” should say “for each fixed separation, sufficiently weak coupling.” Theorem 5 explicitly permits \(J_*\) to depend on \(N\).
- The mirror’s returned fraction is a uniform-\(k\) average for the specified initial preparation and single weak bond. A general optical power reflectance need not have this interpretation.
- The bound-state decay factor \(g\) and reflection symmetry are most transparent in the real-hopping gauge. The finite eigenvector test restores the position-dependent phase \(i^n\). State the gauge again in the bound-state paragraph.
- “When neither has an exit the device is finite, and nothing settles” should be restricted to the reachable matched-line dynamics and a permanently changed reading. Finite systems can have stationary states and constant observables.
- The ratio \(5:32\) in the hydrogen branching discussion should explicitly be called the weak-binding frequency ratio.

### P2 — Provenance and remaining project references

**Location:** `main.tex` Table 5 and reproducibility subsection, `README.md`, `model/fixtures.json`, `check_paper.py`.

The external wavelengths in Table 5 are routed through `\val` and hardcoded comparison values in `TABULATED`. They are quoted external data, as the reproducibility paragraph correctly explains. The computation of the recoil-adjusted wavelengths uses the more precise proton mass ratio and energy-to-wavelength conversion supplied in the README and fixtures.

The presentation would be clearer with separate calculated and quoted entries, and with all numerical conversion inputs printed together. The `\val` mechanism currently covers both categories.

The README contains an explicit reference to an “independent automated referee” and a `referee` directory. The source also contains house-style and project-specific identifiers. These are identifiable project references. I found no Lean or proof-assistant claims in the scientific argument, no unexplained AI-generated proof language, and no supplied list against which to assess forbidden brand strings.

I found no unresolved internal citation key or missing internal equation reference in the supplied manuscript. External bibliographic accuracy remains unchecked.

## 4. What is solid

### 4.1 Independent derivation of the open-line result

Write

\[
\psi(t)=e^{-iEt}\sum_n u_n(x)\ket n,\qquad x=Jt.
\]

Taking the coefficient of \(\ket n\) in Eq. (1) gives

\[
u_n'=c_{n-1}u_{n-1}-c_nu_{n+1}.
\]

The two hopping signs are correct. With unit links,

\[
\frac{d}{dx}\mathcal J_n(2x)
=\mathcal J_{n-1}(2x)-\mathcal J_{n+1}(2x).
\]

The factor of two from the argument cancels the factor in the Bessel derivative identity. The initial value and normalization are correct, and the bounded generator gives uniqueness.

For real amplitudes define \(F_n=2u_nu_{n+1}\). Then

\[
(u_n^2)'=F_{n-1}-F_n,\qquad Q_n'=F_n.
\]

The alternating-series estimate in Eq. (5) makes every \(F_n\) with \(n\ge0\) positive on the specified interval. Furthermore,

\[
\frac{u_{D+1}}{u_{D-1}}
\le
\frac{x^2}{D(D+1)(1-x^2/D)}<1,
\]

so the upper-level probability at B initially increases. Reflection gives \(F_{-1}=-F_0\), hence

\[
E_A'=-(2E-\Delta)F_0<0.
\]

All signs agree with the manuscript.

For the late floor, let

\[
q_n=u_{n+1}^2-u_nu_{n+2},\qquad
b_n=u_0^2+2\sum_{k=1}^nu_k^2.
\]

The recurrence gives

\[
x(q_n-q_{n+1})=u_{n+1}u_{n+2}.
\]

Consequently

\[
\begin{aligned}
&x(q_{n+1}-q_n)+\tfrac14(b_{n+2}-b_n)\\
&=\tfrac12(u_{n+1}-u_{n+2})^2\ge0.
\end{aligned}
\]

The limiting value of \(xq_n+(b_n+b_{n+1})/4\) as \(n\to\infty\), for fixed \(x\), is \(1/2\). Thus \(xq_n\le1/2\). Eliminating \(u_{n+2}\) gives

\[
q_n\ge
\left(1-\frac{n+1}{2x}\right)(u_n^2+u_{n+1}^2).
\]

For \(x\ge n+1\), this proves Lemma 2.

Finally,

\[
b_D=\sum_{n=0}^{D-1}(u_n^2+u_{n+1}^2)+u_D^2
\le\frac{D+1}{x}.
\]

Therefore \(x\ge2(D+1)\) ensures

\[
p^B_{2s}=\frac{1-b_D}{2}\ge\frac14.
\]

The same estimate yields the limit \(1/2\). Every sign, index and numerical factor in this proof checks.

### 4.2 Independent derivation of the mirror share

Set \(q=\kappa^2<1\) and use the manuscript’s half-line solutions \(g_k\). The series

\[
v_k=\sum_{j\ge0}(-q)^jg_{k+2j}
\]

converges uniformly. Its derivative series also converges uniformly by the bounded derivative recurrence for \(g_k\).

Separating the first term gives

\[
v_k+qv_{k+2}=g_k.
\]

At the boundary,

\[
\begin{aligned}
v_1'
&=-g_2+\sum_{j\ge1}(-q)^j(g_{2j}-g_{2j+2})\\
&=-g_2-qv_2-(v_2-g_2)\\
&=-(1+q)v_2.
\end{aligned}
\]

The factor \(1+q\) is essential. For \(k\ge2\), \(v_k'=v_{k-1}-v_{k+1}\). Hence

\[
\frac{d}{dx}\left[v_1^2+(1+q)\sum_{k\ge2}v_k^2\right]=0.
\]

The initial value is one. The transmitted amplitudes in Eq. (11) give

\[
Q_m=q\sum_{k\ge m+2}v_k^2
=\frac{q}{1+q}(1-v_1^2)-q\sum_{k=2}^{m+1}v_k^2.
\]

Every fixed \(v_k\) decays by dominated convergence. The finitely many positions between B and the mirror also empty. Thus

\[
\lim p^B_{2s}=\frac{q}{1+q}.
\]

I checked the weak-link matching equations, including the contact case \(m=0\) used after reflection. Their signs agree with Eqs. (11)–(13).

Independently, the mean reflected probability from Eq. (6) is

\[
\frac1\pi\int_0^\pi
\frac{(1-q)^2}{(1-q)^2+4q\sin^2k}\,dk
=\frac{1-q}{1+q}.
\]

This follows by symmetry and the substitution \(u=\tan k\) on the first half interval. The open endpoint \(q=1\) follows directly. Therefore the conversion to \((1-\rho)/2\) is correct, including its factor of two.

### 4.3 The all-time comparison genuinely controls the long-time problem

Theorem 5 contains the strongest analytical result in the manuscript.

The emission Gram matrix has diagonal entries bounded by \(4b^2J^2\) and at most two cross-site entries of magnitude \(b^2J^2\) per row. The resulting estimate \(\|X\|\le\sqrt6\,bJ\) is valid, including the single-cell guide.

For a wrong emission,

\[
[Z,X_{cd}]=(d-c)\Delta X_{cd}.
\]

Multiplication by \(1/((c-d)\Delta)\) and antisymmetrization therefore give exactly

\[
[Z,R]=-(X_{\rm wr}+X_{\rm wr}^\dagger).
\]

The residual coefficient in Eq. (24) follows from

\[
(2+\tfrac52b+4)2b=12b+5b^2.
\]

The endpoint contributions give \(4bJ/\Delta\). The signs and constants check.

The late-time comparison avoids integrating the nonintegrable \(x^{-1/2}\) tail of the original open-line pulse. The inverse matched contact multiplier is well-defined for \(\delta\le1/10\), commutes with free propagation, and cancels absorption exactly on the matched photon configurations. The residual really is supported on the two upper-state amplitudes.

For the averaged initial state, translation invariance and the Bessel recurrence give

\[
|u_n-u_{n+4j}|
\le (2nj+4j^2)x^{-3/2}.
\]

Integrating the resulting two-site estimate gives

\[
2b\int_{x_1}^{\infty}4L(D+2L)x^{-3/2}\,dx
=16bL(D+2L)x_1^{-1/2}.
\]

The order of choices \(L\), then \(x_1\), then \(J_*\) closes the argument without circular dependence. For a fixed partial mirror, absolute integrability follows from the geometrically weighted half-line kernels.

No differentiability of the contact functions beyond the stated continuity is required. The result concerns convergence in state norm for the specified preparation, uniformly over time. It supplies no useful numerical coupling threshold for Table 4.

### 4.4 Independent completion of the far-cut claim

The three reported examples admit a useful generalization using the same equations. This argument is my reconstruction and is absent from the supplied manuscript.

Fix \(N=1\), \(x=1/10\), and take the quadratic red contact in §5. For an integer \(K\ge5\), choose

\[
q=(J/\Delta)^2=x^2/K^2.
\]

In the real-amplitude evolution the right red contact has coefficients \(1+q\) into position 3 and \(-q\) into position 5, exactly as implemented in `FarCuts`.

Let \(A\) be the free skew generator on the right half-line, with the red cells numbered from one. Since \(A^2e_1=e_3-e_1\), the contact vector is \((1-qA^2)e_1\). Duhamel’s formula gives, for \(j=n-2\),

\[
u_n(x)=\int_0^x[g_j(s)-qg_j''(s)]u_2(x-s)\,ds.
\]

For \(n\ge5\), the boundary terms in two integrations by parts vanish. Thus

\[
u_n(x)=\int_0^x g_{n-2}(s)
 [u_2(x-s)-q u_2''(x-s)]\,ds.
\]

The generator norm is bounded by \(2.1\). The parity of the graph and the unique two-step path to site 2 give

\[
\left|u_2(t)-t^2/2\right|\le 2.1^4t^4/24,\qquad
|u_2''(t)-1|\le 2.1^4t^2/2.
\]

Also the alternating series gives

\[
0\le\frac{s^{j-1}}{(j-1)!}-g_j(s)
\le\frac{s^{j-1}}{(j-1)!}\frac{s^2}{j+1}.
\]

Substitution and elementary integration yield

\[
\frac{n!}{x^n}u_n(x)=1-\frac{n(n-1)}{K^2}+R_n,
\]

with

\[
|R_n|\le
\frac{0.01}{n-1}\left(1+\frac{n(n-1)}{K^2}\right)
+0.194481\left(\frac1{(n+1)(n+2)}+\frac1{K^2}\right).
\]

At \(n=K,K+1\) this error is smaller than \(1/K\). The respective leading terms are \(1/K\) and \(-1/K\). Therefore

\[
u_K>0,\qquad u_{K+1}<0,\qquad Q_K'=2u_Ku_{K+1}<0.
\]

Only the ordinary nearest-neighbor link crosses this cut for \(K\ge5\).

This establishes reversing currents along a sequence \(J/\Delta=1/(10K)\to0\). It supplies the missing quantifier and independently supports the specific reversing cuts in the companion.

### 4.5 Bound-state calculation and a separate nonconvergence argument

For the manuscript’s \(N=1\) bound-state example, put \(L=\Delta/J\), \(a=r_{01}\), \(b=r_{10}\), and work in the real-hopping gauge.

Eliminating the photon amplitudes in the symmetric sector gives the matrix

\[
\begin{pmatrix}A&C\\C&B\end{pmatrix},
\]

where

\[
\begin{aligned}
A&=w-g(w)-b^2g(w+L)-2/w-a^2/(w-L),\\
B&=w-L-g(w-L)-b^2g(w)-1/(w-L)-2a^2/(w-2L),\\
C&=-a/(w-L).
\end{aligned}
\]

These are precisely the entries used by `bound_part()`. The factors of two arise from the guide states for which the two emission amplitudes add.

For \(2<w\le3\) and large \(L\),

\[
A-C^2/B
=w-g(w)-2/w-(b^2-a^2)/L+O(L^{-2}).
\]

Here \(B=-L+O(1)\), and \(C^2/B=O(L^{-3})\). The sign of the correction in Eq. (21) is correct. At the upper matched-band edge the leading three terms cancel. If \(b>a>0\), a root above the edge follows for sufficiently large \(L\). All the relevant red-arm factors then have magnitude less than one.

This verifies the existence mechanism. The average-probability correction in Section 3 still applies.

A separate example establishes the manuscript’s broader nonconvergence statement. Use the same quadratic red contact as in the far-cut example, with zero wrong transitions. In the real-hopping gauge the matched subspace is invariant. Write \(T\) for the dimensionless free red half-line adjacency operator and

\[
f=(I+qT^2)e_1=(1+q)e_1+qe_3,\qquad q>0.
\]

A symmetric bound state of energy \(w>2\) satisfies

\[
w=2/w+\langle f,(w-T)^{-1}f\rangle.
\]

At \(w\downarrow2\) the right side exceeds two. Indeed the boundary resolvent matrix element for \(e_1\) tends to one, and the added contact coefficients are positive. At infinity the right side tends to zero. It decreases strictly, so there is a unique symmetric root \(w_*>2\).

The graph is bipartite, including the length-three contacts. Multiplication by \((-1)^n\) produces a partner eigenstate at \(-w_*\). Both have nonzero overlap with the initial state.

On the receiver’s arm put \(v=(w_*-T)^{-1}f\), and let \(S\) alternate the signs by red-cell index. Since \(STS=-T\) and \(Sf=-f\),

\[
\langle v,Sv\rangle
=-\langle f,(w_*^2-T^2)^{-1}f\rangle<0.
\]

This is the unnormalized cross matrix element of the receiver’s \(2s\) projector between the two eigenstates.

The symmetric root is the largest spectral point. The antisymmetric equation lacks the positive \(2/w\) term, so it cannot give an equally large root. The remaining spectrum is separated from the two isolated extreme eigenvalues. Thus the probability has a nonzero oscillatory coefficient at the extreme difference frequency \(2w_*\), which the remaining spectral components cannot cancel.

Consequently \(p^B_{2s}\) need not converge, even for arbitrarily small positive \(J/\Delta\) in the allowed contact class. This establishes the broader claim by an argument different from the one printed.

### 4.6 Delay network, including exact resonance

Expanding the output squares in Eq. (29), the \(z\)-quadratic coefficient is \(2P+Q+R=1\), and the mixed term is \(2\operatorname{Re}(j^*z)\). The local rotation cancels these contributions exactly. The stored-probability formula correctly separates escaped weight from the last \(\ell_i\) returning amplitudes.

The first input at B is \(p\xi s\). Hence

\[
e_B'=-s^2P\xi,\qquad y_B=r(c-1)P\xi s.
\]

The first probabilities have exactly the printed powers of \(s,P,R\). Their independence from the returns follows from causality of the discrete delays.

For the lower bound,

\[
s(z+j)=e-ce'
\]

is exact. The weighted sum telescopes because \(|c|<1\), and \(\sum_{n\ge0}s^2c^{2n}=1\). The forward delay is absorbed by the B starting index, while the return to A introduces \(c^{2D}\). Eliminating the two weighted red outputs gives the manuscript’s determinant and numerator. The triangle bounds produce Eq. (32) with the correct squared factors.

At exact resonance the conservation law in the alternating variables follows directly from

\[
s(\mathsf e_{n+1}-\mathsf e_n)=-(1+c)\mathsf z_n,
\qquad
\mathsf y_n-\mathsf y_{n-\ell}=r\mathsf z_n.
\]

Multiplying the first relation by \(r\) and the second by \(1+c\) cancels the increments. The conserved expression starts at zero. Its limiting coefficient,

\[
(1-c)r^2+(1+c)\ell,
\]

is strictly positive. This resolves the resonant case without assuming a nonresonant denominator.

The sealed-device example also checks. Its standing-state norm squared is \(5/4\), its projection coefficient is \(2/5\), and the receiver probabilities are \((2/5)^2/4=1/25\) and \((2/5)^2/8=1/50\).

### 4.7 Hydrogen angular factor, normalization and branching ratio

The spin-lowering matrix contributes \(\sqrt2\), and the relevant coupled angular component contributes \(\sqrt{2/3}\). Their product is \(2/\sqrt3\). Integrating \(|Y_{11}|^2\) against the axial profile gives

\[
w(y)=\frac32\int_0^1(1-v^2)\cos(yv)\,dv.
\]

Its normalization is one and its quadratic lower correction is \(y^2/10\). The radial measure in Eq. (36) is consistent with the stated normalization of the radial functions.

The positive and negative moment contributions in the \(2s\) bound are used in the correct directions. Direct evaluation of the displayed conservative endpoint expression gives a value above \(4.7\). No sign reversal from the radial nodes has been overlooked.

The weak-binding limits can be reconstructed without numerical quadrature. At \(\alpha\to0\) and \(k=O(\alpha)\), the radial norms become

\[
\mathcal N_{1s}=\frac14,\qquad
\mathcal N_{2s}=32,\qquad
\mathcal N_{3p}=\frac{3^9}{2}.
\]

The limiting integrals of \(-F_dG_{3p}/\alpha\) are

\[
I_0=\frac{729}{128},\qquad
I_1=\frac{186624}{3125}.
\]

Inserting them into \(4I_d^2/(3\mathcal N_d\mathcal N_{3p})\) yields

\[
\frac9{512},\qquad \frac{147456}{9765625}.
\]

Therefore the stated dipole-rate prescription gives

\[
\frac5{32}\frac{147456}{9765625}\frac{512}{9}
=\frac{2^{18}}{5^9}=0.134217728.
\]

All normalization factors check. The physical emission prescription itself is externally sourced.

### 4.8 Numerical consistency and other results

I found no disagreement in the displayed rounded entries of Tables 2–5 against the supplied fixtures. Selected sensitive comparisons are as follows.

| Quantity | Fixture or independent calculation | Printed value |
|---|---:|---:|
| Open-line \(p^B_{2s}\), \(Jt=12\) | 0.420450830157 | 0.4205 |
| Open-line \(E_B/\Delta\), \(Jt=12\) | 0.451668502933 | 0.4517 |
| Initial tail at or beyond B | \(6.28196037\times10^{-8}\) | \(6.3\times10^{-8}\) |
| Cut-arm bound | \(2.65687666\times10^{-13}\) | \(<3\times10^{-13}\) |
| Mirror integration, \(\rho=1/4\) | 0.375153849650 | 0.3752 |
| Sealed mirror integration | 0.00008073074284 | 0.0001 |
| Full-model distance, \(\Delta/J=20\) | 0.140939255666 | 0.1409 |
| Full-model sampled minimum, \(\Delta/J=160\) | 0.420457725384 | 0.4205 |
| Open circuit floor | \(4/289\) | 0.0138 |
| Open circuit final stored probability | 0.0325398233825 | 0.0325 |
| Hydrogen retained fraction | 0.843748127844 | 0.8437 |
| Loss-window endpoint | 15.190181067 ms | 15.19 ms |
| Loss-window threshold coefficient | 131.664 | 132 |

The largest recorded full-model drift is approximately \(3.00\times10^{-13}\), consistent with the quoted ceiling. The rounded JSON samples do not retain enough digits to reconstruct that drift independently.

The Table 4 sample generation agrees with the stated \(80\times8\) grid. The extra reading at \(Jt=40\) is stored separately and does not enter the reported extrema. The manuscript properly qualifies those extrema as sampled values.

The finite-arm Duhamel estimate, effective-loss contraction estimate and antisymmetric isometry all check. The loss window follows from

\[
\|\psi_{\rm surviving}(t)-\psi_0(t)\|\le\Gamma t/2,
\]

followed by the projection-probability bound. The two-electron normalization \(1/\sqrt2\) is correct because the two ordered site sectors are orthogonal.

The manuscript expressly attributes the uniform-chain propagator, Bessel identities, scattering background, Dirac solutions and dipole-rate rule. I found no established textbook result deceptively claimed as an original discovery in the supplied text.

## 5. Confidence

These probabilities concern the truth of the scoped claims in Section 2. They distinguish the correctness of a conclusion from the completeness of the manuscript’s argument.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Model premises | 1.000 | They are explicitly stipulated as premises. This assigns no probability to successful physical construction. |
| 2. Open-line theorem | 0.999 | Independent derivation checks the propagator, current signs, decay lemma and floor. |
| 3. Single-mirror law | 0.999 | The transmitted solution and conserved weighted norm give the exact share. |
| 4. Finite-device results | 0.999 | Compactness and the two boundary-source integrals establish both statements. |
| 5. Uniform weak-coupling theorem and corollary | 0.995 | The early cancellation and integrable late comparison close the all-time estimate with the correct quantifiers. |
| 6. Failure of a common threshold for all cuts | 0.995 | The independent sequence of reversing cuts supplies the missing asymptotic argument. |
| 7. Persistent bound component and possible nonconvergence | 0.990 | The reduced determinant and independent two-eigenvalue construction support both qualitative claims. The exact fixture formula for the total upper-level contribution has probability 0 of being correct as labeled. |
| 8. Delay-network criterion | 0.998 | Conservation, the weighted-output argument and the resonant invariant check independently. |
| 9. Hydrogen-current positivity | 0.998 | Angular reduction, moment inequalities and normalization are consistent. |
| 10. Physical contact and branching identifications | 0.950 | The equations follow from the stipulated mode normalization and dipole rule. External experimental and bibliographic support was unavailable. |
| 11. Conditional decay window | 0.999 | The contraction argument is complete for the displayed effective loss evolution. |
| 12. Electron antisymmetry | 0.999 | Orthogonal invariant site sectors remove every exchange cross term under the stated hypotheses. |

**Work as a whole: 0.94.**

This is my probability that the central conditional scientific conclusions, including the qualitative auxiliary claims and the reported numerical precision, survive independent rederivation after the specific corrections identified here. It excludes the known erroneous exact fixture identity, any assertion of practical device feasibility and any presumption that the external references or executable distribution have been independently verified.

## 6. What would change my mind

### Toward unrestricted acceptance of the theoretical claims

- Incorporate explicit proofs of the far-cut quantifier and possible nonconvergence of \(p^B_{2s}\).
- Supply the reduced bound-state matrix, the normalization calculation and the corrected upper-level observable.
- State the effective loss operator as a physical premise.
- Reproduce the calculations from a complete distributed package and provide an independent comparison of the full-model evolution with a second numerical method.
- Demonstrate that all printed numerical claims and their provenance categories are checked at the scope described in the documentation.

### Toward rejection

- A counterexample within the actual hypotheses of Theorem 5 in which the state-norm error stays bounded away from zero along arbitrarily weak couplings.
- A failure of the claimed absorption cancellation on matched photon configurations, or a failure of the late comparison pulse to provide the stated integrable bound.
- A single-defect Hamiltonian satisfying Theorem 3 that retains a nonzero localized component or gives a different outgoing share.
- An admissible delay network violating the escape equivalence or its resonant conservation argument.
- An independently verified error in the angular selection or radial normalization that changes the hydrogen-current conclusion.

### Toward stronger engineering utility

A physically specified host would materially change the assessment. The useful evidence would include measured or independently derived blue and red contact rates, hopping rates, accessible bandwidths, mode profiles at both atoms, parasitic loss, spacing dependence, intermediate-state lifetime and the effect of additional atomic and photon channels.

A quantitative operating region satisfying these constraints simultaneously would allow evaluation of the proposed design rule. The present weak-coupling existence theorem does not supply that region.

## 7. Not checked

- **Execution.** The instructions permit only the inline texts. I did not execute Python, regenerate the fixtures, run the unit tests, compile the TeX or calculate file digests.
- **Complete numerical reproduction.** I inspected the algorithms, table values, fixture structure and representative plotted coordinates. I did not independently recompute every trajectory, all 966 plotted coordinates, every high-order Bessel sum or every rational test result.
- **Distribution integrity.** Verification requires the original distributed files, `SHA256SUMS` and the missing ancillary files.
- **PDF rendering.** The extracted text agrees with the manuscript on the principal statements and numerical tables. The original rendered PDF would be needed to check figure geometry, typography and visual equation placement.
- **External references.** I could not verify DOI resolution, the contents of the cited chapters and equation numbers, the external physical constants, tabulated wavelengths, published decay rates or the exact scope of the cited experimental demonstrations. The texts of those sources would be required.
- **Priority and novelty.** The supplied bibliography permits an assessment of attribution within the manuscript. It does not permit an independent literature search establishing novelty.
- **Physical implementation.** No host geometry, electromagnetic mode calculation, measured contact matrix, suppression mechanism or experimental transfer data were supplied. The probability of obtaining the assumed matched, protected hydrogen system cannot be determined from these sources.
- **Forbidden strings.** No authoritative list of forbidden identifiers was supplied. A categorical compliance finding on that point requires such a list.
