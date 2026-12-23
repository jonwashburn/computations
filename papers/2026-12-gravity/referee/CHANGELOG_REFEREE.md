# Technical review of four gravity preprints

## What was reviewed

Each paper went through two isolated text reviews. Each submission included one manuscript, its figure sources and the common calculation package. The four manuscripts were separate submissions. There were no external data. The reviewers had no tools, prior reports, private research files or execution results. They inspected the text. Their reports do not certify execution or the rendered PDFs. This was a technical audit, separate from journal peer review.

The first horizon report explicitly limits its reading to the text it received. The second review covered the complete opening as well as the arguments that follow it. Each report below is the original returned text. Short names identify the paper and the review round. The second reports concern the manuscripts after the first responses. We describe subsequent clarifications and test additions below.

| Preprint | First report | Second report |
| --- | --- | --- |
| What One Light Beam Can Tell Us About Curvature | [First](curvature.md) | [Second](curvature-final.md) |
| Four Angles in Graviton Scattering | [First](scattering.md) | [Second](scattering-final.md) |
| Radiation Entropy and Message Recovery | [First](radiation.md) | [Second](radiation-final.md) |
| Counting Horizon States and Measuring Gravity | [First](horizon.md) | [Second](horizon-final.md) |

## Curvature

**P1, sign of the intercept.** The first report found that naming the intercept with the conventional cosmological symbol invited an opposite sign. The manuscript specifies the metric signature, curvature and contraction conventions. It writes the law with the intercept on the source side. Moving a vacuum stress of density ρ from the explicit source into that intercept adds κρ to it. The paper also spells out what the calibration assumes about the beam itself.

After the second report we corrected the reference in Section 6 to the theorem that gives the full tensor equation. We explained why the choice of spatial planes matters for sources with nonzero trace. The branch diagram uses the same scale on both axes. The calculation contracts curvature components, tests the trace and cyclic relations, compares two branches and verifies the scale and plotted signs. A finite example cannot establish that there is a single instrument for every observer and every tidal addition. The choice of branch, coupling and vacuum offset still require physical information.

## Scattering

The manuscript specifies which helicities enter, uses a common normalization for the graviton subtraction and states the convergence conditions on the regulator. It gives a rational bound on the inverse norm and on the error of inverting the truncated matrix. Following the second report we specified which helicities the drawing shows, distinguished the symbols for the inverse norm and the data, and cited the complex-scalar convention in the particle table. We added a numerical comparison using direct integration of the paired powers after angular reduction. It does not test the contour argument itself.

The example concerns four exact differences of a particular absorptive contribution. Other amplitude classes, physical selection of states, separate species with equal aggregate weight and the stability of inference from experimental data fall outside this result.

## Radiation

The fixed preparation has one excitation per packet. The manuscript distinguishes the two arrival orders and the product and entangled preparations. The program computes dephasing by conjugation and averaging and compares the Bell example with a calculation over subsets. After the second report we made the product hypothesis explicit in the caption, specified the memory transfer phase and distinguished exact recovery from approximate tests. We added a superposed product case and a small-loss example with residual 1/n². The block bounds require independent, unencoded packets. A gravitational emission law remains a separate problem.

## Horizon area and heat

**P1-1, circular examples.** The original area examples compared quantities copied from the same value. The program now evaluates the entropy from separate area and coupling inputs. Tests vary one and then both. The bias example computes exp(D) as a product from rational amplitude ratios and compares it with a tolerance. The tests cover equality, exclusion and a change of threshold. Related examples for the curvature branches and phase loss now use contractions and matrix arithmetic.

**P1-2, scope of reproduction.** The generator and the manuscript comparison reuse the same calculation functions. The instructions describe this explicitly. The comparison tests repeatability, the transcription of calculated quantities and the integrity of the supplied source. The proofs require separate mathematical scrutiny.

The paper now specifies the endpoint enthalpy data and the freedom in the last pressure if one endpoint is omitted. It contrasts alternative choices of cost and accessible degrees of freedom. After the second report we labeled the external area normalization, clarified the bias threshold and added tests that change the scale, slope and bias increment in the figures. A common microscopic area assignment and a capacity on the same cut remain physical assumptions. State counting alone cannot fix the absolute scale.

## Reproduction

Use the [instructions](../README.md) with all four manuscripts. The distribution includes the source digests and the reports. In a separate typesetting test we found and fixed a LaTeX error in the title definition used when the institute style is absent. The calculations and the proofs do not depend on this style. The program generates the numerical tables and their output digests in a fresh directory. It tests the printed examples, numerical bounds and deliberate changes to those examples. A source digest can detect a changed file but cannot validate a physical identification.
