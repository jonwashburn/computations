"""Section 7. Recalculate the clock comparison and the two-mode bounds.

The physical assignments of channel density, phase and angular response
are premises. These checks cover arithmetic and the printed conventions.
They do not determine the interaction strength independently of the model.
"""
from decimal import Context, Decimal as D, ROUND_CEILING, localcontext
from fractions import Fraction


# NIST, 2022 CODATA complete table, rows for c, h, m_e, Newtonian
# constant of gravitation, and muon-electron mass ratio. SI units.
SOURCE = "https://physics.nist.gov/cuu/Constants/Table/allascii.txt"
C = D("299792458")
H = D("6.62607015e-34")
M_E = D("9.1093837139e-31")
G_REF = D("6.67430e-11")
G_UNCERT = D("0.00015e-11")
MU = D("206.7682827")
MU_UNCERT = D("0.0000046")


def _atan(x):
    """Positive arctangent by half-angle reduction and alternating series."""
    assert x.is_finite() and x >= 0
    multiplier = 1
    while x > D("0.1"):
        x /= 1 + (1 + x*x).sqrt()
        multiplier *= 2
    power, total, odd = x, D(0), 1
    while True:
        updated = total + power / odd
        if updated == total:
            return total * multiplier
        total = updated
        power *= -x*x
        odd += 2


def _sci(x, places):
    """Typeset in scientific notation, including significant trailing zeros."""
    mantissa, exponent = format(x, f".{places}E").split("E")
    return mantissa + r"\times10^{" + str(int(exponent)) + "}"


def _compact(s):
    return "".join(s.split())


def _require(section, *fragments):
    for fragment in fragments:
        assert _compact(fragment) in section, f"Section 7 mismatch near {fragment!r}"


def _conventions(s):
    # Bind signs and normalization to the printed equations. The checker
    # does not infer the assumed boost-frequency or wave-to-ray match.
    _require(s,
        r"-\frac{r''}{r}=\frac{\mathcal T_{kk}}{Z},\qquad Z=\frac{c^4}{4\pi G_{\rm N}}.",
        r"\Delta A=A_{\rm ext}-A_{\rm act}=-2r(r_-+r_+-2r).",
        r"x=\frac{2r^2N}{\hbar c}\int_0^d t\,dt=\frac{d^2r^2N}{\hbar c}.",
        r"\frac{|F_{-x}(z)|^2}{|F_x(z)|^2}=\exp(-4x\arg z)\ \longrightarrow\ \exp(-2\pi x)",
        r"r_+=2r-r_- -\frac{d^2rN}{Z},\qquad Z=\frac{\hbar c\,\sigma}{\pi},"
        r"\qquad G_{\rm N}=\frac{c^3}{4\hbar\sigma}.",
        r"\exp(-\sigma\Delta A)=\exp(-2\pi x)",
        r"2\pi x=(a_1-a_2)\log 2\ \geq\ \log 2.",
        r"\sigma=\eta\log 2", r"f=\eta a^2", r"\(f=1\)",
        r"a=\frac{\hbar\Phi}{mc},\qquad G_{\rm N}=\frac{\hbar c\,\Phi^2}{4m^2 f\log 2}.",
        r"\varphi=(1+\sqrt5)/2", r"4\times2=8", r"\hbar=h/(2\pi)",
        r"w_j&=\exp\!\left[-2\pi\left(8+\frac{j^2-1}{4}\right)\right],",
        r"\Phi_e&=\sum_{j=1}^{\infty} w_j\,\arctan\!\big(\sinh(j\log\varphi)\big).",
        r"\frac{\pi}{2}\,\frac{w_{J+1}}{1-\exp[-\pi(2J+3)/2]}.",
        r"\frac{G_\mu}{G_e}=\left(\frac{\Phi_\mu/\Phi_e}{m_\mu/m_e}\right)^2.",
        r"\frac{B_\ell+iS}{B_\ell-iS}=\frac{n+i\nu}{n-i\nu}.",
        r"t=-\kappa\sqrt S", r"b\sqrt S=2\hbar c\,n",
        r"\kappa=-\frac{2\hbar c}{bB_0},\qquad b'=b+4d\kappa E=b-\frac{8\hbar c\,d E}{b B_0}.",
        r"8\hbar c\,d E<b^2B_0", r"b'-b=-d^2b\overline N/Z",
        r"Z=\frac{B_0}{4\pi\hbar c},\qquad\sigma=\frac{B_0}{4(\hbar c)^2},"
        r"\qquad G_{\rm N}=\frac{\hbar c^5}{B_0}.",
        r"0<p_*<1", r"B_0=S_*\frac{1-p_*}{p_*},\qquad G_{\rm N}=\frac{\hbar c^5p_*}{S_*(1-p_*)}.")


def _modes(s, pi, b):
    """Use the paper's upper envelope on the entire omitted response."""
    majorant = Fraction(24, 100000) / (1 - Fraction(3, 85))
    assert majorant == Fraction(51, 205000)
    tail = D(majorant.numerator) / majorant.denominator
    # At j=3 the first bound holds. For j>=3, replace the next angle
    # by pi/2 and the previous one by b_1, and use the largest weight ratio.
    assert 9*b[3] < D(24)/100000
    assert (D(4)/3)**2 * pi/(2*b[1]) * (-7*pi/2).exp() < D(3)/85
    assert abs(b[1] - _atan(D("0.5"))) < D("1e-60")
    b2_max = 4*b[2] + tail
    lo, hi = D("0.90"), D("1.06")
    low_ratio = (b[1]-b2_max)/(b[1]+b[2]+tail)
    high_ratio = (b[1]+b2_max)/(b[1]+b[2])
    assert lo <= low_ratio <= high_ratio <= hi
    assert 200 < MU-MU_UNCERT < MU+MU_UNCERT < 210
    assert (3*pi/2).exp() < 112 and (2*pi).exp() > 530
    low_ceiling, high_floor = hi**2 * 112/200, lo**2 * 530/210
    assert low_ceiling < D("0.63") and high_floor > 2
    assert 23 < pi.exp() < 24
    _require(s,
        r"T=D^{1/2}S D^{1/2},\qquad D_{ii}=\exp\!\big((32-q_i)\pi/2\big),",
        r"0.90\|v\|\leq\|Sv\|\leq1.06\|v\|.",
        r"b_j=e^{-\pi(j^2-1)/2}\arctan\!\big(\sinh(j\log\varphi)\big),",
        r"\|V_j\|\leq j^2\|v\|", r"(b_1-B_2)/H", r"(b_1+B_2)/H",
        r"\sum_{j\geq3}j^2 b_j\leq51/205000", r"(24/100000)(3/85)^{j-3}",
        r"b_1=\arctan(1/2)", r"g>0", r"200\leq\mu\leq210",
        r"g^2<0.63\qquad\text{or}\qquad g^2>2.",
        r"|\det T|=|\det S|e^{j\pi/2}", r"j=64-q_1-q_2", r"[0.90,1.06]",
        r"For \(j\leq3\), \(g^2\mu<1.06^2\cdot112\).",
        r"For \(j\geq4\), \(g^2\mu>0.90^2\cdot530\).",
        rf"\({MU}({int(MU_UNCERT.scaleb(7))})\) lies in \([200,210]\)",
        r"\(M=e^\pi\), strictly between 23 and 24.")
    print("[Calculated] Two-mode response bounds", f"{low_ratio:.8f}", f"{high_ratio:.8f}",
          "and g^2 branch limits", f"{low_ceiling:.8f}", f"{high_floor:.8f}")
    print("[Calculated] Equal alternatives per angular unit would require", f"{pi.exp():.10f}")


def check(tex):
    """Verify Section 7 in a complete manuscript, with no network or cache."""
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    start = r"\label{scale:beam}"
    assert tex.count(start) == 1 and SOURCE in tex
    s = _compact(tex.split(start, 1)[1].split(r"\section{", 1)[0])
    _conventions(s)
    with localcontext(Context(prec=72)):
        pi = 16*_atan(D(1)/5) - 4*_atan(D(1)/239)
        hbar = H/(2*pi)
        phi = (1+D(5).sqrt())/2
        log2 = D(2).ln()
        _require(s, r"c&=" + format(C, ",f").replace(",", r"\,") + r"\ \mathrm{m\,s^{-1}},",
                 r"h&=" + _sci(H, 8) + r"\ \mathrm{J\,s},",
                 r"m_e&=" + _sci(M_E, 10) + r"\ \mathrm{kg}.")
        print("[Model input / derived bound] 2022 CODATA", SOURCE, "c, h, electron mass, G, u(G), muon/electron ratio",
              C, H, M_E, G_REF, G_UNCERT, MU)
        print("[Assumed] Section 7 electron phase, one bit per square step, shared optical response and two-mode sector")
        b, terms = {}, []
        for j in range(1, 13):
            power = phi**j
            angle = _atan((power - 1/power)/2)
            b[j] = (-pi*(j*j-1)/2).exp()*angle
            terms.append((-2*pi*(8+D(j*j-1)/4)).exp()*angle)
        phase = sum(terms)
        step = hbar*phase/(M_E*C)
        tick = step/C
        stiffness = hbar*C*log2/(pi*step**2)
        gravity = C**4/(4*pi*stiffness)
        factor = hbar*C/(4*log2*M_E**2)
        assert abs(gravity/(factor*phase**2)-1) < D("1e-60")
        two = factor*sum(terms[:2])**2
        j = len(terms)
        next_weight = (-2*pi*(8+D((j+1)**2-1)/4)).exp()
        bound = pi/2 * next_weight/(1-(-pi*(2*j+3)/2).exp())
        # Round a positive upper bound outward even when nearest would round down.
        upper = bound.quantize(D(1).scaleb(bound.adjusted()-2), rounding=ROUND_CEILING)
        assert 0 < bound <= upper
        rows = [
            r"\Phi_e&=" + _sci(phase, 11) + ",",
            "a&=" + _sci(step, 10) + r"\ \mathrm{m},",
            "a/c&=" + _sci(tick, 10) + r"\ \mathrm{s},",
            "Z&=" + _sci(stiffness, 10) + r"\ \mathrm{N},",
            "G_e&=" + _sci(gravity, 10) + r"\,\mathrm{m^3\,kg^{-1}\,s^{-2}}.",
        ]
        _require(s, rf"At \(J={j}\) the bound is \(" + _sci(upper, 2) + r"\).",
                 r"\begin{aligned}" + r"\\".join(rows) + r"\end{aligned}\label{scale:number}")
        error = gravity - G_REF
        ppm, units = error/G_REF * 10**6, error/G_UNCERT
        assert 0 < abs(two-G_REF) < error < G_UNCERT
        ref = f"{G_REF.scaleb(11):.5f}({int(G_UNCERT.scaleb(16))})" + r"\times10^{-11}"
        _require(s, r"The reference value \(" + ref + r"\)",
                 rf"standard uncertainty \({G_UNCERT.scaleb(11):.5f}" + r"\times10^{-11}\).",
                 rf"The calculated value is \({ppm:.2f}\) parts per million higher, or \({units:.2f}\) reference standard uncertainties.",
                 r"two-term truncation gives \(" + _sci(two, 8) + r"\), closer to the reference central value.")
        print("[Calculated] Twelve-term phase, step (m), tick (s), stiffness (N), G (SI)",
              *(format(value, ".13E") for value in (phase, step, tick, stiffness, gravity)))
        print("[Calculated] Phase tail <=", upper, "two-term G (SI)", f"{two:.8E}",
              "twelve-term excess", f"{ppm:.2f} ppm", f"{units:.2f} reference standard uncertainties")
        _modes(s, pi, b)
