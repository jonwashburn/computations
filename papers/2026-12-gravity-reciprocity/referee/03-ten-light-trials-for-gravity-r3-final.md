<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:32:35.019542+00:00, input_sha256=73f2f894334d00fe9a55a6aea8208d8b123df000162dfecc78fb4d953c5a09e7 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: BUILD ON`

The central mathematical result holds. A real, constant-coefficient, two-derivative symbol on symmetric tensors in four dimensions that obeys both Ward identities has the form H = nᵀCn. Ten equal values on the listed preparations then force C = 2dη. I re-derived the normal form, the general formula for 2n, every table row, the elimination, the source reconstruction, the scalar drive and the static force law, and found no sign, factor or numerical error.

What is not established is that the gravitational field takes equal values on the ten preparations. The manuscript assumes this and says so. Given the normal form, the ten equalities are equivalent to the conclusion C ∝ η, so the theorem converts one hypothesis into a finite, checkable list and does not explain why nature satisfies it. The exchange constructions of Sections 4 and 5 are correct but are not used in the proof of Theorem 1.

The most important problem is not mathematical. Standard constructions appear without citation, and one self-cited source has no locator. "BUILD ON" covers the algebra, the reconstruction formula and the exact-arithmetic checks, not the vacuum hypothesis.

## 2. Claims

Equation numbers follow the PDF text.

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Determinant-only comparisons cannot distinguish pairs with the same [p,q]; K(p)·K(q) = ½\|[p,q]\|² | PROVED | §2, (1)–(2) | Correct. Standard spinor algebra, uncited. |
| 2 | The equal-phase gap for three light vectors satisfies g² = −\|τ\|²/4 | PROVED | §3, (3)–(4) | Correct, for the stated endpoint normalization only. |
| 3 | An eight-step reversible shear sequence returns x + τy and restores both auxiliary entries | PROVED | §4, (5) | Correct for arbitrary auxiliary values. Known commutator construction, uncited. |
| 4 | Three unitary turns give P/P₀ = \|β\|⁶\|τ\|² when r = p+q | PROVED | §5, (6)–(7) | Correct. The text concedes that the controls already carry the information. |
| 5 | Both Ward identities imply H = nᵀCn with C real symmetric, and conversely | PROVED | §6 sketch, §9 full | Complete proof. Hypotheses: real, constant coefficients, quadratic in k, bilinear, four dimensions, both identities. |
| 6 | Theorem 1: equal value d on ten preparations implies B = 2dℰ; nine trials leave an alternative | PROVED | §7 | Correct. The equality hypothesis carries the selection of η, and this is admitted. |
| 7 | The gravitational response factors through the pair areas, or satisfies the ten equalities | ASSUMED | §2 [Assumed], §12 | Admitted explicitly. No mechanism is offered, and the text says so. |
| 8 | Within the three-turn construction, matching the trial scaling forces a+b+c = 0 | PROVED | §8 | Correct for fixed bilinear detectors and a fixed nonzero multiple. |
| 9 | Three nonsingular tidal responses at v = 0, ±u reconstruct C; two velocities do not suffice in general | PROVED, given the source equation and metric coupling | §10, (12)–(13) | Algebra correct. The physical premises are only tagged later, in §13. |
| 10 | A massive-scalar drive with rest-frame isotropic tide gives C = bη and a = πGA² | PROVED (algebra); IDENTIFIED (measured tide = S) | §11 | Correct. Testable in principle by the phase of the tide relative to the pressure. No data claimed. |
| 11 | C_δ keeps every trial nonnegative and the reference value fixed, but gives k₀² = (1−δ)\|**k**\|² | PROVED; the observational bound is imported | §12, (14)–(15) | Correct counterexample. The bound rests on a citation. |
| 12 | With minimal coupling and order at most two, G⁽¹⁾ = T/(4d) and G = 1/(32πd) | PROVED from [Assumed] premises | §13, (16) | Correct, including the removal of lower-order terms. |

**Prose against proof.** I found no material overclaim. The abstract says the result follows "from ten assumed equal nonzero values of the field operator evaluated on prescribed off-shell light variations", which matches Theorem 1. It also says excluding the extra clock "remains open", which matches §12. One phrase is slightly loose; see P2-1.

## 3. Problems

No P0 defects were found.

### P1

**P1-1. Standard results lack attribution.** (main.tex, §2 and §4)
- The reversible sequence leading to (5) is the group commutator of elementary shears (the Steinberg relation). Its use with auxiliary registers holding arbitrary initial values is the known register-program construction of Ben-Or and Cleve.
- The text introduces it only with "There is a way to make the same comparison in which every step is invertible."
- Equation (2) is a standard two-spinor identity and is also uncited.
- *Fix:* cite a two-spinor reference for (2) and the commutator/register-program literature for (5), and say what is new in the application.

**P1-2. Reference [9] cannot be located.** (main.tex, bibliography; §6, §12, §13)
- The entry reads only "Preprint (2026)", with no identifier, although the two other self-citations have DOIs.
- It is cited for the normal form (8) and the characteristic condition. Both are proved in this manuscript, so no logical gap results, but the reader is sent to an unavailable source instead of to §9.
- *Fix:* add an identifier. Where the normal form and the wave condition are used, cite §9 and §10 first.

**P1-3. Some companion checks are weaker than their labels.** (verify_part1.py, check_paper.py, test_lock.py)
- `P0_AB` and `P_AB` are both set to `F(1, 2) ** 3`. The 1/8 values for preparations A and B are never computed from the turn matrices, although the general formula is properly checked on another sample.
- `a_c - a_c == QComplex(0)` is offered as the check of S(−a)S(a) = I.
- `c_sq_half = F(1) - F(1, 2)` is compared with 1/2. The adjugate check just above it is genuine.
- The completeness direction of the normal form (Ward identities imply nᵀCn) has no computational check. Only invariance of the finished form is tested. The lower-order-term argument of §13 is also untested.
- For this paper, `check_paper.py` locks the numeric cells of Table 1 and eight formula strings. Equations (5), (6), (12), (13), Table 2 and a = πGA² are not locked, and only one mutation test targets this paper.
- The `test_lock.py` docstring claims to test that "math assertions reject defects", but the mutations alter only manuscript text and a CSV file.
- No affected number is wrong.
- *Fix:* compute the A and B probabilities from R(a). Solve the Ward constraints on a general coefficient array and confirm a ten-dimensional solution space. Lock the missing formulas and correct the docstring.

### P2

**P2-1. Gain qualifier misplaced.** (main.tex, §5; abstract)
- The text says a single control determines |abc|² for r = p+q "when |β| is known". In that case |a| = |b| = |c|, so one control gives |abc|² = |a|⁶ without knowing β. The gain is needed only to convert to |τ|².
- The abstract's "realizes the squared magnitude of the product of the pair comparisons as one probability ratio" likewise holds only up to the factor |β|⁶.
- *Fix:* attach the qualifier to |τ|², not to |abc|².

**P2-2. Physical premises used before they are stated.** (main.tex, §10–§11)
- B(∂)h = −T and the identification of h with the metric felt by matter are used in §10. The [Assumed] tag for them appears only in §13.
- The curvature convention behind R₀ᵢ₀ⱼ = k₀²Sᵢⱼ/2 is also given only in §13.
- G appears in a = πGA² in §11, before it is defined.
- *Fix:* move the tagged paragraph and the convention to the start of §10, or add forward references.

**P2-3. Theorem 1 does not point to its key lemma.** (main.tex, §7)
- The proof starts from the matrix C, whose existence is proved in §9, but does not say so. The label `proofscreen` on §9 is never referenced. In §10, "on the previous page" depends on pagination.
- *Fix:* state the normal form as a numbered proposition and cite it in the proof.

**P2-4. Overloaded notation.** (main.tex)
- D denotes a shear sequence, the cubic amplitude c b̄ a and the spatial matrix, alongside 𝒟 for the trial.
- A denotes a preparation, an endpoint, an amplitude sum and the scalar amplitude.
- T denotes both stress and a trilinear form. The letter v denotes a dyad column, s² and a velocity.
- *Fix:* rename at least the D and A uses.

**P2-5. Observational sentence.** (main.tex, §12)
- One event is cited, but the text says "lines of sight". The bound also depends on an assumed emission delay and on identifying the optical cone with η.
- *Fix:* use the singular and add a clause on the delay assumption.

**P2-6. CSV rows with mismatched columns.** (verify_part1.py, `drive_rows`)
- Three rows for the unitary contact and Section 13 are placed under tidal column names. For example, `S_11_over_a` contains "P=1/8,P0=1/8". These are fixed strings, and two of the three rows are tagged [Calculated].
- *Fix:* put them in a separate table with suitable columns.

**P2-7. Stale equation numbers in code comments.** (verify_part1.py)
- The shear return is called "eq. (3)" but is (5) in the PDF text. The trial check is labelled "eq. (7) & (8)" but corresponds to (9) and (10).

**P2-8. Small wording points.** (main.tex)
- pp† is positive semidefinite, not positive (§2).
- The §6 sentence beginning "They imply the form derived in" carries a citation, a comparison and a statement of purpose, and should be split.
- The closing "clean-room referee reports" is process language that will be unclear to readers.

## 4. What is solid

I checked each of these by hand from the displayed definitions.

**Rework 1: the normal form (§6, §9).**
1. With the third slot fixed, setting u = 0 in the first shift gives H(k,k) = 0.
2. The shift also gives H(k±u,k) = H(k±u,u). Summing and applying the parallelogram law in slot one gives 2H(u,k) = 2H(k,u). The second shift exchanges slots one and three.
3. H is therefore fully symmetric in its columns and invariant under adding any multiple of one column to another. A change of column basis multiplies it by the squared determinant.
4. H then depends only on n. On a two-plane of normals, two columns can be held fixed while the third varies linearly, so the dependence is quadratic.
5. Interpolation in each coordinate gives a polynomial, and radial scaling leaves degree two.

Every step holds. As an independent check, functions with this column weight form the GL(4) representation of shape (2,2,2), whose dimension is 10. That equals the number of entries of a symmetric C.

**Rework 2: the ten trials (§7).**
1. The part of K(p+q) that matters is M = (x, 1, 0, −x). Also K(q) − t²K(p) = (s/2, 0, −t, −s/2) with s = 1−2ty.
2. Lowering indices and taking the four minors with ε⁰¹²³ = 1 gives 2n = (−t+y−t|z|², −2tx, 1−2ty, −t−y+t|z|²), exactly as printed.
3. All ten table rows follow, and each row has mᵀηm = −1.
4. The trial is −½mᵀCm, so 𝒟 = d is equivalent to mᵀ(C−2dη)m = 0.
5. Rows 1 to 5 give W_yy = 0, W₀₀+W_zz = 0 and W₀y = W_yz = W₀z = 0. Row 6 gives 9W₀₀+W_zz = 0.
6. The sum of rows 7 and 8 gives 8W_xx = 0. Their difference together with row 9 gives 8W₀x ∓ 4W_xy = 0. Row 10 gives −8W_xz = 0.

Every sign and factor holds. The nine-trial statement is also correct for any nine trials, because nine linear conditions on ten coefficients always have a nonzero kernel.

**Rework 3: screen matrix, reconstruction and drive (§9–§11).**
1. In temporal gauge n = (**k**·w, −k₀w), which reproduces (12).
2. Write D = NᵀCN, where the alternating 3×3 minors of N are −k₀²k_a. Cauchy–Binet then gives det D = k₀⁴kᵀadj(C)k.
3. The cosine supplies one minus sign, so −L_D(S) = −T_s. With L_D(S) = L_S(D) and M_S L_S = −det(S)I, this gives (13).
4. For the scalar source, T_s/k₀² = −(A²/8)diag(1,q_v,q_v). With S = a·diag(q_v,1,1), M_S(T_s/k₀²) = (aA²q_v/16)S and det S = a³q_v. Hence D/k₀² = −(A²/16a)diag(q_v,1,1), as printed.
5. The transverse entry equals C₂₂ at every v. This fixes one common factor and yields C = bη with 16ba = A².

**Other results that hold, with scope.**
- **Gap identity (§3):** −det Gram(K,U,V) = g² when K² = 0, even for non-null U and V. Hence ℰ(k;h,h) = ½|τ|² for light vectors.
- **Shear return (§4):** exact for arbitrary w and z.
- **Unitary ratio (§5):** the amplitude is a+b+c−c b̄ a. The chosen phases cancel for r = p+q, and P = P₀ = 1/8 at β = 1 for A and B.
- **Response law (11):** follows from Theorem 1 for any response function of P/P₀ at fixed β.
- **Cancellation (§8):** two quadratics in v = s² agree at 1, 4 and 9, so their constant terms agree and A = 0.
- **Extra clock (§12):** preparation B reads (1+δ)/2, and adj(C_δ) = diag(−1, 1−δ, 1−δ, 1−δ). The second-metric remark is right up to an overall multiple.
- **Lower-order terms (§13):** gauge invariance separates by degree in k. The zero-order term vanishes because k⊙u spans the symmetric tensors. The first-order term vanishes because it is symmetric in one pair of slots and antisymmetric in an overlapping pair.
- **Force law (§13):** ℰ = −2G⁽¹⁾, the two static Einstein components, Φ′ = Ψ′ for r > 0 and G = 1/(32πd) are mutually consistent. Positive d gives attraction.
- **Table and code agreement:** by reading, the Table 1 integers in the manuscript and `verify_part1.py` agree, and all eight formula strings sought for this paper are present in main.tex.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Area invariance and light products | 0.99 | Two-line identities, checked. |
| 2. Gap g² = −\|τ\|²/4 | 0.99 | Checked directly. |
| 3. Shear return | 0.99 | Traced step by step. |
| 4. Three-turn ratio | 0.99 | Direct multiplication, checked. |
| 5. Normal form | 0.97 | Proof followed in full; dimension count agrees. |
| 6. Theorem 1 and nine-trial remark | 0.98 | All rows and the elimination redone. |
| 7. Nature satisfies the ten equalities by the proposed mechanism | Not rated | Assumed; nothing in the room bears on the mechanism. |
| 8. Necessity of cancellation | 0.98 | Short polynomial argument, checked. |
| 9. Three-response reconstruction | 0.97 | Algebra redone; conditional on the source equation. |
| 10. Scalar drive | 0.96 | Stress, gauge and substitution redone. |
| 11. Extra-clock counterexample | 0.98 | Algebra checked; the imported bound is excluded. |
| 12. Force law and G | 0.97 | Signs and factors redone. |

**The work as a whole: 0.94.** This is the probability that every central mathematical statement is correct under its stated hypotheses. It is not a probability that the vacuum hypothesis is true of nature.

## 6. What would change my mind

**Towards a lower assessment:**
- A bilinear symbol that satisfies both Ward identities but is not of the form nᵀCn. This would break claims 5, 6, 9 and 12.
- A nonzero symmetric W that annihilates all ten table rows.
- Evidence that the ten equalities are presented elsewhere as derived or observed rather than assumed.
- A run of the supplied code in which an assertion for this paper fails.

**Towards a higher assessment:**
- An independent physical argument for why the field response depends only on pair areas. This would turn the main assumption into a result.
- A demonstration that some alternative with C not proportional to η is excluded by a premise weaker than the ten equalities.
- Completion of the P1 items, especially a computed ten-dimensional solution space for the Ward constraints.

## 7. Not checked

- **Code execution.** I read the scripts but did not run them. Agreement between code and text is by inspection.
- **Missing companion files.** `verify_part2.py`, `SHA256SUMS`, the generated CSV files, the `referee/` folder and the other five manuscripts were not supplied. `check_paper.py`, `reproduce.py` and `test_lock.py` cannot run without them.
- **Parts of the code for other papers.** I did not audit the Paper 1 section or most of the Paper 2 section of `verify_part1.py`, beyond the identities reused here.
- **Cited self-references [1], [2] and [9].** I could not confirm that they contain what is attributed to them. I would need their texts.
- **External citations.** DOIs, arXiv numbers, page references and the repository link could not be checked from the room. The size of the gravitational-wave speed bound is taken from the citation.
- **The attributions in P1-1.** The suggested literature comes from general knowledge, not from the room, and should be confirmed before citing.
- **Experimental feasibility.** I did not assess whether the oscillating-pressure measurement could be performed. That would need source strengths, tidal sensitivities and a treatment of the static background.
- **Typesetting.** I saw extracted PDF text only, so figure and table layout were not checked. The institute style file was not supplied.
