# Changes made in response to the referee reports

The reports in this folder are reproduced verbatim. They are isolated automated technical reviews and do not confer journal peer review. Each was written from the manuscript and this package alone, without access to the other reports. Round 1 read an earlier draft, so its quotations and equation text refer to that draft.

## Round 1

Verdict: accept with narrowed scope. Five findings were marked P0. All five were checked by hand, found correct, and answered.

| Finding | Change |
| --- | --- |
| P0. The stress of the six streams needs a stated normalization, and the one form of a stream was written for the wrong tangent. | Section 6 now uses the affine tangent k = N/m with one form dt minus or plus dx. The normalization is part of assumption A5. A new paragraph shows that the alignment condition does not depend on it: for any constant between power and stress, the Einstein tensor is proportional to the stress of six equal streams only for an aligned pair. The abstract names the source. |
| P0. The ray stored as escaping was bounded. | The track now starts from rest at (0,1), and both closed forms are in the text and in the code. A test compares the stored tracks with them and confirms that a ray from (1,0) stays bounded at every turning rate. |
| P0. The introduction said that a finite sequence produces each metric. | The introduction now separates the exact finite null relation, the convergence of rays and areas, and the curvature of the smooth metrics. Section 4 gives the referee's example of a finite step that is not a chord of a smooth null ray, and a test evaluates it. |
| P0. The elapsed label was restricted to t >= 0 while later statements used negative values. | Section 6 extends the change to all real t by undoing it, and names the expanding branch where it is used. |
| P0. One curvature sample had the phase of a different event. | The curvature function now requires the cosine and sine of the label at which it is evaluated. The sample at u = 0 has the phase of u = 0, and two more labels are stored with their own values. The rational twelve-step run is stored separately with its own turning rate. |
| P1. The table of assumptions was incomplete. | Table 1 now lists the addition of the two clock readings, the offset of each ray, the single factor of the expanding metric, both stress normalizations and the use of one clock function at every event. A paragraph after it separates choices, identifications and normalizations, and says that no independent test is reported. |
| P1. The Lipschitz constant of Table 2 was a sampled maximum. | The constant is now 3.15. The package shows that it exceeds the grid maximum plus a bound on what can happen between grid points. Printed bounds are rounded up. |
| P1. The loop at a point needed a clearer interpretation. | A6 and Section 7 now say that the generator is chosen, that the result is algebra at one point, and that no connection between points is derived. |
| P1. Three conclusions were too general. | The sentence after Proposition 11, the proposed test in Section 9 and the meaning of the remaining proper time now name the family of metrics, sequences or observers they concern. |
| P1. The description of the checks said more than the checks did. | Every numbered formula now has an evaluation, including the five that had none. Figures 2 and 3 and each provenance tag are compared with the model. Fifteen more altered manuscripts and three more altered models must be refused. Section 10 and the README describe exactly this. |
| P1. Regularity conditions and one tidal argument were missing. | The profile of the wave is twice continuously differentiable and the arriving powers are continuous. Section 8 now proves the tidal values for every observer moving in the plane of the beams, and the package evaluates three such observers. |
| P1. Standard tools needed attribution. | The semi-implicit Euler step, the two-by-two description of Lorentz transformations and the conformal formulas are named and cited. |
| P2. Wording. | The case |z| = 2, zero inputs, the reading of the arriving power, the discrete second difference, the affine parameter and the floating-point function names are corrected as suggested. |

## Round 2

Verdict: accept with narrowed scope. No P0. The important revisions were made as follows.

| Finding | Change |
| --- | --- |
| P1. The link between causal order and the geometry was stated too strongly. | The abstract and Section 1 say that the order or the state of encounters determines a curved metric, and that the order of a history has not been shown to be the causal order of the resulting spacetime. P3 speaks of no direct order and requires compatible lists. Section 9 lists the question as open. |
| P1. The closing test for a law of succession needed its conditions. | It now applies to a law that retains Table 1, with the light of A5 as the source and a nonzero tide that is empty at every step. The referee's example of a wave that is empty only on average is included, and a test evaluates it. |
| P1. The power of the streams could be read as the total over six. | A5, the abstract and Section 6 say that each axis has the power E, half in each direction. |
| P1. Several formulas shared one evaluation, and some comparisons covered part of the text. | The complete text of all 32 numbered equations is compared, each has its own evaluation, and a test alters every one of them in three places. |
| P1. The checksum list must cover this folder. | It does. The reproduction command was run on the complete release, and a test covers an added folder. |
| P1. The Lipschitz bound did not mention rounding. | An allowance for rounding is included and stated in the caption of Table 2. Rational bounds are rounded up exactly. |
| P1. Conservation and smoothness needed precise conditions. | Theorem 13 states twice continuous differentiability and conservation as balance of flux. The region after the pulses is restricted to positive area. |
| P1. The trial that calibrates the clock is an assumption of its own. | A7 and Section 8 now describe the trial, its growing area, its normalization and the fact that it has to be prepared. |
| P2. Wording and code details. | The abstract, the sharpness calculation in Proposition 12, the trace in Theorem 9, the caption of Table 2, the remark on spreading light, the phase convention of the stored dial, the hash of real numbers and the stated range of step sizes are corrected as suggested. |

## Round 3

Verdict: accept with narrowed scope. No P0. The important revisions were made as follows.

| Finding | Change |
| --- | --- |
| P1. Area and clock calibration alone do not fix the metric of the crossing streams. | A7 now states the form of the metric, its equal treatment of the two transverse directions, the conversion of the latest half gain into lost area and the zero initial rates. Section 8 gives the referee's example of an unequal stretch. The sentence we added about its meaning was wrong and is corrected under Round 4. |
| P1. The constant behind the bounds of Table 2 relied on floating-point evaluation. | The constant is now 5.42. It follows from the closed form of the ray, in the new equation (13), and the package proves it with rational arithmetic. The roots and the exponential in the printed bounds are replaced by rational numbers that are not smaller. The larger constant raises the printed bounds. |
| P1. The limit of alternating profiles needed an argument and a stated sense of convergence. | Section 9 now speaks of rays and gives the reason, a difference of order h squared for each two steps. A test follows rays over a fixed interval as the step shrinks. |
| P1. The description of the checks was still broader than the checks. | The table of the two expanding pairs is now computed from the metric. The device is run encounter by encounter. The positions of the labels in Figure 1, the straight line and the ranges in Figure 2 and the definitions of the provenance tags are compared. Section 10 and the README describe sampled comparisons and name the curves that are evaluated from closed formulas. |
| P1. Convergence was proved for Lipschitz powers and used for continuous ones. | Proposition 12 now covers continuous powers, with the short argument in its proof. |
| P1. The introduction gave the expanding metric at every label. | It now names the labels at which the first account is occupied. Figure 2 marks the excluded label with an open circle. |
| P2. The clock of the trial, sampled tests and wording. | The trial reading is called an affine parameter of the rays. Sampled tests say so, and the solution at the trapping threshold is tested. The exact reading function stays rational for integer input. The average in P2 is uniform over unit inputs, the smallest value is attributed to m, and the leader in Figure 2 is moved. |

## Round 4

Verdict: accept with narrowed scope. Two findings were marked P0. Both concern material added after Round 3 or a helper function outside the range used in the paper. Both were confirmed with the package and corrected. No numbered equation, theorem or table value changed.

| Finding | Change |
| --- | --- |
| P0. The stretched plane of Section 8 was said to describe light accompanied by a gravitational wave. It also creates opposite transverse stresses. | The interpretation is removed. Section 8 now gives the two transverse terms and says that the stretched metric fails Einstein's equation with the two streams as its source. The test compared one component and missed this. It now compares the complete tensor. |
| P0. The function that bounds the rates of a ray returned a negative number for a negative turning rate. | It uses the size of the turning rate. A test covers both senses of turning and refuses the unbounded case. The paper uses a positive rate, so its bound is unchanged. |
| P1. The calibration of the clock contains a cancellation that a field equation would otherwise supply. | A new paragraph after Theorem 13 gives the Ricci component for a general factor L(A) and says which part is counted and which is assumed. A7 states the range of areas. A test evaluates four factors. |
| P1. The exact comparison over twelve steps is between two discrete sequences. | Section 10 and the README say so, and say that Table 2 is compared with smooth rays in floating point. |
| P1. The README promised every number in the preprint. | It now lists what is reproduced, which comparisons use the complete Ricci tensor, and what is not tested. Definitions of macros are compared, and altered ones must be refused. The exceptional price at size two has a test. |
| P1. The limit of alternating profiles needed a stability argument. | Section 9 now gives it for a fixed interval. |
| P2. Wording. | The proof of Theorem 4 names the span of the ten products and the profiles it covers. The second label is no longer called null. The tide is attributed to the assumptions it uses, the relative motion starts from relative rest, and the test record says what was sampled. |

## Round 5

Verdict: accept with narrowed scope. No P0. The remaining points were answered as follows. No formula, table value or conclusion changed.

| Finding | Change |
| --- | --- |
| P1. Table 1 did not name the conditions of Theorem 8 or the common ticks of Section 8. | A1 now names both. |
| P1. The last part of Theorem 4 needs a profile that depends on u alone. | The theorem says so. |
| P1. Integer derivative data could pass through floating-point division. | All derivative data are converted to rational numbers. A test uses integer data and requires exact output. |
| P1. The text comparison ignored the space that ends a control word, and an unlabelled equation could be missed. | The comparison respects control words. Every numbered display must be on the list. Altered manuscripts test both. The README says that the evaluations were transcribed by hand. |
| P1. Three recorded statements were stronger than their tests. | The tests now compare the exact fractions and the unrounded distance. |
| P2. Wording and code details. | The null relation is attributed to the starting event in the introduction. The area count imposes no separate differential equation on D. The screen value is called a sectional curvature of spacetime. The added variations state their differentiability. The bound function is restricted to the ray of Table 2. The description of the figure comparison is narrower. |

## Round 6

Verdict: accept with narrowed scope. No P0. This round read the released edition. After it, only this folder and the checksum list were added. The remaining suggestions are recorded here for a later version.

| Suggestion | Note |
| --- | --- |
| P1. The factor C between power and stress can be absorbed in the unit of mass only while that unit is free. | Correct. The paper leaves the unit undetermined. Once the conversion is fixed independently, equality requires C = 1, as A5 assumes. The alignment condition does not depend on C. |
| P1. The abstract could say that the order of encounters has not been identified with the causal order of spacetime. | Sections 1 and 9 say so. |
| P1. The comparison of formula text still treats a control space followed by a letter like a control word. | The printed formulas (13) and (31) are correct. The stricter comparison is left for a later version. |
| P1. Three tests have names broader than their content. | Their scope is the arrangement named in each test. Four streams toward the vertices of a regular tetrahedron would also give an isotropic stress, so six streams are a choice, as A5 states. |
| P2. Wording and input ranges. | The counts of Theorem 1 are counts of the sign, and the three slopes differ when z and q are not zero. Theorem 4 fixes the metric up to a constant. The power of the worked crossing is zero at its last instant. Proposition 14 concerns independent inputs. Reuse of the curvature routine requires admissible data. |
