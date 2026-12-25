# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: N/A (pure theory)
The paper proves, inside an explicitly assumed determinant-and-contact law, that BC misses rotate (u,v) by quarter turns, giving the joint law for (N,J), the full interval of first-partner forecasts at fixed immediate rates, the exact return condition, and the sharp bound L(q) with maximum (√2−1)/2. The equal-thirds example attains the 20-point bound, and the two-contact test correctly separates the determinant law from a broader classical four-cycle when a≠b and q>0. The scope is model-internal: the exchange law, preparations, and physical realizability are assumed, not established, and the code checks examples and source consistency rather than replacing the general proofs. The strongest concern is the undefined word 'admissible' in Corollary 6, which leaves a small existence gap in the proof as written, although the statement is true for rates arising from a preparation and every nonnegative triple is realizable.

## 2. Claims

| Claim | Support | Location | Assessment | Necessary hypotheses |
|---|---|---|---|---|
| Pair probabilities sum to one. | Cauchy–Binet for the three 2×2 minors gives Σ\|det\|² = det(H†H) = D. | §2, eq. (1) | PROVED | H is 3×2 and D>0. |
| The contact update preserves T and the selected-pair determinant. | The update is a left block unitary of determinant 1, so it preserves the Gram matrix and multiplies the selected determinant by 1. | §2, eq. (2) | PROVED | The update is exactly as assumed, with phase +i in both terms. |
| One BC miss sends (u,v) to (v,−u). | Determinant linearity gives x′=(x+iy)/√2 and y′=(y+ix)/√2, hence \|x′\|²=c+v, \|y′\|²=c−v, and Im(x′ȳ′)=−u. | §2, eq. (4) | PROVED | A’s row is fixed during misses and q is fixed. |
| The joint law and forecast formula hold. | A prefix of n misses has probability qⁿ; the exit probabilities are c±wₙ. Summing the geometric series gives F=1/2+(u+qv)/(1+q²). | Theorem 1, eqs. (5)–(6) | PROVED | 0≤q<1 and the assumed law. |
| S determines the whole joint law at fixed immediate rates. | For q>0, v=(S−a)/q−c; for q=0, N=0 almost surely. | §3 after Theorem 1 | PROVED | a, b, q fixed. |
| At fixed a,b,q the attainable F values form [M−R,M+R], even fixing A’s row and T. | \|v\|≤√(ab) bounds F. Multiplying B’s row by a unit phase preserves T, A’s row, and all moduli while setting Im(λz) to any allowed value. | Theorem 2, eq. (8) | PROVED | q<1, D>0, and a starting preparation exists. |
| A positive-probability miss sequence restores all rates and changes F iff q>0, v≠0, and u∈{v,0,−v}. | Iterating (u,v)→(v,−u) shows restoring u forces the second coordinate to −v in the 1, 2, and 3 mod 4 cases; the change is nonzero iff qv≠0. | Theorem 3, eq. (9) | PROVED | Specified H and a finite miss sequence. |
| The sharp bound is \|F′−F\|≤2q√(ab)/(1+q²)≤L(q), with maximum (√2−1)/2 at q=√2−1. | The first inequality is the Theorem 2 diameter; the second uses 2√(ab)≤1−q. The H_A=(t,it) construction has v=−c and two misses flip it to c. The identity r/2−L(q)=(r+2)(q−r)²/[2(1+q²)] gives uniqueness. | Theorem 4, eq. (10) | PROVED | 0<q<1 and equal immediate rates. |
| The partner and joint total-variation distances are qΔ/(1+q²) and qΔ/(1−q²). | Even n cancel because u is shared; odd n=2k+1 contribute q^{2k+1}Δ on each side. | Theorem 5, eq. (11) | PROVED | Equal immediate rates and q<1. |
| A classical four-cycle reproduces the stopped (N,J) law, and the two-contact test is (S−a−qc)²≤q²ab. | The chain with exits c±wₙ and advance probability q reproduces the marked law. The test is v²≤ab rewritten through S=a+q(c+v). | §8, Corollary 6, eq. (12) | PROVED | q>0 and rates arising from a preparation. |
| The exchange law and preparations describe a physical system. | Explicitly marked [Assumed]; no derivation or experiment is supplied. | §2; README | ASSUMED | None established. |
| A physical test follows from the model alone. | Only qualitative scope remarks are given; no preparation, observation, or sampling protocol is supplied. | §8, Scope | IDENTIFIED | A bridge from rows to preparable and observable contacts is missing. |

## 3. Problems
No P0 findings.

- **P2 — Corollary 6 uses undefined “admissible”.** Location: §8, Corollary 6 and proof. Evidence: the proof invokes Theorem 2, which starts from an existing preparation, but “admissible” is not defined. Consequence: under an arbitrary-nonnegative-triple reading the proof is incomplete, although the statement is true for rates arising from a preparation and every nonnegative triple is realizable. Remedy: define admissible as arising from some H, or add the explicit construction for arbitrary a,b,q with q>0.
- **P2 — External sources and PDF assets are not supplied.** Location: bibliography, `recognitionphysics-paper.sty`, README. Evidence: references [1]–[4], the source link, `fonts/`, and `brand/` are absent from the exhibits and from `SHA256SUMS`. Consequence: attribution, link resolution, and PDF compilation cannot be verified here; the contact rule is assumed, so this is not load-bearing for the theorems. Remedy: supply the cited PDFs and assets, or mark the citations as contextual.
- **P2 — Code checks examples and source consistency, not the general proofs.** Location: `encounters.py`, `tests/test_paper.py`, README. Evidence: `run()` checks selected families and `verify_bounds()` checks selected q values; the README itself says the code does not replace the general proofs. Consequence: a passing test run must not be mistaken for a proof of Theorems 1–5 in full generality. Remedy: retain the existing disclaimer and read the proofs independently.
- **P2 — Generated data are not checksum-protected.** Location: `SHA256SUMS` versus `generated/`. Evidence: the manifest lists ten source files only. Consequence: supplied CSV/JSON files rely on `check_paper.py --verify-data` rather than a manifest hash. Remedy: always verify generated outputs with `check_paper.py --verify-data`, or add a manifest for generated files.

## 4. What is solid
I independently recomputed the rotation: from x′=(x+iy)/√2 and y′=(y+ix)/√2, \|x′\|²=(a+b)/2+Im(xȳ)=c+v, \|y′\|²=c−v, and x′ȳ′=Re(xȳ)−iu, so (u,v)→(v,−u). For the equal example, H_A=(1,i), H_B=(1,0), H_C=(0,1) gives D=3, x=i/√3, y=−1/√3, (q,u,v)=(1/3,0,−1/3), S=1/3→5/9, and F=2/5→3/5 after two misses. For the unequal example, H_A=(1,1−2i) gives D=7, u=v=2/7, and F=41/50→37/50 after one miss. I also expanded the maximum identity using r²+2r=1: r(1+q²)−2q(1−q)=r−2q+(r+2)q²=(r+2)(q−r)², confirming the unique maximum at r=√2−1. The residue masses at q=1/3 recompute to (54,18,6,2)/80 and the B contributions to 32 and 48, giving 2/5 and 3/5. By inspection, `read_rows` uses the correct dD and d²D scalings for numerator determinants, `variation` reduces correctly to qΔ/(1−q²), and `at_peak` certifies roundings by bracketing √2 between adjacent rationals. The scope of all of this is model-internal: D>0, q<1 except where a continuous extension is explicitly marked, and the assumed determinant/contact law.

## 5. Confidence

| Claim | Probability | Reason |
|---|---:|---|
| 1. Pair probabilities sum to one | 0.99 | Standard Cauchy–Binet identity, correctly applied. |
| 2. Contact preserves T and selected determinant | 0.99 | Direct unitary/determinant calculation. |
| 3. Quarter-turn rotation | 0.99 | Recomputed from determinant linearity. |
| 4. Joint law and forecast formula | 0.98 | Prefix/exit decomposition and geometric sum verified. |
| 5. S determines the joint law | 0.98 | Direct inversion for q>0; q=0 is degenerate. |
| 6. Full interval with A row and T fixed | 0.98 | Bound and phase construction verified, including endpoints. |
| 7. Return condition | 0.98 | Exhaustive mod-4 check. |
| 8. Sharp bound and maximum | 0.98 | Diameter, AM–GM, construction, and identity verified. |
| 9. Total-variation formulas | 0.98 | Even/odd decomposition verified. |
| 10. Classical cycle and two-contact test | 0.95 | Correct, subject only to the “admissible” wording repair. |
| 11. Exchange law as physical reality | 0.05 | Explicitly assumed; no physical evidence supplied. |
| 12. Physical test available from the model alone | 0.10 | No preparation, observation, or sampling protocol supplied. |

Overall assessment: the model-internal mathematics in claims 1–10 is correct as stated, with Corollary 6 needing only a wording repair. Probability: 0.95.

## 6. What would change my mind
- **Downgrade the mathematics:** an explicit H with D>0 for which the rotation, marked law, interval bound, return condition, or L(q) bound fails; a determinant example with \|v\|>√(ab); or a proof that the phase construction changes T or A’s row.
- **Downgrade the corollary:** a proof that some nonnegative triple with q>0 cannot arise from any H, or a demonstration that the S test admits a value with no preparation.
- **Upgrade the physical interpretation:** a reproducible protocol mapping rows to preparable contacts, independent measurements of pair probabilities and S, and a sampling analysis excluding the classical cycle at a≠b.
- **Upgrade presentation confidence:** a successful `lualatex` build from supplied fonts and brand assets, plus fetched citations matching the claims attributed to them.

## 7. Not checked
- I did not execute Python or LaTeX, so runtime behavior of `reproduce.py`, `check_paper.py`, and the tests is inferred from inspection, not observed.
- I did not verify the SHA256 hashes in `SHA256SUMS`.
- I did not fetch any external link, including the source link, the Third Contact preprint, or the cited PDFs.
- I did not inspect `fonts/` or `brand/`, and I did not verify PDF rendering beyond `paper.txt` and the TikZ source.
- I did not assess physical realizability of the assumed exchange law.
Resolving these requires running `reproduce.py --from-scratch` in a fresh directory, compiling `main.tex` with the supplied assets, fetching the cited sources, and supplying an independent physical preparation and measurement protocol.