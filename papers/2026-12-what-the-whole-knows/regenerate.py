"""Inside the new working copy, derive results without reading cached answers."""
import csv
from fractions import Fraction
from hashlib import sha256
import io
import json
from pathlib import Path
import platform
import sys
import unittest

from check_paper import PAPER, check
from compare import verify
from manifest import HERE, INPUTS
from reference import (CASES, PAIRS, TRIPLES, TWOS, controls, derive, digits, marginal,
                       require, square, vector, view)

CALC = "[Calculated]"
RESULTS = HERE.parent / "results"


def table(name, columns, rows):
    with (RESULTS / name).open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["provenance", *columns])
        for row in rows:
            writer.writerow([CALC, *row])


def output(model):
    steps, phase = controls(model)
    table("omission.csv", ["step", "abc", "re_no_actor", "im_no_actor",
                           "re_BC", "im_BC", "den_squared"],
          [(n, digits(x), *s[x], *vector(model["paths"]["BC"][True][n], CASES["flat"])[x],
            sum(map(square, s.values()))) for n, s in enumerate(steps) for x in TRIPLES])
    table("phase.csv", ["actor", "AB_00_direct", "AB_00_mixed"],
          [(p, view(vector(model["paths"][p][True][0], CASES["phase"]), "AB", False)[0],
            phase[p]) for p in PAIRS])
    table("shifts.csv", ["pair", "delta_a", "delta_b", "delta_c", "k"], model["shifts"])
    table("example.csv", ["pair", "b=0", "b=1", "b=2", "a+b"], model["example"])
    table("diagram.csv", ["step", "gate", "b=0", "b=1", "b=2"],
          [(i, ("input", *PAIRS)[i], *row) for i, row in enumerate(model["diagram"])])
    # Every nonzero map entry is q times the designated input column.
    columns = []
    amplitudes, observations, single = [], [], []
    for actor in PAIRS:
        for reverse, path in model["paths"][actor].items():
            for step, col in enumerate(path):
                prefix = [actor, int(reverse), step]
                for x in TRIPLES:
                    columns.append([*prefix, digits(x), col[x] if col[x] is not None else "-"])
                for name, raw in CASES.items():
                    s = vector(col, raw)
                    den = sum(map(square, s.values()))
                    for x in TRIPLES:
                        amplitudes.append([name, *prefix, digits(x), *s[x], den])
                    for axis, pair in enumerate(PAIRS):
                        single.append([name, *prefix, "ABC"[axis], *marginal(s, axis)])
                        for mix in (False, True):
                            observations.append([name, *prefix, pair, int(mix), *view(s, pair, mix)])
    key = ["actor", "reversal", "step"]
    table("columns.csv", [*key, "abc", "input_index"], columns)
    table("amplitudes.csv", ["case", *key, "abc", "real", "imag", "den_squared"], amplitudes)
    table("registers.csv", ["case", *key, "system", "0", "1", "2"], single)
    table("readouts.csv", ["case", *key, "observer", "mix", *map(digits, TWOS)], observations)


def sensitivity(model):
    # Compare the probability of AB outcome 00 before decoding for two actors.
    def p00(actor, name):
        state = vector(model["paths"][actor][True][0], CASES[name])
        return view(state, "AB", False)[0]

    rows = []
    for name in ["flat", "near", "zero"]:
        a, b = p00("AB", name), p00("BC", name)
        rows.append((name, a, b, abs(a-b)))
    require(rows[0][-1] == 0 and 0 < rows[1][-1] < rows[2][-1] == Fraction(1, 3),
            "flat-state sensitivity")
    table("sensitivity.csv", ["case", "AB_00_if_AB", "AB_00_if_BC", "absolute_gap"], rows)
    return str(rows[1][-1])


def tests():
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(HERE / "tests"))
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise ValueError(stream.getvalue())
    require(result.testsRun > 0 and not result.skipped, "missing adversarial tests")
    return result.testsRun


def main():
    require(__debug__ and not sys.flags.optimize, "optimized run")
    RESULTS.mkdir()
    model = derive()
    paper = check(PAPER.read_text(encoding="utf-8"), model)
    numerical = verify(model)
    count = tests()
    output(model)
    gap = sensitivity(model)
    summary = {
        "[Model input / derived bound]": {
            "preparation": "Cleve, Gottesman and Lo, quant-ph/9901025, Eqs. (1) and (2)",
            "vectors_before_normalization": CASES,
        },
        "[Assumed]": [
            "One action by exactly one pair, except in the explicit omission control",
            "One pair map on all spectator slices, with exact action on every encoded vector",
            "Readout by squared magnitudes summed over the unused factor, no additional record",
        ],
        CALC: {
            "python": platform.python_version(), "implementation": numerical,
            "paper": paper, "unit_tests": count, "near_gap": gap,
            "input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                             for name in INPUTS},
            "csv_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                           for p in sorted(RESULTS.glob("*.csv"))},
        },
    }
    with (RESULTS / "summary.json").open("x", encoding="utf-8") as file:
        json.dump(summary, file, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        file.write("\n")
    print(CALC, "PASS", len(paper["displays"]), "displays,",
          len(paper["tables"]), "tables,", paper["diagram_rows"], "diagram rows,",
          count, "unit tests")
    print(CALC, numerical["scalars"], "real components and probabilities,",
          "maximum absolute error", numerical["max_abs_error"])
    print(CALC, "Gap in probability for AB outcome 00 on near input", gap)


if __name__ == "__main__":
    main()
