# Dynamical Curvature from Reversible Pair Exchanges

Jonathan Washburn, Recognition Physics Research Institute, 23 December 2026. This companion reproduces the three numerical tables, the data of the figures and the statements listed in `model/TESTS.txt`, and compares the numbered formulas of the preprint with an explicit model. It uses only the Python standard library.

## Reproduce the results

Choose a new directory outside the repository and run

```sh
python3 reproduce.py --from-scratch /tmp/dynamical-curvature-run
```

The command compares every file with `SHA256SUMS`, copies the sources into the new directory, regenerates the fixtures and the test record, requires them to match the distributed files byte for byte, compares the manuscript with them, and runs the tests. It needs no download, no TeX installation, no random numbers and no external data. It takes about a minute or less on an ordinary computer. It refuses an existing destination and an optimized interpreter.

## What is computed

| File | Contents |
| --- | --- |
| `model/engine.py` | The four meetings, the ray cycle, the turning device, connection and curvature from metric components, the expanding pair, the loop at a point, and the two crossing streams. |
| `model/calculate.py` | Runs the model and writes the two files below. |
| `model/fixtures.json` | All values used in the paper, and in its web page and film, which are not part of this package. Strings are exact. Decimals are rounded. |
| `model/TESTS.txt` | One line for each statement checked by `calculate.py`. The unit tests in `tests/` print their own result. |
| `check_paper.py` | Compares the complete text of each numbered formula in `main.tex` with a reference copy and gives each formula its own evaluation on explicit data. Compares the three numerical tables, the order data of Figure 1, the plotted expressions of Figure 2, the marked event of Figure 3 and the provenance tags with the model. |
| `tests/` | Controls on the model, and altered formulas, tables, models and files that must be refused. Every numbered equation is altered in three places. |
| `referee/` | Referee reports on the manuscript and package, reproduced verbatim, with a list of the changes made in response. These files are covered by `SHA256SUMS` like all others. |

[Calculated] The four meetings are run in all 24 orders with exact complex rational inputs. Four orders change the slope by -|z|^2 q, sixteen leave it alone and four change it by +|z|^2 q.

[Calculated] Connection and curvature are computed from the sixteen metric components and their first and second derivatives, given as rational data at selected events. That routine does not use the curvature formulas of the paper. The paper's formulas are compared with it at selected events, and the table of the two expanding pairs is taken from it. Two stored curves, the phase dial and the end of the worked crossing, are evaluated from the closed formulas. The routine is itself tested on flat space in curved coordinates, on a sphere and on the symmetries of the curvature tensor.

[Calculated] The turning device, run encounter by encounter, agrees exactly for twelve steps with the ray cycle of the paper for the turning matrix. Both are discrete sequences. The turn is rational, the run has its own turning rate and it is stored separately. The convergence table compares finite trains with the solution of the ray equation, computed in floating point and checked against its closed form.

[Model input / derived bound] The error bounds of the convergence table use the constant 5.42. It exceeds the two rates it has to cover for every u, by a rational bound on the closed form of the ray. Roots and the exponential in the printed bounds are replaced by rational numbers that are not smaller, and the results are rounded up.

[Assumed] The sequence of meetings, the reading of two accounts as separation and slope, the clock calibrated in free flight, the form of each metric, the use of a pair to set the unit of length, the six streams of light and the normalization of their stress, the assignment of directions to loops, and the additive area are inputs. Table 1 of the paper lists them.

## What this does not show

Finite evaluations at rational points do not prove a general identity. The proofs are in the paper. The convergence theorem covers every step size up to 1 and the area bound every step size, and the package tests them only on examples. The complete Ricci tensor is compared for a general wave profile, the rotating wave, the expanding pair, the crossing streams, the region behind them, and the stretched plane of Section 8. The tide of the wave, the screen value, the tidal values and the formula for a general factor L(A) are compared component by component. The text comparison removes ignorable space and requires each numbered formula, the macros and the quoted values to match a stored copy. The evaluation of each formula was transcribed by hand. For Figure 2 the plotted expressions and ranges are compared, and no drawing is made. The comparison does not judge the prose around them, and statements outside the formulas, tables, figures and `model/TESTS.txt` are not tested. Nothing here selects which meeting comes next, derives the general field equations, or compares a prediction with an observation.

The software is available under the [MIT license](LICENSE).
