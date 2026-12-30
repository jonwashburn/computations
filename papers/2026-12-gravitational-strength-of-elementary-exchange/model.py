"""Recompute the numbers in The Gravitational Strength of Elementary Exchange.

All calculations use SI. No gravitational reference enters the phase or the
forward calculation. The original choice of phase was made with G known.
"""
import sys
from fractions import Fraction

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Run without -O, -OO or PYTHONOPTIMIZE.")

import mpmath as mp

if mp.__version__ != "1.2.1":
    raise SystemExit("Install mpmath==1.2.1 as listed in requirements.txt.")
mp.mp.dps = 80
D = mp.mpf

# [Model input / derived bound] 2022 CODATA, NIST
# https://physics.nist.gov/cuu/Constants/Table/allascii.txt
C = 299792458
H = D("6.62607015e-34")
ME = D("9.1093837139e-31")
MU_E = D("206.7682827")
TAU_E = D("3477.23")
HBAR = H / (2 * mp.pi)
# [Model input / derived bound] Used only in comparison().
G_REF, G_SD = D("6.67430e-11"), D("0.00015e-11")

# [Model input / derived bound] Gravity from Exchange, Table 2 and atom inputs.
# https://github.com/jonwashburn/exchange-gravity/tree/v0.2/verification
# These are inputs from an existing scattering calculation. The present
# calculation deliberately uses the published rounded pressures in pascals.
ATOM_MASS = D("1.00782503223") * D("1.66053906892e-27")
DENSITY = D("4.8e21")
PRESSURES = (D("6.76e-8"), D("8.96e-8"))

# [Assumed] One binary channel per area a^2. Section 8.1 fixes the weights.
GOLDEN = (1 + mp.sqrt(5)) / 2
TERMS = (1, 2, 3, 12)


def require(condition, name):
    if not condition:
        raise ValueError(name)


def theta(k):
    return mp.atan(mp.sinh(k * mp.log(GOLDEN)))


def weight(k):
    return mp.exp(-2 * mp.pi * (8 + D(k*k - 1) / 4))


def optical(terms, channels=1):
    """[Calculated] Phase, truncation bound and optical scale, Sections 8–9."""
    require(type(terms) is int and 1 <= terms <= 1000, "term count outside 1..1000")
    require(type(channels) is int and channels > 0, "positive channel count required")
    phase = mp.fsum(weight(k) * theta(k) for k in range(1, terms + 1))
    tail = mp.pi/2 * weight(terms+1) / (1 - mp.exp(-mp.pi*(2*terms+3)/2))
    step = HBAR * phase / (ME * C)
    stiffness = HBAR * C * channels * mp.log(2) / (mp.pi * step**2)
    gravity = C**4 / (4 * mp.pi * stiffness)
    direct = HBAR * C * phase**2 / (4 * channels * mp.log(2) * ME**2)
    require(abs(gravity / direct - 1) < D("1e-70"), "inconsistent optical normalizations")
    return dict(terms=terms, phase=phase, tail=tail, step=step, tick=step/C,
                stiffness=stiffness, gravity=gravity, alpha=gravity*ME**2/(HBAR*C))


def comparison(rows):
    """[Calculated] Retrospective, for comparison only."""
    value = rows[-1]["gravity"]
    require(abs(rows[1]["gravity"] - G_REF) < abs(value - G_REF), "two-term comparison")
    require(value > G_REF, "residual should be positive")
    require(rows[-1]["tail"] < D("5.74e-137"), "phase tail")
    require(mp.almosteq(optical(12, 2)["gravity"], value / 2), "channel doubling")
    return dict(ppm=(value / G_REF - 1) * 10**6, sigma=(value - G_REF) / G_SD,
                doubled_channels=optical(12, 2)["gravity"])


def gas(pressure, n=DENSITY):
    """[Estimated] Source contrast conditional on a supplied pair pressure."""
    require(mp.isfinite(n) and n > 0, "positive finite number density required")
    require(mp.isfinite(pressure) and pressure > 0, "positive finite pair pressure required")
    atomic = n * ATOM_MASS * C**2
    pair = 2 * pressure
    first, second = atomic + pair, 2 * atomic + 4 * pair
    require(4 * first != second, "undefined contrast")
    contrast = (second - 2 * first) / (4 * first - second)
    require(abs(contrast / (pair / atomic) - 1) < D("1e-55"), "loss of contrast precision")
    return dict(atomic=atomic, pair=pair, contrast=contrast)


def mixture():
    """[Calculated] Bound the constants of Appendix A without fitting any mass."""
    a = theta(1)
    t2 = mp.exp(-3 * mp.pi / 2) * theta(2)
    require(mp.almosteq(a, mp.atan(D(1)/2)), "first angle")
    require(mp.almosteq(mp.sinh(2*mp.log(GOLDEN)), mp.sqrt(5)/2), "second angle")
    require(a > D("0.44") and theta(2) < D("0.88") and mp.exp(3*mp.pi/2) > 106,
            "leading angle bounds")
    require(t2 < D("0.88") / 106 and mp.pi/2 < 2, "second term and uniform angle bound")
    # For k >= 3 both successive ratios decrease. Check their largest values.
    require(3**2 <= 12 and Fraction(4**2, 3**2) <= 3, "polynomial majorant")
    require(mp.exp(-4*mp.pi) <= D("1e-5") and mp.exp(-7*mp.pi/2) <= D(1)/85,
            "exponential majorant")
    delta = Fraction(24, 100000) / (1 - Fraction(3, 85))
    require(delta == Fraction(51, 205000), "geometric bound")
    d = D(delta.numerator) / delta.denominator
    lo = D("0.10") * a - (D("4.90") * t2 + D("1.90") * d)
    hi = D("0.06") * a - (D("2.94") * t2 + d)
    require(min(lo, hi) > 0, "singular-value bounds")
    return dict(A=a, t2=t2, delta=d, lower_slack=lo, upper_slack=hi)


def gap():
    """[Calculated] Verify the outward roundings in the determinant argument."""
    require(200 <= MU_E <= 210 and 3400 <= TAU_E <= 3500, "mass intervals")
    require(mp.exp(4*mp.pi) < 305000 and mp.exp(9*mp.pi/2) > 1340000,
            "adjacent determinant bounds")
    upper = mp.root(305000 * D("1.06")**3 / (200*3400), 3)
    lower = mp.root(1340000 * D("0.90")**3 / (210*3500), 3)
    require(upper < D("0.815") and D("0.815")**2 < D(2)/3, "lower branch")
    require(lower > D("1.096") and D("1.096")**2 > D(6)/5, "upper branch")
    return dict(upper_b_for_j_le_8=upper, lower_b_for_j_ge_9=lower,
                lower_branch_slack=D(2)/3 - upper**2, upper_branch_slack=lower**2 - D(6)/5)


def geometry():
    """[Calculated] Schematic coordinates and the common-addition witness."""
    r, ell, p = 130, 63, 144  # hundredths of a drawing unit
    f, b = 2*r - ell, 2*r - p
    require(f*f - p*p + b*b - ell*ell == -4*r*(ell+p-2*r), "area cancellation")
    require(13**2-12**2 == 5**2 and 15**2-12**2 == 9**2, "radii")
    require(13*15 - 12**2 - 5*9 == 6, "change in link product")
    return [(ell, r, p, f), (p, r, ell, b)]


def compute():
    rows = [optical(k) for k in TERMS]
    return dict(rows=rows, comparison=comparison(rows), geometry=geometry(),
                gases=[gas(p) for p in PRESSURES], mixture=mixture(), gap=gap())
