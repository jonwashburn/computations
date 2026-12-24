"""Supplementary calculations at fixed settings. No asymptotic extrapolation."""
from cmath import exp
from math import pi, sin, cos, sqrt, isfinite, ceil
import model as m
import consistency as c


def interval(x, width, a, b, source, sink, parts):
    """Piecewise constant Schrodinger evolution. a and b include the interval length."""
    steps = max(1, ceil(parts*(width*len(source)+abs(a)+abs(b))))
    z = -1j/steps

    def apply(v):
        w = [0j,0j]+[width*j*q for j,q in enumerate(v[2:],1)]
        for k, (area, beam) in enumerate(((a, source),(b, sink))):
            w[k] = area*sum(t.conjugate()*u for t,u in zip(beam,v[2:]))
            for j,t in enumerate(beam,2):
                w[j] += area*t*v[k]
        return w
    # Each substep has generator norm <= 1/parts. Sum through order 18.
    for _ in range(steps):
        term = list(x)
        for j in range(1,19):
            term = [q*z/j for q in apply(term)]
            x = [u+v for u,v in zip(x,term)]
    c.check(sum(abs(q)**2 for q in x),1)
    return x


def live(power, width, speed, parts, program, delay=0):
    """Evolve the actual finite pulses. Includes overlapping supports and returns."""
    m.zero_delay(power)
    if not (0 < width <= 1 and abs(speed) <= 1/3 and 2 <= parts <= 16
            and all(isfinite(x) for x in (width, speed, delay)) and abs(delay) < pi):
        raise ValueError("Test domain")
    source = [sqrt(w) for w in power]
    sink = [u*exp(1j*j*pi*(speed-1)) for j,u in enumerate(source,1)]
    state = [1,0]+[0]*len(power)
    starts = [0, delay-speed*pi]
    boundaries = sorted(set(starts+[t+width for t in starts]))
    for pair in program:
        end = boundaries[0]
        state[2:] = [x*exp(-1j*j*end) for j,x in enumerate(state[2:],1)]
        for lo,hi in zip(boundaries,boundaries[1:]):
            h = hi-lo
            a,b = [pair[k]*pi*h/(2*width) if t <= (hi+lo)/2 < t+width else 0
                   for k,t in enumerate(starts)]
            state = interval(state,h,a,b,source,sink,parts)
            end = hi
        # Interaction picture for the next slot. All start phases repeat.
        state[2:] = [x*exp(1j*j*end) for j,x in enumerate(state[2:],1)]
    return abs(state[1])**2


def pulse_rows():
    prog = [(1,0)]+[(2,2),(0,2),(2,0)]*2+[(1,1)]
    cases = [('three',m.powers(2,2)),('flat',[m.F(1,3)]*3),('nine',m.powers(8,2))]
    rows = []
    for name,p in cases:
        peak = (1/3 if name == 'flat' else 1/m.chebyshev(len(p)-1,2))
        bound = 4*float(peak)*sum(a*b for a,b in prog)*(pi/2)**2
        for width,v in [(1e-5,1/3),(.3,.04)]:
            # The latter pair overlaps for > half of its duration on each clock.
            if width == .3 and not 0 < pi*v < width/2:
                raise ArithmeticError("Lost overlap")
            pa,pb = [live(p,width,u,2,prog) for u in (-v,v)]
            qa,qb = [live(p,width,u,4,prog) for u in (-v,v)]
            c.check(pa,qa)
            c.check(pb,qb)
            if abs(pa-pb) > bound+2e-12:
                raise ArithmeticError("Probability exceeds sum bound")
            if v == 1/3:
                a = [sqrt(x) for x in p]
                b = [(-1)**j*x for j,x in enumerate(a,1)]
                error = 8*len(p)*len(prog)*width
                c.check(pa,c.receiver(a,b,True,2),error)
                c.check(pb,c.receiver(a,b,False,2),error)
                if name == 'three' and pb-pa <= .919:
                    raise ArithmeticError("Positive width margin")
                if name == 'nine':
                    c.check(c.receiver(a,b,False,2),m.echo(abs(m.zero_delay(p)),2))
            for key,x in [('width',width),('speed_magnitude',v),('p_negative',pa),
                          ('p_positive',pb),('bound',bound)]:
                rows.append((m.ASSUME if key in ('width','speed_magnitude') else m.CALC,
                             f'{name}_{"overlap" if v<.1 else "ordered"}_{key}',f'{x:.12g}'))
    return rows

# Two unit charges. A straight history H and two one-sided alternatives P and Q.
# All times, rates, damping and phases refer to the lab. L=5, d=2.
def detour(t,side,moving):
    if not moving:
        return (t,5*side,0.,0.)
    h = (.27,.32)[side]
    f = (.35,-.35)[side]
    u = sin(pi*t/2)**2
    z = h*(1+f*(t-1))*u
    v = h*((1+f*(t-1))*pi/2*sin(pi*t)+f*u)
    if not abs(v) < 1:
        raise ArithmeticError('Superluminal')
    return (t,5*side,z,v)


def mode_pair(a,b,eps):
    """Integral of [J(a),J(b)], using the two Gaussian factors independently."""
    t,x,z,v = a
    u,y,w,s = b
    r = sqrt((y-x)**2+(w-z)**2)
    return (1-v*s)/(pi*(eps+1j*(u-t+r))*(eps+1j*(u-t-r)))


def seed(b,eps,panels):
    """Integral of [X,J(b)]. Integrate the damping from eps to infinity for 1/kappa."""
    t,x,z,_ = b
    ans = 0j
    for j in range(panels):
        u = (j+.5)/panels
        # damping eps + (1-u)/u. Its Jacobian cancels the u^2 from the two factors.
        for a in [0,5]:
            r = sqrt((x-a)**2+z*z)
            ans += -1j/(pi*(1-u+u*(eps+1j*(t+r)))*(1-u+u*(eps+1j*(t-r))))
    return ans/panels


def path_grid(eps,n):
    """Midpoint time quadrature. Self-action diagonal squares have half weight."""
    if not (.25 <= eps <= 1 and 32 <= n <= 512):
        raise ValueError('Only the specified positive damping range and grids')
    h = 2/n
    paths = [[detour(h*(i+.5),side,moving) for i in range(n)]
             for side,moving in [(0,False),(1,False),(0,True),(1,True)]]
    prep = [h*sum(seed(b,eps,2*n) for b in route) for route in paths]
    full,ordered = {},{}
    for i,source in enumerate(paths):
        for j in range(i,4):
            s,o = 0j,0j
            for k,a in enumerate(source):
                for l,b in enumerate(paths[j]):
                    val = mode_pair(a,b,eps)
                    s += val
                    if i == j and k <= l:
                        o += val*(.5 if k==l else 1)
            full[i,j] = h*h*s
            full[j,i] = full[i,j].conjugate()
            if i==j:
                ordered[i] = h*h*o
                c.check(full[i,i],2*ordered[i].real)

    P,H,Q = (2,1),(0,1),(0,3)
    def action(path,first):
        i,j = path
        return ordered[i]+ordered[j]+(full[i,j] if first==0 else full[j,i])

    def overlap(p,q,first):
        delta = sum(prep[i] for i in p)-sum(prep[i] for i in q)
        val = exp(action(p,first)+action(q,first).conjugate()
                  -sum(full[i,j] for i in p for j in q)+delta-delta.conjugate())
        if abs(val)>1+2e-12:
            raise ArithmeticError('Contrast')
        return val

    corner = exp(-full[2,3]+full[2,1]+full[0,3]-full[0,1])
    values = []
    for first in (0,1):
        z = overlap(P,Q,first)
        for path in (P,H,Q):
            c.check(overlap(path,path,first),1)
        c.check(z,overlap(P,H,first)*overlap(H,Q,first)*corner)
        c.check(z,overlap(Q,P,first).conjugate())
        values.extend([.5*(1+z.real),.5*(1+z.imag)])
    # Cross rectangle area 4, absolute |1-vw| <= 2, one pair of charges.
    bound = 2*8/pi*(eps**2+4*eps)/(5**2-2**2)**2
    for path in (P,H,Q):
        shift = action(path,0)-action(path,1)
        if abs(shift)>bound+2e-12:
            raise ArithmeticError('Order bound')
        c.check(shift.real,0)
    for i in [0,1]:
        c.check(values[i],values[2+i],4*bound)
    return values+[corner.real,corner.imag,4*bound]


def path_rows():
    labels = ['A_first_in_phase','A_first_quarter','B_first_in_phase','B_first_quarter',
              'factor_real','factor_imag','variation_bound']
    rows = []
    for e in (1,.5,.25):
        terms = []
        for n in (64,128,256):
            values = path_grid(e,n)
            key = f'damping_{e}_grid_{n}_'
            rows.extend((m.CALC,key+label,f'{x:.10f}') for label,x in zip(labels,values))
            terms.append(values)
        # This is a refinement diagnostic only, not an error enclosure.
        for a,b in zip(terms[-2],terms[-1]):
            c.check(a,b,1e-4)
    return rows


def all_rows():
    return pulse_rows()+path_rows()


if __name__ == '__main__':
    m.write('diagnostics.csv',['quantity','value'],all_rows())
    print(m.CALC,'Checked rectangular pulses and the prescribed-path quadratures.')
