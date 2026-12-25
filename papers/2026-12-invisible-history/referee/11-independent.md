# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: SALVAGEABLE COMPONENT
The conditional mathematics is sound: given the assumed determinant probabilities and symmetric contact update, the paper correctly derives the four-step rotation of $(u, v)$, the joint law of misses and first partner, the full forecast interval at fixed rates, the return condition, the sharp bound $L(q)$, and the two-contact test. The scope is model-internal only, because the exhibits mark the row law and contact rule as assumed and supply no preparation, readout, or experimental evidence that real participants obey them. The strongest concern is therefore framing and verification rather than algebra, since external citations and links were not supplied, the code was inspected but not executed here, and the typesetting fonts and brand mark are absent from the supplied inventory. The exact-arithmetic harness is reusable for calculations inside the same assumed model, but it is not a physical simulator or a general proof engine. I therefore accept the conditional theorems with narrowed scope and treat the physical-law interpretation as unestablished.

## 2. Claims

| # | Claim | Support | Location | Assessment | Necessary hypotheses |
|---|---|---|---|---|---|
| 1 | Pair probabilities sum to one and the contact update preserves $T$ and the selected-pair determinant. | Cauchy–Binet statement; two-row matrix is unitary with determinant one. | `main.tex`, eqs. (1)–(2) | PROVED | $H$ is $3\times2$, $D=\det T>0$, update exactly as assumed. |
| 2 | One BC miss sends $(u,v)\mapsto(v,-u)$ and leaves $q$ fixed. | Direct linearity calculation for $x'=(x+\ii y)/\sqrt2$, $y'=(y+\ii x)/\sqrt2$. | `main.tex`, eqs. (3)–(4) | PROVED | $x=d_{BA}$, $y=d_{CA}$, $a=|x|^2$, $b=|y|^2$, $q=p_{BC}$. |
| 3 | $\Prob(N=n,J=B)=q^n(c+w_n)$, $\Prob(N=n,J=C)=q^n(c-w_n)$, and $F=\frac12+(u+qv)/(1+q^2)$. | Induction on misses plus geometric summation. | Theorem 1, eqs. (5)–(6) | PROVED | $0\le q<1$; assumed law. |
| 4 | $S=a+q(c+v)$ and $F=(S+q^2)/(1+q^2)$; at fixed rates $S$ determines the joint law. | Two-contact decomposition and $c(1+q)=(1-q^2)/2$. | `main.tex`, eq. (7) | PROVED | $q<1$; $q>0$ for recovering $v$ from $S$. |
| 5 | At fixed $a,b,q$, $F$ ranges over $[M-R,M+R]$ with $M=\frac12+u/(1+q^2)$, $R=q\sqrt{ab}/(1+q^2)$, attainable while preserving $A$'s row and $T$. | $|v|\le\sqrt{ab}$ from $z=x\operatorname{conj}(y)$; converse by scaling $H_B$ by a unit-modulus phase. | Theorem 2, eq. (8) | PROVED | $q<1$; a starting preparation with the given rates exists. |
| 6 | Misses restore all rates while changing $F$ iff $q>0$, $v\ne0$, and $u\in\{v,0,-v\}$. | Mod-four table for $(u,v)$; return forces second coordinate $-v$. | Theorem 3, eq. (9) | PROVED | Finite consecutive misses from a specified $H$. |
| 7 | Equal-thirds example: two misses restore all rates and move $F$ from $2/5$ to $3/5$, with $S$ from $1/3$ to $5/9$. | Explicit $H_A=(1,\ii)$, $H_B=(1,0)$, $H_C=(0,1)$ calculation. | Section 5 | PROVED | Assumed law; stated starting rows. |
| 8 | $|F'-F|\le 2q\sqrt{ab}/(1+q^2)\le L(q)=q(1-q)/(1+q^2)$; maximum $(\sqrt2-1)/2$ only at $q=\sqrt2-1$, realized by two misses. | Diameter bound, AM–GM, explicit family $H_A=(t,\ii t)$, and exact peak identity. | Theorem 4, eq. (10) | PROVED | $0<q<1$; same immediate probabilities. |
| 9 | Partner and joint total-variation distances are $q\Delta/(1+q^2)$ and $q\Delta/(1-q^2)$; sharp joint bound $q/(1+q)$. | Even $n$ cancel; odd $n$ contribute $q^{2k+1}\Delta$. | Theorem 5, eq. (11) | PROVED | Equal immediate probabilities, $q<1$. |
| 10 | A four-state classical cycle reproduces the stopped $(N,J)$ law; when $a\ne b$ it permits $v$ values excluded by $v^2\le ab$. | Cycle exits $c\pm w_n$ with advance probability $q$; compare $|v|\le c$ with $|v|\le\sqrt{ab}$. | Section 8 | PROVED | $q<1$ for the strict comparison; same $u,v,q$ in the cycle. |
| 11 | For $q>0$, $S$ is attainable iff $(S-a-qc)^2\le q^2ab$. | $v=(S-a)/q-c$ plus Theorem 2 attainability. | Corollary 6, eq. (12) | PROVED | Fixed rates from a preparation; $q>0$. |
| 12 | The determinant/contact law describes real three-participant meetings. | Marked `[Assumed]`; scope section states a physical test still needs preparation, observation, and sampling analysis. | Abstract; Sections 2 and 8 | ASSUMED | Preparation, readout, orientation, and empirical bridge not supplied. |

## 3. Problems

**P0: none found in the conditional mathematics.** I found no material algebraic error in the rotation, forecast, interval, return condition, sharp bound, total-variation formulas, or two-contact test.

**P1 — Physical scope is not established.** Location: title/metadata, abstract, `[Assumed]` blocks, and Section 8. Evidence: the row law and contact update are explicitly assumed, and no preparation or readout evidence is supplied. Consequence: the theorems are correct only as statements about the specified model; they do not establish an empirical “law of Exchange Physics.” Remedy: retain the conditional qualification in the abstract and title framing, or add an empirical protocol and data before making a physical claim.

**P1 — External citations and links were not supplied.** Location: bibliography items [1]–[4], `\sourcelink`, and README links. Evidence: the exhibits do not include the cited works, and [1] is the author’s own preprint. Consequence: provenance of the contact rule and contextual claims are unverified, although the proofs are self-contained once the rule is assumed. Remedy: supply the cited sources or remove any load-bearing reliance on them.

**P1 — Reproducibility was inspected, not executed.** Location: `README.md`, `SHA256SUMS`, `reproduce.py`, and `recognitionphysics-paper.sty`. Evidence: no execution log is supplied, and `fonts/` and `brand/` are referenced by the style file but absent from the supplied inventory. Consequence: the numerical harness looks carefully designed, but hash verification, test execution, and PDF typesetting remain unverified in this review. Remedy: run `reproduce.py` from a clean copy, publish the log, and either include the font/brand files or state explicitly that numerical reproduction is independent of typesetting.

**P2 — Code corroborates families, not the general theorems.** Location: `encounters.py`, `tests/test_paper.py`. Evidence: checks use Gaussian-integer rows, phase variations, and selected degenerate cases; the README itself says the code does not replace the general proofs. Consequence: this is acceptable corroboration, but the code should not be described as a proof. Remedy: keep the current limitation statement.

**P2 — Minor presentation inconsistencies.** Location: `recognitionphysics-paper.sty` comment about a cyan logo versus gray color definitions; README font/brand statement versus `SHA256SUMS`. Consequence: cosmetic only. Remedy: align comments and inventory.

**P2 — Some theorem statements rely on preamble ranges.** Location: Theorem 5 and Corollary 6. Evidence: the $q<1$ and $q>0$ restrictions are stated in surrounding text. Consequence: a reader quoting the theorems in isolation could miss the range. Remedy: restate the range inside each theorem statement.

## 4. What is solid

I independently reconstructed the central rotation. From $x'=(x+\ii y)/\sqrt2$ and $y'=(y+\ii x)/\sqrt2$, $|x'|^2=(a+b+2\Im(x\operatorname{conj}(y)))/2=c+v$, $|y'|^2=c-v$, and $x'\operatorname{conj}(y')=\Re(x\operatorname{conj}(y))-\ii u$, so $(u,v)\mapsto(v,-u)$. Pairing $n=2k$ and $n=2k+1$ then gives $F=\frac12+(u+qv)/(1+q^2)$.

I also reconstructed the interval argument. Since $z=x\operatorname{conj}(y)$ satisfies $(\Re z)^2+v^2=ab$, $|v|\le\sqrt{ab}$. Scaling $H_B$ by a unit-modulus $\lambda$ leaves $T$, $a$, $b$, and $q$ unchanged while sending $z\mapsto\lambda z$, so every admissible $v'$ is attainable without changing $A$’s row or $T$.

The peak identity checks directly: with $r=\sqrt2-1$ and $r(r+2)=1$, $r/2-L(q)=[(r+2)q^2-2q+r]/[2(1+q^2)]=(r+2)(q-r)^2/[2(1+q^2)]$. The equal-thirds values $D=3$, $(q,u,v)=(1/3,0,-1/3)$, $F=2/5\to3/5$, and the one-miss values $D=7$, $u=v=2/7$, $F=41/50\to37/50$ also recompute correctly. The residue masses $(54,18,6,2)/80$ and B-units $32$ versus $48$ are consistent with the conditional table. These results are solid within the assumed model; the code inspection supports the examples but does not prove the general statements.

## 5. Confidence

| Claim | Probability | Reason |
|---|---:|---|
| 1–4 | 0.98 | Direct determinant and geometric-series derivations; no hidden sign or normalization error found. |
| 5 | 0.97 | Phase-scaling converse is explicit and preserves $T$ and $A$’s row. |
| 6–7 | 0.98 | Mod-four table and explicit examples recompute exactly. |
| 8 | 0.98 | AM–GM bound, explicit realizing family, and peak identity verified independently. |
| 9–11 | 0.97 | Summations and $S$–$v$ relation are elementary and checked against examples. |
| 12 | 0.05 | No empirical preparation, readout, or experimental evidence is supplied. |
| Numerical reproduction as implemented | 0.90 | Code and generated data were read and spot-checked, but not executed and hashes were not verified here. |

Overall assessment: the conditional mathematical claims are correct as stated, while the physical-law interpretation is unestablished. Probability: 0.96.

## 6. What would change my mind

- **Upgrade the theory verdict to ACCEPT:** supplied evidence that the row preparation, determinant probabilities, and contact update can be realized and observed for real participants, plus independent confirmation of the cited contact-rule source.
- **Downgrade the theory verdict to REJECT:** an explicit $H$ with $D>0$ violating the rotation, forecast formula, interval, return condition, or two-contact test; or a proof that the phase-scaling construction changes $T$.
- **Upgrade engineering utility to BUILD ON:** a clean-room run of `reproduce.py` with matching hashes, a successful `lualatex` build including fonts and brand mark, and a general complex-row implementation beyond the tested Gaussian-integer families.
- **Downgrade engineering utility to DO NOT BUILD:** a failing clean run, a hash mismatch, or a demonstrated circularity in `verify_tables` or `check_paper.py` that lets a wrong manuscript or data file pass.

## 7. Not checked

- Execution of `reproduce.py`, `check_paper.py`, `tests/test_paper.py`, or `encounters.py`; therefore SHA256 verification and test passage were not observed.
- Compilation of `main.tex` with `lualatex`; the supplied `paper.txt` was treated as text evidence, not as proof that the PDF builds.
- Resolution of any URL, including the GitHub source link, paper links, and bibliography links.
- The contents of cited works [1]–[4], including whether [1] establishes the symmetric contact rule.
- The presence or licensing of `fonts/` and `brand/` files outside the supplied inventory.
- General complex-row behavior beyond the proof and the Gaussian-integer families exercised in the code.