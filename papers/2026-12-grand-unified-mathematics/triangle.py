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
    return result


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
    # The leading coefficient of W is 3 and n >= 2m^2.
    rate = Q(len(edges), 2)
    # W = (m+2)^2 + (m+2)^2 + (m+2)(m+3).
    overhead = (2*4 + 2 + 3, 2*4 + 2*3)
    for n in (1, 2, 7, 8, 17, 18):
        k, cost = block_cost(n)
        m = k-2
        require(cost == 3*m*m+overhead[0]*m+overhead[1] <= rate*n+overhead[0]*m+overhead[1],
                "wire charge")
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
