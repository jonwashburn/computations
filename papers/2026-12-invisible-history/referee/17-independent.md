# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: N/A (pure theory)
The central conditional mathematics is sound: under the explicitly assumed determinant probabilities and symmetric $+i$ contact rule, the quarter-turn, first-encounter law, full $F$ interval, return criterion, sharp bound and total-variation formulas follow, and the equal-thirds $40\%$ to $60\%$ example is correct. The scope is the assumed three-participant model with $D>0$ and, for first-encounter statements, $q<1$; the exhibits do not establish that this law describes a physical system. The strongest concern is therefore not an internal counterexample but the gap between a proved conditional model and any claim about Exchange Physics in nature, together with a few inherited-hypothesis and wording ambiguities. The exact-arithmetic code and text comparisons are useful regression checks, but they do not replace the proofs and were not executed in this review. I therefore accept the theorems only in narrowed, conditional scope.

## 2. Claims

| Claim | Support | Location | Assessment | Necessary hypotheses |
|---|---|---|---|---|
| Determinant probabilities sum to one | Cauchy–Binet identity for a $3\times2$ matrix | §2, eq. (1) | PROVED | $D=\det(H^\dagger H)>0$ |
| Contact update preserves $T$, $q$ and the selected-pair determinant | Two-row unitary with determinant one | §2, eq. (2) | PROVED | Update applied to the selected pair only; orientation splitting is assumed |
| A BC miss sends $(u,v)$ to $(v,-u)$ | Direct algebra for $x'= (x+iy)/\sqrt2$, $y'=(y+ix)/\sqrt2$ | §2, eqs. (3)–(4) | PROVED | BC miss only; A row fixed during the miss |
| Joint law of $(N,J)$ and $F=\frac12+(u+qv)/(1+q^2)$ | Geometric sum over the period-four sequence $w_n$ | Theorem 1, eqs. (5)–(6) | PROVED | $0\le q<1$ |
| $S$ determines the whole joint law at fixed rates | Invert $S=a+q(c+v)$ to recover $v$ | §3, eq. (7) | PROVED | Fixed $a,b,q$; $q>0$ for inversion, $q=0$ trivial |
| At fixed $a,b,q$, $F$ ranges over $[M-R,M+R]$, even fixing A row and $T$ | Bound $|v|\le\sqrt{ab}$ plus phase rescaling of B row | Theorem 2, eq. (8) | PROVED | $q<1$; same $a,b,q$ |
| A positive-probability miss sequence restores rates and changes $F$ iff $q>0$, $v\ne0$, $u\in\{v,0,-v\}$ | Iterate the quarter-turn modulo four | Theorem 3, eq. (9) | PROVED | Specified starting $H$; existence of a 1-, 2- or 3-miss sequence |
| Sharp bound $|F'-F|\le 2q\sqrt{ab}/(1+q^2)\le L(q)$, maximum $(\sqrt2-1)/2$ at $q=\sqrt2-1$ | Diameter bound, AM–GM, explicit $H_A=(t,it)$ construction, and the $r$-identity | Theorem 4, eq. (10) | PROVED | Same immediate probabilities; $0<q<1$ |
| Partner and joint total-variation distances are $q\Delta/(1+q^2)$ and $q\Delta/(1-q^2)$ | Even $n$ cancel; odd $n$ contribute $q^{2k+1}\Delta$ | Theorem 5, eq. (11) | PROVED | Equal immediate probabilities; inherited $q<1$ |
| A four-state classical cycle reproduces the stopped law, and $S$ is determinant-attainable iff $(S-a-qc)^2\le q^2ab$ | Absorbing-chain construction; $v^2\le ab$ | §8, Corollary 6, eq. (12) | PROVED | $q>0$ and inherited $q<1$; fixed $a,b,q$ |
| Equal-thirds example gives $F=2/5\to3/5$; one-miss example gives $41/50\to37/50$ | Direct computation of $D,a,b,q,u,v$ for the stated rows | §5 | PROVED | Stated starting rows; conditioning on the stated BC prefix |
| The determinant/contact law is a physical Exchange Physics law, as in prior work and the interactive presentation | Marked [Assumed]; citations and links only | Abstract, §2, §8, README | ASSUMED / IDENTIFIED | No preparation, measurement or external-source evidence supplied |

## 3. Problems

**P0: none.** No material mathematical error, misleading central conclusion or unusable core calculation was found.

**P1: none.** The strongest counterexamples I tested — dropping the requirement that $a$ and $b$ match, allowing the classical value $v=c$ when $a\ne b$, and the edge cases $q=0$ and $ab=0$ — are correctly excluded by the stated hypotheses.

**P2 findings**

1. **Inherited $q<1$ hypothesis.** Location: Theorem 5 and Corollary 6. Evidence: §3 says “Take $0\le q<1$ from here on,” but the later statements do not restate it. Consequence: quoted in isolation, $q=1$ would make $F$ and the joint total-variation formula undefined or degenerate. Remedy: restate $0\le q<1$ in Theorem 5 and $0<q<1$ in Corollary 6.

2. **Existence wording in Theorem 3.** Location: Theorem 3 statement. Evidence: the proof establishes existence of a one-, two- or three-miss sequence, not a property of every sequence. Consequence: a literal reading as “a given sequence” is ambiguous. Remedy: prefix the statement with “there exists a finite sequence.”

3. **“A’s state is unchanged.”** Location: abstract. Evidence: during BC misses only A’s row is unchanged; B and C rows and $v$ change. Consequence: the phrase overstates what is invariant. Remedy: say “A’s row is unchanged.”

4. **Direction of the classical comparison.** Location: abstract and §8. Evidence: the four-state cycle reproduces laws arising under (1)–(2), but not every classical cycle with $|v|\le c$ is determinant-realizable when $a\ne b$. Consequence: the abstract sentence can be misread as a converse. Remedy: qualify it as “every law arising under the exchange law.”

5. **External evidence not supplied.** Location: reference [1], interactive-table claims in the README, PDF and source links, and the `fonts/` and `brand/` assets. Evidence: these are not in the supplied exhibits except as names or URLs. Consequence: prior-rule attribution, interactive-table claims and typesetting completeness are unverified. Remedy: supply the cited preprint and interactive material, or mark them explicitly as external.

6. **Verification code is not a proof.** Location: `check_paper.py`, `tests/test_paper.py`, `referee/verify_scope.py`, `referee/RUN.txt`. Evidence: the README itself states the code does not replace the general proofs. Consequence: passing regression tests would not by themselves prove Theorems 1–5 or Corollary 6. Remedy: treat the proofs as authoritative and the code as a consistency check.

## 4. What is solid

I reconstructed the quarter-turn independently. With $x=d_{BA}$, $y=d_{CA}$, a BC miss gives $x'=(x+iy)/\sqrt2$ and $y'=(y+ix)/\sqrt2$. Hence $|x'|^2=(a+b)/2+v=c+v$, $|y'|^2=c-v$, and $x'\overline{y'}=\Re(x\overline y)-iu$. Therefore $u'=(|x'|^2-|y'|^2)/2=v$ and $v'=-u$. This is the engine of the paper and it is correct.

I also reconstructed $F$. Summing even and odd $n$ separately gives $u\sum_k(-q^2)^k+qv\sum_k(-q^2)^k=(u+qv)/(1+q^2)$, while the $c$ terms sum to $1/2$. The same calculation gives $S=a+q(c+v)$ and $F=(S+q^2)/(1+q^2)$. The equal-thirds example checks directly: $D=3$, $(q,u,v)=(1/3,0,-1/3)$, so $F=1/2-(1/9)/(10/9)=2/5$ initially and $3/5$ after two misses.

The interval proof is sound. Since $|x\overline y|^2=ab$, $|v|\le\sqrt{ab}$. Conversely, scaling B’s row by a unit-modulus $\lambda$ preserves $T$, A’s row and all pair probabilities, while sending $z=x\overline y$ to $\lambda z$; choosing $\lambda=(\sqrt{ab-(v')^2}+iv')/z$ realizes every admissible $v'$. The sharp-bound identity also checks by expansion: with $r=\sqrt2-1$ and $r^2+2r=1$, $r(1+q^2)-2q(1-q)=r-2q+(r+2)q^2=(r+2)(q-r)^2$. The total-variation calculation is likewise correct: even $n$ have the same exit probabilities, while odd $n$ contribute $q^{2k+1}\Delta$ to the half-sum.

The code logic I inspected is consistent with these derivations: `read_rows` uses the correct $d$ and $D$ scalings, `run` sums four period terms and divides by $1-q^4$, and `variation` implements the odd-$n$ total-variation sum. The $q$-only counterexample is real: after one and after three misses in the equal-thirds example, $q=1/3$ but $F=1/5$ and $4/5$, a gap of $3/5>1/5$. This confirms that matching all three rates, not just $q$, is essential.

## 5. Confidence

| Claim | Probability | Reason |
|---|---:|---|
| 1. Normalization | 0.99 | Standard Cauchy–Binet identity; scope is clear |
| 2. Contact preservation | 0.98 | Unitary determinant-one argument reconstructs cleanly |
| 3. Quarter-turn | 0.99 | Direct algebra verified from scratch |
| 4. Joint law and $F$ | 0.98 | Geometric summation verified; $q<1$ scope explicit |
| 5. $S$ determines joint law | 0.98 | Linear inversion in $v$ is immediate |
| 6. Full interval | 0.98 | Bound and phase-rescaling converse both check |
| 7. Return criterion | 0.98 | Mod-four table is exhaustive |
| 8. Sharp bound and maximum | 0.98 | Construction and $r$-identity verified |
| 9. Total-variation formulas | 0.97 | Odd-$n$ sum verified; relies on inherited $q<1$ |
| 10. Classical cycle and two-contact test | 0.97 | Construction and $v^2\le ab$ test verified |
| 11. Numerical examples | 0.99 | $D$, rates, $u$, $v$, $S$ and $F$ recomputed |
| 12. Physical validity of the law | 0.10 | The exhibits label the law assumed and supply no physical preparation or measurement evidence |

Overall assessment: the narrowed conditional claims are correct. Probability: 0.96.

## 6. What would change my mind

Evidence that would upgrade the verdict toward unconditional acceptance would be an independent physical protocol that prepares the stated rows, observes pair outcomes, estimates $a$, $b$, $q$, $S$ and $F$ with sampling error, and confirms the determinant bound in a case with $a\ne b$ where the classical cycle predicts a forbidden $S$. Supplying reference [1] and showing it uses exactly the same orientation-splitting and $+i$ rule would also remove an attribution gap.

Evidence that would reject the conditional theorems would be an explicit $H$ with $D>0$ and $q<1$ violating the quarter-turn, the interval bound, the return criterion or the sharp bound; a proof that the two orientations do not give the same update; or a fresh clean execution of `reproduce.py` showing a mismatch between `main.tex` and the generated data. A demonstration that the Cauchy–Binet normalization fails for the stated row ordering would also be decisive.

## 7. Not checked

I did not execute any Python, LaTeX or hash-verification command, so `referee/RUN.txt` is treated only as supplied evidence, not as my own run. I did not verify the SHA-256 digests, resolve the PDF, GitHub or interactive links, inspect the interactive table, read reference [1], compile `main.tex` with the supplied style and fonts, or check all 602 rows of `generated/bound.csv` individually; I checked the generating formula and sampled rows instead. I also did not assess bibliography accuracy beyond the titles and sections shown in the exhibits. A fresh `reproduce.py` run in a clean directory, a `lualatex` build, independent hash verification, and supply of the external preprint and interactive material would resolve these items.