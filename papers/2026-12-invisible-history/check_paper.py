#!/usr/bin/env python3
"""Compare the calculation with the TeX of The Invisible History, without a PDF build."""
import os
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Use Python without -O or PYTHONOPTIMIZE.")

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from encounters import at_peak, results, rounded
from tables import ASSUMPTIONS, orbit, peak, snapshots, waits, write_tables, verify_tables


class Mismatch(ValueError):
    """A named disagreement between the manuscript and its calculations."""


def expect(name, observed, wanted):
    if observed != wanted:
        raise Mismatch(f"{name} expected {wanted!r}, found {observed!r}")


def series(name, observed, wanted):
    expect(name + " length", len(observed), len(wanted))
    for i, (got, want) in enumerate(zip(observed, wanted), 1):
        expect(f"{name} entry {i}", got, want)


def clean(text):
    """Unify presentation commands, retaining signs, grouping and precision."""
    def ratio(m):
        return m[1].strip("{}") + "/" + m[2].strip("{}")
    text = re.sub(r"\\[dt]?frac\s*(\{\d+\}|\d)\s*(\{\d+\}|\d)", ratio, text)
    text = re.sub(r"\\[dt]frac", r"\\frac", text)
    text = re.sub(r"\\(?:left|right|quad|qquad|displaystyle)\b|\\[,!;: ]", "", text)
    return re.sub(r"\s+|~", "", text).replace(r"\%", "%")


def tex_rows(tabular):
    data = re.sub(r"\\(?:toprule|midrule|bottomrule)\b", "", tabular)
    return [tuple(clean(s).replace("$", "") for s in row.split("&"))
            for row in data.split(r"\\") if "&" in row]


def check_tables(text, r):
    tables = re.findall(r"\\begin\{tabular\}[^\n]*\n(.*?)\\end\{tabular\}", text, re.S)
    expect("table count", len(tables), 3)
    caption = (r"\captionof{table}{\calc\ The left column of probabilities uses all runs. "
               "The right column uses just the runs that begin with two BC contacts. "
               r"The last two rows look ahead until A takes part.}\label{tab:start}")
    after_table = text.split(r"\end{tabular}", 1)[1].split(r"\end{center}", 1)[0]
    expect("table 1 conditioning", clean(after_table), clean(caption))
    names = ("The next pair is AB", "The next pair is AC", "The next pair is BC",
             "A's first partner is B", "A's first partner is C")
    first = [("Event", "Initially", "AftertwoBCcontacts")]
    for i, (name, row) in enumerate(zip(names, snapshots(r))):
        first.append((clean(name), *(str(x) if i < 3 else f"{100*x}%" for x in row)))
    second = [("Missesmodulofour", "Newcoordinates", "Sameprobabilitiesrequire")]
    for n, u, v, condition in orbit():
        second.append((str(n), f"({u},{v})", "Always" if not n else condition))
    third = [("Missesmodulofour", "Initially", "AftertwoBCcontacts")]
    third.extend(tuple(map(str, row)) for row in waits(r))
    for i, expected in enumerate((first, second, third), 1):
        series(f"table {i}", tex_rows(tables[i-1]), expected)
    expect("calculated table captions", len(re.findall(
        r"\\captionof\{table\}\{\\calc\b", text)), 3)


def check_displays(text, r):
    # Compare each complete display rather than searching for fragments.
    labelled = re.findall(r"\\begin\{equation\}\s*\\label\{eq:([^}]+)\}"
                          r"(.*?)\\end\{equation\}", text, re.S)
    equations = {
        "rates": r"d_{ij}=\frac{\det(H_i,H_j)}{\sqrt D},\qquad p_{ij}=|d_{ij}|^2.",
        "mix": r"(H_i,H_j)\longmapsto\frac{1}{\sqrt{2}}\bigl(H_i+\ii H_j,\ H_j+\ii H_i\bigr).",
        "coordinates": r"c=\frac{1-q}{2},\qquad u=\frac{a-b}{2},\qquad v=\Impart(x\operatorname{conj}(y)).",
        "turn": r"(u,v)\longmapsto(v,-u).",
        "marked": r"\Prob(N=n,J=B)=q^n(c+w_n),\qquad\Prob(N=n,J=C)=q^n(c-w_n).",
        "forecast": r"F=\Prob(J=B)=\frac12+\frac{u+qv}{1+q^2}.",
        "two": r"S=a+q(c+v),\qquad F=\frac{S+q^2}{1+q^2}.",
        "interval": r"M=\frac12+\frac{u}{1+q^2},\qquad R=\frac{q\sqrt{ab}}{1+q^2}.",
        "reach": r"q>0,\qquad v\ne0,\qquad u\in\{v,0,-v\}.",
        "bound": r"|F'-F|\le\frac{2q\sqrt{ab}}{1+q^2}\le L(q)=\frac{q(1-q)}{1+q^2}.",
        "tv": (r"D_{\mathrm{partner}}=\frac{q\Delta}{1+q^2},\qquad "
               r"D_{\mathrm{joint}}=\frac{q\Delta}{1-q^2}."),
        "test": r"(S-a-qc)^2\le q^2ab.",
    }
    expect("equation count", text.count(r"\begin{equation}"), len(equations))
    series("equation labels", [key for key, _ in labelled], list(equations))
    for key, actual in labelled:
        expect("equation " + key, clean(actual), clean(equations[key]))

    h = r["h"]
    masses = ",".join(map(str, r["units"]))
    unnumbered = [
        r"x'=\frac{x+\ii y}{\sqrt 2},\qquad y'=\frac{y+\ii x}{\sqrt 2}.",
        r"\Prob(N=n)=q^n(1-q).",
        r"(u+qv)\sum_{k=0}^{\infty}(-q^2)^k=\frac{u+qv}{1+q^2}.",
        r"(\Repart z)^2+v^2=|z|^2=ab.",
        r"\lambda=\frac{\sqrt{ab-(v')^2}+\ii v'}{z}.",
        r"2R\le |f-(M-R)|+|f-(M+R)|.",
        f"(q,u,v)=({h.q},{h.u},{h.v}).",
        r"t=\sqrt{\frac{1-q}{2q}},\qquad D=1+2t^2=\frac{1}{q}.",
        r"\frac r2-L(q)=\frac{(r+2)(q-r)^2}{2(1+q^2)}.",
        (r"\Prob(N\equiv j\bmod 4)=\frac{(1-q)q^j}{1-q^4},\qquad "
         + f"1/{r['denominator']}({masses})" + r"\quad\text{at }" + f"q={h.q}."),
    ]
    blocks = re.findall(r"\\\[(.*?)\\\]", text, re.S)
    series("display", list(map(clean, blocks)), list(map(clean, unnumbered)))


def check_graph(text, r):
    plots = re.findall(r"\\begin\{tikzpicture\}[^\n]*\n(.*?)\\end\{tikzpicture\}", text, re.S)
    expect("figure count", len(plots), 1)
    graph = clean(plots[0])
    # Axis and annotation positions are layout. The scientific marks are
    # generated to exactly the precision at which TikZ draws them.
    q = rounded(r["h"].q, 6).lstrip("0")
    gap = rounded(r["partner"], 1).lstrip("0")
    x = at_peak(lambda t: t, 6).lstrip("0")
    y = at_peak(lambda t: t/2, 6).lstrip("0")
    expected = [
        r"domain=0:1,samples=161]plot(\x,{\x*(1-\x)/(1+\x*\x)})",
        r"\foreach\a/\bin{0/0," + q + "/{$" + str(r["h"].q) + "$},1/1}",
        rf"(0,{gap})node[left]" + "{$" + str(r["partner"]) + "$}"
        + f"--({q},{gap})--({q},0)",
        rf"({x},{y})--({x},0)node[below]" + "{$r$}",
        rf"\fill({q},{gap})circle", rf"\fill({x},{y})circle",
        rf"\draw({x},{y})--", r"node[right]{Maximum$r/2$}",
        r"\draw[fill=white](1,0)circle",
    ]
    for item in expected:
        expect(f"figure {item}", graph.count(item), 1)
    expect("curve count", graph.count("plot("), 1)
    expect("figure caption", text.count(r"\captionof{figure}{\calc"), 1)


def check_text(text, r):
    # Compare the mathematical expressions in prose, preserving order and
    # multiplicity so that a repeated correct value cannot mask a wrong one.
    h, j, k, m, alt = (r[key] for key in ("h", "j", "k", "m", "alt"))
    p = peak()
    sums = ["+".join(map(str, row)) + "=" + str(sum(row)) for row in r["B_units"]]
    sections = re.split(r"\\section\{[^}]*\}", text)
    expect("section count", len(sections)-1, 8)
    inline = [
        [],
        ["H", r"T=H^\dagger H", r"D=\det T>0", "i,j", "ij", "p_{ij}", "D", r"+\ii", "T",
         "x=d_{BA}", "y=d_{CA}", "a=|x|^2", "b=|y|^2", "q=p_{BC}=1-a-b", "T", "q",
         "u", "a=c+u", "b=c-u", "v", "|x'|^2=c+v", "|y'|^2=c-v",
         r"x'\operatorname{conj}(y')=\Repart(x\operatorname{conj}(y))-\ii u", "u=0", "v"],
        ["N", "J", r"0\le q<1", "q=1", "w_n", "u,v,-u,-v", "w_0=u", r"n\ge0",
         "q", "q=0", "n=0", "n",
         "q^n", "w_n", "c", "1/2", "w_{n+2}=-w_n", "S", "a=c+u", "c(1+q)=(1-q^2)/2",
         "S", "(N,J)", "q>0", "v", "q=0", "S"],
        ["c,u,q", "T", "q<1", "a,b,q", "F", "[M-R,M+R]", "T", r"z=x\operatorname{conj}(y)",
         r"|v|\le\sqrt{ab}", "F", r"\lambda", r"H_B^\dagger H_B", "T", "z", r"\lambda z",
         r"z\ne0", "v'", r"(v')^2\le ab", "|z|", "v'", "z=0", "q=0", "f", "R", "M",
         f"M={h.center}", f"R={r['radius']}"],
        ["H", "F", "-v", "q", "u", "-v", r"qv\ne0",
         r"H_A=(1,\ii)", "H_B=(1,0)", "H_C=(0,1)", f"D={r['D']}",
         str(r["one"].a), str(r["one"].b), r"H_B=(0,\ii)", r"H_C=(\ii,0)",
         str(j.a), f"v={j.v}", f"S={h.S}", f"S={j.S}", "F", str(h.F), str(j.F),
         str(r["N_ge_2"]), str(r["one_orientation"]), f"{h.F}-{h.S}={r['tail_B']}",
         str(r["N_ge_2"]), str(r["tail_B"]/r["N_ge_2"]),
         r"(1,1-2\ii)", f"D={r['E']}", f"q={k.q}", f"u=v={k.u}", "F", str(k.F), str(m.F)],
        ["0<q<1", "q", "L(q)", r"(\sqrt 2-1)/2", r"q=\sqrt 2-1",
         r"2\sqrt{ab}\le a+b=1-q", "L(q)", "a=b", "-c", "c",
         "H_B=(1,0)", "H_C=(0,1)", r"H_A=(t,\ii t)", "u=0", "v=-c", "q^2", "v'=c",
         r"r=\sqrt 2-1", "r^2+2r=1", "q=r", f"q={h.q}", "q=1", "(q=r)",
         "1/2-r/4", "1/2+r/4", p["lower_percent"]+"%", p["upper_percent"]+"%",
         p["gap_percentage_points"]],
        ["N", "q", "N", "J", "J", r"\Delta=|v'-v|", "(N,J)", "|F'-F|", "u", "n",
         "n=2k+1", r"q^{2k+1}\Delta", r"k\ge0", r"\Delta\le1-q", "q/(1+q)", "q>0",
         str(r["partner"]), str(r["joint"]), r"\Prob(N=n)", r"j,j+4,j+8,\ldots",
         "j=0,1,2,3", *sums],
        ["u,v,-u,-v", "n", "c+w_n", "c-w_n", "q", "L(q)", r"|u|,|v|\le c", "u,q", "v",
         "2c", r"a\ne b", "q>0", "S", "v=(S-a)/q-c", r"v^2\le ab",
         f"a={k.a}", f"b=q={k.q}", f"c={k.c}", f"S={k.S}", f"v={alt.v}", f"S={alt.S}",
         f"{alt.v**2}>{k.a*k.b}", "q=0", "S=a"],
    ]
    for i, (section, expected) in enumerate(zip(sections[1:], inline), 1):
        fields = re.findall(r"\$(.*?)\$", section, re.S)
        series(f"inline section {i}", list(map(clean, fields)), list(map(clean, expected)))

    bare = re.sub(r"\$.*?\$|\\\[.*?\\\]|\\begin\{equation\}.*?\\end\{equation\}", "", text,
                  flags=re.S)
    literal_numbers = re.findall(r"\d+(?:\.\d+)?%?", bare.replace(r"\%", "%"))
    series("prose numbers", literal_numbers,
           [f"{100*h.F}%", f"{100*j.F}%", str(r["denominator"])])
    words = {9: "nine", 10: "ten", 20: "twenty"}
    for number, units in ((100*r["radius"], "percentage points"),
                          (100*r["partner"], "percentage points"), (r["ratio"], "times")):
        phrase = words[number] + " " + units
        expect("prose " + phrase, " ".join(bare.lower().split()).count(phrase), 1)

    # Bind values to their events and scope. A changed event can otherwise pass
    # with the right number. These are manuscript-specific comparisons.
    claims = {
        "remaining count": "the number of further meetings A will miss",
        "direction": f"the chance that A next meets B rises from {100*h.F}% to {100*j.F}%",
        "unequal rates": ("When BC is possible and AB and AC have different probabilities, "
                          "some classical cycles violate a two-contact bound imposed by the exchange law."),
        "normalization": "the squared moduli of the three determinants sum to $D$", "orientations": "each orientation receives half the pair probability",
        "two-contact event": "A meets B first and does so within two global contacts",
        "radius": f"At equal thirds $M={h.center}$ and $R={r['radius']}$.",
        "return": "the indicated one, two or three misses have positive probability",
        "one miss": f"After one miss the AB and AC probabilities are ${r['one'].a}$ and ${r['one'].b}$.",
        "initial S": f"$S={h.S}$ initially and $S={j.S}$ after two misses",
        "prefix": (f"The probability of at least two initial misses is ${r['N_ge_2']}$, "
                   f"or ${r['one_orientation']}$ for one specified pair of orientations."),
        "tail": ("the chance of starting with two misses and eventually meeting B first is "
                 f"${h.F}-{h.S}={r['tail_B']}$."),
        "division": f"Dividing by ${r['N_ge_2']}$ recovers ${j.F}$ directly.",
        "one-miss shift": f"moves $F$ from ${k.F}$ to ${m.F}$.",
        "open endpoint": "At $q=1$ there is no first encounter.",
        "maximizers": ("The forecasts attaining the largest change at matching rates $(q=r)$ "
                       f"are $1/2-r/4$ and $1/2+r/4$, about ${p['lower_percent']}%$ "
                       f"and ${p['upper_percent']}%$. The difference is about "
                       f"${p['gap_percentage_points']}$ percentage points."),
        "distances": f"the two distances are ${r['partner']}$ and ${r['joint']}$.",
        "units": (f"Of these {r['denominator']} equal units of probability, B receives "
                  f"${sums[0]}$ initially and ${sums[1]}$ after two misses."),
        "classical alternative": (f"The classical cycle also permits $v={alt.v}$, giving $S={alt.S}$. "
                                  f"The determinant law excludes this value because "
                                  f"${alt.v**2}>{k.a*k.b}$."),
        "zero": "At $q=0$ the only value is $S=a$.",
        "interpretation": "Passing the test leaves the classical explanation available.",
    }
    normalized = clean(text)
    for name, phrase in claims.items():
        expect("prose " + name, normalized.count(clean(phrase)), 1)


def compare(source, data):
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    for macro in (r"\newcommand{\ii}{\mathrm{i}}", r"\newcommand{\Impart}{\operatorname{Im}}",
                  r"\newcommand{\Repart}{\operatorname{Re}}", r"\newcommand{\Prob}{\mathbb{P}}",
                  r"\newcommand{\calc}{\textsf{\footnotesize [Calculated]}}",
                  r"\newcommand{\assumed}{\textsf{\footnotesize [Assumed]}}"):
        expect("macro " + macro, source.count(macro), 1)
    body = source.partition(r"\begin{document}")[2].partition(r"\begingroup")[0]
    expect("assumed blocks", body.count(r"\assumed"), 2)
    check_tables(body, data)
    check_displays(body, data)
    check_graph(body, data)
    prose = re.sub(r"\\begin\{(tabular|tikzpicture)\}.*?\\end\{\1\}", "", body, flags=re.S)
    check_text(prose, data)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="also write fresh CSV and JSON files")
    parser.add_argument("--verify-data", type=Path, metavar="DIR",
                        help="also compare the four CSV files and results.json in DIR")
    args = parser.parse_args()
    data = results()
    text = (ROOT / "main.tex").read_text(encoding="utf-8")
    compare(text, data)
    if args.write:
        write_tables(Path.cwd(), data)
        verify_tables(Path.cwd())
    if args.verify_data:
        verify_tables(args.verify_data)
    if args.write or args.verify_data:
        print("[Calculated] All CSV rows, including 602 curve entries, and JSON values agree.")
    print("[Assumed]", ASSUMPTIONS)
    print("[Calculated] All source comparisons passed.")
    print(f"[Calculated] First B probability {data['h'].F} initially, {data['j'].F} after two misses.")
    print(f"[Calculated] Largest shift {peak()['gap_percentage_points']} percentage points, rounded.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(f"Comparison failed. {exc}") from exc
