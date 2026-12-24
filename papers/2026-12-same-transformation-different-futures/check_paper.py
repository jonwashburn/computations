#!/usr/bin/env python3
"""Compare the text of the paper with freshly computed values.

Two kinds of comparison are made. Numbers, tables, plotted points and the
truth values of finite cases are computed first and then compared with the
printed text. General formulas and implications, such as those of Theorems 13
and 15 to 17, are compared with a copy written out here. That second kind
notices a change of the text and is no evidence that the formula is right.
Text that is not listed is not compared.
"""
import argparse
import json
import re
import sys
from fractions import Fraction as Fr
from math import cos, exp, log, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from model import engine as E  # noqa: E402


def squeeze(text):
    text = re.sub(r"(?<!\\)%.*", "", text)
    return re.sub(r"\s+", " ", text)


def tex(x, style="frac"):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    if style == "slash":
        return "%d/%d" % (x.numerator, x.denominator)
    return r"\frac%d%d" % (x.numerator, x.denominator)


def mixed(x):
    x = Fr(x)
    w = x.numerator // x.denominator
    return r"%d%s" % (w, tex(x - w))


def rel(flag, yes, no):
    return yes if flag else no


class Paper:
    def __init__(self, path):
        self.text = squeeze(path.read_text())
        self.done, self.bad = 0, []

    def has(self, what, passage, times=1):
        """The passage occurs exactly `times` times (None: at least once)."""
        n = self.text.count(squeeze(passage))
        ok = n >= 1 if times is None else n == times
        self.done += 1
        if not ok:
            self.bad.append("%s: found %d of %s: %s" % (what, n, times or "1+", passage))

    def true(self, what, ok):
        self.done += 1
        if not ok:
            self.bad.append(what)


def section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", type=Path, default=ROOT / "outputs/results.json")
    ap.add_argument("--paper", type=Path, default=ROOT / "paper/main.tex")
    args = ap.parse_args()
    v = json.loads(args.results.read_text())
    P = Paper(args.paper)
    T = P.text

    # ---- opening
    o = v["opening"]
    X, Y = o["path_X"], o["path_Y"]
    rx, ry = Fr(o["right_after_X"]), Fr(o["right_after_Y"])
    P.has("supply after X", r"It has $%s$ in one case and only two in the other" % mixed(rx))
    P.true("supply after Y is two", ry == 2)
    P.has("withdrawals", r"supplied $%s$ in the first case and $%s$ in the second" % (tex(5 - rx, "slash"), tex(5 - ry)))
    P.has("stores after X", r"After $X$ the two stores contain $(%s,%s)$" % tuple(tex(z, "slash") for z in X[3][2:]))
    P.has("stores after Y", r"After $Y$ they contain $(%s,%s)$" % tuple(tex(z) for z in Y[3][2:]))
    pair = lambda row: "(%s,%s)" % tuple((r"\t" + tex(z)[1:]) if Fr(z).denominator > 1 else tex(z) for z in row[:2])
    P.has("figure 1, first row", r"1.6/X/p/r/q/{%s}/{%s}/%g/deep" % (pair(X[1]), pair(X[2]), float(rx)))
    P.has("figure 1, second row", r".4/Y/q/r/p/{%s}/{%s}/%g/berry" % (pair(Y[1]), pair(Y[2]), float(ry)))
    P.has("figure 1, fourth pulse", r"$%s$ needed for $q$" % tex(E.cost("q")))
    P.true("figure 1, dashed line at the cost of q", abs(8.82 + 1.1 * 3 - 12.12) < 1e-9 and "(12.12,.04)--(12.12,2.04)" in T)
    cap = 1 + ry + Fr(1, 2)
    P.has("bound on the low output", r"intensity $4$ after $X$ and at most $%s$ after $Y$" % tex(cap, "slash"))
    P.has("bound on the low output, drive", r"so $C$ ends at most at $%s$" % tex(cap, "slash"))
    P.true("the smooth pulse respects the bound", 1 < o["fourth_after_Y"] < cap)
    P.has("readout margin", r"absolute error below $%s$ resolves this comparison at threshold $%s$" % (tex((4 - cap) / 2, "slash"), tex((4 + cap) / 2, "slash")))
    P.has("low output with supply error", r"the low output is at most $%s+\eta$ and the high output is still $4$" % tex(cap, "slash"))
    P.has("readout margin with supply error", r"absolute readout error below $%s-\eta/2$" % tex((4 - cap) / 2, "slash"))

    # ---- thresholds and the two conventions
    ends = {}
    for strict in (False, True):
        for w in (E.X, E.Y):
            thr = E.cost(w + "q")
            ends[strict, w] = (thr, E.run(w + "q", right=thr, strict=strict)[0])
    (tx, ax), (ty, ay) = ends[False, E.X], ends[False, E.Y]
    P.has("completion interval", r"$%s%sR%s%s$ under completion" % (tex(tx, "slash"), rel(ax, r"\le ", "<"), rel(ay, "<", r"\le "), tex(ty)))
    (tx, ax), (ty, ay) = ends[True, E.X], ends[True, E.Y]
    P.has("strict interval", r"$%s%sR%s%s$ under strict completion" % (tex(tx, "slash"), rel(ax, r"\le ", "<"), rel(ay, "<", r"\le "), tex(ty)))
    width = ty - tx
    P.has("width and price", r"$%s-%s=%s$ by the initial signal energy $2$ gives $%s$" % (tex(ty), tex(tx, "slash"), tex(width, "slash"), tex(width / 2, "slash")))
    P.true("price of the published stretch", str(width / 2) == v["price"]["price"])
    P.has("threshold sweep", r"gives $%s$ and $%s$ for full gain" % (tex(tx, "slash"), tex(ty)))
    P.has("price formula", r"J(g)=\frac{g+g^{-1}}{2}-1")
    P.has("width law", r"$(T_Y-T_X)/(2h(x))=J(g)$")
    P.has("order of continuations", r"possible at $v'$ exactly when $v\le v'$")
    P.has("completion", r"equivalent to $C(w)\le v$. Strict completion uses $C(w)<v$")

    # ---- histories
    h = v["histories"]
    c0 = Fr(h["costs"]["0"][0])
    lo, step = Fr(6), Fr(h["costs"]["1"][1]) - Fr(h["costs"]["1"][0])
    P.has("cost of the base word", r"The base word costs $3(3/4)+2(3)=%s$" % tex(c0, "slash"))
    nine = step * 4
    quarter = (Fr(h["costs"]["1"][0]) - lo) / step
    ok = all(Fr(c) == lo + nine / 4 ** int(n) * (m + quarter) for n, cs in h["costs"].items() for m, c in enumerate(cs))
    P.true("cost law fits all simulated costs", ok)
    P.has("cost law", r"C_m=%s+\frac%sM\left(m+%s\right),\qquad 6<C_m<15" % (lo, nine, tex(quarter)))
    P.has("combined cost", r"C_m+C_{M-1-k}=%s+\frac%sM\left(m-k-\frac12\right)" % (2 * lo + nine, nine))
    P.has("supply margin", r"\abs{R-21}<\frac{%s}{2M}" % nine)
    P.has("doubled cost", r"2C_m=%s+\frac{%s}{M}\left(m+\frac14\right)" % (2 * lo, 2 * nine))
    P.has("completion rule", r"The appended history completes exactly when $m\le k$, where $H_m$ was the first history")
    P.has("identity rule", r"$W_m W_{M-1-k}$ completes precisely for $m\le k$")
    P.has("letters", r"each using $6n+5$ copies of each letter")
    P.true("letters agree", all(k == 6 * int(n) + 5 for n, k in h["letters"].items()))
    code = r"H_{\varnothing}=X^3Y^2,\qquad H_{js}=Y^j X^{4-j}\,\stepdown\, H_s\,\stepup"
    P.has("recursive word", code)
    P.has("steps", r"\stepdown=prp,\qquad \stepup=qrq")
    P.true("the word in the paper is the word that was run",
           E.H(6, 2) == "qrp" + "prq" * 3 + "prp" + "qrp" * 2 + "prq" * 2 + "prp" + "prq" * 3 + "qrp" * 2 + "qrq" * 2 == h["word_6"])
    spare = 21 - E.sum_cost(6, 6, 2)
    P.has("worked example", r"The first request falls short by $%s$ at nominal supply. The second leaves $%s$" % ((tex(spare, "slash"),) * 2))
    P.true("the example is symmetric", E.sum_cost(6, 5, 2) - 21 == spare)
    P.has("worked digits", r"digits $12$ has value $%d$. To ask whether the value is at most $5$, use digits $%d%d$. To ask whether it is at most $6$, use $%d%d$"
          % ((6,) + E.digits(15 - 5, 2) + E.digits(15 - 6, 2)))
    P.has("figure 3 labels", r"node[midway,below] {$%s$}" % tex(spare, "slash"), 2)
    P.has("figure 3 requests", r"{$C_{10}$}")
    P.has("figure 3 shading", r"\ifnum\m>\k\relax\else \fill[deep] (\k,\m) rectangle ++(1,1)")
    P.has("averaged answers", r"probability $1/2+9/(4M\epsilon)$ at $m=k$ and $1/2-9/(4M\epsilon)$ at $m=k+1$")
    P.has("common intensity error", r"\abs{\delta}<(9/(2M))/(21+9/(2M))")
    P.has("range of identity costs", r"dense in $[12,30]$. With initial right supply $42$")
    nu = float(h["nu_n2"])
    man, ex = ("%.2e" % nu).split("e")
    P.has("stray intensity of the plain echo", r"$\nu\simeq%s\times10^{%d}$ is enough" % (man, int(ex)))
    man, ex = v["histories"]["plain_n2"].split("e")
    P.has("common outer intensity of the plain histories", r"only up to about $%s\times10^{%d}$" % (man, int(ex)))
    P.has("slope error", r"shifts the phase by $%s\pi M\varepsilon/%s$" % tuple(tex(Fr(15, 18), "slash").split("/")))
    P.has("slope accuracy", r"requires $\varepsilon$ below about $1/(%sM)$" % (Fr(1, 18) / Fr(15, 18)) ** -1)
    P.has("gain mismatch at n = 2", r"the first answer changes at $\abs{\varepsilon}\simeq%s$" % h["gain_error"]["2"][0])
    P.true("the two gain errors agree at the printed precision", len(set(h["gain_error"]["2"])) == 1)
    P.has("gain mismatch bound", r"a tolerated mismatch is below $27/(168M-36)$")
    P.has("gain shortfall at the fourth pulse", r"It reaches the midpoint $15/4$ at $\varepsilon\simeq%s\%%$" % h["gain_shortfall"])
    lit = [E.run(w, (Fr(1, 2), Fr(1), Fr(1), Fr(0)), Fr(5), Fr(5)) for w in (E.X, E.Y)]
    P.has("supplies with light at A", "are $(%s,%s)$ after $X$ and $(%s,%s)$ after $Y$" % tuple(tex(z, "slash") for r in lit for z in r[2:4]))
    P.has("next costs with light at A", "$p$ now costs $%s$ at the left and a further $q$ costs $%s$" % (
        tex(-E.step(lit[0][1], Fr(0), Fr(0), "p")[1], "slash"), tex(-E.step(lit[0][1], Fr(0), Fr(0), "q")[2], "slash")))
    P.has("extra transfer", r"return a further $(4^{6n+5}-1)\nu$ from the left store to the right")

    # ---- phase response
    sx, sy = E.slopes(E.X), E.slopes(E.Y)
    f = lambda z: tex(Fr(round(z * 4), 4), "slash")
    P.has("slopes of X", r"$X$ & $(1,A/2)$ & $(0,B/2)$ & $(%s,%s)$ & $%s$" % (f(sx[0]), f(sx[1]), f(-sum(sx))))
    P.has("slopes of Y", r"$Y$ & $(A/2,1)$ & $(2B,0)$ & $(%s,%s)$ & $%s$" % (f(sy[0]), f(sy[1]), f(-sum(sy))))
    sxy, syx = E.slopes(E.X + E.Y), E.slopes(E.Y + E.X)
    P.has("slopes of XY and YX", r"right-angle derivatives $(%s,%s)$ and $(%s,%s)$ respectively" % tuple(map(f, sxy + syx)))
    P.has("work from phase", r"W_i=-\ip{Z}{Y_i}")

    # ---- phase meter
    mid, amp = (E.meter(0) + E.meter(pi / 2)) / 2, (E.meter(0) - E.meter(pi / 2)) / 2
    P.has("meter", r"P(\theta)=4\cos^2\theta+\tfrac14\sin^2\theta =\tfrac{%s}{%s}+\tfrac{%s}{%s}\cos(2\theta)"
          % (Fr(mid).numerator, Fr(mid).denominator, Fr(amp).numerator, Fr(amp).denominator))
    t = 2 * pi / 9
    P.has("fourth pulse settings", r"t=\frac{2\pi}{9},\qquad a=-t(R-3/4)")
    P.true("fourth pulse readings", abs(E.meter(0) - 4) < 1e-12 and abs(E.meter(t * (-3 + .75)) - .25) < 1e-12)
    P.has("fourth pulse energies", r"The predicted energies are $4$ and $1/4$")
    P.has("funded experiment", r"The prediction for $(X,Y)$ is $(4,1/4)$ with the phase control and $(4,4)$ without it")
    P.has("error threshold", r"e<\frac{15}{8}\sin w")
    P.has("threshold angle", r"$w=\max\{0,(1-2\rho)q_*-2b\}$")
    P.has("ceiling at full slope", r"\pi\rho+2b<\pi/2,\qquad e<\tfrac{15}{8}\cos(\pi\rho+2b)")
    P.has("supply table, plain", r"$H_m$ & $21$ & $9/M$ & $15-d/4$")
    P.has("supply table, identity", r"$W_m$ & $42$ & $18/M$ & $30-d/4$")
    P.has("detector ceiling", r"strictly below $(15/8)\cos(7\pi/18)$")
    P.true("detector ceiling value", abs(E.error_ceiling(1e9, 1, 7 / 18) - v["metering"]["ceiling_7_18"]) < 1e-6)

    # ---- table of counts
    names = [r"%d & $%s$ & %d & %d & %d\\" % (k, d, a, b, c) for k, d, a, b, c in v["counts"]["counts"]]
    block = re.sub(r"\s+", "", section(T, r"$k$ & $\delta_k$", r"\bottomrule"))
    P.true("table of counts, in order", block.endswith(re.sub(r"\s+", "", r"\midrule" + "".join(names))))
    last = v["counts"]["counts"][-1]
    P.has("gain bracket", r"give $%d/%d<g<%d/%d$" % (last[2] - 1, v["counts"]["counts"][2][2], last[2], v["counts"]["counts"][2][2] - 1))
    P.has("supply fractions", r"The fractions in the last row estimate $%s$ and $%s$" % (tex(rx / 5, "slash"), tex(ry / 5, "slash")))
    P.has("fraction error", r"Each error is less than $1/%d$" % last[2])
    P.has("two prices", r"the pair prices are $9/8$ and $1/4$")

    # ---- stray light
    P.has("stray light bounds", r"\frac{T}{512 M^2}\ \le\ \eta_*\ \le\ \frac{201600 T}{M^2}")
    P.has("identity tolerance", r"For $\eta=1/(32M^{3/2})$, both histories together")
    P.true("simulated tolerance exceeds the guarantee", all(row[3] >= row[4] for row in v["stray"]["stray"]))
    P.has("shared word", r"T^i_{\varnothing}=X_i^3 Y_h^2,\qquad T^i_{jt}=Y_h^j X_i^{5-j}\,p_i\, T^h_t\,q_i")
    P.has("routes", r"p_A=p,\quad p_D=sps,\qquad q_A=rsqsr,\quad q_D=rqr")
    P.has("routed counts", r"$(6n+5,5n+5,10n+10,8a+12b+10)$")
    P.has("routed block at A", r"$A$ & $(16x,y/4)$ & $15x+(12-9j/4)y$")
    P.has("routed block at D", r"$D$ & $(x,4y)$ & $(18-9j/4)y$")
    good = True
    for j in range(4):
        for port, nxt, out in (("A", lambda x, y: (16 * x, y / 4), lambda x, y: 15 * x + (12 - Fr(9, 4) * j) * y),
                               ("D", lambda x, y: (x, 4 * y), lambda x, y: (18 - Fr(9, 4) * j) * y)):
            xd, yd = E.loops("D")
            w = yd * j + xd * (4 - j) + E.LOWER[port] + E.RAISE["D"] + E.LOWER[port]
            for x, y in ((Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(2, 3), Fr(5, 7))):
                sg, gross = (x, Fr(1), Fr(1), y), Fr(0)
                for ch in w:
                    after = E.step(sg, Fr(0), Fr(0), ch)[0]
                    if ch in "pq":
                        gross += max(Fr(0), after[0] - sg[0]) + max(Fr(0), after[3] - sg[3])
                    sg = after
                good &= (sg[0], sg[3]) == nxt(x, y) and gross == out(x, y)
    P.true("routed blocks move the outer pair as tabulated", good)

    # ---- plotted error ceilings, in units of 15/8, against T d in units of pi/2
    for rho, scale in ((0.0, 90), (0.25, 45)):
        P.has("plotted ceiling at rho = %g" % rho, r"plot (\x,{sin(%d*\x)})" % scale)
        P.true("ceiling at rho = %g matches its plotted formula" % rho, all(
            abs(E.error_ceiling(x * pi / 2, 1.0, rho) / (15 / 8) - sin(scale * x * pi / 180)) < 1e-12 for x in (0, .2, .5, .8, 1)))

    # ---- long tests
    rate = v["visible"]["rates"]
    P.has("pulse count law", r"N_*\,L(D-u)\longrightarrow H\qquad(D\downarrow0)")
    P.has("existence", r"a test exists exactly when $u<D$")
    P.has("exponential count", r"\frac{\exp(M/2)}{2\mathrm e}")
    P.has("exponential count, appendix", r"N_*\sim\frac{\exp(M/2)}{2e}")
    last = v["visible"]["pulse_lower_bounds"][-1]
    P.true("the lower bound approaches the exponential count", abs(last["lower_bound"] / last["leading_order"] - 1) < .01)
    P.has("quadratic response", r"gives $(\log 2)M^2/\kappa$ to leading order")
    P.true("both bounds approach one", all(abs(rate["quadratic"][-1][z] - 1) < .03 for z in ("lower_bound_scaled", "constructed_scaled")))
    P.has("every letter", r"The least total number of letters is asymptotic to $2H/L(D-u)$")
    P.has("smooth response", r"L(d)=K S(2d)")
    P.true("smooth response at a quarter", abs(E.loss(.25) - log(4) / 2) < 1e-12)

    # ---- the optimal curve
    c = v["optimum"]["curve"]
    P.has("critical a", r"has the solution $a\simeq %s$" % c["a_half"])
    P.has("critical intensity", r"y_{\rm crit}\simeq %s\,\beta^2 L(\beta)" % c["y_half"])
    rows = re.findall(r"([\d.]+) & ([\d.]+) & ([\d.]+) & ([\d.]+) & ([\d.]+)\\\\", section(T, r"$a$ & $a t_*$", r"\bottomrule"))
    P.true("table of optima, in order", [list(z) for z in rows] == c["table"])
    pts = re.findall(r"\(([\d.]+),([\d.]+)\)", section(T, "plot coordinates {", "};"))
    P.true("plotted curve", [list(z) for z in pts] == c["figure"])
    one = next(z for z in c["table"] if z[0] == "1.00")
    P.has("plotted optimum", r"(%s,%s)--(7,%s)" % (one[2], one[4][1:], one[4][1:]))
    P.has("curve", r"F(a,t)=\log\frac{a+\exp(t e^{-at})}{a+e^{-at}}")
    P.has("optimal contrast, possible", r"H+\varepsilon\le F_T(\alpha)&\quad\Longrightarrow\quad \text{a test exists within budget, readable at $C$}")
    P.has("optimal contrast, impossible", r"F_T(\alpha)+\varepsilon\le H&\quad\Longrightarrow\quad \text{no test exists within budget}")
    P.has("darkness, possible", r"\sigma\ge H+\varepsilon &\ \Longrightarrow\ \text{a test exists with $Nl<H+\varepsilon$, readable at $C$}")
    P.has("darkness, impossible", r"\sigma\le H-\varepsilon &\ \Longrightarrow\ \text{no test exists, regardless of length}")

    # ---- labels
    P.true("the three provenance labels are defined and used",
           T.count("[Model input / derived bound]") >= 2 and T.count(r"\bound\ ") >= 2 and T.count("[Assumed]") >= 2 and T.count("[Calculated]") >= 2 and T.count(r"\assumed\ ") >= 8)

    for line in P.bad:
        print("MISMATCH", line)
    print("%d of %d passages, formulas and tables agree" % (P.done - len(P.bad), P.done))
    raise SystemExit(1 if P.bad else 0)


if __name__ == "__main__":
    main()
