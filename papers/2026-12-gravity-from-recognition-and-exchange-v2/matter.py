"""Section 4. Exact finite identities and checks against the manuscript.

The infinite-array existence, stability and scattering results are inputs.
This module does not solve the hydrogen scattering problem.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import pi, sqrt


def _compact(text):
    return "".join(text.split())


def _require(text, *expressions):
    for expr in expressions:
        assert _compact(expr) in text, f"Section 4 mismatch in {expr}"


def _lattice(text):
    d = 6
    z = d + 1
    disc = z*z - d*d
    slope = Q(z, 2*d)
    # E - lambda*x >= slope*G - z/2*B, hence G <= d*B.
    assert Q(z, 2)/slope == d
    # 4B <= 2 A3 G and the looser G <= z B imply A3 >= 2/z.
    # A3^2 <= 4 E(E+2) G. Leave a factor two in the peak estimate.
    peak = 2 / ((Q(2, z)**2 / 4) / z)
    assert peak.denominator == 1
    _require(text, r"|I|\leq RE", r"\dot I=E", r"$2R/c$",
             rf"\lambda=\frac{{\sqrt{{{disc}}}}}{d},",
             rf"&\geq\frac{slope.numerator}{{{slope.denominator}}}G_r-\frac{z}2 B.",
             r"4B\leq\sum_i r_i^4\leq 2A_3G_r",
             r"A_3^2\leq4E(E+2)G_r", rf"0<G_r\leq {d}B",
             rf"\sup_i V_i>\frac{{1}}{{{peak}\,E^2(E+2)}}.")
    print("[Assumed] Section 4 alternating cubic array, one storage reference, six equal contacts")
    print("[Calculated] Section 4 lambda squared", Q(disc, d*d),
          "gradient coefficient", slope, "strict peak denominator factor", peak)

    # Per interior bond D - lambda*J = b*w*(w+2), since
    # dot/r^2=d/z and lambda*cross/r^2=disc/(d*z).
    b = 1 - Q(d, z) - Q(disc, d*z)
    # After division by (n+1)^2 the sites and surface give (n+1+d)w.
    # The internal bonds contribute (d/2)n*b*w*(w+2).
    quadratic = Q(d, 2)*b
    assert 1 + 2*quadratic == 0 and quadratic == -Q(1, 2)
    crossing = -z/quadratic
    _require(text, rf"{d//2}n(n+1)^2$ internal bonds",
             rf"{d}(n+1)^2$ bonds crossing",
             rf"x={d//2}n(n+1)^2\frac{{\sqrt{{{disc}}}}}{z} w(w+2),",
             rf"E-\lambda x=(n+1)^2w({z}-nw/{-1/quadratic}).",
             r"$w$ past $" + str(crossing) + "/n$")
    print("[Calculated] Section 4 cube coefficients", z, quadratic,
          "zero of the nontrivial excess at n*w =", crossing)

    # For k occupied neighbors around an empty site, H^2 has constant
    # term z^2 and linear term 2*k*(z-k). The reflected store is
    # 2*k^2*w*(w+2)/H^2. Divide by w>0 and compare affine functions.
    for k, name, sign, target, latex in (
        (d, "both", 1, Q(5, 2), r">\frac52 w,"),
        (d//2, "either", -1, Q(1), r"<w."),
    ):
        a, c, f = 2*k*k, z*z, 2*k*(z-k)
        margins = [sign*(a*(w+2)-target*(c+f*w)) for w in (0, 1)]
        assert min(margins) > 0
        _require(text, rf"V_{{\rm {name}}}=\frac{{{a}w(w+2)}}{{{c}+{f}w}}"+latex)
        print("[Calculated] Section 4", name,
              "minimum signed numerator margin after cancelling w", min(margins))
    _require(text, r"0<w\leq1", r"4mw>100", r"(1+w/16)E<\lambda x")

    # Free wave X_next = a*A*Y-X. The coefficients of the mixed term
    # and of ||AY||^2 in the energy difference must both vanish.
    a = Q(2, z)
    assert 4-2*z*a == 0 and z*a*a-2*a == 0
    _require(text, rf"X_{{n+2}}=\frac{a.numerator}{a.denominator} A X_{{n+1}}-X_n.",
             rf"W(X,Y)={z}(\|X\|_2^2+\|Y\|_2^2)-2(X,AY)_{{\ell^2}},",
             r"W(X,Y)=2E+W(V,V').",
             r"\leq\tfrac12 t^2 v(v+2).",
             rf"E'-E\leq-tv[1-{Q(d,2)}t(v+2)].",
             rf"0<t<1/[{Q(d,2)}(v+2)]")
    print("[Calculated] Section 4 free recurrence coefficient", a,
          "one-site loss bound coefficient", Q(d, 2))


def _reported_results(text):
    # These are the branches of the variational theorem in the cited
    # notes. Check every column including strictness at the endpoint.
    table = r"""\begin{array}{c|c|c}
      & M_{\rm lat}(x) & \text{attainment}\\ \hline
      0<x<x_c & \lambda x & \text{no}\\
      x=x_c & \lambda x & \text{yes}\\
      x>x_c & <\lambda x & \text{yes}.
      \end{array}"""
    _require(text, table, r"\tan\omega=\frac{x}{P},",
             r"0<\omega<\arctan\lambda.",
             r"0<\tan\omega(y)<\frac{L(y)-L(x)}{y-x}<\tan\omega(x)<\lambda.",
             r"E>\lambda|\mathbf J|.", r"L(x)>\lambda x",
             r"\max\{L(x),\lambda x\}<E\leq U(x)",
             r"E-E_{\rm rad}\geq E_*", r"E_*\leq E(v)\leq E-E_{\rm rad}.",
             r"\cite{cubic:body}", r"\cite{cubic:two}",
             r"\cite{cubic:gap}", r"\cite{cubic:false}")
    print("[Model input / derived bound] Section 4 attainment table and rate inequalities"
          " [cubic:body], two outcomes [cubic:two], radiation [cubic:gap],"
          " finite observation [cubic:false]. Text comparisons only.")


def _gas(text):
    # Model inputs as rounded in The Gravitational Strength of Elementary
    # Exchange, doi:10.5281/zenodo.25779458, companion model.py gas().
    # The scattering pressure comes from Gravity from Exchange, Table 2.
    n = Q("4.8e21")
    atom_kg = Q("1.00782503223")*Q("1.66053906892e-27")
    c = 299792458
    p = Q("6.76e-8")
    rest = n*atom_kg*c*c
    # Null source readings at n and 2n. The pair term scales as n^2.
    first, second = rest + 2*p, 2*rest + 8*p
    contrast = (second-2*first)/(4*first-second)
    assert contrast == 2*p/rest > 0
    with localcontext() as ctx:
        ctx.prec = 50
        ratio = Decimal(contrast.numerator)/Decimal(contrast.denominator)
        mantissa, exponent = format(ratio, ".2E").split("E")
    _require(text, r"n=4.8\times10^{21}\,\mathrm{m}^{-3}",
             r"2p/(nm)\simeq" + mantissa + r"\times10^{" + exponent + "}$",
             r"H_N=Nm+\frac{N(N-1)}{2}\frac{g_{\rm at}}{\mathcal V}.",
             r"n(H_N-H_{N-1})=\rho+p=nm+\frac{N(N-1)g_{\rm at}}{\mathcal V^2}.",
             r"(u\cdot k)^2(nm+g_{\rm at}n^2).")
    print("[Model input / derived bound] Section 4 hydrogen [mat:gravity],"
          " doi:10.5281/zenodo.25779458, model.py, [mat:hydrogen] Table 2."
          " n=4.8e21 m^-3, p=6.76e-8 Pa, m=1.00782503223*1.66053906892e-27 kg,"
          " c=299792458 m/s")
    print("[Calculated] Section 4 2p/(n m c^2) =", format(ratio, ".2E"),
          "from the two source readings at fixed tabulated pressure input")
    print("[Estimated] Section 4 contrast assumes the leading dilute pair term."
          " A fractional change in the input pressure changes the ratio by the same fraction.")

    # At constant store, s¨=s*P-s^2+1=0. The numerator of 2s*p/U
    # is (s^2-1)-2s(s-1). Compare coefficients in ascending powers of s.
    twice_pressure = tuple(a-b for a, b in zip((-1, 0, 1), (0, -2, 2)))
    assert twice_pressure == (-1, 2, -1)
    _require(text, r"\ddot h=(P-s)h", r"p/\mathcal U=P/2-S",
             r"\ddot s=2s\,p/\mathcal U+S^2.",
             r"p=-\mathcal U S^2/(2s)<0", r"hydrogen interaction just calculated gives \(p>0\)")
    print("[Calculated] Section 4 coefficients of 2s p/U in ascending powers of s",
          twice_pressure, "giving negative pressure for constant s>1 and U>0")

    # Compare Taylor coefficients through order xi, conditional on the
    # stated long-wavelength expansion. Terms o(xi) are not evaluated.
    # Remove the common m^-2 from numerator and denominator. The
    # gradient coefficient contributes 1/(4mn), C contributes n/m.
    den0, den1 = 4*Q(1, 4), 4*Q(1, 4)*(-34/(9*sqrt(pi)))
    constant = 1/den0
    linear = -den1/(den0*den0)
    # At fixed a_s, n = xi^2/a_s^3, so C/Z starts at order two.
    assert constant == 1 and linear > 0
    _require(text, r"\frac{(dC/dn)^2}{4(AC-H^2)}=q^2+\frac C Z",
             r"\xi=\sqrt{na_s^3}", r"\cite{mat:bn,mat:ab}",
             r"1-\frac{34}{9\sqrt{\pi}}\xi+o(\xi)",
             r"1+34\xi/(9\sqrt{\pi})+o(\xi)", r"q^2=1")
    print("[Model input / derived bound] Section 4 dilute gradient coefficient"
          " [mat:bn] Eq. (2), [mat:ab] Eqs. (5), (102)-(104)")
    print("[Calculated] Section 4 linear term of the reciprocal =", format(linear, ".9g"),
          "versus zero for q^2+n/(m Z) at fixed positive m, Z and scattering length")


def check(tex):
    """Check the section body, excluding references and other sections."""
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    heading = r"\label{sec:matter}"
    assert tex.count(heading) == 1, "Missing or duplicated matter section"
    text = _compact(tex.split(heading, 1)[1].split(r"\section{", 1)[0])
    _lattice(text)
    _reported_results(text)
    _gas(text)
