# The Law on the Web: Massless Electrodynamics from Permanent Double-Entry Records

Companion verification package and manuscript sources for *The Law on the Web: Massless Electrodynamics from Permanent Double-Entry Records* (Jonathan Washburn, Recognition Physics Research Institute, Austin, Texas, December 2026).

- `companion_code/` holds the standalone Python 3.9+ verification suite (standard library only, MIT license). See `companion_code/README.md` for full details.
- `paper/` holds the complete LaTeX manuscript sources, vector figures, fonts, and compiled PDF (`paper/main.pdf`).

## Reproduce from scratch

```bash
cd companion_code
python3 reproduce.py --from-scratch /tmp/weblaw_verify
```

All 265 engine tests, 159 unit and adversarial tests, 247 printed manuscript numbers, and 11 numeric tables are verified end to end from scratch.
