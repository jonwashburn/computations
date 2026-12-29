"""Finite constructions and the cost calculation in Section 8."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

from finite import require


def direction_tests():
    directions = (2, 3)
    actions = {a: tuple(a*i % 5 for i in range(1, 5)) for a in directions}
    for a, b in product(directions, repeat=2):
        require(sum(i == j for i, j in zip(actions[a], actions[b])) == 4*(a == b),
                "direction comparison")
        for j in range(1, 5):
            require(sum(i*pow(a, j, 5) % 5 == i for i in range(1, 5)) == 4*(j == 4),
                    "four-cycle returns")
    states = list(product((1, 2), directions))
    for row, (i, a) in enumerate(states):
        for col, (j, b) in enumerate(states):
            success = j <= i and a == b
            require((row != col or success) and (row >= col or not success), "width witness")
    return len(states)


def partial_swaps():
    # The bit words 00, 01, 10, 11 are represented by integers 0 to 3.
    result = []
    tensor = {(i, i, i): Q(1) for i in range(4)}
    for site in range(3):
        projected = Counter()
        for index, value in tensor.items():
            changed = list(index)
            changed[site] = (0, 2, 1, 3)[changed[site]]
            projected[index] += value/2
            projected[tuple(changed)] -= value/2
        tensor = projected
        result.append(tensor[1, 1, 1])
    require(not any(tensor.values()), "joint antisymmetrization")
    # Expand the eight terms independently at word (01, 01, 01).
    terms = {}
    for mask in product(range(2), repeat=3):
        source = tuple(2 if swap else 1 for swap in mask)
        if len(set(source)) == 1:
            terms[mask] = Q((-1)**sum(mask), 2**len(mask))
    require(sum(terms.values()) == result[-1] and len(terms) == 2, "partial swap terms")
    return result, (terms[0, 0, 0], terms[1, 1, 1])


def euclidean_bound():
    """Use diagonal summands with trivial wires, so W = 0 and D = 1."""
    for N in (2, 4):
        for assignment in product((None, "A", "B", "C"), repeat=N):
            if not any(assignment):
                continue
            # A chosen j contributes the simple tensor e_j at every site.
            # A missing j contributes zero. These are coordinate projections.
            spans = [{j for j, place in enumerate(assignment) if place == site}
                     for site in "ABC"]
            s = sum(place is not None for place in assignment)
            q_diag = [int(all(j not in span for span in spans)) for j in range(N)]
            lost = sum(len(span) for span in spans)
            for amplitude in (Q(1), Q(1, 2)):
                z = [amplitude*(place is not None) for place in assignment]
                require(not any(a*b for a, b in zip(z, q_diag)), "QZ must vanish")
                error = sum((1-a)**2 for a in z)
                require(error >= sum(x*x for x in q_diag) >= N-lost >= N-s,
                        "Euclidean bound for simple summands")


def reserve():
    """Finite floor inequalities in the two directions of the reserve argument."""
    for n in range(1, 31):
        for k in range(1, n+1):
            R = 2**(n//k)
            half = 2**(n//(2*k))
            require(half**2 <= R, "reserving twice")
            for capacity in (R, 2*R-1, 2*R, 3*R-1, 2**n):
                b = capacity//R
                require(b*half**2 <= b*R <= capacity < (b+1)*R, "packing")
                require(capacity//b <= 2*R, "remaining alphabet")


def amplify(actions):
    """Use the two six-point actions as lists of length one."""
    u, v = actions
    require(u[2:4] == v[2:4] and u[4] != v[4], "ambiguous totals")
    for M in range(1, 7):
        totals = set()
        for sequence in product(actions, repeat=M):
            visible = tuple(sum(row[i] for row in sequence) for i in (2, 3))
            require(visible == tuple(M*x for x in v[2:4]), "visible total")
            total = sum(row[4] for row in sequence)
            require(total == M*v[4]+sequence.count(u)*(u[4]-v[4]), "other total")
            totals.add(total)
        for a in (1, 2, 3):
            challenges = list(product(range(a), (-y for y in totals)))
            replies = {tuple(i == j and y+z == 0 for j, z in challenges)
                       for i, y in product(range(a), totals)}
            require(len(replies) == a*(M+1), "messages needed before the question")


def height_at_most(x, L):
    require(type(L) is int and L >= 0, "nonnegative integer height required")
    require(type(x) in (int, Q), "exact rational coefficient required")
    return abs(x) <= 2**L and (Q(x)*2**L).denominator == 1


def dyadic_conversion():
    for L in range(6):
        for numerator in range(-4**L, 4**L+1):
            x = Q(numerator, 2**L)
            require(height_at_most(x, L), "height bound")
            if x.denominator > 1:
                scaled = x*(x.denominator//2)
                require(scaled - scaled//1 == Q(1, 2), "extraction of one half")
    for n in range(1, 31):
        coefficient = Q(1, 2**n)
        require(height_at_most(coefficient, n) and 2**n*coefficient == 1, "exact conversion")
        # Set c = d = 1. For integer inputs only the integer sum matters.
        for total, z in product(range(-4, 5), repeat=2):
            error = abs(2**n*total-(1+2**n*z))
            require(error % 2 == 1 and error > coefficient, "integer obstruction")


def block_cost(n):
    require(type(n) is int and n >= 1, "positive integer block size required")
    m = isqrt(n//2)
    k = m + 2
    require(2*m*m <= n < 2*(m+1)**2, "rounding")
    require(2*k*k-3*k >= n, "level capacity")
    return k, k*k + k*k + k*(k+1)


def wire_table():
    edges = ("AB", "AC", "BC")
    # Every site requires a wire. The two binary wires meeting at A suffice.
    one_shot = min(k for k in range(4) for wires in combinations(edges, k)
                   if set("".join(wires)) == set("ABC"))
    for i, j, l in product(range(2), repeat=3):
        require(sum(x == y == i and x == j and y == l
                    for x, y in product(range(2), repeat=2)) == (i == j == l),
                "two-wire restriction")
    # Recover the coefficients of the quadratic in m from charges at m = 0, 1, 2.
    # The input dimensions at the three sites count each wire twice.
    w0, w1, w2 = (block_cost(max(1, 2*m*m))[1] for m in range(3))
    quadratic = Q(w2 - 2*w1 + w0, 2)
    overhead = (w1 - w0 - quadratic, w0)
    rate = quadratic/2
    require(quadratic == len(edges), "quadratic charge")
    for n in (1, 2, 7, 8, 17, 18):
        k, cost = block_cost(n)
        m = k-2
        require(cost == quadratic*m*m+overhead[0]*m+overhead[1] <= rate*n+overhead[0]*m+overhead[1],
                "wire charge")
        edge_bits = (k*k, k*k, k*(k+1))
        site_bits = [sum(bits for edge, bits in zip(edges, edge_bits) if site in edge)
                     for site in "ABC"]
        require(min(site_bits) >= n and sum(site_bits) == 2*cost >= len(site_bits)*n,
                "dimensions in the exact restriction")
        require(k*2**(2*k) <= 2**(3*k), "level count")

    # Build a nonconstant one-copy level and contract the three zero-one maps.
    k, _ = block_cost(1)
    points = list(product(range(2**k), repeat=k))
    pairs = [(x, y) for x, y in product(points, repeat=2)
             if sum((a-b)**2 for a, b in zip(x, y)) == 1][:2]
    require(len(pairs) == 2, "chosen level")
    triples = [(x, y, tuple(a+b for a, b in zip(x, y))) for x, y in pairs]
    incident = [[i for i, edge in enumerate(edges) if site in edge] for site in "ABC"]
    columns = [[tuple(v[i] for i in indices) for v in triples] for indices in incident]
    for i, j, l in product(range(2), repeat=3):
        x, y = columns[0][i]
        x1, z = columns[1][j]
        y1, z1 = columns[2][l]
        require((x == x1 and y == y1 and z == z1) == (i == j == l), "diagonal restriction")
    names = ["(" + ",".join("xyz"[i]+"_i" for i in indices) + ")" for indices in incident]
    return [(r"\text{input column for row }i", *names)], one_shot, rate, overhead
