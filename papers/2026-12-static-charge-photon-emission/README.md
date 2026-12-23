# When Does Static Charge Fix Photon Emission?

Jonathan Washburn, Recognition Physics Institute

A neutral pair separates and comes back together. For the specified motion, how does the photon spectrum change as the observer moves from the side to the axis? The paper derives an absolute prediction if the same charge strength drives the normalized radiation modes and determines the static interaction. Two rules for a prescribed current agree on the energy of charges at rest in one frame and give different photon counts when the charges move. A separate three-state example fixes only a direct transfer element.

## Reproduce the numbers

From this folder run the command below with a path to a new directory outside the repository. The reference environment is CPython 3.10.12 on Linux. No downloads or third-party packages are needed.

```sh
python3 reproduce.py --from-scratch /tmp/returning-pulse-results
```

The runner verifies SHA256SUMS, refuses optimized Python and existing output directories, and copies only the manuscript, source code, tests and requirements. It runs without site packages. No random numbers or multithreaded numerical libraries enter the calculation. The manifest covers the distribution except the manifest itself. It detects drift from this copy. Use the repository revision to identify the copy.

* **[Calculated]** angles.csv gives the two columns of Table 1. Simpson integration at two resolutions uses the full travel time. A separate series calculation bounds the answer with rational arithmetic. enclosures.csv gives the exact endpoints as fractions.
* **[Calculated]** trajectory.csv gives the 101 position samples for Figure 1. The calculation compares the cosine formula with an independent half-angle evaluation. Figure 2 is a vector diagram illustrating an orthogonal projection. It has no dataset.
* **[Calculated]** comparisons.csv separates algebraic examples from quadrature comparisons. It integrates the broadside current for the two absolute examples and the spectrum directly up to 64 and 128 times the pulse frequency. It also integrates the time and angle expression after Parseval. In these power comparisons the static strength, light speed, reduced Planck constant and pulse angular frequency all equal one. The peak speed is 3/5. The truncated integrals use 1,024 time panels, 32 panels in the cosine of the viewing angle on [0,1] with reflection symmetry, and midpoint frequency steps of 1/4. They must increase toward the analytic all-frequency value, with residuals below 1% and 0.5%, respectively. These are numerical diagnostics. The convergence argument and exact energy integral are in Section 8.
* **[Model input / derived bound]** The source, speed and frequencies come from the pulse definition and Table 1 of main.tex. The Taylor bound is stated below Table 1. The truncation estimate uses the integral of the absolute sine, and the interval for pi uses the alternating arctangent series in Machin's formula.
* **[Assumed]** Frame invariance, the static phase prescription, equal-time decay, probe responses, the common charge label and the driven oscillator description are physical assumptions. The calculation cannot select them or validate the motion experimentally.
* **[Estimated]** There are no fitted or estimated physical parameters in the table.

## What an error would change

The reported precision is six places. Each table interval must lie strictly inside one rounding bin. A change of half a unit in the last place from the displayed center reaches a rounding boundary. The program tests the actual endpoints against that boundary, including exact zeros. Doubling the polarization sum after projection would double the absolute count and power but leave every ratio in the table unchanged. A fractional change in the squared drive changes both absolute quantities by the same fraction. The predicted axial zero requires exact alignment and the specified axial current. It is not a zero-count prediction for a finite aperture.

The reversal symmetry also makes the table insensitive to reversing the sign of the delay. A text comparison guards the sign convention. The absolute integrations test the numerical factors assuming the common coupling. Only independent physical measurements could test that assumption.

check_paper.py regenerates the table with the same rows() function and compares the actual LaTeX row by row. The independent numerical comparison is between direct quadrature and the rational series in model.py. It also reads the figure expression and selected equations directly. A digest locks the remaining text outside the regenerated table. Matching text detects a change to a sign or inequality. It cannot establish the mathematics. The tests deliberately change a sign, the normalization, a bound, table order, precision, output data and the graph. The calculation rejects unsupported frequencies, superluminal motion, nonfinite inputs and excessive quadrature sizes. No root search or optimization is involved.

The manuscript is readable in main.tex. For a plain typeset copy, run LuaLaTeX twice on main.tex with a standard TeX Live installation. The journal typography need not be installed. The verification code is MIT licensed. The paper is available under CC BY 4.0. Independent reports and responses accompany this folder in referee/.
