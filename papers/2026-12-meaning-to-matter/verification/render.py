"""Generate every table, plotted coordinate, CSV and numerical insert."""
import sys
sys.dont_write_bytecode = True
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from fractions import Fraction
from pathlib import Path
from model import CAL, dataset, require, serialize

HERE = Path(__file__).resolve().parent


def tex(x):
    f = Fraction(x)
    if f.denominator == 1:
        return str(f.numerator)
    return ("-" if f < 0 else "")+r"\frac{%d}{%d}" % (abs(f.numerator), f.denominator)


def vector(items):
    return "("+", ".join(map(tex, items))+")"


def display(s):
    return "\\[ "+s+r"\qquad\text{\calctag} \]"


def table(head, data, title):
    columns = "l"+"r"*(len(head)-1)
    rows = [" & ".join(head)+r" \\", r"\midrule"]
    for row in data:
        require(len(row) == len(head), "ragged table")
        rows.append(" & ".join("$"+str(x)+"$" for x in row)+r" \\")
    return "\n".join([r"\begin{center}\small", r"\begin{tabular}{"+columns+"}",
                      r"\toprule", *rows, r"\bottomrule\end{tabular}",
                      r"\par\smallskip\calctag\quad "+title, r"\end{center}"])


def decimal(x, places=8):
    f = Fraction(x)
    with localcontext() as ctx:
        ctx.prec = 80
        ctx.rounding = ROUND_HALF_EVEN
        return format(Decimal(f.numerator)/Decimal(f.denominator), "."+str(places)+"f")


def graph(points, xmax, ymax, xticks, yticks, axis, caption, dots):
    def pos(x, y):
        return "(%s,%s)" % (decimal(12*Fraction(x)/xmax), decimal(3*Fraction(y)/ymax))
    lines = [r"\begin{center}\begin{tikzpicture}[font=\footnotesize\sffamily]",
             r"\draw[ink] (0,0) -- (12,0);"]
    for y, label in yticks:
        lines.append(r"\draw[pale] "+pos(0,y)+" -- "+pos(xmax,y)+";")
        lines.append(r"\node[left,ink] at "+pos(0,y)+" {"+label+"};")
    for x in xticks:
        lines.append(r"\node[below,ink] at "+pos(x,0)+" {"+str(x)+"};")
    lines.append(r"\draw[sea,line width=1.15pt] plot coordinates {"+
                 "\n".join(pos(*p) for p in points)+"};")
    lines.extend(r"\fill[rust] "+pos(*p)+" circle (1.6pt);" for p in dots)
    lines += [r"\node[below,ink] at (6,-0.43) {"+axis+"};", r"\end{tikzpicture}",
              r"\par\small\calctag\quad "+caption, r"\end{center}"]
    return "\n".join(lines)


def blocks(d):
    p, c, ref = d["price"], d["chiral"], d["reference"]
    u, v, gap = c["window"][0][1:]
    start, later = c["pilot"]["rows"]
    with localcontext() as ctx:
        ctx.prec = 80
        errors = [format((Decimal(row[3].numerator)/Decimal(row[3].denominator)).sqrt(),".6f")
                  for row in (start,later)]
    pilot = (
        r"\par\noindent\textsf{\footnotesize[Estimated]}\quad A possible pilot uses $"+
        str(start[2])+r"$ independent preparations per formation at each of delays $"+
        str(start[0])+r"$ and $"+str(later[0])+r"$. The contrasts are $"+
        decimal(start[1],6)+r"$ and approximately $"+decimal(later[1],6)+
        r"$, with predicted standard errors $"+errors[0]+r"$ and $"+errors[1]+
        r"$. For each contrast separately form "
        r"equal-tailed exact $97.5\%$ binomial intervals $[L_\pm,U_\pm]$. The interval "
        r"$[L_--U_+,U_--L_+]$ then has at least $95\%$ coverage "
        r"by the union bound. Treat a possible differential bias above a tenth of the "
        r"predicted gap as grounds to defer interpretation. This is a proposed tolerance.")
    plan = c["sampling"]
    sampling = (
        r"\noindent\textsf{\footnotesize[Estimated]}\quad "
        r"At delay $"+str(plan["delay"])+r"$ this contrast is about $"+
        decimal(plan["gap"]*10**9, 2)+r"\times 10^{-9}$. "
        r"With event probabilities $u,v$ and $N$ independent trials of each formation, "
        r"the variance of the frequency difference is $[u(1-u)+v(1-v)]/N$. "
        r"Equating one standard deviation to the contrast gives about $"+
        decimal(plan["variance_ratio"]/10**14, 2)+r"\times10^{14}$ trials per formation. "
        r"This illustrates sampling cost alone. It sets no detection power and allows no systematic error.")
    r = d["rotor"]["turns"][0]
    fade = [(n, z*1000) for n, _, _, z in c["window"]]
    wave = [(Fraction(x), Fraction(y)) for x, y, _ in d["standing"]["wave"]]
    repairs = [[", ".join(vector(x) for x in a["inputs"]),
                ", ".join(vector(x) for x in a["signals"]),
                *[str(a[k]) for k in ("energy", "s", "W", "D", "m")]] for a in d["repair"]]
    probes = [[label, vector(a["odds"]), vector(a["G_and_m2"][:4]), str(a["G_and_m2"][-1])]
              for a, label in zip(d["probes"], [r"\text{Opposed}", r"\text{Phase}"])]
    paths = [[label, str(a["weight"]), ", ".join(vector(x) for x in a["pair"]),
              str(a["m"]), str(a["contact"])] for a, label in zip(ref["paths"], ["UU","UV"])]
    return {
        "rotor": display(vector(r[1:4])+"."),
        "price": display("p="+tex(p["limit"])+r",\quad p^2+(1-p)^2="+tex(p["one"])+
                         r",\quad 2p(1-p)="+tex(p["erase"])+"."),
        "points": display("p_+="+vector(c["plus"])+r",\quad p_-="+vector(c["minus"])+"."),
        "gap": display(r"\Pr_-(B^+AL)-\Pr_+(B^+AL)="+tex(v)+"-"+tex(u)+"="+tex(gap)+"."),
        "sampling": sampling, "pilot": pilot,
        "fade": graph(fade,24,5,range(0,25,4),[(i,str(i)) for i in range(6)],
                      "Missed encounters",
                      r"Difference in probabilities of $B^+AL$, multiplied by $1000$. "
                      r"Points use the exact mean rotation at each delay since the event probability "
                      r"is affine. The difference of the two initial points lies along the $x$-axis, "
                      r"which the mean step scales by $(2+c)/3$. Hence $\Delta_n="+tex(gap)+
                      r"\left("+tex(c["ratio"])+r"\right)^n$. "
                      r"This is one fixed observation window. The theorem supplies no "
                      r"common decay rate across registers.", fade[::2]),
        "repair": table(["Comparisons","Rows","$E$","Best $s$","$W$","$D$","$m$"], repairs,
                        "Energy and joint mass for equal and opposed corrections."),
        "probes": table(["Web","Odds in probe order",r"$(G_{00},G_{11},\Re G_{01},\Im G_{01})$","$m^2$"],
                        probes, "Opposed corrections and the initial three-row phase example."),
        "paths": table(["Kinds","Path probability","Rows at $0,2$","Local $m$","Next pair $02$"],
                       paths,"Two specified paths and the conditional probability of contact."),
        "wave": graph(wave,8,Fraction(1,4),range(9),[(0,"0"),(Fraction(1,8),"1/8"),(Fraction(1,4),"1/4")],
                      r"Turn coordinate $s/a$",
                      r"Conditional response $R(s)$ with the first three expanding turns marked. "
                      r"For $m=4$ the first dark radius is $\pi/8\approx "+
                      decimal(d["standing"]["radius"],6)+r"$ in the chosen units.",
                      [(k,0) for k, *_ in d["standing"]["escaping"] if k <= 8])
    }


def csv(header, rows):
    return "provenance,"+header+"\n"+"".join(CAL+","+",".join(map(str,row))+"\n" for row in rows)


def outputs():
    d = dataset()
    manuscript = (HERE/"article.tex.in").read_text(encoding="utf8")
    for key, value in blocks(d).items():
        slot = "@@"+key+"@@"
        require(manuscript.count(slot) == 1, "slot "+key)
        manuscript = manuscript.replace(slot, value)
    require("@@" not in manuscript, "unknown slot")
    return {"paper/main.tex": manuscript, "verification/fixtures.json": serialize(d),
            "verification/fading.csv": csv("delay,plus,minus,prob_minus_minus_prob_plus",d["chiral"]["window"]),
            "verification/response.csv": csv("s_over_a,conditional,joint",d["standing"]["wave"])}


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir()
    for name, s in outputs().items():
        path = target/name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(s.encode())
    print(CAL, "Generated article, fixtures and both plots.")
