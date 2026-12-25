# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: N/A (pure theory)
The conditional mathematics is sound: under the explicitly assumed 3×2 determinant rates and symmetric +i contact rule, the quarter-turn, first-encounter law, full forecast interval, return condition, sharp bound and two-contact test all follow, and the equal-thirds and unequal examples check exactly. The scope is the stopped first-encounter experiment for q<1, not a demonstrated physical law of Exchange Physics. The strongest concern is external validity: the law, prior-work citation and physical preparation/measurement protocol are assumed or unprovided, and a classical four-state cycle reproduces the stopped waiting/partner law, so only the determinant two-contact restriction is distinctive. Acceptance is therefore for the stated conditional model and its calculations, not for physical realization.

## 2. Claims

| # | Claim | Support | Location | Assessment | Necessary hypotheses |
|---|---|---|---|---|---|
| 1 | Pair probabilities sum to one. | Two-column Cauchy–Binet identity stated for the three 2-row determinants. | main.tex §2, eq. (rates) | PROVED | H is 3×2; D = det(H†H) > 0. |
| 2 | The contact update preserves T, the selected pair determinant, and q during BC misses. | The two-row matrix is unitary with determinant one. | main.tex §2, eq. (mix) | PROVED | Update exactly as assumed; orientation split does not change the unordered update. |
| 3 | A BC miss sends (u,v) to (v,−u) while q is fixed. | Direct determinant linearity gives \|x'\|^2=c+v, \|y'\|^2=c−v and Im(x' conj(y'))=−u. | main.tex §2, eq. (turn) | PROVED | Only BC contacts; A row fixed. |
| 4 | P(N=n,J=B)=q^n(c+w_n), P(N=n,J=C)=q^n(c−w_n), and F=1/2+(u+qv)/(1+q^2). | Constant q during misses plus geometric summation. | main.tex Theorem 1 | PROVED | 0≤q<1; q constant during the miss string. |
| 5 | At fixed immediate rates, S determines the whole joint law of (N,J). | For q>0, v=(S−a)/q−c; for q=0, N=0. | main.tex §3, “How far ahead must we look?” | PROVED | Fixed a,b,q; S is the two-contact B-first probability. |
| 6 | At fixed a,b,q, F ranges over the full closed interval [M−R,M+R], even with A’s row and T fixed. | Bound from \|v\|≤√(ab); converse by multiplying B’s row by a unit-modulus phase. | main.tex Theorem 2 | PROVED | q<1; D>0; degenerate cases have R=0. |
| 7 | A positive-probability miss sequence restores all rates and changes F iff q>0, v≠0 and u∈{v,0,−v}. | Mod-4 table for (u,v). | main.tex Theorem 3 | PROVED | Finite miss sequence; q<1 context. |
| 8 | Equal-thirds example: F rises 2/5→3/5 after two BC contacts; unequal example: 41/50→37/50 after one. | Explicit H computations and S/F formulas. | main.tex §5 | PROVED | Stated H rows and assumed law. |
| 9 | \|F'−F\|≤2q√(ab)/(1+q^2)≤L(q)=q(1−q)/(1+q^2), with maximum (√2−1)/2 at q=√2−1, realized by two misses. | AM–GM, explicit H_A=(t,it) construction, and the (q−r)^2 identity. | main.tex Theorem 4 | PROVED | 0<q<1; same immediate rates. |
| 10 | Partner TV distance is qΔ/(1+q^2); joint (N,J) TV distance is qΔ/(1−q^2). | L1 sum; even n cancel, odd n contribute q^{2k+1}Δ. | main.tex Theorem 5 | PROVED | Equal immediate rates; q<1, implicit from §3. |
| 11 | A classical four-state cycle reproduces the stopped law, and S is determinant-attainable iff (S−a−qc)^2≤q^2ab. | Absorbing-chain transitions plus Theorem 2 construction. | main.tex §8, Corollary 6 | PROVED | Cycle needs \|u\|,\|v\|≤c; test stated for q>0. |
| 12 | The determinant/contact law is physical Exchange Physics, with supporting prior-work and quantum-walk context. | Marked [Assumed] in the body; bibliography links only. | main.tex §2, §8, References | ASSUMED / IDENTIFIED | Preparation, orientation, observation and sampling protocol not supplied. |

## 3. Problems
No P0 findings. No P1 findings.

- **P2 — Theorem 5 does not restate q<1.** Location: main.tex §7, Theorem 5. Evidence: the joint formula has denominator 1−q^2, while §3’s “Take 0≤q<1 from here on” is the only explicit restriction. Consequence: at q=1 the partner is undefined and the formula is singular. Remedy: restate 0≤q<1 in Theorem 5.
- **P2 — External citations are not supplied.** Location: main.tex §2 citation [1]; §8 citations [3] and [4]; bibliography URLs. Evidence: the exhibits contain bibliography entries and links, not the cited texts. Consequence: context claims about the prior contact rule, lumpability and open quantum walks are unverified here. Remedy: treat those citations as background only; the proofs in §§2–8 are otherwise self-contained apart from the named Cauchy–Binet identity.
- **P2 — PDF/typesetting was not independently compiled in this review.** Location: README.md, recognitionphysics-paper.sty, TYPESETTING-SHA256SUMS, paper.txt. Evidence: referee/RUN.txt reports Python tests and source comparisons, not a lualatex build. Consequence: font, brand-mark and rendered-PDF behaviour remain unverified by this review. Remedy: compile twice with a full TeX Live installation and compare the resulting PDF with paper.txt.
- **P2 — Framing risk, not a mathematical error.** Location: abstract and title. Evidence: the body repeatedly marks the law [Assumed] and the abstract says “Under the specified law,” but the phrase “Exchange Physics” could be read as empirical. Consequence: a casual reader could over-read the result. Remedy: keep the conditional wording prominent; no change to the theorems is needed.

## 4. What is solid
I reconstructed the rotation independently. With x=d_BA and y=d_CA, a BC contact gives x'=(x+iy)/√2 and y'=(y+ix)/√2. Expanding gives |x'|^2=(a+b)/2+v=c+v, |y'|^2=c−v, and x' conj(y')=Re(x conj(y))−iu, so (u,v)↦(v,−u). This is valid for any BC miss under the assumed update, with A’s row and q fixed.

I also reconstructed F. The first n contacts omit A with probability q^n because q is constant during misses; the exit probabilities after n misses are c±w_n. Summing c q^n gives 1/2, and summing w_n q^n gives (u+qv)/(1+q^2) because w_{n+2}=−w_n. The S identity follows from S=a+q(c+v) and c(1+q)=(1−q^2)/2.

The interval proof is sound. Since |x conj(y)|^2=ab, |v|≤√(ab). Conversely, multiplying only B’s row by a unit-modulus λ leaves H_B†H_B, hence T and D, unchanged; it multiplies x and z=x conj(y) by λ while leaving y and A’s row unchanged. The displayed λ realizes any prescribed imaginary part v' with (v')^2≤ab. Scope: this proves attainability with the same A row and T, not reachability by misses.

The sharp-bound identity checks: with r=√2−1, r^2+2r=1, so r(1+q^2)−2q(1−q)=(r+2)q^2−2q+r=(r+2)(q−r)^2. The explicit construction H_B=(1,0), H_C=(0,1), H_A=(t,it) with t^2=(1−q)/(2q) gives a=b=c, u=0, v=−c, and two misses send v to c. The equal-thirds example gives D=3, (q,u,v)=(1/3,0,−1/3), then v=1/3 after two misses, S=1/3→5/9 and F=2/5→3/5. The unequal example gives D=7, u=v=2/7, and F=41/50→37/50 after one miss.

The code inspection supports the same scope. encounters.py uses Gaussian-integer numerators, checks Gram invariance and four-step return, and computes variation from the cycle; tables.py verifies generated files against fixed expected rows and an independent Decimal grid; check_paper.py compares equations, tables, figure marks and prose values. referee/RUN.txt reports 20 tests passing and identical generated files. This verifies the supplied manuscript/calculations, not the physical law or the PDF build.

## 5. Confidence
| Central claim | Probability | Reason |
|---|---:|---|
| Rates sum to one; contact preserves T and q during misses | 0.99 | Standard Cauchy–Binet plus explicit unitary determinant-one check. |
| Quarter-turn (u,v)↦(v,−u) | 0.99 | Reconstructed directly from determinant linearity. |
| Joint law and F formula | 0.98 | Geometric summation reconstructed; edge case q=0 handled. |
| Full interval attainable with A row and T fixed | 0.98 | Phase-multiplication construction checked, including degenerate R=0 cases. |
| Return condition | 0.98 | Exhaustive mod-4 table; F change depends only on qv. |
| Equal-thirds and unequal examples | 0.99 | Hand-computed D, (q,u,v), S and F agree with generated data. |
| Sharp bound L(q) and maximum | 0.98 | AM–GM, explicit saturating construction and factorization identity checked. |
| Total-variation formulas | 0.97 | L1 calculation is direct; only the q<1 hypothesis is implicit in the statement. |
| Classical reproduction and two-contact test | 0.97 | Cycle transitions match (5); test is exactly v^2≤ab via S. |
| Physical Exchange Physics interpretation | 0.05 | Law is explicitly assumed; no preparation, measurement or sampling evidence is supplied. |

Overall assessment: the central conditional mathematical claims in §§2–8 are correct as stated. Probability: 0.97. This probability does not extend to physical realization of the assumed law.

## 6. What would change my mind
Evidence that would strengthen the verdict: supplied texts for citations [1]–[4] confirming the contact rule and context; a successful independent lualatex build; and a physical protocol with reproducible preparations, pair observation, and a sampling-error analysis that distinguishes the determinant two-contact bound from the classical cycle at a≠b.

Evidence that would weaken or reverse the verdict: a counterexample H with D>0 violating |v|≤√(ab) or the quarter-turn; a proof that the B-row phase construction changes T or D; a fresh reproduction run failing any test or generated-file comparison; or a derivation showing that S does not determine v at fixed rates. A demonstration that the classical cycle also satisfies the determinant two-contact bound for all a≠b would remove the claimed distinctive test, though not the conditional theorems.

## 7. Not checked
Not checked: whether any external URL resolves or supports its cited claim; whether lualatex compiles main.tex with the supplied fonts and brand mark; whether paper.txt exactly matches a fresh PDF build; physical preparability of the rows, observability of pair orientations, and statistical power of any proposed test; and edge behaviour of reproduce.py outside the supplied referee run. Resolving these requires the cited sources, a TeX Live build, and an experimental protocol with data and uncertainty analysis.