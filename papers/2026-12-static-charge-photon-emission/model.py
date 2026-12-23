"""Directional photon density from the prescribed returning pulse. Standard library."""
from fractions import Fraction as F
from math import cos, sin, radians, pi, factorial, isfinite, fsum
import csv
from pathlib import Path

BETA = F(3, 5)
ANGLES = {0: F(1), 30: F(3, 4), 60: F(1, 4), 90: F(0)}
RATIOS = (F(1), F(3, 2))
PLACES = 6
CALC = '[Calculated]'
INPUT = '[Model input / derived bound]'
ASSUME = '[Assumed]'
EST = '[Estimated]'


def quadrature(theta, r, beta, n=2048):
    """Simpson comparison on the full phase, including the time delay.
    Restricted to the displayed instrument range. Not an extrapolator."""
    if (not all(isfinite(x) for x in (theta, r, beta))
            or not 0 <= theta <= 180 or not 0 < r <= 4 or not abs(beta) < 1
            or type(n) is not int or n % 2 or not 128 <= n <= 131072):
        raise ValueError('Outside the prescribed domain or panel range')
    mu = cos(radians(theta))
    h = 2*pi/n
    real, imag = [], []
    for i in range(1, n):
        x = h*i
        a = (4 if i % 2 else 2)*sin(x)
        arg = r*(x - beta*mu*(1-cos(x)))
        real.append(a*cos(arg))
        imag.append(a*sin(arg))
    return r*(1-mu**2)*(h/(3*pi))**2*(fsum(real)**2 + fsum(imag)**2)


def pi_bracket():
    """Machin identity, alternating arctangent series, 26 terms each."""
    def atan(d):
        s = sum(F((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(26))
        return s, s + F(1, 53*d**53)
    a, b = atan(5)
    c, d = atan(239)
    return 16*a - 4*d, 16*b - 4*c


def interval(deg, ratio, beta=BETA):
    """Enclose the table value using exact fractions. No trig library here.
    Drop the global phase and expand exp(i a cos x) with a = r beta mu.
    In sin x cos^k x every exponential frequency is integral. At r=1
    their integrals vanish except for the constant Fourier term, which
    gives i*pi times an integer dyadic coefficient. At r=3/2 integrate
    each shifted exponential as 2i/(r+m). The odd powers of a multiply
    the component in quadrature with the even powers. Square separately.
    """
    if (type(deg) is not int or deg not in ANGLES or type(ratio) is not F
            or ratio not in RATIOS or type(beta) is not F or not abs(beta) < 1):
        raise ValueError('No series certificate for this input')
    mu2 = ANGLES[deg]
    a2 = ratio**2 * beta**2 * mu2
    degree = 26
    even = odd = F()
    coeff = {0: F(1)}
    for k in range(degree+1):
        # coeff[m] is the coefficient of exp(i m x) in cos^k x.
        if ratio == 1:
            integral = coeff.get(0, F()) - coeff.get(-2, F())
        else:
            integral = sum(w*(1/(ratio+m+1) - 1/(ratio+m-1))
                           for m, w in coeff.items())
        term = integral*(-a2)**(k//2)/factorial(k)
        if k % 2:
            odd += term
        else:
            even += term
        coeff = {m: (coeff.get(m-1, F()) + coeff.get(m+1, F()))/2
                 for m in range(-k-1, k+2, 2)}
    square = even**2 + a2*odd**2
    pl, ph = pi_bracket()
    lo, hi = ((square, square) if ratio == 1 else
              (square/ph**2, square/pl**2))
    # For real phase the Taylor remainder is bounded by |a|^27/27!.
    # Integral |sin x| = 4. Bound the error in |I/pi|^2 using |I| <= 4.
    eps = 4*abs(ratio*beta)**(degree+1)/factorial(degree+1)/pl
    err = eps*(8/pl + eps)
    factor = ratio*(1-mu2)
    return factor*max(0, lo-err), factor*(hi+err)


def rounded(lo, hi):
    scale = 10**PLACES
    n = int(lo*scale + F(1, 2))
    if not 0 <= lo <= hi or not n-F(1,2) < lo*scale <= hi*scale < n+F(1,2):
        raise ArithmeticError('Rounding enclosure straddles a boundary')
    return f'{n//scale}.{n%scale:0{PLACES}d}'


def rows():
    for deg in ANGLES:
        row = [str(deg)]
        for ratio in RATIOS:
            lo, hi = interval(deg, ratio)
            entry = rounded(lo, hi)
            for n in (1024, 2048):
                val = quadrature(deg, float(ratio), float(BETA), n)
                if abs(val-float(lo)) > 5e-10 or f'{val:.{PLACES}f}' != entry:
                    raise ArithmeticError(f'Series and Simpson disagree at {deg}, {ratio}')
            row.append(entry)
        yield row


def generate(out):
    out = Path(out)
    with (out/'angles.csv').open('x', newline='') as fp:
        w = csv.writer(fp, lineterminator='\n')
        w.writerow(['provenance', 'theta_deg', 'ratio_1', 'ratio_3_over_2'])
        for row in rows():
            w.writerow([CALC, *row])
    with (out/'enclosures.csv').open('x', newline='') as fp:
        w = csv.writer(fp, lineterminator='\n')
        w.writerow(['provenance', 'theta_deg', 'ratio', 'lower_fraction', 'upper_fraction'])
        for deg in ANGLES:
            for ratio in RATIOS:
                w.writerow([CALC, deg, str(ratio), *interval(deg, ratio)])
    with (out/'trajectory.csv').open('x', newline='') as fp:
        w = csv.writer(fp, lineterminator='\n')
        w.writerow(['provenance', 't_over_T', 'position_over_peak'])
        for i in range(101):
            x = i/100
            w.writerow([CALC, f'{x:.2f}', f'{(1-cos(2*pi*x))/2:.12f}'])
    print(ASSUME, 'Prescribed returning pulse and a shared coupling. See main.tex.')
    print(INPUT, 'beta = 3/5 and the two frequency ratios from Table 1.')
    print(CALC, 'Wrote angles.csv and enclosures.csv. Eight rounding intervals pass.')
