"""Finite calculations for What the Second Step Reveals. Only the standard library.

A direction is an outgoing state. To measure a position we sum probabilities
over those states. To combine paths within the same state we sum amplitudes.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from dataclasses import dataclass
from math import sqrt, isfinite, pi, cos, sin
import cmath
import json

if not __debug__:
    raise SystemExit("Use ordinary Python with assertions enabled.")


@dataclass(frozen=True)
class G:
    """Two rational coordinates of a complex number. No rounding."""
    r: F = F(0)
    i: F = F(0)

    def __post_init__(self):
        if not all(type(v) in (int, F) for v in (self.r, self.i)):
            raise TypeError("Exact amplitudes require integers or fractions")

    def __add__(self, a):
        if not isinstance(a, G):
            a = G(a)
        return G(self.r+a.r, self.i+a.i)

    __radd__ = __add__

    def __mul__(self, a):
        if not isinstance(a, G):
            a = G(a)
        return G(self.r*a.r-self.i*a.i, self.r*a.i+self.i*a.r)

    __rmul__ = __mul__

    def __neg__(self):
        return G(-self.r, -self.i)

    def __sub__(self, a):
        return self + (-a)

    def __rsub__(self, a):
        return a + (-self)

    def bar(self):
        return G(self.r, -self.i)

    def sq(self):
        return self.r*self.r + self.i*self.i

    def pair(self):
        return [str(self.r), str(self.i)]


I = G(0, 1)
Z = G()
RULES = {"A": G(-1), "B": I}
LIGHT_RULES = dict(**RULES, conjugate=-I)
DIR = [(1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1), (0,0,-1)]
ORIGIN = (0,0,0)
# The common divisor sqrt(6) of each column is left outside rational arithmetic.
B = [(G(1), G(1)), (G(1), G(-1)), (G(1), -I), (G(1), I), (1+I, Z), (Z, 1+I)]
P = [[sum(a*b.bar() for a,b in zip(row,col))*F(1,6) for col in B] for row in B]


def turn(z):
    if not isinstance(z, G) or z.sq() != 1:
        raise ValueError("The phase must have unit modulus")
    return [[(1-z)*a + z*int(d == e) for e,a in enumerate(row)]
            for d,row in enumerate(P)]


def move(x, d):
    return tuple(a+b for a,b in zip(x, DIR[d]))


def launch(spin=0):
    return {(ORIGIN, d): row[spin] for d,row in enumerate(B) if row[spin].sq()}


def next_tick(amplitudes, C):
    out = defaultdict(G)
    for (x,e), v in amplitudes.items():
        for d in range(6):
            out[move(x,d), d] += C[d][e]*v
    return {k:a for k,a in out.items() if a.sq()}


def readings(amplitudes):
    out = defaultdict(F)
    for (x,_), a in amplitudes.items():
        out[x] += F(a.sq(), 6)
    assert sum(out.values()) == 1
    return {x:p for x,p in out.items() if p}


def walk(z, count=4, spin=0):
    if type(count) is not int or not 0 <= count <= 4 or spin not in (0,1):
        raise ValueError("This demonstration covers steps zero through four and both basis spins")
    C = turn(z)
    state = launch(spin)
    frames = [readings(state)]
    for _ in range(count):
        state = next_tick(state, C)
        frames.append(readings(state))
    return frames


def routes(z, spin):
    """Independent path sum. No regrouping until the final direction and site."""
    C = turn(z)
    stop = defaultdict(G)
    loops = []
    for path in product(range(6), repeat=4):
        x = tuple(sum(DIR[d][axis] for d in path) for axis in range(3))
        v = B[path[0]][spin]
        for e,d in zip(path, path[1:]):
            v *= C[d][e]
        stop[x, path[-1]] += v
        if x == ORIGIN and all(a != b ^ 1 for a,b in zip(path, path[1:])):
            a,b,c,d = path
            assert c == a ^ 1 and d == b ^ 1 and a//2 != b//2
            loops.append([list(path), v.pair()])
    assert len(loops) == 24
    for f in range(6):
        a = 1-z
        assert stop[ORIGIN, f] == -a*a*a*B[f][spin]*F(1,27)
    assert readings(stop) == walk(z, spin=spin)[4]
    return loops


def side(z):
    """Three routes to (2,1,0), vertical spin up. Common sqrt(6) omitted."""
    C=turn(z)
    a=(1+2*z)*F(1,3)
    u=(1-z)*(1+I)*F(1,6)
    v=(1-z)*(1-I)*F(1,6)
    assert (C[0][0],C[0][2],C[2][0])==(a,u,v)
    terms={}
    lanes=defaultdict(G)
    for path in product(range(6), repeat=3):
        if tuple(sum(DIR[d][j] for d in path) for j in range(3)) != (2,1,0):
            continue
        d,e,f=path
        val=B[d][0]*C[e][d]*C[f][e]
        terms["".join("xyz"[d//2] for d in path)]=val
        lanes[f]+=val
    assert terms=={"xxy":a*v,"xyx":v*u,"yxx":u*a}
    p=F(sum(w.sq() for w in lanes.values()),6)
    assert p==F((1-z.r)*(10+8*z.r-3*z.i),486)
    return p, {k:t.pair() for k,t in terms.items()}


def mv(A, x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]


def scalar(x, y):
    return sum(a.bar()*b for a,b in zip(x,y))


def pair_apply(C, v):
    return mv(C, v[:6]) + mv(C, v[6:])


def rate(b=F(0), omega=F(1)):
    """Two occupations (0,1). Units kappa=gamma=1, recoil e_x -> e_x-e_z."""
    H = [[Z]*12 for _ in range(12)]
    for d,(x,y,w) in enumerate(DIR):
        H[d][d] = G(x)
        H[d+6][d+6] = G(x-w+omega)
        H[d+6][d] = G(x, b*y)
        H[d][d+6] = H[d+6][d].bar()
    assert all(H[j][k] == H[k][j].bar() for j in range(12) for k in range(12))
    return H


def same_spin(z, s, omega=F(1)):
    """Square of the two-step second coefficient, in units of 1/81."""
    if s not in (-1,1):
        raise ValueError("Select a y spin")
    A = rate(omega=omega)
    y = [a+I*s*b for a,b in B]  # common divisor sqrt(12)
    v = y + [Z]*6
    w = [Z]*6 + y
    u = mv(A, v)
    assert scalar(w,u) == Z
    # U = (I - ih A - h^2 A^2/2 + ...) C. Both outside turns fix the spin.
    square = mv(A,u)
    mixed = mv(A,pair_apply(turn(z),u))
    coefficient = scalar(w, [a+c for a,c in zip(square,mixed)])*F(1,12)
    assert 9*coefficient == 6*(1+z) + (2-I*s)*(1-z)
    assert 81*coefficient.sq() == 82+62*z.r-24*s*z.i
    return 81*coefficient.sq()


def flip(b):
    out = []
    for s in (0,1):
        v = [a[s] for a in B] + [Z]*6
        w = [Z]*6 + [a[1-s] for a in B]
        out.append((scalar(w,mv(rate(b),v))*F(1,6)).sq())
    assert out == [F(1,9)*(1-b)**2, F(1,9)*(1+b)**2]
    return out


def screen(k):
    """n has k equal nonzero components. Expand the weights in 1/sqrt(k).

    The odd part of (1+d.n)(1+e.n) cancels on reversing both directions.
    """
    if type(k) is not int or k not in (1,2,3):
        raise ValueError("Choose an axis, face diagonal or body diagonal")
    a = [sum(d[:k]) for d in DIR]
    ans = sum(F((v-w)**4,36*k*k)*(1+F(v*w,k)) for v,w in product(a,repeat=2))
    assert ans == (6-F(2,k))/9
    return ans


def finite_light(z, s, h):
    """Independent floating point evolution. Analytic exponential of each 2x2 block."""
    if not isfinite(h) or not 0 < h <= 1 or s not in (-1,1):
        raise ValueError("Use a positive finite duration up to one and a y spin")
    def c(a):
        return complex(a.r, a.i)
    C = [[c(q) for q in row] for row in turn(z)]
    a = [c(u+I*s*v)/sqrt(12) for u,v in B]
    state = a + [0j]*6
    for _ in range(2):
        mid = pair_apply(C, state)
        for d,(x,_,w) in enumerate(DIR):
            # [[x, x],[x, x-w+1]] = mean I + D, D^2 = r^2 I.
            mean = x + (1-w)/2
            delta = x-mean
            r = sqrt(x*x+delta*delta)
            co = cos(h*r)
            si = -1j*(sin(h*r)/r if r else h)
            ph = cmath.exp(-1j*h*mean)
            u,v = mid[d],mid[d+6]
            state[d]   = ph*(co*u+si*(delta*u+x*v))
            state[d+6] = ph*(co*v+si*(x*u-delta*v))
        assert abs(sum(abs(b)**2 for b in state)-1) < 1.e-12
    return abs(sum(w.conjugate()*v for w,v in zip(a,state[6:])))**2

def calculate():
    assert all(sum(row[k].bar()*row[t] for row in B) == G(6*int(k==t))
               for k,t in product(range(2), repeat=2))
    bench = {"A": (F(1,27), F(64,729), 20,20), "B": (F(5,27), F(8,729), 58,106),
             "conjugate": (F(5,27), F(8,729), 106,58)}
    output = {}
    for name,z in dict(**RULES, straight=G(1), conjugate=-I, sample=G(F(3,5),F(4,5))).items():
        C = turn(z)
        for d in range(6):
            assert C[d^1][d] == Z
            assert C[d][d].sq() == F(5+4*z.r,9) >= F(1,9)
            for e in range(6):
                assert scalar(C[d],C[e]) == G(int(d==e))
        readings_at = walk(z)
        assert [readings_at[1].get(d,0) for d in DIR] == [F(n,6) for n in [1,1,1,1,2,0]]
        assert all(readings_at[j].get(ORIGIN,0) == 0 for j in [1,2,3])
        tip = readings_at[2].get((0,0,2),F(0))
        home = readings_at[4].get(ORIGIN,F(0))
        lateral, terms = side(z)
        assert lateral==readings_at[3].get((2,1,0),F(0))
        if name in ("B", "conjugate"):
            assert lateral==F(7 if name=="B" else 13,486)
        assert tip == F(5+4*z.r,27) and home == F((1-z).sq()**3,729)
        for j in range(1,5):
            assert readings_at[j][(0,0,j)] == C[4][4].sq()**(j-1)*F(1,3)
        light = [same_spin(z,s) for s in [1,-1]]
        assert light == [same_spin(z,s,F(7,3)) for s in [1,-1]]
        if name in bench:
            assert (tip,home,*light) == bench[name]
        loops = routes(z,0)
        routes(z,1)
        output[name] = {
            "phase":z.pair(),
            "positions":[{",".join(map(str,k)): str(p) for k,p in sorted(m.items())}
                         for m in readings_at],
            "tip":str(tip), "home":str(home), "straight":str(C[4][4].sq()),
            "side":str(lateral), "three_routes":terms,
            "same_spin_factors":list(map(str,light)), "squares":loops,
            "two_step_leak_multiplier":str((1+z).sq())
        }
    assert [screen(j) for j in range(1,4)] == [F(4,9), F(5,9), F(16,27)]
    assert flip(F(0)) == [F(1,9)]*2 and flip(F(1)) == [0,F(4,9)]
    for d in range(3):
        for k,t in product(range(2),repeat=2):
            slope = sum(r[k].bar()*r[t]*v[d] for r,v in zip(B,DIR))*F(1,6)
            square = sum(r[k].bar()*r[t]*v[d]**2 for r,v in zip(B,DIR))*F(1,6)
            sigma = (((Z,G(1)), (G(1),Z)), ((Z,-I), (I,Z)), ((G(1),Z),(Z,G(-1))))
            assert 3*slope == sigma[d][k][t]
            assert 3*square == G(int(k==t))
    # This numerical comparison is supplementary. Exact factors above use rational arithmetic.
    for name,z in LIGHT_RULES.items():
        for s,L in zip([1,-1],bench[name][2:]):
            h = 1/4096
            assert abs(81*finite_light(z,s,h)/h**4-L) < .02
    return {"status":"[Calculated]", "scope":"Model predictions with specified inputs",
            "rules":output, "directions":DIR, "speed":"1/3",
            "rotation":[str(screen(k)) for k in [1,2,3]],
            "flip":{str(b):list(map(str,flip(F(b)))) for b in [0,1]}}


if __name__ == "__main__":
    print(json.dumps(calculate(), sort_keys=True, indent=2))
