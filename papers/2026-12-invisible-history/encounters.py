"""Exact arithmetic for The Invisible History. No floating point or sampling."""
import os

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Use Python without -O or PYTHONOPTIMIZE.")

from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt


def exact(x):
    if type(x) not in (int, Q):
        raise TypeError("Use an integer or Fraction.")
    return Q(x)


def count(n):
    if type(n) is not int:
        raise TypeError("Expected an integer count.")
    if n < 0:
        raise ValueError("Expected a nonnegative count.")
    return n


@dataclass(frozen=True)
class Z:
    """A Gaussian integer."""

    re: int
    im: int = 0

    def __post_init__(self):
        if type(self.re) is not int or type(self.im) is not int:
            raise TypeError("Both Gaussian components must be integers.")

    def __add__(self, b):
        return Z(self.re + b.re, self.im + b.im)

    def __sub__(self, b):
        return Z(self.re - b.re, self.im - b.im)

    def __mul__(self, b):
        return Z(self.re*b.re - self.im*b.im, self.im*b.re + self.re*b.im)

    def conj(self):
        return Z(self.re, -self.im)

    def square_norm(self):
        return self.re**2 + self.im**2


I = Z(0, 1)
B0 = (Z(1), Z(0))
C0 = (Z(0), Z(1))


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def mix(B, C):
    """Return the two numerators. Their common divisor gains a factor sqrt(2)."""
    return (tuple(b + I*c for b, c in zip(B, C)),
            tuple(c + I*b for b, c in zip(B, C)))


def gram(A, B, C, d):
    """Return d H*H with B and C supplied as numerators over sqrt(d)."""
    def entry(i, j):
        return (Z(d)*A[i].conj()*A[j] + B[i].conj()*B[j] + C[i].conj()*C[j])
    return tuple(tuple(entry(i, j) for j in range(2)) for i in range(2))


@dataclass(frozen=True)
class Law:
    """A four-position cycle. compatible() imposes the additional determinant test."""

    a: Q
    b: Q
    q: Q
    v: Q

    def __post_init__(self):
        for name in ("a", "b", "q", "v"):
            object.__setattr__(self, name, exact(getattr(self, name)))
        if min(self.a, self.b, self.q) < 0 or self.a + self.b + self.q != 1:
            raise ValueError("The three rates must form a probability vector.")
        if self.q == 1:
            raise ValueError("A never participates.")
        if abs(self.v) > self.c:
            raise ValueError("A cycle exit would be negative.")

    @property
    def c(self):
        return Q(1 - self.q, 2)

    @property
    def u(self):
        return Q(self.a - self.b, 2)

    def cycle(self):
        return (self.u, self.v, -self.u, -self.v)

    def exit(self, n):
        """Algebraic cycle position, even when that position is unreachable."""
        w = self.cycle()[count(n) % 4]
        return self.c + w, self.c - w

    def prefix(self, n):
        """Probability of N >= n."""
        return self.q**count(n)

    def marked(self, n):
        """Joint masses at N = n, ordered by first partner B then C."""
        mass = self.prefix(n)
        return tuple(mass*p for p in self.exit(n))

    def conditional_B(self, n):
        B_mass, C_mass = self.marked(n)
        if not B_mass + C_mass:
            raise ValueError("The conditioning event has zero probability.")
        return B_mass / (B_mass + C_mass)

    @property
    def S(self):
        return self.a + self.q*(self.c + self.v)

    @property
    def F(self):
        return Q(1, 2) + (self.u + self.q*self.v)/(1 + self.q**2)

    @property
    def center(self):
        return Q(1, 2) + self.u/(1 + self.q**2)

    @property
    def radius_squared(self):
        return self.q**2 * self.a * self.b / (1 + self.q**2)**2

    def compatible(self, S):
        return (exact(S) - self.a - self.q*self.c)**2 <= self.q**2 * self.a * self.b


def read_rows(A, B, C, d, D):
    """Compute the three rates and the relative imaginary part from the rows."""
    if type(d) is not int or type(D) is not int:
        raise TypeError("Expected integer scale and Gram determinant.")
    x, y = det(B, A), det(C, A)
    if D <= 0 or d <= 0:
        raise ValueError("The Gram determinant and row scale must be positive.")
    return Law(Q(x.square_norm(), d*D), Q(y.square_norm(), d*D),
               Q(det(B, C).square_norm(), d*d*D), Q((x*y.conj()).im, d*D))


def run(z):
    """A=(1,z), B=(1,0), C=(0,1)."""
    return run_rows((Z(1), z), B0, C0)


def run_rows(A, B, C):
    """Evaluate two algebraic cycles, including their boundary."""
    original_B, original_C = B, C
    T = gram(A, B, C, 1)
    determinant = det(*T)
    assert determinant.im == 0
    D = determinant.re
    states = []
    for n in range(9):
        d = 2**n
        scaled_T = gram(A, B, C, d)
        assert scaled_T == tuple(tuple(Z(d)*x for x in row) for row in T)
        state = read_rows(A, B, C, d, D)
        assert state.compatible(state.S)
        assert (state.F - state.center)**2 <= state.radius_squared
        states.append(state)
        if n == 2:
            assert B == tuple(Z(0, 2)*x for x in original_C)
            assert C == tuple(Z(0, 2)*x for x in original_B)
        B, C = mix(B, C)

    # Independently sum the first four terms from the row updates. Later
    # terms repeat with the common ratio q^4, so this includes the full tail.
    for k, h in enumerate(states[:5]):
        q = h.q
        assert states[k+4] == h
        successor = states[k+1]
        assert (successor.q, successor.u, successor.v) == (q, h.v, -h.u)
        hits = []
        for j, t in enumerate(states[k:k+4]):
            assert (t.a, t.b) == h.exit(j)
            # Sum both orientations of every contact, including the last.
            B_mass = 2**(j+1) * (q/2)**j * (t.a/2)
            C_mass = 2**(j+1) * (q/2)**j * (t.b/2)
            assert (B_mass, C_mass) == h.marked(j)
            assert B_mass + C_mass == q**j * (1 - q)
            hits.append(B_mass)
        assert sum(hits[:2]) == h.S
        assert sum(hits)/(1 - q**4) == h.F == (h.S + q**2)/(1 + q**2)
        assert h.F - h.S == q**2 * states[k+2].F
        for n in range(1, 5):
            t = states[k+n]
            same = (t.a, t.b, t.q) == (h.a, h.b, h.q)
            assert same == (h.u == h.v, h.u == 0, h.u == -h.v, True)[n-1]
            if same and n < 4:
                assert t.v == -h.v
        reachable = any(h.prefix(n) and t.a == h.a and t.F != h.F
                        for n, t in enumerate(states[k+1:k+5], 1))
        assert reachable == (q > 0 and h.v != 0 and h.u in (h.v, 0, -h.v))
    return D, states


def variation(start, other):
    q = start.q
    if (start.a, start.b, q) != (other.a, other.b, other.q):
        raise ValueError("The two snapshots must have matching rates.")
    delta = abs(start.v - other.v)
    joint = sum(q**n * sum(abs(x-y) for x, y in zip(start.exit(n), other.exit(n)))
                for n in range(4)) / (2*(1 - q**4))
    partner = abs(start.F - other.F)
    assert joint == q*delta/(1 - q**2) <= q/(1 + q)
    assert partner == q*delta/(1 + q**2) <= bound(q)
    return partner, joint


def bound(q):
    """L on [0,1], including its continuous extension at q=1 only for plotting."""
    q = exact(q)
    if not 0 <= q <= 1:
        raise ValueError("The miss probability must be in [0,1].")
    return Q(q*(1 - q), 1 + q*q)


def rounded(x, places):
    """Round a nonnegative fraction to the nearest decimal, ties upward."""
    x = exact(x)
    count(places)
    if x < 0:
        raise ValueError("Use a nonnegative value and precision.")
    scale = 10**places
    k = int(Q(x)*scale + Q(1, 2))
    if not places:
        return str(k)
    return f"{k//scale}.{k%scale:0{places}d}"


def at_peak(f, places):
    """Enclose r = sqrt(2)-1 and certify a rounded value of an affine f(r)."""
    count(places)
    scale = 10**(places + 12)
    lo = isqrt(2 * scale**2)
    assert lo**2 < 2*scale**2 < (lo+1)**2
    a, b = (rounded(f(Q(k, scale) - 1), places) for k in (lo, lo+1))
    if a != b:
        raise ArithmeticError("The enclosure crosses a rounding threshold.")
    return a


def verify_bounds():
    # Coefficient check of 2(1+q²)(r/2-L(q)) = (r+2)(q-r)²
    # in the basis (1,r) with r² = 1-2r. Each list is in ascending powers of q.
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c + b*d, a*d + b*c - 2*b*d
    r = (0, 1)
    lhs = [r, (-2, 0), (2, 1)]
    rhs = [mul((2, 1), term) for term in (mul(r, r), (0, -2), (1, 0))]
    assert lhs == rhs
    # Additional evaluations at equal and unequal rates, including q=0.
    for q in (Q(0), Q(1, 7), Q(1, 3), Q(1, 2), Q(999, 1000)):
        c = (1-q)/2
        low, high = Law(c, c, q, -c), Law(c, c, q, c)
        assert high.F - low.F == bound(q)
        assert low.radius_squared == (bound(q)/2)**2
        assert variation(low, high) == (bound(q), q/(1+q))
        if q:
            t_squared = (1-q)/(2*q)
            D = 1 + 2*t_squared
            assert 1/D == q and t_squared/D == c
        for a in (Q(0), c, 2*c):
            h = Law(a, 2*c-a, q, Q(0))
            assert h.compatible(h.S)
            assert h.F == (h.S + q*q)/(1 + q*q)
            assert 4*h.a*h.b + (h.a-h.b)**2 == (1-q)**2
            assert 4*h.radius_squared <= bound(q)**2


def unequal_limits(h):
    """Certify the unequal example's two S endpoints and the outward excess."""
    center = h.a + h.q*h.c
    width_squared = h.q**2 * h.a * h.b
    alternative = h.a + h.q*(2*h.c)
    assert center == Q(38, 49) and width_squared == Q(5, 49**2)
    assert alternative - center == Q(3, 49)
    scale = 10**24
    k = isqrt(5*scale**2)
    lo, hi = Q(k, scale*49), Q(k+1, scale*49)
    assert lo**2 < width_squared < hi**2
    for sign in (-1, 1):
        assert h.compatible(center + sign*lo)
        assert not h.compatible(center + sign*hi)
    values = {}
    for name, f in (("minimum", lambda x: center-x), ("maximum", lambda x: center+x),
                    ("excess", lambda x: alternative-center-x)):
        values[name] = rounded(f(lo), 12)
        assert values[name] == rounded(f(hi), 12)
    return values


def results():
    verify_bounds()
    D, same = run(I)
    E, unequal = run(Z(1, -2))
    h, j = same[0], same[2]
    k, m = unequal[:2]
    partner, joint = variation(h, j)
    assert h.v == -j.v and h.v**2 == h.a*h.b
    assert h.F < j.F and partner == bound(h.q)
    assert k.u == k.v and k.v == -m.v and k.a == m.a and k.b == m.b
    variation(k, m)
    alternative = Law(k.a, k.b, k.q, k.c)
    assert alternative.compatible(k.S) and not alternative.compatible(alternative.S)
    assert ((alternative.S - k.a)/k.q - k.c)**2 > k.a*k.b
    limits = unequal_limits(k)
    midpoint = k.a + k.q*k.c
    width_squared = k.q**2 * k.a * k.b
    assert alternative.v**2 - k.a*k.b == Q(4, 49)
    prefix, exactly = h.prefix(2), sum(h.marked(2))
    assert prefix == 4*(h.q/2)**2
    assert exactly == prefix - h.prefix(3)
    assert (h.F - h.S)/prefix == j.F
    assert h.marked(2)[0]/exactly == j.conditional_B(0)
    # Reduce the four residue masses to a common unit from the geometric
    # denominator. It is a probability scale, independent of sample size.
    denominator = (1 - h.q**4).numerator
    masses = [(1 - h.q) * h.q**n / (1 - h.q**4) for n in range(4)]
    assert sum(masses) == 1
    units = [p*denominator for p in masses]
    assert all(x.denominator == 1 for x in units)
    counts = [[x * law.conditional_B(n) for n, x in enumerate(units)] for law in (h, j)]
    assert all(x.denominator == 1 for col in counts for x in col)
    assert (sum(counts[0]), sum(counts[1])) == (denominator*h.F, denominator*j.F)
    return {
        "D": D, "E": E, "h": h, "one": same[1], "j": j, "k": k, "m": m,
        "alt": alternative, "partner": partner, "joint": joint,
        "N_ge_2": prefix, "N_eq_2": exactly, "B_given_N_eq_2": h.conditional_B(2),
        "one_orientation": (h.q/2)**2, "tail_B": h.F - h.S,
        "ratio": 1/h.q**2, "radius": (j.F - h.F)/2,
        "v_squared_excess": alternative.v**2 - k.a*k.b,
        "S_midpoint": midpoint, "S_half_width_squared": width_squared,
        "S_limits_rounded": limits,
        "alternative_minus_midpoint": alternative.S - midpoint,
        "denominator": denominator, "residue_masses": masses, "units": units,
        "B_units": counts, "B_totals": list(map(sum, counts)),
        "initial_given_N": [h.conditional_B(n) for n in range(4)],
        "later_given_N": [j.conditional_B(n) for n in range(4)],
    }


if __name__ == "__main__":
    data = results()
    print("[Calculated] Initial and conditional forecasts:", data["h"].F, data["j"].F)
    print("[Calculated] P(N>=2):", data["N_ge_2"], "P(N=2):", data["N_eq_2"])
