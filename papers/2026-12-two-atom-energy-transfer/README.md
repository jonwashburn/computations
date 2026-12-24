# Autonomous Two-Atom Energy Transfer and the Open-Escape Criterion

An excited atom sits at one end of a guide and an identical atom in its ground state at the other. Under one fixed Hamiltonian the second atom absorbs the light, emits a redder photon and stays in its lower excited level. On a matched line the final probability depends on the exit of that redder photon. A mirror that returns the fraction $\rho$ of it lowers the final probability from $1/2$ to $(1-\rho)/2$.

The [paper](main.tex) contains the assumptions, theorems and proofs. The programs here compute its tables and curves. The table below says where a result has a second, separate calculation, and what the two share.

## Run it

Python 3.10 or later is enough. There is nothing to install.

```sh
python3 -B reproduce.py --from-scratch /tmp/two-atom-run
```

The output directory must not exist yet. The program verifies the files against [SHA256SUMS](SHA256SUMS), copies the sources, computes every number again, compares the result with the stored reference output in [model/fixtures.json](model/fixtures.json), reads the paper against the fresh numbers and runs the tests. It takes about half a minute on four processor cores.

To read only the comparison between paper and calculation, run `python3 -B check_paper.py`.

## What is computed, and how

| Result in the paper | First route | Second route |
|---|---|---|
| Open line, Table 2 and Figure 2 | Bessel functions by downward recurrence | direct integration of the coupled equations, for every entry and every plotted point |
| Mirror in the red exit, Table 3 and Figure 3 | exact amplitudes from the proof | direct integration with 215 red cells on each side, and again for every plotted point |
| Both transitions in every mode, Table 4 | Chebyshev evolution of all one-excitation states | distance to the exact line, energy balance, a longer arm, contacts that depend on the frequency, a mirror in either arm |
| The small bound part, Section 5 | root of the determinant condition for unlimited arms | the same state inserted in the full program, with 3500 red cells on each side |
| Sharp delay with returns, Section 6 | step by step simulation | first-arrival formulas and the proved floor on 40 varied setups, and the standing state of a device with both red exits sealed |
| Decay of 2s, the window in Section 7 | direct integration with a loss in every 2s configuration | the proved lower bound |
| Hydrogen currents, Table 5 | gamma-function series for the radial integral | quadrature of the same integral, and the two radial equations. Both routes share the radial functions, their norms and the angular integral. A test evaluates the norms and the angular integral by quadrature. |
| Decimal bounds in the hydrogen proof | exact rational arithmetic | |
| Error terms in the argument about far cuts, Section 5 | exact rational arithmetic, for K from 5 to 400 | rational evolution of the line at K = 5, 9, 11 and 16 |

The code is in [model/engine.py](model/engine.py). [model/fixtures.py](model/fixtures.py) sets the cases and writes [model/fixtures.json](model/fixtures.json). [check_paper.py](check_paper.py) reads the LaTeX source. Each computed number there has a key, and its printed digits must be the correctly rounded result. Three entries are stated ceilings and must lie above the computed value. In the four tables of computed values each entry must also stand in its own row and column. The plotted points are compared as text. For 29 statements the program finds the formula in the source and tests it numerically on a finite set of cases. Such tests can expose a wrong statement. They do not prove a right one. [model/TESTS.txt](model/TESTS.txt) lists the tests.

## Where each number comes from

* **[Calculated]** Tables 2 to 5, all three curves of Figure 3, all three of Figure 2, and the numbers marked this way in the text.
* **[Model input / derived bound]** The inverse coupling 137.035999, the electron rest energy 510998.95 eV and the proton to electron mass ratio 1836.152673, all three rounded from the CODATA 2022 adjustment, the published wavelengths and the published decay rates of the 2s level. The paper cites the sources. The factor 1239.841984 eV nm between energy and wavelength is a unit conversion.
* **[Assumed]** Fixed atoms, three levels, one quantum at a time, matched contacts, two bands of light and a 2s level that does not decay by itself. The window in Section 7 replaces the last premise with a constant decay rate. The coupling ratios also assume that a mode's wave number equals its frequency and that its effective volume does not vary within a band.
* **[Estimated]** Nothing in the tables is an estimate.
* **Settings.** Distances, couplings, times, mirror strengths, arm lengths and the loss rate in the example runs were chosen for illustration. The data file lists them apart from the results.

## How much room there is

* The floor of 1/8 with both transitions active is proved for sufficiently weak coupling, and the proof gives no practical value for how weak. Its own constants would ask for couplings many orders of magnitude smaller than those in the table. In the runs of Table 4 the smallest value after the stated delay is 0.42. A coarser run with the same matrix elements still gives 0.29 when the hopping rate equals the level gap, far outside the weak-coupling range and outside the paper's condition that both bands have positive frequencies. The proved floor is therefore cautious for this example.
* The exit law has no tolerance to spare in one respect. It needs the mirror to be the only defect. With two mirrors, one in each red arm, the share at Jt = 70 also depends on their positions. The paper states no formula for that case.
* Exact settling belongs to the matched line and to the sharp-delay model. With both transitions active in every mode a small part of the excitation can stay bound at the atoms and never settle. For the hydrogen ratios and a gap of twenty hopping rates it adds about 0.00003 to the second atom's 3p probability.
* If the second atom's exit is completely sealed and the first atom's is open, nothing stays. With a mirror that returns three quarters of the red light, one eighth stays.

## What the programs do not show

Simulations use finite arms and finite times. The statements for unlimited arms and all later times rest on the proofs. The programs do not include terms that create an excitation and a photon together, recoil, free space or the second polarization. The two-photon decay of 2s enters only through the simple loss in the window calculation, on the matched line. They give no transfer rate for free hydrogen atoms.

Reports by an independent automated referee on the manuscript and this code are in [referee](referee), together with a list of what changed in response.

The software and its documentation are under the [MIT license](LICENSE). The paper is under the Creative Commons Attribution 4.0 license.
