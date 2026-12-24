"""Regenerate the four tables and the evaluated bounds in the paper."""
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import csv

CALC = '[Calculated]'
INPUT = '[Control]'
ASSUME = '[Assumed]'


def natural(x):
    if type(x) is not int or x < 0:
        raise ValueError("Expected a nonnegative integer")
    return x


def rational(x):
    if type(x) not in (F, int):
        raise ValueError("Expected an exact rational number")
    return F(x)


def positive(x):
    if rational(x) <= 0:
        raise ValueError("Expected a positive input")
    return F(x)


def window(v, L=5, d=2):
    """Exact windows for examples with rational Lorentz factor."""
    v, L, d = rational(v), positive(L), positive(d)
    if abs(v) >= 1 or d >= L:
        raise ValueError("Need a sublight clock and strictly separated windows")
    g2 = 1/(1-v*v)
    g = F(isqrt(g2.numerator), isqrt(g2.denominator))
    if g*g != g2:
        raise ValueError("This exact example requires rational gamma")
    a, b = (F(0), g*d), (-v*L*g, (d-v*L)*g)
    order = ('A before B begins' if a[1] < b[0] else
             'B before A begins' if b[1] < a[0] else
             'Tie' if a == b else 'Overlap or touch')
    return (v, *a, *b, order)


def masked(first):
    """Two perfect exchanges, then the common fair memory mask."""
    if first not in ('A', 'B'):
        raise ValueError("Specify the first station")
    state = 'A'
    for station in ('AB' if first == 'A' else 'BA'):
        state = {station: 'F', 'F': station}.get(state, state)
    p = [F(0)]*4
    for bit in (0, 1):
        i = 2*(bit ^ (state == 'A')) + (bit ^ (state == 'B'))
        p[i] += F(1, 2)
    return (first + ' first', *p, p[0]+p[3])


def chebyshev(n, x):
    a, b, x = F(1), rational(x), F(x)
    for _ in range(natural(n)):
        a, b = b, 2*x*b-a
    return a


def powers(n, A):
    """Numerator trace coefficients by the two-term recurrence (Eq. trace)."""
    n, A = natural(n), rational(A)
    if A <= 1:
        raise ValueError("Strictly sublight ceiling required")
    p, q = [F(2)], [A, A]
    for _ in range(n):
        plus = [A*(x+y) for x, y in zip([0]+q, q+[0])]
        p, q = q, [x-y for x, y in zip(plus, [0]+p+[0])]
    total = 2*chebyshev(n, A)
    if sum(p) != total or min(p) < 0 or len(p) != n+1:
        raise ArithmeticError("Trace is not a power distribution")
    return [x/total for x in p]


def zero_delay(power):
    if not power or any(rational(x) < 0 for x in power) or sum(power) != 1:
        raise ValueError("Invalid lamp")
    return sum((-1)**j*p for j, p in enumerate(power, 1))


def echo(w, k):
    """Square the imaginary part of (sqrt(1-w^2)+iw)^(4k+1)."""
    w = rational(w)
    if not 0 <= w <= 1:
        raise ValueError("Impossible overlap")
    r = 4*natural(k)+1
    a = sum((-1)**j*comb(r, 2*j+1)*w**(2*j+1)*(1-w*w)**(2*k-j)
            for j in range(2*k+1))
    return a*a


def decimal(x, digits=6):
    """Round nonnegative rational to nearest decimal, ties to even."""
    x, digits = rational(x), natural(digits)
    if x < 0 or digits < 1:
        raise ValueError("Expected nonnegative value and positive precision")
    scale = 10**digits
    v = round(x*scale)
    return f'{v//scale}.{v%scale:0{digits}d}'


def width_error(s, m, slots):
    if not natural(m) or not natural(slots):
        raise ValueError('Need modes and a nonempty pulse sequence')
    return 8*positive(s)*m*slots


def separated_bound(epsilon, distance_squared_margin, time):
    e, gap = positive(epsilon), positive(distance_squared_margin)
    t = rational(time)
    if t < 0:
        raise ValueError("Negative bound")
    return (e*e+2*e*t)/(gap*gap)


def before_arrival(p):
    """Three symmetric modes, delay 2π/3. Rotate the middle term to the real axis."""
    if len(p)!=3 or p[0]!=p[2] or sum(p)!=1 or min(p)<0:
        raise ValueError("Symmetric three-mode powers")
    return (rational(p[1])+F(1,2)*(rational(p[0])+rational(p[2])))**2


def controls():
    # Row labels, successive local pulse areas in units of pi/2.
    return [('Release', [(1, 0)]),
            ('One round, repeated $k$ times', [(2, 2), (0, 2), (2, 0)]),
            ('Read out', [(1, 1)])]


def examples():
    A = 2  # sin(pi/6)=1/2
    n, y = 2, 0
    p = powers(n, A)
    w = abs(zero_delay(p))
    rows = [('One pair', 1, w*w, F(0))]
    for k, desc in enumerate(('Release, read out', 'Release, one round, read out',
                              'Release, two rounds, read out')):
        rows.append((desc, 3*k+2, F(0), echo(w, k)))
    s, r = F(1, 100000), F(1, 2)
    error = width_error(s, n+1, rows[-1][1])
    gap = rows[-1][-1]-2*error
    if s+r >= 1 or gap <= F(919, 1000):  # 1 < pi/3
        raise ArithmeticError("The strict margins fail")
    return (p, rows, s, r, error, gap)


def tables():
    p, rows, s, r, error, gap = examples()
    yield 'windows.csv', ['v','A_start','A_end','B_start','B_end','order'], [
        (CALC, *window(v)) for v in (F(-3,5), 0, F(3,5))]
    yield 'masks.csv', ['order','00','01','10','11','match'], [
        (CALC, *masked(first)) for first in 'AB']
    yield 'controls.csv', ['phase','pulse_areas_in_half_pi','slot_count'], [
        (INPUT, name, ' '.join(f'{a}/{b}' for a,b in pairs),
         '3k' if len(pairs) == 3 else str(len(pairs))) for name,pairs in controls()]
    yield 'echo.csv', ['protocol','slots','A_first','B_first','B_display'], [
        (CALC, label, count, a, b, decimal(b) if count > 1 else '0')
        for label, count, a, b in rows]
    yield 'parameters.csv', ['quantity','value'], [
        (ASSUME, 'L', 5), (ASSUME, 'd', 2), (ASSUME, 'b0', 0),
        (ASSUME, 'S', F(1,3)), (ASSUME, 'n', 2), (ASSUME,'delay', 0),
        (CALC, 'A', 2), (CALC,'T2',chebyshev(2,2)),
        *((CALC, 'power_'+str(j), v) for j,v in enumerate(p,1)),
        (CALC, 'h_zero', zero_delay(p)), (CALC, 'h_arrival', sum(p)),
        (ASSUME, 'other_delay_in_half_trips', F(2,3)),
        (CALC, 'other_delay_B_up', before_arrival(p)),
        (ASSUME, 'width', s), (ASSUME, 'write_duration', r)]
    yield 'bounds.csv', ['quantity','value'], [
        (CALC,'width_plus_write',s+r), (CALC,'width_error',error),
        (CALC,'gap_lower_bound',gap), (CALC,'margin_above_0.919',gap-F(919,1000)),
        (CALC,'sensitivity_width_for_0.919',(rows[-1][-1]-F(919,1000))/(2*8*3*8))]


def write(path, columns, rows):
    with Path(path).open('x', newline='', encoding='utf8') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['provenance', *columns])
        writer.writerows(rows)


def generate(folder):
    for name, columns, rows in tables():
        write(Path(folder)/name,columns,rows)
