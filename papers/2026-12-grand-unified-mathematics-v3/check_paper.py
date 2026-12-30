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
from finite import (action_table, field_table, image_table, klein_fibres, require,
                    square_table, threshold, joint_examples)
from triangle import (amplify, direction_tests, dyadic_conversion, euclidean_bound,
                      partial_swaps, reserve, wire_table)

SOURCE_SHA256 = "a97481dd35324271401fddba620b1d6f7ec9b5ad9c2df493db0dbc4d27a90231"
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
    fibres = klein_fibres()
    jumps = [n for n, _, _, size, _ in fibres if n and size > fibres[n-1][3]]
    step = jumps[0]
    bits = (fibres[step][3]-1).bit_length()
    cost, one, pair, capacity = cost_table()
    count, lower = list_recovery()
    width = direction_tests()
    swaps, terms = partial_swaps()
    euclidean_bound()
    reserve()
    amplify(actions)
    dyadic_conversion()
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
    losses, triples = joint_examples()
    expressions = {
        "joint": [r"(d_1,d_2,d_3)=("+csv(losses[:3])+")", r"d_r/6^r=3^{1-r}",
                  r"(1-1/\sqrt2)^2d_r\ \le\ n^r\epsilon_r\ \le\ d_r",
                  r"17\equiv 2^2\pmod {13}", r"13\equiv8^2\pmod {17}",
                  r"(0,1)\) and \((1,1)", r"\lim_{r\to\infty}\epsilon_r^{1/r}=m/n",
                  r"T_X(f,h,k)="+str(triples[0])+r",\qquad T_Y(f',h',k')="+str(triples[1]),
                  r"x_H=m_H-u,\qquad t=n-p\sum_H m_H+pu",
                  r"0\le u\le\min_H m_H,\qquad p\sum_H m_H\le n+pu"],
        "prime actions": [signs, r"(6+2+2+2)/4=3", r"(1-z)^2(1-z^2)^2"],
        "thresholds": [r"B_p(k)=p\prod_{i=1}^k(1+p^i)",
                       r"2n\ge2m\ge|F(-1)|", r"\ge2B_p(d-1)\ge2B_p(k)",
                       "single elements suffice through size " + words[thresholds[0][2]-1],
                       "Pairs suffice through size " + words[thresholds[0][3]-1],
                       f"B_2(1)={thresholds[0][2]}",
                       csv(jumps[:3])+r",\ldots",
                       rf"r^2,s\) is {words[joint[0]]} for \(a=0\) and {words[joint[1]]} for \(a=1"],
        "ambiguity": [r"M=1+\lfloor n/B\rfloor",
                      r"residue modulo \(M\) of \(\lfloor |X^E|/p\rfloor",
                      r"a(n)-a(n-B)", r"hB\le n",
                      rf"n={step}q+b", rf"0\le b<{step}",
                      r"(t,x_1,x_2,x_3,r)=(b+2j,q-j,q-j,q-j,j)",
                      r"0\le j\le q", r"Each quadratic test gives \(b+2q",
                      words[bits].capitalize()+" bit suffices there"],
        "reporting": [r"0<t\le1/(N+1)", r"2\sinh b\,\frac{t^m}{m(m+1)}",
                      r"\le\frac{i}{i+1}\frac{Nt}{1-t}\le\frac{i}{i+1}<1",
                      r"J(x)=\tfrac12(x+x^{-1})-1", r"K(x)=J(x^2)/4",
                      r"R_r(u)=J(re^{-u})-J(e^{-u})"],
        "series": ["("+csv(c)+r",\ldots)" for c in (one, pair)] +
                  [rf"{pair[2]}q\le3h", "least h allowing a nonzero count is " + words[capacity],
                   r"(2i+1)a_{i+1}\le2(i+2)a_{i+2}", r"1,2,1"],
        "triangle": [rf"{width}\le mE", "cost is " + words[single],
                     r"2^{2W_n}=d_A d_B d_C\ge N^3",
                     r"\|Y_N-Z_n\|_F^2\ge\|QY_N\|_F^2\ge N-\sum_i\|P_iY_N\|_F^2\ge N-s_n2^{2W_n/3}",
                     r"u_n\,2^{\lfloor n/k\rfloor}\le C_n",
                     r"s_n^d\le 2^n", r"\log_2 s_n=o(n)",
                     r"2\lfloor n/(2k)\rfloor\le\lfloor n/k\rfloor",
                     r"u_n=\lfloor C_n/R_n\rfloor", r"s_n\le2R_n",
                     r"at least \(a(M+1)\) messages", r"MY(v)+j\big(Y(u)-Y(v)\big)",
                     r"nonnegative integer \(L\)", r"|x|\le2^L", r"2^Lx\in\mathbb Z",
                     r"1/2\in R", r"2^{\lfloor n/d\rfloor}",
                     r"\left|2^n\sum_j g_j-(1+2^{cn}z)\right|\le2^{-cn}",
                     r"2f(1,0)=f(1,1)=1",
                     rf"\liminf_n W_n/n\ge {rate}", r"\boundinput",
                     r"\|L_n\|_F/\sqrt N\longrightarrow0",
                     r"\log_2(1+3\|L_n\|_F/\sqrt N)+b_n/(b_n+q_n)",
                     r"P(Z_n)\le W_n+\tfrac32\log_2 s_n",
                     r"(1-a_n)(3n/2-P(Z_n))\le 3na_n+\tfrac32\log_2 3",
                     r"\frac{W_n}{n}\ge\frac"+theta+r"-\frac{3a_n+3\log_2(3)/(2n)}{1-a_n}-\frac{3\log_2 s_n}{2n}",
                     r"kd^2\le 2^{3k}", r"2k^2-3k\ge n",
                     rf"W_n=k^2+k^2+k(k+1)=3k^2+k\le\tfrac{theta} n+{linear}m+{constant}",
                     f"projections are {swaps[0]} and {swaps[1]}",
                     "all three projections together give " + words[swaps[2]],
                     rf"swap contribute \({terms[0]}\) and \({terms[1]}\)"],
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
        f"{CALC} Unmatched points per side in powers 1 through 4 are {csv(losses)}.",
        f"{CALC} All three transitive two-point auxiliaries give equal orbit profiles.",
        f"{CALC} The sign-line traces are {csv(triples)}. Character inversion recovers all actions through size 30.",
        f"{CALC} The square witnesses at 13 and 17 and the signs at 3 and 5 agree.",
        f"{CALC} The joint square counts are {csv(joint)}.",
        f"{CALC} Recovered {count} lists at t = 1/7. The lower bound on the gap in u is {lower}.",
        f"{CALC} The series begin ({csv(one)}) and ({csv(pair)}). The least capacity is {capacity}.",
        f"{CALC} The one-copy charge is {single}. The upper construction has leading rate {rate}.",
        f"{CALC} The Euclidean bound passed for diagonal sums with trivial wires at N = 2 and 4.",
        f"{CALC} Tested reserve inequalities through n = 30 and repeated messages through M = 6.",
        f"{CALC} Tested half extraction through height 5 and the scalar conversion through n = 30.",
        f"{BOUND} The lower rate uses Arithmetic tensor geometry, Theorem 1.1, (1.1) and Corollary 1.2.",
        f"{CALC} Successive projection coefficients at (01,01,01) are {csv(swaps)}.",
        f"{CALC} The two nonzero contributions to the last coefficient are {terms[0]} and {terms[1]}.",
        f"{CALC} After removing q, the eta product begins {eta_terms(eta)} in v = q^6.",
        f"{CALC} The two signed-reading gaps are {gaps[0]} and {gaps[1]}.",
        f"{CALC} At gain two the strict noise bound is {radius}. Equality permits a tie.",
    ]
    return tables, expressions, notes, fibres


def compare(tex, regenerated):
    """Direct comparison independent of the digest, including row order and signs."""
    tables, expressions, notes, fibres = regenerated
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
    section_eight = body.partition(r"\label{examples:section}")[2].partition(
        r"\label{examples:langlands}")[0]
    ambiguity = body.partition(r"\label{finite:ambiguity}")[2].partition(
        r"\label{criterion:maps}")[0]
    parts = {"triangle": section_eight, "ambiguity": ambiguity}
    missing = [f"{name} mismatch. Expected {fragment}" for name, fragments in expressions.items()
               for fragment in fragments if compact(fragment) not in parts.get(name, body)]
    require(not missing, "\n".join(missing))
    output.extend([f"## {CALC} Supplementary messages for the Klein four-group", "",
                   "Each table lists the three nonidentity counts at fixed size n. "
                   "The final column gives the number of tables at each fibre size. "
                   "The proposed message distinguishes all actions in each fibre.", "",
                   "| n | Actions up to isomorphism | Distinct tables | Minimum alphabet | "
                   "Fibre size × number of tables |", "|---|---|---|---|---|"])
    for n, classes, distinct, M, histogram in fibres:
        pairs = ", ".join(f"{k} × {v}" for k, v in histogram.items())
        output.append(f"| {n} | {classes} | {distinct} | {M} | {pairs} |")
    output.append("")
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
