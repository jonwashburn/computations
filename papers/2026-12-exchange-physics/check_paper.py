"""Compare regenerated exact results with the mathematical text of this edition."""
import argparse
from pathlib import Path
import re
from fractions import Fraction as Q

from exchange import TAG, PAIRS, calculate, figure, render, require, transform

ROOT = Path(__file__).resolve().parent


def compact(text):
    return "".join(text.split())


def expect(name, actual, expected):
    require(compact(actual) == compact(expected),
            f"{name} mismatch\n  expected {expected!r}\n  found {actual!r}")


def equations(tex, result):
    price = result["prices"]
    forward, reverse = price["basis_gains"]
    coefficient = Q(price["signed_difference_half"]) / (Q(forward) - Q(reverse))
    require(coefficient == Q(1, 2), "D must be half the signed difference")
    half = r"\tfrac" + str(coefficient.numerator) + str(coefficient.denominator)
    actions = r",\\".join(e + "(a,b,c,d)&=" + render(transform(e)[0]) for e in PAIRS)
    numbered = {
        "price": r"\pr(M)=\int_{\lVert v\rVert=1}\lVert Mv\rVert^2\,d\mu(v)-1"
                 r"=\tfrac12\tr(M\adj M)-1.",
        "equivalence": r"\pr(M)=\pr(M^{-1})\quad\Longleftrightarrow\quad|\det M|=1.",
        "j": r"\pr(M)=J(\sigma^2),\qquad J(x)=\tfrac12(x+x^{-1})-1"
             r"=\frac{(x-1)^2}{2x},\quad x>0.",
        "nine": r"\tfrac12(" + forward + "+" + reverse + ")-1=" + price["price"]
                + "=J(" + forward + ").",
        "cone": r"X(t,x,y,z)=\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix},"
                r"\qquad\det X=t^2-x^2-y^2-z^2.",
        "boost": r"\pr(M_\eta)=J(e^\eta)=\cosh\eta-1,\qquad D(e^\eta)="
                 + half + r"(e^\eta-e^{-\eta})=\sinh\eta.",
        "swap": r"uefv\ \sim\ ufev\qquad\text{if } S_e\cap S_f=\varnothing.",
        "ends": r"O_U=2I_U+X_U,\qquad |N_U|\le X_U.",
        "three": r"\begin{aligned}" + actions + r".\end{aligned}",
    }
    matches = re.findall(r"\\begin\{equation\}\s*\\label\{eq:(\w+)\}(.*?)\\end\{equation\}", tex, re.S)
    require(len(matches) == tex.count(r"\begin{equation}") == len(numbered)
            and [key for key, _ in matches] == list(numbered), "equation labels, count or order")
    for key, body in matches:
        expect("eq:" + key, body, numbered[key])
    displays = [
        r"2\bigl(\pr(M)-\pr(M^{-1})\bigr)=(x+y)\bigl(1-(xy)^{-1}\bigr).",
        r"t'+z'=e^\eta(t+z),\qquad t'-z'=e^{-\eta}(t-z).",
        r"U_\omega=\diag(e^{-i\omega/2},e^{i\omega/2}),",
        r"(q\circ r\circ p)(a,b,c,d)=(p\circ r\circ q)(a,b,c,d)=" + result["rows"][1][3] + ".",
    ]
    observed = re.findall(r"\\\[(.*?)\\\]", tex, re.S)
    require(len(observed) == len(displays), "unnumbered display count")
    for i, (a, b) in enumerate(zip(observed, displays), 1):
        expect(f"unnumbered display {i}", a, b)


def prose(tex, result):
    p = result["prices"]
    g, h = p["basis_gains"]
    r1, r2 = result["reads"]["prq"], result["reads"]["qrp"]
    require(r1[1] == r2[1], "probe coincidence")
    number = {3: "three", 4: "four", 6: "six"}
    snippets = [
        number[result["schedules"]] + " schedules with " + number[result["histories"]]
        + " distinct histories but only " + number[result["maps"]] + " linear maps",
        r"Its trace is one, so it is $I/2$",
        r"Write $x\ge y>0$",
        r"$xy=|\det M|^2$",
        r"Set $M=\diag(2,1/2)$. The two basis readings are $" + g + "$ and $" + h + "$",
        r"In three dimensions $\diag(4,1/2,1/2)$ has determinant one.",
        "sums of squared gains are $" + p["forward_3d"] + "$ forward and $" + p["inverse_3d"] + "$ backward",
        r"$0\le s\le1$", r"Both groups have real dimension six.",
        r"$M_\eta=\diag(e^{\eta/2},e^{-\eta/2})$",
        "price and half the signed difference of its two basis readings",
        r"$1+J(e^\eta)+D(e^\eta)=e^\eta$",
        r"factor $e^{i\omega}$. At $\omega=2\pi$ the pair changes sign",
        r"At $4\pi$ the pair itself returns.",
        r"$e=AB$, $f=BC$, $g=CA$",
        r"$B$ reports $e$ before $f$, $C$ reports $f$ before $g$, and $A$ reports $g$ before $e$",
        r"first end of each ordered pair as outgoing and the second as incoming",
        r"$2L$ ends and net count zero",
        "swap has determinant $" + str(p["swap_det"]) + "$ on its pair and price zero",
        r"coefficients of $c$ in the second position are $2$ and $1/2$, distinct from each other and from $1$",
        "Prepare $b=c=1$. A probe of $B$ immediately before $r$ reads $" + r1[0]
        + "$ in $prq$ and $" + r2[0] + "$ in $qrp$. A probe at the end reads $" + r1[1] + "$ in both.",
        r"multiplies the two affected coefficients by $2$ and $1/2$",
    ]
    normalized = compact(tex)
    for snippet in snippets:
        require(compact(snippet) in normalized, "missing or changed statement: " + snippet)


def table(tex, result):
    require(tex.count(r"\begin{table}") == tex.count(r"\begin{tabular}") == 1, "table count")
    require(r"\caption{[Calculated]" in tex and r"\label{tab:histories}" in tex, "table provenance")
    header = re.findall(r"\\toprule(.*?)\\midrule", tex, re.S)
    require(len(header) == 1, "table header count")
    expect("table header", header[0], r"Schedules & $B$ sees & $C$ sees & Final array\\")
    data = re.findall(r"\\midrule(.*?)\\bottomrule", tex, re.S)
    require(len(data) == 1, "table body count")
    rows = [row for row in data[0].split(r"\\") if row.strip()]
    require(len(rows) == result["histories"], "history row count")
    for index, (actual, row) in enumerate(zip(rows, result["rows"]), 1):
        cells = ["$" + value.replace(",", r",\ ") + "$" if i == 0 else "$" + value + "$"
                 for i, value in enumerate(row)]
        expect(f"table row {index}", actual, "&".join(cells))


def diagram(tex):
    require(tex.count(r"\begin{tikzpicture}") == 1, "figure count")
    require(r"{0/{p\,q\,r},4.55/{q\,p\,r},9.1/{p\,r\,q}}" in tex, "figure panels")
    require(r"{A/2.1,B/1.4,C/.7,D/0}" in tex and r"--++(0,.7)" in tex, "figure rows")
    require(r"The encounters are $p=AB$, $q=CD$ and $r=BC$" in tex, "figure supports")
    groups = re.findall(r"\\foreach \\xx/\\yy/\\letter/\\tone in \{([^}]+)\}", tex)
    require(len(groups) == 1, "figure event data")
    bars = [item.strip().split("/") for item in groups[0].split(",")]
    expected = figure()
    require(len(bars) == len(expected), "figure bar count")
    for (x, y, e, color), (panel, step, label, _, X, Y) in zip(bars, expected):
        require((Q(x), Q(y), e, color) == (Q(X), Q(Y), label, "berry" if label == "r" else "deep"),
                f"figure mismatch in {panel}, position {step}")


def check(tex, result):
    equations(tex, result)
    prose(tex, result)
    table(tex, result)
    diagram(tex)


def verify_files(directory, expected):
    require(directory.is_dir() and {p.name for p in directory.iterdir()} == set(expected),
            "missing or unexpected result file")
    for name, body in expected.items():
        path = directory / name
        require(path.is_file() and not path.is_symlink() and path.read_bytes() == body.encode("utf-8"),
                "stale or changed result: " + name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, help="compare a generated results directory byte for byte")
    cli = parser.parse_args()
    result, files = calculate()
    if cli.results:
        verify_files(cli.results, files)
    check((ROOT / "main.tex").read_text(encoding="utf-8"), result)
    print(TAG, "9 numbered equations, 4 other displays, numerical statements, table and figure agree.")
