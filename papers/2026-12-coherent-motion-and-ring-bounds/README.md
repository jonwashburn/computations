# Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds: Verification Package

Self-contained MIT-licensed verification companion for the preprint *Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds* by Jonathan Washburn (Recognition Physics Research Institute, Austin, Texas).

## Quick start (one-command hermetic reproduction)

Requires Python 3.10 or newer with standard library only (zero external packages):

```bash
python3 reproduce.py --from-scratch /tmp/repro-coherent-motion
```

This command copies only clean source scripts into a fresh directory outside this repository, regenerates `model/fixtures.json` from scratch using pure Python stdlib, verifies an exact SHA-256 match against the distributed `model/fixtures.json`, runs a curated LaTeX-to-code consistency check (`check_paper.py`, when `main.tex` is present or passed via `--paper`), and executes the adversarial mutation and solver-invariant test suite (`tests/test_adversarial.py`).

## Scope of numerical checks in `model/engine.py`

- **Exact rational & algebraic checks:** radar minimax bound, five-setting dark-fringe sum bound (`11/4`) and sharp individual-setting optimum (`4/25 = 16%`) with exact saturation witness, noncommuting scalar-flight trace identity regression test (`F_0 = F_1 = sigma_z`), eight-diagonal counterexample, six-port cubic inequality with exact admissible saturation witness (`153/49, 81/49, 6/49`), equal-matrix screen bypass (`17/15`), five-reading measured score, and explicit 1-contact / 2-contact unitary single-donor realizations.
- **Convergence-checked numerical evolutions (`K = 1, b = 1`):** truncated-Taylor integration on periodic lattice `L_0 = 12` for all three clock-free discriminators, cross-checked by 2x step-doubling AND against the larger periodic grid `L_1 = 24` to `< 1e-12` at the benchmark exposure points (`t = 1.0` for three-arm and recoil bit; `t = pi/4` for strictly positive four-count).

## Epistemic provenance tags

Every theorem, table, experimental confrontation, and block in `model/fixtures.json` carries one of three explicit tags:

- **`[Calculated]`**: exact rational arithmetic, closed-form identities, explicit counterexamples, or convergence-checked numerical truncated-Taylor Hamiltonian evolutions.
- **`[Model input / derived bound]`**: published experimental inputs from Brookhaven E821 (Bennett et al., *Phys. Rev. D* 73, 072003, 2006), Bertozzi (*Am. J. Phys.* 32, 551, 1964), and Berlin's Metrology Light Source (Klein et al., *Phys. Rev. ST Accel. Beams* 11, 110701, 2008; Budz et al., EPAC 2006 THPLS013; Petenev et al., IBIC 2022 MOP31) combined with stated conservative sensitivity allowances and proved theorem inequalities.
- **`[Assumed]`**: all 10 external physical identifications inventoried explicitly in Section 9 of `main.tex` and in the `physical_identifications` block of `model/fixtures.json`.

## What this code does NOT check

- It does not re-analyze raw E821 beam-monitor waveforms or raw Berlin MLS photodiode logs; it takes published summary values and applies conservative sensitivity allowances.
- It does not establish an absolute clock period in seconds or construct laboratory preparation hardware.
- Passing `check_paper.py` verifies a curated consistency suite of displayed numbers, rational fractions, inequality directions, counterexamples, and theorem-header provenance tags in `main.tex`, not every prose sentence or the physical truth of external identifications tagged `[Assumed]`.

## Contents

- `model/engine.py`: pure-stdlib computational engine generating `model/fixtures.json`.
- `model/fixtures.json`: deterministic reference dataset (schema 1.3).
- `model/TESTS.txt`: inventory of verification targets.
- `check_paper.py`: automated LaTeX-to-code consistency verifier.
- `tests/test_adversarial.py`: adversarial mutation and solver boundary test suite (supports running both with and without `main.tex`).
- `reproduce.py`: hermetic `--from-scratch` runner (explicitly refuses `-O` / `PYTHONOPTIMIZE` and existing output directories).
- `main.tex` and `recognitionphysics-paper.sty`: complete LaTeX source and style file of the preprint.
- `referee/`: complete, verbatim isolated clean-room referee reports (`REPORT_R1.md`, `REPORT_R2.md`, `REPORT_R3.md`, `REPORT_R4.md`) and `CHANGELOG_REFEREE.md`.
- `LICENSE`: MIT License.
- `requirements.txt`: stdlib-only dependency statement.
- `SHA256SUMS`: SHA-256 manifest of every distributed file.
