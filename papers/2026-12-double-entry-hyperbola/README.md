# The Double-Entry Hyperbola: Exchange Cost and Perspective Skew in Kinematics, Scattering, and Clocks

Companion verification package, manuscript sources, and verbatim isolated referee report for *The Double-Entry Hyperbola: Exchange Cost and Perspective Skew in Kinematics, Scattering, and Clocks* (Jonathan Washburn, Recognition Physics Research Institute, Austin, Texas, December 2026).

- `companion_code/` holds the standalone Python verification suite (MIT license). See `companion_code/README.md` for full details.
- `paper/` holds the complete LaTeX manuscript sources, vector figures, fonts, and compiled PDF (`paper/main.pdf`, 36 pages).
- `referee/` holds the verbatim zero-context isolated Round-1 referee report (`referee_r1_opus_zero_context.md`), whose four attribution and framing points were addressed in the current manuscript.

## Reproduce from scratch

```bash
cd companion_code
python3 reproduce.py --from-scratch /tmp/yinyang_verify
```

All 496 engine tests, formula and adversarial tests, 361 printed manuscript numbers, 16 numeric tables, and 85 displayed formulas and statements are verified end to end from scratch.
