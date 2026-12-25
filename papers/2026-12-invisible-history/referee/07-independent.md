# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: N/A (pure theory)
Under the explicitly assumed determinant probabilities and symmetric $+i$ contact, BC misses rotate the pair $(u,v)$ by a quarter turn, which yields an exact joint law for the first A encounter, a full forecast interval at fixed rates, a return criterion, a sharp bound $L(q)$ maximized at $q=\sqrt2-1$, and a two-contact test stricter than a classical four-state cycle when $a$ differs from $b$. The scope is conditional mathematics for the stopped first-encounter experiment only, and no physical preparation, measurement procedure, or empirical evidence for the law is supplied. The strongest concern is external rather than internal, because the law and its prior attribution rest on assumed or cited sources not included in the exhibits, while the reproduction code checks examples and text agreement rather than proving the general theorems. Practical usefulness is therefore mathematical only, with no deployable physical capability following from the exhibits.

## 2. Claims

| Claim | Location | Support | Assessment | Necessary hypotheses |
|---|---|---|---|---|
| Determinant probabilities sum to one | `main.tex`, Eq. (1), §2 | Cauchy–Binet for a $3\times2$ matrix $H$ gives $\sum_{i<j}|\det(H_i,H_j)|^2=\det(H^\dagger H)=D$ | PROVED | $D>0$; $H$ has three rows in $\mathbb C^2$ |
| Contact preserves $T$ and the selected pair determinant | `main.tex`, Eq. (2), §2 | The two-row matrix $\frac1{\sqrt2}\begin{pmatrix}1&i\\ i&1\end{pmatrix}$ is unitary with determinant $1$ | PROVED | Update is exactly as assumed; both orientations give the same update |
| A BC miss sends $(u,v)$ to $(v,-u)$ while $q$ stays fixed | `main.tex`, Eqs. (3)–(4), §2 | Direct expansion of $x'=(x+iy)/\sqrt2$ and $y'=(y+ix)/\sqrt2$ gives $|x'|^2=c+v$, $|y'|^2=c-v$, and $\operatorname{Im}(x'\overline{y'})=-u$ | PROVED | Only BC contacts occur; $A$ row and $T$ are unchanged by a BC contact |
| Joint law of $(N,J)$ and forecast $F=\frac12+(u+qv)/(1+q^2)$ | `main.tex`, Theorem 1, Eqs. (5)–(6) | $n$ misses have probability $q^n$; exit probabilities are $c\pm w_n$; geometric summation gives the forecast | PROVED | $0\le q<1$; each contact is sampled with the current pair probabilities |
| $S$ determines the whole joint law at fixed rates | `main.tex`, §3, Eq. (7) | $S=a+q(c+v)$ recovers $v$ when $q>0$; when $q=0$, $A$ participates immediately | PROVED | $a,b,q$ fixed; $S$ is the two-contact $B$-first probability |
| At fixed $a,b,q$, $F$ ranges over the full closed interval $[M-R,M+R]$ and every point is attainable with $A$ row and $T$ fixed | `main.tex`, Theorem 2, Eq. (8) | $|v|\le\sqrt{ab}$ from $|x\overline y|^2=ab$; multiplying $B$'s row by a unit-modulus $\lambda$ preserves $T$ and all rates while rotating $z=x\overline y$ | PROVED | $q<1$; $D>0$; phase rotation is allowed as a preparation change |
| A positive-probability miss sequence restores all rates and changes $F$ iff $q>0$, $v\ne0$, and $u\in\{v,0,-v\}$ | `main.tex`, Theorem 3, Eq. (9) | Mod-4 table: rate restoration requires the new first coordinate to equal $u$, which forces the new second coordinate to be $-v$ | PROVED | Finite consecutive BC misses; $q$ constant during the string |
| Sharp bound $|F'-F|\le 2q\sqrt{ab}/(1+q^2)\le L(q)$, with maximum $(\sqrt2-1)/2$ at $q=\sqrt2-1$, realized by two misses | `main.tex`, Theorem 4, Eq. (10) | Diameter of Theorem 2 plus $2\sqrt{ab}\le a+b$; explicit $H_A=(t,it)$ construction gives $u=0$, $v=-c\to c$; identity for $r/2-L(q)$ uses $r^2+2r=1$ | PROVED | $0<q<1$; the two preparations share $a,b,q$ |
| Total-variation distances are $q\Delta/(1+q^2)$ for $J$ alone and $q\Delta/(1-q^2)$ for $(N,J)$ | `main.tex`, Theorem 5, Eq. (11) | Even $n$ contribute zero; odd $n=2k+1$ contribute $q^{2k+1}\Delta$ after the factor $1/2$ in total variation | PROVED | Same $a,b,q$; $\Delta=|v'-v|$; $q<1$ |
| A classical four-state cycle reproduces the stopped $(N,J)$ law, but the determinant law imposes the stricter test $(S-a-qc)^2\le q^2ab$ when $a\ne b$ | `main.tex`, §8, Corollary 6, Eq. (12) | Classical exits $c\pm w_n$ and advance probability $q$ give Eq. (5); determinant attainability is exactly $v^2\le ab$ | PROVED | Stopped first-encounter experiment only; $q>0$ for the $S$ test |
| Equal-thirds example gives $40\%\to60\%$; one-miss example gives $41/50\to37/50$ | `main.tex`, §5; `generated/snapshots.csv`, `generated/results.json` | Direct determinant calculations give $D=3$, $(q,u,v)=(1/3,0,-1/3)$ and $D=7$, $(q,u,v)=(1/7,2/7,2/7)$ | PROVED | The stated starting rows $H_A=(1,i)$ or $(1,1-2i)$, $H_B=(1,0)$, $H_C=(0,1)$ |
| The determinant/contact law itself is a physical law | `main.tex`, §2, marked [Assumed] | Stipulated in the paper; no preparation, measurement, or empirical test is supplied | ASSUMED | None supplied; this is a modelling assumption, not a derived result |

## 3. Problems

No P0 findings. No P1 findings.

**P2 — External citations are not supplied.** The symmetric contact rule is attributed to [1], and the classical comparison cites [2]–[4], but none of those sources is in the exhibits. Consequence: attribution and the “studied in” claim cannot be verified here, although the proofs use only the explicitly stated update and elementary Markov-chain definitions. Remedy: supply the cited sources or soften the attribution.

**P2 — Typesetting assets are missing from the supplied set.** `recognitionphysics-paper.sty` requires `fonts/` files and `brand/recognition-physics-mark.pdf`, neither of which appears in `SHA256SUMS` or the exhibits. Consequence: the `lualatex` instruction cannot be executed from the supplied files alone; the numerical reproduction is explicitly independent of typesetting. Remedy: include the assets or state that only the numerical reproduction is supplied.

**P2 — Code checks examples and text, not general theorems.** `encounters.py` and `tests/test_paper.py` verify the two named preparations, selected phase variations, selected $q$ values, and agreement between `main.tex` and computed values. The README correctly says the code does not replace the general proofs. Consequence: the code must not be cited as a proof of Theorems 1–5 or Corollary 6. Remedy: keep the analytic proofs as the primary evidence, as the paper does.

**P2 — `reproduce.py` does not diff fresh outputs against the supplied `generated/` files.** It hash-checks the supplied files and regenerates fresh files that are internally verified, but it does not compare the fresh directory with the supplied `generated/` directory. Consequence: a wrong supplied `generated/` file with an updated hash would not be caught by `reproduce.py` alone; `check_paper.py --verify-data` is the separate check. Remedy: add an explicit fresh-versus-supplied comparison or document the two-step check more prominently.

**P2 — Abstract wording omits “stopped”.** The abstract says a classical four-state cycle reproduces every waiting and partner law; §8 correctly restricts this to the stopped first-encounter experiment. Consequence: minor risk of overreading as a claim about the full post-encounter process. Remedy: add “stopped” in the abstract.

## 4. What is solid

**Rotation and forecast, reconstructed independently.** With $x=d_{BA}$, $y=d_{CA}$, $a=|x|^2$, $b=|y|^2$, $c=(1-q)/2$, $u=(a-b)/2$, and $v=\operatorname{Im}(x\overline y)$, a BC contact gives $x'=(x+iy)/\sqrt2$ and $y'=(y+ix)/\sqrt2$. Expanding $|x+iy|^2$ gives $a+b+2v$, so $|x'|^2=c+v$; similarly $|y'|^2=c-v$. Also $x'\overline{y'}=\operatorname{Re}(x\overline y)-iu$, so the new $v$ is $-u$ and the new $u$ is $v$. Hence $(u,v)\mapsto(v,-u)$. Summing $q^n(c+w_n)$ over $n$ gives $c/(1-q)=1/2$ plus $(u+qv)/(1+q^2)$, because $w_{n+2}=-w_n$. This is valid for $0\le q<1$ under the assumed sequential sampling rule.

**Full interval, reconstructed independently.** Since $|x\overline y|^2=ab$, $v^2\le ab$. Multiplying $H_B$ by $\lambda$ with $|\lambda|=1$ leaves $H_B^\dagger H_B$, hence $T$ and $D$, unchanged, and sends $z=x\overline y$ to $\lambda z$. For any target $v'$ with $(v')^2\le ab$, $\lambda=(\sqrt{ab-(v')^2}+iv')/z$ has modulus $1$ and gives $\operatorname{Im}(\lambda z)=v'$. This proves attainability with $A$'s row and $T$ fixed. The strongest counterexample would be a preparation with $|v|>\sqrt{ab}$ at the same $a,b$; none exists because $|z|^2=ab$.

**Sharp bound and maximizer, reconstructed independently.** The bound $2\sqrt{ab}\le a+b=1-q$ gives $L(q)=q(1-q)/(1+q^2)$. For $r=\sqrt2-1$, $r^2+2r=1$, and $r/2-L(q)=[(r+2)q^2-2q+r]/[2(1+q^2)]=(r+2)(q-r)^2/[2(1+q^2)]$, so the maximum is unique at $q=r$. The construction $H_B=(1,0)$, $H_C=(0,1)$, $H_A=(t,it)$ with $t^2=(1-q)/(2q)$ gives $D=1/q$, $a=b=c$, $u=0$, $v=-c$, and two misses send $v$ to $c$.

**Residue calculation, reconstructed independently.** At $q=1/3$, $\Pr(N\equiv j\bmod4)=(1-q)q^j/(1-q^4)$ gives $(54,18,6,2)/80$. The initial conditional $B$ chances $(1/2,0,1/2,1)$ give $27+0+3+2=32$ units, i.e. $2/5$; after two misses $(1/2,1,1/2,0)$ give $27+18+3+0=48$ units, i.e. $3/5$. The odd classes differ by a factor $18/2=9$, so the effects do not cancel.

**Code inspection.** Statically, `encounters.py` uses exact `Fraction` and Gaussian-integer arithmetic, checks the scaled Gram matrix at each step, counts both orientations in `run`, and uses the period-4 tail factor $1-q^4$ in `variation`. `tables.py` has an independent `_independent_snapshot` reference for `results.json`, and `check_paper.py` compares tables, displays, figure marks, and ordered inline values against the calculations. This supports the numerical claims for the tested preparations; it does not by itself prove the general theorems.

## 5. Confidence

| Central claim | Probability | Reason |
|---|---:|---|
| Probabilities sum to one and contact preserves $T$ and selected determinant | 0.99 | Direct Cauchy–Binet and unitary/determinant calculation; no counterexample found |
| BC miss rotates $(u,v)$ and gives the joint law and forecast | 0.98 | Independently re-derived; edge cases $q=0$ and $q\to1$ are handled as stated |
| $S$ determines the joint law at fixed rates | 0.98 | Algebraic inversion $v=(S-a)/q-c$ for $q>0$ |
| Full interval $[M-R,M+R]$ with $A$ row and $T$ fixed | 0.98 | Bound and phase-rotation construction both check; $z=0$ and $q=0$ are degenerate singletons |
| Return criterion $q>0$, $v\ne0$, $u\in\{v,0,-v\}$ | 0.98 | Exhaustive mod-4 check; $n\equiv0\pmod4$ cannot change $F$ |
| Sharp bound $L(q)$ and maximizer $q=\sqrt2-1$ | 0.98 | AM–GM bound, explicit two-miss construction, and factorized identity verified |
| Total-variation formulas | 0.97 | Even/odd decomposition is exact; sharpness uses $\Delta\le1-q$ |
| Classical cycle reproduces stopped law; determinant test is stricter when $a\ne b$ | 0.97 | Classical exits match Eq. (5); $v^2\le ab$ is strictly stronger than $|v|\le c$ when $a\ne b$ and $q>0$ |
| Numerical examples $40\%\to60\%$ and $41/50\to37/50$ | 0.99 | Determinants and forecasts recomputed directly; generated files agree on inspection |
| Exchange law is physically true | 0.05 | No physical preparation, measurement, or empirical evidence is supplied; the paper marks it [Assumed] |

Overall assessment: the theorems are correct as conditional mathematics for the stopped first-encounter experiment under the stated assumed law. Probability: 0.97.

## 6. What would change my mind

**Evidence that would downgrade the verdict.** An explicit $H$ with $D>0$ violating $|v|\le\sqrt{ab}$, a BC update in either orientation that does not give $(u,v)\mapsto(v,-u)$, a preparation with the same $a,b,q$ but $F$ outside $[M-R,M+R]$, a miss sequence restoring rates and changing $F$ outside the stated criterion, or a failure of `reproduce.py`/`tests/test_paper.py` on execution would require rejection or major revision. A supplied [1] showing a different contact rule would also undermine the attribution and possibly the model definition.

**Evidence that would upgrade the physical interpretation.** A reproducible preparation and pair-observation protocol, a sampling-error analysis for $a,b,q,S$, and data showing a classical-cycle value such as $v=c$ at $a\ne b$ is excluded while the determinant bound holds would support a physical claim. Independent execution of the reproduction scripts and a successful PDF build from included assets would upgrade only the reproducibility assessment, not the physics.

## 7. Not checked

Not executed: no Python code was run, no SHA-256 hashes were verified, and no TeX compilation was attempted. Not fetched: no external links, citations [1]–[4], fonts, or brand assets were inspected. Not verified: the rendered `paper.txt` was read but not compared byte-for-byte with a fresh PDF build; the supplied `generated/` files were inspected for agreement with recomputed values but not regenerated. Resolution: run `python3 reproduce.py --from-scratch` in a clean environment, run `check_paper.py --verify-data` on the supplied `generated/` directory, compile `main.tex` with the missing `fonts/` and `brand/` assets included, and supply the four cited sources.