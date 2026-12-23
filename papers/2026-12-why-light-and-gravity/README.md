# Why Light and Gravity Are the Only Long-Range Forces

Companion verification package, manuscript sources, and complete verbatim isolated clean-room referee record for *Why Light and Gravity Are the Only Long-Range Forces: Helicity-Preserving Long-Range Forces, Universal Coupling, and the Missing Axiom for Gravity* (Jonathan Washburn, Distinction Labs, Austin, Texas, 22 December 2026).

- `companion_code/` holds the standalone Python 3.10+ verification suite (standard library only, MIT license) with `SHA256SUMS` covering every distributed file. See `companion_code/README.md` for details.
- `companion_code/referee/` holds all seven complete, verbatim isolated clean-room referee reports across Rounds 1 through 4 together with `CHANGELOG_REFEREE.md`. Both independent Round 4 referees cleared the manuscript with zero blocking faults (`ACCEPT WITH NARROWED SCOPE / BUILD ON` and `ACCEPT WITH MINOR REVISIONS / BUILD ON`).
- `paper/` holds the complete LaTeX manuscript sources, vector figures, fonts, and compiled PDF (`paper/main.pdf`, 59 pages).
- Interactive page and mechanism film: [recognitionphysics.org/papers/why-light-and-gravity/](https://recognitionphysics.org/papers/why-light-and-gravity/)

## Reproduce from scratch

```bash
cd companion_code
python3 -B reproduce.py --from-scratch /tmp/counts_verify
```

All 295 engine tests (run twice byte-identically), 1,285 provenance-tagged numeric components (0 untagged), 28 CSV tables, 5 SVG figures, 62 independent and adversarial tests, and 396 printed manuscript numbers across 10 tables and 116 formulas and statements are verified end to end from scratch.
