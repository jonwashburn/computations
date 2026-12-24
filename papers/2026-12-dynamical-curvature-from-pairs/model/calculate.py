"""Regenerate model/fixtures.json and model/TESTS.txt from the reference model.

Exact entries are strings such as "3/4". Decimal entries are rounded floating-point values.
"""
import argparse
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import engine as e
from engine import C, require

HERE = Path(__file__).resolve().parent
TAG = "[Calculated]"
I4 = range(4)
LIPSCHITZ = Q(271, 50)
"""Used in the error bound of Theorem 6 for the ray of Table 2. The function rate_bound shows that it is large enough."""


def above_root(x, digits=12):
    """A rational number not below the square root of the rational x, checked by squaring."""
    n = 10 ** digits
    r = Q(math.isqrt(math.floor(x * n * n)) + 1, n)
    require(r * r >= x, "square root enclosure")
    return r


def above_exp(x, terms=30):
    """A rational number not below e^x for rational 0 <= x < terms: Taylor sum plus a geometric bound on the rest."""
    require(0 <= x < terms, "range of the exponential enclosure")
    total, term = Q(0), Q(1)
    for k in range(terms):
        total += term
        term = term * x / (k + 1)
    return total + term / (1 - x / (terms + 1))


def rate_bound(strength, omega):
    """Rational upper bound, for every u, on the components of dp/du and d2p/du2 for the ray from rest at (1,1).

    Requires omega^2 > strength > 0. With w = |omega| the first entry is strength (1 + w/b), the second strength ((nu^2 + w^2)/nu + (b^2 + w^2)/b),
    with nu^2 = w^2 + strength and b^2 = w^2 - strength. Division by a root uses 1/r = r/r^2.
    """
    nu2, b2 = omega ** 2 + strength, omega ** 2 - strength
    require(strength > 0 and b2 > 0, "bounded case only")
    nu, b = above_root(nu2), above_root(b2)
    return strength * (1 + abs(omega) * b / b2), strength * ((nu2 + omega ** 2) * nu / nu2 + (b2 + omega ** 2) * b / b2)


def train_bound(h):
    """Rational upper bound on (3/2) Lambda T exp((1 + B) T) h for the ray of Table 2 only: T = 1, B = sqrt(2), Lambda = LIPSCHITZ."""
    return Q(3, 2) * LIPSCHITZ * above_exp(1 + above_root(Q(2))) * h


def up(x, digits):
    """Round a rational bound upward."""
    return float(Q(math.ceil(Q(x) * 10 ** digits), 10 ** digits))


def s(x):
    return str(x)


def num(x, digits=6):
    x = round(float(x), digits)
    return 0.0 if x == 0 else x


def cplx(z):
    z = C.of(z)
    return [s(z.re), s(z.im)]


class Record:
    def __init__(self):
        self.lines = []

    def passed(self, condition, text):
        require(condition, "failed: " + text)
        self.lines.append(f"{TAG} PASS  {text}")


def orders(log):
    z, start = Q(1, 2), {"q": 1, "p": 0, "r": 0}
    probe = ({"q": C(2, 1), "p": C(1, -3), "r": C(5, 7)}, C(Q(1, 2), Q(1, 3)))
    rows = []
    for w in e.all_orders():
        sign = e.slope_sign(w)
        out = e.run(w, *probe)
        require(out["q"] == probe[0]["q"] and out["r"] == probe[0]["r"], "return of q and r")
        require(out["p"] == probe[0]["p"] + sign * probe[1].size() * probe[0]["q"], "slope law")
        path = [e.run(w[:k], start, z) for k in range(5)]
        rows.append({"order": w, "sigma": sign, "slope": s(sign * z * z),
                     "q_sees": e.seen_by(w, "q"), "p_sees": e.seen_by(w, "p"), "r_sees": e.seen_by(w, "r"),
                     "p_path": [s(x["p"].re) for x in path], "r_path": [s(x["r"].re) for x in path]})
    log.passed(len(rows) == 24, "24 orders enumerated; every order returns q and r exactly on complex inputs")
    signs = [r["sigma"] for r in rows]
    log.passed([signs.count(k) for k in (-1, 0, 1)] == [4, 16, 4], "slope change -|z|^2 q in 4 orders, 0 in 16, +|z|^2 q in 4")
    turns = lambda w: {w[k:] + w[:k] for k in range(4)}
    log.passed({r["order"] for r in rows if r["sigma"] == -1} == turns("abAB")
               and {r["order"] for r in rows if r["sigma"] == 1} == turns("baBA"),
               "the nonzero classes are the cyclic rotations of abAB and of baBA")
    named = [next(r for r in rows if r["order"] == w) for w in e.SCHEDULES.values()]
    log.passed(len({(r["q_sees"], r["p_sees"]) for r in named}) == 1 and len({r["r_sees"] for r in named}) == 3,
               "forward, backward and adjacent orders give q one list and p one list; only the list at r differs")
    one = e.price(e.shear(z))
    total = e.price(e.shear(z * z))
    log.passed(one == Q(1, 8) and total == Q(1, 32), "at z = 1/2 each meeting has price 1/8 and each composite with a slope change has price 1/32")
    return {"z": s(z), "start": {"q": "1", "p": "0", "r": "0"}, "price_each": s(one), "price_sum": s(4 * one),
            "price_composite": s(total), "counts": {str(k): signs.count(k) for k in (-1, 0, 1)}, "named": e.SCHEDULES, "rows": rows}


def wave(log):
    S, w = Q(1), Q(5, 4)
    run = {"h": Q(1, 4), "z": Q(1, 2), "strength": Q(1), "turn": (Q(4, 5), Q(3, 5)), "q": (Q(1), Q(1, 2)), "p": (Q(0), Q(-1, 3))}
    exact = e.compare_trains(run["h"], run["strength"], *run["turn"], run["q"], run["p"], 12)
    log.passed(all(x[1] for x in exact), "one unchanging device sequence equals the turning tide for 12 exact steps, with turn cosine 4/5")
    state, same = (run["q"], run["p"]), True
    for _ in range(12):
        plain = e.device_step(run["h"], run["strength"], *run["turn"], *state)
        state = e.device_by_encounters(run["z"], run["h"], *run["turn"], *state)
        same = same and state == plain
    log.passed(same, "every encounter of the device run one by one for the same 12 steps: 96 meetings, 24 free flights, 12 turns")
    ok = True
    for h, K in ((Q(1, 8), (Q(2), Q(-1, 3), Q(5, 7))), (Q(3, 5), e.tide(S, Q(3, 5), Q(4, 5)))):
        q, p = (Q(1), Q(-2)), (Q(1, 3), Q(4))
        for _ in range(5):
            q2, p2 = e.kick_drift(h, K, q, p)
            dv = e.reading(q2, p2) - e.reading(q, p)
            dq = (q2[0] - q[0], q2[1] - q[1])
            qKq = K[0] * q[0] ** 2 + 2 * K[1] * q[0] * q[1] + K[2] * q[1] ** 2
            ok = ok and 2 * h * dv - dq[0] ** 2 - dq[1] ** 2 + h * h * qKq == 0
            q, p = q2, p2
    log.passed(ok, "ten sampled finite steps, five for each of two matrices: 2h dv - |dq|^2 + h^2 q.Kq = 0 exactly")
    pt = (Q(0), Q(0), Q(2), Q(-1))
    samples = []
    for c2, s2 in ((Q(1), Q(0)), (Q(3, 5), Q(4, 5)), (Q(-5, 13), Q(12, 13))):
        for where in (pt, (0, 0, 0, 0)):
            g = e.geometry(e.rotating_wave(S, w, c2, s2, where))
            require(all(g["Ric"][i][j] == 0 for i in I4 for j in I4), "vacuum wave")
            require([g["R"][k][2][0][0] for k in (2, 3)] == [S * c2, S * s2], "tide")
        samples.append({"cos_2wu": s(c2), "sin_2wu": s(s2), "R": [s(g["R"][k][2][0][0]) for k in I4]})
    log.passed(samples[0]["R"] == ["0", "0", "1", "0"], "rotating wave: Ricci tensor zero and R(dx,du)du = s^2 (cos 2wu, sin 2wu), at u = 0 and at two other labels")
    const = e.geometry(e.wave_metric((2, Q(1, 3), 5), (1, 0, 2), (0, 0, 0), pt))
    log.passed(const["Ric"][0][0] == 7 and sum(abs(const["Ric"][i][j]) for i in I4 for j in I4) == 7,
               "general profile: Ric = (trace K) du^2, here 7")
    fast, slow = e.frequencies_squared(S, w * w)
    log.passed((fast, slow) == (Q(41, 16), Q(9, 16)), "s^2 = 1, omega = 5/4: squared frequencies 41/16 and 9/16, both positive")
    log.passed(e.frequencies_squared(S, Q(1, 4)) == (Q(5, 4), Q(-3, 4)), "s^2 = 1, omega = 1/2: one squared frequency is -3/4, so some rays escape")

    q0, p0, T = (1.0, 1.0), (0.0, 0.0), 1
    first, second = rate_bound(S, w)
    log.passed(first < second < LIPSCHITZ, "rational value of the analytic bound (13) on the rates of p and dp/du, for the ray of Table 2: below 5.42")
    gap = max(abs(a - b) for om in (Q(5, 4), Q(1, 2)) for at in ((1.0, 0.0), (0.0, 1.0), (0.6, -0.8)) for k in range(1, 25)
              for a, b in zip(sum(e.wave_exact_float(S, om, k / 4, at, p0), ()), sum(e.rest_ray_float(S, om, k / 4, at), ())))
    log.passed(gap < 1e-9, "the integrated ray equation agrees with its closed form at both turning rates, at 24 sampled labels")
    rows = []
    for n in (10, 20, 40, 80, 160):
        h = T / n
        path = e.ray_train_float(S, float(w), h, n, q0, p0)
        err = max(max(abs(a - b) for a, b in zip(path[k][0] + path[k][1], sum(e.wave_exact_float(S, w, k * h, q0, p0), ())))
                  for k in range(n + 1))
        bound = train_bound(Q(T, n))
        rows.append({"steps": n, "h": s(Q(T, n)), "error": num(err, 5), "bound": up(bound, 3)})
        require(err <= bound, "uniform error bound")
    ratio = [rows[k]["error"] / rows[k + 1]["error"] for k in range(4)]
    log.passed(all(1.8 < r < 2.2 for r in ratio), "halving the step halves the largest ray error: " + ", ".join(f"{r:.2f}" for r in ratio))
    tracks, radius, start, rest = {}, {}, (0.0, 1.0), (0.0, 0.0)
    for name, om, U in (("held", Q(5, 4), 24), ("escaping", Q(1, 2), 6)):
        pts = [e.wave_exact_float(S, om, U * k / 240, start, rest) for k in range(241)]
        off = max(math.dist(p[0], e.rest_ray_float(S, om, U * k / 240, start)[0]) for k, p in enumerate(pts))
        require(off < 1e-8, "track differs from its closed form")
        radius[name] = max(math.hypot(*p[0]) for p in pts)
        tracks[name] = {"omega": s(om), "u_end": U, "x": [num(p[0][0], 5) for p in pts], "y": [num(p[0][1], 5) for p in pts],
                        "largest_radius": num(radius[name], 4)}
    log.passed(radius["held"] <= 5 / 3 + 1e-9 and radius["escaping"] > 100,
               "from rest at (0,1), at 241 sampled labels: distance at most 5/3 at omega = 5/4, above 100 by u = 6 at omega = 1/2")
    calm = max(math.hypot(*e.wave_exact_float(S, Q(1, 2), 6 * k / 240, (1.0, 0.0), rest)[0]) for k in range(241))
    log.passed(calm < 1 + 1e-9, "from rest at (1,0), at 241 sampled labels, the same slow wave leaves the ray bounded: escape depends on the start")
    ring = []
    for k in range(16):
        q, _ = e.wave_exact_float(S, w, 1.0, (math.cos(k * math.pi / 8), math.sin(k * math.pi / 8)), (0.0, 0.0))
        ring.append([num(q[0], 5), num(q[1], 5)])
    steps = [{"n": n, "q": [s(x) for x in q], "p": [s(x) for x in p]} for n, _, q, p in exact]
    return {"strength": s(S), "omega": s(w), "converge_start": ["1", "1"], "track_start": ["0", "1"],
            "exact_run": {"note": "a separate run; its turning rate is 4 arctan(3/4), not omega", "h": s(run["h"]), "z": s(run["z"]), "strength": s(run["strength"]),
                          "turn_cos_sin": [s(x) for x in run["turn"]], "steps": steps},
            "frequencies_squared": [s(fast), s(slow)], "lipschitz": s(LIPSCHITZ), "rate_bounds": [up(first, 4), up(second, 4)],
            "duration": T, "convergence": rows, "tracks": tracks, "ring_at_1": ring, "tide_samples": samples}


def expansion(log):
    cases = {"aligned": (C(1), C(1)), "turned": (C(0, 1), C(1)), "empty_start": (C(0), C(1)), "general": (C(1, 2), C(3, -1))}
    N = (Q(1), Q(3, 5), Q(0), Q(4, 5))
    n = 0
    for a, d in cases.values():
        for t in (Q(1, 3), Q(1), Q(7, 2)):
            st = e.pair_state(a, d, t)
            m, E, J = st["m"], st["E"], st["J"]
            g = e.geometry(e.expanding_metric(a, d, t))
            T = e.six_streams(m, E)
            require(m * E == st["ell"] ** 2 + J ** 2, "area identity")
            require(e.two_sided_power(st["z"], d, 1, Q(1, 7)) == E, "two-sided gain")
            require([[T[i][j] for j in I4] for i in I4] == [[E / m * (3 if i == 0 else 1) if i == j else 0 for j in I4] for i in I4], "streams")
            require(all(g["G"][i][j] - T[i][j] == (-3 * J * J / m ** 2 if i == j else 0) for i in I4 for j in I4), "residual")
            require(sum(g["Ric"][i][j] * N[i] * N[j] for i in I4 for j in I4) == e.null_ricci(st), "null Ricci")
            require(g["scalar"] == -6 * J * J / m ** 3, "scalar")
            n += 1
    log.passed(n == 12, "expanding pair: G - T = -3 J^2/m^2 (1,1,1,1), Ric(N,N) and scalar agree with the metric at 12 states")
    fits = []
    for name, (a, d) in cases.items():
        st = e.pair_state(a, d, Q(1, 2))
        g, T = e.geometry(e.expanding_metric(a, d, Q(1, 2)))["G"], e.six_streams(st["m"], st["E"], Q(3))
        fits.append((st["J"] == 0, len({g[i][i] / T[i][i] for i in I4}) == 1))
    log.passed(all(x == y for x, y in fits) and {x for x, _ in fits} == {True, False},
               "with the constant 3 in the stress, G is proportional to T for the pairs with J = 0 and for no other listed pair")
    table = []
    for name in ("aligned", "turned"):
        a, d = cases[name]
        for t in (Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(2), Q(3)):
            st = e.pair_state(a, d, t)
            g, T = e.geometry(e.expanding_metric(a, d, t)), e.six_streams(st["m"], st["E"])
            miss = {g["G"][i][i] - T[i][i] for i in I4}
            null = sum(g["Ric"][i][j] * N[i] * N[j] for i in I4 for j in I4)
            require(miss == {-3 * st["J"] ** 2 / st["m"] ** 2} and null == e.null_ricci(st) and g["scalar"] == -6 * st["J"] ** 2 / st["m"] ** 3, "closed forms")
            table.append({"pair": name, "t": s(t), "m": s(st["m"]), "J": s(st["J"]), "residual": s(miss.pop()), "null_ricci": s(null), "scalar": s(g["scalar"])})
    log.passed(all(r["residual"] == "0" for r in table if r["pair"] == "aligned")
               and all(Q(r["residual"]) < 0 for r in table if r["pair"] == "turned"),
               "table of the two pairs taken from the metric: the aligned pair satisfies the equation at every listed time, the turned pair at none")
    dial = []
    for k in range(0, 13):
        th = math.radians(15 * k)
        J = -math.sin(th)  # a = e^(i th), d = 1, so J = Im(conj(a) d)
        row = {"degrees": 15 * k, "J": num(J)}
        for t in (0, 1, 2):
            m = 1 + 2 * t * math.cos(th) + t * t
            row[f"residual_t{t}"] = num(-3 * J * J / m ** 2) if m > 1e-12 else None
        dial.append(row)
    rad, good = [], True
    for t in (Q(1, 2), Q(1), Q(2), Q(4)):
        m, tau = t * t, t * t / 2
        rho = 3 / (m * m)
        good = good and rho == 3 / (4 * tau * tau) and m == 2 * tau
        rad.append({"t": s(t), "tau": s(tau), "scale": s(t), "density": s(rho)})
    log.passed(good, "empty start: m = 2 tau and density = 3/(4 tau^2) for unit amplitude")
    w = C(Q(-4, 5), Q(3, 5))
    single = e.mat((1, 1), (0, w))
    twice = e.mul(single, single)
    log.passed(w.size() == 1 and (e.price(single), e.price(twice)) == (Q(1, 2), Q(1, 5)) and e.price(e.mul(e.shear(1), e.shear(1))) == 4 * e.price(e.shear(1)),
               "a turned idle entry lets the price fall on doubling (1/2 to 1/5); the free shear multiplies it by four")
    return {"cases": {k: {"a": cplx(a), "d": cplx(d)} for k, (a, d) in cases.items()}, "table": table, "dial": dial, "radiation": rad}


def loops(log):
    P, A, B, V = (Q(1), Q(2), Q(1, 3), Q(-1, 2)), (Q(1), Q(0), Q(2), Q(1)), (Q(0), Q(1), Q(-1), Q(2)), (Q(2), Q(1), Q(-1), Q(3))
    basis = [e.unit4(i) for i in I4]
    log.passed(all(e.loop_ricci(P, Y, Z) == 2 * (e.lor(P, Y) * e.lor(P, Z) - e.lor(P, P) * e.lor(Y, Z)) for Y in basis for Z in basis),
               "loop Ricci = 2(<P,Y><P,Z> - <P,P><Y,Z>) on all 16 basis pairs")
    log.passed(all(e.on_hermitian(e.generator(P, X), e.hermitian(V)) == e.hermitian(e.omega_map(P, X, V)) for X in (A, B)),
               "the two-by-two generator acts on Hermitian matrices as the four-dimensional loop")
    X, Y = e.generator(P, A), e.generator(P, B)
    require(all(e.det(M) == C(1) for V2 in (X, Y) for M in e.three_steps(V2, Q(2, 7))[0]), "unit determinant")
    co = e.loop_coefficients(X, Y)
    bracket = e.add(e.mul(X, Y), e.mul(Y, X), -1)
    log.passed(co[0] == e.ONE and co[1] == e.scale(0, e.ONE) and co[2] == bracket and bracket != e.scale(0, e.ONE),
               "square loop as an exact polynomial in t: 1, then 0 t, then the commutator at t^2")
    rays = [((1, C(0, 1)), (2, 1)), ((C(1, 2), 3), (C(0, -1), C(1, 1))), ((1, 0), (0, 1))]
    log.passed(all(2 * e.lor(e.ray(a), e.ray(b)) == e.overlap(a, b) for a, b in rays), "2<ray a, ray b> = |a0 b1 - a1 b0|^2")
    k = e.ray(rays[0][0])
    b = e.ray(rays[0][1])
    log.passed(e.loop_ricci(k, b, b) == 2 * e.lor(k, b) ** 2 and 2 * e.lor(k, b) ** 2 == e.overlap(*rays[0]) ** 2 / 2,
               "null reading of the loop = 2<P,k>^2")
    return {"P": [s(x) for x in P], "commutator": [[cplx(x) for x in r] for r in bracket]}


def crossing(log):
    z = [C(1, 1), C(2), C(0, 3), 1, C(Q(1, 2))]
    log.passed(e.area_history(Q(1, 4), z) == e.area_recurrence(Q(1, 4), [C.of(x).size() for x in z]),
               "latest half gains of the arriving pairs obey the two-line recurrence exactly")
    flat = e.area_recurrence(Q(1, 8), [Q(3)] * 16)
    log.passed(all(D == 3 * (n * Q(1, 8)) ** 2 / 2 for n, (D, _) in enumerate(flat)), "constant input is exact at every tick")
    rows, start, good = [], Q(8, 3), True
    for n in (8, 16, 32, 64, 128):
        h = Q(2, n)
        D = e.area_recurrence(h, [e.taper(k * h) for k in range(n)])[-1][0]
        A = start - 2 * D
        bound = 2 * (h + h * h / 3)
        good = good and abs(A - 1) <= bound and A == 1 - 3 * h / 2 + h * h / 6
        rows.append({"steps": n, "h": s(h), "area": num(A), "error": num(A - 1), "bound": up(bound, 6)})
    log.passed(good, "tapered inputs: finite area at (2,2) is 1 - 3h/2 + h^2/6, within 2(h + h^2/3) of 1, at five resolutions")
    g = e.geometry(e.crossing_metric(Q(3, 2), Q(-1, 2), Q(-1, 3), Q(2, 3), Q(1, 5)))
    good = all(g["Ric"][i][j] == {(0, 0): Q(8, 27), (1, 1): Q(4, 45)}.get((i, j), 0) for i in I4 for j in I4)
    log.passed(good and g["scalar"] == 0, "two crossing streams: Ric = G = (phi du^2 + psi dv^2)/A and scalar 0, from the metric alone")
    total, area = e.taper_spent(2) - e.taper_spent(1), start - 2 * e.taper_spent(2)
    v = e.geometry(e.crossing_metric(1, -total, -total, 0, 0))
    K = sum(v["g"][2][l] * v["R"][l][2][3][3] for l in I4)
    log.passed(area == 1 and total == Q(1, 2) and all(x == 0 for r in v["Ric"] for x in r) and K == Q(-1, 8), "after both streams: Ricci is zero and the screen value is -1/8")
    # unit observers T = (al du + be dv) with 2 al be = 1 at A = L = 1, screen axis x, travel axis Z = al du - be dv
    def tidal(X, al, be):
        T = (al, be, 0, 0)
        return [sum(v["R"][l][i][j][k] * X[i] * T[j] * T[k] for i in I4 for j in I4 for k in I4) for l in I4]
    tides = None
    for al in (Q(1), Q(3), Q(2, 7)):
        be = 1 / (2 * al)
        ex, ey, ez = tidal((0, 0, 1, 0), al, be), tidal((0, 0, 0, 1), al, be), tidal((al, -be, 0, 0), al, be)
        now = (ex[2], ey[3], ez[0] / al)
        require(ex == [0, 0, now[0], 0] and ey == [0, 0, 0, now[1]] and ez == [now[2] * al, -now[2] * be, 0, 0], "tidal axes")
        require(tides in (None, now), "tidal values depend on the observer")
        tides = now
    log.passed(tides == (Q(1, 16), Q(1, 16), Q(-1, 8)), "tidal values 1/16, 1/16, -1/8 for three observers moving at different speeds along the beams")
    tau2 = 16 / (18 * total * total)
    log.passed(tides == (Q(2, 9) / tau2, Q(2, 9) / tau2, Q(-4, 9) / tau2) and tau2 == Q(32, 9), "they equal (2, 2, -4)/(9 tau^2) at tau^2 = 32/9")
    tail = []
    for k in range(8):
        u = Q(2) + Q(k, 8)
        A = start - 2 * e.taper_spent(u)
        tail.append({"u": s(u), "area": s(A), "screen_value": num(-1 / (8 * float(A) ** 1.5)),
                     "time_left": num(4 * math.sqrt(2) / 3 * float(A) ** .75)})
    log.passed(start - 2 * e.taper_spent(3) == 0, "the example ends at zero area at (3,3), where the chart stops")
    lines = [{"u": s(Q(k, 8)), "power": s(e.taper(Q(k, 8))), "spent": s(e.taper_spent(Q(k, 8)))} for k in range(25)]
    return {"start_area": s(start), "at": ["2", "2"], "area": s(area), "screen_value": s(K), "tides": [s(x) for x in tides],
            "tau_squared": s(tau2), "refinement": rows, "tail": tail, "profile": lines}


def calculate():
    log = Record()
    data = {"title": "Dynamical Curvature from Reversible Pair Exchanges", "edition": "23 December 2026",
            "units": "G = T, signature (+,-,-,-)", "note": "Strings are exact. Decimals are rounded.",
            "orders": orders(log), "wave": wave(log), "expansion": expansion(log), "loops": loops(log), "crossing": crossing(log)}
    text = json.dumps(data, indent=1, sort_keys=True) + "\n"
    report = ["Dynamical Curvature from Reversible Pair Exchanges: model checks", ""] + log.lines + ["", f"{len(log.lines)} checks passed. 0 failed.", ""]
    return data, {"fixtures.json": text, "TESTS.txt": "\n".join(report)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="replace the two files beside this script")
    args = ap.parse_args()
    _, files = calculate()
    for name, body in files.items():
        if args.write:
            (HERE / name).write_text(body, encoding="utf-8")
    print(files["TESTS.txt"])
