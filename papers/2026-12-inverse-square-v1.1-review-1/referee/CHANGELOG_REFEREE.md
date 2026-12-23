# Review history

## 23 December 2026 · Initial technical review

[Read the full report](initial.md). An isolated automated reviewer received a mathematical account of the argument, equations, assumptions, worked examples and the proposed page and film statements. This review covered the scientific reasoning. It did not examine the executable files or the finished renderings. It is separate from journal peer review.

The text describes the prescribed density and the limits of the static approximation in section 6. Section 7 specifies the central Hessian at each event. Section 8 uses background area at leading order and specifies nonzero coupling. The film distinguishes the observed inward direction from the alternative sign.

## 23 December 2026 · Review of the published manuscript and calculations

[Read the complete report](public.md). A second, independent automated reviewer received six files from the [public version 1.0 sources](https://github.com/jonwashburn/computations/tree/b9f351378e8a2fbc041285e7dc95c2104a83ce01/papers/2026-12-inverse-square). The files were `main.tex`, `optics.py`, `check_paper.py`, `reproduce.py`, `tests/test_optics.py` and `requirements.txt`. The reviewer received a general scientific review rubric. It had no access to the first review, the author's working notes, the posting decision, the internet or a code runner. The report is reproduced verbatim. Its numerical confidence judgments are the reviewer's own.

This was a reading of the argument and the code. We separately ran the calculations and tests in a fresh directory. [Reproduction instructions](../README.md) describe how to repeat them. Both reviews are automated. This work remains a preprint.

### Response

The verdict was **accept with narrowed scope**. The referee found no fatal error in the calculation and identified three changes in the physical account. We agree with all three. The archive retains the original title, text and code.

1. **What fixes the exponent?** The title gives ordering too much credit. The two final intensities from the two-turn experiment cannot distinguish the histories. For the input $(1,0)$ a single turn already gives $2 I_2/I_1=2|z|^2$. That is the same positive signal as the phase comparison in the specified convention. It says nothing about which order occurred. The inverse square comes from the assumed local balance and metric interpretation in three spatial dimensions, with the stated source and boundary conditions.
2. **What is local?** Each event and light direction has its own auxiliary function $S$. The four samples in equation (9) belong to that function. The metric fixes its central second derivatives. The exterior example in the report rules out interpreting these functions as restrictions of one scalar across a whole screen in general. A common spacetime geometry is a different requirement.
3. **Which bodies fall?** The theorem gives two metric gradients. Converting one to a slow body's acceleration assumes the body follows a geodesic of the same metric that describes the light. The optical postulates alone leave the body's equation of motion open.

The boundary condition at infinity excludes an additional field proportional to radius. It matters for the quarter ratio. The original equation comparison in `check_paper.py` uses a fixed transcription alongside separate symbolic calculations. Its 21 matches test the text. The original exterior table uses the stated power law directly, and the original curvature calculation tests the Ricci tensor. Neither supplies the independent test of the tidal sign requested in the report.

The referee also suggests charging the full price and choosing the central value of $S$ to be zero. A prescription for that value would be an additional physical choice when the full cost depends on it. Dimensional consistency helps explain the area weight but cannot select a work function. We draw no conclusion about the sign of gravity from a variational problem with one shared scalar.

The original [response and reading notes](https://github.com/jonwashburn/computations/tree/2026-12-inverse-square-v1.0-review-1/papers/2026-12-inverse-square-review-1) remain available with the earlier calculation.

## 23 December 2026 · How version 1.1 addresses the reports

The ten-page paper is titled *The Inverse-Square Law in an Exchange Model of Gravity*. Both reports above concern the earlier work. The following references use the new numbering.

- Section 2 constructs the one-turn detector and shows exactly which information the two-turn intensities lose. Both detectors give the same input to the local work.
- Sections 4 and 5 assign the samples to the comparison at one event and direction. Section 8 proves a necessary and sufficient condition for a shared function on an open rectangle. In the exterior example the local condition fails. Integration along straight rays gives the Hessian of one logarithmic function.
- Section 6 states the law of motion for test bodies separately from Theorem 4. Section 9 changes that law, removes the falloff condition and charges the full price in three separate calculations.
- The calculations now construct the tidal matrix from the connection and compare its trace with the Ricci contraction. They solve the signed flux equation at each exterior radius. They also check a primitive, both endpoints and the projected Hessian. The [guide](../README.md) distinguishes the symbolic calculations from matching 26 pieces of typeset text.

The [reading notes](../READING.md) follow the physical argument. The two versions are preprints.
