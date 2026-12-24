"""Compare the manuscript with the regenerated results.

Each numbered formula is handled twice. The complete text of the equation must equal the reference copy below, and
each formula has its own evaluation against the reference model on explicit data. Theorems about every step size are
evaluated on examples only. The three numerical tables, the order data of figure 1, the curves of figure 2 and the
marked event of figure 3 are compared with the model. The comparison does not judge the surrounding prose.
"""
import argparse
import json
import math
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "model"))
import calculate  # noqa: E402
import engine as e  # noqa: E402
from engine import C, require  # noqa: E402

I4 = range(4)
EQUATIONS = ["price", "shear", "moves", "order", "cycle1", "cycle2", "link", "metric", "planecurv", "K", "bound", "tide", "lam", "char",
             "scale", "area", "expandmetric", "T", "residual", "rad", "nullricci", "report", "generator", "loopricci", "loop",
             "memory", "areabound", "A", "cross", "crossricci", "screen", "left", "kasner"]


def compact(text):
    """Remove space that TeX ignores in a formula. One space stays where it ends a control word, as in \\cdot p."""
    text = re.sub(r"(\\[A-Za-z]+)\s+(?=[A-Za-z])", "\\1\0", text)
    return "".join(text.split()).replace("\0", " ")


def body(tex, label):
    found = re.findall(r"\\begin\{equation\}\s*\\label\{eq:" + re.escape(label) + r"\}(.*?)\\end\{equation\}", tex, re.S)
    require(len(found) == 1, "equation missing or repeated: " + label)
    return compact(found[0])


def states():
    for a, d in ((C(1), C(1)), (C(0, 1), C(1)), (C(1, 2), C(3, -1)), (C(0), C(2, 1))):
        for t in (Q(1, 3), Q(2), Q(7, 2)):
            yield a, d, t, e.pair_state(a, d, t), e.geometry(e.expanding_metric(a, d, t))


def f_price():
    M = e.mat((C(1, 2), Q(1, 3)), (C(0, 1), C(2, -1)))
    MM = e.mul(e.dagger(M), M)
    trace = e.price(M) == (MM[0][0] + MM[1][1]).re / 2 - 1
    # equal price of a change and its inverse goes with |det| = 1, here for phases (3+4i)/5 and for two other determinants
    unit = e.mat((C(Q(3, 5), Q(4, 5)), C(2, 1)), (0, 1))
    good = [e.det(m).size() == 1 and e.price(m) == e.price(e.inverse2(m)) for m in (unit, e.mul(unit, e.mat((1, 0), (C(1, 3), 1))))]
    bad = [e.det(m).size() != 1 and e.price(m) != e.price(e.inverse2(m)) for m in (M, e.mat((2, 0), (0, 1)))]
    return trace and all(good) and all(bad)


def f_shear():
    z, v = C(Q(3, 4), -2), (C(1, 1), C(2, -3))
    moved = e.act(e.shear(z), v) == (v[0] + z * v[1], v[1])
    return moved and e.price(e.shear(z)) == z.size() / 2 and e.inverse2(e.shear(z)) == e.shear(-z)


def f_moves():
    # each move is one shear on the named pair and leaves the other account alone
    s0, z = {"q": C(1, 1), "p": C(2), "r": C(0, 3)}, C(1, Q(1, 2))
    q, p, r = s0["q"], s0["p"], s0["r"]
    want = {"a": (q, p + z * r, r), "A": (q, p - z * r, r), "b": (q, p, r + z.conj() * q), "B": (q, p, r - z.conj() * q)}
    return all(tuple(e.run(w, s0, z)[k] for k in "qpr") == v for w, v in want.items())


def f_order():
    s0, z = {"q": C(1, 1), "p": C(2), "r": C(0, 3)}, C(1, Q(1, 2))
    return all(e.run(w, s0, z)["p"] == s0["p"] + e.slope_sign(w) * z.size() * s0["q"] for w in e.all_orders())


def f_cycle1():
    # four meetings in the order of sign sigma, then free flight U(h) on (q, p)
    ok, z, h = True, Q(2, 3), Q(1, 5)
    for word in e.SCHEDULES.values():
        kappa = -e.slope_sign(word) * z * z / h
        out = e.run(word, {"q": 2, "p": Q(1, 7), "r": 5}, z)
        q2, p2 = e.act(e.shear(h), (out["q"], out["p"]))
        want_p = Q(1, 7) - h * kappa * 2
        ok = ok and (p2, q2) == (C(want_p), C(2 + h * want_p))
    return ok


def f_cycle2():
    # rotate to the axes of K, run the one-axis cycle on each, rotate back
    c, s, h, k = Q(3, 5), Q(4, 5), Q(1, 4), (Q(2), Q(-3))
    q, p = (Q(1), Q(2)), (Q(-1), Q(1, 3))
    a, b = e.turn(c, -s, q), e.turn(c, -s, p)
    b2 = tuple(y - h * m * x for x, y, m in zip(a, b, k))
    a2 = tuple(x + h * y for x, y in zip(a, b2))
    K = (c * c * k[0] + s * s * k[1], c * s * (k[0] - k[1]), s * s * k[0] + c * c * k[1])
    out = e.kick_drift(h, K, q, p)
    return out == (e.turn(c, s, a2), e.turn(c, s, b2)) and e.reading(q, p) == (q[0] * p[0] + q[1] * p[1]) / 2


def f_metric():
    # the finite step is null for the metric components at its first event
    h, K, q, p = Q(2, 7), (Q(3), Q(-1), Q(2)), (Q(1), Q(-2)), (Q(1, 2), Q(5))
    q2, p2 = e.kick_drift(h, K, q, p)
    d = (h, e.reading(q2, p2) - e.reading(q, p), q2[0] - q[0], q2[1] - q[1])
    g = e.wave_metric(K, (0, 0, 0), (0, 0, 0), (0, 0, *q))
    return sum(e.Jet.of(g[i][j]).v * d[i] * d[j] for i in I4 for j in I4) == 0


def f_link():
    h, K, q, p = Q(2, 3), (Q(1), Q(4), Q(-2)), (Q(1), Q(5)), (Q(-3), Q(1, 2))
    q2, p2 = e.kick_drift(h, K, q, p)
    qKq = K[0] * q[0] ** 2 + 2 * K[1] * q[0] * q[1] + K[2] * q[1] ** 2
    return 2 * h * (e.reading(q2, p2) - e.reading(q, p)) - sum((a - b) ** 2 for a, b in zip(q2, q)) + h * h * qKq == 0


def f_wave():
    K, pt = (Q(2), Q(-1), Q(3)), (Q(0), Q(1), Q(4), Q(-2))
    g = e.geometry(e.wave_metric(K, (1, 2, 3), (0, 1, 0), pt))
    T = [[K[0], K[1]], [K[1], K[2]]]
    tide = all(g["R"][l][i + 2][0][0] == ([0, 0] + T[i])[l] for i in range(2) for l in I4)
    return tide and all(g["Ric"][i][j] == (K[0] + K[2] if i == j == 0 else 0) for i in I4 for j in I4)


def f_turned():
    # K at angle theta is R(theta) K0 R(-theta), here for cos theta = 4/5 and strength 3
    c, s, S = Q(4, 5), Q(3, 5), Q(3)
    c2, s2 = c * c - s * s, 2 * c * s
    column = lambda v: e.turn(c, s, tuple(k * x for k, x in zip((S, -S), e.turn(c, -s, v))))
    a, b, d = e.tide(S, c2, s2)
    return (column((1, 0)), column((0, 1))) == ((a, b), (b, d)) == ((S * c2, S * s2), (S * s2, -S * c2))


def f_tide():
    c2, s2, S = Q(-7, 25), Q(24, 25), Q(5, 2)
    g = e.geometry(e.rotating_wave(S, Q(2, 3), c2, s2, (0, 0, 1, 4)))
    return [g["R"][k][2][0][0] for k in (2, 3)] == [S * c2, S * s2]


def f_bound():
    # the ray of the convergence table, at step sizes that are not in the table
    for n in (7, 33):
        h = 1 / n
        path = e.ray_train_float(1, 1.25, h, n, (1, 1), (0, 0))
        worst = max(abs(a - b) for k in range(n + 1) for a, b in zip(sum(path[k], ()), sum(e.rest_ray_float(1, 1.25, k * h, (1.0, 1.0)), ())))
        bound = calculate.train_bound(Q(1, n))
        if worst > bound or not 0 <= float(bound) / (1.5 * 5.42 * math.exp(1 + math.sqrt(2)) * h) - 1 < 1e-9:
            return False
    return True


def f_lam():
    # printed value against the closed expression, and against differences of the closed form at 400 labels
    nu, b, w, d = math.sqrt(41) / 4, 0.75, 1.25, 1e-4
    top = (nu * nu + w * w) / nu + (b * b + w * w) / b
    slope = lambda u: e.rest_ray_float(1, w, u, (1.0, 1.0))[1]
    seen = max(abs(x - 2 * y + z) / d ** 2 for k in range(400) for x, y, z in zip(slope(k / 10 + d), slope(k / 10), slope(k / 10 - d)))
    first, second = calculate.rate_bound(Q(1), Q(5, 4))
    return 0.9 * top < seen < top + 1e-5 and abs(float(second) - top) < 1e-9 and abs(float(first) - 8 / 3) < 1e-9 and second < Q(271, 50) == calculate.LIPSCHITZ


def f_expansion():
    X, Y = e.generator((2, 1, 0, 1), (0, 1, 3, -1)), e.generator((2, 1, 0, 1), (1, 1, 0, 2))
    co = e.loop_coefficients(X, Y)
    return co[0] == e.ONE and co[1] == e.scale(0, e.ONE) and co[2] == e.add(e.mul(X, Y), e.mul(Y, X), -1)


def f_area_bound():
    # power equal to elapsed time has rate 1 and exact integrals T^2/2 and T^3/6; it attains the leading terms
    for h, n in ((Q(1, 4), 8), (Q(1, 10), 30)):
        T = n * h
        D, V = e.area_recurrence(h, [k * h for k in range(n)])[-1]
        gapV, gapD = abs(V - T ** 2 / 2), abs(D - T ** 3 / 6)
        if gapV != T * h / 2 or gapD != T ** 2 * h / 4 - T * h * h / 12 or gapD > T ** 2 * h / 4 + T * h * h / 6:
            return False
    return True


def f_char():
    # det of the constant-coefficient system at trial values of the exponent, both sides of the polynomial identity
    return all((l * l + S - w * w) * (l * l - S - w * w) + 4 * w * w * l * l == (l * l + w * w) ** 2 - S * S
               for l in (Q(1), Q(2, 3), Q(5)) for S in (Q(1), Q(3)) for w in (Q(5, 4), Q(1, 2)))


def f_scale():
    for a, d, t, s, _ in states():
        z = a + t * d
        turned = z.conj() * d
        if (s["m"], s["E"], s["ell"], s["J"]) != (z.size(), d.size(), turned.re, (a.conj() * d).im):
            return False
    return True


def f_expandmetric():
    for a, d, t, s, _ in states():
        g = e.expanding_metric(a, d, t)
        if any(e.Jet.of(g[i][j]).v != ((s["m"] if i == 0 else -s["m"]) if i == j else 0) for i in I4 for j in I4):
            return False
        if g[0][0].d[0] != 2 * s["ell"] or g[0][0].h[0][0] != 2 * s["E"]:
            return False
    return True


def f_area():
    return all(s["m"] * s["E"] == s["ell"] ** 2 + s["J"] ** 2 for *_, s, _ in states())


def f_streams():
    return all(e.six_streams(s["m"], s["E"])[i][j] == (s["E"] / s["m"] * (3, 1, 1, 1)[i] if i == j else 0)
               for *_, s, _ in states() for i in I4 for j in I4)


def f_residual():
    for *_, s, g in states():
        T = e.six_streams(s["m"], s["E"])
        if g["scalar"] != -6 * s["J"] ** 2 / s["m"] ** 3:
            return False
        if any(g["G"][i][j] - T[i][j] != (-3 * s["J"] ** 2 / s["m"] ** 2 if i == j else 0) for i in I4 for j in I4):
            return False
    return True


def f_null():
    N = (1, Q(2, 3), Q(-1, 3), Q(2, 3))
    return all(sum(g["Ric"][i][j] * N[i] * N[j] for i in I4 for j in I4) == (4 * s["ell"] ** 2 - 2 * s["J"] ** 2) / s["m"] ** 2
               for *_, s, g in states())


def f_rad():
    E, t = Q(4), Q(3)
    m, tau = E * t * t, 2 * t * t / 2
    return 3 * E / m ** 2 == 3 / (4 * tau ** 2)


P0, X0, V0 = (Q(1), Q(-2), Q(3), Q(1)), (Q(0), Q(1), Q(2), Q(-1)), (Q(5), Q(1), Q(0), Q(2))


def f_report():
    return all(e.det(e.hermitian(X)) == C(2 * X[0] * X[1] - X[2] ** 2 - X[3] ** 2) and e.dagger(e.hermitian(X)) == e.hermitian(X) for X in (P0, X0, V0))


def f_generator():
    W = e.generator(P0, X0)
    want = tuple(e.lor(X0, V0) * p - e.lor(P0, V0) * x for p, x in zip(P0, X0))
    return W[0][0] + W[1][1] == C(0) and e.on_hermitian(W, e.hermitian(V0)) == e.hermitian(want)


def f_loopricci():
    basis = [e.unit4(i) for i in I4]
    return all(e.loop_ricci(P0, Y, Z) == 2 * (e.lor(P0, Y) * e.lor(P0, Z) - e.lor(P0, P0) * e.lor(Y, Z)) for Y in basis for Z in basis)


def f_memory():
    z = [C(1), C(2, 1), C(0, Q(1, 2)), C(3)]
    return e.area_history(Q(1, 5), z) == e.area_recurrence(Q(1, 5), [x.size() for x in z])


def f_A():
    # second differences of the worked area are exact below u = 1, where it is a cubic
    A, s = (lambda u, v: Q(8, 3) - e.taper_spent(u) - e.taper_spent(v)), Q(1, 16)
    u, v = Q(1, 3), Q(3, 5)
    uu = (A(u + s, v) - 2 * A(u, v) + A(u - s, v)) / s ** 2
    vv = (A(u, v + s) - 2 * A(u, v) + A(u, v - s)) / s ** 2
    uv = A(u + s, v + s) - A(u + s, v) - A(u, v + s) + A(u, v)
    return (uu, vv, uv) == (-e.taper(u), -e.taper(v), 0)


def f_cross():
    # components, and the trial: with d clock = A^(-1/2) dA the radius r = sqrt A grows at the constant rate 1/2
    r = Q(4, 3)
    g = [[e.Jet.of(x) for x in row] for row in e.crossing_metric(r, 1, 0, 0, 0)]
    shape = [[g[i][j].v for j in I4] for i in I4] == [[0, 1 / r, 0, 0], [1 / r, 0, 0, 0], [0, 0, -r * r, 0], [0, 0, 0, -r * r]]
    radius_rate = 1 / (2 * r)
    return shape and radius_rate / g[0][1].v == Q(1, 2) and g[0][1].d[0] == -1 / (2 * r ** 3)


def f_crossricci():
    r, a, b = Q(4, 3), Q(2), Q(1, 7)
    g = e.geometry(e.crossing_metric(r, Q(-1, 2), Q(-3, 5), a, b))
    want = [[{(0, 0): a / r ** 2, (1, 1): b / r ** 2}.get((i, j), 0) for j in I4] for i in I4]
    return g["Ric"] == want == g["G"] and g["scalar"] == 0


def screen(r, Au, Av, phi=0, psi=0):
    g = e.geometry(e.crossing_metric(r, Au, Av, phi, psi))
    return sum(g["g"][2][l] * g["R"][l][2][3][3] for l in I4) / r ** 4


def f_screen():
    return all(screen(r, Au, Av, 2, 1) == -Au * Av / (2 * r ** 3) for r, Au, Av in ((Q(4, 3), Q(-1, 2), Q(-3, 5)), (Q(2), Q(1), Q(-5))))


def f_left():
    return all(screen(r, -a, -b) == -a * b / (2 * r ** 3) != 0 for r, a, b in ((Q(1), Q(1, 2), Q(1, 2)), (Q(3, 2), Q(4), Q(1, 9))))


def f_kasner():
    a, b, r = Q(2, 3), Q(5), Q(3, 2)
    tau_squared = 16 * r ** 3 / (18 * a * b)
    g = e.geometry(e.crossing_metric(r, -a, -b, 0, 0))
    K = sum(g["g"][2][l] * g["R"][l][2][3][3] for l in I4) / r ** 4
    # with dA = -(a du + b dv), dzeta = a du - b dv and d tau = A^(-1/4) dA / sqrt(2ab), both line elements agree
    same = all(2 * du * dv / r == ((a * du + b * dv) ** 2 - (a * du - b * dv) ** 2) / (2 * a * b * r) for du, dv in ((1, 0), (2, 3), (-1, 5)))
    return same and K == Q(-4, 9) / tau_squared == -a * b / (2 * r ** 3) and all(x == 0 for row in g["Ric"] for x in row)


FORMULAS = [
    ("price", r"\pr(M)=\tfrac12\tr(M\adj M)-1,\qquad|\det M|=1.", f_price),
    ("shear", r"U(z)=\begin{pmatrix}1&z\\0&1\end{pmatrix},\qquad\pr(U(z))=\tfrac12|z|^2,\qquad U(z)\inv=U(-z).", f_shear),
    ("moves", r"\begin{aligned}a:&\quad p\mapsto p+z\,r,&\qquad a\inv:&\quad p\mapsto p-z\,r,\\b:&\quad r\mapsto r+\bar z\,q,&\qquad b\inv:&\quad r\mapsto r-\bar z\,q.\end{aligned}", f_moves),
    ("order", r"p\mapsto p+\sigma\,|z|^2\,q,\qquad\sigma\in\{-1,0,1\}.", f_order),
    ("cycle1", r"p_+=p-h\kappa q,\qquad q_+=q+hp_+.", f_cycle1),
    ("cycle2", r"p_+=p-hKq,\qquad q_+=q+hp_+,\qquad V=\tfrac12\,q\cdot p.", f_cycle2),
    ("link", r"2h\,\Delta V-|\Delta q|^2+h^2\,q\T Kq=0.", f_link),
    ("metric", r"ds^2=2\,du\,dv+q\T Kq\,du^2-|dq|^2.", f_metric),
    ("planecurv", r"R(\partial_i,\partial_u)\partial_u=\sum_jK_{ij}\partial_j,\qquad\Ric=(\tr K)\,du^2.", f_wave),
    ("K", r"K(u)=s^2\begin{pmatrix}\cos2\omega u&\sin2\omega u\\\sin2\omega u&-\cos2\omega u\end{pmatrix}.", f_turned),
    ("bound", r"\tfrac32\,\Lambda T\,e^{(1+B)T}\,h.", f_bound),
    ("tide", r"R(\partial_x,\partial_u)\partial_u=s^2(\cos2\omega u\;\partial_x+\sin2\omega u\;\partial_y),", f_tide),
    ("lam", r"|\ddot p_i|\le s^2\Bigl(\frac{\nu^2+\omega^2}\nu+\frac{\beta^2+\omega^2}\beta\Bigr)<5.42\qquad\text{for}s^2=1,\\omega=\tfrac54,", f_lam),
    ("char", r"(\lambda^2+\omega^2)^2=s^4,\qquad\lambda^2=-\omega^2\pm s^2.", f_char),
    ("scale", r"m=|a+td|^2,\qquad E=|d|^2,\qquad\ell=\re\bigl[(\overline{a+td})\,d\bigr],\qquad J=\im(\bar ad).", f_scale),
    ("area", r"mE=\ell^2+J^2.", f_area),
    ("expandmetric", r"g=m(t)\,(dt^2-dx^2-dy^2-dz^2),\qquad m>0.", f_expandmetric),
    ("T", r"T=\frac Em\,\diag(3,1,1,1).", f_streams),
    ("residual", r"G-T=-\frac{3J^2}{m^2}\,\diag(1,1,1,1),\qquad R_{\mathrm{scalar}}=-\frac{6J^2}{m^3}.", f_residual),
    ("rad", r"\rho=\frac{3}{4\tau^2}.", f_rad),
    ("nullricci", r"\Ric(N,N)=\frac{4\ell^2-2J^2}{m^2}.", f_null),
    ("report", r"H(X)=\begin{pmatrix}X^u&X^x-iX^y\\X^x+iX^y&2X^v\end{pmatrix},\qquad\det H(X)=\ip XX.", f_report),
    ("generator", r"W_X=\tfrac14\bigl(H(P)H(X)^\sharp-H(X)H(P)^\sharp\bigr),\qquad\Omega_X(V)=\ip XVP-\ip PVX.", f_generator),
    ("loopricci", r"\tr\{X\mapsto\mathcal C(X,Y)Z\}=2\bigl(\ip PY\ip PZ-\ip PP\ip YZ\bigr).", f_loopricci),
    ("loop", r"F_X(t)F_Y(t)F_X(t)\inv F_Y(t)\inv=I+t^2(W_XW_Y-W_YW_X)+O(t^3).", f_expansion),
    ("memory", r"V_{n+1}=V_n+hE_n,\qquad D_{n+1}=D_n+hV_n+\tfrac12h^2E_n.", f_memory),
    ("areabound", r"|V_n-I(nh)|\le\tfrac12\Lambda Th,\qquad|D_n-\mathcal D(nh)|\le\tfrac14\Lambda T^2h+\tfrac16\Lambda Th^2.", f_area_bound),
    ("A", r"A(u,v)=A_0-\mathcal D_\varphi(u)-\mathcal D_\psi(v),\qquad A_{uu}=-\varphi,\quad A_{vv}=-\psi,\quad A_{uv}=0.", f_A),
    ("cross", r"ds^2=2A^{-1/2}\,du\,dv-A\,(dx^2+dy^2).", f_cross),
    ("crossricci", r"G=\Ric=\frac{\varphi(u)}{A}\,du^2+\frac{\psi(v)}{A}\,dv^2.", f_crossricci),
    ("screen", r"\mathcal K=g(R(X,Y)Y,X)=-\frac{A_uA_v}{2A^{3/2}},\qquad X=A^{-1/2}\partial_x,\Y=A^{-1/2}\partial_y.", f_screen),
    ("left", r"\mathcal K=-\frac{\mathsf a\mathsf b}{2A^{3/2}}\ne0.", f_left),
    ("kasner", r"ds^2=d\tau^2-\frac{d\zeta^2}{2\mathsf a\mathsf bA^{1/2}}-A(dx^2+dy^2),\qquad\mathcal K=-\frac{4}{9\tau^2}.", f_kasner),
]


@lru_cache(maxsize=None)
def holds(test):
    """Evaluate a transcription once. The manuscript text is compared on every call to check."""
    return test()


def cell(x):
    return f"${x}$" if str(x).startswith("-") else str(x)


def table(tex, label):
    found = re.findall(r"\\label\{tab:" + label + r"\}(.*?)\\end\{table\}", tex, re.S)
    require(len(found) == 1, "table missing or repeated: " + label)
    rows = found[0].split(r"\midrule")[1].split(r"\bottomrule")[0]
    return [[c.strip() for c in row.split("&")] for row in rows.split(r"\\") if row.strip()]


def tables(tex, data):
    want = [[str(r["steps"]), r["h"], f"{r['error']:.5f}", f"{r['bound']:.3f}"] for r in data["wave"]["convergence"]]
    require(table(tex, "converge") == want, "convergence table differs from the calculation")
    rows = data["expansion"]["table"]
    by = {(r["pair"], r["t"]): r for r in rows}
    want = [[cell(t)] + [cell(by[k, t][c]) for k in ("aligned", "turned") for c in ("m", "residual", "null_ricci")]
            for t in [r["t"] for r in rows if r["pair"] == "aligned"]]
    require(table(tex, "expand") == want, "expansion table differs from the calculation")
    want = [[str(r["steps"]), r["h"], f"{r['area']:.6f}", f"${r['error']:.6f}$", f"{r['bound']:.6f}"] for r in data["crossing"]["refinement"]]
    require(table(tex, "area") == want, "area table differs from the calculation")
    require(len(table(tex, "assume")) == 7, "assumption table must list A1 to A7")


def prose(tex, data):
    o, w, c = data["orders"], data["wave"], data["crossing"]
    n = o["counts"]
    fast, slow = w["frequencies_squared"]
    text = compact(tex)
    for snippet in [
        f"in {n['-1']}, {n['0']} and {n['1']} of the 24 possible orders",
        f"for $z={o['z']}$. Each encounter has price ${o['price_each']}$ and each sequence has total price ${o['price_sum']}$",
        "$\\sigma=-1$ for the four cyclic rotations of $a\\,b\\,a\\inv b\\inv$, $\\sigma=+1$ for the four cyclic rotations of $b\\,a\\,b\\inv a\\inv$, and $\\sigma=0$ for the other sixteen orders",
        f"At $s^2={w['strength']}$ and $\\omega={w['omega']}$ the two squared frequencies are ${fast}$ and ${slow}$.",
        "from rest at $q=(0,1)$", "one of the two squared frequencies is $-3/4$", "the same ray is more than $100$ away by $u=6$", "released from rest at $(1,0)$ lies in the bounded mode $\\xi=(\\cos\\nu u,-\\tfrac\\omega\\nu\\sin\\nu u)$, $\\nu^2=\\omega^2+s^2$",
        f"with $\\Lambda={float(Q(w['lipschitz'])):.2f}$ from \\eqref{{eq:lam}}", "$|\\dot p_i|\\le s^2|q|\\le s^2(1+\\omega/\\beta)=\\tfrac83$",
        "The metric is $2L\\,du\\,dv-A\\,(dx^2+dy^2)$ with $L$ and $A$ functions of $u$ and $v$.", "from $\\varphi/A$ to $\\varphi/A-2F'^2$ and add the opposite transverse terms $e^{2F}A_vF'/L$ to $\\Ric_{xx}$ and $-e^{-2F}A_vF'/L$ to $\\Ric_{yy}$",
        "\\Ric_{uu}=\\frac{\\varphi}{A}+\\Bigl(\\frac{1}{2A^2}+\\frac{L'(A)}{A\\,L(A)}\\Bigr)A_u^2 .",
        "$\\xi=(\\tfrac\\omega\\beta\\sin\\beta u,\\cos\\beta u)$ with $\\beta^2=\\omega^2-s^2$", "farther than $\\omega/\\beta=5/3$",
        "The stress of each stream is $\\tfrac{E}{2m}\\,k_\\flat\\otimes k_\\flat$, with $k$ its affine tangent. This includes the normalization.",
        "whose one form is $k_\\flat=dt\\mp dx^i$, and the stress of the stream is $\\tfrac{E}{2m}\\,k_\\flat\\otimes k_\\flat$",
        "so $\\beta=\\tfrac12$ and $L=A^{-1/2}$", "has the values $-\\tfrac12\\mathcal K$, $-\\tfrac12\\mathcal K$ across the beams and $\\mathcal K$ along them",
        "has $\\Delta v=\\tfrac12\\cot1$", "is a separate run, compared with the smooth rays in floating point",
        "exactly when $s^2<\\omega^2$", "exactly while $2\\ell^2<J^2$", "smallest value $J^2/E$", "equals $-2E/m$ at the minimum",
        f"let $A_0={c['start_area']}$", f"The area is ${c['area']}$, $\\mathcal K={c['screen_value']}$, and the tidal values are ${c['tides'][0]}$, ${c['tides'][1]}$ and ${c['tides'][2]}$",
        "$D_n=\\mathcal D(T)-\\tfrac14T^2h+\\tfrac1{12}Th^2$", "Each axis carries the power $E$ read from the pair.", "Steps with $K=\\diag(3,1)$ and $K=\\diag(-1,-3)$ in alternation have rays that converge to those of $K=\\diag(1,-1)$",
        "by at most $2h+\\tfrac23h^2$", "$(2,2,-4)/(9\\tau^2)$", "for twelve steps",
        "we do not derive the general field equations", "no derivation of the full nonlinear field equations",
    ]:
        require(compact(snippet) in text, "missing or changed statement: " + snippet)
    require(w["tracks"]["held"]["largest_radius"] <= 1.6667 and w["tracks"]["escaping"]["largest_radius"] > 100
            and w["track_start"] == ["0", "1"] and w["converge_start"] == ["1", "1"], "ray tracks do not support the text")
    require(len(w["exact_run"]["steps"]) == 13, "twelve exact steps expected")
    require(w["tide_samples"][0] == {"cos_2wu": "1", "sin_2wu": "0", "R": ["0", "0", "1", "0"]}, "the sample at u = 0 must point along x")


def curves(tex, data):
    """Figure 2 plots squared scale, residual and null reading for the pairs of the expansion table. Figure 3 marks (2,2)."""
    aligned, turned = (C(1), C(1)), (C(0, 1), C(1))
    size = lambda pair: lambda x: e.pair_state(*pair, x)["m"]
    miss = lambda x: -3 * e.pair_state(*turned, x)["J"] ** 2 / e.pair_state(*turned, x)["m"] ** 2
    want = [(r"(1+\x)*(1+\x)", lambda x: (1 + x) * (1 + x), size(aligned)), (r"1+\x*\x", lambda x: 1 + x * x, size(turned)),
            (r"-3/((1+\x*\x)*(1+\x*\x))", lambda x: -3 / ((1 + x * x) * (1 + x * x)), miss),
            (r"(4*\x*\x-2)/((1+\x*\x)*(1+\x*\x))", lambda x: (4 * x * x - 2) / ((1 + x * x) * (1 + x * x)),
             lambda x: e.null_ricci(e.pair_state(*turned, x)))]
    drawn = re.findall(r"plot\[domain=([^\],]*),[^\]]*\] \(\\x,\{(.*?)\}\);", tex)
    require([d[1] for d in drawn] == [w[0] for w in want], "figure 2 plots a different expression")
    require([d[0] for d in drawn] == ["-1:1.4", "-2.1:2.1", "-2.1:2.1", "-2.1:2.1"], "figure 2 plots a different range")
    require(r"\draw[line width=1pt,deep] (-1,0)--(2.1,0);" in tex and size(aligned)(Q(-1)) == 0, "the aligned residual is the zero line after t = -1")
    require(all(mine(x) == model(x) for _, mine, model in want for x in (Q(-1, 2), Q(0), Q(1, 3), Q(2))), "figure 2 differs from the model")
    unit = Q(5, 4)
    at = tuple(Q(x) * unit for x in data["crossing"]["at"])
    for piece in (f"(0,0) rectangle ({float(unit)},{float(3 * unit)})", f"(0,0) rectangle ({float(3 * unit)},{float(unit)})",
                  f"\\fill ({float(at[0])},{float(at[1])}) circle"):
        require(piece in tex, "figure 3 differs from the worked crossing")


def figure(tex, data):
    drawn = re.findall(r"\\foreach \\xx/\\yy/\\lab/\\tone in \{(.*?)\}\{\n", tex, re.S)
    require(len(drawn) == 1, "figure data missing")
    bars = [b.split("/") for b in re.sub(r"\{(a|b)\\inv\}", lambda m: m[1].upper(), drawn[0]).split(",")]
    want = []
    for k, word in enumerate((data["orders"]["named"][n] for n in ("forward", "adjacent", "backward"))):
        for i, letter in enumerate(word):
            want.append((Q(5 * k) + Q(1, 2) + i * Q(9, 10), Q(0) if letter in "aA" else Q(4, 5), letter, "deep" if letter in "aA" else "berry"))
    require([(Q(x), Q(y), l, t) for x, y, l, t in bars] == want, "figure 1 does not show the stated orders")
    signs = [next(r["slope"] for r in data["orders"]["rows"] if r["order"] == data["orders"]["named"][n]) for n in ("forward", "adjacent", "backward")]
    require(signs == ["-1/4", "0", "1/4"], "figure 1 slopes")
    below = re.findall(r"\\foreach \\dx/\\ea/\\eb/\\txt in \{(.*?)\}\{\n", tex, re.S)
    require(below == [r"0/-1.95/-2.25/{$-\tfrac14$},5/-1.6/-2.6/{$0$},10/-1.25/-2.95/{$+\tfrac14$}"], "figure 1 rays or their labels")
    titles = re.findall(r"\\foreach \\dx/\\title in \{(.*?)\}\{\n", tex, re.S)
    require(titles == [r"0/{$a\,b\,a\inv b\inv$},5/{$a\,a\inv b\,b\inv$},10/{$b\,a\,b\inv a\inv$}"], "figure 1 titles")


TAGS = {"assume": [r"\Assu"], "orders": [r"\Calc"], "converge": [r"\Calc", r"\Bnd"], "expand": [r"\Calc"], "cross": [r"\Calc"], "area": [r"\Calc", r"\Bnd"]}


def tags(tex):
    """Each caption carries exactly the tags listed above, in that order. Table and figure 'expand' share an entry."""
    for name, text in (("Calc", "[Calculated]"), ("Assu", "[Assumed]"), ("Bnd", "[Model input / derived bound]")):
        require(tex.count(r"\newcommand{\%s}{\textnormal{%s}}" % (name, text)) == 1 == tex.count("{\\" + name + "}"), "a provenance tag has another definition")
    found = re.findall(r"\\caption\{(.*?)\}\n\\label\{(?:tab|fig):(\w+)\}", tex, re.S)
    require(len(found) == 7 == tex.count(r"\caption{"), "every table and figure needs one caption and one label")
    for text, label in found:
        have = re.findall(r"\\(?:Assu|Calc|Bnd)\b", text)
        require(have == TAGS[label] and text.startswith(have[0]), "wrong or missing provenance tag: " + label)
    require(tex.count(r"\Bnd\ The last column is") == 2 == tex.count("& Bound"), "a bound column needs its own tag")


MACROS = r"""
\newcommand{\C}{\mathbb C}
\newcommand{\R}{\mathbb R}
\newcommand{\tr}{\operatorname{tr}}
\newcommand{\diag}{\operatorname{diag}}
\newcommand{\Ric}{\operatorname{Ric}}
\newcommand{\pr}{\mathcal P}
\newcommand{\adj}{^{\dagger}}
\newcommand{\T}{^{\mathsf T}}
\newcommand{\re}{\operatorname{Re}}
\newcommand{\im}{\operatorname{Im}}
\newcommand{\ip}[2]{\langle #1,#2\rangle}
\newcommand{\inv}{^{-1}}
\newcommand{\Calc}{\textnormal{[Calculated]}}
\newcommand{\Assu}{\textnormal{[Assumed]}}
\newcommand{\Bnd}{\textnormal{[Model input / derived bound]}}
\newcommand{\doi}[1]{\href{https://doi.org/#1}{\textnormal{doi}\,\nolinkurl{#1}}}
""".strip().split("\n")


def macros(tex):
    """A formula reads the same only while its macros do."""
    require([x for x in tex.split("\n") if x.startswith("\\newcommand")] == MACROS, "a macro has another definition")
    require(tex.count("\\newcommand") == len(MACROS) + 2 and not re.search(r"\\(renewcommand|providecommand|def|let|gdef|edef|DeclareMathOperator)\b", tex), "unexpected definition")


def check(tex, data):
    macros(tex)
    require(tex.count("\\begin{equation}") == len(EQUATIONS) == tex.count("\\end{equation}"), "a numbered equation has no label")
    require(not re.search(r"\\begin\{(align|gather|multline|eqnarray|alignat|flalign|subequations)\}|\\tag\b", tex), "unexpected numbered display")
    labels = re.findall(r"\\label\{eq:(\w+)\}", tex)
    require(labels == EQUATIONS and [x[0] for x in FORMULAS] == EQUATIONS, "equation labels, count or order")
    require(len({x[2] for x in FORMULAS}) == len(FORMULAS), "each formula needs its own evaluation")
    for label, fragment, test in FORMULAS:
        require(fragment == body(tex, label), "formula differs from the edition: eq:" + label)
        require(holds(test), "formula fails against the model: eq:" + label)
    tables(tex, data)
    prose(tex, data)
    figure(tex, data)
    curves(tex, data)
    tags(tex)
    return len(FORMULAS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixtures", type=Path, default=ROOT / "model" / "fixtures.json")
    parser.add_argument("--paper", type=Path, default=ROOT / "main.tex")
    args = parser.parse_args()
    data, files = calculate.calculate()
    require(args.fixtures.read_text(encoding="utf-8") == files["fixtures.json"], "fixtures differ from the regenerated results")
    count = check(args.paper.read_text(encoding="utf-8"), json.loads(files["fixtures.json"]))
    print(f"[Calculated] Manuscript agrees: {count} numbered formulas, 3 numerical tables, figures 1 to 3 and the quoted values.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit("Manuscript check failed: " + str(error))
