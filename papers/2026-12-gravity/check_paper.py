"""Compare regenerated results with the typeset source of each paper."""
import csv
import hashlib
import os
from pathlib import Path
import re
import sys
from fractions import Fraction as F
from decimal import Decimal, localcontext

from angles import require, MAXIMAL, COLUMNS
from examples import calculate

ROOT = Path(__file__).resolve().parent
AUTHORED = {
    "CurvatureFromOneLightBeam": "b6d843f1385f8a8c2f4e5ec7d15a6ff593dca2fb79fc8461b4f031cb5edb94fd",
    "FourAnglesInGravitonScattering": "a5433ab85dbe54c92d216a4d3464b85ef3d088f90d76c7726c74c6d4cee1d65c",
    "RadiationEntropyAndMessageRecovery": "eff375a71b9c1d7f5b0b09958f308a772ece5c0f4fbef6f6df4231e0283a2040",
    "CountingHorizonStatesAndMeasuringGravity": "d8c84332177c22a76306d1d1ee4aebc58345f0ebfcdd155eb654cc8389531a47"
}
NAMES = ("beam", "cut", "radiation", "area")
BLOCKS = {"beam": ("traffic", "sky", "branch"),
          "cut": ("binomial", "samples", "condition"),
          "radiation": ("cuts", "schedules", "reference"),
          "area": ("scales", "odds", "budget", "heat")}
TAG = "[Calculated]"
MARKED = re.compile(r"^% BEGIN calculated ([a-z-]+)\n(.*?)^% END calculated \1$", re.M | re.S)


def safe_python():
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Use ordinary Python with PYTHONOPTIMIZE unset.")


def csv_bytes(key, table):
    import io
    header, rows = table
    require(rows and all(len(row) == len(header) for row in rows), f"{key}: dimensions")
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["provenance", *header])
    for row in rows:
        writer.writerow([TAG, *row])
    return out.getvalue().encode("utf-8")


def read_sources(root=ROOT):
    return {key: (root/"papers"/paper/"main.tex").read_text(encoding="utf-8")
            for key, paper in zip(NAMES, AUTHORED, strict=True)}


def match(block, expected, reason):
    require(expected in block, reason + ": expected " + repr(expected))


def sequence(rows):
    return ",".join("/".join(map(str, row)) for row in rows)


def tabular(block, header, rows, key):
    require(block.count(r"\begin{tabular}") == 1, key + ": table count")
    before, after = block.split(r"\midrule")
    cells = lambda row: [s.strip().replace("$","") for s in row.split("&")]
    head = before.split(r"\toprule")[1].strip()
    require(head.endswith(r"\\") and cells(head[:-2]) == header, key + ": headings")
    body = after.split(r"\bottomrule")[0].strip()
    require(body.endswith(r"\\"), key + ": unfinished row")
    actual = [cells(row) for row in body[:-2].split(r"\\")]
    expected = [list(map(str, row)) for row in rows]
    require(actual == expected, f"{key}: received {actual}, expected {expected}")


def check_beam(src, b, t):
    traffic = b["traffic"]
    rows = t["traffic"]
    require(len(rows) == 2, "two laboratories")
    match(src, r"q(X_u)=-\tr X_u=-(R_{2323}+R_{3131}+R_{1212})", "spatial sign")
    match(src, r"G(W_\pm)=\pm e\,\ell\otimes\ell", "branch sign")
    for (d,n,energy,density),ordinate,baseline in zip(rows,("0","-.85"),("-.28","-.99"),strict=True):
        require(energy == d and density == d*d, "traffic: normalization")
        height = F(56,100)*energy
        step = F(85,100)/d
        fmt = lambda x: format(float(x), ".2f").rstrip("0").lstrip("0")
        match(traffic, r"\i in {0,...,"+str(n-1)+"}", "pulse count")
        start = "(.4+"+fmt(step)+r"*\i,"+baseline+")"
        match(traffic, start, "spacing")
        match(traffic, r"\i in {0,...,"+str(n-1)+r"} \draw[line width=1.2pt] "+
              start+"--++(0,"+fmt(height)+")", "stroke height")
        match(traffic, "(7.45,"+ordinate+"){$e"+("" if density==1 else "/"+str(density.denominator))+"$}", "density")
    require(len(t["tidal"]) == 5, "basis size")
    require(t["tidal"]==[[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,1,0,0],
                          [0,0,0,0,1,0],[0,0,0,0,0,1]], "tidal basis")
    match(b["sky"], "{0/0/{Difference},4/45/{Rotated difference}}", "polarizations")
    match(b["sky"], "five independent trace-free matrices", "basis dimension")
    for z,pos,neg in t["branches"]:
        require(pos == z and neg == -z and z > 0, "branch data")
    match(b["branch"], "[x=.5cm,y=.5cm,>=Stealth]", "branch scale")
    z,pos,neg = max(t["branches"])
    for sign,side,endpoint in (("","right",pos),("-","left",neg)):
        pair = "("+str(endpoint)+","+str(z)+")"
        match(b["branch"], "(0,0)--"+pair, "branch orientation")
        match(b["branch"], "["+side+"] at "+pair+"{$q="+sign+"z$}", "branch label")


def check_cut(src,b,t):
    match(b["binomial"], "{"+sequence(t["binomial"])+"}", "state multiplicities")
    match(src, "("+",".join(map(str,MAXIMAL))+")", "zero vector of differences")
    match(src, r"$c\in C=\{"+",".join(str(row[2]) for row in t["cut"])+r"\}$", "interpolation")
    match(src, "y="+",".join(row[1] for row in t["cut"]), "sample fractions")
    match(src, "$N=90$", "term count")
    match(src, r"$\eta<10^{-70}$", "moment bound")
    match(src, r"$321\,314\,930\,856<\nu<321\,314\,930\,857$", "inverse norm")
    match(src, r"$\theta=\arccos(1-2y)$", "angle convention")
    match(src, r"Table~2 of Dunbar and Norridge \cite{dn} counts 35 complex","state count source")
    match(src, "scalars, equivalent here to "+str(MAXIMAL[0])+" real scalars.", "real scalar count")
    match(src, r"$-Q_m(p)=-(8-20p+16p^2-2p^3)$", "pure sign and polynomial")
    require(COLUMNS == ((0,0,0,1),(0,0,1,-2),(0,1,-4,2),(1,-6,9,-2)), "spin basis")
    for term in (r"n_0p^3",r"+n_{1/2}p^2(1-2p)",r"+n_1p(1-4p+2p^2)",
                 r"+n_{3/2}(1-6p+9p^2-2p^3)"):
        match(src,term,"spin basis in paper")
    tabular(b["samples"],["r","y","r(r+1)","D_0(y)"],t["cut"],"cut samples")
    lo,hi = t["condition"][0]
    expr = b["condition"].split(r"\[")[1].split(r"\]")[0]
    expr = "".join(expr.replace(r"\,","").split())
    require(expr == str(lo)+r"<\|M\|_\infty\|M^{-1}\|_\infty<"+str(hi)+".",
            "condition interval, endpoints or inequality direction")


def check_radiation(src,b,t):
    rows = t["schedules"]
    pairs = [row[:2] for row in rows]
    match(b["cuts"], "{"+sequence(pairs)+"}", "entropy dots")
    match(b["cuts"], "--".join("("+str(i)+","+str(h)+")" for i,h in pairs), "entropy line")
    labels = ["Product, early ports first","Product, each pair together","Bell pair, early ports first"]
    tabular(b["schedules"], ["Arrivals",*(str(q[0]) for q in rows)],
            [[label,*(q[k] for q in rows)] for k,label in enumerate(labels,1)], "schedules")
    for name, r, o, both, mi in t["reference"]:
        require(mi==r+o-both,"reference entropy")
        end = {"transfer":"Radiation","swap":"Memory"}[name]
        match(b["reference"], "{"+name.title()+"}/{"+end+"}/{"+str(mi)+"}", "reference destination")
    match(b["reference"],r"$I(R:O)=\val$","reference measure")


def check_area(src,b,t):
    def radical(r,s):
        if s == 0:
            return str(r)
        den = s.denominator
        require(s == F(-1,den) and (r*den).denominator == 1, "radical")
        core = str(r*den)+r"-\sqrt{3}"
        return core if den==1 else "("+core+")/"+str(den)
    logs = {2:r"\ln 2", F(5,2):r"\ln(5/2)", 4:r"2\ln 2"}
    odds = [["t="+radical(a,b),radical(r,s),j,logs[w]] for a,b,r,s,j,w in t["odds"]]
    tabular(b["odds"],["Split","x","J(x)","w(t)"],odds,"odds")
    heat = [[label,v,w,r,s,p,f"({u},{q})"] for label,(v,w,r,s,p,u,q) in
            zip(["First description","Shifted by 2"],t["heat"],strict=True)]
    tabular(b["heat"],["","V_0","V_1",r"\rho_0",r"\rho_1","P_0","(u_0,Q_0)"],heat,"heat")
    with localcontext() as ctx:
        ctx.prec = 50
        r = t["slots"][1][0]
        factor = format((Decimal(r.numerator)/r.denominator).sqrt(),".11f")
    match(b["scales"], "6/"+factor+r"/{$2a,\ 2G$}", "patch scale")
    for a,g,n,count,e in t["slots"]:
        require(a==g and n==e==2 and count==4,"binary states")
    require(b["scales"].count("{$0/1$}") == n,"two slots")
    match(b["scales"],"$"+str(e)+r"\ln 2$","area entropy")
    last = t["band"][-1][0]
    match(b["budget"], r"\k in {0,1,...,"+str(last)+"}", "slot range")
    match(b["budget"],r"$\delta=\ln 2$", "bias threshold")
    match(b["budget"],r"$\ln(5/4)$", "bias increment")
    for count,minimum in t["band"]:
        require(F(5,4)**count == minimum, "slope")
    match(b["budget"],r"(\k,.3*\k)", "plotted slope")
    match(b["budget"],"("+str(last)+","+format(last*.3,".1f")+")", "endpoint")
    match(src,r"4G N_\delta\ln\cosh\delta\le\epsilon_w+\epsilon_c.", "thermal bound")


def check(sources, tables):
    results = {key: data[1] for key,data in tables.items()}
    for key,validator in zip(NAMES,[check_beam,check_cut,check_radiation,check_area],strict=True):
        src = sources[key]
        blocks = MARKED.findall(src)
        require([name for name,body in blocks] == [key+"-"+s for s in BLOCKS[key]],
                key+": calculated block list")
        require(src.count(r"\compiled") == len(blocks)+1 and
                all(r"\compiled" in body for name,body in blocks),key+": provenance")
        require(src.count(r"\begin{tabular}") == sum(body.count(r"\begin{tabular}") for _,body in blocks),
                key + ": table outside calculated blocks")
        validator(src, {name.split("-",1)[1]: body for name,body in blocks}, results)
    # Guard every other character, including symbolic proofs and assumed diagrams.
    # This is a transcription safeguard. It does not prove those arguments.
    for key,(name,digest) in zip(NAMES,AUTHORED.items(),strict=True):
        require(hashlib.sha256(sources[key].encode("utf-8")).hexdigest() == digest,
                name+": source differs from the reviewed edition")


def main():
    safe_python()
    require(len(sys.argv)==2,"usage: python3 check_paper.py OUTPUT-CSV-DIRECTORY")
    dest=Path(sys.argv[1])
    tables=calculate()
    for key,table in tables.items():
        require((dest/(key+".csv")).read_bytes()==csv_bytes(key,table), key+": CSV mismatch")
    require({p.stem for p in dest.glob("*.csv")} == set(tables),"unexpected CSV")
    check(read_sources(), tables)
    print(TAG, "Four manuscript sources agree with the regenerated examples.")


if __name__ == "__main__":
    main()
