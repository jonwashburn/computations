"""Two-mode hydrogen. Numerical evaluation of the selected current and energy scales."""

import math
from decimal import Decimal as D, localcontext
from fractions import Fraction as F


CALC = "[Calculated]"
BOUND = "[Model input / derived bound]"
ASSUMED = "[Assumed]"
PI = D("3.14159265358979323846264338327950288419716939937510582097494")
MASS = 511000
INVERSE_ALPHA = 137
PRECISION = 52
TOLERANCE = 5e-11


def require(condition, message):
    if not condition:
        raise ValueError(message)


def log_gamma(x):
    """Translate to x>=64, then use the first ten Stirling corrections."""
    require(x.is_finite() and 1 <= x <= 64, "gamma argument outside supported range")
    product = D(1)
    while x < 64:
        product *= x
        x += 1
    corrections = ((1, 12), (-1, 360), (1, 1260), (-1, 1680), (1, 1188),
                   (-691, 360360), (1, 156), (-3617, 122400), (43867, 244188),
                   (-174611, 125400))
    series = sum(D(p) / (q * x ** (2*j+1)) for j, (p, q) in enumerate(corrections))
    return (x - D("0.5")) * x.ln() - x + (2*PI).ln()/2 + series - product.ln()


def moment(s, d):
    require(d.is_finite() and d > 0, "nonpositive radial decay")
    return (log_gamma(s+1) - (s+1) * d.ln()).exp()


def shape(alpha, wave):
    """Use x=m alpha r. The two radial norm factors and the overlap scale together."""
    g1, g2 = ((D(n*n)-alpha**2).sqrt() for n in (1, 2))
    b1, b2 = alpha/(1+g1), alpha/(2+g2)
    z1 = (1+b1*b1) * moment(2*g1, D(2))
    z2 = (1+b2*b2) * moment(2*g2, D(1)) * 2/3
    s, d = g1 + g2, D("1.5")
    require(0 < wave/d < D("0.003"), "cosine moment expansion outside its range")
    require((s+1)*(s+2)*wave**2 <= d**2 and 0 < 3-s <= D(1)/50, "moment hypotheses")
    require(moment(2*g1, D(2)) <= D(1)/4 and moment(2*g2, D(1)) <= 24 and
            moment(s, d) >= D(11)/10, "moment values")
    # Integrating u^(2j)(1-u^2) from zero to one gives 2/((2j+1)(2j+3)).
    term = moment(s, d)
    total = D(0)
    for j in range(10):
        total += term * 2 / ((2*j+1)*(2*j+3))
        term *= -(wave/d)**2 * (s+2*j+1)*(s+2*j+2) / ((2*j+1)*(2*j+2))
    require(abs(term) < D("1e-38"), "unresolved radial tail")
    require(total >= moment(s, d)/3 and z1*z2 <= 36*total**2, "optical normalization")
    return total / (z1*z2).sqrt()


def direct(m, alpha):
    """Binary64 quadrature in y with r=y^2/(m alpha), independent of the moments."""
    require(math.isfinite(m) and 1 <= m <= 1e12 and
            math.isfinite(alpha) and 1e-6 <= alpha <= 0.01, "unsupported quadrature inputs")
    g1, g2 = (math.sqrt(n*n-alpha**2) for n in (1, 2))
    k = m * (0.75*alpha**2) / (g2/2+g1)
    wave = k / (m*alpha)
    # Positive nodes and weights of eight-point Gauss-Legendre on [-1,1].
    pairs = ((0.1834346424956498, 0.3626837833783620),
             (0.5255324099163290, 0.3137066458778873),
             (0.7966664774136267, 0.2223810344533745),
             (0.9602898564975363, 0.1012285362903763))
    count = 4096
    step = 10/count
    norms1, norms2, overlap = [], [], []
    for i in range(1, count+1):
        y = step*i
        x = y*y
        scale = (1 if i == count else 2 if i % 2 == 0 else 4) * 2*y*step/3
        first = x**g1 * math.exp(-x)
        second = x**g2 * math.exp(-x/2)
        angle = math.fsum(w*(1-u*u)*math.cos(wave*x*u) for u, w in pairs)
        norms1.append(scale*first**2)
        norms2.append(scale*second**2)
        overlap.append(scale*first*second*angle)
    z1 = math.fsum(norms1) * (1 + (alpha/(1+g1))**2)
    z2 = math.fsum(norms2) * (1 + (alpha/(2+g2))**2) * 2/3
    sigma = math.sqrt(4*math.pi*alpha/(k*(2*math.pi/k)**3))
    a = sigma * alpha/(1+g1) * math.fsum(overlap)/math.sqrt(z1*z2)
    return {"g": m*g1, "binding": m*alpha**2/(1+g1), "k": k, "a": a,
            "T": math.pi/(math.sqrt(2)*a), "eta": 180*alpha**3*k}


def compare(primary, alternate):
    require(set(alternate) == {"g", "binding", "k", "a", "T", "eta"},
            "missing independent numerical value")
    for key, trial in alternate.items():
        target = float(primary[key])
        require(math.isfinite(target) and math.isfinite(trial) and target > 0 and
                abs(trial-target) <= TOLERANCE*target, f"quadrature disagreement for {key}")


def example(mass=MASS, inverse_alpha=INVERSE_ALPHA):
    """The printed example uses exactly the integers in the argument defaults."""
    require(type(mass) is int and 1 <= mass <= 10**12 and
            type(inverse_alpha) is int and 100 <= inverse_alpha <= 10**6,
            "unsupported illustration inputs")
    with localcontext() as ctx:
        ctx.prec = PRECISION
        m, alpha = D(mass), D(1)/inverse_alpha
        g = m*(1-alpha**2).sqrt()
        k = m*(4-alpha**2).sqrt()/2 - g
        sigma = k*(alpha/(2*PI**2)).sqrt()
        f = shape(alpha, k/(m*alpha))
        a = sigma * alpha/(1+g/m) * f
        eta = 180*alpha**3*k
        duration = PI/(D(2).sqrt()*a)
        b = alpha/(1+g/m)
        norm = 1+b**2/3
        image = (-m*(1-b**2/3) - (alpha*norm+2*b/3)*m*alpha/(g/m))/norm
        require(image < -m, "current image mean")
        values = {"g": g, "binding": m-g, "k": k, "a": a, "T": duration, "eta": eta,
                  "shape": f, "sigma": sigma, "dark": 1440*alpha**3, "image_mean": image,
                  "lower": m-g-eta, "upper": m-g+eta,
                  "work": k/2000, "stored": k/4, "net": k*499/2000}
        compare(values, direct(float(m), float(alpha)))
        require(0 < k < values["lower"] <= values["upper"], "energy ordering")
        require(eta <= k/5000 and values["dark"] < D(1)/4, "ground bounds")
        require(m*alpha**2/2 <= m-g <= m*alpha**2/2*(1+alpha**2), "binding range")
        require(3*m*alpha**2/8 <= k <= 3*m*alpha**2/8*(1+2*alpha**2), "line range")
        require(1 <= 6*f <= 6 and sigma*alpha/12 <= a <= sigma*alpha, "vertex bounds")
        require(sigma <= k/40 <= m*alpha/10000 and sigma**2 <= 3*m*a/2500 and 2*a <= k/2000,
                "optical budgets")
        require(abs(values["stored"]-values["work"]-values["net"]) < D("1e-46"),
                "net energy arithmetic")
        return values


def budgets():
    """Exact scalar arithmetic. Hypotheses about the dynamics come from the paper."""
    u = F(1, 100)
    sigma_k = F(1, 40)
    line = F(2, 5)
    cap = F(1, 10000)
    eta = 180*u**3
    maximum = F(1, 5000)
    require((1+2*u**2)*F(3, 8) <= line and line*u**2 <= cap, "line ceiling")
    require(u/18 <= sigma_k**2 and sigma_k*line*u <= cap, "field scale")
    require(4+4*u**2 <= 6 and 20*(line*u)**2 <= F(3, 2)**2, "current and moment bounds")
    mixed = 6/F(3, 2)**4/(1+(F(8, 3)-1)/50)
    require(mixed > F(11, 10) and 12*F(1, 4)*24 <= 64*F(11, 10)**2, "mixed moment")
    require(F(101, 100)**2*F(2, 3)*F(64, 12)*9 <= 36, "normalization factor")
    require((1-u**2) >= F(9, 10)**2 and F(19, 10)-cap >= F(9, 5), "hole gap")
    require((8*20**2+8)*F(1, 18) <= 180, "floor coefficient")
    require(eta <= maximum and 8*eta == 1440*u**3 < F(1, 4), "allowance")
    require((1+maximum)*line < F(1, 2), "binding above line")
    require(72 <= 9**2 and (9+1)**2*sigma_k**2 == F(1, 16), "row reserve")
    require(1-F(3, 4)-F(1, 8) == F(1, 8), "diagonal reserve")
    require(1+u+u**2 <= F(11, 10) and 2+u <= F(5, 2), "two atomic rows")
    require(F(5, 2)*(F(11, 10)+u) <= 3 and F(5, 2)+u <= 3, "three resonant rows")
    require(24*(2+3) <= 11**2 and 3*(11+u) <= 36, "degree estimates")
    require(F(3+9, 1)/F(9, 5) <= 7 and F(36, 8)+4 <= 9, "high row")
    require(4*cap/F(9, 5) <= F(1, 60)**2, "hole amplitude")
    heavy, reverse = F(13, 500), F(9, 200)
    require(21*F(3, 2500) <= heavy, "high drive")
    require((3+F(27, 60)+6*u)*sigma_k/2 <= reverse, "reverse drive")
    later = heavy+reverse
    require(later == F(71, 1000), "outside links")
    force, time_limit = heavy + F(5, 2)*later, F(9, 4)
    require(force <= F(2, 9) and math.pi/math.sqrt(2) <= time_limit, "phase error")
    full_error = F(2, 9)*time_limit
    photon_floor = (1-full_error/2)**2/2
    receiver_floor = (1-full_error)**2
    common = min(photon_floor, receiver_floor)
    work = 2*sigma_k*u
    net = common-work
    require(common == F(1, 4) and work == F(1, 2000) and net == F(499, 2000),
            "full-model event and energy bounds")
    return {"alpha_limit": u, "mixed_moment_floor": mixed, "eta_over_k_limit": maximum,
            "dark_ceiling": 8*eta, "heavy": heavy, "reverse": reverse, "later": later,
            "force_sum": force, "phase_coefficient": F(2, 9), "aT_limit": time_limit,
            "half_error": full_error/2, "full_error": full_error,
            "probability_floor": common, "work_limit": work, "net_floor": net,
            "net_percent": 100*net, "force_margin": F(2, 9)-force,
            "extra_work_until_zero_net": net}


def direct_chain(u):
    """Independent exponential of the resonant three-by-three matrix on the initial x."""
    require(math.isfinite(u) and 0 <= u <= 1, "comparison time outside [0,T]")
    step = -1j*math.pi*u/math.sqrt(2)
    term = (1+0j, 0j, 0j)
    sums = list(term)
    for n in range(1, 49):
        x, y, z = term
        term = tuple((step/n)*v for v in (y, x+z, y))
        sums = [a+b for a, b in zip(sums, term)]
    require(max(map(abs, term)) < 1e-32, "unresolved exponential tail")
    return tuple(abs(x)**2 for x in sums)


def curve(u):
    """Evaluation in the comparison alone, with exact values at the three landmarks."""
    require(isinstance(u, F) and 0 <= u <= 1, "invalid comparison time")
    exact_cos = {F(0): F(1), F(1, 2): F(0), F(1): F(-1)}
    if u in exact_cos:
        c = exact_cos[u]
    else:
        with localcontext() as ctx:
            ctx.prec = PRECISION
            x = PI*u.numerator/u.denominator
            term, total = D(1), D(1)
            for j in range(1, 37):
                term *= -x*x/((2*j-1)*(2*j))
                total += term
            require(abs(term) < D("1e-48"), "unresolved cosine tail")
            c = F(total)
    probabilities = ((1+c)**2/4, (1-c*c)/2, (1-c)**2/4)
    require(min(probabilities) >= 0 and sum(probabilities) == 1, "probability sum")
    trial = direct_chain(float(u))
    require(all(abs(float(p)-q) < 1e-13 for p, q in zip(probabilities, trial)),
            "resonant exponential disagrees with comparison")
    return probabilities


def landmarks():
    bound = budgets()["probability_floor"]
    return [(t, curve(t), event, F(1) if not t else bound)
            for t, event in zip((F(0), F(1, 2), F(1)), "xyz")]
