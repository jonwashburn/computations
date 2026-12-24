<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:17:05.806906+00:00, input_sha256=aa4602681c740d4c6b1c675779b148de334d29848246bf9228b46d222f98569e -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The contact-entropy identity, positive tensor expansion, restricted Lorentz-invariance classification, delay theorems and sharp-beam escape theorem are mathematically substantial, and their principal proofs withstand examination. The gravitational interpretation depends on a specified linear response, an independently supplied coupling and additional assumptions about radiation and quantum records. The most important scientific problem is the treatment of finite-width beams, where the prose goes beyond the established result and overlooks a stronger consequence of the manuscript's own premises. The companion implementation reproduces the structure of the calculations well, but its purported bound on the power-series error can incorrectly return zero. These findings warrant revision without discarding the main mathematical results.

## 2. Claims

The following assessment uses all the supplied source texts. The theorem numbers refer to the extracted paper.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Energy-weighted encounters give the proposed probability distribution over ray pairs. | IDENTIFIED | `main.tex` §2, Lemma 1, (4) | Normalization and marginals are proved for finite packets with common timelike total momentum. The encounter interpretation additionally requires equal stream densities, overlap regions and pairwise cross sections, followed by energy weighting. These conditions are disclosed. A calibrated experiment measuring the weighted pair frequencies would test the identification. |
| C2 | The sky-averaged squared signal equals the contact-entropy difference, reducing to \(4m^2h(p)\) for two rays. | PROVED | Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5 | Correct for finite lists of future null momenta with common total \(P\), \(P^2=m^2>0\), response (5), coherent amplitude summation, normalized solid-angle integration and natural logarithms. The two-ray result additionally assumes the stated unitary mixing. The response is an input. The entropy identity follows from it without circularity. |
| C3 | The signal has an exact positive tensor expansion, vanishes precisely for unchanged directional energy, and obeys a directional lower bound. | PROVED | Theorem 6, Proposition 7, (13)–(15) | Correct for finite balanced changes, Euclidean tensor norms and \(v=(1,\mathbf a)/\sqrt2\). The directional bound requires every other direction to have cosine at most \(1-g\), with \(0<g\le1\). The mathematical tail bound is correct. Its numerical implementation has a separate defect. |
| C4 | Lorentz invariance uniquely selects the logarithmic angular comparison up to scale and invisible affine terms. | PROVED | Theorem 8, (16)–(20) | Correct for continuous real \(F\) on \([0,1]\), the specified signed-energy quadratic form over all ordered pairs, and invariance for every balanced great-circle configuration under every perpendicular subluminal boost. This class restriction is essential and explicitly acknowledged. |
| C5 | The proposed signal measures linear gravitational memory, with the stated metric normalization and gain \(G_{\mathrm N}/c^5\). | IDENTIFIED | §§1, 3, 7.1, (5), (21) | The transverse-traceless contraction and flux conversion check algebraically. The physical response and radiation law are imported from the cited theory. A test would compare the angular dependence and absolute normalization of measured strain and radiated energy with independently measured source momenta. No such observation is supplied. |
| C6 | A finite-duration change has a minimum energy cost. A translated reversal produces an energy plateau and a signed-area identity. | PROVED | Proposition 9, Theorem 10, (21)–(23) | Correct under the expressly assumed quadratic energy law with \(G>0\). Proposition 9 requires an integrable rate supported within duration \(T>0\), with finite squared norm for finite cost. Theorem 10 uses a continuous, compactly supported real Hilbert-space rate and an identical sign-reversed translated copy. |
| C7 | The quantum record consists of positive-frequency quanta of energy \(\hbar\omega\) with a common underlying spectrum for every delay. | ASSUMED | §7.3, (24) | Explicitly assumed, including finite first moment of the common measure. The amplitude-composition argument motivates the cross relation. An ideal coherent-state interpretation is an additional conditional identification. Frequency-resolved measurements at multiple delays and vacuum-overlap measurements would test these premises. |
| C8 | Those premises fix the common spectrum, produce logarithmic count growth exactly when \(\Gamma>0\), and allow recovery from two delays. | PROVED | Theorem 11, Proposition 12, (25)–(28) | Correct under C6–C7 with \(\hbar>0\), using all delay energies. The logarithmic error estimate requires \(s_2>s_1>2T\). The recovery proposition separately requires positive \(\sigma\)-finite measures on \((0,\infty)\) satisfying the cross relation for all delays. Its moment conclusion needs the uniform moment bound. |
| C9 | A nonzero permanent change makes the mean number increase on every doubling beyond \(2T\). | ARGUED | §7.3, paragraph following Theorem 11 | False if “rises” is intended as a positive increment throughout that stated range. The proved asymptotic and absolute-error estimate survive. A counterexample appears below. |
| C10 | Every atomic launch energy must escape on its original null generator, giving the stated bound on energy that remains. | PROVED | Theorem 13, Corollary 14, Proposition 15, Appendix A | The proof is sound under the complete measure, causal-flux, signal, finite-cost and launch premises R1–R5. These are substantial physical assumptions. They imply the conclusion through a genuine estimate and do not contain the escape equality as an assumption. |
| C11 | The tension history has the prescribed signal and multipole cost. A single axis has infinite cost, uniform cones have the given cost, and a uniform launch can return completely. | PROVED | Proposition 16, §8.3, (35)–(40) | Correct for the specified source with \(M,D>0\), opposite fronts, constant strip tension and no escape. The multipole formula allows general angular probability measures and infinite values. The cone formula requires a uniform cap, with the zero-angle value understood by a limit. Complete uniform return is an existence result within the model. |
| C12 | Finite angular width generally guarantees finite return cost and leaves complete return of nonuniform beams open. | ARGUED | Abstract, §8.3, README | The uniform-cone calculation establishes a narrower statement. Finite width alone is insufficient for arbitrary angular measures. Furthermore, R1–R5 imply that complete return requires a uniform launch. Partial return of finite-width components remains possible. |

## 3. Problems

### P0 — The finite-width discussion exceeds the mathematical result

**Location:** `main.tex`, abstract, §8.3 following (40), §9. Corresponding passages in `pdf_text` and `README.md`.

The abstract says:

> “Energy launched in exactly sharp beams then escapes, while energy launched uniformly over all directions can return in full. Beams of finite width are not excluded.”

The stronger statement in §8.3 is:

> “A beam of finite width, however narrow, has a finite price, and Theorem 13 does not exclude its return.”

The actual closed-form result in Proposition 16 begins with a specific hypothesis:

> “If \(\rho\) is uniform on a cone of half-angle \(\alpha\le90^\circ\) ...”

There are two separate mathematical issues.

**First, finite angular width alone does not ensure finite price.**

Equation (36) establishes the criterion

\[
\sum_{\substack{l\ge2\\l\ {\rm even}}}
\frac{2l+1}{(l-1)(l+2)}R_l<\infty.
\]

Absence of atoms establishes \(R_l\to0\) along even degrees. That limit does not ensure convergence of this weighted series.

A counterexample can be constructed entirely within the paper's angular framework. Take a countable mixture of uniform caps about the same axis with weights \(w_j=2^{-j}\) and decreasing positive radii. The resulting probability measure is absolutely continuous and has nonzero angular width.

Write \(a_{lj}\) for the normalized Legendre coefficient of cap \(j\). Its axial multipole strength is

\[
R_l=\left(\sum_j w_j a_{lj}\right)^2.
\]

For each fixed positive cap radius, \(a_{lj}\to0\) as \(l\to\infty\). For each fixed finite set of degrees, these coefficients approach one as the radius shrinks.

Choose successive disjoint blocks of even degrees as follows.

1. Start block \(j\) sufficiently late that the combined contribution from the previously chosen caps has modulus less than \(w_j/4\).
2. End the block sufficiently late that the sum of \(1/l\) across the block exceeds \(4^j\).
3. Choose cap \(j\) and all subsequent caps sufficiently narrow that their coefficients are at least \(1/2\) throughout this block.

The coefficient of the mixture throughout block \(j\) is at least \(w_j/4\). Its squared coefficient is at least \(4^{-j}/16\). Each block therefore makes a contribution bounded below by a positive constant to (36), and the total diverges.

This is a finite-width, atom-free angular distribution with infinite price in the tension family.

**Second, the premises already exclude complete return of any nonuniform launch.**

This stronger result does not require the tension construction.

Suppose \(\ell=0\). Positivity gives \(\lambda=0\), and conservation gives \(P'=P=(M,0)\). Take a spatial linear test function \(\psi=\mathbf b\cdot\mathbf x\) and a spatial covector \(b'\) in (30). Both endpoint contributions vanish, giving

\[
\int_{\mathcal J}\Theta(d\psi,b')=0.
\]

By linearity this gives, for the complex transverse covector \(w\),

\[
\int_{\mathcal J}\Theta(w,w)=0.
\]

By R3 and the support of \(\Theta\),

\[
\int_0^{k_{\mathbf n}(x_{\mathrm f})}X(u,\mathbf n)\,du=0
\]

for almost every viewing direction. R4 with \(G>0\) forces \(\partial_uX=0\) almost everywhere. Absolute continuity makes \(X\) constant along almost every sightline. The interval has strictly positive length, so that constant must be zero.

Consequently R5 implies

\[
\int\kappa(\mathbf n,\mathbf v)\,d\mu(\mathbf v)=0
\]

almost everywhere.

Fix any axis \(\mathbf p\), average the real part around its rings, and apply Lemma 2. The mass and zero-momentum conditions in R5 give

\[
\int(\mathbf p\cdot\mathbf v-z)_+\,d\mu(\mathbf v)
=\frac M4(1-z)^2.
\]

The identity initially holds for almost every \(z\in(-1,1)\), then for every such \(z\) by continuity. Differentiation determines the distribution of every projection \(\mathbf p\cdot\mathbf v\) as uniform on \([-1,1]\) with density \(M/2\). These projection distributions determine the measure, for example through all polynomial moments. Thus \(\mu\) is uniform on the sphere.

The manuscript correctly says that the zero-escape members of its tension family satisfy R4 only at zero cost. The same restriction extends to every history satisfying R1–R5.

**Fix:** Replace the general finite-width assertion with the exact multipole criterion and the uniform-cap example. Add the complete-return result just derived. Distinguish complete return from returning some energy while allowing other energy to escape. The latter remains possible for suitable nonuniform diffuse launches.

### P0 — The advertised numerical tail-error bound can be false

**Location:** `engine.py`, `net_directions`, `direction_energy_square`, `tail_error_bound`. `README.md`, arithmetic limitations. `test_model.py`, `test_error_of_the_tail`.

The mathematical bound in (14) uses genuinely distinct directions. The implementation merges directions whenever

```python
1 - cosine(p, g[0]) < 1e-12
```

and subsequently treats their signed energies as belonging to precisely the same direction.

Consider two opposed unit-energy rays turned through a small nonzero angle with

\[
p=2^{-42},\qquad \cos\theta=1-2p.
\]

The change is balanced. The incoming and corresponding outgoing directions differ, but their cosine deficit is below the grouping threshold.

With exactly equal input energies, the grouping routine cancels both pairs of rays. It reports zero for the estimated diagonal tail and zero for the error bound.

The exact moment distance is

\[
\|\Delta M_n\|^2
=4\left[1-(1-p)^n-p^n\right]>0,\qquad n\ge2.
\]

Every omitted term is positive. The asserted zero error bound is therefore false for every finite truncation degree.

This is a defect in the software's mathematical guarantee. Equation (14) itself is sound.

The existing tail tests stop at \(p=10^{-6}\), well away from this grouping regime. Their additive tolerance of \(10^{-9}\) would also conceal errors in sufficiently small signals.

**Fix:** Keep distinct directions separate when constructing a guaranteed bound, or include a rigorous allowance for the merging error. A conservative implementation may retain all ray labels, including duplicate directions, and bound the corresponding off-diagonal terms. Add small-turn tests using scale-sensitive error comparisons.

### P0 — The claim of increasing counts at every stated doubling is false

**Location:** `main.tex` §7.3 immediately after (27), also `pdf_text`.

The text says:

> “By (26) the mean number of quanta rises from \(s\) to \(2s\) by \(\frac{2G\Gamma}{\pi\hbar}\ln2\), up to an error of at most \(4Gc_2/(3\pi\hbar s^2)\) for \(s>2T\).”

The numerical error estimate is correct. Its error can exceed the positive leading term.

Here is a counterexample to the positive-increment reading. Let \(g\) be the unit-area tent of §7.4 supported on \([0,1]\), let \(X_0\) have unit norm, and take

\[
f(u)=[g(u)-0.9g(u-2)]X_0.
\]

Then \(T=3\) and \(\Gamma=0.01>0\). Let \(B\) denote the autocorrelation of \(g\), so \(B\ge0\) and its support is \([-1,1]\).

The autocorrelation of \(f\) is

\[
C(v)=1.81B(v)-0.9B(v-2)-0.9B(v+2).
\]

Substitution into the exact derivative formula (27) gives

\[
\frac{\pi\hbar}{2G}N'(s)
=\int_{-1}^{1}\frac{B(v)}{s-v}
\left[0.01-\frac{7.2}{(s-v)^2-4}\right]dv .
\]

For \(7\le s\le14\), one has \(6\le s-v\le15\). The bracket is strictly negative since

\[
\frac{7.2}{15^2-4}>0.01.
\]

Therefore \(N(14)<N(7)\), despite \(7>2T\) and \(\Gamma>0\).

The heading “The distinction keeps growing” is also potentially misleading for such profiles.

**Fix:** Say that the doubling increment *equals* the stated leading term plus a bounded error. Eventual positivity follows from the estimate for each fixed profile with \(\Gamma>0\). A nonnegative autocorrelation provides a sufficient condition for monotonicity beyond \(T\).

Theorem 11 itself remains correct.

### P1 — Numerical stability of the determinant implementation is overstated

**Location:** `engine.py`, `crossing`, `gamma_from_pairs`. `README.md`, arithmetic limitations.

The README says that the four-momentum calculation loses digits for nearly parallel rays and that `gamma_from_pairs` “does not.” The latter routine is generally better conditioned, but its determinant can still suffer catastrophic cancellation.

For a binary64 example choose \(\epsilon=2^{-28}\) and the exactly representable rows

\[
r=(1,1+\epsilon),\qquad
s=(1-\epsilon,1).
\]

The determinant is

\[
1-(1+\epsilon)(1-\epsilon)=\epsilon^2,
\]

and the common two-ray mass squared is \(\epsilon^4>0\).

The ordinary rounded product \((1+\epsilon)(1-\epsilon)\) is one in binary64 arithmetic. The implementation therefore obtains zero for the determinant and can reject a genuinely timelike packet.

The existing nearly parallel test uses rows in which one of the determinant products vanishes. It does not exercise cancellation between two large products.

A related problem is that the balance test uses a tolerance proportional to total energy even when invariant mass squared is extremely small. A packet pair can pass this tolerance while their normalized crossing tables differ substantially from probability distributions.

**Fix:** Qualify the stability claim, add cancellation-sensitive tests, and provide higher-precision or compensated determinant evaluation where numerical guarantees are needed. Check the normalization of the resulting crossing tables in ill-conditioned cases.

### P1 — The numerical response suppresses a finite cap without documenting the approximation

**Location:** `engine.py`, `ray_signal`.

The manuscript assigns zero at exact coincidence, a set of zero solid angle. The implementation returns zero throughout

```python
if 1 - x < 1e-14:
    return 0j
```

For a ray at an angle of approximately \(10^{-7}\) radians from the viewing direction, the exact response modulus is nearly two. The routine can return zero.

The impact on the supplied moderate-resolution sky averages is expected to be small. The routine nevertheless implements a pointwise response different from (5), which matters for close-direction and concentrated-beam calculations.

**Fix:** Evaluate the equivalent expression

\[
\kappa=(1+\mathbf n\cdot\mathbf a)
\frac{w^2}{|w|^2}
\]

where the transverse projection is nonzero, with explicit handling of degeneracies. Document any remaining angular cutoff and test near-coincident directions.

### P1 — The proposed measurement of the gain needs an additional endpoint condition

**Location:** `main.tex` §§7.1, 7.2 and 9, (41).

The manuscript correctly states in §7.1 that

> “\(f\) is the rate of the sum of all contributions, including whatever does the turning.”

Section 9 then says:

> “The denominator is fixed by the directions and energies of the light before and after.”

The area theorem measures

\[
G\left\|\int f_{\rm total}\,du\right\|^2.
\]

If the apparatus has an additional permanent signal \(Y\), the proposed estimator using only light returns

\[
G_{\rm inferred}
=G\frac{\|X_{\rm light}+Y\|^2}{\|X_{\rm light}\|^2}.
\]

Balance of the light rays does not eliminate \(Y\). An apparatus may have no additional endpoint signal even while contributing to the transient rate, in which case the proposed formula works.

**Fix:** State explicitly that (41), when evaluated from the light alone, requires the apparatus and every other source contribution to have zero net endpoint signal, or requires their contributions to be independently incorporated. This condition matters for interpreting the laboratory bound as well.

### P1 — The supplied reproduction package cannot pass its own initial integrity check

**Location:** `SHA256SUMS`, `MANIFEST.txt`, `reproduce.py`, `README.md`.

Two files required by `SHA256SUMS` have no supplied source:

- `referee/CHANGELOG_REFEREE.md`
- `referee/round1.md`

The `manifest()` function reads and hashes every listed file before copying or calculating anything. It will fail if either file is absent.

The inline source names are also flattened relative to the `model/` and `tests/` paths required by the reproduction script. Those directories can be reconstructed from the README and checksum list. The two absent files cannot be reconstructed from this material.

This is a defect in the supplied reproduction bundle. I cannot establish whether a separate public release has the same defect.

**Fix:** Supply a complete calculation-only checksum manifest for the referee package, or include every listed file. The scientific calculation should be reproducible without external referee correspondence.

### P1 — The manuscript checker verifies selected fragments and misses some material alterations

**Location:** `check_paper.py`, `FORMULAS`, `check`, `test_mutations.py`, README.

The README says:

> “Ten displayed formulas must appear exactly as typed in the program, where each is also written in Python and evaluated.”

Several entries are fragments. The “growth rate” check matches the bracket

\[
\left[\frac{\Gamma}{s}
+\int C(v)\frac{v^2}{s(s^2-v^2)}\,dv\right]
\]

while omitting its physical prefactor. Changing the external prefactor in (27) would leave that check intact. Similarly, the delay-constant entry omits the prefactor of (29).

The curve checks recompute ordinates at the abscissas found in the manuscript and require minimum point counts. They do not verify the full intended abscissa sequence or its ordering.

The gain check also shares `deficit_area()` on both sides, reducing its independence.

These limitations coexist with genuinely useful numerical and mutation tests. The supplied checker does not establish full formula-level consistency.

**Fix:** Narrow the stated checking guarantee to the actual fragments, or verify complete expressions including prefactors and the complete coordinate sequences. Add mutations of external factors and reordered or deleted curve points.

### P1 — The physical scope of the abstract should match the conditional mathematics

**Location:** `main.tex` abstract and §§1, 7.1, 8.1. `README.md` opening.

The abstract opens with:

> “Any such change leaves a permanent mark in the gravitational signal far away.”

The paper later states:

> “Using it here as the reading of a ray is [Assumed].”

and:

> “We do not derive \(G\), and we do not derive the law that relates a source to its signal.”

The proved result concerns the specified additive response, with nonzero sky-averaged norm when the balanced angular energy distribution changes. A general physical statement also requires control of other sources and of the relevant gravitational approximation.

The abstract's entropy formula additionally needs the timelike-total condition \(m^2>0\). A completely parallel packet has no normalized table (4).

The abstract's sharp-beam result does mention the all-scale law, which is appropriate. Its physical force depends critically on that premise. The low-frequency calculation cannot independently justify the arbitrarily short-time response assumed in R4.

**Fix:** Introduce the linear-response restriction, normalized observable and timelike-total domain in the abstract. State explicitly that the escape result is conditional on the causal source model and its all-scale finite-cost condition.

### P2 — Fourier regularity should be stated at the first spectral-limit assertion

**Location:** `main.tex` §7.1, paragraph before Proposition 9.

“By Parseval” alone does not supply continuity of a Fourier transform at zero for an arbitrary finite-energy rate. A straightforward sufficient assumption is

\[
f\in L^1(\mathbb R;\mathcal H)\cap L^2(\mathbb R;\mathcal H).
\]

The compact-support and continuity hypotheses introduced in §7.2 are more than sufficient. There is no corresponding gap in Theorem 11.

**Fix:** State these sufficient assumptions when first introducing the zero-frequency limit, and specify the one-sided angular-frequency convention.

### P2 — Several numerical descriptions use stronger language than the implementation warrants

**Location:** `main.tex`, Table 2 caption, Figure 2 caption, laboratory example. `engine.py`, `log_potential`. `results.py`, `example_table`.

- The powers column adds \(4\Sigma/N\), omitting the residual \(\epsilon_N\) in (14). The caption says it “adds the tail.”
- The plotted count is described as drawn from exact formulas. `log_potential` switches to a truncated asymptotic expansion above its numerical threshold. This is a sensible numerical choice at the printed precision.
- The laboratory lower bound is printed as “at least \(3.06\times10^{-31}\) J,” while the stored bound is \(3.0566636526764764\times10^{-31}\) J. The displayed number is correctly rounded, but rounding upward is inappropriate for a literal guaranteed lower bound.

**Fix:** Say “leading tail correction,” disclose the large-delay evaluation method, and use an approximate inequality or downward rounding for guaranteed numerical bounds.

### P2 — Source-package presentation and terminology

**Location:** `main.tex` §2 and PDF metadata, `recognitionphysics-paper.sty`, `pdf_text`, README.

The manuscript contains the program-specific sentence beginning “In Exchange Physics such a pair is the comparison held by two participants,” together with the corresponding metadata keyword. Its status as motivation is explicit, and the mathematics does not depend on it. The phrase “comparison held by two participants” is undefined within this paper.

The supplied style file inserts “Reading copy” on the title page, as promised by the README. That text does not appear in the supplied PDF extraction. This merits a build-provenance check, although extraction loss remains possible.

I found no Lean, proof-assistant or AI-generation references in the manuscript. The numerical verification markers and software descriptions are deliberate, intelligible parts of the package. No forbidden-string list was supplied against which to enforce a branding restriction.

**Fix:** Remove or define the unnecessary program-specific terminology and establish which style produced the supplied PDF.

## 4. What is solid

### 4.1 Independent derivation of the angular kernel and entropy identity

I reworked the principal calculation from the specified ray response.

Let \(z=\mathbf n\cdot\mathbf p\), \(x=\mathbf p\cdot\mathbf a\), and \(y=\mathbf n\cdot\mathbf a\). With the first transverse axis chosen along the projection of \(\mathbf p\),

\[
\mathbf b\cdot\mathbf a
=\frac{x-zy}{\sqrt{1-z^2}}.
\]

The transverse decomposition gives

\[
\Re\kappa
=\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Using \(x-zy=(x-z)+z(1-y)\), the ring average becomes

\[
\frac{2|x-z|+4z(x-z)+2z^2(1-zx)}
{1-z^2}-(1+zx).
\]

The key denominator average is \(1/|x-z|\) when \(x\ne z\). At \(x=z\), the potentially divergent term has identically zero coefficient after expansion, and the original bounded response is integrable. There is no missing singular contribution.

Simplification gives

\[
\mathcal R(z,x)=
\frac{4(x-z)_+}{1-z^2}
-\frac{(1-z)[1+(2+z)x]}{1+z}.
\]

For a first ray in direction \(\mathbf p\), its response is real and equal to \(1+z\). Thus

\[
\Lambda(x)=
2\int_{-1}^{x}\frac{x-z}{1-z}\,dz
-\frac12\int_{-1}^{1}(1-z)(1+2x+zx)\,dz.
\]

The two elementary integrals, before their external factors, are

\[
1+x+(1-x)\ln\frac{1-x}{2},
\qquad
2+\frac{10}{3}x.
\]

Consequently,

\[
\boxed{\Lambda(x)=1+\frac{x}{3}
+2(1-x)\ln\frac{1-x}{2}}.
\]

The diagonal value \(4/3\) also follows directly from averaging \((1+z)^2\). The antipodal value is \(2/3\). Both checks agree with Table 1 and the code.

Now expand the squared total signal over ordered signed pairs. The affine part is

\[
\left(\sum_i e_i\right)^2
+\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]

Writing \(e_i=\varepsilon_i E_i\), the surviving expression is

\[
2\sum_{ij}\varepsilon_i\varepsilon_j
(k_i\cdot k_j)\ln\frac{1-x_{ij}}2.
\]

For positive products,

\[
\ln\frac{1-x_{ij}}2
=\ln\frac{k_i\cdot k_j}{m^2}
-\ln\frac{E_i}m-\ln\frac{E_j}m-\ln2.
\]

The last three terms cancel through

\[
\sum_j\varepsilon_j(k_i\cdot k_j)=0.
\]

Zero products contribute their continuous zero limit. Dividing the remaining products by \(m^2\), the two same-packet blocks contribute negative entropies, and each mixed block contributes positive entropy.

This yields exactly

\[
\boxed{\Gamma=2m^2[2S(A,B)-S(A,A)-S(B,B)]}.
\]

For two rays, each internal table has two nonzero entries \(1/2\). The mixed table has entries \(p/2,(1-p)/2,(1-p)/2,p/2\). Its entropy is \(\ln2+h(p)\), giving

\[
\boxed{\Gamma=4m^2h(p)}.
\]

**Every sign, ordered-pair factor, logarithmic normalization and solid-angle factor checks.**

### 4.2 Positive expansion, separation and visible-direction bound

With \(t=(1+x)/2\), the kernel's logarithmic component becomes

\[
4(1-t)\ln(1-t)
=4\left[-t+\sum_{n=2}^\infty\frac{t^n}{n(n-1)}\right].
\]

The series is uniformly convergent on the closed interval by comparison with the summable coefficient sequence. The affine contribution vanishes under balance.

Since

\[
(v_i\cdot v_j)^n
=\langle v_i^{\otimes n},v_j^{\otimes n}\rangle,
\]

the result is precisely (13). The fixed first component of \(v_i\) allows the degree-\(n\) tensor to encode every angular monomial of degree at most \(n\), including lower degrees. Polynomial interpolation over a finite set of directions then proves the exact null-space characterization.

For an isolated net energy \(\delta\), the cap ring mean is \(4\delta/(1+z)\). Squaring and integrating gives

\[
8\delta^2\int_{1-g}^1\frac{dz}{(1+z)^2}
=\frac{4\delta^2g}{2-g}.
\]

This verifies (15), including its numerical factor.

Equation (14) follows by separating the genuinely diagonal terms and using \(t^n\le t^{N+1}\) on the remaining tail. The problem identified in §3 concerns the floating-point grouping routine.

### 4.3 Independent check of the Lorentz-invariance classification

For the specified perpendicular boost, energies acquire the common factor \(\gamma\), and invariance of the null products sends the angular variable to \(rt\), where \(r=\gamma^{-2}\). The defect kernel is therefore exactly \(rF(t)-F(rt)\).

Polarization of its vanishing quadratic form is legitimate since sums of balanced changes remain balanced.

I checked the coefficients in the two-family argument. After subtracting the affine interpolation of the endpoint values, the odd remainder obeys

\[
H(u)+H(u')=2xH(y)+2yH(x).
\]

Setting \(x=y\) gives \(H(2x^2-1)=4xH(x)\). At \(x=1/2\), oddness forces \(H(1/2)=0\).

If \(\mu=\max|H|>0\), any maximizing point satisfies \(|x_0|\le1/4\). Setting \(y=1/2\) gives the two arguments

\[
u,u'=\frac{x_0}{2}\pm\frac{\sqrt3}{2}\sqrt{1-x_0^2}.
\]

Both have modulus greater than \(3/5\). The diagonal identity consequently bounds both values of \(H\) by \(5\mu/12\). Their sum cannot equal a number of modulus \(\mu\).

The remainder vanishes. The normalized residual \(f\) of \(F\) then satisfies

\[
f(rt)=rf(t)+tf(r).
\]

Division by \(rt\), followed by the exponential substitution, gives the continuous additive functional equation. Its solutions give \(f(t)=Ct\ln t\).

Finally,

\[
\Lambda=\frac43-\frac23t+4t\ln t,
\]

so \(Q_F=C\Gamma/4\). The normalization is correct.

This is a genuine classification within the stated class. It does not establish uniqueness among label-dependent comparisons, higher-order functionals, noncontinuous kernels or general physical response laws.

### 4.4 Independent derivation of the delay spectrum and logarithmic bound

Let \(F(\omega)=\|\hat f(\omega)\|^2\). Compact support and continuity provide the necessary \(L^1\) and \(L^2\) properties. The real Hilbert-space Fourier transform can be taken in its complexification.

With the manuscript's transform convention,

\[
C(s)=\frac1\pi\int_0^\infty F(\omega)\cos(\omega s)\,d\omega.
\]

The factor \(1/\pi\) follows from combining positive and negative frequencies in the inverse transform.

Expansion of the translated square gives

\[
W(s)=2G[C(0)-C(s)].
\]

Compact support gives \(C(s)=0\) for \(|s|\ge T\). Moreover,

\[
\int_0^\infty(W_\infty-W(s))\,ds
=G\int_{\mathbb R}C(s)\,ds
=G\left\|\int f\right\|^2.
\]

Absolute integrability for the Fubini interchange follows from compact support and boundedness.

The common-spectrum energy assumption then implies that the finite signed measure

\[
d\sigma=\hbar\omega\,d\nu-\frac G\pi F(\omega)\,d\omega
\]

has constant cosine transform. Its even extension can therefore only be a point mass at zero. Both constituent measures have no mass at zero, giving \(d\sigma=0\).

Thus

\[
d\nu=\frac{G}{\pi\hbar}\frac{F(\omega)}{\omega}\,d\omega.
\]

For each finite delay the factor \(1-\cos(\omega s)\) controls the apparent low-frequency divergence. Differentiating the count is justified by the integrable majorant \(F(\omega)\).

Insert the exponential regulator in the resulting sine integral. The elementary regulated inner integral is

\[
\frac12\left[
\frac{s+v}{(s+v)^2+\epsilon^2}
+\frac{s-v}{(s-v)^2+\epsilon^2}
\right].
\]

For \(s>T\) its convergence is uniform over the support of \(C\). Evenness therefore gives

\[
N'(s)=\frac{2G}{\pi\hbar}
\int\frac{C(v)}{s-v}\,dv.
\]

Symmetrization provides the exact decomposition

\[
\frac{s}{s^2-v^2}
=\frac1s+\frac{v^2}{s(s^2-v^2)}.
\]

For \(s>2T\), the remainder is bounded in modulus by \(4c_2/(3s^3)\). Integrating the derivative error gives

\[
\frac{2G}{\pi\hbar}\frac{4c_2}{3}
\int_{s_1}^{s_2}s^{-3}\,ds
\le\frac{4Gc_2}{3\pi\hbar s_1^2}.
\]

This is exactly (26).

**The signs, Fourier normalization, regulator limit and error constant all hold.** The resulting asymptotic growth theorem is stronger than a heuristic infrared argument. It still permits finite-delay decreases, as shown in §3.

The two-delay recovery argument also works. The two denominator factors cannot vanish simultaneously at positive frequency, and the stated Fatou bound follows from their two discrete Cesàro averages. The additional cross relation is indispensable.

### 4.5 The sharp-beam proof

I checked all four steps of Appendix A.

The precise domain is a causal diamond from the origin to \(x_{\mathrm f}=(D,\mathbf y)\), with \(|\mathbf y|<D\), under the following premises.

- **R1:** A finite symmetric tensor-valued source measure, a finite positive escaping-energy measure and the distributional conservation identity for every constant covector and \(C^1\) test function. The initial momentum is \((M,0)\) and the final momentum is future causal or zero.
- **R2:** Each flux obtained by contraction with a future null-coordinate covector is a future causal vector measure.
- **R3:** For almost every sightline the transverse source measure pushed into retarded time has the stated density, the total signal obeys (31), and it has a jointly measurable absolutely continuous representative with measurable derivative.
- **R4:** The angularly integrated derivative-square cost is finite and bounded by the escaping energy, with \(G>0\).
- **R5:** The initial signal has the prescribed angular-measure representation, with total energy \(M\) and zero first directional moment.

The slab-flux sign in (42) follows from applying conservation to \(q(k)g\). The negative derivative of \(q\) makes the source contribution future causal. The escape term has the correct positive sign.

Symmetry yields

\[
\int t\,\Phi_q(k)=\int k\,\Phi_q(t).
\]

Combining the geometric and flux inequalities indeed gives

\[
\int r|\Phi_{q\perp}|
\le2Tq(0)M.
\]

The potentially difficult angular differentiation in Step 2 is performed on a smooth weighted integral of a finite measure. It does not require differentiability of the source measure itself. The two polynomial test functions cancel the off-diagonal stress terms as claimed.

The two derivative contributions are bounded by \(24\sqrt{2DT}M\) and \(8\sqrt{2DT}M\), respectively. Division by \(T\) and integration along the meridian give the stated constant \(128\). The frozen escape weight contributes the stated constant \(32\).

The joint bounded-convergence limit in Step 3 is justified by finiteness of the measures and \(|\kappa|\le2\).

A nonzero mismatch \(\delta\) then forces a lower bound proportional to \(T\) over a cap occupying fraction \(\eta T/(2D)\) of the sky. Absolute continuity and finite total derivative-square integral give an upper bound \(o(T)\).

The contradiction is valid.

Two aspects of its scope deserve emphasis.

- The proof actually uses finiteness of the derivative-square integral. The numerical value of the gain and the precise upper bound supplied by \(\ell\) are stronger assumptions than the contradiction requires.
- The conclusion equates energy measures along null generators. It supplies no individual-particle tracking rule.

Proposition 15 establishes algebraic sharpness of the survivor bound within the signal-based launch definition. The manuscript honestly acknowledges that its stationary component does not physically propagate outward. The uniform tension history supplies the stronger propagating example.

### 4.6 The tension calculation

The integration-by-parts signs in (38) check. The moving-front contribution proportional to \(Vb_0+\sigma b_p\) is canceled by the strip contribution. No extra impulse occurs at the turnaround because the front energy vanishes there.

The strip contraction with \(k_{\mathbf n}\) is proportional to

\[
(1,(\mathbf n\cdot\mathbf p)\mathbf p),
\]

which is causal.

For one axis, the first and last rate intervals each have length \(D(1-z)/2\). The magnitude of the nonzero rate is \(4M/[D(1-z^2)]\). Integration over time and viewing direction with a cutoff gives

\[
\frac{16M^2}{D}
\int_0^{1-\epsilon}\frac{dz}{(1-z)(1+z)^2}.
\]

Partial fractions reduce this to

\[
\frac{4M^2}{D}
\left[
\ln\frac{2-\epsilon}{\epsilon}
+\frac{2(1-\epsilon)}{2-\epsilon}
\right],
\]

confirming (40).

The multipole calculation has the right normalization given the stated spin-two orthogonality relation. In particular,

\[
16\frac{(l-2)!}{(l+2)!}
\frac{l(l+1)}2
=\frac8{(l-1)(l+2)}.
\]

The \(l=2\) normalization can also be checked directly through
\(\langle9(1-z^2)^2\rangle=24/5\).

For the cone boundary-value problem, the identity

\[
cQ'(c)-Q(c)=\frac1{1-c^2}
\]

ensures continuity of the piecewise solution and its derivative. Integrating the outer branch gives exactly

\[
\frac{M^2}{D}
\left[(1+c)^2\ln\frac{1+c}{1-c}-2c\right].
\]

The hemispherical limit is zero. The narrow-cone asymptotic is \(8\ln(2/\alpha)-2\) in the stated units, with \(\alpha\) in radians.

The uniformly averaged source has vanishing transverse signal by rotational symmetry. Since the conservation and causality conditions survive averaging, it is a valid complete-return example under R1–R5. Its tension equals its local strip energy density, so this is a particularly strong idealized stress model. No construction of such a material from freely propagating photons is established.

### 4.7 Numerical consistency and provenance

I compared the five manuscript tables with the supplied `results.json`, inspected the corresponding calculations in `results.py` and `engine.py`, and checked representative entries against independent arithmetic.

| Quantity | Independent check | Assessment |
|---|---:|---|
| \(\Lambda(0)\) | \(1-2\ln2=-0.38629436\ldots\) | Agrees |
| \(\Lambda(1/2)\) | \(7/6-2\ln2=-0.21962769\ldots\) | Agrees |
| Right-angle \(\Gamma/m^2\) | \(4\ln2=2.77258872\ldots\) | Agrees |
| \(p=16/25\), \(\Gamma/m^2\) | \(4h(16/25)=2.61367278\ldots\) | Agrees |
| Balanced observer example | \(16h(16/25)=10.45469112\ldots\) | Agrees |
| Tent plateau | \(8/3=2.66666667\ldots\) | Agrees |
| Tent work at \(s/T=1/4\) | \(3/4\) | Agrees |
| Cone price at \(60^\circ\) | \((9/4)\ln3-1=1.47187765\ldots\) | Agrees |
| Planck-scale slope | \(8\ln2/\pi=1.76508480\ldots\) | Agrees |
| Laboratory bound | Approximately \(3.057\times10^{-31}\) J | Agrees to displayed precision |

The three-ray example supplies a useful less symmetric check. The incoming total has \(m^2=3\). The mixed table calculated directly from the determinants is

\[
\pi^{AB}=\frac1{54}
\begin{pmatrix}
5&5&8\\
16&1&1\\
5&8&5
\end{pmatrix}.
\]

The six nonzero incoming internal entries are \(1/6\). The outgoing off-diagonal numerators in units of \(1/54\) are \(13,13,1\), each appearing twice. Substitution gives

\[
\frac{\Gamma}{m^2}
=2\ln9+
\frac{52\ln13-40\ln5-32\ln8-32\ln16}{27}
=1.19944477\ldots,
\]

agreeing with the stored entropy result and the printed \(1.1994\).

The stored sky quadratures differ from the corresponding entropy values by approximately \(1.4\times10^{-6}\), \(1.35\times10^{-5}\) and \(3.03\times10^{-5}\) in the three nontrivial normalized examples. Those differences are compatible with the printed precision. The ring and cone multipole calculations likewise differ slightly from their closed forms without changing the displayed entries.

I found no demonstrated numerical mismatch between the five printed tables and the supplied stored results. The zero-angle infinity in Table 5 is separately handled in the checker rather than stored in the cone result list.

The test inventory comprises 29 model tests and 20 mutation tests, consistent with the 49 entries reported in `TESTS.txt`. This is a static inventory check.

The provenance categories are generally well used. The laboratory constants and dimensional estimates are identified as model inputs or derived bounds. The assumed response, common spectrum and all-scale return premises are explicit. The distinction between calculated consequences and supplied physical laws should be carried more consistently into the abstract.

### 4.8 Attribution

The paper explicitly credits the Hellings–Downs kernel, the massless logarithmic soft-radiation sum, Shannon entropy, standard gravitational memory, coherent-state vacuum statistics and the established infrared phenomenon.

The authors' novelty language is appropriately qualified:

> “We have not found the identity with entropies of crossing tables, the expansion of Theorem 6, or the classification of Theorem 8 in that literature.”

The supplied manuscript contains actual derivations of those three results. I found no internal evidence of a standard result being knowingly presented as an original discovery.

The spin-harmonic calculation relies on a named external reference. The use of Cauchy–Schwarz, Fubini, Plancherel, Fourier uniqueness and the continuous additive functional equation is conventional and recognizable.

All citation keys inspected in `main.tex` resolve to bibliography entries. The extracted text has corresponding numbered references. External bibliographic accuracy and priority remain unverified.

## 5. Confidence

These probabilities express my assessment of the claims at the scopes stated in Section 2. For explicitly assumed physical models, the assessment concerns their conditional mathematical interpretation. The supplied sources do not support numerical estimates of their empirical accuracy at arbitrary scales.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 99% | The stipulated flux weighting and common factors yield the stated normalized table. Actual detector sampling remains an independent question. |
| C2 | 99.99% | The kernel integral, energy cancellations, ordered block decomposition and two-ray factor independently check. |
| C3 | 99.99% | Uniform convergence, tensor inner products and polynomial separation establish the result. |
| C4 | 99.9% | The two configuration families and maximum argument close the functional-equation proof within its declared class. |
| C5 | 98% | The TT contraction and radiation-flux factors agree internally. External physical conventions have not been independently sourced. |
| C6 | 99.99% | The result follows directly from the supported Hilbert-space autocorrelation and an absolutely convergent interchange of integrals. |
| C7 | 99% | The common-spectrum model is consistent with the stipulated ideal translated coherent amplitudes. Its universal physical applicability is unestablished. |
| C8 | 99.9% | The spectral uniqueness argument, regulator limit, moment bound and recovery calculation all check. |
| C9 | 0% | A continuous compactly supported counterexample gives a strictly negative doubling increment with \(\Gamma>0\). |
| C10 | 99% | The measure-level flux identities, angular estimates and shrinking-cap contradiction survive detailed inspection. |
| C11 | 99% | Source conservation, single-axis signal, harmonic normalization and cone evaluation are mutually consistent. |
| C12 | 0% | The unrestricted finite-width interpretation has an atom-free counterexample, and complete return forces uniformity under R1–R5. |

**Confidence in the work as a whole: 97%.** Here “the work as a whole” means the joint correctness of the principal numbered mathematical results under their stated hypotheses, including the conditional sharp-beam theorem and tension construction. It excludes the unrestricted prose claims identified above, the software's false numerical guarantees, empirical validation of the physical premises and claims of historical priority.

## 6. What would change my mind

### Toward acceptance without the present scope objections

- Incorporating the general complete-return argument and correcting the finite-width language would resolve the main scientific scope problem.
- Replacing the finite-delay monotonicity language with the exact estimate and including the sign-changing autocorrelation example would resolve the other substantive prose issue.
- A corrected tail-bound implementation, cancellation-sensitive determinant tests, and a complete publicly reproducible calculation bundle would support upgrading the engineering verdict.
- Independent derivations of the source response and coupling could strengthen the physical interpretation. A derivation of the low-frequency response alone would leave the all-scale return premise open.
- Measurements testing the normalized angular memory, absolute energy conversion and common-spectrum relation across multiple delays would support the physical identifications.

### Toward rejection

- A balanced finite-packet counterexample to the entropy identity or the tensor null-space characterization would overturn the central mathematical result.
- A continuous angular kernel satisfying the boost-invariance hypothesis outside the affine-plus-logarithmic family would overturn Theorem 8.
- A nonzero angular-mismatch history satisfying every part of R1–R5, including joint measurability, absolute continuity and finite angularly integrated derivative-square cost, would overturn Theorem 13.
- A demonstrated failure of the spin-two normalization or source-conservation calculation that changed the factors in (35)–(40) would require reconsideration of Proposition 16.
- Evidence that the reported numerical tables cannot be regenerated by the supplied calculations under their documented inputs would substantially lower confidence in the computational component.

An experiment showing a high-frequency cutoff, finite launch region or compensating incoming signal would weaken the physical application of the return theorem. Such an experiment would leave the conditional mathematical theorem intact.

## 7. Not checked

- **Executable reproduction.** No execution tools were available or used. I could not run the Python tests, regenerate JSON files, recompute all quadrature nodes or establish that the recorded passing-test log was produced by these exact sources. This requires a runnable environment and the complete directory structure.
- **Integrity hashes.** I compared the visible manifest information but did not recompute file hashes or byte counts. The two absent checksum-listed files prevent a complete integrity check from the supplied material.
- **Every plotted coordinate.** I inspected the curve construction, formulas, stored results and representative values. I did not independently calculate every plotted ordinate.
- **External references.** The cited papers, book passages and linked materials were not supplied. I could not verify the stated equation numbers, DOI destinations, bibliography details, exact normalization conventions of the external publications or the priority of the claimed contributions.
- **PDF rendering.** The extracted text broadly follows the TeX source. Several mathematical fractions, conjugation bars and superscripts are flattened in extraction. The original PDF and its typesetting log would be needed to distinguish extraction artifacts from rendering defects and to resolve the reading-copy discrepancy.
- **Physical realization.** No experimental data, apparatus model, microscopic theory of the tension source, derivation of the coupling, or all-frequency gravitational response was supplied. The actual feasibility of returning light through the proposed stress history and the applicability of R1–R5 at arbitrarily short times remain unverified.
- **Quantum distinguishability beyond the ideal model.** No detector model, finite-band analysis, environmental decoherence calculation or independent derivation of the common coherent record was supplied. The logarithmic ideal count does not establish unbounded experimentally accessible information.
