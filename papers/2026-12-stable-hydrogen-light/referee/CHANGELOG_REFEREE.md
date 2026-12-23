# What the reports cover

The four reports in this directory are reproduced in full. They are technical critiques of a preprint. They do not confer journal peer review. A calculation proposed by a referee belongs to that report. The paper states which conclusions it uses and gives its own arguments for them.

| Report | Material examined | First 12 digits of the manuscript SHA-256 |
| --- | --- | --- |
| [01](01-manuscript.md) | Manuscript and numerical companion | `f9f5163561b9` |
| [02](02-explanation.md) | Same manuscript, film narration and reader text | `f9f5163561b9` |
| [03](03-manuscript.md) | Revised manuscript, code and numerical outputs | `964a064d53a5` |
| [04](04-manuscript.md) | Manuscript, code and generated results | `b74e6a71f5eb` |

Report 02 concerns text. The subsequent visual explanations and interactive controls were outside that review. The reports describe the calculations they did and did not perform. For the executable comparisons use the [reproduction instructions](../README.md).

## Why the scope matters

**01 P1-1 and 02 P1.1.** The unrestricted negative-energy spectrum of a single Dirac electron has no bottom. The chosen sequence of orbitals already limits that descent. Filling the negative places gives a reference with positive hole energies. Sections 2 to 4 address the separate question of a lowest energy in the presence of arbitrarily many pairs and photons. The abstract, Theorem 1 and sections 2.1 and 7.1 specify the omitted 1s spin state. A negative trial state also takes the place of the stretched 3d orbital. Uniqueness and the exclusion of certain joint readings depend on the selection.

**01 P1-2 and 02 P1.2.** Section 5 compares the ground energy with an essential threshold across angular momenta. The sequence approaching that threshold changes angular sector. The closed dynamics preserves the axial angular momentum. The spectral comparison supplies no procedure for ejecting the electron.

**02 P1.3.** Section 2.3 identifies a discarded reverse polarization with the same frequency and transition strength as the retained forward mode. Angular momentum restricts the two chosen waves. A different choice can admit another resonant route. The numerical guarantees apply to the specified model and time only.

## Further questions raised by reports 01 to 03

* Sections 6 and 7 give conservative inequalities. Section 7 includes the bare 1s control. The positive ground response at short times and its uniform upper bound leave its typical size undetermined. The preparation, rotating-wave receiver, resonance and matching assumptions matter. No tolerance to loss, mistiming or mismatch has been proved.
* Section 9 gives a direct current integral and a finite calculation with N = 3, including the small change in binding. The calculation uses independent numerical methods. The convergence result in section 4 does not certify those digits in the infinite model. The rounded input constants and fixed source also limit comparison with observed hydrogen.
* Section 4 constructs the evolution along the specified windows. Section 8 exhibits a failure of a particular unmodified enlargement. Neither result controls arbitrary additional matter and radiation modes.
* The distribution pins the interpreter for reproducibility. The program creates `comparison.csv` and `results.json` under the requested fresh destination. The reviewers received generated output for comparison. No output file belongs beside the sources.

## Report 04

The last report identified no P0 or P1 issue. Its eight P2 points set out the following limits and possible extensions.

1. Restoring the second resonant polarization changes the problem. Section 2 states how strongly the omitted wave couples. There is no proved detuning or loss tolerance. The four-state example and the suggested redesign in the report are outside this paper.
2. “Full” in the comparison table means all occupations in the selected orbital chain with the two stated waves. The result is conditional on that choice, as in Theorem 1.
3. The ground-state click is possible in principle. The bound of 1/2000 is a ceiling. The paper makes no prediction about a practical counting time.
4. The conservative binding allowance suffices to separate the line from the spectral threshold. The sharper constants suggested in the report are not used.
5. The finite binding shift and switching work come from the same matrix elements. They are related diagnostics of one construction. Neither figure supplies independent evidence for the selection of orbitals.
6. The proof follows windows of increasing size so that the reader can see which occupations enter and where the error bounds apply. The alternative operator argument in the report is not required.
7. The definitions in each section are local. In particular, the energy origin in section 3 differs from the radial functions in section 2. The event z in section 6 labels the detector excitation.
8. The reconstruction targets one precise interpreter and one finite example. The output digests below identify the exact comparison files supplied for report 04.

## Output fingerprints

The source manifest covers the manuscript, code, instructions, license and reports. The two regenerated files have these SHA-256 digests on the stated interpreter. Calculate them inside the new output directory.

~~~text
99175e13266240e028b9a73f86538484b7011e4a3bc515f7a1c6f50eb009f6dd  results/comparison.csv
9c96070304a5471a511f39f202a0ce03411479c34ef3c9569c650102489c2ea7  results/results.json
~~~
