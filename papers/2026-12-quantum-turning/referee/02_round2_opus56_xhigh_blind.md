<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T02:51:56.983131+00:00, input_sha256=1064be318cb53d9446c709e43049a44ec7abd92dc958e847ceedfc81677bc0c2 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

I found no error in any numbered theorem or proposition; all are correct under their stated hypotheses. The numbers I recomputed by hand agree with the manuscript, the fixtures and the test log.

The paper does not establish that unitary turning, spin-1/2 or the Born rule follow from reversible complex exchanges. Each comes from a further assumption that equals, or nearly equals, its conclusion. Price reversibility (P2) is not needed for any result in Sections 4–6. One claim the paper says it proves is false: the 720° sign flip does not require det U = 1, and a one-line counterexample is given below.

The most important problem overall is the gap between "from Reversible Complex Exchanges" in the title and what the premises deliver. The body mostly admits this gap; the title and some of the necessity language do not.

## 2. Claims

| # | Claim (my words) | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | For invertible 2×2 complex M, 𝒫(M⁻¹)=𝒫(M) iff \|det M\|=1. Given that, 𝒫≥0, and 𝒫=0 iff M is unitary. | PROVED | Thm 1 | Correct. \|det M\|=1 is essential to the zero-price part and is dropped elsewhere (Problem 3). |
| 2 | Bounded, price-reversible evolution need not have zero price. | PROVED | Prop 4 | Correct, with explicit discrete and continuous examples. |
| 3 | exp(−J(x/y)) is not a Gram-PSD kernel. | PROVED | Thm 5 | Correct. Complete rational enclosure with margin 0.00936. |
| 4 | K_J = 2xy/(x²+y²) is Gram-PSD, strictly so at distinct points, but fails a Hankel test. | PROVED | Thm 6 and following text | Correct. It is a rescaled Cauchy matrix, and the paper says so. Not used later. |
| 5 | Unrecorded dynamical steps are unitary. | ASSUMED | P3 | Admitted explicitly. Norm preservation on every input is the definition of unitarity, so nothing is derived. |
| 6 | Two account-swapped reflections compose to a rotation by θ(E)=2 arctan(sinh(E/2)), with fine-step limit exp(−iEσ_y). | PROVED as algebra; mirrors and d=e^{−E/2} ASSUMED | Thm 7 | Correct. The Gudermannian form is a coordinate choice (Problem 5). |
| 7 | Zero price allows a 360° return to +I. Within SU(2), R(2π)=−I and R(4π)=+I. | PROVED | Thm 11 | Correct. The SU(2) part is textbook and attributed. |
| 8 | The sign flip *requires* det U=1. | ARGUED | §1; §5 text | False. Only sufficiency is proved (Problem 1). |
| 9 | Nonnegativity, w(1)=1 and additivity at arbitrary norm force w(r)=r². | PROVED; additivity ASSUMED | Thm 12 | Correct. Given the other two hypotheses, additivity is logically equivalent to the conclusion. It is Cauchy's equation in u=r². |
| 10 | On normalized pairs, magnitude-only weights need not be Born. | PROVED | Prop 13 | Correct. g(u)=3u²−2u³ works. |
| 11 | CHSH is at most 2 classically and at most 2√2 for commuting involutions on ℂ⁴, with 2√2 attained. | PROVED; tensor product, state and expectation rule ASSUMED | Thm 15 | Correct textbook material, attributed. Owes nothing to exchange pricing. |
| 12 | The pair is a spin-1/2 system, w is an outcome probability, and Hermitian comparisons are spacetime vectors. | IDENTIFIED | §§1, 5, 6 | Supported only by structural match. 4π interferometry, outcome frequencies and Bell tests bear on it, but all test standard quantum mechanics equally. No distinguishing observation is offered. |

## 3. Problems

**Problem 1 (P0). False necessity claim for det U = 1.** `main.tex` §1 and §5.

- §1 says the paper will "prove why the 720° spin-1/2 sign flip requires the additional unit-determinant choice det U=1".
- §5 says the flip "requires the explicit additional assumption det U=1 (equivalently a traceless generator)". The sentence introducing Theorem 11 uses "requires" in the same way.
- Counterexample: W(θ)=e^{iθ}R_z(θ)=diag(e^{iθ/2}, e^{3iθ/2}).
  - It is unitary with zero price.
  - It induces the same spatial rotation as R_z(θ).
  - It satisfies W(2π)=−I and W(4π)=+I.
  - Its determinant is e^{2iθ}, which is not 1 in general, and its generator is not traceless.
  - The same holds for e^{ikθ}R_z(θ) with any integer k.
- Theorem 11 itself is unaffected, because it proves only that zero price is insufficient and that det U=1 is sufficient.
- I tag this P0 because it is a false mathematical statement advertised as proved, and because the abstract promises "the precise additional assumptions needed".
- Fix: replace "requires" with "is supplied by". State that some phase-fixing condition is needed and that det U=1 is one sufficient choice.

**Problem 2 (P1). The title claims a derivation the paper does not contain.** Title and abstract.

- The title says "Unitary Phase Turning, Spin-1/2, and the Born Rule **from** Reversible Complex Exchanges".
- The body says otherwise:
  - Unitarity is Premise P3.
  - The mirrors "are definitions, not forced by P1–P3".
  - det U=1 is "an extra assumption".
  - Orthogonal additivity is `[Assumed]`.
- P3 already implies P2, since unitaries have |det|=1. Reversibility therefore adds nothing to the three headline results.
- I do not tag this P0 because the abstract announces the additional assumptions.
- Fix: use a title such as "What must be added to reversible complex exchanges to obtain…". Also state plainly that P2 is not used in Sections 4–6.

**Problem 3 (P1). Zero price is equated with unitarity without the determinant hypothesis.** P3 and Table 4.

- P3 says norm preservation is "equivalently zero exchange price, 𝒫(M)=0". Table 4 lists "𝒫=0 ⟺ U(2)" as `[Proved]`.
- Counterexample: diag(√(3/2), √(1/2)) has 𝒫 = ½(3/2+1/2)−1 = 0 but is not unitary. Its |det| is √3/2.
- Theorem 1(iii) states the hypothesis correctly.
- Fix: add "for |det M|=1" in both places, and add this matrix as a negative control in the code.

**Problem 4 (P1). "Positive-cost" damping has negative price in the paper's own functional.** Abstract, Prop 3, Figure 3 caption.

- By eq. (1), 𝒫(e^{−Et}I)=e^{−2Et}−1, which is negative for E, t > 0.
- Also |det|=e^{−2Et}≠1, so P2 already excludes scalar damping.
- Figure 3 contrasts "zero-price unitary turning" with "positive-cost scalar damping", which invites the reader to assume a single cost functional.
- E also serves as a decay rate, an "energy" and a mirror step parameter, with no stated link between them.
- Fix: say "positive-rate", note that P2 excludes scalar damping, and use separate symbols.

**Problem 5 (P1). The Gudermannian law is a coordinate artefact, and only part of this is disclosed.** §4, "Parametrization convention and scope".

- The text says "the linear slope 1 … reflects the chosen parametrization". In fact the whole curve does.
- Setting d=tan(π/4−E/4) gives φ=π/2−2 arctan d=E/2, hence θ=E exactly for |E|<π.
- The fine-step limit needs only that θ be differentiable at 0 with θ(0)=0 and θ′(0)=1. It says nothing specific to the Gudermannian.
- "Without a spatial lattice" has no content here, because the model contains no spatial degree of freedom.
- Fix: state that the functional form is conventional, and drop the lattice phrase.

**Problem 6 (P1). The manuscript overstates what `check_paper.py` verifies.** "Reproducing the calculations", README, and the checker docstring.

- The paper says the checker verifies "the displayed rational fractions … in Theorem 5". The checker never parses the displayed u₁,…,u₄ fractions in that proof, only the copies in Table 1. Corrupting 1089/1568 in the proof would pass.
- The pattern for k₁–k₄ accepts either `\ge` or `\le` as the first relation. Reversing the Taylor bound direction would pass.
- The classical CHSH check looks for the substring `\le 2`. Changing the bound to `\le 2\sqrt{2}` or `\le 20` would pass.
- The values 11/128 and 5/32 in Prop 13 and the coefficient in Prop 4(ii) are not checked against the text.
- Fix: parse these items, anchor the patterns, and add a mutation test for each. Otherwise narrow the claim.

**Problem 7 (P1). The options given for Born uniqueness in d=2 are not exhaustive.** §6.1, "Comparison with Gleason and Busch".

- The text says uniqueness needs an extra input: "either" POVM additivity "or" additivity on unnormalized vectors.
- A third route uses the paper's own ℂ⁴. Suppose the same magnitude-only w is normalized on every unit vector of ℂ⁴, and write g(u)=w(√u).
  - With w(1)=1, the vector (1,0,0,0) gives g(0)=0.
  - Comparing (√u, √v, √(1−u−v), 0) with (√(u+v), 0, √(1−u−v), 0) gives g(u)+g(v)=g(u+v) on [0,1].
  - Nonnegativity then gives g(u)=u.
- This uses only normalized states. Its extra input is that w does not depend on dimension.
- Fix: present the options as examples, and consider adopting this route, which is operationally easier to defend.

**Problem 8 (P1). The kernel section is logically disconnected.** §§1 and 3.1.

- §1 says damping and K_exp "fail on their own terms". No argument shows that a transition weight must be Gram-PSD; a classical transition kernel need only be nonnegative, and K_exp is.
- The paper itself says K_J "is not used to generate the real-time turning construction". No later theorem uses Theorem 5 or Theorem 6.
- Fix: state the requirement that makes Gram positivity relevant, or present the section as a standalone observation.

**Problem 9 (P1). The attribution claim is not met.** §1: "Standard mathematics is attributed explicitly wherever it appears".

- The Hermitian parametrization with det H=t²−x²−y²−z², and the induced Lorentz action, are textbook material. They are cited only to the author's own preprint [1].
- The Lorentz claim in the abstract is not proved in this manuscript.
- Uncited standard facts include:
  - that bounded groups are conjugate to unitary groups;
  - the Pauli twirl identity;
  - the sum-of-squares form of Tsirelson's proof;
  - experimental observation of 4π periodicity.
- The abstract refers to "new constructions" but never says which results are new.
- Fix: add standard references and one sentence naming the claimed novelties.

**Problem 10 (P1). "Unrecorded" is undefined in P3.** §1.1.

- The word decides which steps P3 governs, and presumably exempts measurement. No criterion is given.
- Fix: define it, or remove it and state the exemption.

**Problem 11 (P1). Some tests and fixtures are weaker than described.** `model/engine.py`, `reproduce.py`, `tests/`.

- Several fixture outputs tagged `[Calculated]` are literals or are inferred from the input:
  - `M4_eq_I: True`, `is_gram_psd`, `is_hankel_psd` and `reversible: False`;
  - `det: 1.0` for the boost and the shear;
  - `valid_orthogonal_additivity: (p == 2.0)`.
- No test compares the shipped `model/fixtures.json` with regenerated output.
- The random Tsirelson bound check uses one random vector per trial instead of the largest eigenvalue. Its maximum was 0.52 below the bound, so it has little power.
- The following are computed but never asserted: the N⁻² convergence rate, the zero crossing between r=1.9 and 2.0, the lower bound ¼ in Prop 4(ii), and the turn-versus-shrink rows.
- Fix: compute the flags, diff the fixtures, use the spectral norm, and assert the listed quantities.

**Problem 12 (P2). Polish.**

- The extracted PDF text shows the command as `reproduce.py ^--from-scratch`; the caret is not in `main.tex`. Check the typeset PDF, since a copied command may fail.
- `[Model input / derived bound]` merges an input with a derivation, which defeats the purpose of a provenance tag. Split it.
- The README lists `[Estimated]` among tags "used across the paper", but it does not appear in `main.tex`.
- The Figure 4(b) caption and the README describe *unnormalized* additivity failures, but every tested pair is normalized.
- "High-precision evaluation" covers λ_min, which was computed in double precision.
- The abstract's Born statement omits the hypothesis w(1)=1. Without it, w=cr².
- The "turn-vs-shrink dichotomy" omits the growing case a>0.
- The bound for SL(2,ℤ[i]) is a small theorem tagged `[Calculated]`. The code checks only the shear. Add the one-line proof.
- Theorem 15(i) does not state measurement independence.
- Project language has leaked into the paper and package:
  - "lockstep", and assertion and fixture counts in the paper;
  - an em-dash ban implemented and tested as a verification check;
  - a raw `np.float64(...)` in the test log.

## 4. What is solid

All checks here were done by hand from the supplied text.

**Theorem 5, reworked in full.**
- The autocorrelation of (1,−4,6,−4,1) gives weights 70, −112, 56, −16, 2.
- The four J fractions are correct.
- The integration argument for the cubic lower bound is valid.
- I reproduced the bases 0.96061777 and 0.64047397, and the bounds 0.85153495, 0.49969549, 0.16826970 and 0.03488997.
- The final sum is 70−95.37136+27.9832−2.6912+0.07=−0.00936.
- Using the tabulated kernel values, Q=−0.0800745678.
- The eighth derivative is −1+63−210+105=−43.
- I find Q≈−0.003 at r=1.9 and Q≈+0.208 at r=2, which supports the stated crossing.
- Scope: this kernel at unit exponent, Gram positivity only.

**Theorem 7, reworked in full.**
- Direct multiplication gives c(d) and s(d) as stated.
- The angle identity, θ′(E)=sech(E/2), the series through E⁵/384, and the limit all hold.
- Table 2 agrees with the fixtures, and the caption's 6.36×10⁻⁷ equals 1/(24·256²).
- Scope: the defined mirrors and the chosen parametrization.

**Theorem 1 and Proposition 2.** The sum-of-squares expansion and both directions of (iii) hold. The Pauli average holds for all 2×2 matrices. The three-account example gives 2/3 against 1.

**Proposition 4.** The price 225/32, the group law, the two-sided bound and the sin²t formula are correct.

**Theorem 6.** The Laplace proof and strict positivity at distinct points are correct for real coefficients. The Hankel determinant at b=1 is −0.154172.

**Propositions 3, 8, 10, 14, 16 and Theorem 9.** Correct and elementary, apart from the "positive-cost" label on Proposition 3.

**Theorem 11.** Correct as stated, including V_z(2π)=+I with the same spatial action as R_z.

**Theorem 12 and Proposition 13.** The monotonicity and rational-density proof is complete and needs no continuity. The fractions 4617/15625, 11008/15625, 11/128 and 5/32 are correct.

**Theorem 15.** The anticommutator terms cancel, giving 8I−2√2 S. The Bell state is an eigenvector of S with eigenvalue 2√2. Table 3 is correct.

**Package counts.** Counting from the source gives 169 assertions and 65 fixtures, matching the log and the paper. The hashes in SHA256SUMS match those in the manifest as strings.

**Disclosure.** The list of what the paper does not prove is candid and largely accurate.

## 5. Confidence

| # | Probability true as stated | Reason |
|---|---|---|
| 1 | 0.99 | Reworked; elementary. |
| 2 | 0.99 | Explicit matrices checked. |
| 3 | 0.99 | Enclosure recomputed. |
| 4 | 0.99 | Short standard proof. |
| 5 | Not assigned | A premise; the room contains no evidence for or against it. |
| 6 | 0.99 | Reworked, as algebra about defined matrices. |
| 7 | 0.99 | Direct evaluation. |
| 8 | 0.01 | Explicit counterexample. |
| 9 | 0.99 | Complete proof; conditional on assumed additivity. |
| 10 | 0.99 | Exact arithmetic checked. |
| 11 | 0.99 | Identity and attainment checked. |
| 12 | 0.10 | Probability that the exchange framework itself, rather than standard quantum mechanics put in by assumption, supports these identifications. |

**Work as a whole: 0.97.** This is the probability that every numbered theorem and proposition is correct under its stated hypotheses. It does not cover the title, the surrounding prose, the premises or the physical identifications.

## 6. What would change my mind

**Upward**
- A derivation of P3, the phase-fixing condition or the additivity rule from P1–P2 plus something weaker than the conclusion.
- An argument that P1–P3 force the two mirrors and the link between d and E, with E tied to a measurable quantity.
- A prediction that differs from standard quantum mechanics.
- For Problem 1: a stated restriction on admissible rotation families that excludes e^{iθ}R_z(θ) without assuming det U=1.

**Downward**
- An error in a numbered proof that I missed.
- A clean run that fails to reproduce the logged values.
- Evidence that preprint [1] does not contain the foundations attributed to it.
- Retaining the title and the "requires" language after the counterexample has been pointed out.

## 7. Not checked

- **Code execution.** I ran nothing. The test log is taken as supplied, and my comments on the checker come from reading its source. A clean run in the pinned environment is needed, along with the mutations listed in Problem 6.
- **Gram eigenvalues.** I did not recompute −0.003214 or +0.012113. The first is consistent in sign with Q/70≈−0.00114, which bounds the minimum eigenvalue from above. A numerical run would settle both.
- **Figures and typeset PDF.** I saw only extracted text and plotting code. The PDF is needed to check the figures and the stray caret.
- **File hashes.** I compared strings and did not recompute any digest.
- **References [1]–[3].** Their contents were not supplied, so I could not check the Lorentz, "Exchange Physics foundation" or cost-uniqueness attributions. I would need the papers.
- **Bibliographic details.** I did not resolve any DOI. The classical references look right from memory, but that is not verification.
- **Novelty.** I could not search the literature for earlier versions of the five-point witness or the two-mirror parametrization.
- **Physical premises.** Nothing in the room tests P1–P3 or the additional operational assumptions.
