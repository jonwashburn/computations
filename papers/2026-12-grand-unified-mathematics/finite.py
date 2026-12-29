"""Actions, orbit sizes and field selections in Sections 1 to 5."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


def action_table():
    """One bit for each square root. Characters give the three quotient actions."""
    def frobenius(p):
        squares = {i*i % p for i in range(p)}
        return tuple(int(a not in squares) for a in (2, 3))

    def acts(g):
        x, y = g
        regular = tuple(i ^ (2*x+y) for i in range(4)) + (4, 5)
        signs = (x, y, x ^ y)
        quotients = tuple(i ^ signs[i // 2] for i in range(6))
        return regular, quotients

    s, t = frobenius(5), frobenius(7)
    require((s, t) == ((1, 1), (0, 1)), "Frobenius signs")
    rows = []
    for side, name in enumerate("XY"):
        fixed = {}
        for g in product(range(2), repeat=2):
            perm = acts(g)[side]
            require(all(perm[perm[i]] == i for i in range(6)), "order at most two")
            fixed[g] = {i for i, j in enumerate(perm) if i == j}
            require(len(fixed[g]) == (2 if any(g) else 6), "cycle type")
        trace = Q(sum(map(len, fixed.values())), len(fixed))
        require(trace == 3 and 2**int(trace) == 8, "orbit count and invariant subsets")
        both = fixed[s] & fixed[t]
        require(both == set.intersection(*fixed.values()), "common invariant basis")
        rows.append((name, 6, len(fixed[s]), len(fixed[t]), len(both)))
    return rows


def threshold(p, k):
    """Compare the product with signed orbit sizes, proper marks and tuple moments."""
    d = k + 1
    # G[j][i] counts codimension-i subspaces of a j-dimensional space.
    G = [[1]]
    for j in range(1, d+1):
        prev = G[-1]
        G.append([1] + [prev[i-1] + p**i * prev[i] for i in range(1, j)] + [1])
    mu, b = [1], [p]
    for i in range(d):
        b.append(-mu[i])
        mu.append(-p**i * mu[i])
    signed = [p**i * b[i] for i in range(d+1)]
    for j, counts in enumerate(G):
        mark = sum(a*c for a, c in zip(signed, counts))
        require(mark == (p if j == 0 else 0), "proper or global mark")
    points = [a*c for a, c in zip(signed, G[d])]
    size = p * prod(1+p**i for i in range(1, d))
    for sign in (-1, 1):
        require(sum(max(0, sign*a) for a in points) == size, "orbit mass")
    for t in [-1] + [p**i for i in range(d)]:
        value = sum(a * t**(d-i) for i, a in enumerate(points))
        require(value == p*prod(t-p**i for i in range(d)), "tuple polynomial")
    return size


def square_table():
    def compose(f, g):
        return tuple(f[i] for i in g)

    identity = tuple(range(6))
    r = tuple((i+1) % 4 for i in range(4)) + (5, 4)
    counts, joint = [], []
    for a in (0, 1):
        s = tuple((a-i) % 4 for i in range(4)) + tuple(4+(i+1-a) % 2 for i in range(2))
        r2 = compose(r, r)
        require(compose(r2, r2) == compose(s, s) == identity, "square relations")
        require(compose(s, compose(r, s)) == compose(r2, r), "reflection")
        rotations = [identity, r, r2, compose(r2, r)]
        elements = rotations + [compose(s, h) for h in rotations]
        require(len({h[:4] for h in elements}) == 8, "faithful square")
        fixed = [{i for i in identity if i == h[i]} for h in elements]
        counts.append(list(map(len, fixed)))
        joint.append(len(fixed[2] & fixed[4]))
    require(counts[0] == counts[1] == [6, 0, 2, 0, 2, 2, 2, 2], "square marks")
    require(joint == [0, 2], "joint square marks")
    return [("r", r"x\mapsto x+1", r"y\mapsto y+1"),
            ("s", r"x\mapsto a-x", r"y\mapsto y+1-a .")], joint


def field_table():
    names = ("K_1", "K_2", "K_3", "K", "L")

    def candidates(n):
        for a, b, c in product(range(n//2+1), repeat=3):
            for r in range(n//4+1):
                t = n - 2*(a+b+c) - 4*r
                if t >= 0:
                    yield t+2*a, t+2*b, t+2*c, t, n

    def minimum(n):
        rows = list(candidates(n))
        for k in range(6):
            for subset in combinations(range(5), k):
                projected = {tuple(row[i] for i in subset) for row in rows}
                if len(projected) == len(rows):
                    return k, ",".join(names[i] for i in subset) or "Empty"
        raise ValueError("field responses fail to distinguish all candidates")

    opt = [minimum(n) for n in range(7)]
    rows = []
    for n in (0, 2, 4):
        require(opt[n] == opt[n+1], "field table dimension pair")
        rows.append((f"{n},{n+1}", *opt[n]))
    # For n >= 6 the same four witnesses persist by adjoining K factors.
    labels = list(candidates(6))
    for i in range(4):
        require(any([j for j in range(5) if a[j] != b[j]] == [i]
                    for a, b in combinations(labels, 2)), "necessary field")
    return rows + [(r"n\ge 6", *opt[6])]


def image_table():
    predicates = [("Singletons", lambda n: n == 1),
                  ("Sets of size at most one", lambda n: n <= 1),
                  ("All small sets", lambda n: True)]
    return [(name, *("Yes" if allows(n) else "No" for n in (0, 2)))
            for name, allows in predicates]
