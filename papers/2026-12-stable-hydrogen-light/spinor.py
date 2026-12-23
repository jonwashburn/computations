"""Direct four-component current integrals for the paper's N=3 example.

Use x = m alpha r.  The factor 1/r in each orbital cancels the radial
Jacobian in a product.  A constant per orbital cancels on normalization.
The remaining radial factor is x**gamma * exp(-x/n).  F/G is constant,
so we can sum the full complex spin products over azimuth before applying
the radial factor and the travelling-wave phase.  No scalar link formula
enters the quadrature weights, orbitals or current.
"""

import cmath
from functools import lru_cache
import math


MASS = 511000.0
ALPHA = 1.0 / 137
SITES = tuple(range(-4, 6))
LINKS = tuple(range(-3, 6))


def principal(j):
    return j + 1 if j >= 0 else -j


def gamma(n):
    return math.sqrt(n*n - ALPHA**2)


def beta(n):
    return ALPHA / (n + gamma(n))


# Rationalize e_2 - e_1 to avoid subtracting two nearly equal energies.
K = MASS * (3*ALPHA**2/4) / (gamma(2)/2 + gamma(1))
SIGMA = math.sqrt(4*math.pi*ALPHA / (K * (math.tau / K)**3))


def orbital(j, mu, phi):
    """r times the unnormalized orbital divided by G_n at this direction."""
    n = principal(j)
    xi = math.sqrt(1 - mu*mu) * cmath.exp(1j*phi)
    g, f = 1.0, -beta(n)
    if j == 2:
        g, f = -f, g
    if j < 0:
        mu, xi = -mu, xi.conjugate()
    a = xi**(n-1)
    w = (a*(g-1j*mu*f), -1j*a*xi*f, a*(g+1j*mu*f), 1j*a*xi*f)
    if j < 0:
        return (1j*w[3], 1j*w[2], -1j*w[1], -1j*w[0])
    if j >= 3:
        return tuple(-z for z in w)
    return w


def current(v):
    return (0j, v[0], 0j, -v[2])


def inner(v, w):
    return sum(a.conjugate()*b for a, b in zip(v, w))


def complex_sum(values):
    values = tuple(values)
    return complex(math.fsum(z.real for z in values), math.fsum(z.imag for z in values))


def polar_nodes(count):
    """Even-order Gauss-Legendre quadrature in mu on the full sphere."""
    def polynomial(x):
        prev, val = 1.0, x
        for n in range(2, count + 1):
            prev, val = val, ((2*n-1)*x*val - (n-1)*prev)/n
        return val, count * (prev - x*val) / (1 - x*x)

    for i in range(count//2):
        x = math.cos(math.pi*(i + 0.75)/(count + 0.5))
        for _ in range(16):
            p, d = polynomial(x)
            x -= p/d
            if abs(p/d) < 4e-16:
                break
        else:
            raise ArithmeticError("unresolved polar node")
        _, d = polynomial(x)
        w = 2/((1 - x*x)*d*d)
        yield -x, w
        yield x, w


def scalar_angular(j, mu):
    """Independent comparison only, after multiplying the spin product by i."""
    if j == 0:
        return 2 * (1 + beta(1)**2*mu**2)
    n = abs(j)
    b = beta(2)*beta(3) if j == 2 else 1.0 if j == 3 else beta(n)
    return 2 * b * (1 - mu*mu)**n


def angular(mu, count, shift, errors):
    """At fixed mu, integrate every ordered pair over a periodic mesh."""
    basis = {j: orbital(j, mu, 0.0) for j in SITES}
    norms = {j: 0.0 for j in SITES}
    products = {(i, j): 0j for i in SITES for j in SITES}
    for index in range(count):
        phi = math.tau * (index + shift)/count
        v = {j: orbital(j, mu, phi) for j in SITES}
        for j in SITES:
            norms[j] += inner(v[j], v[j]).real
            for component, z in enumerate(v[j]):
                ref = basis[j][component] * cmath.exp(1j*(j + component % 2)*phi)
                errors["winding"] = max(errors["winding"], abs(z-ref))
            cv = current(v[j])
            for i in SITES:
                z = 1j * inner(v[i], cv)
                products[i, j] += z
                if i == j - 1:
                    err = abs(z - scalar_angular(j, mu))
                    errors["spin_product"] = max(errors["spin_product"], err)
    errors["forbidden"] = max(errors["forbidden"],
        max(abs(z)/count for (i, j), z in products.items() if i != j-1))
    return ({j: norms[j] * math.tau/count for j in SITES},
            {j: products[j-1, j] * math.tau/count for j in LINKS})


def norm_reference(n):
    """8 pi Z_n in x coordinates, evaluated only after the integration."""
    power = 2*gamma(n) + 1
    radial = math.gamma(power) * (n/2)**power
    angular_moment = math.prod((2*i)/(2*i+1) for i in range(1, n))
    return 8*math.pi*angular_moment*radial*(1 + beta(n)**2)


@lru_cache(maxsize=2)
def _integrate(fine):
    # Trapezoid rule in t=log(x), changing both the mesh and both endpoints.
    left, right, steps, polar, azimuth, shift = (
        (-16, 6, 440, 20, 32, 0.61) if fine else (-14, 5.5, 195, 12, 16, 0.27))
    dt = (right - left)/steps
    radii = []
    for i in range(steps+1):
        t = left + i*dt
        x = math.exp(t)
        dx = x*dt*(0.5 if i in (0, steps) else 1)
        g = {j: math.exp(gamma(principal(j))*t - x/principal(j)) for j in SITES}
        radii.append((x, dx, g))

    errors = dict(winding=0.0, spin_product=0.0, forbidden=0.0)
    squares = {j: [] for j in SITES}
    amplitudes = {j: [] for j in LINKS}
    for mu, w in polar_nodes(polar):
        norms, matrix = angular(mu, azimuth, shift, errors)
        phases = [cmath.exp(-1j*K*x*mu/(MASS*ALPHA)) for x, _, _ in radii]
        for j in SITES:
            squares[j].append(w*norms[j]*math.fsum(dx*g[j]**2 for _, dx, g in radii))
        for j in LINKS:
            radial = complex_sum(dx*g[j-1]*g[j]*phase
                                 for (_, dx, g), phase in zip(radii, phases))
            amplitudes[j].append(w*matrix[j]*radial)
            if mu > 0 and not amplitudes[j][-1].imag < 0:
                raise ArithmeticError(f"forward-wave phase at j={j}")

    norm = {j: math.fsum(squares[j]) for j in SITES}
    result = {j: SIGMA * complex_sum(amplitudes[j])/math.sqrt(norm[j-1]*norm[j])
              for j in LINKS}
    errors["norm_relative"] = max(abs(norm[j]/norm_reference(principal(j))-1) for j in SITES)
    errors["imaginary_relative"] = max(abs(z.imag)/abs(z) for z in result.values())
    if not all(0 < z.real <= SIGMA for z in result.values()):
        raise ArithmeticError("signed current amplitude outside the stated range")
    if not all(0 <= value < 5e-11 for value in errors.values()):
        raise ArithmeticError(f"spinor discrepancy {errors}")
    return {j: z.real for j, z in result.items()}, errors


def links(fine=False):
    """c_j in eV, indexed by the source j for the transition j to j-1."""
    return dict(_integrate(fine)[0])


def diagnostic():
    """Compare two direct meshes with the independent scalar optical integral."""
    from physics import direct, example
    first, refined = links(), links(fine=True)
    relative = max(abs(first[j]/refined[j] - 1) for j in LINKS)
    scalar = direct(MASS, ALPHA)["a"]
    moments = float(example()["a"])
    discrepancy = max(abs(values[1]/reference - 1)
                      for values in (first, refined) for reference in (scalar, moments))
    digits = {format(value, ".8g") for value in (first[1], refined[1], scalar, moments)}
    if not (relative < 5e-11 and discrepancy < 5e-11 and len(digits) == 1):
        raise ArithmeticError("inconsistent current integrals or eight-digit rounding")
    return {"links": refined, "a_eV_8g": digits.pop(), "scalar_a_eV": scalar,
            "moment_a_eV": moments, "max_link_mesh_relative": relative,
            "max_optical_relative": discrepancy,
            "coarse_errors": dict(_integrate(False)[1]), "fine_errors": dict(_integrate(True)[1])}


if __name__ == "__main__":
    import json
    print(json.dumps({"[Calculated]": diagnostic()}, sort_keys=True, indent=2, allow_nan=False))
