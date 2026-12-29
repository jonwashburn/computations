"""Compare regenerated tables and numerical expressions with main.tex."""
import hashlib
import os
from pathlib import Path
import re
import sys

if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Run without optimization and unset PYTHONOPTIMIZE.")
sys.dont_write_bytecode = True

from arithmetic import cost_table, cubic_table, list_recovery
from finite import action_table, field_table, image_table, require, square_table, threshold
from triangle import direction_tests, partial_swaps, wire_table

SOURCE_SHA256 = "5bbdd8e0bea87b5bad4e97c12ee31dafc54ad586915208ac575c78c40b31d350"
SOURCE = Path(__file__).with_name("main.tex")
CALC = "[Calculated]"
BOUND = "[Model input / derived bound]"


def compact(value):
    text = str(value).replace(r"\(", "").replace(r"\)", "").replace(r"\ ", "")
    return "".join(text.split())


def extract_tables(tex):
    pattern = r"\\begin\{(tabular|array)\}[^\n]*\n(.*?)\\end\{\1\}"
    for match in re.finditer(pattern, tex, re.DOTALL):
        require(r"\calc" in tex[max(0, match.start()-90):match.start()], "missing table tag")
        data = re.sub(r"\\(?:toprule|midrule|bottomrule|hline)\b", "", match.group(2))
        yield [tuple(compact(cell) for cell in row.split("&"))
               for row in data.split(r"\\") if row.strip()]


def csv(values):
    return ",".join(map(str, values))


def eta_terms(coeff):
    result = str(coeff[0])
    for power, c in enumerate(coeff[1:], 1):
        if c:
            result += "-" if c < 0 else "+"
            result += (str(abs(c)) if abs(c) != 1 else "") + "v"
            if power > 1:
                result += f"^{power}"
    return result


def regenerate():
    actions = action_table()
    thresholds = [(f"B_{p}(k)", *(threshold(p, k) for k in range(4))) for p in (2, 3)]
    square, joint = square_table()
    cost, one, pair, capacity = cost_table()
    count, lower = list_recovery()
    width, swaps = direction_tests(), partial_swaps()
    wires, single, rate, (linear, constant) = wire_table()
    cubic, eta, gaps, radius = cubic_table()

    tables = [
        ("Common fixed points", [("Set", "Size", "Fixed by s", "Fixed by t", "Fixed by both"), *actions]),
        ("First ambiguity", [("Largest tuple length k", *range(4)), *thresholds]),
        ("Dihedral actions", [("", r"\mathbf Z/4", r"\mathbf Z/2"), *square]),
        ("Biquadratic fields", [("Dimension", "Minimum", "One optimal list"), *field_table()]),
        ("Possible images", [("Possible image", "Empty table occurs", "Two entries occur"), *image_table()]),
        ("Cost calibration", [(r"\text{Report}", r"\kappa", r"\beta"), *cost]),
        ("Wire incidence", [(r"\text{site}", "A", "B", "C"), *wires]),
        ("Cubic factors", [("p", "roots mod p", "cycles", "D", "y at r=2",
                            r"(t_p,\epsilon_p)", "E_p(T)/(1-T)"), *cubic]),
    ]
    words = {0: "zero", 1: "one", 2: "two", 5: "five", 29: "twenty-nine"}
    signs = r"s=(1,1)\) and \(t=(0,1)"
    theta = str(rate.numerator)+str(rate.denominator)
    expressions = {
        "prime actions": [signs, r"(6+2+2+2)/4=3", r"(1-z)^2(1-z^2)^2"],
        "thresholds": [r"B_p(k)=p\prod_{i=1}^k(1+p^i)",
                       r"2n\ge2m\ge|F(-1)|", r"\ge2B_p(d-1)\ge2B_p(k)",
                       "single elements suffice through size " + words[thresholds[0][2]-1],
                       "Pairs suffice through size " + words[thresholds[0][3]-1],
                       f"B_2(1)={thresholds[0][2]}",
                       rf"r^2,s\) is {words[joint[0]]} for \(a=0\) and {words[joint[1]]} for \(a=1"],
        "reporting": [r"0<t\le1/(N+1)", r"2\sinh b\,\frac{t^m}{m(m+1)}",
                      r"\le\frac{i}{i+1}\frac{Nt}{1-t}\le\frac{i}{i+1}<1",
                      r"J(x)=\tfrac12(x+x^{-1})-1", r"K(x)=J(x^2)/4",
                      r"R_r(u)=J(re^{-u})-J(e^{-u})"],
        "series": ["("+csv(c)+r",\ldots)" for c in (one, pair)] +
                  [rf"{pair[2]}q\le3h", "least h allowing a nonzero count is " + words[capacity],
                   r"(2i+1)a_{i+1}\le2(i+2)a_{i+2}", r"1,2,1"],
        "triangle": [rf"{width}\le mE", "cost is " + words[single],
                     rf"\liminf_n W_n/n\ge {rate}", r"\boundinput",
                     r"(1-a_n)(3n/2-P(Z_n))\le 3na_n+\tfrac32\log_2 3",
                     r"\frac{W_n}{n}\ge\frac"+theta+r"-\frac{3a_n+3\log_2(3)/(2n)}{1-a_n}-\frac{3\log_2 s_n}{2n}",
                     r"kd^2\le 2^{3k}", r"2k^2-3k\ge n",
                     rf"W_n=k^2+k^2+k(k+1)=3k^2+k\le\tfrac{theta} n+{linear}m+{constant}",
                     f"projections are {swaps[0]} and {swaps[1]}",
                     "all three projections together give " + words[swaps[2]]],
        "cubic": [r"-108=36(-3)", r"J(rD)-J(D)=\frac{r-1}{2}\left(D-\frac1{rD}\right)",
                  "adjacent gap on " + csv(row[3] for row in cubic),
                  "the threshold is " + str(radius),
                  r"2^{-3}\) suffices, whereas \(2^{-2}\) does not",
                  r"(r-1)/(2\cdot3^n)", r"at least \(4/9\) differing by at most \(2\cdot3^{-\lfloor n/2\rfloor}",
                  r"f(z)=q\big("+eta_terms(eta)+r"+O(v^6)\big)",
                  rf"a_{{31}}={eta[5]},\ a_5=0,\ a_7={eta[1]}",
                  r"N_2-1=a_p^2-2\epsilon_p", r"a_{p^2}=a_p^2-\epsilon_p"],
    }
    notes = [
        f"{CALC} The joint square counts are {csv(joint)}.",
        f"{CALC} Recovered {count} lists at t = 1/7. The lower bound on the gap in u is {lower}.",
        f"{CALC} The series begin ({csv(one)}) and ({csv(pair)}). The least capacity is {capacity}.",
        f"{CALC} The one-copy charge is {single}. The upper construction has leading rate {rate}.",
        f"{BOUND} The lower rate uses Arithmetic tensor geometry, Theorem 1.1, (1.1) and Corollary 1.2.",
        f"{CALC} Successive projection coefficients at (01,01,01) are {csv(swaps)}.",
        f"{CALC} After removing q, the eta product begins {eta_terms(eta)} in v = q^6.",
        f"{CALC} The two signed-reading gaps are {gaps[0]} and {gaps[1]}.",
        f"{CALC} At gain two the strict noise bound is {radius}. Equality permits a tie.",
    ]
    return tables, expressions, notes


def compare(tex, regenerated):
    """Direct comparison independent of the digest, including row order and signs."""
    tables, expressions, notes = regenerated
    actual = list(extract_tables(tex))
    require(len(actual) == len(tables), f"found {len(actual)} tables, expected {len(tables)}")
    output = ["# A Grand Unified Theory of Mathematics", ""]
    for (name, expected), rows in zip(tables, actual):
        require(len(rows) == len(expected), f"{name} has the wrong number of rows")
        output.extend([f"## {CALC} {name}", ""])
        for i, (values, raw) in enumerate(zip(expected, rows), 1):
            want = tuple(map(compact, values))
            require(raw == want, f"{name}, row {i}. Expected {want}, found {raw}")
            output.append("| " + " | ".join(map(str, values)) + " |")
            if i == 1:
                output.append("|" + "---|"*len(values))
        output.append("")
    body = compact(tex.split(r"\begin{thebibliography}")[0])
    missing = [f"{name} mismatch. Expected {fragment}" for name, fragments in expressions.items()
               for fragment in fragments if compact(fragment) not in body]
    require(not missing, "\n".join(missing))
    return "\n".join(output + ["## Numerical margins", ""] + ["* "+note for note in notes]) + "\n"


def verify(raw):
    report = compare(raw.decode("utf-8"), regenerate())
    require(hashlib.sha256(raw).hexdigest() == SOURCE_SHA256,
            "main.tex differs from the release, including prose or symbolic formulas")
    return report


if __name__ == "__main__":
    try:
        print(verify(SOURCE.read_bytes()), end="")
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Verification failed. {exc}")
