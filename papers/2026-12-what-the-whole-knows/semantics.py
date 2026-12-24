"""Finite meanings of the paper's operator and scalar expressions.
Parse a small grammar and evaluate it against independent column maps.
"""
from fractions import Fraction as F
import re
from reference import (CASES, OTHER, PAIRS, T, TRIPLES, TWOS, embed, push,
                       require, slices, square, vector, view)


def match(pattern, expression, name):
    found = re.fullmatch(pattern, expression)
    require(found is not None, f"{name} syntax")
    return found.groups()


def factors(d, inline, model):
    # Positive square roots are specified in the paper. Compare their squares
    # as fractions, preserving the sign of each amplitude prefactor separately.
    root, = [x for x in inline if x.startswith("q=")]
    num, den = match(r"q=(\d+)/\\sqrt{(\d+)}", root, "q")
    q2 = F(int(num)**2, int(den))
    for j in T:
        n = list(model["code"].values()).count(j)
        require(n * q2 == 1, "column normalization from q")
    stated, = [x for x in inline if "q^2=" in x]
    m, w = match(r"(\d+)q\^2=(\d+)", stated, "q norm")
    require(int(m) * q2 == int(w) == 1, "stated normalization")
    for name, case in [("code", "zero"), ("retained", "one"),
                       ("impulse", "zero"), ("flat", "flat")]:
        factor = d[name].split("=", 1)[1].split(r"\ind")[0].removesuffix(r"\,")
        if factor == "q":
            weight = q2
        elif factor == "1" or not factor:
            weight = F(1)
        else:
            num, den = match(r"\\tfrac([1-9])([1-9])", factor, name+" prefactor")
            weight = F(int(num), int(den))**2
        for actor in PAIRS:
            cols = model["code"] if name == "code" else model["paths"][actor][True][0]
            state = vector(cols, CASES[case])
            norm = sum(map(square, state.values()))
            input_norm = 1 if name == "flat" else sum(map(square, CASES[case]))
            for z in state.values():
                if z != (0, 0):
                    require(weight / input_norm == F(square(z), norm), name+" prefactor")
    return q2


def uniform(formula, pair_action, model):
    # Compare the two sides on an array of distinct tags. For permutations
    # this checks which joint address supplies each output element.
    lhs, rhs = match(r"\(G_ps\)_([t012])=H_ps_([t012])", formula, "uniform")
    def level(symbol, t):
        return t if symbol == "t" else int(symbol)
    for p in PAIRS:
        tags = {x: i for i, x in enumerate(TRIPLES)}
        after = push(tags, model["actions"][p])
        for t in T:
            first = {y: after[embed(p, level(lhs, t), y)] for y in TWOS}
            before = {y: tags[embed(p, level(rhs, t), y)] for y in TWOS}
            require(first == push(before, pair_action), "uniform slice mismatch")


def apply(expr, actor, cycle, model):
    """Read a product right-to-left. Values are the surviving input indices."""
    names = re.findall(r"G_(?:p|{(?:AB|BC|CA)})|[DERX]", expr)
    require("".join(names)+"v" == expr, "operator grammar")
    v = dict(enumerate(T))
    for op in reversed(names):
        if op == "X":
            require(set(v) == set(T), "X domain")
            v = {j: v[cycle[j]] for j in T}
        elif op == "E":
            require(set(v) == set(T), "E domain")
            v = {x: v.get(col) for x, col in model["code"].items()}
        else:
            require(set(v) == set(TRIPLES), "joint domain")
            if op == "D":
                for gate in model["gates"]:
                    v = push(v, gate)
            elif op == "R":
                v = push(v, model["flip"])
            else:
                p = actor if op == "G_p" else op[3:5]
                v = push(v, model["actions"][p])
    return v


def operators(d, cycle, model):
    implement, sep, domain = d["implements"].partition(r"\qquad")
    require(sep and domain == r"\text{forevery}v\in\mathbbC^3", "implements domain")
    left, right = implement.split("=")
    same = d["quiet"].split("=")
    require(len(same) == 4 and set(re.findall(r"G_{(AB|BC|CA)}", d["quiet"])) == set(PAIRS),
            "quiet actor coverage")
    decode, factors = d["both"].split("=")
    labels = {}
    for term in factors.split(r"\otimes"):
        label, axis = match(r"\\ket({k_p}|[fv])_([ABC])", term, "both factor")
        labels[label] = "ABC".index(axis)
    require(len(labels) == 3 and set(labels.values()) == set(T), "both factors")
    for k, p in enumerate(PAIRS):
        def evaluate(expr):
            return apply(expr, p, cycle, model)
        control = model["paths"][p][False][0]
        require(evaluate(left) == evaluate(right) == control, "implements columns")
        require(all(evaluate(term) == control for term in same), "quiet columns")
        product = {x: x[labels["v"]] if x[labels["{k_p}"]] == k else None for x in TRIPLES}
        require(evaluate(decode) == product == model["paths"][p][True][-1], "both factors")


def readout(formula, model):
    # Parse the exponent, summed index and operator on the right. Compute
    # each contribution from amplitudes before summing over the spectator.
    pattern = (r"P_i\(y\\midK,s\)=\\sum_{t\\inT}\|\(([KI])s_([t012])\)"
               r"\(y\)\|\^([24])")
    op, subscript, power = match(pattern, formula, "readout")
    for actor in PAIRS:
        for name in ("flat", "zero", "phase", "unequal"):
            s = vector(model["paths"][actor][True][0], CASES[name])
            norm = sum(map(square, s.values()))
            for p in PAIRS:
                rows = slices(s, p)
                for mix in (False, True):
                    predicted = [F(0)] * len(TWOS)
                    for t in T:
                        row = rows[t if subscript == "t" else int(subscript)]
                        for i, (r, im) in enumerate(row):
                            denom = norm
                            if op == "K" and mix and i in (0, OTHER[p]):
                                sign = 1 if i == 0 else -1
                                r, im = [a+sign*b for a, b in zip(row[0], row[OTHER[p]])]
                                denom *= 2
                            predicted[i] += F(r*r+im*im, denom)**(int(power)//2)
                    require(view(s, p, mix) == predicted, "readout weights")
