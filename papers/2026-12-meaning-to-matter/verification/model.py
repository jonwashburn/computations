"""Finite calculations for the paper. Python standard library only."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt, comb
import json

CAL = "[Calculated]"
BOUND = "[Model input / derived bound]"
ASSUMED = "[Assumed]"
EST = "[Estimated]"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def number(x):
    require(type(x) in (int, F) and abs(x) <= 10**8, "rational input out of range")
    return F(x)


def square_root(x):
    require(x >= 0, "negative radicand")
    q = F(isqrt(x.numerator), isqrt(x.denominator))
    require(q*q == x, "this exact example requires a rational square root")
    return q


# Complex rationals are pairs. The imaginary part of G01 uses conjugate(h0)*h1.
def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def norm(a):
    return a[0]**2+a[1]**2


def area(a, b):
    return norm(sub(mul(a[0], b[1]), mul(a[1], b[0])))


def total(rows):
    a = sum(norm(x) for x, y in rows)
    b = sum(norm(y) for x, y in rows)
    z = [mul((x[0], -x[1]), y) for x, y in rows]
    c, d = (sum(s) for s in zip(*z))
    m2 = a*b-c*c-d*d
    require(m2 == sum(area(x, y) for x, y in combinations(rows, 2)), "area sum")
    return a, b, c, d, m2


def real_rows(pairs):
    return [((F(x), F(0)), (F(y), F(0))) for x, y in pairs]


def inverse(odds):
    require(len(odds) == 4, "four probes required")
    b, a, u, v = map(number, odds)
    require(min(a, b, u, v) > 0, "nonpositive odds")
    c, d = (a+b-u)/2, (a+b-v)/2
    determinant = a*b-c*c-d*d
    require(determinant > 0, "inconsistent probe vector")
    return tuple(x/determinant for x in (a, b, c, d, F(1)))


def tomography(rows):
    g = total(rows)
    require(g[-1] > 0, "positive mass required for odds")
    probes = real_rows([(1, 0), (0, 1), (1, 1)]) + [((F(1), F(0)), (F(0), F(1)))]
    hits = [sum(area(p, h) for h in rows) for p in probes]
    probabilities = [x/(x+g[-1]) for x in hits]
    odds = [p/(1-p) for p in probabilities]
    require(inverse(odds) == g, "four-probe inverse failed")
    return dict(G_and_m2=g, hits=probabilities, odds=odds)


def conditioning():
    """Perturb the first odds value of diagonal webs with a small inverse determinant."""
    cases = []
    step = F(1, 10000)
    for level in (1, 100, 1024):
        data = tomography(real_rows([(square_root(F(level)), 0), (0, 1)]))
        # G = diag(level,1). Its determinant is level.
        odds = [F(1, level), F(1), 1+F(1, level), 1+F(1, level)]
        require(odds == data["odds"], "diagonal odds")
        baseline = inverse(odds)
        shifted = odds.copy()
        shifted[0] += step
        changed = inverse(shifted)
        require(baseline == (level, 1, 0, 0, level), "diagonal web")
        cases.append([level, step, changed[0], abs(changed[0]/level-1)])
    require(cases[-1][-1] > 500*cases[0][-1], "inverse sensitivity")
    return cases


def repair(pairs):
    require(0 < len(pairs) <= 64, "family size")
    lr = [(number(l), number(r)) for l, r in pairs]
    require(all(min(p) > 0 for p in lr), "nonpositive comparison")
    A, B, W = (sum(col) for col in zip(*[(l*l, r*r, l*r) for l, r in lr]))
    rows = [((l+r)/2, (l-r)/2) for l, r in lr]
    act = square_root(A/B)
    error = sum((l-act*r)**2 for l, r in lr)/(2*act)
    x, y, _, _, m2 = total(real_rows(rows))
    paircost = sum((l*v-u*r)**2/2 for (l, r), (u, v) in product(lr, repeat=2))
    require(error == square_root(A*B)-W, "common error")
    require(4*m2 == A*B-W*W == error*(2*W+error) == paircost, "mass identity")
    return dict(inputs=lr, signals=rows, A=A, B=B, W=W, D=error, s=act,
                energy=(x+y)/2, m2=m2, m=square_root(m2))


def price():
    p, q = (F(8, 17)*a*a/2 for a in (2, F(1, 2)))
    require(p+q == 1 and p > q, "writing weights")
    values = []
    for k in (1, 3, 5, 9, 17, 33):
        a = sum(comb(k, i)*p**i*q**(k-i) for i in range(k//2+1, k+1))
        values.append([k, p*a+q*(1-a)])
    require(values[0][1] == F(257, 289) and all(v < p for _, v in values), "priced control")
    return dict(one=p*p+q*q, limit=p, erase=2*p*q, majority=values)


def rotor():
    # A rational point with t=4/9 and sqrt(1-2t^2)=7/9.
    t = F(4, 9)
    quiet = real_rows([(square_root(1-2*t*t), 0), (t, 1), (-t, 1)])
    original = real_rows([(1, 0), (0, 1), (0, 1)])
    require(total(quiet) == total(original), "silent twin total")
    shares = [area(i, j) for i, j in combinations(quiet, 2)]
    require(all(0 < s < 1 for s in shares), "silent twin threshold")
    a, b = F(1), F(0)
    states = []
    for n in range(1, 13):
        u = a*a
        a, b = (3*a-4*b)/5, (4*a+3*b)/5
        require(a*a+b*b == 1 and a*b != 0, "rotor")
        require(F(2, 5) <= u+a*a <= F(8, 5), "two-step return")
        states.append([n, F(1, 2), a*a/2, b*b/2, F(1, 2)**n, F(9, 10)**n])
    return dict(silent_areas=shares, turns=states)


def rotate(p, op):
    x, y, z = p
    c, s = F(-7, 25), F(24, 25)
    if op == "A":
        return x, c*y-s*z, s*y+c*z
    if op == "I":
        return p
    require(op in ("+", "-"), "turn")
    if op == "-":
        s = -s
    return c*x-s*y, s*x+c*y, z


def alphabet(p):
    v = F(1, 2)+p[2]
    return {"A0": F(1, 6), "A1": F(1, 6), "+": F(1, 6), "-": F(1, 6),
            "02": v/6, "20": v/6, "12": (1-v)/6, "21": (1-v)/6}


def word(p, string):
    w = F(1)
    for letter in string:
        w *= alphabet(p)[letter]
        p = rotate(p, letter[0] if letter[0] in "+-A" else "I")
    return w, p


def hidden_mean(p):
    # One missed encounter. The three-event probability is affine in p.
    points = [rotate(p, k) for k in ("I", "I", "A", "A", "+", "-")]
    return tuple(sum(c)/6 for c in zip(*points))


def direct_rows():
    """Compare all active histories through depth four with the raw two-column web."""
    t = F(1, 2)
    fixed = ((F(0), t), (t, F(0)))
    initial = real_rows([(1, 0), (0, 1)]) + [fixed]
    g = total(initial)
    def minor(row):
        return sub(mul(row[0], fixed[1]), mul(row[1], fixed[0]))
    def visit(a, b, p, path):
        require(total([a, b, fixed]) == g, "row total")
        u, v = minor(a), minor(b)
        x, y = mul(u, (v[0], -v[1]))
        require((2*x, 2*y, norm(u)-norm(v)) == p, "raw phase coordinates")
        rates = alphabet(p)
        require(rates["02"] == area(a, fixed)/(2*g[-1]) and
                rates["12"] == area(b, fixed)/(2*g[-1]) and
                rates["A0"] == area(a, b)/(4*g[-1]), "raw contact law")
        if len(path) == 4:
            return 1
        count = 1
        for op in ("A", "+", "-"):
            c, s = F(3, 5), F(4, 5)
            if op == "A":
                def mix(row, other):
                    return tuple(sub(mul((c, 0), x), mul((0, -s), y))
                                 for x, y in zip(row, other))
                left, right = mix(a, b), mix(b, a)
            else:
                if op == "-":
                    s = -s
                left = tuple(mul((c, s), x) for x in a)
                right = tuple(mul((c, -s), x) for x in b)
            count += visit(left, right, rotate(p, op), path+op)
        return count
    return visit(*initial[:2], (F(0), t, F(0)), "")


def chirality():
    p0 = (F(0), F(1, 2), F(0))
    (a, left), (b, right) = [word(p0, [k, "A0"]) for k in "+-"]
    require(a == b == F(1, 36), "formation")
    letters = list(alphabet(p0))
    for n in (1, 2, 3):
        sums = [F(0), F(0)]
        for seq in product(letters, repeat=n):
            u, v = word(left, seq)[0], word(right, seq)[0]
            require(n == 3 or u == v, "early distinction")
            mirrored = tuple({"+": "-", "-": "+"}.get(k, k) for k in seq)
            require(u == word(right, mirrored)[0], "reflection")
            sums[0] += u
            sums[1] += v
        require(sums == [1, 1], "word mass")
    p, q = left, right
    decay = []
    for n in range(25):
        u, v = [word(z, ["+", "A0", "02"])[0] for z in (p, q)]
        decay.append([n, u, v, v-u])
        p, q = hidden_mean(p), hidden_mean(q)
    require(decay[0][-1] == F(64, 15625), "paid distinction")
    rate = F(43, 75)
    require(all(z == decay[0][-1]*rate**k for k, _, _, z in decay), "window ratios")
    n, u, v, gap = decay[-1]
    size = (u*(1-u)+v*(1-v))/(gap*gap)
    # The reader says minus for the named three letters, plus otherwise.
    reader, pilot = [], []
    trials = 200000
    for k, first, second, delta in decay:
        accuracy = ((1-first)+second)/2
        require(accuracy == (1+delta)/2, "window reader")
        reader.append([k, 1-first, second, accuracy])
        if k in (0, 2):
            variance = (first*(1-first)+second*(1-second))/trials
            pilot.append([k, delta, trials, variance, delta/10])
    return dict(plus=left, minus=right, each=a, signed=a/4, combined=a+b, window=decay,
                reader=reader, pilot=dict(provenance=EST, rows=pilot),
                row_histories=direct_rows(), ratio=rate,
                sampling=dict(provenance=EST, delay=n, gap=gap, variance_ratio=size))


def reference(rows):
    a, b = rows
    g = total(real_rows([a, b, a]))
    ordered = area(*real_rows(rows))/(2*g[-1])
    plus = [x+y for x, y in zip(a, b)]
    minus = [y-x for x, y in zip(a, b)]
    # The first output rows have a common omitted denominator sqrt(2).
    require(area(*real_rows([plus, a]))/2 == area(*real_rows([minus, a]))/2 == 8,
            "first contact")
    paths = []
    for sign in (1, -1):
        x = [(p+sign*q)/2 for p, q in zip(plus, minus)]
        y = [(q-sign*p)/2 for p, q in zip(plus, minus)]
        require(total(real_rows([x, y, a])) == g, "whole after two turns")
        if sign == -1:
            require([x, y] == [list(a), list(b)], "restoration")
        local = area(*real_rows([x, a]))
        paths.append(dict(weight=(ordered/2)**2, pair=[x, a],
                          m=square_root(local), contact=local/g[-1]))
    return dict(m2=g[-1], paths=paths, undo=ordered**2)


def writing_control():
    """Two explicit determinant-one tables. The common scale cancels from successors."""
    o, e, i = (0, 0), (1, 0), (0, 1)
    def conj(x):
        return x[0], -x[1]
    def add(a,b):
        return a[0]+b[0], a[1]+b[1]
    def adjoint(m):
        return tuple(tuple(conj(x) for x in row) for row in zip(*m))
    def apply(m,x):
        return tuple(add(mul(a,x[0]), mul(b,x[1])) for a,b in m)
    def instrument(m):
        (a,b),(c,d) = m
        require(sub(mul(a,d),mul(b,c)) == e, "unit determinant")
        t = sum(norm(u) for row in m for u in row)
        partner = ((conj(d),sub(o,conj(c))),(sub(o,conj(b)),conj(a)))
        for x in ((e,o),(o,e)):
            for pair in ((m,partner),(adjoint(m),adjoint(partner))):
                sides = [apply(adjoint(a),apply(a,x)) for a in pair]
                require(tuple(map(add,*sides)) == tuple(mul((t,0),v) for v in x),
                        "two writing normalizations")
        def step(x):
            out = [apply(a,x) for a in (m,partner)]
            weights = [F(sum(map(norm,u)), t*sum(map(norm,x))) for u in out]
            require(sum(weights) == 1 and min(weights) > 0, "writing signs")
            return list(zip(weights,out))
        return step
    shear = instrument(((e,i),(o,e)))
    rates = [w for w,_ in shear((e,i))]
    require(rates == [F(1,6),F(5,6)], "imaginary shear")
    diag = instrument((((2,0),o),(o,(F(1,2),0))))
    agreement = sum(w*diag(u)[b][0] for b,(w,u) in enumerate(diag((e,e))))
    require(agreement == price()["one"], "diagonal sign agreement")
    return dict(shear=rates, agreement=agreement)


def graph_control():
    """Calculate the boundary and each edge directly in a noncentral frame."""
    def add(x,y):
        return tuple(a+b for a,b in zip(x,y))
    def scale(k,x):
        return tuple(k*a for a in x)
    def diff(x,y):
        return add(x,scale(-1,y))
    def dot(x,y):
        return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
    def flow(row):
        a,b,c,d,_ = total(real_rows([row]))
        return ((a+b)/2,c,d,(a-b)/2)
    p,q = flow((2,-1)),flow((2,1))
    P,K = add(p,q),diff(p,q)
    r,s = 2,5
    origin = scale(r+s,P)
    points = [scale(-r,K),scale(r,K),add(origin,scale(s,K)),diff(origin,scale(s,K))]
    edges = [(0,2,p),(1,3,q),(2,3,K)]
    traffic = [scale(0,P) for _ in points]
    terms = []
    for a,b,f in edges:
        traffic[a] = diff(traffic[a],f)
        traffic[b] = add(traffic[b],f)
        terms.append(dot(f,diff(points[b],points[a])))
    require(traffic == [scale(-1,p),scale(-1,q),q,p], "boundary deliveries")
    offsets = [x if j < 2 else diff(x,origin) for j,x in enumerate(points)]
    remainder = sum(map(dot,traffic,offsets))
    leading = (r+s)*dot(P,P)
    require(terms == [0,0,160] and sum(terms) == leading+remainder, "boundary graph")
    return dict(r=r,s=s, contributions=terms, leading=leading, remainder=remainder)


def pi():
    # Machin's arctangent identity. The next term bounds each remainder.
    def atan(n):
        x = D(1)/n
        power, value = x, D(0)
        for j in range(100):
            value += power/(2*j+1)
            power *= -x*x
        return value
    return 16*atan(5)-4*atan(239)


def cosine(x):
    require(x.is_finite() and abs(x) <= 1000, "angle outside evaluation range")
    x = x.remainder_near(2*pi())
    term = value = D(1)
    for n in range(1, 70):
        term *= -x*x/((2*n-1)*(2*n))
        value += term
    return value


def mask_control():
    # The omitted sqrt(2) denominator of the first mixer cancels in the second ratio.
    out = []
    for phase in [(1,0), (0,1), (-1,0), (0,-1)]:
        start = (phase, (0,-1), (0,0))
        def mask(z, pair):
            return tuple((F(x,2), F(y,2)) if i in pair else (0,0)
                         for i,(x,y) in enumerate(z))
        def weight(z):
            return sum(norm(x) for x in z)
        first = mask(start, (0,1))
        after = tuple(sub(x, mul((0,-1), first[j])) for x,j in zip(first,(1,0,2)))
        require(weight(after) == 2*weight(first), "mixer norm")
        initial = weight(first)/weight(start)
        rate = weight(mask(after, (0,2)))/weight(after)
        require(initial == F(1,4) and rate == F(1+phase[0],8), "coherent masks")
        out.append([phase, initial, rate, initial*rate])
    return out


def standing(m2):
    m2 = number(m2)
    require(m2 > 0, "positive mass squared")
    with localcontext() as ctx:
        ctx.prec = 80
        t = D(m2.numerator)/D(m2.denominator)
        m = t.sqrt()
        a = pi()/(2*t)
        def response(s):
            return (1+cosine(2*s*t))/8
        def fmt(x):
            return format(abs(x) if abs(x) < D("1e-60") else x, ".36f")
        fixed, elapsed = [], D(0)
        r = D(0)
        for _ in range(6):
            s = a
            require(abs(response(s)) < D("1e-60") and (r+s)*m > 0, "first return")
            elapsed += (r+s)*m
            fixed.append(int(s/a))
            r = s
        require(abs(elapsed-11*a*m) < D("1e-60"), "six first-zero flights")
        escaping = []
        r = D(0)
        for n in range(1, 7):
            s = a+2*r
            require(abs(response(s)) < D("1e-60"), "dark return")
            require(abs((r+s)*t+(s-r)*t-2*s*t) < D("1e-60"), "boundary balance")
            index = int((s/a).to_integral_value())
            require(index == 2**n-1 and abs(s/a-index) < D("1e-60"), "turn sequence")
            escaping.append([index, fmt(s), fmt(s*m), fmt(2*s*t)])
            r = s
        wave = []
        for i in range(129):
            s = a*i/16
            value = response(s)
            require(abs(value-cosine(s*t)**2/4) < D("1e-60"), "phase contrast")
            wave.append([str(F(i, 16)), fmt(value), fmt(value/4)])
        controls = mask_control()
        for k, (_, _, rate, _) in enumerate(controls):
            require(abs(response(k*a/2)-D(rate.numerator)/D(rate.denominator)) < D("1e-60"),
                    "phase grid against masks")
        return dict(m2=m2, a=fmt(a), radius=fmt(a*m), diameter=fmt(2*a*m), masks=controls,
                    return_time=fmt(2*a*m), fixed=fixed, elapsed=fmt(elapsed), escaping=escaping, wave=wave)


def dataset():
    same, mixed = [repair([(1, 3), p]) for p in [(1, 3), (3, 1)]]
    web = real_rows([(1, 0), (0, 1)]) + [((F(0), F(1, 2)), (F(1, 2), F(0)))]
    examples = []
    for l, r in mixed["inputs"]:
        q = l/r
        source = real_rows([((l+r)/2, (l-r)/2)])[0]
        minus, plus = real_rows([(1, -1), (1, 1)])
        ratio = area(source, minus)/area(source, plus)
        ref = real_rows([(1, 0), (0, 1), (q, 0)])
        miss = area(*ref[:2])/total(ref)[-1]
        require(square_root(ratio) == square_root(1/miss-1) == q, "reference recovery")
        examples.append([q, ratio, miss])
    parallel = total(real_rows([(row[0], 0) for row in examples]))[-1]
    require(parallel == same["m2"] == 0, "parallel signals")
    return {
        "provenance": CAL,
        "scope": {BOUND: "Definitions and bounds in the accompanying article",
                  ASSUMED: "Calibration and return policies are supplied",
                  EST: "Illustrative independent trials per formation for one standard deviation"},
        "rotor": rotor(), "price": price(), "chiral": chirality(),
        "repair": [same, mixed], "trusted": examples, "trusted_m2": parallel,
        "conditioning": conditioning(), "writing": writing_control(), "graph": graph_control(),
        "probes": [tomography(real_rows(mixed["signals"])), tomography(web)],
        "reference": reference(mixed["signals"]), "standing": standing(mixed["m2"])}


def serialize(data):
    return json.dumps(data, indent=2, sort_keys=True, default=str)+"\n"


if __name__ == "__main__":
    print(serialize(dataset()), end="")
