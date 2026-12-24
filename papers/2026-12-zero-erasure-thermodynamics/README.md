# Companion Verification Package: Zero-Erasure Thermodynamics

Companion code, exact fixtures, and automated manuscript verification for:

> Jonathan Washburn, *Thermodynamics and the Arrow of Time Alongside Zero-Erasure Causal Histories*, Preprint, Version 1.0 (23 December 2026).

Licensed under the MIT License (see `LICENSE`).

## Quick Reproduction (From Scratch)

Use Python 3.10+ with the pinned dependencies in `requirements.txt` (`numpy==2.2.6`, `matplotlib==3.10.9`). Do **not** pass `-O` or set `PYTHONOPTIMIZE`; `reproduce.py` refuses optimized runs so all runtime assertions remain active.

```bash
python3 reproduce.py --from-scratch /tmp/zero_erasure_scratch
```

What this single command does:
1. Refuses any pre-existing non-empty target directory (no cached intermediates) and requires `main.tex` (defaulting to bundled `paper/main.tex`, or override with `--paper /path/to/main.tex`, failing loudly if missing).
2. Copies only fresh source scripts (`model/`, `reproduce.py`, `check_paper.py`, `tests/test_adversarial.py`, `requirements.txt`) and `main.tex` into `<target>/`.
3. Pins deterministic single-threaded execution (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`, `PYTHONHASHSEED=0`, `MPLBACKEND=Agg`).
4. Regenerates `outputs/fixtures.json` (58 deterministic regression fixtures), `outputs/TESTS.txt` (119 pre-stated assertions plus end-to-end summary), `outputs/results.json`, CSV tables for Tables 1--3, and vector PDF figures (`fig2_reservoir_entropy.pdf`, `fig3_equilibrium_scaling.pdf`).
5. Performs structured regression comparison against shipped `model/fixtures.json` (exact equality on all integers, strings, true/false flags, and structure; tolerance `rel_tol=1e-11, abs_tol=1e-13` on floats; fails loudly if shipped `model/fixtures.json` is missing). Note that shipped `model/fixtures.json` is deterministic regression data generated from the same engine `model/engine.py`, not independent external verification, and `requirements.txt` pins package versions without runtime version enforcement.
6. Executes the standalone regression and manuscript-corruption test suite (`tests/test_adversarial.py`, 8 tests, 0 skipped) and `check_paper.py` (286 structured table, caption, and prose checks + 26 LaTeX text-presence checks), recording both summaries in `outputs/TESTS.txt`.

You can also run the regression and manuscript-corruption test suite directly on the shipped package without pre-built outputs:

```bash
python3 tests/test_adversarial.py
```

To verify distributed file checksums:

```bash
sha256sum -c SHA256SUMS
```

## Package Layout

- **`model/engine.py`**: Reference model implementing clockless Mazurkiewicz causal traces, double-entry conservation, incident event-ends, purely kinematic schedule coarse-graining and trace counterexample, unitary composition and $P U^\dagger P$ ledger/operator reversal, swap-reset projection, exact integer/rational combinatorial thermodynamics (Models I and II) with 151 direct count-quotient checks, 90 exhaustive inversion-boundary checks ($1 \le N \le 12$) plus the $(N_A=4, E_A=3; N_B=2, E_B=1)$ partner counterexample, pointwise Gaussian-bound checks at $N \in \{4, 10, 20, 50, 100, 200\}$, symmetric Model II variance checks and fixed-$N$ non-concentration (symmetric $\mathrm{Beta}(2,2)$ and asymmetric $\mathrm{Beta}(2,4)$ at $U = 1000$), numerical $(N+1)$-state macrostate Markov chain for the lazy Bernoulli-Laplace / complete-graph symmetric exclusion walk (including direct monotone-band Chebyshev entropy lower bound and schedule typicality), general binary-reservoir Markov chains (including positive-temperature pair $N_A = N_B = 50, U = 20$, unequal pairs $(30, 50, 20)$ and $(2, 20, 10)$, and the large-size mode-vs-mean boundary example $(200, 100, 100, 67)$), cell-permutation and point-mass TV checks, explicit shell-bijection and single-swap drift counterexamples, Landau $g(100)$, random-swap ensembles, and equilibrium controls.
- **`model/fixtures.json`**: 58 deterministic regression fixtures generated from `model/engine.py` covering manuscript tables, captions, and controls.
- **`model/TESTS.txt`**: Complete assertion log with every expected value stated before each check (119 / 119 PASS plus canonical verification summary).
- **`paper/main.tex`**: Bundled copy of the manuscript verified automatically by `--from-scratch`.
- **`reproduce.py`**: Self-contained from-scratch builder and figure generator (generates Tables 1--3 and Figures 2--3; Figure 1 is authored in TikZ and Table 4 is authored in LaTeX).
- **`check_paper.py`**: Direct LaTeX parser performing 286 structured table, caption, and prose checks on all columns of Tables 1--3, Table 2 panel headings, Figure 2--3 captions, and dynamically formatted sentence-anchored prose values, plus 26 LaTeX text-presence checks on theorem inequalities and provenance tags.
- **`tests/test_adversarial.py`**: Standalone regression and manuscript-corruption test suite mutating signs, swapping coldnesses, testing odd/even inversion boundaries and the $(4,3;2,1)$ partner counterexample, deleting merged self-loops, breaking unitarity, verifying numerical chain mixing, positive-temperature pair relaxation, monotone-band entropy bounds, cell-permutation TV distance, drift counterexamples, and Corollary 1, checking `-O` and missing-paper refusal, and injecting 10 chosen corruptions into temporary copies of `main.tex` to confirm `check_paper.py` rejects all ten injected corruptions.
- **`requirements.txt`**: Pinned package versions.
- **`SHA256SUMS`**: SHA-256 manifest for all distributed companion files.

## Epistemic Provenance

We separate six non-overlapping provenance tags:

- **`[Proved]`**: Proved directly on the page in Sections 2--6 under stated finite hypotheses (note that Theorems 6--10 and Propositions 4--6 rely only on finite sets, bijections, combinatorial counts, and random swaps, independent of the causal-trace layer; Theorems 8--9 use symmetric half-filled Model I shells $N_A = N_B = U = N$ even, while Proposition 6 covers arbitrary binary pairs $(N_A, N_B, U)$ including positive-temperature pairs; several building blocks such as unitary composition, exact shell modes, bijective TV invariance, urn moment recursions, and the TV oscillation bound are standard textbook results reproved here for self-containedness).
- **`[Cited]`**: External results used without reproving them here: the Mazurkiewicz trace projection converse, Landauer's bit-restoration heat bound, the standard beta-binomial variance formula, the finite Markov chain convergence theorem, Hoeffding's without-replacement bound, and the standard Bernoulli-Laplace / random-transposition cutoff theorems (alongside the classical Ehrenfest urn and Kac ring precedents).
- **`[Argued]`**: Heuristic scaling argument not proved here: the $\frac{1}{2} N \ln N + c N$ cutoff constant for the lazy distinct-pair walk obtained by time-change scaling from the cited standard Bernoulli-Laplace cutoff theorem.
- **`[Calculated]`**: Computed directly by `model/engine.py` using exact integer/rational arithmetic (`math.comb`, `fractions.Fraction`) or double-precision linear algebra (`numpy`).
- **`[Model input]`**: Imported Exchange Physics pair kinematics, Model I binary occupation cells, Model II Einstein-solid oscillators, reading $0/1$ coordinates as classical cell occupations, and identifying excitation $E$ with energy (distinct from arrow-count net balance $\Phi$).
- **`[Assumed]`**: Physical assumptions not derived here: equal a priori microstate weighting ($\pi$), a low-entropy initial boundary state (Past Hypothesis, of which $\Omega_0 = 1$ in Model I at $U \in \{N_A, N_B\}$ is one extreme case), and independent uniformly random distinct-pair swap schedules (drawn independently across steps and of the initial microstate) or macrostate mixing in Theorem 9 and Proposition 6.

## Sensitivity Notes

- **Finite-size mode shift and fixed-$N$ non-concentration (Model II):** For $N_A = 20, N_B = 40, U = 60$, the exact uniform-measure mean is $\mathbb{E}[E_A] = 20$, while the exact one-quantum ratio at $(20, 40)$ is $1600/1599 > 1$, shifting the discrete mode to $E_A^* = 19$. Via $\lfloor (N_A - 1)(U + 1) / (N_A + N_B - 2) \rfloor$, the mode depends linearly on $U$ and monotonically (nonlinearly, since $N_A$ appears in both numerator and denominator) on $N_A$. For symmetric Model II ($N_A = N_B = n$), the cited beta-binomial variance $\mathrm{Var}_\pi(E_A/U) = (2n + U)/(4 U(2n + 1)) \to 0$ whenever both $n$ and $U$ grow (e.g., at $U = n^2, n = 100$, Chebyshev gives $P_\pi(|E_A - U/2| \ge 0.2U) \le 0.0318$, safe upper rounding). By contrast, Model II does not concentrate at any fixed $N_A, N_B \ge 2$ as $U \to \infty$ (weak limit $\mathrm{Beta}(N_A, N_B)$, Proposition 4, `[Proved]`; at $N_A = N_B = 2$, limiting tail $0.432$, exact $0.4343$ at $U = 1000$; at asymmetric $N_A = 2, N_B = 4$, limiting tail $P(|E_A/U - 1/3| \ge 0.2) = 0.2835$ and variance $2/63$, exact finite tail $0.2853$ and variance $0.0319$ at $U = 1000$).
- **Tail bound tightness (Theorem 8):** For a fluctuation of $20\%$ of $N$ ($40\%$ of the equilibrium mean $N/2$), the elementary Stirling-free bound $N e^{-0.08N}$ drops below $1$ at $N = 50$ ($9.16 \times 10^{-1}$), while Hoeffding's cited without-replacement bound $2 e^{-0.08N}$ is sharper for all $N > 2$ ($3.66 \times 10^{-2}$ at $N = 50$; $2.25 \times 10^{-7}$ at $N = 200$ vs. exact $1.17 \times 10^{-15}$).
- **Schedule-averaged mixing, individual-schedule typicality, positive-temperature / unequal pairs, and cell-permutation distances (Theorem 9 & Proposition 6):** At $N = 50$, any fixed bijection from the single microstate $(50, 0)$ leaves the macrostate law a point mass ($d_{\mathrm{TV}} \ge 0.8416$). For a centered cell permutation ($c = 25$) acting on the uniform $(40, 10)$ ensemble, the exact variance is $4.0816$ vs. stationary $6.3131$ and the calculated distance at $N = 50, c = 25$ is $d_{\mathrm{TV}} = 0.1042$ (this applies to centered cell permutations at one $N$, not to arbitrary shell bijections, which can spread $(40, 10)$ closely in proportion to $\pi_{\mathrm{macro}}$). Under schedule-averaged random swaps at $T = 400$ from $(50, 0)$, the numerical $(N+1)$-state lazy Bernoulli-Laplace chain gives $d_{\mathrm{TV}}(\nu_{400}, \pi_{\mathrm{macro}}) = 1.12 \times 10^{-3}$, exact $\mathbb{E}[y_{400}^2] = 6.3132$ (Chebyshev bound $\le 0.0632$, safe upper rounding), so at least $93.68\%$ (safe lower rounding; numerical $99.988\%$) of individual length-$400$ reversible swap schedules carry $(50, 0)$ into $|E_A - 25| < 10$, with direct monotone-band entropy lower bound $\mathbb{E}[S(E_A(400))] \ge 53.293$ and mean entropy gap $3.97 \times 10^{-6} \le 0.0725$. For the positive-temperature pair ($N_A = N_B = 50, U = 20 < (50-1)/2 = 24.5$, where every macrostate has $\beta_+ > 0$; starting at $(18, 2)$ with $\beta_+^A = +0.521, \beta_+^B = +2.773, \beta_+^{\mathrm{eq}} = +1.291$), $T = 400$ gives exact mean $10.002$, second moment $4.0404$, numerical $d_{\mathrm{TV}} = 4.44 \times 10^{-4}$, and mean entropy rising from $37.635$ to $45.614$ (gain $+7.979$); unequal pairs $(30, 50, 20)$, $(2, 20, 10)$, and $(200, 100, 100)$ at $E_A = 67$ verify Proposition 6 and the exact threshold-vs-mean identity beyond equal sizes. Across 200 independent random schedules from $(50, 0)$, empirical $\bar{E}_A(t)$ agrees with Theorem 9(ii) within $0.6$ quanta at $t = 50, 100, 200, 400$ (mean final entropy $64.374 \pm 0.067$, min $56.885 = S(15)$ from at least one draw at $|E_A - 25| \ge 10$, single-draw tail prob $1.21 \times 10^{-4}$, ~2.4% chance in 200 draws). Note that $\max \Delta S = 0.000$ on mode starts is guaranteed mathematically by Theorem 10(ii) and serves as an implementation consistency check. Conversely, iterating any single fixed permutation of $100$ cells recurs within Landau's order $g(100) = 232{,}792{,}560$ steps (frequency $\ge 4.29 \times 10^{-9}$, safe lower rounding).

## What This Code Checks and Does Not Check

**What the code checks:**
- Finite trace equivalence, local proper history invariance, realizability, purely kinematic schedule coarse-graining functor laws, and the trace non-compatibility counterexample.
- Double-entry conservation, net-flux blindness, balance-only ledger countermodel, and incident event-end identities ($O_B = 2I_B + X_B$, $|\Phi_B| \le X_B$).
- Numerical unitarity, exact reverse-inverse recovery, norm preservation, fine-grained entropy invariance, and bijective swap-reset projection.
- Exact big-integer Vandermonde and Chu-Vandermonde totals, 151 independent big-integer count-quotient checks, 90 exhaustive odd/even Model I inversion-boundary checks ($1 \le N \le 12$) plus the $(4,3;2,1)$ partner counterexample, pointwise Gaussian bounds at the six sizes $N \in \{4, 10, 20, 50, 100, 200\}$, Hoeffding and elementary tail bounds, symmetric Model II variance and fixed-$N$ non-concentration ($\mathrm{Beta}(2,2)$ and $\mathrm{Beta}(2,4)$), numerical $(N+1)$-state chain $d_{\mathrm{TV}}$, direct monotone-band entropy lower bound, and second-moment typicality, exact positive-temperature pair relaxation ($N_A=N_B=50, U=20$), unequal binary chains and the $(200, 100, 100, 67)$ boundary sign contrast, point-mass and $c=25$ cell-permutation TV checks, explicit shell-bijection and single-swap drift counterexamples, exact Landau $g(100)$, reversible trajectory recovery ($0$ bit errors), intermediate $(40,10)$ growth, 200-schedule agreement, and exhaustive $N = 4$ enumeration (including full 34-state Corollary 1 sum).
- Automated numerical consistency of all columns of Tables 1--3, Table 2 panel headings, Figure 2--3 captions, and dynamically formatted sentence-anchored prose values in `main.tex`, plus LaTeX text-presence checks for stated theorem inequalities and provenance tags.

**What the code does NOT check:**
- General proofs of the finite-system theorems under their stated hypotheses (proved analytically in Sections 2--6 of `main.tex`).
- Why the physical universe began in a low-entropy initial boundary state.
- Autonomous equilibration of local reduced density matrices and coarse observables under time-independent many-body interacting quantum exchange Hamiltonians on $(\mathbb{C}^2)^{\otimes n}$.
- Whether relativistic causal-horizon entropy satisfies a strict area law $S = \eta \cdot \mathrm{Area}$ on dynamical $(3+1)$-dimensional networks.
