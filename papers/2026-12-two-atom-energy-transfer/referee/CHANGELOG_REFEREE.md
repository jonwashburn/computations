# What changed after each referee round

The referee is an automated reviewer, the model gpt-6.3-astra. In each round it received only the files named below. It had no tools, no access to anything else and no information about the author or earlier rounds. Its reports are printed here word for word.

## Round 1

[Report](round1.md). Files: the manuscript source, the text of the PDF, `engine.py`, `fixtures.py` and `check_paper.py`. Verdict: accept with narrowed scope. The referee derived the solved line, the exit law, the uniform approximation, the delay theorem and the hydrogen estimates again and found them correct. Four statements around them went too far.

| Finding | What changed |
|---|---|
| Corollary 6(3) could be read as one coupling threshold for infinitely many cuts. That is false. | The cut is now fixed before the threshold is chosen. The text explains why one threshold need not serve every cut, and names the referee's counterexample. A test reproduces the counterexample in exact arithmetic. |
| "A lasting gain exactly when its red light has a way out" is stronger than Theorem 7(4). A device with both red exits sealed can trap energy in a standing state. | The criterion now says that the second atom settles in its lower excited level, with its upper level empty. Section 6 works out the referee's sealed example, with the limits 1/25 and 1/50. The program runs it. Statements about shares are limited to the matched line. |
| Table 4 said that all readings lie in 0 < Jt <= 40. The last seven did not. | The readings now lie inside the range, and they start at the first instant instead of at Jt = 1/2. This matters. The largest distance occurs at half a period of the energy mismatch, which the old grid missed. The four distances and the interaction energies in Table 4 are larger than before. A grid three to five times finer gives the same values. The floors changed in the fourth digit. The number of readings and the last one are now stored and tested. |
| "With two levels the answer is no" is false in general. | The text now makes the statement for a matched line that continues past both atoms, and says that other arrangements can trap a part of the excitation. |
| The weak-link parameter needed a gauge and a definition. | Section 4 names the basis in which the hopping is real, defines the parameter as the reflected probability averaged over the band, and says what "returned fraction" means. |
| Hydrogen statements were broader than Proposition 8. | The abstract and Section 7 now name axial, circularly polarized modes. The premises behind the coupling ratios are listed. The condition for positive frequencies is stated in Section 2. |
| The lifetime discussion was only a comparison of scales. | Section 7 now proves a lower bound on the matched line when 2s decays at a constant rate. The probability is at least 1/4 minus rate times time. For the free two-photon rate this gives at least 1/8 until 15.2 ms. A direct integration with loss agrees. |
| Several checks in `check_paper.py` could not fail. | The early bound is now tested where it lies below 0.2. The emission norm is computed from the operator. The pulse integral is evaluated by quadrature. New tests cover signs at fixed cuts, contacts that depend on the frequency, a sealed device, Bessel values against an integral, shorter time steps and longer sums. The descriptions say that finite tests do not prove the theorems. |
| Provenance of inputs. | The data file separates inputs from results, and the unit conversion is listed. The recoil correction is described as first order. The premises of the free-space branching ratio are stated. |
| Proposition 9 for unbounded operators. | The operators are now assumed bounded, which covers the use made here. |
| Accuracy comments in the code. | The remainder of the time stepper is stated correctly. The distance to the line is described as restricted to the retained cells. |
| Smaller points. | The omitted constant in the 1s estimate, the common phase of the comparison pulse and the small component of 3p are now in the text. Names in the code follow the paper. |

## Round 2

[Report](round2.md). Files: the manuscript source, the text of the PDF, `README.md`, `reproduce.py`, `check_paper.py`, `engine.py`, `fixtures.py`, `fixtures.json`, `TESTS.txt` and both test files. Verdict: accept with narrowed scope. The referee derived every theorem again and found them correct, and put its overall confidence in the central results at 96 percent. One sentence of the abstract was false, and one case in the program was wrong.

| Finding | What changed |
|---|---|
| "Every axial, circularly polarized mode drives both transitions" is false. The opposite handedness does not drive the chosen pair of states, and neither does an atom at a node of the wave. | The abstract and Section 1 now name one fixed circular polarization with an antinode at each atom. Section 7 states what happens for the opposite polarization and at a node. |
| The program for both transitions ignored a mirror placed in the first atom's arm. | The mirror strength now acts at any red link in either arm, and a position between the atoms is refused. New tests compare four mirror positions with the matched line and confirm that a sealed first atom sends nothing into its own arm. No printed number changes, because Table 4 has no mirror. |
| Exact settling is proved for the matched line and the sharp-delay model only. With both transitions active a small bound part can persist. | Sections 1 and 9 now say so. Section 5 derives the bound part from the determinant condition and gives its size for the hydrogen ratios. The program finds the state and a test confirms that it is an eigenstate of the full space. |
| The standing state in Section 6 needed an argument that nothing else persists at the second atom. | The invariant states are now listed and the start has no overlap with the ones centered at the second atom. The paragraph is titled "Both red exits sealed", fixes the phase and mentions the blue light that still leaves. |
| The sign change at far cuts was shown for three couplings and with truncated series. | The text now presents it as evidence at three couplings and names the contact functions. The test uses longer arms and bounds both truncations far below the smallest flow. |
| Some checks covered less than their descriptions said. | The checker now ties every table entry to its row and column. The damage test edits the full source for each number, and another moves correct entries to wrong places. The time of the largest distance in Table 4 is stored and tested. The strong-coupling value 0.29 in the README is computed and tested. The descriptions name what the two hydrogen routes share. |
| The volume convention behind the coupling ratios was not stated. | Section 7 now defines the volume for one cell and lets the overlap of the mode with the end cell supply the rest. |
| Sources for the physical constants were missing, and run settings were labeled as results. | The CODATA 2022 adjustment is cited. The data file separates inputs, settings and results. |
| Standard results deserved closer attribution. | The chain propagator, the weak-link scattering formula and the decay-rate law now have references. |
| The end of the window was rounded up. | It now reads 15.19 ms, which lies below the computed end. |
| Smaller points. | The domain of the transmission formula, the meaning of a coherent return and the exact grid of Table 4 are stated. The grid now includes the start of every interval. That lowers the four floors in Table 4 by less than 0.001 and changes no other entry. |

## Round 3

[Report](round3.md). Files: as in round 2, after its corrections. Verdict: accept with narrowed scope. Every theorem was derived again and confirmed. The confidence for the work as a whole was 0.94. No printed number changed.

| Finding | What changed |
|---|---|
| The program's value for what the bound part adds to B's 3p probability counted only one of the two configurations in which B is in 3p. The correct value is larger by the factor 1 + v^2, where v is the ratio of the two amplitudes, about 7 parts in a million. | The formula is corrected. A test now applies the full projector for B's 3p level to the constructed state. The printed value, 0.000026, is the same. |
| The bound part shows that B's upper level need not empty. It does not by itself show that B's 2s probability has no limit. | The sentence now says that exact settling fails in general because the upper level need not empty. The two reduced equations behind the bound part are printed. |
| Three examples do not show that every coupling threshold fails at some cut. | Section 5 now proves it for every coupling of the form Delta/J = 10K with K at least 5. The argument follows the one in the report, checked independently. The program verifies the error bound in exact arithmetic. |
| Several checks were narrower than their descriptions. | Table cells are now read column by column. All derivatives in Corollary 6(3) are tested. The floor in the delay model is compared with weight that has already escaped. The remark on two mirrors has a test. |
| Some functions accepted inputs outside the theorems. | Mirror strengths, returned amplitudes, path lengths and the contact angle are now checked, with four new tests of refused inputs. |
| The loss model behind the lifetime window was not fully specified. | The text now says that each configuration decays into states of its own and that nothing returns. |
| The review room did not contain every file that the reproduction script needs. | The published folder contains them all. The script stops if one is missing or altered. |
| Smaller points. | The abstract says "at each separation a sufficiently weak fixed coupling". The basis with real hopping is named again where it is used. The frequency ratio 5 : 32 is identified as a limit. The remark on a line without exits refers to Proposition 4. |

## Round 4

[Report](round4.md). Files: as in round 3, after its corrections, with `LICENSE` and `requirements.txt`. Verdict: accept with narrowed scope, and "build on" for the use of the programs. No stop-ship problem was found. The confidence in the central results was 97 percent. The points below were taken up after the round. No theorem changed.

| Finding | What changed |
|---|---|
| The hydrogen calculation concerns the field near one atom. It does not construct a host. | The abstract speaks of matrix elements at an atom. Section 7 says that one standing wave through both atoms has antinodes at both only for special wave numbers, so the host must shape the field at each contact. |
| A bound state with weight at both atoms does not suffice if another state has the same energy. | Section 5 now shows that no antisymmetric state has that energy. The program tests the signs used there. |
| Some checks shared more with the results than the descriptions said. | Every entry of Table 2 and every plotted point is now recomputed by direct integration. The norms and the angular integral for hydrogen are recomputed by quadrature. The test of the delay uses the full sum from the proof. The README says what the routes share. |
| The weight near the ends of the arms was tested at the last time only. | It is now tested at every reading. |
| A probability below 10^-30 lies near the square of the rounding error. | The paper now states 10^-20, far above it. |
| The program for the delay floor lost its digits at very small contact angles. | The formula is evaluated in a stable form and tested at an angle of 10^-9. |
| The remark on two mirrors rests on a finite time. | The README now names the time. |
| Smaller points. | A finite device "cannot settle at a changed reading". The end of the lifetime window moves out in proportion. The assumption mark is attached to the fixed Coulomb center. Table 5 lists all four inputs. The last sentence names the matched line. |
| `SHA256SUMS` was not in the review room. | The published folder contains it, and the reproduction script was run on that folder. |
