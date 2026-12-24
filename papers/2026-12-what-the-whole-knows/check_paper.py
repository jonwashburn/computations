"""Read the paper itself. Bind each mathematical display to a finite test.
Deliberately accept a small TeX dialect. An unfamiliar formula requires review.
"""
import ast
from collections import Counter
from fractions import Fraction
from pathlib import Path
import re

from reference import (CASES, PAIRS, T, TRIPLES, TWOS, chart, derive, embed,
                       project, require, square, vector, view)
from semantics import factors, operators, readout, uniform

PAPER = Path(__file__).resolve().parent / "main.tex"
# The tokens specify which operator, indices, quantifiers and tensor factors
# are being tested. The semantics are tested below and in reference.derive().
DISPLAYS = {
    "code": r"(Ev)(a,b,c)=q\,\ind{a+b+c=0}\,v_{b-a}",
    "cycle": r"X\ket{j}=\ket{j+1},\qquad (Xv)_j=v_{j-1}",
    "implements": r"G_p Ev=E Xv\qquad\text{for every }v\in\mathbb C^3",
    "chart": r"(u,w)=(r+j,r-j),\qquad (r,j)=(-u-w,w-u)",
    "quiet": r"G_{AB}Ev=G_{BC}Ev=G_{CA}Ev=EXv",
    "both": r"D G_p R E v=\ket{k_p}_A\otimes\ket f_B\otimes\ket v_C",
    "mark": r"m=a-b-c+1,\qquad j=c-b-1",
    "retained": r"\psi_p(a,b,c)=q\,\ind{m=k_p}\,v_{c-b-1}",
    "decoder": (r"(a,b,c)\xrightarrow{AB}(a+b,b,c)"
                r"\xrightarrow{BC}(a+b,b,c-b-1)"
                r"\xrightarrow{CA}(a+b-(c-b-1),b,c-b-1)"),
    "readout": r"P_i(y\mid K,s)=\sum_{t\in T}|(K s_t)(y)|^2",
    "flat": r"\psi_p(a,b,c)=\tfrac13\,\ind{a-b-c+1=k_p}",
    "impulse": r"\psi_p(a,b,c)=q\,\ind{a+b=k_p}\,\ind{c=b+1}",
    "uniform": r"(G_p s)_t=H_p s_t",
    "slice": r"H_p\ket{t+j,t-j}=\ket{t+j+1,t-j-1}",
}
HEADERS = {
    "shifts": r"Acting pair $p$ & $\Delta a$ & $\Delta b$ & $\Delta c$ & $k_p$",
    "example": r"Acting pair & $b=0$ & $b=1$ & $b=2$ & $a+b$",
}
INLINE = r"""
 T=\T ; 0,1,2 ; v=(v_0,v_1,v_2) ; \mathbb C^3 ; \sum_j |v_j|^2=1 ;
 q=1/\sqrt{3} ; 3q^2=1 ; j=b-a ; (a,a+j,a-j) ; (j,-j,0) ;
 2\times2 ; I\otimes H_p ; -2=1 ; r=t ; b-a,c-b,a-c ; q\ket{t+j,t-j} ;
 w-u=j ; w-u=j+1 ; R\ket{a,b,c}=\ket{-a,b,c} ; -1=2 ;
 \ket f=q\sum_{j\in T}\ket j ; a-b-c=0 ; a=b+c ; b+a=c-b ;
 1+\Delta a-\Delta b-\Delta c=k_p ; \psi_p=G_pREv ; (m,b,j) ;
 2b=-b ; q\,\ind{m=k_p}v_j ; v=f ; d=k_r-k_p ; 1/9 ; v=\ket0 ; c=b+1 ;
 1/3 ; c=0 ; (j,-j,0) ; v=\ket0 ; 0 ; 0 ; 0 ; 1 ; 1 ; 1 ; 1 ; 2 ; 2 ; 2 ; 2
"""


def tokens(s):
    return tuple(re.findall(r"\\[a-zA-Z]+|\\.|\S", s))


def flat(s):
    return re.sub(r"\s+", "", s)


def displays(text):
    pattern = r"\\begin{equation}\\label{eq:(\w+)}(.*?)\\end{equation}"
    blocks = re.findall(pattern, text, re.S)
    require(text.count(r"\begin{equation}") == len(blocks) == len(DISPLAYS)-2,
            "numbered displays")
    plain = re.findall(r"\\\[(.*?)\\\]", text, re.S)
    require(len(plain) == text.count(r"\[") == 2, "unnumbered displays")
    blocks.extend(zip(("uniform", "slice"), plain))
    require(set(dict(blocks)) == set(DISPLAYS), "display labels")
    require(not re.search(r"\\begin{(?:equation\*|align|gather|multline|displaymath|eqnarray)"
                          r"|\$\$|\\display(?:style)?\b", text), "unmapped display")
    parsed = {}
    for name, raw in blocks:
        formula = raw.strip().removesuffix(".")
        require(tokens(formula) == tokens(DISPLAYS[name]), f"display {name} changed")
        parsed[name] = flat(formula)
    return parsed


def coordinate(expression, variables):
    """Only integer addition, subtraction, unary minus and address labels."""
    def value(node):
        if isinstance(node, ast.Name) and node.id in variables:
            return variables[node.id]
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -value(node.operand)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Add):
                return value(node.left) + value(node.right)
            if isinstance(node.op, ast.Sub):
                return value(node.left) - value(node.right)
        raise ValueError("unrecognized address expression")
    return value(ast.parse(expression, mode="eval").body) % 3


def coords(expr, **names):
    return tuple(coordinate(term, names) for term in expr.split(","))


def indicators(formula, count):
    clauses = re.findall(r"\\ind{([^{}]+)}", formula)
    require(len(clauses) == count, "indicator count")
    parsed = []
    for clause in clauses:
        parts = re.split(r"(=|\\neq?)", clause.replace("k_p", "k"))
        require(len(parts) == 3, "indicator comparison")
        parsed.append(parts)

    def holds(**names):
        return all((coordinate(lhs, names) == coordinate(rhs, names)) == (op == "=")
                   for lhs, op, rhs in parsed)
    return holds


def decoder_arrows(formula, model):
    arrows = re.findall(r"\\xrightarrow{([ABC]{2})}(.+?)(?=\\xrightarrow|$)", formula)
    require(len(arrows) == len(model["gates"]) == 3, "three gates")
    current = {x: x for x in TRIPLES}
    for gate, (pair, label) in zip(model["gates"], arrows):
        require(pair in PAIRS, "decoder pair")
        local = {}
        for a, b, c in TRIPLES:
            x = a, b, c
            before = current[x]
            after = coords(label[1:-1], a=a, b=b, c=c)
            spectator, u = project(pair, before)
            other, v = project(pair, after)
            require(spectator == other, "decoder spectator changed")
            require(local.setdefault(u, v) == v, "decoder depends on spectator")
            require(gate[before] == after, "decoder")
            current[x] = after
        require(set(local) == set(local.values()) == set(TWOS), "decoder pair permutation")
    return current


def evaluate(d, model):
    # Read the finite address expressions from the TeX. Compare them to the
    # occupied columns and permutations reconstructed independently from slices.
    fwd, inv = re.findall(r"=\(([^)]+)\)", d["chart"])
    src, dst = re.findall(r"\\ket{([^}]+)}", d["slice"])
    pair_action = {}
    for t, j in TWOS:
        u, w = coords(fwd, r=t, j=j)
        require((u, w) == chart(t, j) == coords(src, t=t, j=j)
                and coords(inv, u=u, w=w) == (t, j), "chart")
        y = coords(dst, t=t, j=j)
        pair_action[u, w] = y
        for pair in PAIRS:
            x = embed(pair, t, (u, w))
            require(model["code"][x] == j, "encoded slice")
            for spectator in T:
                z = embed(pair, spectator, (u, w))
                require(project(pair, model["actions"][pair][z]) == (spectator, y),
                        "uniform or slice")
            # A gate on the unused register cannot populate an empty slice.
            line = [model["code"][embed(pair, s, y)] for s in T]
            require(j not in line and line.count((j+1) % 3) == 1, "unused register")
    uniform(d["uniform"], pair_action, model)
    code = indicators(d["code"], 1)
    retained = indicators(d["retained"], 1)
    flat_support = indicators(d["flat"], 1)
    impulse = indicators(d["impulse"], 2)
    code_j, retained_j = [re.search(r"v_{([^}]+)}", d[name])[1]
                          for name in ("code", "retained")]
    advance = re.search(r"=\\ket{([^}]+)}", d["cycle"])[1]
    source = re.search(r"v_{([^}]+)}", d["cycle"])[1]
    operators(d, [coordinate(source, dict(j=j)) for j in T], model)
    readout(d["readout"], model)
    marker, index = re.findall(r"=([a-z0-9+-]+)", d["mark"])
    decoded = decoder_arrows(d["decoder"], model)
    for x in TRIPLES:
        a, b, c = x
        names = dict(a=a, b=b, c=c)
        def at(expr):
            return coordinate(expr, names)
        col = at(code_j) if code(**names) else None
        require(model["code"][x] == col, "code")
        m, j = at(marker), at(index)
        require(decoded[x] == (m, b, j) and j == at(retained_j), "mark")
        for k, pair in enumerate(PAIRS):
            h = model["paths"][pair]
            cycled = None if col is None else coordinate(source, dict(j=col))
            if col is not None:
                require(coordinate(advance, dict(j=cycled)) == col, "cycle direction")
            require(h[False][0][x] == cycled, "implements or quiet")
            incoming = h[True][0][x]
            values = dict(names, k=k, m=m, j=j)
            require(incoming == (j if retained(**values) else None), "retained predicate")
            require((incoming is not None) == flat_support(**values), "flat predicate")
            require((incoming == 0) == impulse(**values), "impulse")
            require(h[True][-1][x] == (c if a == k else None), "both")
    for actor in PAIRS:
        for observer in PAIRS:
            for name in ["flat", "zero"]:
                s = vector(model["paths"][actor][True][0], CASES[name])
                for mix in (False, True):
                    probs = view(s, observer, mix)
                    require(sum(probs) == 1, "readout")
                    if not mix and name == "flat":
                        require(set(probs) == {Fraction(1, 9)}, "flat readout")
                    if not mix and name == "zero" and observer == "AB":
                        require([str(z) for z in probs if z] == ["1/3"]*3, "impulse weights")


def tables(text, model):
    blocks = re.findall(r"\\begin{table}(.*?)\\end{table}", text, re.S)
    require(len(blocks) == len(HEADERS) == text.count(r"\begin{tabular"), "table count")
    for (name, header), block in zip(HEADERS.items(), blocks):
        require(r"\label{tab:" + name + "}" in block and r"\tagged{Calculated}" in block,
                f"table {name} label")
        if name == "example":
            caption = block.partition(r"\label")[0]
            basis = re.search(r"\$v=\\ket([012])\$", caption)
            weight = re.search(r"\$(\d+/\d+)\$", caption)
            require(basis and weight, "table example caption syntax")
            for row in model[name]:
                cols = model["paths"][row[0]][True][0]
                s = vector(cols, [((j == int(basis[1])), 0) for j in T])
                d = sum(map(square, s.values()))
                for address in row[1:-1]:
                    z = s[tuple(map(int, address))]
                    require(Fraction(square(z), d) == Fraction(weight[1]), "table example caption")
        body = block.split(r"\toprule")[-1].split(r"\bottomrule")[0]
        head, mid, rows = body.partition(r"\midrule")
        require(mid and tokens(head) == tokens(header + r"\\"), f"table {name} header")
        target = "".join("&".join("$"+x+"$" for x in row)+r"\\" for row in model[name])
        require(tokens(rows) == tokens(target), f"table {name} cells or row order")


def diagram(text, model):
    require(text.count(r"\begin{tikzpicture}") == 1, "diagram count")
    body = flat(text.split(r"\begin{tikzpicture}")[1].split(r"\end{tikzpicture}")[0])
    paths = ",".join("/".join([str(i)] + row) for i, row in enumerate(model["diagram"]))
    require(r"\foreach\row/\a/\b/\cin{" + paths + "}" in body, "diagram terms")
    for literal in (r"\foreach\col/\addrin{0/\a,1/\b,2/\c}",
                    r"\foreach\r/\next/\pairname/\actin{0/1/AB/{a\getsa+b},"
                    r"1/2/BC/{c\getsc-b-1},2/3/CA/{a\getsa-c}}",
                    r"$\ket{\addr}$", r"$\act$", r"$\pairname$", r"(s\r\j)--(s\next\j)"):
        require(literal in body, "diagram operations or connections")
    require(model["diagram"][2] == model["diagram"][3] and
            all(x.endswith("0") for x in model["diagram"][3]), "fixed final terms")


def check(text, model):
    require(r"\newcommand{\T}{\mathbb Z/3\mathbb Z}" in text
            and r"\newcommand{\ind}[1]{\mathbf{1}_{\{#1\}}}" in text, "notation")
    body = text.split(r"\begin{document}")[-1].split(r"\begin{thebibliography}")[0]
    require(body.count(r"\tagged{Assumed}") == 3 and body.count(r"\tagged{Calculated}") == 3,
            "provenance")
    d = displays(body)
    tables(body, model)
    diagram(body, model)
    # Cells are bound separately to regenerated values. Count repeated
    # expressions in the prose and captions instead of testing membership.
    prose = re.sub(r"\\begin{tabular\*}.*?\\end{tabular\*}", "", body, flags=re.S)
    actual = [flat(s) for s in re.findall(r"\$([^$]*)\$", prose)]
    inline = Counter(tokens(s) for s in actual)
    expected = Counter(tokens(flat(s)) for s in INLINE.split(";"))
    for term, count in expected.items():
        require(inline[term] == count, "inline occurrence count " + "".join(term))
    for term in actual:
        if re.search("[0-9=]", term):
            require(tokens(term) in expected, "unmapped inline " + term)
    for symbol in (r"\ne", r"\neq", r"\le", r"\ge", r"\lt", r"\gt", "<", ">"):
        require(not any(symbol in group for group in inline), "unmapped comparison")
    require(body.count("27") == 2 and len(model["code"]) == 27, "joint dimension")
    q2 = factors(d, actual, model)
    evaluate(d, model)
    return dict(displays=list(d), tables=list(HEADERS), diagram_rows=len(model["diagram"]),
                inline_expressions=len(expected), inline_occurrences=sum(expected.values()),
                q_squared=str(q2))


if __name__ == "__main__":
    result = check(PAPER.read_text(encoding="utf-8"), derive())
    print("[Calculated]", result)
