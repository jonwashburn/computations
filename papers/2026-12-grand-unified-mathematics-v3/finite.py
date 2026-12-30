"""Actions, orbit sizes, field selections and supplementary messages."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


def joint_examples():
    """Count actual words and restrict the algebra trace to the three sign lines."""
    def signs(g):
        x, y = divmod(g, 2)
        return x, y, x ^ y

    def permutation(g, side):
        if side == 0:
            return tuple(i ^ g for i in range(4)) + (4, 5)
        return tuple(i ^ signs(g)[i // 2] for i in range(6))

    def profile(side, r, aux=None):
        # Each stabilizer identifies one orbit type because the group is abelian.
        permutations = [permutation(g, side) for g in range(4)]
        counts = Counter()
        for word in product(range(6), repeat=r):
            for bit in range(1 if aux is None else 2):
                stabilizer = tuple(g for g, perm in enumerate(permutations)
                                   if all(perm[i] == i for i in word) and
                                   (aux is None or (bit ^ signs(g)[aux]) == bit))
                counts[stabilizer] += 1
        require(all((count * len(H)) % 4 == 0 for H, count in counts.items()), "partial orbit")
        return counts

    losses = []
    for r in range(1, 5):
        left, right = (profile(side, r) for side in (0, 1))
        matched = sum((left & right).values())
        losses.append(6**r - matched)
        require(Q(losses[-1], 6**r) == Q(3, 3**r), "partial matching loss")
    for aux in range(3):
        require(profile(0, 1, aux) == profile(1, 1, aux), "two-point auxiliary")

    def sign_vector(side, j):
        if side == 0:
            return tuple((-1)**signs(g)[j] for g in range(4)) + (0, 0)
        return tuple((-1)**(i % 2) if i//2 == j else 0 for i in range(6))

    triples = []
    for side in (0, 1):
        vectors = [sign_vector(side, j) for j in range(3)]
        for g in range(4):
            for j, vector in enumerate(vectors):
                perm = permutation(g, side)
                require(all(vector[perm[i]] == (-1)**signs(g)[j]*vector[i]
                            for i in range(6)), "wrong character line")
        triples.append(sum(prod(values) for values in zip(*vectors)))
    require(triples == [4, 0], "triple trace")
    require((17 - 2**2) % 13 == (13 - 8**2) % 17 == 0, "ramified prime squares")
    frob = [tuple(int(d % p not in {i*i % p for i in range(p)}) for d in (13, 17))
            for p in (3, 5)]
    require(frob == [(0, 1), (1, 1)], "second biquadratic Frobenius pair")
    return losses, triples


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


def klein_fibres():
    """Group all Klein four-group actions through size 30 by their individual marks."""
    # XOR is the group law. Translate the cosets of each of the five subgroups.
    group = range(4)
    subgroups = [group, (0, 1), (0, 2), (0, 3), (0,)]
    columns = []
    for H in subgroups:
        orbit = {frozenset(g ^ h for h in H) for g in group}
        fixes = [{C for C in orbit if frozenset(g ^ x for x in C) == C} for g in group]
        columns.append((*map(len, fixes), len(set.intersection(*fixes))))
    sizes, *marks, global_mark = zip(*columns)
    require(sizes == (1, 2, 2, 2, 4), "Klein orbit sizes")

    # Independent count of isomorphism classes, by inserting one orbit type at a time.
    limit = 30
    classes = [1] + [0]*limit
    for size in sizes:
        for n in range(size, limit+1):
            classes[n] += classes[n-size]

    def counts(vector):
        return tuple(sum(a*b for a, b in zip(row, vector)) for row in (*marks, global_mark))

    B = threshold(2, 1)
    result = []
    for n in range(limit+1):
        fibres = defaultdict(list)
        for r in range(n//4+1):
            available = (n-4*r)//2
            for i in range(available+1):
                for j in range(available-i+1):
                    for k in range(available-i-j+1):
                        t = n-4*r-2*(i+j+k)
                        vector = (t, i, j, k, r)
                        x, y, z, fixed = counts(vector)
                        require(fixed == t, "global mark")
                        fibres[x, y, z].append((fixed, vector))

        histogram = Counter(map(len, fibres.values()))
        q, b = divmod(n, B)
        M = max(histogram)
        require(sum(histogram.values()) == len(fibres), "histogram of distinct tables")
        require(sum(size*freq for size, freq in histogram.items()) == classes[n],
                "orbit multiplicities")
        require(len(fibres) == classes[n] - (classes[n-B] if n >= B else 0),
                "number of distinct tables")
        require(M == 1+q, "largest fibre")
        for (x, y, z), entries in fibres.items():
            # Take character inner products, without using the stored orbit counts.
            m = tuple(Q(n + 2*h - x - y - z, 4) for h in (x, y, z))
            require(all(a.denominator == 1 for a in m), "nonintegral multiplicity")
            predicted = {(n - 2*sum(m) + 2*u, *(a-u for a in m), u)
                         for u in range(int(min(m)) + 1) if 2*sum(m) <= n + 2*u}
            require(predicted == {v for _, v in entries}, "character rank inversion")
            decoded = {(fixed//2) % M: vector for fixed, vector in entries}
            require(len(decoded) == len(entries), "message collision")
        # Even an arbitrary choice of fewer labels fails on this one table.
        witness = {(b+2*j, q-j, q-j, q-j, j) for j in range(q+1)}
        observed = {v for _, v in fibres.get((b+2*q,)*3, ())}
        require(observed == witness and len(witness) == M, "largest-fibre witness")
        result.append((n, classes[n], len(fibres), M, dict(sorted(histogram.items()))))
    return result


def image_table():
    predicates = [("Singletons", lambda n: n == 1),
                  ("Sets of size at most one", lambda n: n <= 1),
                  ("All small sets", lambda n: True)]
    return [(name, *("Yes" if allows(n) else "No" for n in (0, 2)))
            for name, allows in predicates]
