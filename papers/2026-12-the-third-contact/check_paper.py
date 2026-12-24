"""Read the LaTeX, recalculate the entries and bind the surrounding mathematics."""
import hashlib,json,re,sys
from pathlib import Path
from decimal import Decimal as D,localcontext
from model import generate,tables,PATH,PAIRS,R,F,S,Z,ONE,law,turn,recover,rest,trial,minor
if not __debug__: raise SystemExit("Use unoptimized Python.")
SOURCE="c032e34a344004da417fdbaadaedaec553916537c103478264b1c1494f3f3053"
FIVE=('02','12','12','02','01')

def need(ok,detail):
    if not ok:raise ValueError(detail)
def evaluate(tex,generated):
    qlist=(1,-1)
    raw=generated['layers']
    def mass(q,w):
        x=raw[str(q)][''.join(w)]
        return R(*map(F,x))
    expected=[]
    for edge in PAIRS:
        joint=[mass(q,PATH[:2]+(edge,)) for q in qlist]
        conditional=[j/mass(q,PATH[:2]) for q,j in zip(qlist,joint)]
        expected.append((edge,*map(str,conditional+joint)))
    parsed=re.findall(r'(?m)^\\Result\{(\d+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}$',tex)
    need(parsed==expected,'pair, orientation, ordering or probability differs in Table 1')
    sums=[sum(F(row[i]) for row in parsed) for i in range(1,5)]
    total='Total & '+' & '.join(r'\('+str(v)+r'\)' for v in sums)+r'\\'
    need(total in tex,'table totals')
    need(sums==[1,1,F(1,36),F(1,36)],'normalization')
    def contains(a):need(a in tex,'missing exact expression '+a)
    contains(r'D>0')
    contains(r'P_H(ij)=m_{ij}/2')
    contains(r'U=s\begin{pmatrix}1&\ii\\ \ii&1\end{pmatrix}')
    contains(r's=1/\sqrt2')
    contains(r'H_q=\begin{pmatrix}s&0\\q&0\\0&1\end{pmatrix}')
    contains(r"C''=s(C'+\ii A')=\ii s(1-q)A")
    contains(r'm_{ij}(p)=\frac{2P(p,ij)}{P(p)}')
    contains(r'\frac{(1-q)^2}{432}')
    contains(r'\frac16\right)^4\frac{(1-q)^2}{12}')
    contains(r'[n(n-1)]^3')
    contains(r'\calc')
    contains(r'\assumed')
    # Figure 1. The empty ring has the same radius as its nonempty counterpart.
    radii=re.findall(r'(?:0|45)/([\d.]+)/\{([\d/]+)\}',tex)
    last=re.findall(r'circle\[radius=([\d.]+)mm\]',tex)
    labels=re.findall(r'\(97,(?:0|-13)\) \{\$([\d/]+)\$\}',tex)
    need(len(radii)==2 and len(last)==2 and len(labels)==2,'figure grammar')
    for i,(radius,prob) in enumerate(radii):
        need(str(mass(1,PATH[:i+1]))==prob,'opening label')
    with localcontext() as ctx:
        ctx.prec=50
        def rad(w):
            p=mass(-1,w)/mass(-1,PATH[:1])
            need(not p.b,'irrational probability in opening')
            return (D('4.50')*(D(p.a.numerator)/D(p.a.denominator)).sqrt()).quantize(D('.001'))
        need([D(s) for s,_ in radii]==[rad(PATH[:i]) for i in (1,2)],'figure scale')
        need(list(map(D,last))==[rad(PATH)]*2,'third radius')
    need(labels==[str(mass(q,PATH)) for q in qlist],'third labels')
    audit={}
    for q in qlist:
        h=trial(q)
        need(rest(h)==R(F(3,2)),'initial determinant')
        chart=recover(tables()[q])
        need(rest(chart)==R(3),'chart determinant')
        need(chart[1][0]==Z(R(0,q)),'recovered sign')
        h1=turn(h,0,2)
        h2=turn(h1,1,2)
        a=minor(h,0,2)
        def areas(x):return tuple(minor(x,*map(int,p)) for p in ('02','12','01'))
        need(areas(h)==(a,Z(R(q)),Z()),'initial areas')
        need(areas(h1)==(a,Z(q*S),Z(R(),-q*S)),'first turn')
        need(areas(h2)==(Z(S*S*(1+q)),Z(q*S),Z(R(),S*S*(1-q))),'second turn')
        need(mass(q,PATH)==R(F((1-q)**2,432)),'joint formula')
        w=PATH[:2]
        excess=2*mass(q,w+('02',))/mass(q,w)-sum(mass(q,('02',p)) for p in ('02','01'))/mass(q,('02',))
        need(excess==R(F(q,3)) and excess/(S*2*mass(q,('02',)))==R(0,q),'residual')
        v=law(chart,FIVE)
        need(v==R(F((1-q)**2,12*6**4))==law(h,FIVE),'five-contact formula')
        for i in range(1,5):need(law(chart,FIVE[:i])==R(F(1,6**i)),'five-contact prefix')
        audit[str(q)]={'residual':str(excess),'row1':chart[1][0].r.pair(),'P(02,12,12,02,01)':str(v)}
    contains(r'\begin{cases}'+audit['1']['P(02,12,12,02,01)']+r' & q=+1,\\ '+audit['-1']['P(02,12,12,02,01)']+r' & q=-1.\end{cases}')
    need(generated==generate(),'full three layers')
    # Conservative lock on all other signs, inequalities, labels, statements and citations.
    digest=hashlib.sha256(tex.encode()).hexdigest()
    need(digest==SOURCE,'manuscript changed outside the parsed fields')
    return {'provenance':'[Calculated]','table':parsed,'totals':list(map(str,sums)),'paths':audit,'source_sha256':digest}

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    results=generate()
    audit=evaluate((root/'main.tex').read_text(encoding='utf8'),results)
    if len(sys.argv)==2 and sys.argv[1]=='--write':
        for name,obj in [('tables',results),('audit',audit)]:
            with (root/(name+'.json')).open('x',encoding='utf8') as f:
                json.dump(obj,f,ensure_ascii=False,indent=1)
                f.write('\n')
    print(json.dumps(audit,ensure_ascii=False))

