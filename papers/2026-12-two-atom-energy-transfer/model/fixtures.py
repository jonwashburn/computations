"""Build every number, table cell and plotted point of the paper, and the values its web page is tested with."""

import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import (BOUND, BRANCH, CALC, DIPOLE_1S, DIPOLE_2S, Circuit, FullHost, Hydrogen, Line,
                    bessel, bound_part, chain, circuit_floor, current_floor, edge_error, escape_share,
                    mirror_strength, need)

INVERSE_ALPHA = 137.035999      # [Model input] rounded
ELECTRON_EV = 510998.95         # [Model input] rounded
HC_EV_NM = 1239.841984          # exact by the definition of the units, rounded
PROTON = 1836.152673            # [Model input] proton to electron mass ratio, rounded
TWO_PHOTON = 8.229              # [Model input] decays of 2s per second
N = 4
TIMES = (0.5, 6, 12, 24, 48, 96)
RETURNED = (0.0, 0.25, 0.5, 0.75, 1.0)
ARM = 130                       # red cells retained on each side
COUPLINGS = (20, 40, 80, 160)   # Delta / J
CURVE_X = [i * 0.25 for i in range(0, 161)]


def ratios(atom):
    lines, names = (atom.blue, atom.red), ("1s", "2s")
    return [[atom.current(names[d], lines[c]) / atom.current(names[c], lines[c])
             for d in (0, 1)] for c in (0, 1)]


def line_rows():
    rows = {}
    for x in TIMES:
        r = Line(x, N).readings()
        e_a = (32 / 27) * r["A3p"] + r["A2s"]
        e_b = (32 / 27) * r["B3p"] + r["B2s"]
        rows[str(x)] = dict(r, E_A=e_a, E_B=e_b)
    return rows


def mirror_row(rho):
    kappa = mirror_strength(rho)
    D, m, x = N + 1, N + 3, 100.0
    u = chain(x, 215, D + 215, {m: kappa}, step=0.05)
    direct = math.fsum(v * v for n, v in enumerate(u, -215) if n > D)
    exact = Line(x, N, kappa, m).readings()["B2s"]
    need(abs(direct - exact) < 1e-9, "two routes to the mirrored line disagree")
    return str(rho), {"kappa": kappa, "limit": escape_share(kappa), "direct": direct,
                      "exact": exact, "late": Line(2000, N, kappa, m).readings()["B2s"]}


def full_row(inverse):
    """both transitions, hydrogen ratios, 0 <= x < 40

    The wrong transition rings at the frequency Delta. The 640 readings are at
    x = k/2 + (j/8) (2 pi J / Delta) with k = 0..79 and j = 0..7.
    """
    atom = Hydrogen(1 / INVERSE_ALPHA)
    host = FullHost(N, ARM, 1 / inverse, ratios(atom))
    v = host.start()
    far = worst = drift = edge = x = 0.0
    low = 1.0
    samples, readings, last, far_at = [], 0, 0.0, 0.0

    def sample():
        samples.append({"x": x, **{key: r[key] for key in
                                   ("A3p", "A2s", "B3p", "B2s", "E_A", "E_B", "E_field", "E_int",
                                    "total", "cuts")}})
    fine = 2 * math.pi / inverse / 8
    for k in range(80):
        v, x = host.advance(v, 0.5 * k - x), 0.5 * k
        for j in range(8):
            if j:
                v, x = host.advance(v, fine), x + fine
            r = host.readings(v)
            if j == 0 and k and (k % 8 == 0 or k in (1, 2)):
                sample()
            readings, last, edge = readings + 1, x, max(edge, host.near_ends(v))
            gap = host.distance(v, Line(x, N))
            far, far_at = max((far, far_at), (gap, x))
            worst = max(worst, abs(r["E_int"]) * inverse)
            drift = max(drift, abs(r["total"] - 32 / 27), abs(r["norm"] - 1))
            if x >= 2 * (N + 2):
                low = min(low, r["B2s"])
    v, x = host.advance(v, 40.0 - x), 40.0
    r = host.readings(v)
    sample()
    need(max(edge, host.near_ends(v)) < 1e-18, "the arms are too short for this window")
    need(last < 40, "a reading lies outside the stated range")
    return str(inverse), {"distance": far, "distance_at": far_at, "floor": low, "interaction": worst, "drift": drift,
                          "readings": readings, "last": last, "emission_norm": host.contact_norm(),
                          "samples": samples}


def strong_floor():
    """the least 2s probability of B for 12 <= x <= 40 when the hopping rate equals the gap"""
    host = FullHost(N, ARM, 1.0, ratios(Hydrogen(1 / INVERSE_ALPHA)))
    v, low = host.advance(host.start(), 12.0), 1.0
    for k in range(113):
        if k:
            v = host.advance(v, 0.25)
        low = min(low, host.readings(v)["B2s"])
    return low


def full_mirror(rho):
    """the sealed and open exits again, now with both transitions active"""
    atom = Hydrogen(1 / INVERSE_ALPHA)
    kappa, m = mirror_strength(rho), N + 3
    host = FullHost(N, ARM, 1 / 80, ratios(atom), kappa=kappa, m=m)
    v, far = host.start(), 0.0
    for k in range(1, 41):
        v = host.advance(v, 1.0)
        far = max(far, host.distance(v, Line(float(k), N, kappa, m)))
        need(host.near_ends(v) < 1e-18, "the arms are too short for this window")
    return str(rho), {"distance": far, "B2s": host.readings(v)["B2s"]}


def circuit_rows():
    out = {}
    cases = {
        "open": dict(theta=1.0, P=0.25, R=0.25, delay=6, phase=0.7),
        "quarter": dict(theta=1.0, P=0.25, R=0.25, delay=6, phase=0.7, beta=(0.5, 0.5), loop=(3, 2)),
        "a_sealed": dict(theta=1.0, P=0.25, R=0.25, delay=6, phase=0.7, beta=(1.0, 0.0), loop=(3, 2)),
        "resonant_seal": dict(theta=1.0, P=0.25, R=0.25, delay=6, phase=0.7, beta=(0.0, 1.0),
                              loop=(1, 2)),
        "detuned_seal": dict(theta=1.0, P=0.25, R=0.25, delay=6, phase=0.7, beta=(0.0, 1.0),
                             loop=(1, 3)),
    }
    for name, setup in cases.items():
        run = Circuit(**setup)
        first = None
        peak = 0.0
        for _ in range(3000):
            run.step()
            if run.n == setup["delay"] + 1:
                first = (run.upper(1), run.stored(1))
            peak = max(peak, run.stored(1))
            if run.n % 500 == 0:
                need(abs(run.weight() - 1) < 1e-10, "the circuit loses weight")
        floor = circuit_floor(setup["theta"], setup["P"], setup["R"], setup.get("beta", (0.0, 0.0)),
                              setup.get("loop", (1, 1)))
        out[name] = {"first_upper": first[0], "first_stored": first[1], "peak": peak,
                     "stored": run.stored(1), "upper": run.upper(1), "inside": run.inside(),
                     "floor": floor}
    return out


def trapped_row():
    """no outlet of any kind for red light, and no other blue modes"""
    run = Circuit(math.pi / 2, .25, .5, 1, 0.0, (1.0, 1.0), (1, 1), (math.pi, math.pi))
    for _ in range(3000):
        run.step()
    return {"upper": run.upper(1), "stored": run.stored(1)}


def window_row():
    """the open line when 2s decays by itself, at a rate that is small beside J"""
    D, rate, rows = N + 1, 1e-3, []
    for x in (12.0, 20.0, 40.0, 80.0):
        reach = int(2 * x) + 40
        u = chain(x, reach, D + reach, step=.05, loss=rate, second=D)
        rows.append({"x": x, "B2s": math.fsum(v * v for v in u[reach + D + 1:]), "bound": .25 - rate * x})
    return {"rate": rate, "rows": rows, "end_ms": 1000 / (8 * TWO_PHOTON), "J_over_cells": 16 * TWO_PHOTON}


def hydrogen_rows():
    h = Hydrogen(1 / INVERSE_ALPHA)
    scale = ELECTRON_EV * h.alpha
    R = ratios(h)
    blue, red = current_floor()
    for name, k in (("1s", h.blue), ("1s", h.red), ("2s", h.blue), ("2s", h.red)):
        need(abs(h.current(name, k) / h.current_by_quadrature(name, k) - 1) < 1e-10,
             "two routes to a current disagree")
    return {"E_eV": h.blue * scale, "red_eV": h.red * scale, "gap_eV": h.gap * scale,
            "kept_share": h.gap / h.blue,
            "C1s_blue": h.current("1s", h.blue), "C2s_red": h.current("2s", h.red),
            "C2s_blue": h.current("2s", h.blue), "C1s_red": h.current("1s", h.red),
            "r01": R[0][1], "r10": R[1][0],
            "limit_1s": float(DIPOLE_1S), "limit_2s": float(DIPOLE_2S),
            "branch": float(BRANCH),
            "branch_here": h.red * h.current("2s", h.red) ** 2 / (h.blue * h.current("1s", h.blue) ** 2),
            "floor_blue": float(blue), "floor_red": float(red),
            "wave_blue_nm": HC_EV_NM / (h.blue * scale), "wave_red_nm": HC_EV_NM / (h.red * scale)}


def curves():
    out = {}
    for rho in (0.0, 0.5, 1.0):
        k = mirror_strength(rho)
        out[str(rho)] = [Line(x, N, k, N + 3).readings()["B2s"] for x in CURVE_X]
    energy = {"A": [], "B": [], "field": []}
    for x in CURVE_X:
        r = Line(x, N).readings()
        energy["A"].append((32 / 27) * r["A3p"] + r["A2s"])
        energy["B"].append((32 / 27) * r["B3p"] + r["B2s"])
        energy["field"].append((32 / 27) * r["blue"] + (5 / 27) * (r["A2s"] + r["B2s"]))
    return {"x": CURVE_X, "stored": out, "energy": energy}


def first_run():
    """A's own exit shut, integrated without any closed form"""
    D, out = N + 1, {}
    for x in (2.0, 3.5, 5.5, 8.0, 17.0):
        u = chain(x, 0, D + 80)
        out[str(x)] = {"A3p": u[0] ** 2, "blue": math.fsum(v * v for v in u[1:D]), "B3p": u[D] ** 2,
                       "B2s": math.fsum(v * v for v in u[D + 1:])}
    return out


def build(workers=4):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        full = pool.map(full_row, COUPLINGS)
        sealed = pool.map(full_mirror, (0.5, 1.0))
        mirror = pool.map(mirror_row, RETURNED)
        strong = pool.submit(strong_floor)
        R = ratios(Hydrogen(1 / INVERSE_ALPHA))
        data = {"provenance": {"inputs": BOUND, "settings": "chosen for the runs, like every x, z, N, rho, extra and rate below",
                               "all other entries": CALC}, "N": N,
                "settings": {"red_cells": ARM, "times": TIMES, "returned": RETURNED, "Delta_over_J": COUPLINGS},
                "inputs": {"inverse_alpha": INVERSE_ALPHA, "electron_eV": ELECTRON_EV,
                           "proton_ratio": PROTON,
                           "hc_eV_nm": HC_EV_NM, "two_photon_per_s": TWO_PHOTON},
                "line": line_rows(), "circuit": circuit_rows(), "trapped": trapped_row(),
                "window": window_row(), "bound": dict(bound_part(20, R[0][1], R[1][0]), Delta_over_J=20),
                "strong_floor": strong.result(), "hydrogen": hydrogen_rows(),
                "curves": curves(), "first_run": first_run(), "mirror": dict(mirror), "full": dict(full),
                "full_mirror": dict(sealed)}
    data["cut_error"] = edge_error(40, ARM, N + 1 + ARM)
    data["bessel_probe"] = {"z": 7.5, "values": bessel(7.5, 12)}
    probes = []
    for x, n_cells, rho, extra in ((0.4, 1, 0.0, 0), (3.0, 2, 0.3, 0), (7.25, 5, 0.8, 3),
                                   (15.0, 7, 0.5, 2), (31.0, 3, 1.0, 1), (22.0, 9, 0.0, 0)):
        k = mirror_strength(rho)
        r = Line(x, n_cells, k, n_cells + 1 + extra).readings()
        probes.append({"x": x, "N": n_cells, "rho": rho, "extra": extra, **r})
    data["line_probes"] = probes
    return data


def rounded(value):
    if isinstance(value, float):
        return float(f"{value:.12g}")
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [rounded(v) for v in value]
    return value


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("fixtures.json")
    target.write_text(json.dumps(rounded(build()), indent=1) + "\n", encoding="utf-8")
    print(CALC, "wrote", target)
