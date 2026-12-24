# Companion Verification Package: Unitary Phase Turning, Spin-1/2, and the Born Rule on Reversible Complex Pairs

Self-contained, MIT-licensed Python verification package for:

**Jonathan Washburn**, *Unitary Phase Turning, Spin-1/2, and the Born Rule on Reversible Complex Pairs: Exact Constructions, Obstructions, and Additional Premises* (Preprint, Version 1.0, 23 December 2026).

## One-Command From-Scratch Reproduction

Create a clean virtual environment with the three pinned packages in `requirements.txt` (`numpy`, `matplotlib`, `mpmath`) and run:

```bash
python3 reproduce.py --from-scratch /tmp/quantum_turning_repro
```

This command:
1. Refuses optimized Python flags (`-O` / `PYTHONOPTIMIZE`) so all runtime assertions remain active.
2. Refuses any pre-existing non-empty target directory so no cached intermediate can influence the run.
3. Fails loudly if any required source script (`reproduce.py`, `check_paper.py`, `model/*.py`) or `paper/main.tex` is missing.
4. Copies only source scripts and `paper/main.tex` into `/tmp/quantum_turning_repro/src/` and recomputes all outputs under single-threaded deterministic settings with fixed RNG seed `20261223`.
5. Exports `outputs/results.json`, `outputs/fixtures.json`, `outputs/TESTS.txt` (expected values printed before each assertion), six provenance-tagged CSV tables under `outputs/tables/`, and three vector PDF figures under `outputs/figs/`.
6. Runs `check_paper.py` to parse `paper/main.tex` directly and verify Tables 1--3 (including the $N=256$ deficit $6.36\times 10^{-7}$), the Section 2 worked values ($9/8$, $1/2$, $2/3$, $1$, and $\operatorname{diag}(\sqrt{3/2},\sqrt{1/2})$), the displayed rational fractions $u_1,\dots,u_4$, Taylor directions, and 8-digit intermediate bounds in Theorem 5, the Section 3.1 general-$t$ moments, Bessel values ($2K_0(1)$, $2K_{4i}(1)$), eighth derivative $-43$, and zero-crossing bracket $r\in(1.9,2.0)$, the Section 4 algebraic formulas \eqref{eq:U-alg} and \eqref{eq:theta-taylor}, the Section 5 countermodels ($V_z, W_z, U_{\mathrm{disc}}, Y_z$), the counterexample values in Propositions 4, 13, and 14 ($225/32$, $4617/15625$, $11008/15625$, $11/128$, $5/32$, $13/16$), and the anchored inequalities in Theorems 1, 5, 6, and 16.

## Running the Adversarial Test Suite

```bash
python3 -m unittest discover -s tests -v
```

The test suite (`tests/test_adversarial.py`) verifies that regenerated `fixtures.json` matches the shipped `model/fixtures.json` (exact equality on integer/string/boolean fields, $10^{-12}$ tolerance on floating-point fields), mutates signs, flips anchored inequalities in Theorems 1, 5, 6, and 16 (including testing `\le 20` and `\le 2\sqrt{2}` against the classical CHSH bound), reverses all four Taylor directions $k_1,\dots,k_4$, corrupts all four displayed fractions $u_1,\dots,u_4$ in Theorem 5's proof, injects typos into cubic bases, 8-digit Taylor intermediates, general-$t$ moments, $-43$, $r=1.9$, $2K_{4i}(1)$, mirror equations, and $6.36\times 10^{-7}$, swaps Table 2 rows, and corrupts Section 2 and counterexample fractions ($2/3$, $1/2$, $9/56$, $0.295488$, $11/128$, $5/32$, $13/16$, $7.03125$, $225/32$, $Y_z$) to confirm `check_paper.py` catches each defect. It also tests all countermodels directly (including independent 50-digit `mpmath.eigsy` Gram eigenvalues, multi-$t$ Gram-PSD failures at $t=0.5,1.0,2.0$, the linear mirror parametrization $d=\tan(\pi/4-E/4)$, the discontinuous $\mathrm{SU}(2)$ countermodel $U_{\mathrm{disc}}$, the continuous no-$4\pi$-return countermodel $Y_z$, the $W_z$ fringe discrepancy, and the $\mathbb{C}^3$ failure of $g(u)=3u^2-2u^3$) and verifies that `-O`, dirty target directories, and missing-manuscript packages fail loudly.

## Numerical Precision and Epistemic Provenance

Arithmetic precision by quantity:
- **Exact rational arithmetic (`fractions.Fraction`):** $J(r^m)$, $K_J(r^m, 1)$, $Q_J(c)$, cubic bases and fourth-power / inverse-quartic Taylor bounds in Theorem 5, bounded non-unitary price $225/32$, and normalized-Born countermodel fractions $4617/15625$, $11008/15625$, $11/128$, $5/32$, and $13/16$.
- **50-digit arbitrary precision (`mpmath`):** $K_{\exp}(r^m, 1)$, $Q_{\exp}(c)$, independent symmetric Gram eigenvalues of $G_{\exp}$ and $G_J$ via `mpmath.eigsy`, even moments $(m_2, m_4, m_6)$ across $t=0.5, 1.0, 2.0$, eighth derivative $-43$, Bessel Fourier values $2K_0(1)$ and $2K_{4i}(1)$, zero-crossing values at $r = 1.9$ and $r = 2.0$, Laplace integral verification for $Q_J(c)$, and the Hankel determinant $\operatorname{sech}(2) - \operatorname{sech}^2(1)$.
- **IEEE-754 double precision (`numpy`):** $5\times 5$ Gram eigenvalue spectra (cross-checked against 50-digit `mpmath.eigsy` to $< 10^{-12}$), $9\times 9$ multi-$t$ Gram spectra at $t=0.5, 1.0, 2.0$, two-mirror matrices (both $d = e^{-E/2}$ and $d = \tan(\pi/4 - E/4)$) and $N^{-2}$ Trotter scaling, Hopf and $\mathrm{SU}(2)/\mathrm{U}(2)$ rotation orbits (including $V_z$, $W_z$, $U_{\mathrm{disc}}$, and $Y_z$), CHSH/Tsirelson matrix checks, and the randomized matrix suite (`25` unimodular trials, `10` non-unimodular negative controls, `25` Pauli-average pairs, `15` random Tsirelson operator quadruples checked by exact operator spectral norm $\|S\|_2$).

Epistemic provenance tags used across the paper and package:

| Tag | Meaning |
| :-- | :-- |
| `[Proved]` | Analytical theorem proved directly on the page from its stated hypotheses. |
| `[Calculated]` | Concrete rational, 50-digit, or double-precision numerical/matrix evaluation in `model/engine.py`. |
| `[Model input]` | Explicit parameter or coordinate choice (e.g., $r = 7/4$, reflections $R_1, R_2$, and $d = e^{-E/2}$). |
| `[Derived bound]` | Derived mathematical or cited literature bound (e.g., CHSH bound $2$, Tsirelson bound $2\sqrt{2}$). |
| `[Assumed]` | Explicit physical or operational premise (P1--P3, physical 3D identification of $(x,y,z)$, continuous phase-fixing condition such as $\det U(\theta) = 1$ with $U(0) = I$, magnitude-only Born weight and additivity, tensor-product state $|\Phi^+\rangle$ and $\mathbb{C}^4$ expectation rule). |

## Sensitivity Notes

- **Five-point $\exp(-J)$ obstruction and multi-$t$ checks:** $Q_{\exp}(r) < 0$ already as $r \to 1^+$ (eighth central difference scaling as $-43(\ln r)^8$), reaches $-0.080075$ near the trough at $r = 7/4$, stays negative at $r = 1.9$, and crosses zero before $r = 2.0$; the elementary decimal enclosure $Q_{\exp}(c) < -0.00936 < 0$ retains nearly $10^{-2}$ margin below zero. Even for $t = 2 > 3/2$ (where $m_4^2 \le m_2 m_6$ holds), the $9\times 9$ Gram matrix of $\exp(-2J)$ at $r = 7/4$ has minimum eigenvalue $-6.88 \times 10^{-3} < 0$.
- **Born exponent uniqueness:** Perturbing $p = 2$ by $\pm 0.01$ produces an orthogonal-additivity violation exceeding $3 \times 10^{-3}$ on the unit-norm pair $(1/\sqrt{2}, 1/\sqrt{2})$. On normalized pairs alone in $\mathbb{C}^2$, non-Born rules such as $g(u) = 3u^2 - 2u^3$ satisfy exact basis normalization, but fail on normalized $\mathbb{C}^3$ ($13/16 \neq 1$).
- **Two-mirror fine-step convergence:** Dividing $E = 1$ into $N$ equal steps reduces $1 - N\varphi(1/N)$ as $1/(24N^2)$, reaching $6.36 \times 10^{-7}$ at $N = 256$.

## What This Code Checks and Does Not Check

**Checked by this package:**
- Exact rational and 50-digit calculations for the five-point $r = 7/4$ ladder, independent 50-digit `mpmath.eigsy` Gram eigenvalues, Taylor enclosures, general-$t$ moments and multi-$t$ Gram spectra ($t = 0.5, 1.0, 2.0$), $t = 1$ Bessel values, bounded non-unitary counterexample, and normalized-Born countermodel (including its $\mathbb{C}^3$ failure).
- Double-precision matrix identities, spectra, orbits (including $V_z$, $W_z$, $U_{\mathrm{disc}}$, and $Y_z$), alternative linear mirror parametrization, CHSH/Tsirelson spectral-norm bounds, and deterministic-seed randomized verification with negative controls.
- Agreement between `paper/main.tex` and regenerated numerical outputs on the specific tables, worked Section 2 examples, mirror equations, countermodels, fractions, Taylor intermediate bounds, and anchored inequalities listed above.

**Not checked by this package:**
- General analytical proofs (which stand or fall by mathematical proof in the manuscript, not numerical sampling), nor prose statements outside the explicit patterns listed in `check_paper.py`.
- Whether physical systems obey Premises P1--P3 or the additional operational assumptions (physical 3D identification of $(x,y,z)$, continuous phase-fixing condition, magnitude-only Born additivity, tensor-product state preparation).
- Interacting multi-body quantum field theory, measurement collapse, curved spacetime gravity, or Standard Model constants.

## Integrity

Checksums for all distributed files are recorded in `SHA256SUMS` and can be verified with:

```bash
sha256sum -c SHA256SUMS
```

## License

MIT License. Copyright (c) 2026 Jonathan Washburn. See `LICENSE`.
