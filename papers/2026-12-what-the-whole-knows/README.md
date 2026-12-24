# What the Whole Knows

Choose a pair, then ask which pair acted. The two questions refer to different
things. In `readouts.csv` the observer chooses two systems to measure. The actor
is the pair that applied the cycle. Choose the flat input with reversal on
and step 0, just after the unknown action and before decoding. At this step,
changing the actor leaves every entry of the chosen readout unchanged.
The decoder delivers a different result on A for each actor.

## Reproduce every table

[Read the paper and watch the film](https://recognitionphysics.org/papers/what-the-whole-knows/). The manuscript is `main.tex`. From this directory
run the following command with an unused path outside the source tree.

```sh
python3 reproduce.py --from-scratch "$HOME/whole-trial"
```

Use Python and Node.js on PATH. The exact runtime versions used for comparison
are in `requirements.txt`. Both use built-in modules only. No installation,
connection, random sampling, numerical solver or external data file is needed.

The command verifies SHA256SUMS, copies the source and manuscript into the
new directory, and produces ten CSV files and `results/summary.json`.
It refuses an existing output path and optimized Python. A run succeeds only
with exit status zero, a PASS line and a complete summary. Each subsequent
run needs another empty location. Use `python3 -B check_paper.py` for the
manuscript comparison alone and `python3 -B compare.py` for the model alone.
Run the defect tests with `python3 -B -m unittest discover -s tests`.

## Read one trial

1. Find BC in `example.csv`. Its three occupied addresses are 101, 012 and 220.
   Read `diagram.csv` down each column to follow the three moves.
2. In `registers.csv`, choose case `zero`, actor `BC`, reversal 1, step 3.
   Register A gives level 1 with certainty. Register C gives level 0.
3. Change to case `phase`. The probabilities on C are now all 1/3.
   To see the relative phases, use `amplitudes.csv` at the same settings.
   For each fixed B the three complex numerators on A = 1 are 1, i and −1.
   Each amplitude is the numerator divided by the square root of
   `den_squared`. The normalized returned factor is (1, i, −1)/√3.
4. Change reversal to 0. The three actors give identical joint vectors.
   The same three gates cannot distinguish those vectors.

[Calculated] `shifts.csv` and `example.csv` regenerate the paper's tables.
`diagram.csv` gives every address in the diagram. Treat address fields as
strings so initial zeros survive. Step 0 is just after the unknown action.
Steps 1, 2 and 3 add the gates on AB, BC and CA in that order.

[Calculated] `columns.csv` reports the exact linear map for each actor,
reversal, step and joint address. A digit j means the output coefficient is
vⱼ/√3. A dash means zero. `amplitudes.csv` gives complex test values.
`registers.csv` gives single-system probabilities. `readouts.csv` gives pairs
in the specified order, including CA. Mix 0 uses the level basis. Mix 1
replaces amplitudes at 00 and a second address by their sum and difference,
each divided by √2, within each spectator slice. The second address is 11
on AB, 12 on BC and 11 on CA. At step 0 of the reversed flat trial this changes
1/9 and 1/9 to 2/9 and 0 for every actor.

[Calculated] `sensitivity.csv` compares the AB probability at 00 under actors
AB and BC immediately after reversal and action. The exact tie for the flat
state fails already for (1025, 1024, 1024) normalized, a change of 1/1024
in the ratio of the first two amplitudes. This is a finite illustration,
without a robustness guarantee. The paper uses exact equal amplitudes.
The numerical tolerance below concerns software agreement only.

[Calculated] `omission.csv` tests a case outside the promise that one pair
acted exactly once. It compares the reversed flat state with no action to
the same preparation followed by BC. All 27 complex amplitudes agree, both
before decoding and at each step. Both trials give level 1 on A. For this
input, that reading alone cannot establish that anyone acted.

[Calculated] `phase.csv` shows the normalized input (1, i, −1)/√3 at step 0,
after reversal and one action. Every pair gives 1/9 at each level address.
Mixing 00 and 11 on AB gives a different answer. The probability at 00
is 0 if AB acted and 1/9 if BC or CA acted. The phase and omission cases
are individual examples.

## Evidence and limits

[Model input / derived bound] The encoding is from R. Cleve, D. Gottesman
and H.-K. Lo, *How to Share a Quantum Secret*, quant-ph/9901025, equations
(1) and (2), with normalized columns. The other definitions and the order of
operations are in *What the Whole Knows*, sections 2 through 6.

[Assumed] Exactly one action by one pair, the three physical factors,
one fixed pair operator on all spectator
slices for all joint vectors, exact vector action on the entire code, and
the stated probability rule without extra information define the experiment.
The tests use specified inputs from `reference.py`, normalized before use.
No empirical estimates enter the calculation.

[Calculated] `reference.py` constructs each acting permutation from its nine
basis slices. It recovers the forward decoder permutations from their inverses.
It tracks exact input indices through both experiments, compares flat slices
as vectors under all actor changes, and uses integer numerators and rational
probabilities for the example tests. `compare.py` compares the separate
`model.js` implementation against those results. All 27 addresses are tagged
to test the seven permutations. Every frame is compared for every input and
actor with both reversal settings, all three observers and both readouts.
Coordinates, integer labels and shapes must agree exactly. Absolute error
must be at most 10⁻¹² per real or imaginary component and per probability.

`check_paper.py` first matches the mathematical tokens of all 14 displays.
It evaluates the address arithmetic and each written indicator condition.
For each decoder arrow, the named pair must leave its spectator unchanged
and act the same way at every spectator level. The two tables and diagram
are compared with regenerated data. `semantics.py` applies the written products of
operators to the input columns. It compares the two sides of the slice rule
using uniquely labelled addresses and evaluates the stated probability sum
on four inputs with two readouts. It checks q against the actual number of
occupied positions per input and the prefactors against the resulting weights.
The Table 2 caption selects the test input and its stated probability.

The remaining inline checks count occurrences of specified expressions,
including repeated ones. This tests notation. It does not prove the prose
or independently derive each inline identity. Only the paper's specific TeX
dialect is supported. The tests change formulas both alone and together with
the stored notation templates. In the paired tests the altered notation must
pass before the numerical or structural comparison rejects the defect.
Other tests change table order, diagram entries, precision and complex phases.
The model probes include invalid inputs and scale extremes. The JavaScript
readouts require a dense array of 27 complex amplitudes. Each amplitude
is a pair of finite real numbers. The squared norm must differ from 1 by
at most 10⁻¹². Malformed states cause an exception.
The low-level permutation helper `move` also accepts unnormalized test tags.

`recover` tests approximate agreement with the decoded product. It looks
for a level k on A whose probability differs from 1 by strictly less than
10⁻¹². It takes the three entries at A = k, B = 0 and multiplies them by
√3 to obtain a candidate vector v. At each address it compares the actual
amplitude to v[c]/√3 when A = k and to zero elsewhere. The magnitude of
every complex difference must be strictly less than 10⁻¹². If either test
fails on a valid state, both returned fields are null.

A small departure from the exact product can pass. For example, take the
decoded product with A and C at level 0 and B flat, scale it by √(1 − ε²),
and add amplitude ε at 101. The numerical test accepts ε = 5 × 10⁻¹³
and rejects ε = 10⁻¹². Exact recovery for the stated experiment follows
from the paper's argument and is tested separately using the exact columns.

The proof in the paper explains why the same spectator permutation works for
any fixed allowed readout. The numerical examples use two readouts. The
program does not judge the prose, prove physical realizability, model noise,
test leakage outside the stated experiment or establish anything about
first-person experience. SHA256SUMS identifies the distributed files. It cannot
establish the truth of a formula. The MIT license applies to the verification
software and its accompanying software documentation.

## Typeset the paper

The supplied style uses the fonts in `fonts/` and the mark in `brand/`. 
The fonts have separate licenses in `fonts/`. Run LuaLaTeX with TeX Live 2022
or later twice in a fresh copy of this directory. Use a separate output folder
to leave the source inventory unchanged.

```sh
out=$(mktemp -d)
export SOURCE_DATE_EPOCH=1798145640 FORCE_SOURCE_DATE=1
lualatex -no-shell-escape -halt-on-error -jobname=whole -output-directory="$out" main.tex
lualatex -no-shell-escape -halt-on-error -jobname=whole -output-directory="$out" main.tex
```
