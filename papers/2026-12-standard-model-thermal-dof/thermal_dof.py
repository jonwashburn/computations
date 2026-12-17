"""Compute the thermal energy ratio and the relativistic Standard Model count."""

import argparse
import csv
import json
import math
from decimal import Decimal as D, localcontext
from fractions import Fraction
from pathlib import Path

# Digits of pi for comparison only. Neither numerical method uses pi^4/90 as input.
PI = D("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
WORK_PRECISION = 90
REPORT_PRECISION = 50
SPECIES = (
    ("gauge bosons", "B", "(8 + 3 + 1) generators x 2 transverse states", (8 + 3 + 1, 2)),
    ("Higgs doublet", "B", "2 complex components x 2 real fields", (2, 2)),
    ("quarks", "F", "6 flavours x 3 colours x 2 spins x 2 particle signs", (6, 3, 2, 2)),
    ("charged leptons", "F", "3 flavours x 2 spins x 2 particle signs", (3, 2, 2)),
    ("neutrinos", "F", "3 flavours x 1 helicity x 2 particle signs", (3, 1, 2)),
)


def tail(n):
    """Euler-Maclaurin approximation to sum_{k>n} 1/k^4 through n^-11."""
    x = D(1) / n
    return (x**3 / 3 - x**4 / 2 + x**5 / 3 - x**7 / 6
            + 2 * x**9 / 9 - x**11 / 2)


def series(n):
    if n % 2:
        raise ValueError("An even cutoff pairs the last two terms")
    zeta = eta = D(0)
    for k in range(1, n + 1):
        term = D(1) / k**4
        zeta += term
        eta += term if k % 2 else -term
    # Alternating tail = full tail minus twice the even tail.
    return zeta, eta, zeta + tail(n), eta + tail(n) - tail(n // 2) / 8


def legendre(n, x):
    """P_n(x) and its derivative from the three-term recurrence."""
    previous, current = D(1), x
    for k in range(2, n + 1):
        previous, current = current, ((2*k - 1)*x*current - (k - 1)*previous) / k
    return current, n * (previous - x*current) / (1 - x*x)


def nodes(n):
    """Gauss-Legendre nodes and weights mapped from [-1,1] to [0,1]."""
    if n % 2:
        raise ValueError("Use an even order for symmetric node pairs")
    for i in range(1, n // 2 + 1):
        # Binary64 gives only the starting guess. Refine each root in Decimal.
        x = D(str(math.cos(math.pi * (i - 0.25) / (n + 0.5))))
        while True:
            p, dp = legendre(n, x)
            step = p / dp
            x -= step
            if abs(step) < D("1e-75"):
                break
        _, dp = legendre(n, x)
        weight = 1 / ((1 - x*x) * dp**2)
        yield (1 - x) / 2, weight
        yield (1 + x) / 2, weight


def quadrature(order):
    # u = exp(-t), followed by u = x^12 to soften the logarithm at zero.
    # t^3 dt/(exp(t) +/- 1) becomes (-ln u)^3 du/(1 +/- u) after reversal.
    bose = fermi = D(0)
    for x, weight in nodes(order):
        u = x**12
        common = weight * 12 * x**11 * (-12 * x.ln())**3
        bose += common / (1 - u)
        fermi += common / (1 + u)
    return bose, fermi


def counts(ratio):
    rows = []
    totals = {"B": 0, "F": 0}
    for label, kind, factors, values in SPECIES:
        count = math.prod(values)
        weight = ratio if kind == "F" else Fraction(1)
        totals[kind] += count
        rows.append(dict(species=label, statistics=kind, factors=factors, states=count,
                         weight=str(weight), contribution=str(weight * count)))
    bosons, fermions = totals["B"], totals["F"]
    g_star = bosons + ratio * fermions
    if (bosons, fermions, g_star) != (28, 90, Fraction(427, 4)):
        raise ArithmeticError("Species count mismatch")
    return rows, bosons, fermions, g_star


def fmt50(value):
    """Round once to REPORT_PRECISION significant digits for serialized output."""
    with localcontext() as ctx:
        ctx.prec = REPORT_PRECISION
        return str(+value)


def comparison(value, target):
    error = value - target
    return dict(value=fmt50(value), signed_error=f"{error:+.8E}",
                relative_error=f"{error / target:+.8E}")


def calculate():
    even = Fraction(1, 2**4)
    odd = 1 - even
    ratio = odd - even
    if ratio != Fraction(7, 8):
        raise ArithmeticError("Incorrect split of the series")
    weight = D(ratio.numerator) / ratio.denominator
    zeta = PI**4 / 90
    eta = weight * zeta
    bose, fermi = 6 * zeta, 6 * eta
    lines = ["Thermal energy in the relativistic limit",
             f"zeta(4) = pi^4/90 = {zeta:.22f}",
             f"even = {even} zeta(4), odd = {odd} zeta(4)",
             f"eta(4) = ({odd} - {even}) zeta(4) = {ratio} zeta(4) = {eta:.22f}",
             "", "Direct sums with Euler-Maclaurin tails (errors relative to the analytic values)"]
    sums = []
    for n in (128, 512):
        raw_z, raw_e, z, e = series(n)
        sums.append(dict(terms=n, raw_zeta=fmt50(raw_z), raw_eta=fmt50(raw_e),
                         zeta=comparison(z, zeta), eta=comparison(e, eta),
                         ratio=comparison(e/z, weight)))
        lines += [f"  N = {n}: zeta = {z:.26f}, eta = {e:.26f}",
                  f"  eta/zeta = {e/z:.26f}, signed error = {e/z-weight:+.5E}"]
    if max(abs(z-zeta), abs(e-eta), abs(e/z-weight)) >= D("1e-16"):
        raise ArithmeticError("Series accuracy below 16 decimal places")

    lines += ["", "Energy integrals with t^3/(exp(t) - 1) and t^3/(exp(t) + 1)",
              f"I_B = pi^4/15 = {bose:.22f}, I_F = (7/8) pi^4/15 = {fermi:.22f}",
              "Gauss-Legendre quadrature with u = exp(-t) = x^12"]
    integrals = []
    for order in (24, 48):
        b, f = quadrature(order)
        integrals.append(dict(order=order, I_B=comparison(b, bose), I_F=comparison(f, fermi),
                              ratio=comparison(f/b, weight)))
        lines += [f"  {order} nodes: I_B = {b:.22f}, I_F = {f:.22f}",
                  f"  I_F/I_B = {f/b:.14f}, signed error = {f/b-weight:+.5E}"]
    if max(abs(b-bose), abs(f-fermi), abs(f/b-weight)) >= D("1e-13"):
        raise ArithmeticError("48-node quadrature missed the 1e-13 absolute tolerance")

    rows, g_b, g_f, g = counts(ratio)
    g_decimal = D(g.numerator) / g.denominator
    lines += ["", "Standard Model above the electroweak scale (T >> m_t, three generations)",
              "Particle signs count particle and antiparticle. Neutrinos have one helicity per sign."]
    for row in rows:
        lines.append(f"  {row['species']}: {row['factors']} = {row['states']}")
    lines += [f"g_B = {g_b}, g_F = {g_f}",
              f"g_* = {g_b} + ({ratio}) * {g_f} = {g} = {g_decimal}"]
    result = dict(even_fraction=str(even), odd_fraction=str(odd), ratio=str(ratio),
                  analytic=dict(zeta4=fmt50(zeta), eta4=fmt50(eta), I_B=fmt50(bose), I_F=fmt50(fermi)),
                  error_convention="numerical - analytic", series=sums, quadrature=integrals,
                  species=rows, g_B=g_b, g_F=g_f, g_star=str(g), g_star_decimal=str(g_decimal))
    return "\n".join(lines) + "\n", rows, result


def compute():
    with localcontext() as ctx:
        ctx.prec = WORK_PRECISION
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
        (directory / "thermal_dof_report.txt").write_bytes(report.encode("utf-8"))
        with (directory / "sm_species.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        data = json.dumps(results, indent=2, sort_keys=True) + "\n"
        (directory / "thermal_dof_results.json").write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    main()
