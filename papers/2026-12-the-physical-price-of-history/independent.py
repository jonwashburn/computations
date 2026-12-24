"""Independent floating test. Propagate pair amplitudes with U tensor U.
Never update the rows of a preparation or call the exact turn routine.
"""
import math
from itertools import product
from fractions import Fraction

s=math.sqrt(.5)
basis=tuple(product(range(3),repeat=2))
ident=[[int(i==j) for j in range(3)] for i in range(3)]

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def next_basis(pair,u):
    i,j=pair
    v=[r[:] for r in ident]
    if i!=j:
        v[i][i]=v[j][j]=s
        v[i][j]=v[j][i]=s*1j
    return mul(v,u)

def run(v,prior=(),u=ident,a=1):
    if len(prior)==3:
        return {prior:a}
    out={}
    for i,j in basis:
        z=sum(u[i][k]*u[j][l]*v[k,l] for k,l in basis)
        out.update(run(v,prior+((i,j),),next_basis((i,j),u),a*z))
    return out

def number(coords):
    a,b,c,d=map(Fraction,coords)
    return a+math.sqrt(2)*b+1j*(c+math.sqrt(2)*d)

def compare(exact,source,data):
    worst=0
    for k,v in enumerate(({(0,1):s,(1,0):-s},{(0,1):.5,(1,0):-.5,(0,2):.5,(2,0):-.5})):
        r=run({x:v.get(x,0) for x in basis})
        assert len(r)==729
        target=exact(source[k],3)
        for word,value in r.items():
            truth=number(target[word].coords()) if word in target else 0
            worst=max(worst,abs(truth-value))
    assert worst < 1e-13, worst
    for j,row in enumerate(data["rows"],1):
        prefix=tuple(tuple(map(int,l["label"])) for l in data["rows"][:j])
        prob=math.fsum(abs(x)**2 for w,x in r.items() if w[:j]==prefix)
        assert abs(prob-float(Fraction(row["probability"])))<1e-13
    for b in data["choices"]:
        assert b["written"]==max(i for i in range(4) if i+b["returned"]<=4)
        assert b["need"]-b["returned"]==3
    assert data["minimum"]==next(m for m in range(111) if s**m<=s**10*s**100*(1+1e-13))
    return worst

