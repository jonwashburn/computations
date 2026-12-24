"""Exact credit rows over Q(sqrt(2),i). No numerical threshold for zero."""
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass
from functools import lru_cache
import json

@dataclass(frozen=True)
class R:
    a: F=F(0)
    b: F=F(0)
    def __post_init__(self):
        for key in ('a','b'):
            x=getattr(self,key)
            if type(x) is float: raise TypeError("rational input required")
            if type(x) is not F: object.__setattr__(self,key,F(x))
    def __add__(x,y):
        if not isinstance(y,R): y=R(y)
        return R(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x): return R(-x.a,-x.b)
    def __sub__(x,y): return x+-y
    def __mul__(x,y):
        if not isinstance(y,R): y=R(y)
        return R(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,R): y=R(y)
        d=y.a*y.a-2*y.b*y.b
        return x*R(y.a/d,-y.b/d)
    def __bool__(x): return bool(x.a or x.b)
    def __float__(x): return float(x.a)+2**.5*float(x.b)
    def __str__(x):
        if not x.b: return str(x.a)
        return f"{x.a} + ({x.b})√2"
    def pair(x): return [str(x.a),str(x.b)]

@dataclass(frozen=True)
class Z:
    r: R=R()
    i: R=R()
    def __add__(x,y): return Z(x.r+y.r,x.i+y.i)
    def __sub__(x,y): return Z(x.r-y.r,x.i-y.i)
    def __mul__(x,y): return Z(x.r*y.r-x.i*y.i,x.i*y.r+x.r*y.i)
    def sq(x): return x.r*x.r+x.i*x.i

S=R(0,F(1,2))
ONE=Z(R(1))
GATE=((Z(S),Z(R(),S)),(Z(R(),S),Z(S)))
PAIRS=('01','10','02','20','12','21')
PATH=('02','12','01')
def trial(q):
    return ((Z(S),Z()),(Z(R(q)),Z()),(Z(),ONE))
def minor(h,i,j): return h[i][0]*h[j][1]-h[i][1]*h[j][0]
def rest(h): return sum((minor(h,i,j).sq() for i in range(len(h)) for j in range(i)),R())
def turn(h,i,j):
    out=list(h)
    for k,g in zip((i,j),GATE):
        out[k]=tuple(g[0]*a+g[1]*b for a,b in zip(h[i],h[j]))
    return tuple(out)

def pair(edge,count):
    """A two-digit string or a pair of integer label indices."""
    if isinstance(edge,str):
        if len(edge)!=2 or not edge.isascii() or not edge.isdigit():
            raise ValueError('unknown label')
        i,j=map(int,edge)
    else:
        i,j=edge
    if type(i) is not int or type(j) is not int or min(i,j)<0 or max(i,j)>=count:
        raise ValueError('unknown label')
    return i,j

def law(h,word):
    mass=rest(h)
    if not mass: raise ValueError("zero total rest")
    result=R(1)
    # A zero prefix may suppress later factors but cannot validate an unknown label.
    contacts=tuple(pair(p,len(h)) for p in word)
    for i,j in contacts:
        result=result*minor(h,i,j).sq()/(mass*2)
        if not result: return R()
        h=turn(h,i,j)
    return result

@lru_cache(None,typed=True)
def node(q,word):
    """Cached trial-only law. Both allowed books have 2D = 3."""
    if type(q) is not int or q not in (-1,1):raise ValueError('Trial sign must be +1 or -1')
    if not word: return R(1),trial(q)
    i,j=pair(word[-1],3)
    w,h=node(q,word[:-1])
    if not w: return w,None
    w=w*minor(h,i,j).sq()/3
    return w,turn(h,i,j) if w else None
def tables():
    return {q:{w:node(q,w)[0] for n in range(4) for w in product(PAIRS,repeat=n)} for q in (1,-1)}

def recover(t):
    """Use only short joint probabilities. Chart for the three-row example."""
    def p(w,edge):
        if not t[w]: raise ValueError("no conditional law here")
        return 2*t[w+(edge,)]/t[w]
    def residual(w):
        return p(w+('12',),'02')-(p(w,'02')+p(w,'01'))/2
    if p((),'01') or not p((),'02') or not p((),'12'): raise ValueError("wrong support")
    x=('02',)
    # When C=0, C' opens 01, and B'=s B.
    im=(p(x+('01',),'02')-(p(x,'02')+p(x,'12'))/2)/S
    re=(residual(x)/S-residual(()))
    # A conj(B), divided by |A|^2, then conjugated.
    return ((ONE,Z()),(Z(re/p((),'02'),-im/p((),'02')),Z()),(Z(),ONE))

def generate():
    t=tables()
    for q in (1,-1):
        for n in range(1,4):
            assert sum(v for w,v in t[q].items() if len(w)==n)==R(1)
        assert rest(trial(q))==R(F(3,2))
        chart=recover(t[q])
        assert chart[1][0]==Z(R(0,q))
        assert t[q][PATH]==R(F((1-q)**2,432))
        assert all(law(chart,w)==v for w,v in t[q].items())
    assert all(t[1][w]==t[-1][w] for w in t[1] if len(w)<=2)
    return dict(provenance="[Calculated]",pairs=PAIRS,
                layers={str(q):{''.join(w):v.pair() for w,v in tt.items()} for q,tt in t.items()},
                chart={str(q):recover(tt)[1][0].r.pair() for q,tt in t.items()})
if __name__=='__main__': print(json.dumps(generate(),ensure_ascii=False,indent=1))
