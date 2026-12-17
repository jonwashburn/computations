"""Evaluate the two linear conversions in The Fine-Structure Constant from the Recognition Ledger."""

import argparse
import csv
import json
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path

LIGHT_COUNT = 8
K = F(1040396, 1000000)
DK = F(2, 1000000)
MEASURED = F(137035999177, 1000000000)
SLOPE = F(794553, 10000000)
HADRONIC_SLOPE = -F("10.888")
ROUNDED_QUOTIENT = -HADRONIC_SLOPE / F("137.036")
HADRONIC = F("0.027821")  # Already included in the supplied cell calculation.
BASE = F("8.32381334")
# Cell additions and cell uncertainties, followed by the printed rounding targets.
ALTERNATIVES = (
    ("0.00026390", "0.0005744", "137.0246", "0.0072", "1.575", "1.585"),
    ("0.00067978", "0.0005766", "137.0193", "0.0073", "2.295", "2.305"),
)


def decimal(x):
    with localcontext() as ctx:
        ctx.prec = 50
        return Decimal(x.numerator) / x.denominator


def number(x):
    return {"exact": str(x), "decimal": str(decimal(x))}


def alpha_inverse(k, cell):
    return MEASURED + (LIGHT_COUNT * k - cell) / SLOPE


def figure_data():
    """Reconstruct both plots. The comparison points are supplied by the paper."""
    stiffness, hadronic = [], []
    for i, (addition, uncertainty, *_) in enumerate(ALTERNATIVES, 1):
        cell = BASE + F(addition)
        required_k = cell / LIGHT_COUNT
        required_h = HADRONIC + (LIGHT_COUNT*K - cell) / HADRONIC_SLOPE
        stiffness.append((f"Lattice input {i}", required_k, F(uncertainty)/LIGHT_COUNT))
        hadronic.append((f"Required input {i}", required_h, F(0)))
    # Each triple is a label, a position and a half-width (zero for a point).
    stiffness += [
        ("e+e- input 1", "1.0408104", "0.0001387"),
        ("e+e- input 2", "1.0408624", "0.0001388"),
        ("Quark factor three", "1.040244", "0.000241"),
        ("Long wave", K, 0),
        ("Second order", "1.040384", 0),
        ("Carrier stiffness", "1.040759", 0),
        ("Mean", "1.0408495", 0),
    ]
    hadronic += [
        ("Band v1.0", "0.0278785", "0.0000561"),
        ("Band v1.1", "0.0278815", "0.0000191"),
        ("Band v1.8", "0.0279388", "0.0000485"),
        ("Mainz 2026", HADRONIC, "0.000049"),
        ("Mainz, Erler et al.", "0.02794", "0.00009"),
        ("BMW, Erler et al.", "0.027842", "0.000063"),
        ("Mainz 2022", "0.02773", "0.00015"),
        ("BMW, de Blas et al.", "0.02766", "0.00010"),
        ("2024 review", "0.02783", "0.00006"),
        ("Di Luzio et al.", "0.02775", "0.00012"),
        ("Narison 2025", "0.027707", "0.000045"),
        ("Narison 2023", "0.027663", "0.000045"),
        ("Erler below 2 GeV", "0.02762", "0.00005"),
        ("e+e- to 2019", "0.02760", "0.00010"),
        ("Heavy pion", "0.027486", "0.000073"),
        ("Electroweak fit", "0.02734", "0.00033"),
    ]
    return {"1": ("Stiffness K", "1.0400", "1.0412", stiffness),
            "2": ("Hadronic input", "0.0270", "0.0281", hadronic)}


def plot(points, left, right):
    """Render a fixed-width number line and return the unrounded plot data."""
    def column(x):
        return round(60 * (x - F(left)) / (F(right) - F(left)))

    lines, data = [], []
    for i, (label, center, width) in enumerate(points):
        x, w = F(center), F(width)
        bar = [" "] * 61
        for j in range(column(x-w), column(x+w) + 1):
            bar[j] = "-"
        bar[column(x)] = "*" if i < 2 else "o"
        text = f"{decimal(x):.9f}"
        if w:
            text += f" +/- {decimal(w):.9f}"
        lines.append(f"{label:20} |{''.join(bar)}| {text}")
        data.append(dict(label=label, center=number(x), half_width=number(w),
                         source="linear model" if i < 2 else "paper"))
    return lines, data


def compute():
    inputs = dict(light_count=LIGHT_COUNT, K=K, K_uncertainty=DK, light_at_cell=LIGHT_COUNT*K,
                  CODATA_2022=MEASURED, printed_slope=SLOPE, rounded_quotient=ROUNDED_QUOTIENT,
                  hadronic_input=HADRONIC, hadronic_slope=HADRONIC_SLOPE, base=BASE)
    results = {"inputs": {key: number(x) for key, x in inputs.items()},
               "residual_convention": "CODATA 2022 - calculation", "alternatives": []}
    lines = ["Inverse fine-structure constant at rest, v1.9.2",
             f"Count = {LIGHT_COUNT}, K = {decimal(K)} +/- {decimal(DK)}, "
             f"8K = {decimal(LIGHT_COUNT * K)}",
             f"CODATA 2022 = {decimal(MEASURED)}",
             f"Printed slope = {decimal(SLOPE)}. Rounded inputs give "
             f"10.888 / 137.036 = {decimal(ROUNDED_QUOTIENT):.15f}.",
             f"The cell references already include running and matching with hadronic input {decimal(HADRONIC)}.",
             "alpha_inv = CODATA 2022 + (8K - A) / printed slope",
             "sigma_alpha = sigma_cell / printed slope",
             "Residual = CODATA 2022 - alpha_inv. Relative error = residual / CODATA 2022."]
    rows = []
    for index, params in enumerate(ALTERNATIVES, 1):
        addition, uncertainty, printed, printed_sigma, lo, hi = params
        cell = BASE + F(addition)
        sigma = F(uncertainty) / SLOPE
        estimate = alpha_inverse(K, cell)
        residual = MEASURED - estimate
        relative = residual / MEASURED
        ppm = relative * 10**6
        z = residual / sigma
        half_unit = F(1, 20000)
        if not (abs(estimate - F(printed)) < half_unit
                and abs(sigma - F(printed_sigma)) < half_unit
                and F(lo) < z < F(hi) and z == (cell - LIGHT_COUNT*K) / F(uncertainty)):
            raise ArithmeticError(f"Alternative {index} outside the published intervals")

        values = dict(addition=F(addition), A=cell, sigma_cell=F(uncertainty),
                      alpha_inv=estimate, sigma_alpha=sigma, signed_residual=residual,
                      relative_error=relative, ppm=ppm, z=z)
        entry = {"alternative": index, "z_open_interval": [lo, hi],
                 "sensitivity": [], **{k: number(v) for k, v in values.items()}}
        results["alternatives"].append(entry)
        lines += ["", f"Alternative {index}",
                  f"  A = {decimal(BASE)} + {addition} = {decimal(cell):.8f}, sigma_cell = {uncertainty}",
                  f"  alpha_inv = {estimate} = {decimal(estimate):.12f} ({decimal(estimate):.4f})",
                  f"  sigma_alpha = {sigma} = {decimal(sigma):.12f} ({decimal(sigma):.4f})",
                  f"  residual = +{residual} = {decimal(residual):+.12f}",
                  f"  relative error = +{relative} = {decimal(relative):+.14f} ({decimal(ppm):+.6f} ppm)",
                  f"  z = +{z} = {decimal(z):+.12f} sigma ({lo} < z < {hi})",
                  "  K            8K             delta(8K)           alpha_inv    delta(alpha_inv)"]
        for delta in (-DK, F(0), DK):
            k = K + delta
            value = alpha_inverse(k, cell)
            shift = value - estimate
            if shift != LIGHT_COUNT * delta / SLOPE:
                raise ArithmeticError("Inconsistent stiffness sensitivity")
            point = dict(K=k, light_at_cell=LIGHT_COUNT*k, delta_light=LIGHT_COUNT*delta,
                         alpha_inv=value, delta_alpha_inv=shift)
            entry["sensitivity"].append({key: number(x) for key, x in point.items()})
            lines.append(f"  {decimal(k):.6f}     {decimal(LIGHT_COUNT*k):.6f}       "
                         f"{decimal(LIGHT_COUNT*delta):+.6f}    {decimal(value):.12f}    "
                         f"{decimal(shift):+.12f}")
            diff = MEASURED - value
            rows.append(dict(alternative=index, K=f"{decimal(k):.6f}",
                             light_at_cell=f"{decimal(LIGHT_COUNT*k):.6f}",
                             A=f"{decimal(cell):.8f}", sigma_cell=uncertainty,
                             alpha_inv_exact=str(value), alpha_inv=f"{decimal(value):.12f}",
                             delta_alpha_inv=f"{decimal(shift):+.12f}",
                             sigma_alpha=f"{decimal(sigma):.12f}",
                             residual_exact=str(diff), residual=f"{decimal(diff):+.12f}",
                             relative_error=f"{decimal(diff/MEASURED):+.14f}",
                             ppm=f"{decimal(10**6*diff/MEASURED):+.8f}",
                             z=f"{decimal(diff/sigma):+.12f}"))
    lines += ["", "Both central calculations fall below CODATA 2022.",
              "The cell errors include the stiffness uncertainty. The sensitivity scan does not add it again.",
              "The conversion uses the CODATA central value as an input."]
    lines += ["", "Figures from the paper, in numerical form",
              "* calculated center, o supplied center, - interval around the center",
              "Figure 1 uses A/8 and sigma_cell/8. The e+e- input is 0.02760 +/- 0.00010.",
              "Figure 2 uses 0.027821 + (8K - A)/(-10.888) for its two vertical lines."]
    results["figures"] = {}
    for key, (title, left, right, points) in figure_data().items():
        chart, data = plot(points, left, right)
        lines += ["", f"Figure {key}. {title} from {left} to {right}", *chart]
        results["figures"][key] = dict(title=title, range=[left, right], points=data)
    return "\n".join(lines) + "\n", rows, results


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
        (directory / "fine_structure_report.txt").write_bytes(report.encode("utf-8"))
        with (directory / "fine_structure_table.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        data = json.dumps(results, indent=2, sort_keys=True) + "\n"
        (directory / "fine_structure_results.json").write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    main()
