"""Generate the manuscript's numerical material from the two preparations."""
import csv
import json
from decimal import Decimal, ROUND_HALF_UP, localcontext

from encounters import Q, at_peak, bound, rounded

TAG = "[Calculated]"
ASSUMPTIONS = ("Determinant probabilities, equiprobable pair orientations and the "
               "same symmetric contact with phase +i for either orientation.")
PREPARATIONS = {"equal": "A=(1,i)", "unequal": "A=(1,1-2i)", "both": "B=(1,0), C=(0,1)",
                "unrestricted_cycle": "Use the unequal rates with v=c."}


def snapshots(r):
    h, j = r["h"], r["j"]
    return ((h.a, j.a), (h.b, j.b), (h.q, j.q), (h.F, j.F), (1 - h.F, 1 - j.F))


def orbit():
    # List signed coordinates as they rotate. At every step solve w = u.
    u, v = "u", "v"
    for n in range(4):
        constraint = {"u": "always", "v": "u=v", "-u": "u=0", "-v": "u=-v"}[u]
        yield (n, u, v, constraint)
        u, v = v, u[1:] if u.startswith("-") else "-" + u


def waits(r):
    return tuple(zip(range(4), r["initial_given_N"], r["later_given_N"]))


def peak():
    return {
        "q": at_peak(lambda x: x, 12),
        "gap": at_peak(lambda x: x/2, 12),
        "gap_percentage_points": at_peak(lambda x: 50*x, 2),
        "lower_percent": at_peak(lambda x: 50 - 25*x, 2),
        "upper_percent": at_peak(lambda x: 50 + 25*x, 2),
    }


def summary(r):
    states = {}
    for name, key in (("equal", "h"), ("equal_after_one", "one"),
                      ("equal_after_two", "j"), ("unequal", "k"),
                      ("unequal_after_one", "m"), ("unrestricted_cycle", "alt")):
        law = r[key]
        states[name] = dict(a=law.a, b=law.b, q=law.q, u=law.u, v=law.v,
                            S=law.S, F=law.F, compatible=law.compatible(law.S),
                            v_squared=law.v**2, ab=law.a*law.b)
    values = {name: r[name] for name in ("D", "E", "N_ge_2", "N_eq_2", "B_given_N_eq_2",
                                         "one_orientation", "tail_B", "S_limits_rounded",
                                         "ratio", "radius", "partner", "joint",
                                         "v_squared_excess", "S_midpoint",
                                         "S_half_width_squared", "alternative_minus_midpoint",
                                         "denominator", "residue_masses", "units", "B_units",
                                         "B_totals")}
    return {
        "[Assumed]": {"law": ASSUMPTIONS, "preparations": PREPARATIONS},
        TAG: {"snapshots": states, "values": values, "at_maximum": peak()},
    }


def write_tables(path, r):
    def table(filename, columns, rows):
        with (path / filename).open("x", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(("status", *columns))
            for row in rows:
                writer.writerow((TAG, *row))

    def curve():
        for i in range(601):
            q = Q(i, 600)
            yield (q, bound(q), rounded(q, 12), rounded(bound(q), 12))
            # Insert the irrational peak between its two rational neighbours.
            if i == 248:
                assert q*q + 2*q < 1
                right = Q(i+1, 600)
                assert right*right + 2*right > 1
                p = peak()
                yield ("sqrt(2)-1", "(sqrt(2)-1)/2", p["q"], p["gap"])

    table("snapshots.csv", ("event", "initial", "after_two"),
          ((event, *values) for event, values in zip(
              ("AB", "AC", "BC", "J=B", "J=C"), snapshots(r))))
    table("orbit.csv", ("misses_mod_4", "first", "second", "same_rates"), orbit())
    table("waits.csv", ("misses_mod_4", "B_initial", "B_after_two", "probability",
                        "units", "B_units_initial", "B_units_after_two"),
          ((*row, p, x, y, z) for row, p, x, y, z in zip(
              waits(r), r["residue_masses"], r["units"], *r["B_units"])))
    table("bound.csv", ("q", "L", "q_decimal", "L_decimal"), curve())
    with (path / "results.json").open("x", encoding="utf-8") as handle:
        json.dump(summary(r), handle, default=str, sort_keys=True, indent=2)
        handle.write("\n")


def _read_csv(path, header, rows):
    """Compare complete fields, including reduced fractions and trailing zeros."""
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ["status", *header.split()]:
            raise ValueError(f"{path.name} header mismatch")
        for i, row in enumerate(rows, 2):
            expected = ["[Calculated]", *map(str, row)]
            if next(reader, None) != expected:
                raise ValueError(f"{path.name} row {i} expected {expected}")
        if next(reader, None) is not None:
            raise ValueError(f"{path.name} has extra rows")


def _independent_snapshot(D, numerators, n):
    """Sum the four exit masses from the stated examples with q = 1/D."""
    exits = [Q(numerators[(j+n) % 4], D) for j in range(4)]
    a, q = exits[0], Q(1, D)
    b, c = 1-q-a, (1-q)/2
    u, v = a-c, exits[1]-c
    hits = [p/D**j for j, p in enumerate(exits)]
    return dict(a=a, b=b, q=q, u=u, v=v, S=sum(hits[:2]), F=sum(hits)/(1-q**4),
                compatible=v*v <= a*b, v_squared=v*v, ab=a*b)


def _reference_json(maximum, limits):
    equal = (1, 0, 1, 2)
    unequal = (5, 5, 1, 1)
    states = {
        "equal": _independent_snapshot(3, equal, 0),
        "equal_after_one": _independent_snapshot(3, equal, 1),
        "equal_after_two": _independent_snapshot(3, equal, 2),
        "unequal": _independent_snapshot(7, unequal, 0),
        "unequal_after_one": _independent_snapshot(7, unequal, 1),
        "unrestricted_cycle": _independent_snapshot(7, (5, 6, 1, 0), 0),
    }
    values = dict(D=3, E=7, N_ge_2="1/9", N_eq_2="2/27", B_given_N_eq_2="1/2",
                  one_orientation="1/36", tail_B="1/15", ratio="9", radius="1/10",
                  partner="1/5", joint="1/4", v_squared_excess="4/49", S_midpoint="38/49",
                  S_half_width_squared="5/2401", alternative_minus_midpoint="3/49",
                  S_limits_rounded=limits, denominator=80, units=["54", "18", "6", "2"],
                  residue_masses=["27/40", "9/40", "3/40", "1/40"],
                  B_units=[["27", "0", "3", "2"], ["27", "18", "3", "0"]],
                  B_totals=["32", "48"])
    # Deliberately independent of the writer's ASSUMPTIONS and PREPARATIONS.
    # Changing a preparation label need not change its computed probabilities.
    assumed = {
        "law": ("Determinant probabilities, equiprobable pair orientations and "
                "the same symmetric contact with phase +i for either orientation."),
        "preparations": {
            "equal": "A=(1,i)",
            "unequal": "A=(1,1-2i)",
            "both": "B=(1,0), C=(0,1)",
            "unrestricted_cycle": "Use the unequal rates with v=c.",
        },
    }
    return {"[Assumed]": assumed,
            "[Calculated]": {"snapshots": states, "values": values, "at_maximum": maximum}}


def _grid(r):
    """Independent grid calculation using the integer index and decimal division."""
    inserted = False
    for i in range(601):
        q = Decimal(i)/600
        if not inserted and q > r:
            yield "sqrt(2)-1", "(sqrt(2)-1)/2", f"{r:.12f}", f"{r/2:.12f}"
            inserted = True
        m, n = i*(600-i), 600**2+i**2
        yield Q(i, 600), Q(m, n), f"{q:.12f}", f"{Decimal(m)/n:.12f}"


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate field in results.json")
    return dict(pairs)


def verify_tables(path):
    """Read fresh or supplied outputs without using the table generators."""
    _read_csv(path / "snapshots.csv", "event initial after_two", [
        ("AB", "1/3", "1/3"), ("AC", "1/3", "1/3"), ("BC", "1/3", "1/3"),
        ("J=B", "2/5", "3/5"), ("J=C", "3/5", "2/5")])
    _read_csv(path / "orbit.csv", "misses_mod_4 first second same_rates", [
        (0, "u", "v", "always"), (1, "v", "-u", "u=v"), (2, "-u", "-v", "u=0"),
        (3, "-v", "u", "u=-v")])
    _read_csv(path / "waits.csv",
              "misses_mod_4 B_initial B_after_two probability units B_units_initial B_units_after_two",
              [(0, "1/2", "1/2", "27/40", 54, 27, 27), (1, 0, 1, "9/40", 18, 0, 18),
               (2, "1/2", "1/2", "3/40", 6, 3, 3), (3, 1, 0, "1/40", 2, 2, 0)])
    with localcontext() as ctx:
        ctx.prec, ctx.rounding = 80, ROUND_HALF_UP
        r, s = Decimal(2).sqrt()-1, Decimal(5).sqrt()
        _read_csv(path / "bound.csv", "q L q_decimal L_decimal", _grid(r))
        maximum = dict(q=f"{r:.12f}", gap=f"{r/2:.12f}",
                       gap_percentage_points=f"{50*r:.2f}",
                       lower_percent=f"{50-25*r:.2f}", upper_percent=f"{50+25*r:.2f}")
        limits = dict(minimum=f"{(38-s)/49:.12f}", maximum=f"{(38+s)/49:.12f}",
                      excess=f"{(3-s)/49:.12f}")
    expected = _reference_json(maximum, limits)
    actual = json.loads((path / "results.json").read_text(encoding="utf-8"),
                        object_pairs_hook=_unique)
    if not isinstance(actual, dict) or actual.get("[Assumed]") != expected["[Assumed]"]:
        raise ValueError("results.json has incorrect law or preparation descriptions")
    if json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True, default=str):
        raise ValueError("results.json disagrees with the reference calculations")
