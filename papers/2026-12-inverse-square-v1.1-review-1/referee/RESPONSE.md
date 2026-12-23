# What would distinguish two inverse-square fields?

**Response to the [report on version 1.1](v1-1.md)** · 23 December 2026

[Paper](https://doi.org/10.5281/zenodo.25582363) · [Demonstration and film](https://recognitionphysics.org/papers/inverse-square/) · [Earlier reviews](CHANGELOG_REFEREE.md) · [Repeat the examples](../README.md)

A body released twice as far away accelerates a quarter as much. That observation alone cannot tell us how the field couples to light. The referee gave a second metric with the same acceleration at **every** exterior radius. The two metrics disagree on the path of a light ray passing the body.

The report accepts the conditional results in the paper. Its three qualifications concern the physical assumptions. We agree with them. Here we work out what each qualification lets us test. These are supplementary results. The [archived text and six reviewed files](https://github.com/jonwashburn/computations/tree/2026-12-inverse-square-v1.1/papers/2026-12-inverse-square-v1.1) are unchanged.

## 1. What the empty exterior already gives

**[Assumed]** Use the linear, static, spherical two-potential metric of section 6. Write $f=\Phi'$ and $g=\Psi'$. The local balance and its interpretation as optical curvature are postulates. In the exterior $r>R$ take the two vacuum equations and the falloff condition

$$
 \frac{f}{r}+g'+\frac{g}{r}=0,\qquad
 f'-g'=\frac{f-g}{r},\qquad
 \lim_{r\to\infty}\frac{f-g}{r}=0.
$$

**[Calculated]** For differentiable $f,g$ the second equation makes $(f-g)/r$ constant. The limit makes the constant zero. The first equation then gives $(r^2 f)'=0$. Thus $f=g=\mu/r^2$. This argument never visits the center of the body. It uses only the vanishing exterior source, the field equations and the boundary condition. The interior calculation relates $\mu$ to the mass and the coupling.

If slow test bodies follow geodesics of this metric, their signed outward acceleration is $a_r=-f$. For $\mu\ne0$ the magnitude ratio at $2r$ and $r$ is $1/4$. The referee's alternative is $\Phi=-\mu/r$, $\Psi=+\mu/r$. It gives exactly the same $a_r$. Its radial null trace is $2(f/r+g'+g/r)=4\mu/r^3$, which violates the first vacuum equation.

### Compare the fall of a body with a ray of light

**[Assumed]** Let light also follow null geodesics of the stated metric. Work to first order with $c=1$. Put the unperturbed ray at $x=b>R$, $y=0$, traveling along increasing $z$ with $K=(1,0,0,1)$. Use the asymptotic static frame at both ends. Positive $x$ points away from the center.

**[Calculated]** The connection in section 6 gives $\Gamma^x_{ab}K^aK^b=\partial_b(\Phi+\Psi)$, where $\partial_b$ means varying the impact distance. For equal potentials $-\mu/r$ the change of direction is

$$
 \Delta K^x=-\int_{-\infty}^{\infty}
 \frac{2\mu b\,dz}{(b^2+z^2)^{3/2}}
 =-\frac{4\mu}{b}=4b\,a_r(b).
$$

An antiderivative of the integrand before the overall minus sign is $2\mu z/(b\sqrt{b^2+z^2})$. The projected potential in section 8 has slope $U'(b)=4\mu/b$. The signed turn is the negative of that slope. Restoring units, the **magnitude** of the small angle in radians is $4b\,|a_r(b)|/c^2$ for either sign of the coupling. The alternative metric has $\Phi+\Psi=0$ and gives zero turn. The comparison requires no mass or coupling calibration. Other mechanisms can produce the same relation.

## 2. Which rays share a comparison function?

Section 8 uses a common affine normalization. A rescaling $K\mapsto wK$ multiplies the tidal matrix by $W=w^2$. One may choose a different scale for each straight ray and still use an affine parameter if that scale stays fixed along the ray.

Put $b^2=x^2+y^2>0$, $r^2=b^2+z^2$ and $L=\mathrm{Hess}_\perp\log(b/\ell)$, where $\ell>0$ is a reference length. For the exterior with equal potentials,

$$
 L=\frac{1}{b^4}\begin{pmatrix} y^2-x^2 & -2xy \\ -2xy & x^2-y^2 \end{pmatrix},
 \qquad
 H_z=\frac{3\mu b^4}{r^5}L.
$$

**One plane.** Choose a fixed plane at height $z_*$ and assign each ray the scale $W=(b^2+z_*^2)^{5/2}/(\ell b^4)$. On that plane $WH_{z_*}=(3\mu/\ell)L$, the Hessian of a single logarithm. At $z_*=0$ this choice reduces to $W=b/\ell$. The single-plane obstruction in section 8 depends on comparing the rays with the same normalization.

**Two planes.** Let $\mu\ne0$ and take one positive continuously differentiable $W(x,y)$, fixed along each ray. Suppose $WH_z=F_z L$ is a Hessian throughout an open exterior patch, where $F_z=3\mu W b^4/(b^2+z^2)^{5/2}$. Equality of mixed derivatives in each row gives

$$
 L\begin{pmatrix}-\partial_y F_z\\ \partial_x F_z\end{pmatrix}=0.
$$

Since $\det L=-1/b^4$, $F_z$ is constant on each connected component. On any open overlap the same $W$ could work at heights $z_1,z_2$ only if $(b^2+z_1^2)^{5/2}/(b^2+z_2^2)^{5/2}$ were constant. Its logarithmic derivative is $5b(z_2^2-z_1^2)/[(b^2+z_1^2)(b^2+z_2^2)]$. Hence a common choice requires $|z_1|=|z_2|$. This allows a different scalar on each plane. The logarithm obtained by **integrating** the matrix along a ray in section 8 remains a separate result.

## 3. What selects the response to a single crossing?

The crossing count supplies one factor of $K\cdot P$. A detector supplies the other. For two decompositions of one unit rest mass, the same ray and unit detector coefficient, the raw intensity $I_2=q/(1+q)$ gives different totals. The signal $J=2q$ gives the same total.

| Two values of $q$ | Sum of $I_2$ | Sum of $J$ |
| --- | ---: | ---: |
| $1,1$ | $1$ | $4$ |
| $0,2$ | $2/3$ | $4$ |

We can characterize all scalar responses that pass this comparison for **every** positive mass.

**[Assumed]** Apply the same function $F(q)$ to each component and add the two readings. Require $F(0)=0$ and a lower bound on $[0,1]$. Nonnegativity or continuity suffices for the bound. At unit density, $\beta=1$ and $k=(\sqrt{2},0)$, require the sum to be independent of the split of every rest momentum.

**[Calculated]** For any $x,y\ge0$ with $x+y>0$, take the real spinors

$$
 u=(\sqrt{y/2},\sqrt{x/2}),\qquad
 v=(-\sqrt{x/2},\sqrt{y/2}).
$$

They have total momentum $((x+y)/2,0,0,0)$ and give $q_u=x$, $q_v=y$. Compare this pair with the construction for $(x+y,0)$. Split independence gives $F(x)+F(y)=F(x+y)$, also true at zero.

Set $D(t)=F(t)-tF(1)$. It is additive and vanishes at every nonnegative integer. On $[0,1]$ it is bounded below, and $D(t)=-D(1-t)$ bounds it above. For each positive integer $n$, $nD(x)=D(nx)=D(nx-\lfloor nx\rfloor)$ therefore stays bounded. It follows that $D(x)=0$ for every $x\ge0$.

Conversely, the determinant identity in section 3 gives

$$
 F(q_u)+F(q_v)=2|\beta|^2 F(1)\,K\cdot P
$$

for a linear response and any allowed split. Multiplication by the crossing count gives the stress form up to one free gain. The paper uses $F(1)=2$. Split independence alone allows other gains, including zero. It also leaves the question of which apparatus nature uses open.

## Boundary conditions and executable checks

The theorem retains a continuous density. A sharp surface would require an explicit matching argument. In the paper's signature and curvature convention, $\Lambda=2c_0$ in section 9 adds $-2c_0r/3$ to the outward acceleration. Positive $c_0$ therefore contributes an inward term.

The function `exterior` in `optics.py` evaluates the flux relation already derived. Its quarter ratio follows from that input. The function `field` calculates the connection, curvature and null traces. The uniqueness argument is analytic. The [supplementary script](../referee_checks.py) checks the two detector examples, the alternative metric, the normalization identities and the signed projected slope. These are symbolic calculations using the stated assumptions.

## Scope of the review

An isolated automated referee read the six public files `main.tex`, `optics.py`, `check_paper.py`, `reproduce.py`, `tests/test_optics.py` and `requirements.txt` at [the reviewed commit](https://github.com/jonwashburn/computations/tree/6ab634178502317da961f0caaec8c031ce997fcc/papers/2026-12-inverse-square-v1.1). It received a general review rubric, with no earlier reports or working notes and no access to a code runner. The [report](v1-1.md) is verbatim. The supplementary arguments and examples on this page were written in response. The report covers the preprint and the original calculations. It gives no verdict on this response. The work remains a preprint.
