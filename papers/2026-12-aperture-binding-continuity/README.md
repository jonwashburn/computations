# The Aperture Law, Conscious Binding, and Continuity

Companion verification package, manuscript sources, and complete verbatim isolated clean-room referee record for *The Aperture Law, Conscious Binding, and Continuity* (Jonathan Washburn, Distinction Labs, Austin, Texas, 22 December 2026).

- `companion_code/` holds the standalone Python 3.10+ verification suite (`mpmath`, MIT license) with `SHA256SUMS` covering every distributed file. See `companion_code/README.md` for details.
- `companion_code/referee/` holds all nine complete, verbatim isolated clean-room referee reports across Rounds 1 through 4.1 together with `CHANGELOG_REFEREE.md`. Both independent Round 4 referees cleared every theorem, proof, table, and keyed number with zero theory or manuscript blocking faults (`ACCEPT WITH NARROWED SCOPE` and `ACCEPT WITH MINOR REVISIONS`).
- `paper/` holds the complete LaTeX manuscript sources, vector figures, fonts, and compiled PDF (`paper/main.pdf`, 61 pages).
- Interactive page and mechanism film: [recognitionphysics.org/papers/aperture-binding-continuity/](https://recognitionphysics.org/papers/aperture-binding-continuity/)

## Reproduce from scratch

```bash
cd companion_code
python3 -B reproduce.py --from-scratch /tmp/aperture_verify
```

All 202 engine tests (run twice byte-identically), 671 named numeric leaves (6,495 tagged numeric occurrences, 0 untagged), 30 CSV tables, 6 SVG figures, 82 independent and adversarial tests, and 485 printed manuscript numbers across 9 tables and 121 formulas and statements are verified end to end from scratch.
