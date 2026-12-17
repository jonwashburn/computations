"""Compute fermion ratios at a common scale and compare the supplied mass tables."""

import argparse
import csv
import json
from decimal import Decimal as D, localcontext
from fractions import Fraction
from pathlib import Path

# Sector, six times the charge, and the three supplied rungs.
SECTORS = (
    ("lepton", -6, (("e", 2), ("mu", 13), ("tau", 19))),
    ("up", 4, (("u", 4), ("c", 17), ("t", 28))),
    ("down", -2, (("d", 4), ("s", 10), ("b", 18))),
    ("neutrino", 0, (("nu1", 0), ("nu2", 11), ("nu3", 19))),
)
PAIRS = ("c/u", "t/c", "t/u", "s/d", "b/s", "b/d", "mu/e", "tau/mu", "tau/e",
         "u/d", "c/s", "t/b")
LEPTONS = {"e": "0.51099895", "mu": "105.6583755", "tau": "1776.86"}
W_RATIO, Z_RATIO = 80377, 91188
Z_MASS = "91187.6"
DIGITS = 50


def decimal(value, signed=False):
    if not value:
        return "+0" if signed else "0"
    with localcontext() as ctx:
        ctx.prec = DIGITS
        return format(+value, "+f" if signed else "f")


def phi_power(n, phi):
    """Return the numeric power and exact integer coefficients of phi and 1."""
    a, b = 0, 1
    for _ in range(n):
        # Multiply a*phi + b by phi and reduce phi^2 to phi + 1.
        a, b = a + b, a
    return a * phi + b, f"({a}*phi + {b})" if n else "1"


def require_match(left, right, label):
    if abs(left - right) > D("1e-50") * abs(right):
        raise ArithmeticError(f"Inconsistent evaluations for {label}")


def anchor_table(phi):
    table = {}
    for sector, q, particles in SECTORS:
        z = q**2 + q**4 + (4 if sector in ("up", "down") else 0)
        gap = (1 + z / phi).ln() / phi.ln()
        for particle, rung in particles:
            mass = ((rung - 8 + gap) * phi.ln()).exp()
            require_match(mass, phi**(rung - 8) * (1 + z / phi), particle)
            table[particle] = dict(sector=sector, tildeQ=q, Z=z, rung=rung,
                                   gap=gap, massAtAnchor=mass)
    return table


def comparison(value, formula, reference):
    ref = D(reference.numerator) / reference.denominator
    residual = value - ref
    relative = residual / ref
    exact = f"{formula} - ({reference})"
    return dict(calculated=decimal(value), reference=decimal(ref),
                exact_residual=exact, signed_residual=decimal(residual, True),
                exact_relative_error=f"({exact}) / ({reference})",
                relative_error=decimal(relative, True),
                absolute_relative_error=decimal(abs(relative)),
                percent=decimal(100 * relative, True))


def calculate():
    phi = (1 + D(5).sqrt()) / 2
    table = anchor_table(phi)
    delta = table["u"]["gap"] - table["d"]["gap"]
    lines = ["Fermion masses in units of one common scale (M0 = 1)",
             f"phi = {decimal(phi)}",
             "gap(Z) = ln(1 + Z/phi) / ln(phi)",
             "massAtAnchor = phi^(rung - 8 + gap(Z))",
             "", "state   sector      q~     Z  rung          gap          massAtAnchor"]
    for name, p in table.items():
        lines.append(f"{name:6}  {p['sector']:9} {p['tildeQ']:+4} {p['Z']:5} "
                     f"{p['rung']:5} {p['gap']:13.8f} {p['massAtAnchor']:21.10f}")

    lines += ["", f"delta_gap_up_down = gap(276) - gap(24) = {decimal(delta)}",
              "Equal Z cancels the gap. Cross-sector ratios retain it."]
    rows, comparisons = [], {}
    for pair in PAIRS:
        a, b = pair.split("/")
        top, bottom = table[a], table[b]
        n = top["rung"] - bottom["rung"]
        shift = top["gap"] - bottom["gap"]
        value, exact = phi_power(n, phi)
        exponent = str(n)
        if top["Z"] != bottom["Z"]:
            value *= (phi + top["Z"]) / (phi + bottom["Z"])
            factor = f"(phi + {top['Z']})/(phi + {bottom['Z']})"
            exact = f"{exact}*{factor}" if n else factor
            exponent = "delta_gap_up_down" if n == 0 else f"{n} + delta_gap_up_down"
        require_match(value, top["massAtAnchor"] / bottom["massAtAnchor"], pair)
        require_match(value, ((n + shift) * phi.ln()).exp(), pair)
        rows.append(dict(ratio=pair, rung_difference=n, Z_top=top["Z"], Z_bottom=bottom["Z"],
                         gap_difference=decimal(shift), exponent=exponent,
                         exact_ratio=exact, value=decimal(value)))
        lines.append(f"{pair:7} phi^({exponent}) = {exact} = {value:.12f}")
        if a in LEPTONS:
            reference = Fraction(LEPTONS[a]) / Fraction(LEPTONS[b])
            comparisons[pair] = comparison(value, exact, reference)

    sin2 = (3 - phi) / 6
    cos2 = 1 - sin2
    require_match(cos2, (3 + phi) / 6, "cos^2")
    power, exact = phi_power(-5 + 55 + 1, phi)
    z = 2 * power / 10**6
    w = z * cos2.sqrt()
    require_match((w / z)**2, cos2, "W/Z")
    comparisons["(W/Z)^2"] = comparison(cos2, "(3 + phi)/6", Fraction(W_RATIO, Z_RATIO)**2)
    comparisons["Z_MeV"] = comparison(z, f"2*{exact}/1000000", Fraction(Z_MASS))

    def error(name):
        return D(comparisons[name]["relative_error"])

    if not (-D("0.04") < error("mu/e") < 0 < error("tau/mu") and error("tau/e") > 0
            and D("0.2302") < sin2 < D("0.2304") and D("0.7696") < cos2 < D("0.7698")
            and D("0.7765") < D(comparisons["(W/Z)^2"]["reference"]) < D("0.7775")
            and error("(W/Z)^2") < 0 and D("91075.09") < z < D("91075.10")
            and abs(error("Z_MeV")) < D("0.0013")):
        raise ArithmeticError("Mass comparison outside the stated bounds")

    lines += ["", "PDG input masses (MeV): " + ", ".join(f"{k} = {v}" for k, v in LEPTONS.items()),
              f"Squared ratio inputs (MeV): W = {W_RATIO}, Z = {Z_RATIO}",
              f"Separate Z mass reference (MeV): {Z_MASS}",
              f"sin^2(theta_W) = (3 - phi)/6 = {decimal(sin2)}",
              f"cos^2(theta_W) = (3 + phi)/6 = {decimal(cos2)}",
              f"z_pred = 2*phi^51/10^6 = {decimal(z)} MeV",
              f"w_pred = z_pred*sqrt(cos^2(theta_W)) = {decimal(w)} MeV",
              "", "Residual = calculated - reference. Relative error = residual / reference."]
    for label, c in comparisons.items():
        lines += [f"{label}: {c['calculated']} vs {c['reference']}",
                  f"  residual = {c['exact_residual']} = {c['signed_residual']}",
                  f"  relative error = {c['relative_error']} ({D(c['percent']):+.6f}%)"]
    lines += ["", "The mu/e shortfall is under 4%. The two tau ratios have the opposite sign.",
              "The squared W/Z ratio falls short. These discrepancies remain unexplained.",
              f"Absolute Z relative error = {comparisons['Z_MeV']['absolute_relative_error']} < 0.0013."]
    for particle in table.values():
        for key in ("gap", "massAtAnchor"):
            particle[key] = decimal(particle[key])
    result = dict(phi=decimal(phi), M0=1, fermions=table, delta_gap_up_down=decimal(delta),
                  PDG_MeV=LEPTONS, ratio_inputs_MeV={"W": W_RATIO, "Z": Z_RATIO},
                  Z_reference_MeV=Z_MASS, sin2_theta_W=decimal(sin2), cos2_theta_W=decimal(cos2),
                  z_pred_MeV=decimal(z), w_pred_MeV=decimal(w), ratios=rows,
                  residual_convention="calculated - reference", comparisons=comparisons)
    return "\n".join(lines) + "\n", rows, result


def compute():
    with localcontext() as ctx:
        ctx.prec = DIGITS + 16  # Guard digits for the logarithms and subtraction.
        return calculate()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-outputs", nargs="?", metavar="DIR", type=Path,
                        const=Path(__file__).resolve().parent / "outputs",
                        help="write the report, CSV and JSON to DIR (default: outputs/)")
    args = parser.parse_args()
    report, rows, results = compute()
    print(report, end="")
    directory = args.write_outputs
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "mass_table_summary.txt").write_bytes(report.encode("utf-8"))
        with (directory / "fermion_ratios.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        data = json.dumps(results, indent=2, sort_keys=True) + "\n"
        (directory / "empirical_residuals.json").write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    main()
