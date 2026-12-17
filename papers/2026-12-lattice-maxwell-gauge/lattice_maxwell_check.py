"""Test discrete Maxwell identities on a periodic (t,x,y,z) lattice with exact arithmetic."""

import argparse
import csv
import json
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from random import Random

T, X, Y, Z = range(4)
AXES = (T, X, Y, Z)
SPACE = (X, Y, Z)
CYCLIC = ((X, Y, Z), (Y, Z, X), (Z, X, Y))
CELLS = tuple(combinations(AXES, 3))
NAMES = "txyz"
SEEDS = (17, 2026)


def lattice(n):
    sites = list(product(range(n), repeat=4))
    step = {(s, d): s[:d] + ((s[d] + 1) % n,) + s[d+1:] for s in sites for d in AXES}
    return sites, step


def configuration(sites, step, seed, rational):
    rng = Random(seed)

    def draw():
        value = rng.getrandbits(8) - 128
        return Fraction(value, 2 + rng.getrandbits(2)) if rational else value

    links = {edge: draw() for edge in step}
    gauge = {s: draw() for s in sites}
    transformed = {(s, d): links[s, d] + gauge[step[s, d]] - gauge[s] for s, d in step}
    return links, gauge, transformed


def fields(sites, step, links):
    # Evaluate both orientations and the diagonals directly from the links.
    field = {(s, a, b): links[s, a] + links[step[s, a], b]
                        - links[s, b] - links[step[s, b], a]
             for s in sites for a in AXES for b in AXES}
    current = {(s, a): sum(field[step[s, b], a, b] - field[s, a, b] for b in AXES)
               for s in sites for a in AXES}
    return field, current


def audit(sites, step, field, current):
    electric = {(s, k): field[s, T, k] for s in sites for k in SPACE}
    magnetic = {(s, i): field[s, j, k] for s in sites for i, j, k in CYCLIC}
    counts, maxima = {}, {}

    def observe(law, residual):
        counts[law] = counts.get(law, 0) + 1
        maxima[law] = max(abs(residual), maxima.get(law, 0))
        if residual != 0:
            raise ArithmeticError(f"{law} failed at {s}: {residual}")

    for s in sites:
        def delta(values, direction, *indices):
            return values[(step[s, direction], *indices)] - values[(s, *indices)]

        for a in AXES:
            observe("diagonal", field[s, a, a])
            for b in AXES:
                observe("antisymmetry", field[s, a, b] + field[s, b, a])
        for a, b, c in CELLS:
            observe("dF", delta(field, a, b, c) + delta(field, b, c, a) + delta(field, c, a, b))

        observe("div_B", sum(delta(magnetic, k, k) for k in SPACE))
        observe("gauss_electric", current[s, T] - sum(delta(electric, k, k) for k in SPACE))
        for i, j, k in CYCLIC:
            curl_e = delta(electric, j, k) - delta(electric, k, j)
            curl_b = delta(magnetic, j, k) - delta(magnetic, k, j)
            observe("faraday_" + NAMES[i], delta(magnetic, T, i) - curl_e)
            observe("ampere_" + NAMES[i], current[s, i] - (curl_b - delta(electric, T, i)))
        observe("continuity", sum(delta(current, a, a) for a in AXES))
    return {"counts": counts, "max_abs_residual": {k: str(v) for k, v in maxima.items()}}


def max_change(before, after):
    return max(abs(after[key] - value) for key, value in before.items())


def worked_example(step, links, gauge, transformed, field, current):
    s = (0, 0, 0, 0)
    edges = ((s, T, 1), (step[s, T], X, 1), (s, X, -1), (step[s, X], T, -1))
    lines = [f"Worked rational example, seed {SEEDS[0]}, s = {s}",
             "The four signed links around the (t,x) plaquette:"]
    rows = []
    for start, axis, sign in edges:
        end = step[start, axis]
        a = sign * links[start, axis]
        dg = sign * (gauge[end] - gauge[start])
        ap = sign * transformed[start, axis]
        rows.append(dict(start=str(start), end=str(end), direction=NAMES[axis], sign=sign,
                         A=str(links[start, axis]), g_start=str(gauge[start]), g_end=str(gauge[end]),
                         signed_A=str(a), signed_gauge_change=str(dg), signed_A_prime=str(ap)))
        lines.append(f"  {sign:+d} A_{NAMES[axis]}{start}: ({a}) + ({dg}) = {ap}")

    def show_sum(label, values):
        terms = list(values)
        lines.append(f"  {label}: " + " + ".join(f"({v})" for v in terms) + f" = {sum(terms)}")

    for label, key in (("F_tx", "signed_A"), ("gauge sum", "signed_gauge_change"),
                       ("F'_tx", "signed_A_prime")):
        show_sum(label, (Fraction(r[key]) for r in rows))
    lines.append("At the same site, each term is a forward difference:")
    show_sum("dF_txy", (field[step[s, d], a, b] - field[s, a, b]
                       for d, a, b in ((T, X, Y), (X, Y, T), (Y, T, X))))
    for a in AXES:
        show_sum("j^" + NAMES[a], (field[step[s, b], a, b] - field[s, a, b] for b in AXES))
    show_sum("div j", (current[step[s, a], a] - current[s, a] for a in AXES))
    return lines, rows


def compute(n=4):
    if n < 2:
        raise ValueError("A nonconstant gauge transformation requires at least two sites per axis")
    sites, step = lattice(n)
    size = dict(N=n, sites=len(sites), directed_links=len(step),
                oriented_plaquettes=len(sites)*6, elementary_3_cells=len(sites)*len(CELLS))
    lines = [f"Periodic spacetime (Z/{n}Z)^4, coordinates (t,x,y,z)",
             f"{size['sites']} sites, {size['directed_links']} directed links, "
             f"{size['oriented_plaquettes']} oriented plaquettes, "
             f"{size['elementary_3_cells']} elementary 3-cells",
             "E_k = F_tk, B = (F_yz, F_zx, F_xy), j^mu = sum_nu Delta_nu F_mu,nu",
             "All differences are forward. All maxima are exact absolute values.",
             "", "arithmetic   seed       max |A'-A|      max |F'-F|      max |j'-j|"]
    cases = []
    for rational in (False, True):
        for seed in SEEDS:
            kind = "rational" if rational else "integer"
            links, gauge, transformed = configuration(sites, step, seed, rational)
            field, current = fields(sites, step, links)
            new_field, new_current = fields(sites, step, transformed)
            da = max_change(links, transformed)
            df = max_change(field, new_field)
            dj = max_change(current, new_current)
            if not (da > 0 and df == dj == 0 and any(field.values()) and any(current.values())):
                raise ArithmeticError(f"Gauge comparison or nonzero field test failed: {kind} {seed}")
            before = audit(sites, step, field, current)
            after = audit(sites, step, new_field, new_current)
            cases.append(dict(arithmetic=kind, seed=seed, max_abs_delta_A=str(da),
                              max_abs_delta_F=str(df), max_abs_delta_j=str(dj),
                              before=before, after=after))
            lines.append(f"{kind:10} {seed:6} {str(da):>16} {str(df):>15} {str(dj):>15}")
            if rational and seed == SEEDS[0]:
                trace, rows = worked_example(step, links, gauge, transformed, field, current)

    lines += ["", "Per configuration, before and after the gauge transformation:",
              "identity           evaluations per pass    max before    max after"]
    for law, count in cases[0]["before"]["counts"].items():
        maxima = []
        for stage in ("before", "after"):
            if any(case[stage]["counts"][law] != count for case in cases):
                raise ArithmeticError(f"Inconsistent coverage for {law}")
            maxima.append(max(Fraction(case[stage]["max_abs_residual"][law]) for case in cases))
        lines.append(f"{law:17} {count:21} {str(maxima[0]):>13} {str(maxima[1]):>12}")
    lines += ["", *trace]
    return "\n".join(lines) + "\n", rows, dict(lattice=size, cases=cases, worked_example=trace)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-outputs", nargs="?", metavar="DIR", type=Path,
                        const=Path(__file__).resolve().parent / "outputs",
                        help="write the report, CSV and JSON to DIR (default: outputs/)")
    parser.add_argument("--size", type=int, default=4, help="sites per axis (default: 4)")
    args = parser.parse_args()
    report, rows, results = compute(args.size)
    print(report, end="")
    directory = args.write_outputs
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "lattice_maxwell_report.txt").write_bytes(report.encode("utf-8"))
        with (directory / "worked_plaquette_trace.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        data = json.dumps(results, indent=2, sort_keys=True) + "\n"
        (directory / "lattice_maxwell_results.json").write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    main()
