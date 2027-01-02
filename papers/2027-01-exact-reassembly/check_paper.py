"""Exact arithmetic for Exact Reassembly and Renewal in a Finite Exchange Model."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import re

if not __debug__:
    raise SystemExit("Use an interpreter with assertions enabled")
TEX = Path(__file__).with_name("main.tex")
SHA = "9da2c37d5a43a1e929a327dfa26e70f31986a0672c85acaf039b162c1b0fca92"
I = ((1, 0), (0, 1))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col, strict=True))
                       for col in zip(*b, strict=True)) for row in a)


def trans(a):
    return tuple(zip(*a, strict=True))


def scale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(r, s, strict=True))
                 for r, s in zip(a, b, strict=True))


def det(a):
    (x, y), (z, t) = a
    return x*t-y*z


def inv(a):
    (x, y), (z, t) = a
    return scale(F(1, det(a)), ((t, -y), (-z, x)))


def square(a):
    return mul(a, a)


def block(a):
    return r"\begin{pmatrix}" + r"\\".join("&".join(map(str, r)) for r in a) + r"\end{pmatrix}"


def verify(text, pin=True):
    normalized = "".join(text.split())

    def contains(*parts):
        for part in parts:
            assert "".join(part.split()) in normalized, part

    u0 = ((0, 1), (-1, 0))
    u1 = ((3, 4), (-4, 3))
    denom = 5
    a = ((1, 1), (0, 1))
    b = ((1, 0), (-1, 1))
    g2 = F(2, 3)
    contains(r"\textit{[Assumed]}", r"U_0="+block(u0),
             r"U_1=\frac15"+block(u1), r"A_+=\sqrt{"+str(g2)+"}"+block(a),
             r"A_-=\sqrt{"+str(g2)+"}"+block(b),
             r"\Pr(i,j)=\frac{w_{ij}}{2D}",
             r"\Pr(c=0\mid i,j)=\frac{1}{1+w_{ij}}",
             r"\Pr(c=1\mid i,j)=\frac{w_{ij}}{1+w_{ij}}",
             r"=\frac{\|A_\epsilon H\|^2}{2\|H\|^2}",
             r"=\sum_{\epsilon} A_\epsilon A_\epsilon^\dagger=2I")
    u = scale(F(1, denom), u1)
    for m in u0, u:
        assert det(m) == 1 and mul(trans(m), m) == I
    for m, n in ((a, b), (trans(a), trans(b))):
        assert scale(g2, add(mul(m, trans(m)), mul(n, trans(n)))) == scale(2, I)

    # The order is (2,3). Both signs see exactly the same momentum update.
    r1, r2 = I
    r3 = r1
    rows = (r1, r2, r3)
    total = det(mul(trans(rows), rows))
    group = det((r1, r2))**2
    strength = det((r2, r3))**2
    ordered_paid = F(strength, 2*total)*F(strength, 1+strength)
    out = mul(u, (r2, r3))
    new = det((r1, out[0]))**2
    assert det(mul(trans((r1, *out)), (r1, *out))) == total
    assert ordered_paid > 0
    contains(r"r_1=r_3=(1,0)$, $r_2=(0,1)$", r"H=(0,1,0)^{\mathsf T}",
             r"$T=\{1,2\}$ starts at squared mass $"+str(group)+"$",
             "total squared mass $"+str(total)+"$", "order $(2,3)$",
             "$r_2$ becomes $(" + ",".join(map(str, out[0])) + ")$",
             r"$g=\sqrt{"+str(g2)+r"}$", r"\textit{[Calculated]}")
    table, = re.findall(r"\\midrule(.*?)\\bottomrule", text, re.S)
    result = []
    probs = []
    for sign, matrix in (("+", a), ("-", b)):
        state = mul(matrix, ((1,), (0,)))
        prob = g2*sum(v*v for v, in state)/2
        probs.append(prob)
        # Coefficients of y and z in the third coordinate after factoring out g.
        cy, cz = matrix[1]
        assert cz == 1 and cy in (0, -1)
        coord, plane = ("gz", "z=0") if cy == 0 else ("g(z-y)", "z=y")
        result.append(" & ".join("$"+str(v)+"$" for v in (sign, prob, coord, plane, new)) + r"\\")
    assert sum(probs) == 1
    assert table.strip().splitlines() == result, result

    c = mul(inv(a), b)
    swap = ((0, 1), (1, 0))
    rev = mul(mul(swap, c), swap)
    left, right = square(c), square(inv(rev))
    contains("C_{ij}="+block(c), "C_{ij}^2="+block(left), "C_{ji}^{-2}="+block(right))
    for sigma, m in ((-1, left), (1, right)):
        (x, y), (z, t) = m
        assert y == z == 3*sigma and x == 5 and t == 2 and det(m) == 1
        assert x > abs(y)
        # |q(w)-z/x| <= |det|/(x*(x-|y|)) for |w| <= 1.
        center, radius = F(z, x), F(abs(det(m)), x*(x-abs(y)))
        assert abs(center) > radius and abs(center)+radius < 1
    contains(r"\frac{3\sigma+2z}{5+3\sigma z}-\frac{3\sigma}{5}",
             r"=\frac{|z|}{5|5+3\sigma z|}\le\frac1{"+str(radius.denominator)+"}")
    assert radius == F(1, 10)
    factor = 41
    ratio = F(factor+1, factor-1)
    bound = F(3, 2)
    assert ratio**4 < bound and ratio**3/(factor-1) < 1
    contains(str(factor)+r"\big|\HS{Y}^2-\HS{Z}^2\big|\le",
             "u\\le("+str(ratio)+")v+ke/"+str(factor-1),
             "("+str(ratio)+")^4<"+str(bound), "("+str(ratio)+")^3/40<1",
             r"f(L)\le\tfrac32 f(C^2L)+g_{ij}(L)",
             r"f(C^2L)\le\tfrac32 f(L)+g_{ij}(L)")
    charge = 2*2  # Two occurrences of each sign and twice the loss in (11).
    twice = 2*charge
    gap = twice/(2-bound)
    weight = 2*2*gap  # Average two orders, then require a margin of two.
    contains(r"=2[U(X)-U(X')]", r"g_{ij}(L)="+str(charge)+r"k\big[",
             "+"+str(twice)+r"k\big[2U_{\A}(X)", r"U_{\A}(X)\le"+str(gap)+r"k\big[",
             "B="+str(weight)+"k", r"y=(B-1)m/B",
             r"u+2Bm-(1+2B)y=u+2m-y\ge m", r"\le\frac{B-2}{m}U_{\A}(X)",
             r"\ind\{R\in\A\}\tr X_R\le d\big(m+U_{\A}(X)/m\big)",
             r"\frac{w_{ij}^2}{1+w_{ij}}", r"0<a\le b<D",
             r"C=\max\{1,2^d C_0/\lambda\}",
             r"\E K_q\ge\delta\,\E N_q", r"\Pr(N_q\ge n,\ K_q\le m)\le\frac{m}{\delta n}",
             r"n\Pr(N_q\ge n,K_q\le m)\le \E N'_q\le Cm", r"\delta=1/C")
    assert weight/(2*gap) == 2
    if pin:
        assert hashlib.sha256(text.encode()).hexdigest() == SHA, "Different manuscript"
    return result, ratio, bound-ratio**4, gap, weight


if __name__ == "__main__":
    lines, ratio, slack, gap, weight = verify(TEX.read_bytes().decode())
    print("[Assumed] Exchange law in Section 2")
    print("[Calculated] Table in Section 2.2")
    for line in lines:
        print("[Calculated]", line)
    print("[Calculated] Adjacent factor", ratio, "four-step slack", slack)
    print("[Calculated] Multipliers of k in (12) and B", gap, weight)
    print("[Model input / derived bound] Sections 3 to 7 supply the inequalities and their hypotheses.")
