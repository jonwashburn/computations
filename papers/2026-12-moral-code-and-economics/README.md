# Verification Suite: Promises, Boundaries, and Limited Lives (Moral Code and Foundational Economics)

This self-contained, MIT-licensed companion package reproduces from scratch the modeled calculations, tables, Shapley counterexample, interactive page fixtures, and 30-case sealed blind-test evaluation reported across the three companion preprints:

1. **Core Paper (`paper/main.tex`):** *Promises, Boundaries, and Limited Lives: What Exchange Physics Forces in Morality and Where One Stated Bridge Enters*
2. **Technical Supplement (`paper/supplement.tex`):** *Technical Supplement: Full Formal Definitions, Proofs of Reduction and Separation, 14-Law Audit, and Sealed Blind-Test Scorecard*
3. **Economics Paper (`paper/economics.tex`):** *Necessary Economic Structure From Explicit Moral and Physical Premises: Property, Forward Contracts, Money, Debt, Markets, and the Commons*

Interactive page and film: `https://recognitionphysics.org/papers/moral-code-and-economics/`

## Epistemic Provenance Tags

Every computed output in `reproduced_results.json` and `fixtures.json` carries one of four non-overlapping provenance tags:

- `[Calculated]`: computed directly from the closed-form equations or executable exchange engine in this directory.
- `[Model input / derived bound]`: external benchmark input (such as the sealed 30-case blind bank `blind/BLIND_TEST_V1.json`) or analytical bound stated in the manuscripts.
- `[Estimated]`: approximate or scaling judgment (none required for the exact finite computations here).
- `[Assumed]`: unproved physical or normative premise stated explicitly in the manuscripts (Definition 1 `UBP`, Definition 2 `WCP`, Input E1 Scarcity, Input E2 Production, and anonymous splitting invariance for proportional commons attribution).

## One-Command From-Scratch Reproduction

Run from this directory (refuses `-O` / `PYTHONOPTIMIZE` so all runtime assertions stay active, refuses stale caches under `--from-scratch`, and pins deterministic single-threaded execution):

```bash
python3 reproduce.py --from-scratch /tmp/moral_check_out
```

(You may optionally pass `--blind-bank <path/to/BLIND_TEST_V1.json>`; by default it loads `blind/BLIND_TEST_V1.json` in this package.)

This command:
1. Evaluates the reciprocal holonomy price `J(phi^2) = 1/2` and directional Gram skew `D(phi^2) = sqrt(5)/2`, verifies local unitary invariance across a deterministic 6-angle family of `SO(2)` port rotations plus a general complex `SU(2)` unitary, and checks right-inverse closure `U * B * B^-1 = U` (`DeltaJ = 0`).
2. Computes the shared aquifer benchmark (`Recharge = 10`, gross base `T = 14`, physical net overdraw `4`, damage `$420`), generating proportional repair shares `(240, 120, 60)`, chronological sequential-excess shares `(0, 210, 210)`, and the Shapley vs. proportional counterexample `(3/2, 1/2)` vs. `(12/7, 2/7)` plus split-violation `(6 -> 3 + 3)` raising the split combined Shapley share from `3/2` to `5/3`.
3. Runs the live unmodified exchange engine (`engine.py` + `blind_eval.py`) over all 30 uniquely identified blind-test cases (`BT01`..`BT30` in `blind/BLIND_TEST_V1.json`) via case-specific manual encodings under both `UBP + WCP` and with `WCP` disabled (retaining boundary, economic, and commons primitives), verifying misses first (`1` hard miss on `BT14` loan maturity, `29/30` encoded verdict-and-party matches under `UBP + WCP` with qualitative repair-duty caveats on `BT07`/`BT09` whose exact dollar reimbursement formulas remain institutional choices; `2` misses on `BT14, BT17`, `28/30` with `WCP` disabled).
4. Runs the adversarial mutation test suite (`tests/test_mutations.py`), confirming the engine enforces `authorized_enforcement` on `seize_below_floor`, `unconsented_damage_to_repair`, and non-canceling damage/mutilation, `blind_eval.py` rejects duplicate case IDs, and `check_paper.py` rejects all 63 tested manuscript and JSON corruptions (including balanced-brace TeX spacing normalization, production-cardinality, cross-array expected ground-truth agreement, and zero-trust `exact_match` recomputation).
5. Writes `reproduced_results.json` and `fixtures.json`.

## Automated LaTeX-to-Code Lockstep Verification

```bash
python3 check_paper.py /tmp/moral_check_out/reproduced_results.json \
  paper/main.tex \
  paper/supplement.tex \
  paper/economics.tex
```

Verifies the specific lockstep targets checked in `check_paper.py`: uncommented occurrences of `J(phi^2)` and `D(phi^2)`, economics forward-contract `Delta J = 0.5`, ordered aquifer withdrawals `(8, 4, 2)` and `(6, 1)`, gross base `T = 14`, net overdraw `14 - 10 = 4`, damage `D = 420`, ordered proportional/chronological tuples, Shapley split tuple `(5/6, 5/6, 1/3)` and repeated `5/3 != 3/2`, `J`-convexity inequality direction, `V14` expected-harm witness `0.25 * 4.0 = 1.0 > 0`, multi-occurrence Abstract + Body blind-test scores, and all 30 unique party-bound scorecard rows (`BT01`..`BT30`, including literal `A=3/4,B=1/4,C=0` on `BT30` and anchored `BT17` WCP-miss tag) in `paper/supplement.tex`. It is a targeted regex lockstep checker over these assertions rather than a full LaTeX parser or prose proof verifier.

## Sensitivity Margins and What This Code Does NOT Check

- **What this suite verifies:** exact arithmetic consistency of the modeled equations, live executable evaluation of the 30 unique cases (`BT01`..`BT30`) via case-specific manual encodings without hardcoded totals, adversarial mutation rejection across 63 corruption classes, and targeted LaTeX-to-code lockstep over the assertions listed above.
- **What this suite does NOT verify:**
  - Whether the manual English-to-engine encoding of the 30 blind scenarios in `blind_eval.py` is uniquely canonical, or exact dollar reimbursement formulas on `BT07` (`$120`) and `BT09` (`$75`) (where the engine establishes qualitative directed repair duty to `B` only).
  - Whether the stated normative inputs (`UBP`, `WCP`) or economic inputs (`E1` Scarcity, `E2` Production) are true of the physical universe; they are explicitly tagged `[Assumed]`.
  - Sensitivity of the commons allocation to baseline symmetry: dropping anonymous disjoint-port splitting invariance (`g(x+y) = g(x) + g(y)`) immediately admits chronological sequential-excess `(0, 210, 210)` on the 3-user aquifer benchmark (`8, 4, 2`, recharge `10`, damage `$420`), or Shapley `(3/2, 1/2)` vs. proportional `(12/7, 2/7)` on the 2-user threshold game (`6, 1`, recharge `5`, damage `2`).

## Verbatim Independent Referee Reports

The `referee/` subdirectory preserves complete, verbatim reports from the independent clean-room audit rounds conducted on this public release bundle, together with `referee/CHANGELOG_REFEREE.md` recording how every finding was resolved or narrowed and which caveats remain open.

## License

MIT License (see `LICENSE`).
