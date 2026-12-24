# Different Futures After the Same Signal Transformation

Calculations for the paper by Jonathan Washburn, Recognition Physics Research
Institute, Austin, Texas. Preprint, 24 December 2026.
Paper page: https://recognitionphysics.org/papers/same-transformation-different-futures/

Two orders of the same three reversible exchanges return every signal alike.
The energy ends up in different stores. With one unit in each inner signal
and five units in each store, a fourth exchange can then be paid for after
one order and not after the other. This folder runs those exchanges and
recomputes the paper's numerical results, tables and plotted curves.

## Run it

    python3 reproduce.py --from-scratch fresh

It needs Python 3.9 or newer and nothing else. On four cores it takes about
a minute. It writes a new copy of every output into `fresh`, compares it
with the copy here, compares passages of the paper with the computed values,
plants 67 errors, one at a time, and shows what caught each one, and tests the
solver. Without the option it recomputes and compares only.

## The shortest version

```python
from model import engine as E

E.ideal_map("prq") == E.ideal_map("qrp")        # True: one transformation
E.run("prq", right=5)[3], E.run("qrp", right=5)[3]   # 17/4 and 2 left at the right
E.run("prqq", right=5)[0], E.run("qrpq", right=5)[0] # True, False: the fourth exchange
```

## Contents

| File | What it does |
| --- | --- |
| `model/engine.py` | The four signals, two stores and four letters, the histories, stray light, the smooth drive, the phase meter |
| `model/curve.py` | The table of optima and the critical intensity, in interval arithmetic |
| `model/counts.py` | Pulse counts as certified integers, and the long tests as exact plans |
| `model/checks.py` | Each calculation, with its expected value and its place in the paper |
| `model/fixtures.py`, `model/fixtures.json` | Values used by the paper's page and film |
| `model/TESTS.txt`, `outputs/results.json` | The calculations and their results |
| `outputs/PLANTED_ERRORS.txt`, `outputs/SOLVER_TESTS.txt` | What caught each planted error, and the solver tests |
| `check_paper.py` | Compares listed passages of `paper/main.tex` with the computed values |
| `tests/` | Planted errors and solver tests |
| `paper/` | The paper and its source |
| `referee/` | Independent referee reports, unedited, and the changes they led to |

## Labels

**[Calculated]** marks a number evaluated from the stated equations by this
code. **[Assumed]** marks a physical premise of the model.
**[Model input / derived bound]** marks a stated model value together with a
bound proved from it. The calculations cover finite cases. The theorems are
proved in the paper.

## What each part establishes

| Kind | Where it is used |
| --- | --- |
| Every case, exact fractions | The opening experiment, all histories and all comparisons at n = 1 and 2, all histories through n = 3 or 4 where stated, strict completion counts, stray light limits over every pair of histories at n = 1 to 3 |
| Enclosures with outward rounding | The table of optima, the critical intensity, pulse counts and their bounds |
| Exact plan, exact bill | The long tests, for every cut at n = 2 and 3 and a sample at n = 4 |
| Samples, exact fractions | Random words and matrices, the routed histories of Theorem 12 at n = 6 (two splits, four random cuts each) |
| Floating point runs | The smooth drive, the phase meter, the finite walk behind the contrast curve |
| Computed values compared with the text | The worked examples, both tables, the plotted curves and the finite cases quoted in the paper |
| Formulas compared with the text | General formulas and implications, written out in `check_paper.py`. This notices a changed formula and is no evidence for it |

The comparison for Theorem 17 uses the quadratic response in place of the flat
one, so that the word is short enough to run. The theorem itself, which is
about the flat response, is not run here. Theorems 13 and 15 to 17 concern
small gaps. Their finite cases here illustrate them. The planted errors show
that those particular changes are noticed, and nothing more. Some are noticed
by a calculation that comes out wrong and some only because the program stops
with an exception. The log counts the two separately.

## Range and precision

Signals, supplies, costs, routing outcomes and stray light limits are exact
fractions. Integer inputs are converted first. A pulse count is returned only
when its enclosure contains a single integer. The precision rises to 800
digits, and a count that is still undecided raises an error. The smooth drive
and the phase meter use double precision, with step control near the cutoff.
The two sided sums that test the drive also use double precision, so they are
a comparison and not a certificate.

Close to the threshold the drive's loss is far below double precision. With a
supply of 2.999 and a bill of 3 the pulse loses less than 3e-217 of log gain,
and the drive returns the full gain to rounding. Use `run`, which is exact, to
decide whether a request completes. `lost` in `counts.py` encloses the
response L(d) at a fixed deficit d. The loss of a whole pulse lies between the
responses at its first and last deficits, by Eq. 40.

`pulse_floor` is a lower bound on the number of right pulses from the paper's
inequality. It is not the optimum. `ceiling` is the infinite sum of the same
bounds. It limits the loss from above and is not the largest loss a test can
reach. Both are written for two responses only, the smooth one of Eq. 9 and
min(log 4, kappa d^2). The second is chosen by giving the number `kappa`. They
do not take a function.

## License

The code is under the MIT License. The paper is under CC BY 4.0.
