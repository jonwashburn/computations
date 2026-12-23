# The two squares in the argument

Imagine you know the acceleration at one radius outside a spherical body. You can predict the magnitude at twice that radius without knowing how the body produces the field. What, then, does an exchange model add?

## One square concerns motion

The first two turns can give identical intensities in either order. For the inputs in Table 1 a third turn gives first-channel intensities of one half and one. The difference between the histories is already present before the third turn. In equation (1) the bar means complex conjugation. Taking the adjoint reverses the turn, so $U(z)^\dagger=U(-z)$.

**[Assumed]** The readout compares the two first-channel amplitudes in a fixed phase convention. It distinguishes two histories that have the same final intensities. A different detector can give the same positive source signal. After a single turn on $(1,0)$ the intensities are $1/(1+q)$ and $q/(1+q)$. Twice their ratio, second over first, is $2q$. The replacement loses the order information. For each stream with four-momentum $P$, let $nP^0$ be the number of stream members per unit spatial volume in the chosen frame. The two spinors describe the **same** member crossing the ray.

**[Calculated]** The signal per crossing is $\alpha(K\cdot P)$. The number of crossings per unit transverse area and affine interval is $n(K\cdot P)$. Their product contains the square of a spacetime inner product. This factor describes how motion affects the source. Here $K\cdot P=K^aP_a$, with the index lowered using the metric of signature $(+,-,-,-)$.

The detector gain and phase reference enter before any gravitational equation. If the gain vanishes, both accelerations vanish. Their ratio is then undefined. Even at nonzero gain, a small mean amplitude in equation (3) increases sensitivity to error in the coherent comparison.

## What connects that signal to gravity?

The comparison field has its own cost, and the crossing has its own cost. To ask how changing one affects the other, subtract those two separate contributions from the cost of their combined shear. The residual $st$ vanishes if either input vanishes. It changes sign when just one input changes sign. These are useful properties for a coupling, and they leave a physical choice.

**[Assumed]** Equation (10) charges this mixed part at a crossing. Each central event and light direction has its own comparison function. The four nearby samples refer to that function. Only its central second derivatives have a prescribed geometric meaning. The [referee’s exterior example](referee/public.md) explains why one shared scalar across the screen generally fails. The proportionality, area weight, equilibrium condition and the rule that links the central second derivatives to one geometry all require physical input. In particular, equation (14) supplies the geometric interpretation. The vacuum example after Proposition 3 shows what can go wrong without it.

In Proposition 3 the kinetic stress is symmetric because every contribution is proportional to $P_aP_b$. The same symmetry is built into the Ricci tensor for the metric connection. A contraction with $K^aK^b$ could never detect an antisymmetric part. Even within the symmetric tensors the contraction leaves an arbitrary multiple of the metric.

## The other square concerns radius

**[Assumed]** Work to leading order for a static sphere in three spatial dimensions. Assume slow bodies follow geodesics of the metric used for light. Supply a density at rest and neglect pressure at this order. The calculation prescribes the matter distribution. It gives no mechanism to support that distribution against gravity.

**[Calculated]** With the common geometry and the stated boundary conditions the two gradients agree. The second-order radial equation gives $(r^2 f)'=\kappa r^2\rho/2$. Outside a bounded source $r^2 f$ is constant. Doubling the radius multiplies the background area by four, and the acceleration magnitude falls to a quarter. Both signs of the conversion give that same ratio. Observing the ratio cannot decide which detector or conversion law is present.

Figure 2 uses a different example with matter at every finite radius. For the density $6/(1+r)^4$ in the paper's units,

$$
 M(r)=8\pi\frac{r^3}{(1+r)^3},\qquad
 \frac{a_r}{\alpha}=-\sigma\frac{r}{(1+r)^3}.
$$

Differentiate the mass expression to obtain $4\pi r^2\rho(r)$ and evaluate it at the center to fix the integration constant. The arrow goes to zero there. At a finite radius the enclosed mass is still growing. This is why the two curves in Figure 2 have a different shape from the exterior arrows in Figure 1.

## Why integration changes the answer

Imagine sliding a narrow beam sideways while holding its direction fixed. Could you recover the local tidal readings everywhere on that screen by taking second derivatives of a single map? For the field of an isolated sphere, at the closest approach the longitudinal derivative in equation (23) is $\mu/b^3$. Slide the beam to twice the impact distance and this term falls to one eighth. Proposition 6 requires it to be constant across a rectangle. The local prescription cannot be one shared map there.

Add the readings along a whole straight path instead. The two eigenvalues now have the same magnitude $4|\mu|/b^2$ and opposite signs. One function, $4\mu\log(b/b_0)$, yields both. The reference length $b_0$ only changes the additive constant. This is a calculation of integrated tidal components at first order. It assumes the path stays outside the material source.

## Two ways to lose the quarter

The exterior law makes two independently testable demands of the mathematics. At infinity, removing the condition on $(f-g)/r$ allows an extra radial acceleration $-2c_0r/3$. For the falling body, leaving the optics fixed and adding a conformal factor to the metric it follows allows an extra acceleration $-\epsilon/r^3$. Section 9 obtains both terms. They isolate the roles of the boundary and the law of motion.

## Source versions

The [ten-page version 1.1](https://doi.org/10.5281/zenodo.25582363) has SHA-256 `aa9593856296d12afa5eecbccc8faae3ed40939a227a61f63cf69272a86971d2`. Its [calculation files](https://github.com/jonwashburn/computations/tree/2026-12-inverse-square-v1.1/papers/2026-12-inverse-square-v1.1) use the same manuscript source.

The paper uses [version 1.0 of the pair construction](https://doi.org/10.5281/zenodo.25574765) and [version 2 of the light-beam example](https://doi.org/10.5281/zenodo.25422748). The [archived version 1.0](https://doi.org/10.5281/zenodo.25580615) and [Pith's original upload](https://pith.science/preprint/the-inverse-square-law-from-ordered-exchanges-71fxis/pdf?as=uploaded) share SHA-256 `f44650a75c40671312c2894e6242c426be96d3925904f359524cc37333d8230c`. The [timestamp receipt](https://pith.science/seal/b626b2c2d460ce55) identifies that file. The earlier calculation files are fixed by the [original commit](https://github.com/jonwashburn/computations/tree/b9f351378e8a2fbc041285e7dc95c2104a83ce01/papers/2026-12-inverse-square) and its checksum manifest.
