"""Algebraic examples and numerical comparisons, distinct from the interval table."""
from math import atan, cos, sin, pi, exp, fsum, isfinite
from csv import writer
from model import BETA, CALC, INPUT, ASSUME


def simpson(f, a, b, n=8192):
    if n % 2 or not 2 <= n <= 131072 or not all(map(isfinite, (a, b))) or a >= b:
        raise ValueError('Invalid quadrature')
    dx = (b-a)/n
    return (f(a)+f(b)+fsum((2 if i % 2 == 0 else 4)*f(a+i*dx)
                           for i in range(1, n)))*dx/3


def spectrum_integral(beta, drive=1., cut=128, samples=1024, angles=32):
    """Frequency integration of Eq. (16) on 0..cut, in natural units.

    Set c = hbar = kappa = Q = Omega = 1. Use mu symmetry for this pulse.
    Midpoints in frequency, Simpson in time and mu. Accumulate only positive
    frequencies. The sample spacing and cutoff are fixed for this comparison.
    """
    if not (beta == 0.6 and isfinite(drive) and 0 <= drive <= 2
            and (cut, samples, angles) == (128, 1024, 32)):
        raise ValueError('Outside the reference comparison')
    T = 2*pi
    dw = 0.25
    h = T/samples
    nodes = [(i*h, beta*(1-cos(i*h)), beta*sin(i*h)*h*(4 if i % 2 else 2)/3)
             for i in range(1, samples)]
    bands = (cut//2, cut)
    def at(mu):
        # The endpoints have zero current. Keep the travel delay in the phase.
        data = [(x-mu*z, amp) for x, z, amp in nodes]
        layers = []
        for j in range(int(cut/dw)):
            omega = dw*(j+0.5)
            real = imag = 0.
            for delay, amp in data:
                arg = omega*delay
                real += amp*cos(arg)
                imag += amp*sin(arg)
            D = drive*omega*(1-mu**2)*(real**2+imag**2)/(4*pi*pi*T)
            layers.append(omega*D*dw)
        return tuple(fsum(layers[:int(w/dw)]) for w in bands)
    samples_mu = [at(i/angles) for i in range(angles+1)]
    def integrate(v):
        return (v[0]+v[-1]+fsum((4 if i % 2 else 2)*v[i]
                 for i in range(1, angles)))/(3*angles)
    return tuple(2*pi*2*integrate(column) for column in zip(*samples_mu))


def absolute_density(strength, beta):
    """Broadside at Omega = 1, per Hz per sr per pulse duration in seconds."""
    if not (isfinite(strength) and 0 <= strength <= 2 and abs(beta) < 1):
        raise ValueError('Outside the reference comparison')
    T = 2*pi
    re = simpson(lambda t: beta*sin(t)*cos(t), 0, T)
    im = simpson(lambda t: beta*sin(t)*sin(t), 0, T)
    return 2*pi*strength*(re*re+im*im)/(4*pi*pi*T)


def run(out):
    def test(name, result, comparison, atol=2e-10, method='identity or example'):
        if not all(map(isfinite, (result, comparison))) or abs(result-comparison) > atol:
            raise ArithmeticError(name)
        out.writerow([CALC, method, name, '%.12g' % result, '%.12g' % comparison, atol])
    test('nearest shell', 2*sum(i*i+j*j+k*k == 1 for i in (-1,0,1)
                              for j in (-1,0,1) for k in (-1,0,1)), 12)
    for b in (0, 1, 2):
        # Off-diagonal entries give the first derivatives, up to -i.
        col = [0, 1, b]
        test('matter coefficient b='+str(b), abs(col[1])**2, 1)
        test('photon coefficient b='+str(b), abs(col[2])**2, b*b)
    for j, z in enumerate(((1, 0), (0, 1), (1, 1), (1, 1j))):
        test('probe '+str(j+1), sum(abs(u)**2 for u in z), (1, 1, 2, 2)[j])
    # Gaussian in four coordinates. Compare to its image on the cone.
    def integral(*args):
        test(*args, method='quadrature')
    integral('phase quotient', pi**2, pi/4*4*pi*simpson(lambda k:k*exp(-k), 0, 45, 32768))
    C = 1/pi**3
    test('unit charge', C*pi**3, 1)
    test('response coefficient', C*pi/4, 1/(4*pi**2))
    r, damp = 1.25, 0.75
    def static_integral(x):
        if x == 1:
            return 0
        t = x/(1-x)
        return -2*(C*pi**2/(r*r+(damp+1j*t)**2)).imag/(1-x)**2
    integral('regulated phase', simpson(static_integral,0,1), 2*C*pi**2*atan(r/damp)/r)
    L, K = 3, 2*pi/3
    g = 4*pi/L**3
    integral('folded layer after u=1/s', 2*pi/L**3*simpson(
         lambda u:u*exp(-K**2*u*u/4),0,12), g/K**2)
    test('one signed cell', g/(2*K), (2*pi/L)**3/(4*pi*pi*K))
    test('phase difference', g*((2-2*cos(pi))-(2-2*cos(pi/2)))/K**2, 2*g/K**2)
    test('ball density c=R=1', 2/(2*pi)**3*(4*pi/3), 1/(3*pi*pi))
    test('per hertz c=nu=1', 2*pi*(2*pi)**2/pi**2, 8*pi)
    integral('broadside prefactor', simpson(lambda x:sin(x)**2,0,2*pi)**2/(4*pi*pi*2*pi),
         1/(8*pi))
    for q in (0., float(BETA), -0.25):
        integral('angular integration y='+str(q),
             simpson(lambda m:(1-m*m)/(1-m*q)**5, -1, 1),4/(3*(1-q*q)**3))
        integral('mean power factor beta='+str(q),
             2/3*simpson(lambda t:cos(t)**2/(1-q*q*sin(t)**2)**3,0,2*pi)/(2*pi),
             (4-3*q*q)/(12*(1-q*q)**1.5))
    beta = float(BETA)
    for charge, value in ((1, 0.09), (2, 0.18)):
        integral('broadside per Hz, q^2='+str(charge), absolute_density(charge, beta), value)
    full = beta**2*(4-3*beta**2)/(12*(1-beta**2)**1.5)
    low, high = spectrum_integral(beta)
    if not 0 < low < high < full or full-high > .55*(full-low):
        raise ArithmeticError('Spectral integral cutoff comparison')
    # Diagnostic tolerances for the finite bands. These are not tail bounds.
    for cutoff, value in [(64, low), (128, high)]:
        test('power to '+str(cutoff)+' Omega vs all frequencies', value, full,
             full*(0.01 if cutoff == 64 else 0.005), method='finite band quadrature')
    def power_at(mu):
        def accel(x):
            return (beta*cos(x))**2/(1-mu*beta*sin(x))**5
        return (1-mu*mu)*simpson(accel, 0, 2*pi, 256)
    integral('power after Parseval', simpson(power_at, -1, 1, 1024)/(4*pi), full)
    test('small speed coefficient', 4/12, 1/3)
    test('projection only at thirty degrees', sin(pi/6)**2, 1/4)


if __name__ == '__main__':
    print(ASSUME, 'Common coupling, vacuum oscillators and the stated phase prescription.')
    print(INPUT, 'Reference equations and geometric identities in main.tex.')
    with open('comparisons.csv', 'x', newline='') as f:
        w = writer(f, lineterminator='\n')
        w.writerow(('provenance', 'method', 'quantity', 'evaluation', 'reference', 'absolute_tolerance'))
        run(w)
    print(CALC, 'Numerical spot checks of coefficients pass. See comparisons.csv.')
