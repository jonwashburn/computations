"""Compare the printed values and mathematical signs with a fresh calculation.

The numerical checks below are independent of TeX formatting except where
precision, sign or units matter. The formula comparisons detect transcription
changes in the model. They are not proofs of the equations.
"""
import argparse
from decimal import Decimal, ROUND_CEILING, ROUND_HALF_EVEN, localcontext
from pathlib import Path
import re

from model import (C, D, DENSITY, G_REF, G_SD, H, ME, MU_E, TAU_E,
                   compute, mp, require)


def compact(s):
    return "".join(s.split())


def number(value, places, power=0, rounding=ROUND_HALF_EVEN):
    """Round once to the specified decimal place in the specified units."""
    with localcontext() as ctx:
        ctx.prec = 90
        ctx.rounding = rounding
        x = Decimal(mp.nstr(value, 70)).scaleb(-power)
        return format(x, f".{places}f")


def scientific(value, places, power, rounding=ROUND_HALF_EVEN):
    return number(value, places, power, rounding) + r"\times10^{" + str(power) + "}"


def expected_rows(rows):
    return [[str(row["terms"]), number(row["phase"], 12, -23),
             number(row["step"], 10, -35), number(row["gravity"], 10, -11)]
            for row in rows]


def check_table(tex, rows):
    tables = re.findall(r"\\begin\{tabular\}(.*?)\\end\{tabular\}", tex, re.S)
    require(len(tables) == 1, "expected exactly one numerical table")
    heading, body = tables[0].split(r"\midrule")
    require(compact(heading).endswith(compact(
        r"Terms & $10^{23}\Phi^{(K)}$ & $a$ in $10^{-35}\ \mathrm m$"
        r" & $G$ in $10^{-11}\ \Gsi$ \\")), "Table 1 column scales or units")
    data, rest = body.split(r"\bottomrule")
    require(not rest.strip(), "extra data below Table 1")
    found = [[cell.strip() for cell in line.split("&")]
             for line in data.split(r"\\") if line.strip()]
    expected = expected_rows(rows)
    require(len(found) == len(expected), "wrong number of Table 1 rows")
    for i, (actual, want) in enumerate(zip(found, expected), 1):
        require(actual == want, f"Table 1 row {i}, found {actual}, expected {want}")


# The numbered formulae and inequality signs tied to the calculations.
# Compare each statement separately so a display elsewhere cannot mask a change.
FORMULAE = r"""
gate | \binom{u'}{v'}=\frac12\binom{z(u+v)+\bar z(u-v)}{z(u+v)-\bar z(u-v)},\qquad |z|=1.
step | \frac{c\Phi}{a}=\frac{mc^2}{\hbar},\qquad a=\frac{\hbar\Phi}{mc}.
deficit | D=\frac{(2r-\ell)^2-p^2+(2r-p)^2-\ell^2}{2}=-2r(\ell+p-2r).
balance | \exp(-sD)=\exp\left(-\frac{2\pi d^2r^2N}{\hbar c}\right)
update | \boxed{\displaystyle p=2r-\ell-\frac{d^2rN}{Z},\qquad Z=\frac{\hbar c s}{\pi}.}
focus | \Foc:=-\frac{r''}{r}=\frac{N}{Z}.
cross | N=(nq)(\mu q)=q^2 n\mu .
work | 2\mathcal L'(0)=q^2n\rho'(n)=q^2(\rho+P),\qquad P=-\partial_V[V\rho(K/V)]=n\rho'(n)-\rho .
pair | H_K(V)=KMc^2+\frac{K(K-1)}{2}\frac{g}{V},\qquad g=\frac{4\pi\hbar^2a_s}{M}.
finite | n\mu_K=\rho_K+P_K=nMc^2+\frac{K(K-1)g}{V^2}.
gas | \boxed{\displaystyle\Foc(\lambda)=\frac{q(\lambda)^2}{Z}\left[Mc^2n(\lambda)+g n(\lambda)^2\right].}
contrast | \frac{\Foc(2n)-2\Foc(n)}{4\Foc(n)-\Foc(2n)}=\frac{gn}{Mc^2}.
native | -\frac{r''}{r}=2E_\lambda,\qquad 2E_\lambda=|h'|^2-\frac{(h\cdot h')^2}{1+|h|^2}\geq0 .
patch | \mathcal A(f)=\frac{Zf}{4}\left[\xi(\ell^2+p^2-2r^2)-(\ell-r)^2-(p-r)^2\right]+d^2r^2\mathcal L(f).
block | r_{j+2}+r_{j-2}=\big[(2-u)^2-2\big]r_j=\big[2-(4u-u^2)\big]r_j.
shell | \frac{\dd\tau_b}{\dd u}=W(b),\qquad W(r)=\frac{O(r)}{O(R)}=\exp\left(-2\int_r^R yE_r(y)\,\dd y\right).
twoclocks | \mathcal M(R)=2\int_b^R W(y)y^2(S+E_r)\,\dd y,\qquad\frac{\dd\tau_b}{\dd\tau_R}=\frac{W(b)}{\sqrt{1-\mathcal M(R)/R}}.
G | 4\pi G Z=c^4,\qquad G=\frac{c^3}{4\hbar s}=\frac{c^3a^2}{4\hbar\log 2}.
weights | C_k=\frac{k^2-1}{4},\quad\theta_k=\arctan\!\big(\sinh(k\log\varphi)\big),\quad w_k=\exp[-2\pi(8+C_k)] .
estimate | \Phi_e=\sum_{k=1}^{\infty}w_k\theta_k,\qquad\boxed{\displaystyle G_0=\frac{\hbar c}{4m_e^2\log 2}\,\Phi_e^2.}
tail | 0<\Phi_e-\Phi^{(K)}\leq\frac{\pi}{2}\frac{w_{K+1}}{1-\exp[-\pi(2K+3)/2]} .
ratio | \frac{G_M}{G_0}=\left(\frac{\Phi_M/\Phi_e}{M/m_e}\right)^2 .
carrier | T=D^{1/2}SD^{1/2},\qquad D_{ii}=\exp[(32-q_i)\pi/2],\qquad q_i\in\mathbb Z_{\geq0}.
gap | \boxed{\displaystyle \frac{G_{\rm fit}}{G_0}<\frac{2}{3}\quad\text{or}\quad \frac{G_{\rm fit}}{G_0}>\frac{6}{5}.}
gapresponse | \partial_\eta a_s=\frac{M}{\hbar^2}\int_{R_0}^R Xw^2\,\dd y,\qquad\partial_\eta\Foc=\frac{4\pi q^2n^2}{Z}\int_{R_0}^R Xw^2\,\dd y .
mix | H Sv=A u+\sum_{k\geq2}t_k V_k,\qquad\|u\|=\|v\|,\qquad \|V_k\|\leq k^2\|v\|.
"""


def check_formulae(tex):
    expected = dict(line.split(" | ", 1) for line in FORMULAE.strip().splitlines())
    found = re.findall(r"\\begin\{equation\}(.*?)\\label\{eq:([^}]+)\}\s*\\end\{equation\}",
                       tex, re.S)
    require([key for _, key in found] == list(expected), "equation numbering or labels")
    for actual, key in found:
        require(compact(actual) == compact(expected[key]), f"changed equation {key}")


BOUNDS = r"""
$E\geq |B|$
$K\geq1$
$g>0$
$\kappa=2$
$X_i=(1,0,0)$
$X_j=(3,0,0)$
$(12,12,0)$
$5$ and $9$
$13\cdot15-12^2-5\cdot9=6$
$0\leq u\leq4$
$F(b)=1$
$O(R)=2$
$C_3=2$
$w_{k+1}/w_k=\exp[-\pi(2k+1)/2]$
$0<\theta_k<\pi/2$
$K=12$
$G_0/2$
$[0.90,1.06]$
$b>0$
$200\leq R_\mu\leq210$
$3400\leq R_\tau\leq3500$
b^3R_\mu R_\tau=|\det T|=e^{j\pi/2}|\det S|
j=\sum_{i=1}^3(32-q_i)\in\mathbb Z
0.90^3\leq|\det S|\leq1.06^3
$j\leq8$
$e^{j\pi/2}\leq e^{4\pi}<305\,000$
$b^3(200)(3400)<305\,000(1.06)^3$
$b<0.815$
$j\geq9$
$e^{j\pi/2}\geq e^{9\pi/2}>1\,340\,000$
$b^3(210)(3500)>1\,340\,000(0.90)^3$
$b>1.096$
(A-B_2)\|v\|\leq H\|Sv\|\leq(A+B_2)\|v\|
$\sinh(\log\varphi)=1/2$
$\sinh(2\log\varphi)=\sqrt5/2$
$A=\arctan(1/2)>0.44$
$t_2<0.88/106$
$\theta_k<2$
$(3+n)^2\leq12\cdot3^n$
$e^{-\pi(k^2-1)/2}\leq10^{-5}85^{-n}$
\sum_{k\geq3}k^2t_k\leq\frac{24}{100\,000}\sum_{n\geq0}(3/85)^n=\frac{51}{205\,000}
$\delta=51/205\,000$
$t_2\leq B\leq t_2+\delta$
$B_2\leq4t_2+\delta$
$B_2+0.90B\leq4.90t_2+1.90\delta<0.10A$
$B_2-1.06B\leq2.94t_2+\delta<0.06A$
$0.90\|v\|\leq\|Sv\|\leq1.06\|v\|$
"""


def check_text(tex, result):
    tex = re.sub(r"(?<!\\)%[^\n]*", "", tex)
    check_formulae(tex)
    check_table(tex, result["rows"])
    flat = compact(tex)

    def need(token):
        require(compact(token) in flat, "missing or altered expression " + token)

    for entry in BOUNDS.strip().splitlines():
        need(entry)

    forward, backward = result["geometry"]
    def ordinate(i):
        return f"{i/100:.2f}".lstrip("0")
    for start, row in [(r"0/{\ell}/{p}", forward), (r"6.95/{p}/{\ell}", backward)]:
        left, center, right, extrapolated = map(ordinate, row)
        need("/".join([start, left, right, extrapolated]))
        need("(2.35," + center + ")")
    need(r"$c=" + format(C, ",").replace(",", r"\,") + r"\ \mathrm{m\,s^{-1}}$")
    need(r"$h=" + scientific(H, 8, -34) + r"\ \mathrm{J\,s}$")
    need(r"$m_e=" + number(ME, 10, -31) + r"(28)\times10^{-31}\ \mathrm{kg}$")
    need("$" + number(MU_E, 7) + "$ and $" + number(TAU_E, 2) + "$")

    table, direct = result["gases"]
    need("$n=" + scientific(DENSITY, 1, 21) + r"\ \mathrm{m^{-3}}$")
    need(r"$nMc^2\simeq" + scientific(table["atomic"], 2, 11) + r"\ \mathrm{J\,m^{-3}}$")
    need(r"$2P\simeq" + scientific(table["pair"], 2, -7) + r"\ \mathrm{J\,m^{-3}}$")
    need("a contrast of $" + scientific(table["contrast"], 2, -19) + "$")
    need("about $" + scientific(direct["contrast"], 2, -19) + "$")

    final = result["rows"][-1]
    need("$G=" + scientific(final["gravity"], 5, -11) + r"\,\Gsi$")
    need(r"G_0&=" + scientific(final["gravity"], 10, -11) + r"\ \Gsi,")
    need(r"G_{\rm ref}&=" + number(G_REF, 5, -11) + "(" + number(G_SD, 0, -16)
         + r")\times10^{-11}\ \Gsi.")
    need("$a/c=" + scientific(final["tick"], 10, -44) + r"\ \mathrm s$")
    need("$Z=" + scientific(final["stiffness"], 10, 42) + r"\ \mathrm N$")
    need("$" + scientific(final["alpha"], 10, -45) + "$")
    need("less than $" + scientific(final["tail"], 2, -137, ROUND_CEILING) + "$")
    need("80 decimal digits")
    diff = result["comparison"]
    need(number(diff["ppm"], 1) + " parts per million above")
    need("$+" + number(diff["ppm"], 2) + "$ parts per million")
    need("$" + number(diff["sigma"], 2) + "$ of the reference")
    need("below two thirds or above six fifths")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", nargs="?", type=Path,
                        default=Path(__file__).resolve().with_name("main.tex"))
    args = parser.parse_args()
    check_text(args.paper.read_text(encoding="utf8"), compute())
    print("[Calculated] Numerical values, table, figure coordinates and formulae agree.")


if __name__ == "__main__":
    main()
