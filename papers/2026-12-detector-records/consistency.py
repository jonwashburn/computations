"""Independent numerical checks of the examples, independent of typesetting."""
import cmath
from fractions import Fraction as F
from math import sin, cos, pi, sqrt, comb, isfinite, asin, cosh, acosh
import model as m


def check(x, y, tolerance=2e-12):
    if not isfinite(abs(x-y)) or abs(x-y) > tolerance:
        raise ArithmeticError(f'Mismatch {x} vs {y}')


def profile(n, delay, phase=0):
    """Direct n=2 mode settings or powers from the trace for other n."""
    p = (F(2,7), F(3,7), F(2,7)) if n == 2 else m.powers(n, 2)
    a = [sqrt(x) for x in p]
    b = [x*cmath.exp(1j*(phase + j*(delay-pi))) for j,x in enumerate(a,1)]
    return a,b


def pulse(state, hand, vector, units):
    """Exact-area exchange in the one-excitation basis, units of pi/2."""
    if hand not in (0,1) or units not in (0,1,2) or len(state) != len(vector)+2:
        raise ValueError('Invalid pulse')
    check(sum(abs(x)**2 for x in vector),1)
    c,s = (1,0,-1)[units], (0,1,0)[units]
    beam = sum(x.conjugate()*y for x,y in zip(vector,state[2:]))
    new = list(state)
    new[hand] = c*state[hand]-1j*s*beam
    for j,x in enumerate(vector):
        new[2+j] += x*((c-1)*beam-1j*s*state[hand])
    check(sum(abs(x)**2 for x in new),1)
    return new


def receiver(a,b,Afirst,k=None):
    if type(Afirst) is not bool or not a or len(a)!=len(b):
        raise ValueError("Expected a clock order and equal mode counts")
    program = ([(1,1)] if k is None else
               [(1,0)] + [(2,2),(0,2),(2,0)]*m.natural(k) + [(1,1)])
    v = [1,0]+[0]*len(a)
    for pair in program:
        for i in ((0,1) if Afirst else (1,0)):
            v = pulse(v,i,(a,b)[i],pair[i])
    return abs(v[1])**2


def propagate(t, z):
    """The cut experiment, in the A,F plane."""
    check(abs(z),1)
    a,f = cmath.exp(-1j*t)*z/sqrt(2), -1j/sqrt(2)
    return abs((f-1j*a)/sqrt(2))**2


def geometry(t, r, eps):
    """Compute the two complex Gaussian integrals and check the separated bound."""
    if r <= abs(t) or eps <= 0:
        raise ValueError("Need strict spacelike separation and positive damping")
    by_modes = pi/(eps+1j*(t+r))*pi/(eps+1j*(t-r))/pi**3
    q = t*t-r*r
    g = 1/(q-eps**2-2j*eps*t)
    check(by_modes, -g/pi)
    check(by_modes.conjugate(), -1/(q-eps**2+2j*eps*t)/pi)
    bound = m.separated_bound(eps, -q, abs(t))
    if abs(g-1/q)>float(bound)+1e-15:
        raise ArithmeticError("Spacelike bound")
    return by_modes


def crosschecks():
    rows = []
    for n in (0,1,2,3,4,8):
        crest = 1/cosh(n*acosh(2))
        check(crest,1/m.chebyshev(n,2))
        peaks = []
        for j in range(97):
            delay = pi*(j/48-1)/3
            a,b = profile(n,delay)
            z = sum(x*y.conjugate() for x,y in zip(a,b))
            peaks.append(abs(z))
            theta = (pi-delay)/2
            # The real polynomial on the circle evaluated by cosine addition.
            c=2*cos(theta)
            t0,t1=1,c
            for _ in range(n):
                t0,t1=t1,2*c*t1-t0
            check(z,cmath.exp(1j*(n+2)*theta)*t0*crest)
            if abs(z) > crest+2e-12:
                raise ArithmeticError('Peak')
            if n in (2,4,8) and j % 8 == 0:
                # A global receiver phase and a nonzero delay exercise complex phases.
                a,b = profile(n,delay,0.37)
                for k in (None,0,1,2,5):
                    for left in (True,False):
                        p = receiver(a,b,left,k)
                        target = ((abs(z)**2 if left else 0) if k is None else
                                  (0 if left else sin((4*k+1)*asin(abs(z)))**2))
                        check(p,target)
        check(max(peaks),crest)
        rows.append((m.CALC, 'sample_peak_n'+str(n), f'{max(peaks):.10f}'))
    a,b = profile(2,0)
    _,examples,*_ = m.examples()
    for k,(_,slots,p,q) in zip((None,0,1,2),examples):
        for left,target in [(True,p),(False,q)]:
            value = receiver(a,b,left,k)
            check(value,target)
            rows.append((m.CALC,'B_up_'+str(slots)+'_slots_'+('A' if left else 'B')+'_first',
                         f'{value:.10f}'))
    for z in (1,-1,1j,-1j):
        for t in (0,pi/2):
            check(propagate(t,z),(1+(cmath.exp(-1j*t)*z).real)/2)
    for tag,z in [('same',1),('opposite',-1)]:
        rows.append((m.CALC,'cut_'+tag,f'{propagate(0,z):.10f}'))
    # Either arm with an orthogonal copy has final weight 1/4.
    p_distinct = 2*abs((-1j/sqrt(2))/sqrt(2))**2
    check(p_distinct,F(1,2))
    rows.append((m.CALC,'cut_with_copy',f'{p_distinct:.10f}'))
    for d in (0,1,-1,2,-2):
        for e in (F(1,10),F(1,100),F(1,1000)):
            z = geometry(d,5,e)
            rows.append((m.CALC,'modes_t'+str(d)+'_eps'+str(e),f'{z.real:.10f}{z.imag:+.10f}i'))
    return rows


if __name__ == '__main__':
    values = crosschecks()
    m.write('crosschecks.csv',['quantity','value'],values)
    print(m.CALC, 'Pulse, overlap, preparation and light-integral checks passed.')
