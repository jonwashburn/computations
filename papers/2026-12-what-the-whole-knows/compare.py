"""Compare the shipped model to the independent exact enumerator."""
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import subprocess

from reference import (CASES, PAIRS, T, TRIPLES, controls, derive, marginal, push,
                       require, square, vector, view)

TOL = 1e-12
HERE = Path(__file__).resolve().parent


def normed(row, d):
    return [[re / math.sqrt(d), im / math.sqrt(d)] for re, im in row]


def expected(model):
    def tagged(op):
        source = {x: (i+1, -i-1) for i, x in enumerate(TRIPLES)}
        moved = push(source, op)
        return [moved[x] for x in TRIPLES]

    def trial_frame(s, d):
        require(sum(map(square, s.values())) == d, "norm")
        return dict(state=normed([s[x] for x in TRIPLES], d),
                    marginals=[marginal(s, i) for i in T],
                    direct=[view(s, i, False) for i in PAIRS],
                    mixed=[view(s, i, True) for i in PAIRS])

    def run(v):
        d = sum(map(square, v))
        start = vector(model["code"], v)
        trials = []
        for k, actor in enumerate(PAIRS):
            for reverse in [False, True]:
                path = model["paths"][actor][reverse]
                frames = [trial_frame(vector(col, v), 3*d) for col in path]
                recovered = dict(k=k, v=normed(v, d)) if reverse else dict(k=None, v=None)
                trials.append(dict(reversed=reverse, k=k, frames=frames, recovered=recovered))
        return dict(v=normed(v, d), start=normed([start[x] for x in TRIPLES], 3*d),
                    trials=trials)

    maps = [model["flip"], *model["actions"].values(), *model["gates"]]
    omitted, _ = controls(model)
    return dict(pairs=PAIRS, coords=TRIPLES, positions=range(27),
                omitted=[normed([s[x] for x in TRIPLES], sum(map(square, s.values())))
                         for s in omitted],
                moved=[tagged(op) for op in maps],
                scales=[normed(CASES["small"], 2)] * 2,
                cases={name: run(v) for name, v in CASES.items()})


def compare(want, got):
    """Require exact coordinates, shapes and types. Return the worst scalar error."""
    n, err, where = 0, 0., ""

    def visit(a, b, path):
        nonlocal n, err, where
        if isinstance(a, dict):
            require(type(b) is dict and a.keys() == b.keys(), f"{path} keys")
            for key, value in a.items():
                visit(value, b[key], f"{path}.{key}")
        elif isinstance(a, (tuple, list, range)):
            require(type(b) is list and len(a) == len(b), f"{path} shape")
            for j, (u, v) in enumerate(zip(a, b)):
                visit(u, v, f"{path}[{j}]")
        elif isinstance(a, (float, Fraction)):
            require(type(b) in (int, float) and math.isfinite(b), f"{path} not finite")
            delta = abs(float(a)-b)
            require(delta <= TOL, f"{path} expected {a}, found {b}")
            if delta > err:
                err, where = delta, path
            n += 1
        else:
            require(type(a) is type(b) and a == b, f"{path} expected {a}, found {b}")

    visit(want, got, "model")
    return dict(scalars=n, max_abs_error=err, at=where, tolerance=TOL)


def run_node():
    node = ["node", "--no-addons"]
    env = {"PATH": os.environ["PATH"], "LC_ALL": "C", "TZ": "UTC"}
    version = subprocess.check_output(node + ["--version"], env=env, text=True).strip()
    raw = subprocess.check_output(node + ["observe.js"], cwd=HERE, env=env, text=True,
                                  input=json.dumps(CASES, allow_nan=False))
    return version, json.loads(raw)


def verify(model):
    version, output = run_node()
    return dict(node=version, **compare(expected(model), output))


if __name__ == "__main__":
    print("[Calculated]", json.dumps(verify(derive()), sort_keys=True))
