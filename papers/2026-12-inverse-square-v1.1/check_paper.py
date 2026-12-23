"""Lock the 26 reviewed displays as text. Compare table, examples and figures to regenerated data."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import re
if not __debug__:
    raise RuntimeError("Run without optimization")
from optics import results

# The published rendering of each identity. Symbolic calculations live in optics.py.
EXPECTED = {
    "turn": "U(z)=\\frac{1}{\\sqrt{1+|z|^2}} \\begin{pmatrix}1&-\\bar z\\\\ z&1\\end{pmatrix}, \\qquad U(z)^\\dagger=U(-z)=U(z)^{-1}.",
    "paths": "\\begin{split} U(z)U(iz)e&=\\frac{1}{1+q}\\begin{pmatrix}1-iq\\\\(1+i)z\\end{pmatrix},\\\\ U(iz)U(z)e&=\\frac{1}{1+q}\\begin{pmatrix}1+iq\\\\(1+i)z\\end{pmatrix}. \\end{split}",
    "jump": "J(z)=\\Im\\frac{a_+-a_-}{(a_++a_-)/2}=2|z|^2 .",
    "single": "(I_1,I_2)=\\frac{(1,q)}{1+q},\\qquad 2I_2/I_1=2q=J(z).",
    "ray": "K(k)=\\left(\\frac{|a|^2+|d|^2}{2},\\,\\Re(a\\bar d),\\,-\\Im(a\\bar d),\\, \\frac{|a|^2-|d|^2}{2}\\right).",
    "stress": "Q(K)=\\alpha\\sum_p n_p(K\\cdot P_p)^2,\\qquad \\alpha=4|\\beta|^2,",
    "flux": "nP^0K^0(1-\\mathbf e\\cdot\\mathbf v)=nK\\cdot P .",
    "price": "p(A)=\\tfrac12\\tr(A^\\dagger A)-1,\\qquad N(s)=\\begin{pmatrix}1&s\\\\0&1\\end{pmatrix},\\qquad p(N(s))=s^2/2 .",
    "mixed": "p(N(s)N(t))-p(N(s))-p(N(t))=st .",
    "work": "W_h(s)=\\tfrac12\\sum_{j=1}^4(s-S_j)^2+h^2\\sigma s Q(K).",
    "focus": "\\Delta_\\perp S=\\kappa T_{ab}K^aK^b,\\qquad\\kappa=\\sigma\\alpha ,",
    "move": "4\\delta_h=\\sum_{j=1}^4 S_j-4S(0)-h^2\\sigma Q(K).",
    "convention": "R^a{}_{bcd}=\\partial_c\\Gamma^a_{db}-\\partial_d\\Gamma^a_{cb} +\\Gamma^a_{ce}\\Gamma^e_{db}-\\Gamma^a_{de}\\Gamma^e_{cb}, \\qquad \\Ric_{bd}=R^a{}_{bad}.",
    "reading": "\\partial_E^2 S=-R(K,E,K,E)",
    "einstein": "\\Ric_{ab}-\\tfrac12 Rg_{ab}+\\Lambda(x)g_{ab}=\\kappa T_{ab}",
    "metric": "\\dd s^2=(1+2\\Phi)\\dd t^2-(1-2\\Psi)\\dd\\mathbf x^2, \\qquad r=|\\mathbf x|,\\quad f=\\Phi',\\quad g=\\Psi'.",
    "mass": "f(r)=g(r)=\\frac{\\kappa}{8\\pi}\\frac{M(r)}{r^2}, \\qquad M(r)=4\\pi\\int_0^r \\rho(s)s^2\\,\\dd s .",
    "ricci": "\\Ric_{00}=\\nabla^2\\Phi,\\quad \\Ric_{0i}=0,\\quad \\Ric_{ij}=\\delta_{ij}\\nabla^2\\Psi+\\partial_i\\partial_j(\\Psi-\\Phi).",
    "tworays": "2(B+C+D)=\\kappa\\rho,\\qquad A+B+C+3D=\\kappa\\rho .",
    "shell": "f'+2f/r=\\kappa\\rho/2,\\qquad (r^2 f)'=\\kappa r^2\\rho/2 .",
    "profile": "\\rho(r)=\\frac{6}{(1+r)^4},\\qquad f_\\sigma(r)=g_\\sigma(r)=\\frac{\\sigma\\alpha r}{(1+r)^3}.",
    "verify": "f_\\sigma'+2 f_\\sigma/r=\\frac{3\\sigma\\alpha}{(1+r)^4} =\\frac{\\kappa\\rho}{2}.",
    "tidal": "H_{ij}=(\\Phi+\\Psi)_{,ij}+\\delta_{ij}\\Psi_{,zz},\\qquad i,j\\in\\{x,y\\}.",
    "integrated": "H=\\frac{3\\mu b^2}{(b^2+z^2)^{5/2}} \\begin{pmatrix}-1&0\\\\0&1\\end{pmatrix},\\qquad \\int_{-\\infty}^{\\infty} H\\,\\dd z=\\frac{4\\mu}{b^2} \\begin{pmatrix}-1&0\\\\0&1\\end{pmatrix}.",
    "boundary": "f=\\frac{\\kappa M(r)}{8\\pi r^2}+\\frac{2c_0 r}{3},\\qquad g=\\frac{\\kappa M(r)}{8\\pi r^2}-\\frac{c_0 r}{3}.",
    "full": "\\Delta_\\perp S=\\sigma Q(K)+\\sigma^2 S(0)\\nu(K)."
}
SOURCE_SHA = "18b21c6aeaec21e0d8a9f9b686a590c21cc3fc1f3c0227c82fd134217478cb1d"

def need(test, label):
    if not test:
        raise ValueError(label)

def check(tex, data):
    pairs = re.findall(r'\\begin{equation}\\label{([^}]+)}(.*?)\\end{equation}',tex,re.S)
    need([key for key,_ in pairs]==list(EXPECTED), "equation set or order")
    for key, body in pairs:
        need(' '.join(body.split())==EXPECTED[key], "equation "+key)
    need(tex.count(r'\begin{equation}') == len(pairs), "unlabelled equation")
    examples = re.search(r'Both \$q=([^$]+)\$ and \$q=([^$]+)\$ give \$\(([^,]+),([^)]+)\)\$, yet \$J\$ is \$([^$]+)\$ or \$([^$]+)\$',tex)
    need(examples is not None,"two-turn example")
    p,q,i,j,u,v=examples.groups()
    need(data["[Calculated] single"]==[[p,i,j,u,u],[q,i,j,v,v]],"one-turn comparison")
    tab = re.findall(r'\\midrule(.*?)\\bottomrule',tex,re.S)
    need(len(tab)==1, "table count")
    rows=[[c.replace('$','').strip() for c in row.split('&')]
          for row in tab[0].split(r'\\') if row.strip()]
    need(rows==data["[Calculated] table"], "turn weights or time order")
    radii=data["[Calculated] exterior"]
    arrows=re.search(r'\\x/\\len in \{3/([.0-9]+),6/([.0-9]+)\}',tex)
    need(arrows is not None, "exterior arrow geometry")
    lengths=list(map(Fraction,arrows.groups()))
    need(lengths[0]>0 and lengths[1]/lengths[0]==Fraction(radii[1][2]),"exterior ratio")
    need(radii[1]==[2,4,"1/4"] and "a quarter" in tex,"area and acceleration")
    need(radii==[[1,1,"1"],[2,4,"1/4"],[4,16,"1/16"]],"exterior series")
    need("1/-1/Inward/sea,0/1/Outward/wine" in tex,"arrows")
    curves=re.findall(r'plot\[domain=0:6,samples=181\] \(\\x,\{([^\}]+)\}\)',tex)
    need(curves==[r'-\x/(1+\x)^3',r'\x/(1+\x)^3'],"signed curves")
    profile=data["[Calculated] profile"]
    need(len(profile)==181,"samples")
    for i,(arg,lower,upper) in enumerate(profile):
        x=Fraction(i,30)
        value=x/(1+x)**3
        need([Fraction(arg),Fraction(lower),Fraction(upper)]==[x,-value,value],"figure data")
    need(r'\alpha>0' in tex and r'n\geq0' in tex and r'a_r=-f' in tex,"inequalities and orientation")
    need("[Assumed] Test bodies." in tex and "geodesics of the same metric" in tex, "motion premise")
    need("[Assumed] Common optical reading." in tex and "[Assumed] Local work." in tex,"optical premises")
    need(sha256(tex.encode()).hexdigest()==SOURCE_SHA,"manuscript outside validated text")

if __name__=="__main__":
    check(Path(__file__).with_name("main.tex").read_text(),results())
    print("26 display texts and manuscript digest match. Calculated example, table and both figures agree.")
