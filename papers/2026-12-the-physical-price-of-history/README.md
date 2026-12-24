# The Physical Price of History

## Reproduce the calculation

Use CPython 3.10.12 and a fresh destination outside this directory. No packages, downloads, network, notebooks or cached outputs are required.

```sh
python3 -B reproduce.py --from-scratch ../history-result
```

The command verifies SHA256SUMS, including the manuscript, then copies only the arithmetic, tests and paper into the new directory. It rejects existing destinations, changed files, bytecode caches and optimized runs. The manifest covers all distributed files in this folder except itself. Compare a trusted copy of the manifest when verifying origin.

The two outputs are results.json and register.csv. The first gives the exact table, decision at 109, minimum for a hundred contacts with ten returns, allocation for each reserve and the largest error of an independent computation. The second gives every row of the register drawing. Coordinates [a,b,c,d] mean a + b√2 + i(c + d√2). Each coordinate is a rational string.

[Assumed] The inputs are the two complex tables of equation (8) and the model in equations (1) through (6). The apparatus gets only identical copies, with no other information about which preparation it received.

[Calculated] model.py evaluates ordered minors in exact arithmetic, updating the rows along each word. The diagonal letters contribute zero. independent.py propagates the two tensor factors through cumulative unitary matrices using binary64 arithmetic. It includes all nine letters at each of three positions for each source. Absolute complex error must be below 1e-13. Exact values decide the reported fractions. Changing signs can leave probabilities unchanged, so the test compares complex amplitudes too.

[Model input / derived bound] Theorems 1 and 2 are proved in the paper. The code tests their worked consequences, the shared words, equality at the budget and failure one copy below. The exact squared overlap at 109 is twice the allowed squared overlap. The strict comparison requires 0 < c < 1. At either endpoint the inference from strictly decreasing powers fails. Approximation and unsuccessful trials are outside the statement. There are no fitted parameters or estimates.

check_paper.py parses the table, drawing, budget and signs, compares them with the regenerated data and anchors the remaining manuscript with a source digest. The negative tests run the numerical comparisons with the digest disabled, so that a wrong sign, a change in precision or a row exchange has to fail on its merits. No iterative solver is used. The finite tests do not establish the universal proofs, physical realization, access to a hidden environment, or an energy cost.

For the PDF, run LuaLaTeX twice on main.tex in this folder with an external output directory. The local style, font licenses and mark are included. Keep added build files outside this folder so that the manifest remains exact.
