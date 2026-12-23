"""Exact algebra and rational plot samples. No network or data files."""
import csv
import json
import sys
from pathlib import Path
if not __debug__ or sys.flags.optimize:
    raise RuntimeError("Run without optimization")
import sympy as s

def zero(expr):
    if s.cancel(s.expand(expr)) != 0:
        raise ArithmeticError(str(expr))

def weight(z):
    return s.simplify(z * s.conjugate(z))

def turn(z):
    return s.Matrix([[1, -s.conjugate(z)], [z, 1]]) / s.sqrt(1 + weight(z))

def pair():
    x, y = s.symbols("x y", real=True)
    z = x + s.I*y
    q = x*x + y*y
    seed = s.Matrix([1, 0])
    a, b = turn(z), turn(s.I*z)
    for t in a.H*a - s.eye(2):
        zero(t)
    left, right = a*b*seed, b*a*seed
    for sign, state in [(-1, left), (1, right)]:
        zero(state[0]*(1+q) - (1+sign*s.I*q))
        zero(state[1]*(1+q) - (1+s.I)*z)
    mean = (left[0]+right[0])/2
    zero(mean*(1+q)-1)
    zero((right[0]-left[0])/mean - 2*s.I*q)
    rows = []
    for label, u, v in [('i then 1', s.I, 1), ('1 then i', 1, s.I)]:
        state = turn(v)*turn(u)*seed
        last = turn(-1)*state
        rows.append([label, str(weight(state[0])), str(weight(state[1])), str(weight(last[0]))])
    return rows

def four(vals):
    a,b,c,d = vals
    return s.Matrix([(a*a+b*b+c*c+d*d)/2, a*c+b*d, a*d-b*c, (a*a+b*b-c*c-d*d)/2])

def sources():
    a,b,c,d,e,f,g,h = s.symbols("a b c d e f g h", real=True)
    eta = s.diag(1,-1,-1,-1)
    K, L = four([a,b,c,d]), four([e,f,g,h])
    det = (a+s.I*b)*(g+s.I*h)-(c+s.I*d)*(e+s.I*f)
    zero(det*s.conjugate(det) - 2*(K.T*eta*L)[0])
    zero((K.T*eta*K)[0])
    k0, p0, n, gain = s.symbols("k0 p0 n gain", positive=True)
    k = s.Matrix(s.symbols('k1:4'))
    p = s.Matrix(s.symbols('p1:4'))
    flux = n*p0*k0*(s.eye(3)-p*k.T/(p0*k0)).det()
    dot = k0*p0-k.dot(p)
    zero(flux-n*dot)
    zero(gain*dot*flux - gain*n*dot**2)

def minimum(curvature, slope):
    if not (curvature.is_finite and curvature.is_positive and slope.is_finite):
        raise ValueError("A finite positive curvature and finite slope are required")
    return -slope/curvature

def balance():
    x,y,h,o,Q,S = s.symbols("x y h o Q S", real=True)
    N = lambda x:s.Matrix([[1,x],[0,1]])
    cost = lambda a:s.trace(a.H*a)/2-1
    zero(cost(N(x))-x**2/2)
    zero(cost(N(x)*N(y))-cost(N(x))-cost(N(y))-x*y)
    edge = s.symbols("a:4", real=True)
    W = sum(cost(N(x)*N(-a)) for a in edge)+h*h*o*x*Q
    curvature = s.diff(W,x,2)
    zero(curvature-4)
    move = minimum(curvature, s.diff(W,x).subs(x,0))-S
    zero(4*move - (sum(edge)-4*S-h*h*o*Q))
    X,Y = s.symbols("X Y")
    field = sum(s.Symbol(f"c{i}{j}")*X**i*Y**j for i in range(5) for j in range(5-i))
    samples = [field.subs({X:i,Y:j}) for i,j in [(h,0),(-h,0),(0,h),(0,-h)]]
    trace = s.diff(field,X,2)+s.diff(field,Y,2)
    finite = (sum(samples)-4*field.subs({X:0,Y:0}))/h**2
    zero(s.limit(finite,h,0)-trace.subs({X:0,Y:0}))

def geometry():
    x,y,z=s.eye(3).columnspace()
    directions=[x,-x,y,-y,z,-z,(x+y)/s.sqrt(2),(x+z)/s.sqrt(2),(y+z)/s.sqrt(2)]
    rays = [[1,*u] for u in directions]
    probes = s.Matrix([[v[i]*v[j] for i in range(4) for j in range(i,4)] for v in rays])
    assert probes.rank()==9
    assert probes.nullspace()==[s.Matrix([-1,0,0,0,1,0,0,1,0,1])]
    t=s.Symbol("t")
    zero((1+t**2)**2/4-t**2-(1-t**2)**2/4)
    assert s.rem(t**4*(1-t**2),1+t**2,t) != 0

def radial():
    # Second derivatives of the metric perturbation at an event on the x-axis.
    A,B,C,D = s.symbols("A B C D")
    u = s.symbols("time x y z")
    t,x,y,z = u
    phi2 = A*x*x+B*(y*y+z*z)
    psi2 = C*x*x+D*(y*y+z*z)
    h = s.diag(phi2,psi2,psi2,psi2)
    eta = s.diag(1,-1,-1,-1)
    def gamma(i,j,k):
        return eta[i,i]*(s.diff(h[i,j],u[k])+s.diff(h[i,k],u[j])-s.diff(h[j,k],u[i]))/2
    def ric(j,k):
        return sum(s.diff(gamma(i,j,k),u[i])-s.diff(gamma(i,j,i),u[k]) for i in range(4))
    R=s.Matrix(4,4,ric)
    assert R == s.diag(A+2*B,2*C+2*D-A,C+3*D-B,C+3*D-B)
    radial=R[0,0]+R[1,1]
    side=R[0,0]+R[2,2]
    zero(radial-2*(B+C+D))
    zero(side-(A+B+C+3*D))
    r=s.Symbol("r",positive=True)
    f,g = (s.Function(name)(r) for name in ('f','g'))
    sub={A:f.diff(r), B:f/r, C:g.diff(r), D:g/r}
    zero((side-radial).subs(sub)-r*s.diff((f-g)/r,r))
    zero(radial.subs(sub).subs(g,f).doit()*r**2-2*s.diff(r*r*f,r))
    rho=s.Function("rho")
    M=4*s.pi*s.Integral(x**2*rho(x),(x,0,r))
    k=s.Symbol("kappa",real=True)
    zero(s.diff(r*r*(k*M/(8*s.pi*r**2)),r)-k*r*r*rho(r)/2)
    density=6/(1+r)**4
    m=s.integrate(4*s.pi*density.subs(r,x)*x*x,(x,0,r))
    fields=[]
    for sign in [1,-1]:
        gradient=s.factor(sign*m/(8*s.pi*r**2))
        zero(gradient-sign*r/(1+r)**3)
        zero(gradient.diff(r)+2*gradient/r-sign*density/2)
        assert s.limit(gradient,r,0)==s.limit(gradient,r,s.oo)==0
        fields.append(-gradient)
    zero(sum(fields))
    return [[str(v),str(fields[0].subs(r,v)),str(fields[1].subs(r,v))]
            for v in (s.Rational(i,30) for i in range(181))]

def results():
    rows=pair()
    sources()
    balance()
    geometry()
    graph=radial()
    return {"[Calculated] table":rows, "[Calculated] profile":graph,
            "[Calculated] exterior":[[i,i*i,str(s.Rational(1,i*i))] for i in (1,2,4)],
            "[Assumed]":["fixed phase readout and stream flux convention","signed mixed work and local equilibrium",
                         "one optical geometry","static spherical linearization and boundary conditions"]}

def save(path, data):
    with (path/"results.json").open("x") as f:
        json.dump(data,f,indent=2)
    for name, columns in [("profile",["r","inward_over_gain","outward_over_gain"]),
                          ("exterior",["radius_ratio","area_ratio","magnitude_ratio"])]:
        with (path/(name+".csv")).open("x",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["[Calculated]",*columns])
            writer.writerows([["[Calculated]",*row] for row in data["[Calculated] "+name]])
