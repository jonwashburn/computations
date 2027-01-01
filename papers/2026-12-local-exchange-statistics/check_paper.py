"""Reconstruct the table and check the finite examples using exact fractions."""
import hashlib, os
from fractions import Fraction as Q
from pathlib import Path
from itertools import permutations
if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
    raise SystemExit("Use unoptimized Python")
source = Path(__file__).with_name("main.tex")
digest = "8a878ef204f299790aad1d5b2f070d86b8b79bb4a2da41494ff04efb1344fa4f"
rows = ((0,1),(1,0),(1,1),(1,2),(Q(1,2),Q(5,4)))
def load(u,v):
    return Q(u[0]*v[1]-u[1]*v[0])**2
def free(data,i,j):
    assert load(data[i],data[j])>0
    out = list(data)
    out[i],out[j] = data[j],tuple(-x for x in data[i])
    return tuple(out)
def table():
    after = free(rows,0,1)
    for j in (2,3):
        new = free(after,1,j)
        assert new[0] == after[0] == (1,0)
        w = load(*new[:2])
        yield f"$(1,{j})$ & ${w}$ & ${w/(1+w)}$ & ${8-2*w}$"+r"\\"
def gram(data):
    a = sum(Q(x)**2 for x,y in data)
    b = sum(Q(y)**2 for x,y in data)
    d = sum(Q(x)*y for x,y in data)
    return (a,b,d)
def check(data,B):
    assert B>0
    a,b,d = gram(data)
    M2,E = a*b-d*d,(a+b)/2
    assert M2>0
    pairs = list(permutations(range(len(data)),2))
    assert sum(load(data[i],data[j]) for i,j in pairs)==2*M2
    C,L = [Q(0)]*len(data),[Q(0)]*len(data)
    for i,j in pairs:
        u,v = data[i],data[j]
        w = load(u,v)
        if not w:
            continue
        assert gram(free(data,i,j))==(a,b,d)
        new = list(data)
        new[i] = tuple(Q(3*x+4*y,5) for x,y in zip(u,v))
        new[j] = tuple(Q(-4*x+3*y,5) for x,y in zip(u,v))
        assert gram(new)==(a,b,d)
        rate = w/(2*M2)
        f,t = rate*B/(B+w),rate*w/(B+w)
        assert t/(2*f*(f+t))==M2/B
        for k in (i,j):
            C[k]+=t
            L[k]+=f*w
    for c,l in zip(C,L):
        if l:
            assert c/l==1/B
    for z in (Q(1),Q(3,2)):
        F,A = [sum(load(u,v)/B for v in data) for u in [(z,0),(0,z)]]
        R = load((z,0),(0,z))/B
        S = (F+A)**2/(4*R)
        assert S==E**2/B
        if a==b and d==0:
            assert S==M2/B
    return M2/B
def audit(tex):
    actual = tex.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
    assert actual==list(table()),"Section 3 table mismatch"
    for k in range(2):
        for l in range(2):
            raw = (((1,1),(0,1)),((1,0),(-1,1)))
            assert Q(2,3)*sum(r[k]*r[l] for m in raw for r in m)==2*(k==l)
    for trial in (rows,rows[:2]):
        assert check(trial,Q(1))==2*check(trial,Q(2))
    assert hashlib.sha256(tex.encode()).hexdigest()==digest,"Different manuscript"
if __name__=="__main__":
    audit(source.read_bytes().decode())
    print("[Model input / derived bound] Sections 2 and 3, native scale, arrival at 8")
    for row in table():
        print("[Calculated]",row)
    print("[Calculated] Equations (1) to (7) passed on the specified examples")
    print("[Assumed] Equation (8) uses the lens calibration")
