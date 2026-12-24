"""Cross-read the numerical manuscript, including order, signs and direction."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import re
import model

# Extra coverage for words, hypotheses, diagram source, typesetting and bibliography.
# This seal is checked after, and independently of, the semantic comparisons.
SEAL="94b61c546738d534858ae09438c3f7d89d4748daab1c7235cab71dd2b1eea5ff"

def require(ok,what):
    if not ok:raise ValueError(what)

def fmt(coords):
    a,b,c,d=map(F,coords)
    if not any([b,c,d]):return str(a)
    if not any([a,b,c]) and d:
        return ("-" if d<0 else "")+r"\mathrm i s/"+str(1/abs(2*d))
    raise ValueError("unexpected pulse form")

def verify(tex,data,seal=True):
    require(data["provenance"]=="[Calculated]","provenance")
    tables=re.findall(r"\\midrule\s*(.*?)\s*\\bottomrule",tex,re.S)
    require(len(tables)==1,"table count")
    found=[[cell.strip().strip("$") for cell in row.split("&")] for row in tables[0].split(r"\\") if row.strip()]
    rows=data["rows"]
    want=[[x["label"],fmt(x["pulse"]),x["conditional"],x["probability"]] for x in rows]
    require(found==want,"pulse table or contact order")
    def need(expr):
        require(expr in tex,"missing or incorrect "+expr)
    need("a_G("+",".join(x["label"] for x in rows)+")="+fmt(rows[-1]["amplitude"]))
    need("P_G("+",".join(x["label"] for x in rows)+")="+rows[-1]["probability"])
    n,r,total=map(int,re.search(r"For \$n=(\d+)\$ and \$r=(\d+)\$ the minimum is \$(\d+)\$",tex).groups())
    require((n,r,total)==(100,10,data["minimum"]) and n+r==total,"budget")
    smaller=int(re.search(r"With \$(\d+)\$ copies",tex).group(1))
    require(smaller==total-1 and not data["shortcut_allowed"],"short supply")
    # Squared comparisons avoid numerical underflow and radicals.
    c2=model.S.norm2()
    require(0<c2<1 and c2**smaller>c2**(n+r) and c2**-1==2,"bound direction")
    require(data["shared"]==2**3 and F(2**3)**2*F(1,8)*F(1,64)==c2**3,"affinity")
    require(model.pulse(model.G,(1,2))==model.O,"zero at start")
    require(model.H==((model.A,model.O),(model.O,model.A),(model.O,model.O)) and
            model.G==((model.S,model.O),(model.O,model.A),(model.O,model.A)),"sources")
    for item in (r"s=\frac1{\sqrt2}",r"D_H=\sum_{i<j}|A_{ij}(H)|^2",r"u_H(ij)=s\,d_{ij}(H)",
                 r"s\begin{pmatrix}1&\mathrm i\\\mathrm i&1\end{pmatrix}",
                 r"s(d_{ik}+\mathrm i d_{jk})",r"s(d_{jk}+\mathrm i d_{ik})",
                 r"H=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}",
                 r"G=\begin{pmatrix}s&0\\0&1\\0&1\end{pmatrix}",r"(s,s,0)",
                 r"m_{\min}=n+r",r"d_{12}=0",r"s(0+\mathrm i s)=\mathrm i/2",
                 r"2^n\sqrt{2^{-n}4^{-n}}=c^n",r"$2^{-n}$ under $H$ and $4^{-n}$ under $G$",
                 r"c^m=c^r\left|\sum_w\ip{y_H(w)}{y_G(w)}\right|",
                 r"\le c^r\sum_w\|y_H(w)\|\|y_G(w)\|",r"=c^{r+n}",r"$m\ge n+r$",
                 r"c^{-1}=\sqrt2",r"$r=m$ and forces $n=0$",r"$d\ge 3$",r"$n>0$",
                 r"\overline{a_H(w)}\,a_G(w)\,\ip{u_H}{u_G}^{r}",
                 r"$A=(H+G)/2$ and $B=\mathrm i(H-G)/2$",r"Y_{A+\bar z B}",
                 r"Y_{A+zB}",r"F\le B^2",r"\tagline{Calculated}",r"\tagline{Assumed}",
                 r"\tagline{Model input / derived bound}"):
        need(item)
    require([tuple(map(int,x)) for x in re.findall(r"(\d)/(\d)",tex.split(r"\foreach \k/\y in {")[1].split("}")[0])]
            ==[(k,3-k) for k in range(4)],"diagram stages")
    need(r"\foreach \x in {1,2,3,4}")
    need(r"\foreach \x/\word in {"+",".join(str(k+1)+"/"+x["label"] for k,x in enumerate(rows))+"}")
    require(tex.count(r"\ifnum\x>\k")==2 and data["choices"][1]==dict(returned=1,need=4,written=3),"diagram conditions")
    if seal:require(sha256(tex.encode()).hexdigest()==SEAL,"unreviewed manuscript change")

if __name__=="__main__":
    if not __debug__:raise SystemExit("optimization forbidden")
    verify(Path(__file__).with_name("main.tex").read_text(encoding="utf8"),model.calculate())
    print("[Calculated] manuscript matches regenerated numbers and locked formulas")

