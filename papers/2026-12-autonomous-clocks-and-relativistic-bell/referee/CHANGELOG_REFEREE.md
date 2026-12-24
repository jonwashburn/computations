# Clean-Room Referee Revision Log

All four independent clean-room referee rounds were conducted by an isolated cross-family reviewer (`gpt-6.3-astra`, effort `xhigh`, read-only inline packet, zero tools, zero network, zero author or program context). All four verbatim reports are archived in this directory (`ROUND1_ASTRA_XHIGH.md` through `ROUND4_ASTRA_XHIGH.md`).

## Progression of Verdicts

- **Round 1 (`ROUND1_ASTRA_XHIGH.md`):** `REJECT` (`SALVAGEABLE COMPONENT`), 11 P0s, 9 P1s, 2 P2s.
- **Round 2 (`ROUND2_ASTRA_XHIGH.md`):** `REJECT` (`SALVAGEABLE COMPONENT`), 7 P0s, 8 P1s, 2 P2s.
- **Round 3 (`ROUND3_ASTRA_XHIGH.md`):** `REJECT` (`SALVAGEABLE COMPONENT`), 3 P0s, 8 P1s, 3 P2s.
- **Round 4 (`ROUND4_ASTRA_XHIGH.md`):** **`ACCEPT WITH NARROWED SCOPE`** (`SALVAGEABLE COMPONENT`), **0 P0s**, 96% overall confidence (98% to 99.99% across all 11 proved mathematical and model claims).

## Summary of Substantive Revisions Implemented Across Rounds 1 to 4

### Round 1 to Round 2
1. Added the missing dynamical radiation phase term `sum_k Re(alpha_k conj(D_k))` in Theorem 1 and propagated it through Theorem 2(b) and Theorem 6(a) (`Phi_rad = -(3*pi/16) G q^2 |S|^2`), replacing the rough bump with a genuine `C_c^infinity` bump cross-checked at 16 vs. 24 quadrature nodes (`G_* = 1.31148`, `quad_diff = 5.13e-10`).
2. Tightened Theorem 2(c) finite-page construction on explicit finite Hilbert space `l^2(S)` with occupation taper `h(m)` and weighted light-cost bound `O(sqrt(eps_cut))`.
3. Derived exact closed-form free-clock MSE `(2/n) sin^2(n*pi*t/(2T)) <= 2/n` (`n >= 2`) and added direct coupled autonomous matrix-exponential verification `exp(-i t H_auto)` on a momentum block at `n = 12, 24, 48`.
4. Separated the negative spectral lower form bound `H >= -(P_* + C)` (`-4.0001` at `m = 12`) from the preparation-dependent all-time positive-observable upper budget (`19.5101` at `K = 0.01, m = 12, n = 32`).
5. Proved Proposition 8(a)'s carrier-only reduced marginal `rho_C = I_C / n` explicitly and narrowed Theorem 7 to an order-independent scheduled circuit on relative-coordinate carrier sectors rather than standalone reference-free local reception.
6. Fixed Theorem 11(b)'s upper-half-plane holomorphic function `g(z) = <x, e^{i z A} P^dag P U(t) x>`, rounded Bell lower margins strictly downward, added 20,001-node sampled maxima plus continuous Lipschitz bounds in Table 4, and tightened `check_paper.py` to strict relative tolerances with adversarial mutation tests.

### Round 2 to Round 3
1. Explicitly separated Model A (the guarded multi-ray autonomous massive generator, Theorems 1 to 4) from Model B (the single-line transverse-recoil calibration model, Proposition 5 and Theorem 6, with single-line form constant `C_line = 4 Q^2 G`).
2. Restricted single-line intensity coupling strictly to `0 <= G <= 2` (`G > 0` for strict noncommutation) across manuscript and code, eliminating negative-`G` unnormalized overlaps.
3. Corrected Theorem 9(b)'s unit-calibration polynomial sign bug via Cauchy-Schwarz (`Q(z) = e^{-i phi} z^{-1} P(z) = sum |X_j|^2 z^j`), verified directly across even, odd-only (`j = 1`), and mixed-parity supports.
4. Fixed Theorem 2(c)'s quantifier order, specified the continuum Hopf-map ray construction and Tchakaloff/Bayer-Teichmann cubature citations in Theorem 2(a), required longitudinal charge-density squared-modulus equality for full branch-phase cancellation after Theorem 1, and narrowed Theorem 6 to distance-independent visibility matching vs. noncommutation.
5. Upgraded the companion to execute genuine `n x n` partial trace `Tr_R |Omega><Omega|`, full 3-state `-S/+S` optical-ring unitaries with explicit intermediate energy-basis Kraus dephasing, stored 16-row Bell joint table with all four no-signaling marginals, and made `SHA256SUMS` 100% self-contained with zero dependency on `referee/` files.

### Round 3 to Round 4
1. Fixed Theorem 2(c)'s forward-shift Fourier-probe sign `(T_q psi)(p, m) = psi(p + q, m) 1_S(p + q, m)` matching `exp(-i q . X(t))`, and added a direct complex-valued unit test at `q . X = pi/2` (`-i` vs. `+i`) plus an independent RK4 ODE check of the resonant dynamical radiation phase.
2. Restored the two-input exponential-tail hypothesis `B_{8w}(x), B_{8w}(y) <= R` in the abstract and Table 1.
3. Fixed `check_paper.py`'s spacelike interval checks (separating Theorem 7(a) from Figure 2), upgraded every mutation test in `tests/test_mutations.py` to assert the specific expected diagnostic string, separated theoretically zero numerical residuals (`abs_tol=1e-12`) from mathematically nonzero values (`rel_tol=1e-9, abs_tol=0.0`) in `reproduce.py`, added exact integer Chebyshev recurrence `T_30(2) = 72010600134783751`, and made `normal_line_bounds`'s derivative bound parameter-dependent.
4. Clarified domain hypotheses and scope boundaries across Theorems 2(c), 3(c), 4(d), 7(b), 9(b) (noting unit calibration is an abstract extremal bound outside exact attainment of the purely off-diagonal rectangular pulse model), Proposition 5(a), Proposition 8(a)-(b), and Appendix A.

## Open P1/P2 Notes Preserved Transparently in Round 4 Report
Round 4 returned `ACCEPT WITH NARROWED SCOPE` with 0 open P0s and 96% confidence on the conditional mathematical and obstruction results. Its remaining P1/P2 remarks (primarily emphasizing the scope boundary between the scheduled relative-coordinate Bell circuit and an operational local relativistic carrier, the analytic negative-delay extension in Theorem 9(a), and future directions for a finite concrete triple `(S, n, m)` or interval-arithmetic quadrature enclosures) are preserved verbatim in `ROUND4_ASTRA_XHIGH.md` alongside the code for full reader transparency.
