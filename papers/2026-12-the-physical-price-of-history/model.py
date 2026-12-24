"""Ordered contact law. Coordinates are exact in Q(sqrt(2),i)."""
from fractions import Fraction as F
from itertools import permutations
from dataclasses import dataclass

@dataclass(frozen=True)
class Z:
    # a + b sqrt(2) + i(c + d sqrt(2))
    a:F=F()
    b:F=F()
    c:F=F()
    d:F=F()
    def __add__(x,y):
        return Z(x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d)
    def __neg__(x):
        return Z(-x.a,-x.b,-x.c,-x.d)
    def __sub__(x,y):
        return x+-y
    def __mul__(x,y):
        a,b,c,d=x.a,x.b,x.c,x.d
        e,f,g,h=y.a,y.b,y.c,y.d
        return Z(a*e+2*b*f-c*g-2*d*h,a*f+b*e-c*h-d*g,
                 a*g+2*b*h+c*e+2*d*f,a*h+b*g+c*f+d*e)
    def bar(x):
        return Z(x.a,x.b,-x.c,-x.d)
    def norm2(x):
        q=x.bar()*x
        if q.b or q.c or q.d:
            raise ValueError("rational probability expected for this example")
        return F(q.a)
    def coords(x):
        return list(map(str,(x.a,x.b,x.c,x.d)))

O,A,I,S=Z(),Z(1),Z(c=1),Z(b=F(1,2))
H=((A,O),(O,A),(O,O))
G=((S,O),(O,A),(O,A))
WORD=((0,1),(1,2),(2,1))
PAIRS=tuple(permutations(range(3),2))

def pulse(h,ij):
    i,j=ij
    x,y=h[i]
    z,t=h[j]
    return S*(x*t-y*z)

def turn(h,ij):
    i,j=ij
    if i==j:
        return h
    out=list(h)
    for a,b in ((i,j),(j,i)):
        out[a]=tuple(S*(x+I*y) for x,y in zip(h[a],h[b]))
    return tuple(out)

def check(h):
    if sum((pulse(h,c).bar()*pulse(h,c) for c in PAIRS),O)!=A:
        raise ValueError("requires a normalized three-row input with D=1")

def law(h,n):
    if type(n)!=int or n<0:
        raise ValueError("invalid length")
    check(h)
    if not n:
        return {():A}
    return {(c,)+w:pulse(h,c)*a for c in PAIRS for w,a in law(turn(h,c),n-1).items()}

def budget(n,r):
    if any(type(k)!=int or k<0 for k in (n,r)):
        raise ValueError("nonnegative integers required")
    return n+r

def calculate():
    rows=[]
    h=G
    a=A
    assert pulse(G,(1,2))==O
    for ij in WORD:
        check(h)
        z=pulse(h,ij)
        a=a*z
        rows.append(dict(label=''.join(map(str,ij)),pulse=z.coords(),conditional=str(z.norm2()),
                         amplitude=a.coords(),probability=str(a.norm2())))
        h=turn(h,ij)
    check(h)
    one,two=law(H,3),law(G,3)
    assert all(sum((z.bar()*z for z in d.values()),O)==A for d in (one,two))
    assert two[WORD]==a
    shared=[w for w in one if one[w]!=O and two[w]!=O]
    assert len(shared)==8
    assert all(one[w].norm2()==F(1,8) and two[w].norm2()==F(1,64) for w in shared)
    assert sum((one[w].bar()*two[w] for w in shared),O)==S*S*S
    return dict(provenance="[Calculated]",inputs="[Assumed] H, G, unitary turn and copy model",
                rows=rows,shared=len(shared),minimum=budget(100,10),
                shortcut_allowed=109>=budget(100,10),
                choices=[dict(returned=r,need=budget(3,r),written=min(3,4-r)) for r in range(5)])

