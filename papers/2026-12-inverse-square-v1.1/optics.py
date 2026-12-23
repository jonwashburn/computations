"""Exact algebra and rational plot samples. No network or data files."""
import csv
from functools import lru_cache
import json
import sys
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
    for t in a.H-turn(-z):
        zero(t)
    one = a*seed
    i1, i2 = map(weight,one)
    zero((1+q)*i1-1)
    zero((1+q)*i2-q)
    left, right = a*b*seed, b*a*seed
    for sign, state in [(-1, left), (1, right)]:
        zero(state[0]*(1+q) - (1+sign*s.I*q))
        zero(state[1]*(1+q) - (1+s.I)*z)
        zero(weight(state[0])*(1+q)**2 - (1+q**2))
        zero(weight(state[1])*(1+q)**2 - 2*q)
    mean = (left[0]+right[0])/2
    zero(mean*(1+q)-1)
    zero((right[0]-left[0])/mean - 2*s.I*q)
    zero((right[0]-left[0])/mean - 2*s.I*i2/i1)
    rows = []
    for label, u, v in [('i then 1', s.I, 1), ('1 then i', 1, s.I)]:
        state = turn(v)*turn(u)*seed
        last = turn(-1)*state
        rows.append([label, str(weight(state[0])), str(weight(state[1])), str(weight(last[0]))])
    return rows

def single():
    """q, final two weights, one-turn reading and coherent reading."""
    rows = []
    seed = s.Matrix([1,0])
    for q in (s.Integer(2),s.Rational(1,2)):
        a,b = turn(s.sqrt(q)),turn(s.I*s.sqrt(q))
        u,v = map(weight,a*seed)
        left,right = a*b*seed,b*a*seed
        jump = s.simplify(s.im(2*(right[0]-left[0])/(right[0]+left[0])))
        zero(jump-2*v/u)
        rows.append(list(map(str,[q,*map(weight,right),2*v/u,jump])))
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
    beta = s.Symbol("beta",complex=True)
    signal = 2*(beta*det)*s.conjugate(beta*det)
    zero(signal-4*beta*s.conjugate(beta)*(K.T*eta*L)[0])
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
    # Full price. Q is the rate-weighted sum of signals, nu the sum of rates.
    nu = s.Symbol("nu", nonnegative=True)
    event = cost(N(o*x)*N(y))
    zero(event-cost(N(y))-o*x*y-cost(N(o*x)))
    event_slope = event.diff(x)
    zero(event_slope-o*y-o**2*x)
    # Constants independent of x drop out of the minimization.
    full = W+h**2*nu*cost(N(o*x))
    source = s.expand((full.diff(x).subs(x,S)-4*S+sum(edge))/h**2)
    zero(source-o*Q-nu*o**2*S)
    X,Y = s.symbols("X Y")
    field = sum(s.Symbol(f"c{i}{j}")*X**i*Y**j for i in range(5) for j in range(5-i))
    samples = [field.subs({X:i,Y:j}) for i,j in [(h,0),(-h,0),(0,h),(0,-h)]]
    trace = s.diff(field,X,2)+s.diff(field,Y,2)
    finite = (sum(samples)-4*field.subs({X:0,Y:0}))/h**2
    zero(s.limit(finite,h,0)-trace.subs({X:0,Y:0}))
    return {"event derivative":str(s.expand(event_slope)), "full source":str(source),
            "notation":"o = sigma, x = trial value, y = contact signal, S = center"}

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

ETA = s.diag(1,-1,-1,-1)

def metric(phi,psi,xyz):
    """Linearize about flat spacetime. Products of connections are second order."""
    u = (s.Symbol("time"),*xyz)
    h = s.diag(2*phi,2*psi,2*psi,2*psi)
    @lru_cache(None)
    def gamma(i,j,k):
        return ETA[i,i]*(h[i,j].diff(u[k])+h[i,k].diff(u[j])-h[j,k].diff(u[i]))/2
    def riemann(a,b,c,d):
        return gamma(a,d,b).diff(u[c])-gamma(a,c,b).diff(u[d])
    ricci = s.Matrix(4,4,lambda b,d: sum(riemann(a,b,a,d) for a in range(4)))
    def screen(axis):
        # -R(K,E_i,K,E_j) for K = e_0 + e_axis. Lower the first index.
        transverse = [i for i in range(1,4) if i != axis]
        return s.Matrix([[-sum(ETA[a,a]*riemann(a,i,c,j)
                               for a in (0,axis) for c in (0,axis))
                          for j in transverse] for i in transverse])
    return ricci,screen,gamma

def compare(H,expected,ricci,axis):
    for entry in H-expected:
        zero(entry)
    K = s.eye(4)[:,0]+s.eye(4)[:,axis]
    zero(H.trace()-(K.T*ricci*K)[0])

def solve_gradient(kappa,mass,r):
    f = s.Symbol("gradient")
    solution, = s.solve(8*s.pi*r**2*f-kappa*mass,f)
    return solution

def exterior(kappa,mass,radius,start):
    """Compare three exterior radii at one fixed mass and signed coupling."""
    values = list(map(s.sympify,(kappa,mass,radius,start)))
    kappa,mass,radius,start = values
    if not (all(v.is_real and v.is_finite for v in values)
            and kappa.is_nonzero and mass.is_positive and radius.is_nonnegative
            and (start-radius).is_positive):
        raise ValueError("Require finite nonzero coupling, positive mass and start > radius >= 0")
    rows = []
    for i in (1,2,4):
        r = i*start
        a = -solve_gradient(kappa,mass,r)
        zero(8*s.pi*r**2*a+kappa*mass)
        area = 4*s.pi*r**2
        if i == 1:
            a0,area0 = a,area
        rows.append([i,int(s.cancel(area/area0)),str(s.simplify(abs(a/a0)))])
    return rows

def ray_equations():
    # Local Taylor coefficients at a point on the positive x axis.
    xyz = x,y,z = s.symbols("x y z", real=True)
    A,B,C,D,p = s.symbols("A B C D f")
    phi = p*x+(A*x**2+B*(y**2+z**2))/2
    psi = (C*x**2+D*(y**2+z**2))/2
    R,screen,gamma = metric(phi,psi,xyz)
    assert R == s.diag(A+2*B,2*C+2*D-A,C+3*D-B,C+3*D-B)
    radial,side = screen(1),screen(2)
    compare(radial,s.diag(B+C+D,B+C+D),R,1)
    compare(side,s.diag(A+C+D,B+2*D),R,2)
    acceleration = -gamma(1,0,0).subs(x,0)
    zero(acceleration+p)
    G00 = R[0,0]-(ETA*R).trace()/2
    zero(G00-2*(C+2*D))
    details = {"radial screen (y,z)":str(radial), "tangential screen (x,z)":str(side),
               "radial trace":str(radial.trace()), "tangential trace":str(side.trace()),
               "slow geodesic acceleration":str(acceleration)}
    return details,(A,B,C,D),radial.trace(),side.trace(),G00

def field():
    details,(A,B,C,D),radial,side,G00 = ray_equations()
    r = s.Symbol("r",positive=True)
    x = s.Symbol("x",real=True)
    f,g = (s.Function(name)(r) for name in ('f','g'))
    sub = {A:f.diff(r), B:f/r, C:g.diff(r), D:g/r}
    zero((side-radial).subs(sub)-r*s.diff((f-g)/r,r))
    zero(radial.subs(sub).subs(g,f).doit()*r**2-2*s.diff(r*r*f,r))
    rho = s.Function("rho")
    M = 4*s.pi*s.Integral(x**2*rho(x),(x,0,r))
    k,c = s.symbols("kappa c0",real=True)
    f0 = solve_gradient(k,M,r)
    zero(s.diff(r**2*f0,r)-k*r**2*rho(r)/2)

    # Without falloff, g=f-c*r. Integrate the extra term from the regular center.
    ode = radial.subs(sub).subs(g,f-c*r).doit()
    zero(ode-2*(f.diff(r)+2*f/r-2*c))
    F = f0+s.integrate(2*c*x**2,(x,0,r))/r**2
    G = F-c*r
    mode = {A:F.diff(r), B:F/r, C:G.diff(r), D:G/r}
    for ray in (radial,side):
        zero(ray.subs(mode)-k*rho(r))
    lam = s.simplify(k*rho(r)-G00.subs(mode))
    zero(lam-2*c)
    zero(F-f0-2*c*r/3)
    zero(G-f0+c*r/3)

    # First-order time component when test bodies follow a different metric.
    e,eps = s.symbols("e epsilon")
    phi,chi = (s.Function(name)(r) for name in ("Phi","chi"))
    clock = (1+2*e*chi)*(1+2*e*phi)
    a = -clock.diff(e).subs(e,0).diff(r)/2
    zero(a+phi.diff(r)+chi.diff(r))
    slip = (a+phi.diff(r)).subs(chi,-eps/(2*r**2)).doit()
    zero(slip+eps/r**3)
    boundary = {"regular gradient":str(f0), "extra f":str(F-f0), "extra g":str(G-f0),
                "Lambda":str(lam), "extra acceleration":str(f0-F),
                "conformal acceleration":str(a), "example extra acceleration":str(slip)}
    return details,boundary

def radial():
    """Signed density example in units of the positive gain."""
    r = s.Symbol("r",positive=True)
    x = s.Symbol("x",real=True)
    density=6/(1+r)**4
    m=s.integrate(4*s.pi*density.subs(r,x)*x*x,(x,0,r))
    fields=[]
    for sign in [1,-1]:
        gradient=s.factor(solve_gradient(sign,m,r))
        zero(gradient-sign*r/(1+r)**3)
        zero(gradient.diff(r)+2*gradient/r-sign*density/2)
        assert s.limit(gradient,r,0)==s.limit(gradient,r,s.oo)==0
        fields.append(-gradient)
    zero(sum(fields))
    return [[str(v),str(fields[0].subs(r,v)),str(fields[1].subs(r,v))]
            for v in (s.Rational(i,30) for i in range(181))]

def primitive(mu,b,z):
    t = z/s.sqrt(b**2+z**2)
    return mu*(3*t-t**3)/b**2

def integrated():
    xyz = x,y,z = s.symbols("x y z",real=True)
    phi,psi = (s.Function(name)(*xyz) for name in ("Phi","Psi"))
    R,screen,_ = metric(phi,psi,xyz)
    spatial = s.eye(3)*s.hessian(psi,xyz).trace()+s.hessian(psi-phi,xyz)
    for entry in R-s.diag(s.hessian(phi,xyz).trace(),spatial):
        zero(entry)
    H = screen(3)
    compare(H,s.hessian(phi+psi,(x,y))+s.eye(2)*psi.diff(z,2),R,3)
    c = s.Symbol("c")
    assert s.hessian(c*(x**2+y**2)/2,(x,y)) == c*s.eye(2)

    # Differentiate before restricting to the exterior line x=b, y=0.
    b,b0,L = s.symbols("b b0 L",positive=True)
    mu = s.Symbol("mu",real=True,nonzero=True)
    position = s.Matrix(xyz)
    r = s.sqrt(position.dot(position))
    V = -mu/r
    hessian = s.hessian(V,xyz)
    formula = mu*(r**2*s.eye(3)-3*position*position.T)/r**5
    for entry in hessian-formula:
        zero(entry)
    point = {x:b,y:0}
    axis = s.simplify(hessian[2,2].subs(point).subs(z,0))
    zero(axis-mu/b**3)
    zero(axis.diff(b)+3*mu/b**4)
    tide = H.subs({phi:V,psi:V}).doit().subs(point).applyfunc(s.simplify)
    direct = 2*hessian[:2,:2]+s.eye(2)*hessian[2,2]
    for entry in tide-direct.subs(point):
        zero(entry)
    kernel = 3*mu*b**2/(b**2+z**2)**s.Rational(5,2)
    for entry in tide-s.diag(-kernel,kernel):
        zero(entry)
    P = primitive(mu,b,z)
    zero(s.simplify(P.diff(z)-tide[1,1]))
    lo,hi = (s.limit(P,z,end) for end in (-s.oo,s.oo))
    zero(lo+2*mu/b**2)
    zero(hi-2*mu/b**2)
    finite = s.factor(P.subs(z,L)-P.subs(z,-L))
    integral = s.limit(finite,L,s.oo)
    zero(integral-(hi-lo))
    zero(integral-4*mu/b**2)
    U = 4*mu*s.log(b/b0)
    log_hessian = s.hessian(U.subs(b,s.sqrt(x**2+y**2)),(x,y)).subs(point)
    for entry in log_hessian-s.diag(-integral,integral):
        zero(entry)
    zero(U.diff(b,2)+integral)
    zero(U.diff(b)/b-integral)
    return {"general screen":str(H), "Psi_zz at (b,0,0)":str(axis),
            "derivative along axis":str(axis.diff(b)), "local tide":str(tide),
            "tangential primitive":str(P), "primitive at -infinity":str(lo),
            "primitive at +infinity":str(hi), "integral on [-L,L]":str(finite),
            "integrated tide":str(s.diag(-integral,integral)),
            "projected log Hessian":str(log_hessian)}

def results():
    rows = pair()
    sources()
    full = balance()
    geometry()
    curvature,boundary = field()
    gain,mass,radius,gap = s.symbols("gain M R gap",positive=True)
    start = radius+gap
    outside = exterior(gain,mass,radius,start)
    assert outside == exterior(-gain,mass,radius,start)
    return {"[Calculated] table":rows, "[Calculated] single":single(),
            "[Calculated] profile":radial(), "[Calculated] exterior":outside,
            "[Calculated] full":full, "[Calculated] curvature":curvature,
            "[Calculated] boundary":boundary, "[Calculated] integrated":integrated(),
            "[Assumed]":["fixed phase readout and stream flux convention",
                         "signed mixed work and local equilibrium",
                         "one optical geometry with a central reading for each ray",
                         "static spherical weak field, negligible pressure, regular center and falloff",
                         "slow test bodies follow geodesics of the same metric as light",
                         "exterior ratios use a fixed positive mass and nonzero coupling",
                         "projected tides use a straight line outside the source"]}

def save(path, data):
    with (path/"results.json").open("x") as f:
        json.dump(data,f,indent=2)
    for name, columns in [("profile",["r","inward_over_gain","outward_over_gain"]),
                          ("exterior",["radius_ratio","area_ratio","magnitude_ratio"])]:
        with (path/(name+".csv")).open("x",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["[Calculated]",*columns])
            writer.writerows([["[Calculated]",*row] for row in data["[Calculated] "+name]])
