"""Exact finite checks. Store a linear map from the input as address -> input column.
None means zero. Each nonzero coefficient has the same factor 1/sqrt(3).
No floating point is needed here, including in the interference experiment.
"""
from fractions import Fraction
from itertools import product

PAIRS = ("AB", "BC", "CA")
T = range(3)
TRIPLES = tuple(product(T, repeat=3))
TWOS = tuple(product(T, repeat=2))
CASES = {
    "zero": ((1, 0), (0, 0), (0, 0)),
    "one": ((0, 0), (1, 0), (0, 0)),
    "two": ((0, 0), (0, 0), (1, 0)),
    "flat": ((1, 0), (1, 0), (1, 0)),
    "phase": ((1, 0), (0, 1), (-1, 0)),
    "unequal": ((3, 4), (-2, 1), (0, -1)),
    "near": ((1025, 0), (1024, 0), (1024, 0)),
    "small": ((1, 0), (0, 1), (0, 0)),
}
# The mixed readout compares |00> with |11> on AB, |12> on BC and |11> on CA.
OTHER = {"AB": 4, "BC": 5, "CA": 4}


def require(ok, what):
    if not ok:
        raise ValueError(what)


def digits(t):
    return "".join(map(str, t))


def chart(t, j):
    return ((t+j) % 3, (t-j) % 3)


def project(pair, x):
    """Order the address as spectator, then the two visible registers."""
    pos = "ABC".index(pair[0])
    return x[pos-1], (x[pos], x[(pos+1) % 3])


def embed(pair, t, y):
    return dict_for_view[pair][t, y]


dict_for_view = {p: {project(p, x): x for x in TRIPLES} for p in PAIRS}


def permutation(src, dst):
    require(len(set(src)) == len(src) and set(src) == set(dst)
            and len(src) == len(dst), "map is not a permutation")
    return dict(zip(src, dst))


def encode():
    # Generate the columns by following each of the three preparation lines.
    columns = dict.fromkeys(TRIPLES)
    for j, a in product(T, repeat=2):
        x = (a, (a+j) % 3, (a-j) % 3)
        require(columns[x] is None, "encoded columns overlap")
        columns[x] = j
    for j in T:
        require(columns[j, -j % 3, 0] == j and list(columns.values()).count(j) == 3,
                "preparation or normalization")
    return columns


def representative(pair, columns):
    # Read the supporting pair basis vector off each spectator slice.
    labels = {}
    for x, j in columns.items():
        if j is not None:
            t, y = project(pair, x)
            require(y == chart(t, j), "wrong slice")
            labels[t, j] = y
    require(set(labels) == set(TWOS) and set(labels.values()) == set(TWOS), "basis")
    action = permutation([labels[t, j] for t, j in TWOS],
                         [labels[t, (j+1) % 3] for t, j in TWOS])
    out = []
    for x in TRIPLES:
        t, y = project(pair, x)
        out.append(embed(pair, t, action[y]))
    return permutation(TRIPLES, out)


def push(columns, mapping):
    return {mapping[x]: value for x, value in columns.items()}


def decoder():
    # Work backwards from each output address through the individual gates.
    # Their actor-independent inverse maps determine their forward permutations.
    result = []
    for undo, pair in zip((lambda a,b,c: ((a-b) % 3, b, c),
                           lambda a,b,c: (a, b, (c+b+1) % 3),
                           lambda a,b,c: ((a+c) % 3, b, c)), PAIRS):
        gate = permutation([undo(*x) for x in TRIPLES], TRIPLES)
        require(all(project(pair, x)[0] == project(pair, gate[x])[0] for x in TRIPLES),
                "decoder changed spectator")
        for y in TWOS:
            rows = {project(pair, gate[embed(pair, t, y)])[1] for t in T}
            require(len(rows) == 1, "decoder depends on spectator")
        result.append(gate)
    return result


def histories(columns, action, flip, gates):
    control = push(columns, action)
    changed = push(push(columns, flip), action)
    paths = {False: [control], True: [changed]}
    for path in paths.values():
        for gate in gates:
            path.append(push(path[-1], gate))
    return paths


def square(z):
    return z[0]**2 + z[1]**2


def vector(columns, raw):
    # Gaussian-integer numerators with common denominator sqrt(d).
    return {x: (0, 0) if j is None else raw[j] for x, j in columns.items()}


def slices(s, pair):
    return tuple(tuple(s[embed(pair, t, y)] for y in TWOS) for t in T)


def view(s, pair, mix):
    rows = slices(s, pair)
    d = sum(map(square, s.values()))
    probs = [Fraction(sum(square(z) for z in col), d) for col in zip(*rows)]
    if mix:
        other = OTHER[pair]
        for i, sign in [(0, 1), (other, -1)]:
            probs[i] = Fraction(sum(square((row[0][0]+sign*row[other][0],
                                            row[0][1]+sign*row[other][1])) for row in rows),
                                2*d)
    require(sum(probs) == 1, "pair probabilities")
    return probs


def marginal(s, axis):
    d = sum(map(square, s.values()))
    return [Fraction(sum(square(z) for x, z in s.items() if x[axis] == k), d) for k in T]


def support(columns, j):
    return [digits(x) for x in sorted(columns, key=lambda x: x[1]) if columns[x] == j]


def controls(model):
    """Two finite diagnostics, one with no acting pair and one with phases."""
    omitted = push(model["code"], model["flip"])
    original = vector(omitted, CASES["flat"])
    bc = model["paths"]["BC"][True]
    steps = []
    for step in range(4):
        if step:
            omitted = push(omitted, model["gates"][step-1])
        s = vector(omitted, CASES["flat"])
        require(s == vector(bc[step], CASES["flat"]), "flat omission vs BC")
        steps.append(s)
    require(steps[0] == original and marginal(steps[3], 0) == [0, 1, 0], "omission label")
    phase = {}
    for actor in PAIRS:
        state = vector(model["paths"][actor][True][0], CASES["phase"])
        for observer in PAIRS:
            require(view(state, observer, False) == [Fraction(1, 9)]*9, "phase levels")
        phase[actor] = view(state, "AB", True)[0]
    require(list(phase.values()) == [0, Fraction(1, 9), Fraction(1, 9)], "phase mixing")
    return steps, phase


def derive():
    """Reconstruct the operators from their columns. Check the displayed identities."""
    c = encode()
    flip = permutation(TRIPLES, [(0 if a == 0 else 3-a, b, z) for a, b, z in TRIPLES])
    gates = decoder()
    for u, w in TWOS:
        require(chart((-u-w) % 3, (w-u) % 3) == (u, w), "inverse chart")
    for a, b, z in TRIPLES:
        x = (a, b, z)
        require(c[x] == ((b-a) % 3 if (a+b+z) % 3 == 0 else None), "code")
        u = gates[0][x]
        v = gates[1][u]
        w = gates[2][v]
        require(u == ((a+b) % 3, b, z) and v == (u[0], b, (z-b-1) % 3)
                and w == ((a-b-z+1) % 3, b, (z-b-1) % 3), "decoder")
    actions, paths = {}, {}
    table, example = [], []
    for p in PAIRS:
        action = actions[p] = representative(p, c)
        h = paths[p] = histories(c, action, flip, gates)
        shifts = {tuple((b-a) % 3 for a, b in zip(x, action[x])) for x in TRIPLES}
        require(len(shifts) == 1, "nonuniform displacement")
        shift = tuple(-1 if x == 2 else x for x in shifts.pop())
        k = (1 + shift[0] - shift[1] - shift[2]) % 3
        require(k == PAIRS.index(p) and (shift[2]-shift[1]) % 3 == 1, "actor labels")
        table.append([p] + ["+1" if x == 1 else str(x) for x in shift] + [str(k)])
        example.append([p] + support(h[True][0], 0) + [str(k)])
        for a, b, z in TRIPLES:
            x = (a, b, z)
            require(h[False][0][x] == (None if c[x] is None else (c[x]-1) % 3), "control")
            incoming = h[True][0][x]
            m = (a-b-z+1) % 3
            j = (z-b-1) % 3
            require(incoming == (j if m == k else None), "retained")
            require((incoming == 0) == ((a+b) % 3 == k and z == (b+1) % 3), "impulse")
            require(h[True][-1][x] == (z if a == k else None), "recovery")
    require(all(paths[p][False] == paths["AB"][False] for p in PAIRS), "quiet")
    flats = {p: vector(paths[p][True][0], CASES["flat"]) for p in PAIRS}
    for i in PAIRS:
        for p in PAIRS:
            require(view(flats[p], i, False) == [Fraction(1, 9)]*9, "flat table")
            mixed = [Fraction(1, 9)]*9
            mixed[0], mixed[OTHER[i]] = Fraction(2, 9), Fraction(0)
            require(view(flats[p], i, True) == mixed, "mixed table")
            require(sum(map(square, flats[p].values())) == 9, "flat amplitudes")
            for r in PAIRS:
                d = PAIRS.index(r) - PAIRS.index(p)
                offset = d if i == "BC" else -d
                a, b = slices(flats[p], i), slices(flats[r], i)
                require(all(a[t] == b[(t+offset) % 3] for t in T), "spectator relabeling")
    return dict(code=c, flip=flip, gates=gates, actions=actions, paths=paths,
                shifts=table, example=example, diagram=[support(s, 0) for s in paths["BC"][True]])
