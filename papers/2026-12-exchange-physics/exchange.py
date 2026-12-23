"""Exact arithmetic for the finite examples in Exchange Physics."""
import csv
import io
import json
import math
import sys
from fractions import Fraction as Q
from itertools import permutations, product

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Run Python without -O or PYTHONOPTIMIZE.")

PAIRS = {"p": "AB", "q": "CD", "r": "BC"}
TRIANGLE = {"e": "AB", "f": "BC", "g": "CA"}
ACCOUNTS = "ABCD"
WORDS = tuple("".join(w) for w in permutations(PAIRS))
HALF = Q(1, 2)
GAIN = Q(2)
TAG = "[Calculated]"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def positive(x):
    require(type(x) in (int, Q) and x > 0, "expected a positive rational gain")
    return Q(x)


def cost(x):
    x = positive(x)
    return HALF * (x + 1 / x) - 1


def signed(x):
    x = positive(x)
    return HALF * (x - 1 / x)


def diagonal(entries):
    values = tuple(positive(v) for v in entries)
    require(len(values) >= 2, "at least two entries required")
    gains = tuple(v * v for v in values)
    inverse = tuple(1 / g for g in gains)
    return math.prod(values), gains, inverse, sum(gains), sum(inverse)


def prices():
    det, gains, back, forward, inverse = diagonal((GAIN, 1 / GAIN))
    price = forward / 2 - 1
    require(det == 1 and gains == back[::-1], "unexpected reciprocal basis gains")
    require(price == inverse / 2 - 1 == cost(gains[0]) == Q(9, 8), "pair price")
    det3, _, _, f3, b3 = diagonal((4, HALF, HALF))
    require(det3 == 1 and f3 == Q(33, 2) and b3 == Q(129, 16) and f3 != b3,
            "three-dimensional counterexample")
    grid = (Q(1, 4), HALF, Q(1), GAIN, Q(4))
    for x, y in product(grid, repeat=2):
        lhs = x + y - 1 / x - 1 / y
        require(lhs == (x + y) * (1 - 1 / (x * y)), "price difference")
        require((lhs == 0) == (x * y == 1), "equal-price condition")
        require(cost(x) == (x - 1)**2 / (2 * x) == cost(1 / x), "reciprocal cost")
        require((cost(x) == 0) == (x == 1) and cost(x) >= 0, "minimum")
        require(signed(1 / x) == -signed(x) and 1 + cost(x) + signed(x) == x,
                "orientation and half-difference")
    require(signed(4) == Q(15, 8), "orientation at gain 4")
    # For (x - iy)(x + iy) use the exact real and imaginary parts.
    count = 0
    for t, x, y, z in product((-1, 0, 1), repeat=4):
        upper, lower = t + z, t - z
        off_real, off_imag = x*x + y*y, x*y - y*x
        det_x = upper * lower - off_real
        require(off_imag == 0 and det_x == t*t - x*x - y*y - z*z, "cone signs")
        for u in grid:
            T = (u * upper + lower / u) / 2
            Z = (u * upper - lower / u) / 2
            require(T == (1 + cost(u)) * t + signed(u) * z, "time component")
            require(Z == signed(u) * t + (1 + cost(u)) * z, "boost orientation")
            require(T*T - x*x - y*y - Z*Z == det_x, "boost determinant")
            count += 1
    # At 2n*pi the diagonal phases are both (-1)^n.
    phases = [(-1)**n for n in (1, 2)]
    require(phases == [-1, 1] and all(s*s == 1 for s in phases), "pair phase")
    swap = ((0, 1), (1, 0))
    (a, b), (c, d) = swap
    det_swap = a*d - b*c
    price_swap = HALF * (a*a + b*b + c*c + d*d) - 1
    require(det_swap == -1 and price_swap == 0, "swap")
    return {"basis_gains": list(map(str, gains)), "inverse_gains": list(map(str, back)),
            "price": str(price), "signed_difference_half": str(signed(gains[0])),
            "determinant_3d": str(det3), "forward_3d": str(f3), "inverse_3d": str(b3),
            "swap_det": det_swap, "swap_price": str(price_swap), "phases": phases,
            "boost_comparisons": count, "price_comparisons": len(grid)**2}


def local(word, pairs=PAIRS):
    require(sorted(word) == sorted(pairs), "a schedule must use each event exactly once")
    accounts = sorted(set("".join(pairs.values())))
    return {a: "".join(e for e in word if a in pairs[e]) for a in accounts}


def arrows(lists, pairs=PAIRS):
    expected = local("".join(pairs), pairs)
    require(set(lists) == set(expected) and all(
        sorted(lists[a]) == sorted(w) for a, w in expected.items()),
        "missing, repeated or wrongly placed event")
    return {(a, b) for w in lists.values() for a, b in zip(w, w[1:])}


def orders(lists, pairs=PAIRS):
    edges = arrows(lists, pairs)

    def extend(prefix, remaining):
        if not remaining:
            yield prefix
        for e in sorted(remaining):
            if not any((f, e) in edges for f in remaining):
                yield from extend(prefix + e, remaining - {e})

    return set(extend("", set(pairs)))


def forced(lists):
    paths = arrows(lists)
    for k in PAIRS:
        paths |= {(a, b) for a in PAIRS for b in PAIRS if (a, k) in paths and (k, b) in paths}
    return paths


def connected(word):
    seen, stack = {word}, [word]
    while stack:
        w = stack.pop()
        for i in range(len(w) - 1):
            a, b = w[i:i+2]
            if set(PAIRS[a]).isdisjoint(PAIRS[b]):
                other = w[:i] + b + a + w[i+2:]
                if other not in seen:
                    seen.add(other)
                    stack.append(other)
    return seen


def triangle():
    expected = local("efg", TRIANGLE)
    result = {}
    for rows in product(*(sorted({s, s[::-1]}) for s in expected.values())):
        lists = dict(zip(expected, rows))
        topological = orders(lists, TRIANGLE)
        direct = {"".join(w) for w in permutations(TRIANGLE) if local(w, TRIANGLE) == lists}
        require(topological == direct, "triangle reconstruction")
        result["/".join(rows)] = sorted(topological)
    require(result["ge/ef/fg"] == [] and result["eg/ef/fg"] == ["efg"], "cycle example")
    require(sum(bool(w) for w in result.values()) == 6 and len(result) == 8, "triangle totals")
    return result


def transform(word):
    """Rows of the exact linear operator as (source variable, multiplier)."""
    state = [(v, Q(1)) for v in "abcd"]
    before = None
    for e in word:
        i, j = (ACCOUNTS.index(a) for a in PAIRS[e])
        if e == "r":
            before = state[1]
            state[i], state[j] = state[j], state[i]
        else:
            for k, factor in ((i, GAIN), (j, 1 / GAIN)):
                v, coefficient = state[k]
                state[k] = v, coefficient * factor
    return tuple(state), before


def action(word):
    local(word)
    return transform(word)


def render(row):
    def term(v, f):
        return ("" if f.numerator == 1 else str(f.numerator)) + v + (
            "" if f.denominator == 1 else "/" + str(f.denominator))
    return "(" + ",".join(term(*p) for p in row) + ")"


def incidence(word):
    for bits in product((False, True), repeat=4):
        region = "".join(a for a, included in zip(ACCOUNTS, bits) if included)
        pairs = [PAIRS[e] for e in word]
        internal = sum(a in region and b in region for a, b in pairs)
        crossing = sum((a in region) != (b in region) for a, b in pairs)
        incoming = sum(b in region for _, b in pairs)
        outgoing = sum(a in region for a, _ in pairs)
        ends, net = incoming + outgoing, incoming - outgoing
        require(ends == 2*internal + crossing and abs(net) <= crossing, "incidence bound")
        if region == ACCOUNTS:
            require(ends == 2*len(word) and net == 0, "whole-array totals")
        yield (word, region or "empty", internal, crossing, ends, net)


def figure():
    # Drawing coordinates in cm. The pair names and event positions fix the vertical bars.
    lines = []
    for i, word in enumerate(("pqr", "qpr", "prq")):
        for k, e in enumerate(word):
            x = Q("4.55") * i + Q("0.6") + Q("1.1") * k
            y = Q("0.7") * (3 - ACCOUNTS.index(PAIRS[e][1]))
            lines.append((word, k+1, e, PAIRS[e], str(x), str(y)))
    return lines


def csv_text(header, rows):
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(("provenance", *header))
    for row in rows:
        writer.writerow((TAG, *row))
    return buf.getvalue()


def calculate():
    histories, comparisons, counts, maps = {}, [], [], set()
    for w in WORDS:
        lists = local(w)
        require(lists["A"] == "p" and lists["D"] == "q", "outer accounts")
        group = (lists["B"], lists["C"])
        histories.setdefault(group, []).append(w)
        swaps, graph = connected(w), orders(lists)
        require(swaps == graph and w in graph, "reconstruction from local lists")
        must = {(a, b) for a, b in permutations(PAIRS, 2)
                if all(s.index(a) < s.index(b) for s in graph)}
        require(forced(lists) == must, "forced precedence")
        for other in WORDS:
            same = local(other) == lists
            same_map = action(w)[0] == action(other)[0]
            require(same == (other in swaps) == (other in graph), "swap vs local order")
            require(not same or same_map, "action changed within a history")
            comparisons.append((w, other, int(same), int(other in swaps), int(same_map)))
        counts.extend(incidence(w))
        maps.add(action(w)[0])
    require(len(comparisons) == 36 and len(counts) == 96, "enumeration size")
    require((len(WORDS), len(histories), len(maps)) == (6, 4, 3), "schedule totals")
    require(("p", "q") in forced(local("prq")) and ("p", "q") not in forced(local("pqr")),
            "disjoint events and forced order")
    require(action("prq")[0] == action("qrp")[0] and local("prq") != local("qrp"), "collision")
    require(render(action("prq")[0]) == "(2a,c,b,d/2)", "collision map")
    reads = {}
    for w in ("prq", "qrp"):
        out, before = action(w)
        require(before[0] == "b" and out[1][0] == "c", "probe input labels")
        reads[w] = [str(before[1]), str(out[1][1])]
    require(reads == {"prq": ["1/2", "1"], "qrp": ["1", "1"]}, "probe readings")
    # Print by the position of r, then by the first spelling of each class.
    rows = []
    for (b, c), words in sorted(histories.items(), key=lambda h: (-h[1][0].index("r"), h[1][0])):
        rows.append([",".join(words), b, c, render(action(words[0])[0])])
    result = {"provenance": TAG, "prices": prices(), "schedules": len(WORDS),
              "histories": len(histories), "maps": len(maps), "rows": rows,
              "reads": reads, "ordered_comparisons": len(comparisons), "regions": len(counts),
              "triangle_lists_ABC": triangle()}
    files = {
        "results.json": json.dumps(result, indent=2, sort_keys=True) + "\n",
        "histories.csv": csv_text(("schedules", "B", "C", "final_array"), rows),
        "comparisons.csv": csv_text(("first", "second", "same_lists", "swaps", "same_map"), comparisons),
        "incidence.csv": csv_text(("schedule", "region", "I", "X", "O", "N"), counts),
        "figure.csv": csv_text(("panel", "step", "event", "pair", "x_cm", "lower_y_cm"), figure()),
    }
    return result, files
