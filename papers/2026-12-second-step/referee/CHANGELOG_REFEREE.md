# Independent readings and changes

These are independent model reviews of the supplied source, preserved verbatim. Reviewers had no access to one another's reports, the author's notes, external searches or code execution. The computations can be run separately using the instructions in the companion. A report is an argument to examine. It is neither experimental confirmation nor a journal decision.

## Report 01

Astra 6.3, xhigh. Review input SHA-256 `bd07654a0f7f1eea0fb1fef7f36fc6436ca7205d1b014026c7605e7425b3d119`. Earlier edition.

* The reviewer found a counterexample to the guide's assertion about position. Only the specified straight and square tests were insensitive to reversal of a quarter-turn. At step three the side detector separates the mirror turns. The paper now gives the three routes, their interference, the phase reconstruction and Figure 5. The companion includes the general formula, exact examples, a direct comparison with the site calculation and a regression test. The guide gives the corrected sensitivity. This also changes the experimental strategy. Motion can determine the turn before testing a proposed light response.
* The paper now explicitly distinguishes convergence to the point response from the exact response used for the short-time coefficient. An order-one change in the coefficient can survive a correction to the response proportional to the tick duration.
* The numerical class now enforces exact rational components and rejects the example with a floating-point input.
* The first reading packet omitted the manifest generated for the trial build. Later packets include a manifest for the files under review. Only after independent reading are the reports added and the complete release manifest generated. Each edition is regenerated in a fresh directory with its own manifest.

## Report 02

Astra 6.3, xhigh, in a new isolated session. Review input SHA-256 `96b15e25744cdbb133f41245d686fab33b19fc443e9162e6d4a27378a23b9c73`. Revised edition.

* The paper now spells out how difficult it is to distinguish opposite phases near zero. Halving a sufficiently small angle leaves about an eighth of the original probability difference.
* The network comparison now specifies the same positive mass throughout. Allowing the mass to shrink with elapsed time can remove the obstruction. Tests cover both qualifications.
* The mathematical and numerical conclusions concern the specified model. The proposed physical mappings still require evidence.

## Report 03

Qwen3.6-35B-A3B, BF16, isolated offline review of the edition sent to reader 02. Same input digest. Neither reviewer saw the other's comments.

* The concern about the sensitivity of the probabilities is warranted. We separate the ideal inversion from a laboratory protocol. No physical measurement is reported. The position tests and emission tests use different preparations. The later edition quantifies the small-angle gap at the side.
* Two sentences in the reviewer's summary conflict with the equations. The side comparison of 7/486 and 13/486 uses the two quarter-turns. The half-turn instead gives 2/243. The leading missed spin probability at two ticks has multiplier |1+z|². At nonzero charge momentum this coefficient vanishes at the **half-turn**, z = −1. The identity z = 1 gives a multiplier of four. The smooth generator and its one-third speed require a fixed nonidentity turn. The report remains verbatim.
* The quantity r is a squared length. The tests and the computations here distinguish rational results from the separate floating-point comparison. Reading code alone does not establish an execution result.

## Report 04

Astra 6.3, xhigh, isolated review of the typeset edition and companion sources. Review input SHA-256 `edab2996e47e5608f5df3a504611a76263375158ecda42ab2418213736d1d012`.

* The reviewer correctly found only four finite-duration comparisons where the guide promised six. The companion now runs both spins at all three phases of Table 1, including the mirror of B. A separate test requires those six ordered readings in the table written to light.csv. Each scaled reading differs from its limit by less than 0.002 at a tick of 1/4096 on the tested interpreter. The pass tolerance is 0.02.
* The manuscript is unchanged. No new result about a laboratory realization is inferred from the numerical comparison.

## Report 05

Astra 6.3, xhigh, isolated review. Review input SHA-256 `0540e8431ba3056231543f20069b3d732639245b061850deb2ca6a1166a57da8`.

* The reviewer identified an order-insensitive comparison for the two nontrivial photon ratios in the prose. The final checker compares the complete sequence of three ratios in table order. The mutation tests now exchange the two ratios, change the identity ratio and replace the first detector multiplier. All are rejected with the edition lock disabled.
* These are changes to regression tests only. The paper and the six numerical predictions are unchanged. The external reproduction on the revised package also checks the file manifest and runs fourteen tests.

## Report 06

Qwen3.6-35B-A3B, BF16, isolated offline review of the same sources as report 05. The report is verbatim.

* The practical objection is valid. Two-tick coincidences and the difference that detects an axis have fourth-order suppression. No detector efficiency, background, absolute tick or preparation resolution has been supplied. Sections 13, 14 and 16 restrict the result to ideal probabilities and specify the additional physical inputs. The exact point response has no sampling error in the model. Convergence of a different response to the point response with an error proportional to the tick is too weak for the coincidence comparison.
* Some of the summary and equation locations in the report are inaccurate. Section 8 gives the **sum** of the four route amplitudes ending at direction f as −(1−z)³ W_f ψ / 27. The six squared lengths add. Combining the six amplitudes first would be a different measurement. The side test is in Section 9. The finite mode construction, limit, response and photon tests occupy Sections 10 through 13. The axis comparison is Section 14. The eigenvalues ±|p|/3 refer to the free spin generator. The two-tick same-spin coefficient assumes the exact point response. The spin flips use the more general coefficient b.
* The code checks selected equations, figure values, tabulated examples and the manuscript digest. The general proofs, every coordinate of the drawings and laboratory feasibility are outside its scope. No reviewer in this series ran the software. The reproducible tests are separate evidence.

## Report 07

Qwen3.6-35B-A3B, BF16, isolated offline reading of the revised manuscript and computation sources, including the new tests. Review input SHA-256 `1f8f3391728064759256d774c494ae1434acebd5f656a17194ac6c65fa9aa6a7`.

* We agree with all three limits on physical interpretation. Section 11 fixes the phase away from the identity when taking the limit. In the free identity case, each direction propagates separately at a link per tick. The group speed of one third concerns a narrow packet on one free limiting branch at nonzero momentum. No selection mechanism for the phase is assumed. Section 15 identifies a missing contribution to the energy and momentum account under stated network premises. Section 12 requires additional response tests and leaves a transverse coefficient free. There is no claim of electrodynamics, universal speed or binding from the turn rule.
* Several summaries in the report require correction. Section 6 contains two distinct results. The two-entry obstruction gives zero common first-order speed on the specified two lines. The lower bound of six applies to a different problem with the stated nearest moves, isometry and comparisons of opposite pairs. It does not apply to arbitrary finite-range walks. Section 14 detects a difference between a street and a diagonal. Exact cubic symmetry survives. It is arbitrary rotations at finite resolution that can fail. The side experiment is in Section 9.
* In the square calculation, the identity is the sum over all six row effects. Each individual squared length is weighted by the corresponding launch probability. The sign in the photon formula is fixed by which spin is prepared. The same-spin coefficients are leading terms for the exact point response. The reviewer's statements about numerical verification refer to reading source only. Use the reproduction command for the executable checks and see the guide for their scope.

## Report 08

Qwen3.6-35B-A3B, BF16, isolated offline reading of the release manuscript and computation sources. Review input SHA-256 `1d5d84fb36a978859d3fc120901e5cf30358eb5285659aa6511d760fc3b50d5a`. Two short clarifications specify the launch spin and the equal momentum magnitudes used in the example. The predictions are unchanged.

* The report's conclusion is confined to the model. We agree. For precise hypotheses use the manuscript. In particular, the report again joins the two distinct statements in Section 6. The two-entry result is an obstruction to a common nonzero speed on two lines. The six-output minimum uses a separate isometry, the prescribed nearest moves and the stated symmetry tests. It counts output dimensions.
* The straight fraction is conditional on arriving along that direction. At the top detector multiply it by one third. The square amplitude in Section 8 also includes the launch row applied to the initial spin. The side reading in Section 9 resolves the ambiguity left by the straight detector. The small-angle estimate concerns opposite angles near zero. The two quarter-turns themselves have a fixed gap of 6/486.
* Sections 10 through 14 give the light model, limit, response assumptions and tests. The identity phase changes the limiting dynamics in general. The fourth-order statement concerns the two-tick same-spin coincidence with the exact point response. The spin flips are a different test. Section 15 assumes a fixed positive mass and a bounded combined endpoint correction for its network obstruction.
* The published report is unedited, including inaccurate section and equation references. Its description of software coverage is too broad. The executable checks cover selected expressions, numerical comparisons and the exact edition, as detailed in the guide. The report itself contains no software run.
