"""Compare the paper's numerical content directly with fresh calculations."""

import argparse
import csv
from decimal import Decimal as D
from fractions import Fraction as F
from hashlib import sha256
from functools import lru_cache
import io
import json
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from physics import (MASS, INVERSE_ALPHA, ASSUMED, BOUND, CALC, budgets, curve,
                     example, landmarks, require)


BASE = Path(__file__).resolve().parent
TABLE = re.compile(r"\\begin\{table\}(.*?)\\end\{table\}", re.S)
GRID = re.compile(r"\\begin\{tabular\}\{([a-z]+)\}(.*?)\\end\{tabular\}", re.S)
SCALES = (("g", "g"), ("m-g", "binding"), ("k", "k"),
          ("a", "a"), ("T", "T"), (r"\eta", "eta"))
NIST = "https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable"
REFERENCE = {"ionization_eV": "13.598433", "ionization_source": NIST + "1.htm",
             "vacuum_wavelength_angstrom": "1215.66824", "wavelength_source": NIST + "3.htm"}


def uncomment(source):
    return re.sub(r"(?<!\\)%[^\n]*", "", source)


def compact(source):
    return re.sub(r"\s+", "", source)


def math_cell(token):
    return "$" + token + "$"


def expected_scales(values):
    result = []
    for label, key in SCALES:
        unit = r"\mathrm{eV}" + ("^{-1}" if key == "T" else "")
        result.append([label, f"{values[key]:.8g}", unit])
    return result


def expected_transfer():
    result = []
    for t, probabilities, event, bound in landmarks():
        sign = "=" if t == 0 else r"\ge"
        result.append([str(t), *[str(v) for v in probabilities], f"P_{event}{sign}{bound}"])
    return result


def read_tables(source):
    blocks = TABLE.findall(source)
    require(len(blocks) == 2 and len(GRID.findall(source)) == 2, "expected exactly two tables")
    require(len(re.findall(r"\\begin\{(?:table|tabular|longtable|tabularx|tabulary)\*?\}",
                           source)) == 4, "unexpected table environment")
    tables = {}
    for block in blocks:
        labels = re.findall(r"\\label\{tab:([\w-]+)\}", block)
        require(len(labels) == 1 and labels[0] not in tables, "missing or repeated table label")
        name = labels[0]
        raw = GRID.findall(block)
        require(len(raw) == 1, f"{name} needs one tabular block")
        require(CALC in block and (ASSUMED if name == "scales" else BOUND) in block,
                f"{name} needs both source tags")
        outside = GRID.sub("", block)
        expected = [str(MASS), "1", str(INVERSE_ALPHA)] if name == "scales" else []
        require(re.findall(r"\d+(?:\.\d+)?", outside) == expected,
                f"unexpected number outside the cells of {name}")
        columns, contents = raw[0]
        rows = [[compact(cell) for cell in row.split("&")]
                for row in contents.replace(r"\hline", "").split(r"\\") if row.strip()]
        require(rows and all(len(row) == len(columns) for row in rows),
                f"{name} has incomplete rows")
        tables[name] = (rows, block)
    require(set(tables) == {"scales", "transfer"}, "unexpected table labels")
    return tables


def table_values(source, values):
    tables = read_tables(source)
    rows, block = tables["scales"]
    inputs = rf"$m={MASS}\,\mathrm{{eV}}$" + "and" + rf"$\alpha=1/{INVERSE_ALPHA}$"
    caption = CALC + " An illustration to eight significant digits. " + ASSUMED + " The inputs are "
    require(compact(caption)+inputs+"." in compact(block),
            "example inputs, units or stated precision differ")
    require(rows[0] == ["Quantity", "Value", "Unit"] and len(rows) == len(SCALES)+1,
            "scale header or length changed")
    for i, (cells, (label, token, unit)) in enumerate(zip(rows[1:], expected_scales(values)), 1):
        require(cells[0] == math_cell(label) and cells[2] == math_cell(unit),
                f"scale row {i} label or unit")
        require(cells[1] == math_cell(token), f"scale row {i} needs {token} at eight significant digits")

    rows, block = tables["transfer"]
    caption = (CALC + " Probabilities in the resonant comparison. The last column gives " +
               BOUND + " probabilities for the same preparation in the full two-mode model.")
    require(compact(caption) in compact(block), "provenance of comparison or bound changed")
    require(rows[0] == ["$t/T$", "$P_x$", "$P_y$", "$P_z$", "Fulltwo-modemodel"]
            and len(rows) == 4, "probability header or length changed")
    for i, (cells, expected) in enumerate(zip(rows[1:], expected_transfer()), 1):
        require(cells[:4] == [math_cell(v) for v in expected[:4]],
                f"comparison row {i} differs from the resonant evolution")
        require(cells[4] == math_cell(expected[4]), f"full-model statement in row {i} differs")
    return 6+3*5


def comparison_csv():
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["provenance", "t/T", "comparison_Px", "comparison_Py",
                     "comparison_Pz", "full_source", "full_event", "relation", "probability"])
    events = {t: (event, bound) for t, _, event, bound in landmarks()}
    for i in range(101):
        t = F(i, 100)
        row = [CALC, str(t), *(format(D(p.numerator)/p.denominator, ".12f") for p in curve(t))]
        if t in events:
            event, bound = events[t]
            row.extend((BOUND, event, "=" if t == 0 else ">=", str(bound)))
        else:
            row.extend(("", "", "", ""))
        writer.writerow(row)
    return buffer.getvalue()


@lru_cache(maxsize=1)
def diagnostics():
    import spinor
    import window
    currents = spinor.diagnostic()
    finite = window.diagnostic(currents["links"])
    return currents, finite


def check_window(source, values):
    """Recompute printed figures in the finite illustration, with their signs and units."""
    currents, finite = diagnostics()
    require(currents["a_eV_8g"] == format(values["a"], ".8g"), "four-component coefficient")
    result = finite[CALC]
    require(finite[ASSUMED]["N"] == 3 and r"$N=3$" in source, "finite window size")
    events = result["events"]
    half = D(str(events["T_over_2"]["P_y"]))
    deficit = 1-D(str(events["T"]["P_z"]))
    work = D(str(events["T"]["W_over_k"]))
    binding = D(str(result["binding"]["B3_eV"]))
    shift = D(str(result["binding"]["B3_minus_bare_eV"]))
    require(shift < 0 and abs(binding - (values["binding"] + shift)) < D("1e-12"),
            "difference before rounding")
    require(0 < deficit < 1 and 0 < work < 1, "deficit or work out of range")
    require(all(0 <= err["alternate_max_event_difference"] < 1e-12
                for err in result["errors"].values()), "propagator agreement")
    require("within $10^{-12}$" in source, "comparison threshold")
    def notation(value):
        mantissa, power = format(value, ".2e").split("e")
        return mantissa + r"\times10^{" + str(int(power)) + "}"
    first, second, third, fourth = (format(half, ".9f"), notation(deficit),
                                    notation(work), format(binding, ".6f"))
    display = (r"P_y(T/2)\simeq" + first + r",\qquad 1-P_z(T)\simeq" + second +
               r",\qquad W(T)/k\simeq" + third + ".")
    quantity = r"$I_3+m-A_3\simeq" + fourth + r"\,\ev$"
    require(compact(display) in compact(source), "finite transfer illustration")
    require(compact(quantity) in compact(source), "finite binding illustration")
    difference = r"(I_3+m-A_3)-(m-g)\simeq" + notation(shift) + r"\,\ev"
    require(compact(difference) in compact(source), "interaction shift")
    return [first, second.partition("\\")[0], third.partition("\\")[0], fourth,
            notation(-shift).partition("\\")[0]]


def results(source):
    values = example()
    limits = budgets()
    raw = uncomment(source)
    cell_count = table_values(raw, values)
    statements = in_text(TABLE.sub("", raw), limits, values)
    currents, finite = diagnostics()
    return {
        ASSUMED: ["fixed source", "filled reference and exclusion", "selected orbitals",
                  "one circular polarization per direction", "matched forward receiver",
                  {"m_eV": MASS, "alpha": f"1/{INVERSE_ALPHA}"}],
        BOUND: {"source": "main.tex, tab:scales, tab:transfer, eq:force, eq:work and eq:net",
                "NIST": REFERENCE,
                "full_model": [{"t/T": str(t), "event": event,
                                "relation": "=" if not t else ">=", "value": str(bound)}
                               for t, _, event, bound in landmarks()]},
        "N=3": finite,
        CALC: {"direct_current": currents,
               "scales_8sf": {key: format(values[key], ".8g") for _, key in SCALES},
               "example_12sf": {key: format(x, ".12g") for key, x in values.items()},
               "exact_arithmetic": {k: str(v) for k, v in limits.items()},
               "probabilities_xyz": {str(t): [str(p) for p in probabilities]
                                     for t, probabilities, _, _ in landmarks()},
               "numerical_table_cells": cell_count, "comparisons": statements}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="new output directory")
    args = parser.parse_args()
    require(__debug__ and not sys.flags.optimize and "PYTHONOPTIMIZE" not in os.environ,
            "use unoptimized Python")
    require(sys.implementation.name == "cpython" and sys.version_info[:3] == (3, 10, 12),
            "use CPython 3.10.12")
    records = results((BASE/"main.tex").read_text(encoding="utf8"))
    summary = json.dumps(records, indent=2, sort_keys=True, allow_nan=False) + "\n"
    curve_text = comparison_csv()
    if args.write:
        dest = args.write.resolve()
        require(BASE not in dest.parents and dest != BASE, "choose a separate output directory")
        dest.mkdir(mode=0o700)
        for name, data in (("results.json", summary), ("comparison.csv", curve_text)):
            with (dest/name).open("x", encoding="utf8", newline="") as stream:
                stream.write(data)
            require((dest/name).read_bytes() == data.encode("utf8"), "write mismatch")
    print(summary, end="")


def scrub_formula(source):
    """Canonicalize spacing, fraction commands and inequality spellings in this paper."""
    text = re.sub(r"\\(?:left|right|quad|qquad|bigl|bigr|Bigl|Bigr|displaystyle|nonumber|notag)\b",
                  "", source)
    text = re.sub(r"\\(?:begin|end)\{(?:aligned|split|gathered)\}|\\label\{[^}]*\}", "", text)
    text = re.sub(r"\\\\(?:\[[^]]*\])?", " ", text)
    text = re.sub(r"\\[,!:;\s]", "", text)
    text = text.replace(r"\leq", r"\le").replace(r"\geq", r"\ge")
    text = re.sub(r"\\[dt]frac", r"\\frac", text)
    return compact(text.replace("&", ""))


# Supplemental typographical guard for the abstract and each section in order.
# Each pair gives a count and digest of notation tokens, excluding tables.
# This detects changes in symbolic estimates. It cannot establish their validity.
NOTATION = [
    (28, "59b1d13aae3c55d882de03697ae89562f1bd2bb285706ce0b315cac251e424d1"),
    (102, "a37b1a4272e0e83a67a62477aef9fa516dc59f327963e1c9ec72532c927a393b"),
    (600, "9a2b202fd854053ecd23020f9154eda69fc3395f0e6b790d5d5d6b7c6e8d6587"),
    (209, "9ad6ad8a86a551359f49641cc540a8f83a7e775f96f9f0807baa3f739700bfc2"),
    (132, "2d5e6433ad153ab11fa079f382287f29764c3ff9bd67d00dcf375e9af4618915"),
    (106, "ed8b55a37b5294020d3493da247c6397b238eb0b669448013a6eb080b49ef88b"),
    (296, "508055d5698c45d5a2fef682a131e346219afad46d4eedb3d297ecb5497a6bea"),
    (159, "6de5c5a5bc5dd93f80f666ce965c808251c2995624d3e3614f8283e5b8d32837"),
    (99, "83b5e8c74f06c004759b18f6f5595d8503509e1f90d50c820e9736baed98804b"),
    (49, "d699163deaee5f63eab78e3a1ed48ff7a6f2c97f0245ff37d8243436288c336b"),
]


def math_tokens(source):
    """Fingerprint the digits, signs and relations in this paper's mathematical notation."""
    body = source.partition(r"\begin{abstract}")[2].partition(r"\begin{thebibliography}")[0]
    pieces = re.split(r"\\section\{[^}]*\}", body)
    display = r"(?:equation|align|gather|multline)\*?"
    blocks = re.compile(r"\$(.*?)\$|\\\[(.*?)\\\]|\\begin\{"+display+r"\}(.*?)\\end\{"+
                        display+r"\}", re.S)
    tokens = []
    for section in pieces:
        parts = [scrub_formula("".join(match)) for match in blocks.findall(section)]
        marks = re.findall(r"\d+\.\d+|\d|\\(?:le|ge|ne|pm|approx)|[+\-=<>]", " ".join(parts))
        tokens.append((len(marks), sha256(" ".join(marks).encode("ascii")).hexdigest()))
    return tokens


def event_rows(source):
    """Read the two observations and compare against the states used for propagation."""
    arrays = re.findall(r"\\begin\{array\}\{[^}]+\}(.*?)\\end\{array\}", source, re.S)
    require(len(arrays) == 1, "expected a single event array")
    rows = [[compact(cell) for cell in row.split("&")]
            for row in arrays[0].replace(r"\hline", "").split(r"\\") if row.strip()]
    expected = [["", r"\text{electron}", r"\text{forwardphotons}", r"\text{reversephotons}",
                 r"\text{receiver}"]]
    for time, _, event, _ in landmarks()[1:]:
        expected.append(["T/2" if time == F(1, 2) else "T", "1s", str(int(event == "y")), "0",
                         r"\text{ready}" if event == "y" else r"\text{excited}"])
    require(rows == expected, "observation time, state or detector changed")
    return len(rows)-1


def in_text(source, limits, values):
    """Match physical quantities and exact arithmetic to this manuscript's notation."""
    net = limits["probability_floor"]-limits["work_limit"]
    prob = limits["probability_floor"]
    work = limits["work_limit"]
    pct = D(net.numerator)*100/net.denominator
    require(net == limits["net_floor"], "net work identity")
    manuscript = scrub_formula(source)
    inputs = REFERENCE
    lower_margin = values["lower"] - D(inputs["ionization_eV"])
    require(lower_margin > 0, "illustrative binding interval compared with NIST")
    require(inputs["ionization_source"] in source and inputs["wavelength_source"] in source,
            "missing atomic data source")
    expected_decimals = [str(pct), inputs["ionization_eV"], inputs["vacuum_wavelength_angstrom"]]
    expected_decimals.extend(check_window(source, values))
    body = source.partition(r"\begin{abstract}")[2].partition(r"\begin{thebibliography}")[0]
    require(re.findall(r"\d+\.\d+", body) == expected_decimals,
            "missing, unexpected or misrounded decimal value in manuscript")
    events = event_rows(source)
    matrix = r"\begin{pmatrix} E_*&a&0\\a&E_*&a\\0&a&E_* \end{pmatrix}"
    require(compact(matrix) in compact(source), "resonant matrix entries differ")
    expressions = {
        "range": rf"0<\alpha\le {limits['alpha_limit']}",
        "ground orbital": r"g=m\sqrt{1-\alpha^2}",
        "line": r"k=m\sqrt{1-\alpha^2/4}-g",
        "allowance": r"\eta=180\alpha^3 k",
        "binding": r"|B-(m-g)|\le\eta",
        "binding interval": (r"\frac{m\alpha^2}{2}-\eta\le B\le"
                             r"\frac{m\alpha^2}{2}(1+\alpha^2)+\eta"),
        "line ordering": r"0<k<B",
        "transfer time": r"T=\pi/(\sqrt2\,a)",
        "ground input": r"kP(t)\le W(t)\le k/2000",
        "bare control": r"kP-W\le g-A\le\eta",
        "ground ceiling": r"P\le 1/2000",
        "stored": rf"kP(T)\ge k/{prob.denominator}",
        "work": rf"|W(T)|\le k/{work.denominator}",
        "net": rf"kP(T)-W(T)\ge {net.numerator}k/{net.denominator}",
        "radial power": r"\gamma_n=\sqrt{n^2-\alpha^2}",
        "radial scale": r"d_n=m\alpha/n",
        "small component": r"\beta_n=\frac{\alpha}{n+\gamma_n}",
        "trial energy": r"-\frac{m}{n}(\gamma_n+\frac{2\alpha^2}{\gamma_n})<-m",
        "image norm": r"\frac{\norm{\chi}^2}{8\pi J}=1+b_1^2/3",
        "image numerator": r"-m(1-b_1^2/3)-[\alpha(1+b_1^2/3)+2b_1/3]\frac{d_1}{\gamma_1}",
        "volume": r"V=(2\pi/k)^3",
        "field": r"\sigma=\sqrt{\frac{4\pi\alpha}{kV}}=k\sqrt{\frac{\alpha}{2\pi^2}}",
        "overlap": (r"O_n=\int_0^1(1-\mu^2)^n\int_0^\infty"
                    r"G_n G_{n+1}\cos(kr\mu)\dd r\dd\mu"),
        "shape": r"f_n=\frac{O_n}{\sqrt{Z_n Z_{n+1}}}",
        "optical vertex": r"c_1=a=\sigma\beta_1 f_1",
        "strength": r"\frac{\sigma\alpha}{12}\le a\le\sigma\alpha",
        "line floor": r"\frac{3m\alpha^2}{8}\le k=",
        "line ceiling": r"\le\frac{3m\alpha^2}{8}(1+2\alpha^2)",
        "field ceiling": r"\sigma\le k/40\le m\alpha/10000",
        "high energy conversion": r"\sigma^2\le 3ma/2500",
        "moment floor": r"M(s,3/2)\ge M(3,3/2)/(1+1/30)>11/10",
        "normalization": r"Z_1Z_2\le36 O_1^2",
        "window energy": r"0\le E_N-E\le\frac{3k}{2(N-2)^2}",
        "window vector": r"k\norm{v_N-v}^2\le12(E_N-E)",
        "fixed-time motion": r"N\norm{U_N(t)x-U_L(t)x}^2\le4(R_x+C_x|t|)",
        "motion example": r"C_x=2k",
        "angular trial": r"J_z=N+7/2",
        "escape": r"H+2m\Pi_{\mathcal F}\ge I+m-\epsilon",
        "allowance ceiling": rf"\eta\le k/{limits['eta_over_k_limit'].denominator}",
        "preparations": r"x=(2p,0,0,0), y=(1s,1,0,0), z=(1s,0,0,1)",
        "phase": r"E_*=g+k",
        "comparison x": r"\cos^4(\pi s/2)",
        "comparison y": r"\sin^2(\pi s)/2",
        "comparison z": r"\sin^4(\pi s/2)",
        "hole row": r"D_i-E_*\ge9mh/5",
        "hole drive": r"|f_x|\le13a/500",
        "reverse": r"\frac{3\sigma+27\sigma/60+6a}{2k}\le" + str(limits["reverse"]),
        "full drive": r"|f_y|,\ |f_z|\le71a/1000",
        "combined": rf"[{limits['heavy']}+(5/2)({limits['later']})]a\le2a/9",
        "phase estimate": r"T\le9/(4a)",
        "half time": rf"\ge\frac{{1-{limits['half_error']}}}{{\sqrt2}}\ge\frac12",
        "full time": rf"\ge 1-{limits['full_error']}=\frac12",
        "ground probability": r"1-|c|^2\le8\eta/k=1440\alpha^3",
        "work estimate": r"|W|\le\norm{(H_0-H_1)w}\le 2a\le k/2000",
        "work identity": (rf"kP(T)-W(T)\ge\frac{{k}}{{{prob.denominator}}}"
                          rf"-\frac{{k}}{{{work.denominator}}}=\frac{{{net.numerator}}}"
                          rf"{{{net.denominator}}}k"),
        "percentage": str(pct)+r"\%",
        "ionization": inputs["ionization_eV"]+r"\,\ev",
        "component": inputs["vacuum_wavelength_angstrom"]+r"$~\AA",
        "axial diagonal": r"D'_i=E_z+E_{z-1}+k\le(2m+4k)(i+1)",
        "axial condition": r"\sum_{i\ge0}\frac{\lambda_i^2}{i+1}<\infty",
    }
    for name, formula in expressions.items():
        require(scrub_formula(formula) in manuscript, "missing or altered expression for "+name)
    tokens = math_tokens(source)
    require(len(tokens) == len(NOTATION), "mathematical sections changed")
    for section, (received, expected) in enumerate(zip(tokens, NOTATION)):
        require(received == expected, f"digit, sign or relation changed in section {section}")
    return {"net_work": str(net), "percent": str(pct), "event_rows": events,
            "illustrative_lower_minus_NIST_eV": format(lower_margin, ".12g"),
            "formula_comparisons": len(expressions), "notation_tokens": sum(n for n, _ in tokens)}


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, ArithmeticError) as exc:
        raise SystemExit(f"Numerical comparison failed. {exc}") from exc
