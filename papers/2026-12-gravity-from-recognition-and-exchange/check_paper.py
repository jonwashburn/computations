"""Recalculate the examples and compare the released TeX at printed precision."""
from fractions import Fraction as Q
from math import pi, sin, cos, exp, sqrt, sinh, isfinite
from pathlib import Path
import hashlib
import matter
import scale

if not __debug__:
    raise RuntimeError("Use ordinary Python with assertions enabled")

def contacts(tex):
    assert r"a'=(3/5,4/5)" in tex and r"b'=(-4/5,3/5)" in tex
    c = (1, 0)
    for title, a, b in [("Before",(1,0),(0,1)),
                         ("After",(Q(3,5),Q(4,5)),(-Q(4,5),Q(3,5)))]:
        dets = [(x[0]*y[1]-x[1]*y[0])**2 for x,y in [(a,b),(a,c),(b,c)]]
        assert sum(dets) == 2
        p = [Q(x,2) for x in dets]
        row = [title]+[r"\("+str(x)+r"\)" for x in p+[sum(p[1:])]]
        assert (" & ".join(row)+r"\\") in " ".join(tex.split())
        print("[Calculated] Section 2.3", title, *p, sum(p[1:]))

def shell(eps,n=125000):
    if not (isfinite(eps) and 0 <= eps <= 1 and n >= 100):
        raise ValueError("outside the profile or resolution range")
    # Descend the actual front. q=r*E and m=2*r^2*(S+E).
    tau, mass, prev_q, prev_m = 0.,0.,0.,0.
    for i in range(1,n+1):
        r = 2-i/n
        psi = eps*sin(pi*(r-1))**2
        E = (eps*pi*sin(2*pi*(r-1)))**2/2
        S = 2*sinh(psi/2)**2
        q = r*E
        tau += (q+prev_q)/n
        m = 2*exp(-tau)*r*r*(S+E)
        mass += (prev_m+m)/(2*n)
        prev_q,prev_m = q,m
    W = exp(-tau)
    assert abs(W-exp(-3*pi*pi*eps**2/4)) < 2e-10
    if not 0 <= mass < 2:
        raise ValueError("outer receiver is not timelike")
    return W,mass,W/sqrt(1-mass/2)

def clocks(tex):
    assert r"\exp\left[-2\int_r^R q E(q)\,dq\right]" in tex
    assert r"\frac{W(a)}{\sqrt{1-\mu(R)/R}}" in tex
    table = tex.split(r"\label{tab:clock}",1)[1].split(r"\bottomrule",1)[0]
    rows = []
    for e in (.05,.10):
        v = shell(e)
        assert max(abs(a-b) for a,b in zip(v,shell(e,62500))) < 2e-10
        row = " & ".join([format(e,".2f")]+[format(x,".8f") for x in v])+r"\\"
        rows.append(row)
        print("[Calculated] Section 5.5", row)
    assert "\n".join(rows) in table

def modes(tex):
    # Exact polynomial arithmetic on 0 <= t <= 1.
    def norm(p):
        return sum(Q(a*b,i+j+1) for i,a in enumerate(p) for j,b in enumerate(p))
    poly=[0,0,1,-2,1]
    deriv=[i*x for i,x in enumerate(poly)][1:]
    trial = norm(deriv)-13*norm(poly)
    assert trial == -Q(1,630)
    assert 32*13 == 416 and 16*416 == 6656
    for t in (r"R=416 n^2/(gM)",r"0\le\nu_*-\nu\le(gM)^2/(6656 n^2)",r"\psi'^2-13\psi^2)\,dt=-1/630"):
        assert t in tex, t
    print("[Calculated] Section 5.9 trial integral",trial)

def check(tex):
    contacts(tex)
    matter.check(tex)
    clocks(tex)
    modes(tex)
    scale.check(tex)
    assert r"1.74\pm0.05" in tex and r"-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst}" in tex
    print("[Model input / derived bound] Section 8.6 arrival offset and differential acceleration quoted from GW170817 and MICROSCOPE")
    digest=hashlib.sha256(tex.encode()).hexdigest()
    assert digest==Path(__file__).with_name("source.sha256").read_text().strip(), "TeX differs from the audited edition"

if __name__=="__main__":
    check(Path(__file__).with_name("main.tex").read_text())
