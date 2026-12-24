"""Compare the manuscript with a newly evaluated model. No cached inputs."""
import csv
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
import random
import re

if not __debug__ or os.environ.get("PYTHONOPTIMIZE") not in (None, "", "0"):
    raise SystemExit("Use Python without optimization.")
import model as m

ROOT = Path(__file__).resolve().parent
TEX_SHA256 = "ff08e47bce34bc87cb40e96dafe20f4bc9a0273b14cf67a4ce475f44e8df8f6c"
TAG = "[Calculated]"


def require(value, where):
    if not value:
        raise ValueError("Manuscript or calculation mismatch at "+where)


def compact(text):
    return re.sub(r"\s+", "", text.replace("\\ ", ""))


def simple(a):
    if not a.i:
        return str(a.r)
    return (str(a.r) if a.r else "")+("+" if a.r and a.i > 0 else "")+("-" if a.i < 0 else "")+("" if abs(a.i)==1 else str(abs(a.i)))+"i"


def eqs(tex):
    pairs = re.findall(r"\\begin\{equation\}\\label\{eq:([A-Za-z]+)\}(.*?)\\end\{equation\}", tex, re.S)
    pairs += [(key,body) for body,key in re.findall(r"\\begin\{align\}(.*?)\\label\{eq:([A-Za-z]+)\}\s*\\end\{align\}",tex,re.S)]
    require(len(pairs)==18 and len(dict(pairs))==18, "numbered equations")
    return {k:compact(v) for k,v in pairs}


def figures(tables):
    a,b = tables["A"], tables["B"]
    yield ["Fig1","up",a["positions"][1]["0,0,1"],b["positions"][1]["0,0,1"]]
    for key in ("tip","home"):
        yield ["Fig1",key,a[key],b[key]]
    for x,y in ((1,0),(0,1),(-1,0)):
        z=m.G(x,y)
        # Two arrows of unit length. Also return signed endpoints.
        yield ["Fig2",simple(z),simple(1+z),str((1+z).sq())]
    for key,z in m.RULES.items():
        direct=m.turn(z)[4][4]
        yield ["Fig3",key,simple(direct),str(direct.sq())]
    for item in a["squares"]:
        path=item[0]
        if path[-1]==4:
            yield ["Fig4"," ".join(map(str,path)),",".join(item[1]),"A before division by sqrt(6)"]
    for key in ("A","B","conjugate"):
        for path,term in tables[key]["three_routes"].items():
            yield ["Fig5",key+" "+path,",".join(term),tables[key]["side"]]
    for key in ("A","B","conjugate"):
        yield ["Table1",key,*tables[key]["same_spin_factors"]]


def check(tex, data, *, lock=True):
    """Run the numerical comparisons before applying the exact edition lock."""
    r=data["rules"]
    a,b,c=r["A"],r["B"],r["conjugate"]
    one=a["positions"][1]
    p=F(one["0,0,1"])
    straight=[F(x["straight"]) for x in (a,b)]
    tip=[F(x["tip"]) for x in (a,b)]
    home=[F(x["home"]) for x in (a,b)]
    require(p==m.P[4][4].r and p==F(1,3) and set(one.values())=={"1/3","1/6"}, "launch")
    require((b["tip"],b["home"])==(c["tip"],c["home"]), "conjugate phases")
    require([p*q for q in straight]==tip and tip[1]/tip[0]==5 and home[0]/home[1]==8, "detector ratios")
    require((1-straight[0])/(1-straight[1])==2 and 2**3==8, "squares")
    require("five times as much probability to a particular site on step two" in tex and
            "eight times as much back to the origin on step four" in tex and
            "Three doublings give a factor of eight" in tex, "ratio text")
    require(len(re.findall(r"\\begin\{tabular\}",tex))==1, "table count")
    wanted=["Half-turn ($-1$)", "Quarter-turn ($i$)", "Opposite quarter-turn ($-i$)"]
    rows=[u.strip() for u in tex.split(r"\midrule")[1].split(r"\bottomrule")[0].split(r"\\") if u.strip()]
    table=[[v.strip() for v in row.split("&")] for row in rows]
    require(table==[[name,*rule["same_spin_factors"]] for name,rule in zip(wanted,(a,b,c))], "Table 1")
    require(r"Turn & $+y$ spin & $-y$ spin" in tex and r"\calc\ \textbf{Table 1.}" in tex, "Table 1 header")
    require(r"$m\gamma^2\kappa^2h^4/81$" in tex, "Table 1 normalization")
    ratios=[("$1$" if i==j else "$"+i+"/"+j+"$")
            for i,j in (t["same_spin_factors"] for t in (a,b,c))]
    require(re.findall(r"the ratios tend to ([^.]+)\.",tex)==
            [ratios[0]+", "+ratios[1]+" and "+ratios[2]], "Table 1 ratios")
    require("sixteen" in tex and 2**4==16, "short-tick scaling")

    figs=re.findall(r"\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}",tex,re.S)
    require(len(figs)==5, "figure count")
    plotted=re.findall(r"[\d.]+/\{(\d+/\d+)\}/\{(\d+/\d+)\}",figs[0])
    require(plotted==[(x,y) for fig,_,x,y in figures(r) if fig=="Fig1"], "Figure 1 values")
    require(all(figs[0].count(r"7.20*"+v)==1 for v in (r"\a",r"\b")), "Figure 1 common scale")
    require([int(q[3]) for q in figures(r) if q[0]=="Fig2"]==[4,2,0], "Figure 2 arrow sums")
    require(r"Together" in figs[1] and "Opposed" in figs[1], "Figure 2 order")
    require(r"$(-1/3)^2$" in figs[2] and r"$(1/3)^2+(2/3)^2$" in figs[2], "Figure 3 geometry")
    require(re.findall(r"\$=(\d+/\d+)\$",figs[2])==list(map(str,straight)), "Figure 3 values")
    for x,y in (tip,home, [1-v for v in straight]):
        require(all("$"+str(v)+"$" in tex for v in (x,y)), "position fractions")
    paths=[p for p,v in a["squares"] if p[-1]==4]
    labels=re.findall(r"[\d.]+/\{([+-][xy])\}",figs[3])
    require(labels==[("+x","-x","+y","-y")[path[0]] for path in paths], "Figure 4 order")
    require(len(paths)==4 and all(t==[t[0],5,t[0]^1,4] for t in paths), "Figure 4 paths")
    require(re.findall(r"/\{([xy]{3})\}/\{([avu]{2})\}",figs[4])==
            [("xxy","av"),("xyx","vu"),("yxx","ua")], "Figure 5 routes")
    require(r"\frac{(1-c)(10+8c-3s)}{486}" in tex and
            r"\frac{|u(a+v)|^2+|av|^2}{6}" in tex, "side probability")
    require(("$%s$ for $i$ and $%s$ for $-i$"%(b["side"],c["side"])) in tex and
            F(c["side"])-F(b["side"])==F(1,81), "side reading")
    require(r"$(1-\cos\theta)|\sin\theta|/81$" in tex and
            r"$|\theta|^3/162$" in tex and "one eighth of the gap" in tex and
            all(abs(m.side(z)[0]-m.side(z.bar())[0])==F((1-z.r)*abs(z.i),81)
                for z in (m.G(*map(F,row["phase"])) for row in r.values())), "side sensitivity")

    eq=eqs(tex)
    matrix=r"\\".join("&".join(simple(v) for v in row) for row in m.B)
    require(r"W=\frac{1}{\sqrt{6}}\begin{pmatrix}"+matrix+r"\end{pmatrix}" in eq["W"], "preparation")
    require(r"\begin{pmatrix}a_z&a_x-ia_y\\a_x+ia_y&-a_z\end{pmatrix}" in eq["W"], "spin matrices")
    require(r"\frac{\id+\ssmd}{6}" in eq["effects"], "row effects")
    require(r"C_z=P+zQ" in eq["step"] and r"(C_z\Psi_j(x))_d" in eq["step"], "step")
    require(r"\sum_{j=1}^{3}" in eq["minimum"] and r"r\ge6" in compact(tex), "dimension bound")
    low,high=F(a["straight"]),F(r["straight"]["straight"])
    A,B=9*(high+low)/2,9*(high-low)/2
    require((A,B,low)==(5,4,F(1,9)), "straight coefficients")
    require(eq["straight"]==r"r(z)=\frac{5+4\operatorname{Re}z}{9}\ge\frac19.", "straight lower bound")
    require(r"\Pr(X_4=0)=\frac{|1-z|^6}{729}."==eq["square"], "four-step formula")
    require(r"\sqrt{n_k+1}\,\gamma_kJ(q_k,\varepsilon_k)" in eq["rate"], "occupation factor")
    require(r"U_h=e^{-ihA(K)}C_z" in eq["joint"], "joint step")
    require(r"W\dgV(a)W=\frac{\ssma}{3},\qquadW\dgV(a)^2W=\frac{|a|^2}{3}\id."==eq["speed"], "moment factors")
    require(data["speed"]==str(p) and r"$\pm|p|/3$" in compact(tex), "speed")
    require(r"\longrightarrowWe^{-itG}" in eq["limit"] and r"$z\ne1$" in compact(tex), "fixed phase limit")
    require(r"-ih(1+z)QAWv+O(h^2)" in eq["missing"] and r"\ge\frac{2|p_n|^2}{9}" in eq["missing"]
            and p-p*p==F(2,9), "two-step bound")
    require(r"\le\normq_\infty\,\norm\varepsilon_\infty\,\frac{\ell^2}{h}" in compact(tex), "sampled path bound")
    require(r"V(p)-V(p-q)=V(q)" in eq["long"] and r"+ibV(q\times\varepsilon)" in eq["curl"], "response")
    require(r"\frac{m\gamma^2}{9}(1-b\kappa)^2" in eq["flip"] and
            r"\frac{m\gamma^2}{9}(1+b\kappa)^2" in eq["flip"] and data["flip"]["1"]==["0","4/9"], "spin flip")
    for s in (1,-1):
        offset=(m.same_spin(m.G(1),s)+m.same_spin(m.G(-1),s))/2
        require((offset,m.same_spin(m.G(1),s)-offset,m.same_spin(m.I,s)-offset)==(82,62,-24*s),
                "phase slopes from two occupations")
    require(r"\frac{81p_s(h,z)}{m\gamma^2\kappa^2h^4}=82+62\operatorname{Re}z-24s\operatorname{Im}z." in eq["counts"], "photon coefficients")
    require(r"$(62,-24)$and$(62,24)$" in compact(tex), "two slopes")
    require(r"f_4-4f_3+6f_2-4f_1+f_0" in eq["screen"] and
            r"\frac{6-2\sum_{\alpha=x,y,z}n_\alpha^4}{9}" in eq["screen"], "rotation coefficients")
    require(("$%s$, $%s$ and $%s$"%tuple(data["rotation"])) in tex, "rotation values")
    require(r"S\le1" in compact(tex) and r"r(z)^{N-1}>0." in eq["edge"], "support and rotation inequalities")
    require(r"TM^2+" in eq["balance"] and r"-\sum_{\rmentrance}" in eq["balance"], "boundary signs")
    require("fixed mass $M>0$" in tex and "combined endpoint correction stays bounded" in tex, "network premises")
    # Guard every remaining digit, label, sign, word, exponent and drawing instruction.
    # This rejects any new edition until independently inspected. It proves no mathematics.
    if lock:
        require(sha256(tex.encode()).hexdigest()==TEX_SHA256, "edition lock")
    return list(figures(r))


def save(name, heading, lines):
    with (ROOT/name).open("x", newline="") as f:
        writer=csv.writer(f, lineterminator="\n")
        writer.writerow(["status", *heading])
        for row in lines:
            writer.writerow([TAG, *row])


def light_rows():
    for name,z in m.LIGHT_RULES.items():
        for s in (1,-1):
            scaled=81*m.finite_light(z,s,1/4096)*4096**4
            yield [name,s,"1/4096",format(scaled,".9f"),m.same_spin(z,s)]


def main():
    random.seed(0)
    raw=(ROOT/"main.tex").read_bytes().decode()
    output=m.calculate()
    values=check(raw,output)
    with (ROOT/"results.json").open("x") as f:
        json.dump(output,f,indent=2,sort_keys=True)
        f.write("\n")
    save("figures.csv", ["source","case","value_1","value_2"], values)
    save("positions.csv", ["rule","tick","position","probability"],
         ([name,t,place,v] for name,r in output["rules"].items()
          for t,positions in enumerate(r["positions"]) for place,v in sorted(positions.items())))
    save("light.csv", ["rule","spin","h","scaled_probability","limit"],
         light_rows())
    print(TAG, "Model and manuscript agree on the checked numerical claims.")


if __name__ == "__main__":
    main()
