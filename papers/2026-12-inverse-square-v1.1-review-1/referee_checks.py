"""Exact examples for the inverse-square paper. Run beside optics.py with Python 3.

The metric calculations are first order and use exterior points only. The rays
are straight at zeroth order. The signs refer to the derivative of the projected
potential with respect to increasing impact distance, not a sky-angle convention.
No measurements, uniqueness of physical laws or choice of coupling enter here.
"""
import sympy as s
from optics import ETA, compare, four, metric, turn, weight, zero


def split_sources():
    """One stream. Use K^0 = m = n = beta = 1 so the common flux is 1."""
    e = s.Matrix([1, 0])
    k = s.sqrt(2)*e

    def ray(u):
        return four((u[0], s.S.Zero, u[1], s.S.Zero))  # real spinors here

    K = ray(k)
    assert K == s.Matrix([1, 0, 0, 1])
    splits = {
        "perpendicular": (s.Matrix([1, 1])/s.sqrt(2), s.Matrix([1, -1])/s.sqrt(2)),
        "parallel": (e, s.Matrix([0, 1])),
    }
    rows = {}
    for name, (u, v) in splits.items():
        P = ray(u)+ray(v)
        assert P == s.Matrix([1, 0, 0, 0])
        flux = (K.T*ETA*P)[0]
        qs, signals, raw = [], [], []
        for half in (u, v):
            z = k.row_join(half).det()
            q = weight(z)
            zero(q-2*(K.T*ETA*ray(half))[0])
            a, b = turn(z), turn(s.I*z)
            i1, i2 = map(weight, a*e)
            minus, plus = (a*b*e)[0], (b*a*e)[0]
            J = s.simplify(s.im(2*(plus-minus)/(plus+minus)))
            zero(J-2*q)
            zero(J-2*i2/i1)
            zero(i2-q/(1+q))
            qs.append(q)
            signals.append(J)
            raw.append(i2)
        rows[name] = (tuple(qs), flux*sum(signals), flux*sum(raw))
    assert rows["perpendicular"] == ((1, 1), 4, 1)
    assert rows["parallel"] == ((0, 2), 4, s.Rational(2, 3))
    return rows


def conformal_rival(mu, b):
    """Evaluate a radial ray at (b,0,0) for Phi = -mu/r, Psi = +mu/r."""
    xyz = x, y, z = s.symbols("x y z", real=True)
    phi = -mu/s.sqrt(x*x+y*y+z*z)
    psi = -phi
    R, screen, gamma = metric(phi, psi, xyz)
    point = {x: b, y: 0, z: 0}
    acceleration = -gamma(1, 0, 0).subs(point)
    zero(acceleration+mu/b**2)
    ratio = s.simplify(abs(acceleration.subs(b, 2*b)/acceleration))
    zero(ratio-s.Rational(1, 4))
    radial = screen(1).subs(point)
    compare(radial, 2*mu*s.eye(2)/b**3, R.subs(point), 1)
    trace = s.simplify(radial.trace())
    zero(trace-4*mu/b**3)
    assert trace.is_nonzero
    # This alternative fails vacuum balance despite its quarter ratio.
    zero((phi+psi).diff(x))
    return ratio, trace


def plane_scales(mu, b):
    """A per-ray scale chosen on one plane stays fixed along that ray."""
    x, y, z = s.symbols("x y z", real=True)
    ell = s.Symbol("ell", positive=True)
    transverse = (x, y)
    radius = s.sqrt(x*x+y*y)  # away from the axis
    V = -mu/s.sqrt(radius**2+z**2)
    H = 2*s.hessian(V, transverse)+V.diff(z, 2)*s.eye(2)

    def w2(distance, height):
        return (distance**2+height**2)**s.Rational(5, 2)/(ell*distance**4)

    zero(w2(b, 0)-b/ell)
    L = s.hessian(s.log(radius/ell), transverse)
    for entry in w2(radius, z)*H-3*mu*L/ell:
        zero(s.simplify(entry))
    # If a smooth multiplier F times L is another Hessian, its mixed partial
    # conditions read L*(-F_y, F_x) = 0. L is invertible off the axis.
    F = s.Function("F")(x, y)
    for i in (0, 1):
        residual = (F*L[i, 1]).diff(x)-(F*L[i, 0]).diff(y)
        zero(residual-(L[i, 1]*F.diff(x)-L[i, 0]*F.diff(y)))
    zero(L.det()+1/radius**4)

    # Choose |z1| = a, |z2|^2 = a^2+d. Constants per plane drop out.
    a = s.Symbol("a", nonnegative=True)
    d = s.Symbol("d", positive=True)
    ratio = w2(b, a)/w2(b, s.sqrt(a*a+d))
    slope = s.factor(ratio.diff(b)/ratio)
    zero(slope-5*b*d/((b*b+a*a)*(b*b+a*a+d)))
    assert slope.is_positive
    return w2(b, z), slope


def impact_slope(mu, b):
    """Equal potentials. Integrate their transverse gradient on the whole line."""
    z = s.Symbol("z", real=True)
    b0 = s.Symbol("b0", positive=True)
    V = -mu/s.sqrt(b*b+z*z)
    f = V.subs(z, 0).diff(b)
    gradient = (2*V).diff(b)
    primitive = 2*mu*z/(b*s.sqrt(b*b+z*z))
    zero(s.simplify(primitive.diff(z)-gradient))
    slope = s.limit(primitive, z, s.oo)-s.limit(primitive, z, -s.oo)
    U = 4*mu*s.log(b/b0)
    zero(slope-U.diff(b))
    zero(slope-4*b*f)
    acceleration = -f  # assumes common slow geodesic motion
    zero(abs(slope)-4*b*abs(acceleration))
    zero(slope.subs(mu, -mu)+slope)
    return slope, abs(slope)


def main():
    mu = s.Symbol("mu", real=True, nonzero=True)
    b = s.Symbol("b", positive=True)
    for name, row in split_sources().items():
        print(name, "(q pair, source from J, source from I2)", row)
    print("Conformal rival (magnitude ratio, radial null trace)", conformal_rival(mu, b))
    print("Plane (w^2, log derivative of two-plane ratio)", plane_scales(mu, b))
    print("Equal potentials (signed impact slope, magnitude)", impact_slope(mu, b))


if __name__ == "__main__":
    main()
