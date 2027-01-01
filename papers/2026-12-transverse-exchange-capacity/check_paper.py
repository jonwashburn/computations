"""Exact checks of Table 1 and of the arithmetic used in the article."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import os
import re

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Optimized runs are unsupported")

BASE = Path(__file__).resolve().parent
ARTICLE = "0fa90ee7af1334d6eed321f76a845bb7cef40488681fa050503819c97ee7e5bf"


def checked(condition, message):
    if not condition:
        raise ValueError(message)


def calculated(message):
    print("[Calculated]", message)


def exact_bits(ratio):
    """Return log2(ratio) when the ratio is a positive integer power of two."""
    r = Q(ratio)
    checked(r.denominator == 1 and r > 0, "nonpositive or fractional count ratio")
    n = r.numerator
    checked(n & (n - 1) == 0, "not an integral loss in bits")
    return n.bit_length() - 1


def counts(k):
    checked(type(k) is int and k > 0, "group count")
    return 4*k, 2*k, k


def shares(y):
    y = Q(y)
    checked(0 < y < 1, "outside the positive-coefficient model")
    weights = y, Q(1), Q(1)
    return tuple(weights[0] / sum(ws) for ws in (weights[::2], weights))


def turn(p):
    """Keep v squared so that even irrational rotations are evaluated exactly."""
    p = Q(p)
    checked(0 < p < Q(1, 2), "outside the positive-coefficient model")
    return (1-p)-p, 4*p*(1-p)


def limits(reference_pairs, A=1, E=1, B=1):
    """Leading coefficients in powers of epsilon. Log and arctan have slope one at 0."""
    a, e, b = map(Q, (A, E, B))
    checked(type(reference_pairs) is int and reference_pairs in (1, 2), "pair set")
    checked(min(a, e, b) > 0, "positive scales required")
    mixed = ((e+a)**2-e**2-a**2)/b
    angle = 2*mixed
    share = a*a/(b*reference_pairs)
    u_change = -2*share
    u_squared_change = 2*u_change
    capacity = -u_squared_change
    return capacity, angle, angle**2/capacity


def volumes(n, M, d, u):
    """Expand the two volume estimates before the last simplification of (4)."""
    checked(type(n) is int and type(M) is int and min(n, M) > 0, "positive sizes")
    u, d = Q(u), Q(d)
    checked(0 < d < 1 and 0 < u < 1, "probability model")
    m = 2*n
    escape = (1-d*d)**n
    candidate = (u*(1+d))**m
    new_errors = (M-1)*escape
    old_errors = 2*(M*(M-1)//2)*candidate
    inside = (1+d)**m / (M*u**m)
    return (new_errors+old_errors)/M, escape+inside


def compact(s):
    return re.sub(r"\s+", "", s)


def article_checks(source):
    tex = compact(source)

    def require(snippet):
        checked(compact(snippet) in tex, "changed expression " + snippet)

    # Regenerate the entire table, in order, from sizes and assigned geometry.
    sizes = counts(1)
    rows = []
    labels = ["Original", "First restriction", "Second restriction"]
    for i, size in enumerate(sizes):
        area = "na^2" + ("+D" if i == 0 else "")
        count = (str(size) if size != 1 else "") + "K_n"
        loss = exact_bits(Q(sizes[0], size))
        rows.append(rf"{labels[i]} & \({area}\) & \({count}\) & \({loss}\) \\")
    expected = r"\midrule" + "".join(rows) + r"\bottomrule"
    require(expected)
    checked(tex.count(r"\begin{tabular}") == 1, "table inventory")
    require(r"4K_n,2K_n,K_n")
    require(r"K_n=\max\{1,\lfloor M_n/4\rfloor\}")
    require(r"M_n/8\le K_n\le 4K_n\le M_n")
    for remainder in range(4):
        # For M = 4k+r >= 8, k >= 2. Check 8k-M at its minimum.
        checked((8-4)*2-remainder >= 0, "truncation bound")
    low, high = (Q(c, sizes[0]) for c in sizes[1:])
    require(rf"The two restrictions give \({low}\) and \({high}\)")
    require(rf"\(\log 2\) and \({exact_bits(1/high)}\log 2\)")
    for text in (
        r"\frac{P(+\to-)}{P(-\to+)}=\frac{W/N_+}{W/N_-}=\frac{N_-}{N_+}",
        r"\exp(-\sigma D)", r"D=\Area_+-\Area_->0",
        r"u^2+v^2=1", r"F=uX+vS,\qquad H=-vX+uS", r"vF+uH=S",
        r"L=-\log(u^2)=\log(1+v^2/u^2)", r"m=2n",
        r"\sqrt{m+2}/u", r"\Pr(\norm X\le t)=t^m",
        r"0<d<1", r"q=1-d^2", r"r=1+d",
        r"\err\le q^n+M(ur)^{2n}", r"1-\err\le q^n+\frac{(r/u)^{2n}}{M}",
        r"\norm{x-ds}^2=\norm x^2-2d(x,s)+d^2\norm s^2\le 1-d^2",
        r"\norm{uX+vs}^2\le 1+2uvd\le1+d\le r^2",
        r"\Pr(\norm F>r\mid I=i)\le q^n", r"\Pr(\norm H>r\mid I=i)\le q^n",
        r"\norm{t-vF}\le ur", r"t-vF=uH", r"2j(ur)^{2n}",
        r"\dd\mu_n(t)\le j(ur)^{2n}", r"\le u^{-2n}\lambda(D_i)",
        r"e^s(ur)^2<1", r"M_n=\lceil e^{ns}\rceil\le 2e^{ns}",
        r"e^{-R}(r/u)^2<1", r"1\le k\le n", r"L-1/k",
        r"\frac{\log M_n}{n}\le\frac{\log N_n}{n}+\eta",
        r"\frac{\log N_n}{\Area_n}\longrightarrow \sigma=\frac{L}{a^2}",
        r"N_n\le M_nJ_n", r"M_n(1-\err)\le N_nJ_n", r"1-\err\ge1/2",
        r"\log\frac{N_{n+k}}{N_n}-\sigma(\Area_{n+k}-\Area_n)\longrightarrow 0",
        r"(P_{12},P_{13},P_{23})=\frac{(y,1,1)}{2+y}", r"\frac{P_{12}}{P_{23}}=y",
        r"p=y/(1+y)", r"y/(2+y)",
        r"\sqrt{1-p}&\sqrt p\\-\sqrt p&\sqrt{1-p}",
        r"1-2p&2\sqrt{p(1-p)}\\-2\sqrt{p(1-p)}&1-2p",
        r"u=\frac{1-y}{1+y}", r"v=\frac{2\sqrt y}{1+y}", r"L(y)=2\log\frac{1+y}{1-y}",
        r"y=\varepsilon^2 A^2/B", r"=\frac{2\varepsilon EA}{B}",
        r"\theta(\varepsilon)=2\arctan(2\varepsilon EA/B)",
        r"G_{\mathrm N}=c^3/(4\hbar\sigma)",
    ):
        require(text)

    y = Q(1, 2)
    first, second = shares(y)
    require(rf"For \(y={y}\) these probabilities are \({first}\) and \({second}\)")
    for h, argument in enumerate(("y", "y/2"), 1):
        cap, angle, quotient = limits(h)
        require(r"\frac{\theta(\varepsilon)^2}{L("+argument+r")}=\frac{"+str(quotient)+r"E^2}{B}")
        require(r"\("+str(cap)+r"A^2/B\)")
        require(r"\theta(\varepsilon)/\varepsilon\to"+str(angle)+r"EA/B")
    require(r"\frac{a(\varepsilon)^2}{\varepsilon^2}\longrightarrow \frac{"
            + str(limits(1)[0]) + r"A^2}{B\sigma}")
    # Detect all other changes, including prose, extra numbers and precision edits.
    checked(hashlib.sha256(source.encode()).hexdigest() == ARTICLE, "unreviewed article change")


def arithmetic_checks():
    # E||X||^2 = integral from 0 to 1 of m*t^(m+1), for m real dimensions.
    for n in (1, 2, 10, 64):
        m = 2*n
        checked(Q(m, m+2)*(m+2) == m, "normalization")
        for M in (1, 2, 3, 17):
            d, u = Q(1, 5), Q(3, 5)
            a, b = volumes(n, M, d, u)
            q, r = 1-d*d, 1+d
            old = sum(2*j for j in range(1, M))
            checked(old == M*(M-1), "error sum")
            checked(a <= q**n + M*(u*r)**(2*n), "direct")
            checked(b == q**n + (r/u)**(2*n)/M, "converse")
    for y in (Q(1, 1000), Q(1, 2), Q(999, 1000)):
        for h, p in enumerate(shares(y), 1):
            u, v2 = turn(p)
            t = y/h
            checked((u, v2) == ((1-t)/(1+t), 4*t/(1+t)**2), "two passes")
            checked(u*u+v2 == 1 and 1+v2/(u*u) == 1/(u*u), "normalization")
            for a, e, b in [(1, 1, 1), (2, 7, 11), (Q(2, 5), Q(1, 13), 8)]:
                cap, angle, quotient = limits(h, a, e, b)
                checked(cap == Q(4*a*a, b*h), "quadratic coefficient")
                checked(angle == Q(4*e*a, b), "angle slope")
                checked(quotient == Q(4*h*e*e, b), "weak-probe coefficient")


if __name__ == "__main__":
    article_checks((BASE/"main.tex").read_text(encoding="utf-8"))
    arithmetic_checks()
    print("[Assumed] Assigned areas na^2+D and na^2, single output, pair selection and Eq. (13).")
    print("[Model input / derived bound] See Lemma 2, Eqs. (4)-(6), and Sec. 6, Ref. [1] Sec. 7.")
    calculated("Normalized noise and finite volume arithmetic agree at the example inputs.")
    for s in counts(1):
        loss = exact_bits(Q(4, s))
        calculated(f"Table 1: {s} K_n, remaining share {Q(s, 4)}, loss in bits {loss}.")
    for h, p in enumerate(shares(Q(1, 2)), 1):
        cap, angle, ratio = limits(h)
        calculated(f"Reference pairs {h}, share at y=1/2 is {p}. "
                   f"Quadratic capacity coefficient {cap} A^2/B, phase slope {angle} EA/B, "
                   f"quotient {ratio} E^2/B.")
    calculated(f"Conditional area coefficient {limits(1)[0]} A^2/(B sigma).")
    calculated("All manuscript comparisons passed.")
