"""Every number printed in the paper or used by the figures, from the model. Standard library only."""
import json
import math
from pathlib import Path

try:
    from . import engine as e
except ImportError:
    import engine as e

ROOT2 = math.sqrt(2)
PAIR = [(ROOT2, 0), (0, ROOT2)]                      # opposite unit-energy rays along the z axis
THIRD = [[2 / 3, -1 / 3, 2 / 3], [2 / 3, 2 / 3, -1 / 3], [-1 / 3, 2 / 3, 2 / 3]]
TRIPLE = [(1, 0), (0, 1), (1, 1j)]
OBSERVER = (1, 1, 1)
SPEEDS = (0.0, 0.3, 0.6, 0.9)
DELAYS = (0.25, 0.5, 1.0, 2.0, 10.0, 100.0, 1e4, 1e6)
CONES = (1, 5, 15, 30, 60, 90)


def rays(rows):
    return [e.momentum(r) for r in rows]


def halves(momenta):
    return [tuple(x / 2 for x in p) for p in momenta for _ in (0, 1)]


def examples():
    A, T = rays(PAIR), rays(TRIPLE)
    return [
        ("Half exchanged, p=1/2", A, rays(e.mix(0.5, PAIR))),
        ("p=16/25", A, rays(e.mix(16 / 25, PAIR))),
        ("Full swap, p=1", A, rays(e.mix(1.0, PAIR))),
        ("Each ray split in two", A, halves(A)),
        ("Three rays turned", T, rays(e.apply_matrix(THIRD, TRIPLE))),
    ]


def kernel_table():
    return [{"c": c, "closed": e.sky_kernel(c), "rings": e.kernel_by_rings(c)} for c in (1.0, 0.5, 0.0, -0.5, -1.0)]


def example_table():
    out = []
    for name, A, B in examples():
        P = e.total(A)
        m2 = e.dot(P, P)
        N = 400
        out.append({"name": name, "m2": m2, "entropy": e.gamma_three_entropies(A, B) / m2, "sky": e.gamma_sky(A, B) / m2,
                    "powers": (e.gamma_moments(A, B, N) + 4 * e.direction_energy_square(A, B) / N) / m2})
    return out


def observer_table():
    A, B = rays(PAIR), rays(e.mix(16 / 25, PAIR))
    short = [B[0], tuple(0.9 * x for x in B[1])]
    out = []
    for v in SPEEDS:
        def L(X):
            return [e.boost(p, OBSERVER, v) for p in X]
        out.append({"speed": v, "balanced": e.gamma_pairs(L(A), L(B)), "missing": e.gamma_pairs(L(A), L(short))})
    return out


def shape_table():
    """Change of each comparison when the observer moves at right angles to a balanced change."""
    A, B = rays(PAIR), rays(e.mix(16 / 25, PAIR))
    out = []
    for name, F in e.SHAPES.items():
        base = e.comparison(F, A, B)
        moved = e.comparison(F, [e.boost(p, (0, 1, 0), 0.6) for p in A], [e.boost(p, (0, 1, 0), 0.6) for p in B])
        out.append({"shape": name, "ratio": moved / base})
    return out


def delay_table():
    return [{"delay": s, "work": e.work(s), "distance": e.distance(s),
             "logarithm": 2 / math.pi * (math.log(s) + e.EXAMPLE_CONSTANT)} for s in DELAYS]


def cone_table():
    return [{"half_angle": a, "price": e.turning_price(a), "multipoles": e.turning_price_multipoles(a)} for a in CONES]


def laboratory():
    EP = e.planck_energy()
    E, T, p = 2e6, 1e-9, 0.5
    G = e.NEWTON / e.LIGHT ** 5
    return {"planck_energy_joule": EP, "quanta_per_efold_at_planck_energy": e.quanta_per_efold(EP, p),
            "least_export_joule": G * 4 * E * E * e.binary_entropy(p) / T, "energy_joule": E, "duration_second": T}


def results():
    return {
        "[Calculated]": {
            "kernel": kernel_table(), "examples": example_table(), "observers": observer_table(),
            "shapes": shape_table(), "delays": delay_table(), "cones": cone_table(),
            "delay_constant": e.EXAMPLE_CONSTANT, "area_under_deficit": deficit_area(),
        },
        "[Model input / derived bound]": {
            "laboratory": laboratory(),
            "constants": {"G_N": e.NEWTON, "hbar": e.HBAR, "c": e.LIGHT, "source": "CODATA 2018"},
        },
        "[Assumed]": [
            "each light ray contributes the linear memory response, without the memory of the outgoing waves themselves",
            "outgoing energy is G times the squared rate of the summed signal, at every time scale",
            "the reversal sends the same total signal as the change with the opposite sign, at the same delay in every direction",
            "quanta at angular frequency w each account for energy hbar w",
            "one source spectrum serves every delay, with nothing at zero frequency",
            "for the return theorem: point launch, conserved source, causal flux, the linear signal law with no incoming field, and an energy bill after the launch, at every time scale, that the escaping energy covers. The cost of starting the signal at the launch and of ending it at the gathering is not counted (R1 to R5)",
            "the gain G has no value derived in the paper",
        ],
    }


def deficit_area(n=2000):
    """Integral over all delays of plateau minus work, units G Gamma. Midpoint rule."""
    return math.fsum(e.work(5.0) - e.work((j + 0.5) / n) for j in range(n)) / n


def fixtures():
    """Input and output pairs that any other implementation must reproduce."""
    A = rays(PAIR)
    sky = []
    B = rays(e.mix(16 / 25, PAIR))
    s = [(x * p[0], tuple(v / p[0] for v in p[1:])) for x, p in e.signed(A, B)]
    for z, f in ((0.2, 0.3), (-0.7, 1.9), (0.95, 4.0), (0.0, 3.1), (-0.4, 5.5)):
        n, b, k = e.frame(z, f)
        sky.append({"z": z, "bearing": f, "power": abs(sum(x * e.ray_signal(n, b, k, a) for x, a in s)) ** 2})
    crossing = []
    for c in (-1.0, -0.5, 0.0, 0.5):
        rows = pair_at(c)
        X = rays(rows)
        for p in (0.1, 0.5, 0.64, 0.9):
            Y = rays(e.mix(p, rows))
            crossing.append({"incoming_cosine": c, "p": p, "gamma": e.gamma_pairs(X, Y), "m2": 2 * (1 - c),
                             "in_in": e.gamma_pairs(X, []), "out_out": e.gamma_pairs(Y, []),
                             "out_energies": [p[0] for p in Y],
                             "cross": -(e.gamma_pairs(X, Y) - e.gamma_pairs(X, []) - e.gamma_pairs(Y, [])) / 2})
    return {
        "about": {
            "kernel": "[Calculated] sky average of the product of the signals of two rays of energy 1 at cosine c, logarithms natural",
            "entropy": "[Calculated] h(p) with natural logarithms",
            "sky": "[Calculated] two rays of energy 1 along +z and -z, turned with p = 16/25. Squared signal of the change, seen from height z "
                   "and bearing in radians",
            "crossing": "[Calculated] two incoming rays of energy 1 whose directions have cosine incoming_cosine, symmetric about the z axis "
                        "in the x-z plane. The outgoing pairs are sqrt(1-p) r + sqrt(p) s and -sqrt(p) r + sqrt(1-p) s for the incoming pairs "
                        "r = sqrt(2) (cos(t/2), sin(t/2)) and s = sqrt(2) (cos(t/2), -sin(t/2)), with cos(2t) = incoming_cosine. Their "
                        "energies out_energies generally differ. in_in and out_out are the averaged squared signals of the incoming and of the "
                        "outgoing rays alone. cross is the average of the product of those two signals and can be negative. It is no "
                        "probability. gamma = in_in + out_out - 2 cross",
            "observers": "[Calculated] Table 3. Two rays of energy 1 along +z and -z before the turn, energies in that unit",
            "delay": "[Calculated] tent pulse, delay in units of T, work in G Gamma/T, distance in G Gamma/hbar, under the premises of Section 7",
            "cone": "[Calculated] half-angle in degrees, price in M^2/D",
            "survivor": "[Calculated] the subtraction in Corollary 14, under the premises R1 to R5",
            "laboratory": "[Model input / derived bound] joules and seconds, with G = G_N/c^5",
        },
        "kernel": [{"c": k / 10, "value": e.sky_kernel(k / 10)} for k in range(-10, 11)],
        "entropy": [{"p": k / 20, "h": e.binary_entropy(k / 20)} for k in range(21)],
        "sky": sky, "crossing": crossing, "observers": observer_table(),
        "delay": [{"delay": s, "work": e.work(s), "distance": e.distance(s)}
                  for s in (0.05, 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 5, 10, 19, 21, 100, 1e3, 1e4, 1e6, 1e9)],
        "cone": [{"half_angle": a, "price": e.turning_price(a)} for a in (2, 5, 10, 20, 30, 45, 60, 75, 85, 90)],
        "survivor": [{"total": 1.0, "beams": b, "left": e.largest_survivor(1.0, [b / 2, b / 2])} for b in (0, 0.25, 0.5, 1)],
        "laboratory": laboratory(),
    }


def pair_at(c):
    """Two unit-energy rays whose directions have cosine c, symmetric about the z axis in the x-z plane."""
    t = math.acos(c) / 2
    up, down = ROOT2 * math.cos(t / 2), ROOT2 * math.sin(t / 2)
    return [(up, down), (up, -down)]


def write(folder):
    folder = Path(folder)
    (folder / "results.json").write_text(json.dumps(results(), indent=1) + "\n")
    (folder / "fixtures.json").write_text(json.dumps(fixtures(), indent=1) + "\n")


if __name__ == "__main__":
    write(Path(__file__).resolve().parent)
    print("[Calculated] results.json and fixtures.json written")
