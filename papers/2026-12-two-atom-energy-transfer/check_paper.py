"""Compare every computed number, plotted point and key formula in main.tex with the engine.

A number that the paper calculates is written \\val{key}{printed}. The key names the
quantity below. Its printed digits must be the correctly rounded value. Three entries are
stated ceilings and must lie above the value. For the ceiling on the cut arms the value must
also be within a factor of ten.

The formula list pairs a statement in the paper with a numerical test of it. These tests are
finite samples. They can expose a wrong statement. The proofs are in the paper.
"""

import argparse
from decimal import Decimal, ROUND_HALF_EVEN
from fractions import Fraction as F
import json
import math
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "model"))
import engine as eng
from engine import need

CEILINGS = {"drift", "cut", "circuit.resonant_seal.stored"}
TABULATED = {"nist.blue": 102.57222, "nist.red": 656.285}   # [Model input] nm, vacuum and air


def uncomment(source):
    return re.sub(r"(?<!\\)%[^\n]*", "", source)


def vals(source):
    """every \\val{key}{printed}, with nested braces, plus the text without them"""
    found, rest, i = [], [], 0
    token = "\\val{"
    while True:
        j = source.find(token, i)
        if j < 0:
            rest.append(source[i:])
            return found, "".join(rest)
        rest.append(source[i:j])
        k = source.index("}", j)
        key = source[j + len(token):k]
        need(source[k + 1] == "{", f"malformed entry {key}")
        depth, e = 1, k + 2
        while depth:
            depth += {"{": 1, "}": -1}.get(source[e], 0)
            e += 1
        found.append((key, source[k + 2:e - 1]))
        i = e


def lookup(data, key):
    """walk the nested tables; an outer key may itself contain a point"""
    node, parts = data, key.split(".")
    while parts:
        for cut in range(len(parts), 0, -1):
            name = ".".join(parts[:cut])
            if isinstance(node, dict) and name in node:
                node, parts = node[name], parts[cut:]
                break
        else:
            raise ValueError(f"no computed quantity named {key}")
    need(isinstance(node, (int, float)) and not isinstance(node, bool), f"{key} is not a number")
    return node


def quantities(data):
    h = data["hydrogen"]
    extra = {
        "early.4": data["line"]["0.5"]["B3p"] + data["line"]["0.5"]["B2s"],
        "cut": data["cut_error"],
        "drift": max(row["drift"] for row in data["full"].values()),
        "recoil.blue": h["wave_blue_nm"] * (1 + 1 / data["inputs"]["proton_ratio"]),
        "recoil.red": h["wave_red_nm"] * (1 + 1 / data["inputs"]["proton_ratio"]),
        **TABULATED,
    }
    return lambda key: extra[key] if key in extra else lookup(data, key)


def parse(printed):
    """a decimal, or mantissa times a power of ten"""
    text = printed.strip().strip("$")
    match = re.fullmatch(r"(?:(\d+(?:\.\d+)?)\\times)?10\^\{(-?\d+)\}", text)
    if match:
        return Decimal(match[1] or "1"), int(match[2])
    need(re.fullmatch(r"\d+(?:\.\d+)?", text), f"unreadable number {printed}")
    return Decimal(text), 0


def compare(key, printed, value):
    mantissa, power = parse(printed)
    if key in CEILINGS:
        ceiling = float(mantissa) * 10.0 ** power
        need(0 <= value < ceiling, f"{key} exceeds its stated ceiling")
        need(key != "cut" or value > ceiling / 10, f"{key} is stated too loosely")
        return
    exact = Decimal(repr(value)).scaleb(-power)
    step = Decimal(1).scaleb(mantissa.as_tuple().exponent)
    need(exact.quantize(step, ROUND_HALF_EVEN) == mantissa,
         f"{key} prints {printed}, the calculation gives {value!r}")


# ------------------------------------------------------------------ tables

TABLES = {
    "tab:line": (r"$Jt$ & $\pr A{\up}$ & $\pr B{\up}$ & $\pr B{\sh}$ & $E_A/\Delta$ & $E_B/\Delta$",
                 {f"${x}$": [f"line.{x}.{k}" for k in ("A3p", "B3p", "B2s", "E_A", "E_B")]
                  for x in (6, 12, 24, 48, 96)}),
    "tab:exit": (r"$\rho$ & $\kappa$ & integration, $Jt=100$ & formula, $Jt=2000$ & $(1-\rho)/2$",
                 {f"${name}$": [f"mirror.{rho}.{k}" for k in ("kappa", "direct", "late", "limit")]
                  for name, rho in (("0", 0.0), ("1/4", .25), ("1/2", .5), ("3/4", .75), ("1", 1.0))}),
    "tab:both": (r"$\Delta/J$ & largest $\norm{\psi-\phi}$ & least $\pr B{\sh}$ for $Jt\ge12$ & largest $\lvert\av{H_I}\rvert/J$",
                 {f"${i}$": [f"full.{i}.{k}" for k in ("distance", "floor", "interaction")]
                  for i in (20, 40, 80, 160)}),
    "tab:hydrogen": (r"Quantity & Value & ", {
        "blue quantum $E$": ["hydrogen.E_eV", "hydrogen.wave_blue_nm"],
        r"red quantum $E-\Delta$": ["hydrogen.red_eV", "hydrogen.wave_red_nm"],
        r"energy left in $2s$, $\Delta$": ["hydrogen.gap_eV", "hydrogen.kept_share"],
        "$C_0$ at the blue line": ["hydrogen.C1s_blue"], "$C_1$ at the red line": ["hydrogen.C2s_red"],
        "$r_{01}(0)$": ["hydrogen.r01"], "$r_{10}(0)$": ["hydrogen.r10"]}),
}


def tables(main):
    """each number stands in the row and column that its key names"""
    for label, (head, rows) in TABLES.items():
        start = main.index(r"\label{" + label + "}")
        table = main[start:main.index(r"\end{table}", start)]
        top, rest = table.split(r"\midrule")
        need(top.split(r"\toprule")[1].strip() == head + r"\\", f"the header of {label} changed")
        lines = [line.strip() for line in rest.split(r"\bottomrule")[0].split("\n") if line.strip()]
        need(len(lines) == len(rows), f"{label} has a different number of rows")
        for line, (name, keys) in zip(lines, rows.items()):
            cells = [cell.strip() for cell in line.split("&")]
            need(cells[0] == name, f"{label} expects the row {name}")
            need(len(cells) == head.count("&") + 1, f"{label} has a different number of columns")
            found = [[k for k, _ in vals(cell)[0]] for cell in cells[1:]]
            need(found == [[k] for k in keys] + [[]] * (len(found) - len(keys)),
                 f"{label} has misplaced entries in the row {name}")


# ------------------------------------------------------------------ plots

def plots(data):
    xs, out = data["curves"]["x"], {}

    def path(style, ys):
        points = " ".join(f"({x:g},{y:.4f})" for x, y in zip(xs, ys))
        return f"\\draw[{style}] plot[smooth] coordinates {{{points}}};"
    stored, energy = data["curves"]["stored"], data["curves"]["energy"]
    dash = "dash pattern=on 5pt off 1.6pt on .8pt off 1.6pt"
    out["exit"] = [path("line width=1pt", stored["0.0"]), path("densely dashed", stored["0.5"]),
                   path(dash, stored["1.0"])]
    out["energy"] = [path("line width=1pt", energy["B"]), path("densely dashed", energy["A"]),
                     path(dash, energy["field"])]
    return {name: "\n".join(rows) + "\n" for name, rows in out.items()}


def plot_blocks(source):
    return {m[1]: m[2] for m in
            re.finditer(r"% PLOT (\w+) BEGIN\n(.*?)% PLOT \1 END\n", source, re.S)}


def draw(source, data):
    for name, body in plots(data).items():
        pattern = re.compile(rf"(% PLOT {name} BEGIN\n).*?(% PLOT {name} END\n)", re.S)
        source, count = pattern.subn(lambda m: m[1] + body + m[2], source)
        need(count == 1, f"plot {name} needs one marked block")
    return source


# ------------------------------------------------------------------ formulas

def compact(source):
    text = re.sub(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|quad|qquad|displaystyle)(?![a-zA-Z])", "", source)
    text = re.sub(r"\\[,!:;]", "", text)
    text = re.sub(r"\\[dt]frac", r"\\frac", text)
    return re.sub(r"\s+|&", "", text)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def reflected_mean(kappa, panels=4096):
    """uniform average over k of 1 - T(k)"""
    q = kappa * kappa
    return math.fsum((1 - q) ** 2 / ((1 - q) ** 2 + 4 * q * math.sin(math.pi * (i + .5) / panels) ** 2)
                     for i in range(panels)) / panels


def formulas(data):
    """(name, LaTeX in the paper, value test of the same statement)"""
    line = eng.Line
    h = data["hydrogen"]
    grid = [(N, 2 * (N + 2) * s) for N in (1, 2, 4, 9) for s in (1.0, 1.1, 1.7, 3.0)]
    b = max(1.0, h["r01"], h["r10"])
    circuit = data["circuit"]
    s, c = math.sin(1.0), math.cos(1.0)

    def early():
        """couplings and times at which the bound is far below the trivial value two"""
        for inverse in (400, 1000):
            g = 1 / inverse
            host = eng.FullHost(2, 22, g, ((1.0, h["r01"]), (h["r10"], 1.0)))
            v, x = host.start(), 0.0
            for target in (math.pi * g, .5, 1.0, 2.0):
                v, x = host.advance(v, target - x), target
                bound = 4 * b * g + x * (12 * b + 5 * b * b) * g
                need(bound < .2, "the early bound is not tested where it says something")
                if not 0 < host.distance(v, line(x, 2)) <= bound:
                    return False
        return True

    def pulse_tail():
        """the integral that bounds the late residual, and the pulse itself, by quadrature"""
        L, D, x1, panels = 2, 5, 16.0, 2000
        step = x1 ** -.5 / panels                       # x = y^-2 maps the tail to a finite range
        bound = math.fsum(4 * L * (D + 2 * L) * 2 for _ in range(panels)) * step
        if not close(2 * b * bound, 16 * b * L * (D + 2 * L) * x1 ** -.5):
            return False
        total, dx = 0.0, .05
        for i in range(1200):
            J = eng.bessel(2 * (x1 + (i + .5) * dx), D + 4 * L)
            total += dx * sum(abs(J[n] - sum(J[n + 4 * j] for j in range(1, L + 1)) / L) for n in (0, D))
        return 0 < total <= bound

    def emission():
        """the norm of the emission operator itself, for several contact ratios"""
        for r01, r10 in ((h["r01"], h["r10"]), (1.0, 1.0), (-.8, 1.3), (0.0, 0.0)):
            size = max(1.0, abs(r01), abs(r10))
            norm = eng.FullHost(3, 4, .05, ((1.0, r01), (r10, 1.0))).contact_norm()
            if not math.sqrt(2) - 1e-9 <= norm <= math.sqrt(6) * size + 1e-9:
                return False
        return all(r["interaction"] <= r["emission_norm"] <= 2.5 * b for r in data["full"].values())

    def fixed_cuts():
        """first signs with contacts that also depend on the frequency, for every reading listed"""
        for N, x in ((1, .25), (2, .5)):
            host = eng.FullHost(N, 14, 1 / 2000, ((1.0, .9), (1.1, 1.0)), slope=.5 / 2000)
            v = host.advance(host.start(), x)

            def place(state):
                return {"A": 0, "B": host.D}[state[0]] if state[0] in ("A", "B") else state[2]
            flows = [host.drift_of(v, lambda state, k=k: float(place(state) > k)) for k in range(host.D + 1)]

            def level(state, atom):
                """0, 1 or 3 for the levels 1s, 2s and 3p"""
                if state[0] in ("A", "B"):
                    return 3 if state[0] == atom else state[1]
                return state[0 if atom == "A" else 1]
            energy = {0: 0.0, 1: 1.0, 3: 32 / 27}
            rise = [host.drift_of(v, lambda state: float(level(state, "B") == 3)),
                    host.drift_of(v, lambda state: float(level(state, "B") == 1)),
                    host.drift_of(v, lambda state: energy[level(state, "B")])]
            if min(flows + rise) <= 0 or host.drift_of(v, lambda state: energy[level(state, "A")]) >= 0:
                return False
        return True

    def window():
        rows, rate = data["window"]["rows"], data["window"]["rate"]
        return (all(r["B2s"] >= r["bound"] > 0 for r in rows)
                and any(line(r["x"], 4).readings()["B2s"] - r["B2s"] > .2 * rate * r["x"] for r in rows)
                and close(data["window"]["end_ms"], 125 / data["inputs"]["two_photon_per_s"]))

    def far_cuts():
        """the stated error stays below the main term, for K = 5 to 400"""
        def error(n, K):
            return (F(1, 100 * (n - 1)) * (1 + F(n * (n - 1), K * K))
                    + F(1, 5) * (F(1, (n + 1) * (n + 2)) + F(1, K * K)))
        return F(21, 10) ** 4 / 100 < F(1, 5) and all(
            1 - F(K * (K - 1), K * K) == F(1, K) == F(K * (K + 1), K * K) - 1
            and K * max(error(K, K), error(K + 1, K)) < F(1, 10) for K in range(5, 401))

    def bound():
        """the determinant as printed, its stated expansion, and the root it brackets"""
        r01, r10, g = h["r01"], h["r10"], eng.outside
        if not 0 < r01 < r10:
            return False
        for L in (20, 60):
            row = eng.bound_part(L, r01, r10)
            w = 2 + row["above"]
            a = w - g(w) - 2 / w - r10 ** 2 * g(w + L) - r01 ** 2 / (w - L)
            d = w - L - g(w - L) - r10 ** 2 * g(w) - 1 / (w - L) - 2 * r01 ** 2 / (w - 2 * L)
            c = -r01 / (w - L)
            if abs(a * d - c * c) > 1e-9 * L or not close(row["ratio"], -a / c, 1e-6):
                return False
            if any(not (v - g(v) - r10 ** 2 * g(v + L) - r01 ** 2 / (v - L) > 0
                        > v - L - g(v - L) - r10 ** 2 * g(v) - 1 / (v - L)) for v in (2.0001, w, 2.5, 3.0)):
                return False                    # antisymmetric states have no such energy
        above = []
        for inverse in (200, 400, 800):
            root = eng.bound_part(inverse, r01, r10)
            w = 2 + root["above"]
            left = w - eng.outside(w) - 2 / w - (r10 ** 2 - r01 ** 2) / inverse
            if abs(left) * inverse ** 2 > 10 or not 0 < root["weight"] < .5:
                return False
            above.append(root["weight"] * inverse)
        return max(above) < 2 * min(above) and close(
            data["bound"]["average"], data["bound"]["weight"] ** 2 * (1 + data["bound"]["ratio"] ** 2), 1e-12)

    def standing():
        """the state named in the paper repeats, and the run ends in it"""
        p, r = .5, math.sqrt(.5)
        for z in (1.0, -1.0):
            e, a, back = z / 2, -p * z, -r * z / 2
            j = p * a + r * back
            if not (close(-j, e) and close(e - j, z) and close(a + p * z, 0)
                    and close(p * -z, a) and close(-(back + r * z), back)):
                return False
        size = 2 * (F(1, 4) + F(1, 4) + F(1, 8))
        share = F(1, 2) / size
        end = data["trapped"]
        return (size == F(5, 4) and share == F(2, 5) and share ** 2 / 4 == F(1, 25)
                and share ** 2 / 8 == F(1, 50) and close(end["upper"], .04) and close(end["stored"], .02))

    def averaged(L=3, D=5):
        ok = True
        for x in (D + 4 * L, 40.0, 90.0, 200.0):
            J = eng.bessel(2 * x, D + 4 * L + 1)
            total = sum(abs(J[n] - sum(J[n + 4 * j] for j in range(1, L + 1)) / L) for n in (0, D))
            ok = ok and total <= 4 * L * (D + 2 * L) * x ** -1.5
        return ok

    def a_mirror():
        u = eng.chain(40.0, 95, 98, {-4: .5}, .05)
        lost = sum(v * v for v in u[:95 - 3])
        gained = sum(v * v for v in u[95 + 4:])
        return abs(lost - .2) < 1e-3 and abs(gained - .8) < 1e-2

    def share():
        """the exact probability beyond the mirror at finite times"""
        for x, kappa, m in ((.7, .3, 7), (5.0, .7746, 5), (37.0, .95, 6)):
            row, q = line(x, 4, kappa, m), kappa ** 2
            v = [0.0] + [row.tail(k) for k in range(1, m + 2)]
            if not (close(row.right_of(m), q / (1 + q) * (1 - v[1] ** 2)
                          - q * sum(a * a for a in v[2:]), 1e-12)):
                return False
        return True

    def lemma():
        for x in (1.0, 2.5, 6.0, 20.0, 75.0):
            J = eng.bessel(2 * x, int(x) + 2)
            if any(x * (J[n] ** 2 + J[n + 1] ** 2) > 1 + 1e-12 for n in range(0, int(x))):
                return False
        return True

    def recurrence():
        x, J = 7.0, eng.bessel(14.0, 12)
        return all(close(J[n] - J[n + 4], (n + 1) / x * J[n + 1] - (n + 3) / x * J[n + 3])
                   for n in range(8))

    return [
        ("law", r"\lim_{t\to\infty}\pr B{\sh}(t)=\frac{\kappa^2}{1+\kappa^2}=\frac{1-\rho}{2}",
         lambda: all(close(r["limit"], (1 - float(rho)) / 2) and abs(r["late"] - r["limit"]) < 5e-4
                     for rho, r in data["mirror"].items())),
        ("finite-time share", r"Q_m=\frac{q}{1+q}\bigl(1-v_1^2\bigr)-q\sum_{k=2}^{m+1}v_k^2", share),
        ("mirror strength", r"\rho=\frac{1-\kappa^2}{1+\kappa^2}",
         lambda: all(close(eng.mirror_strength((1 - k * k) / (1 + k * k)), k) for k in (0, .3, .8, 1))),
        ("transmission", r"T(k)=\frac{4\kappa^2\sin^2k}{(1-\kappa^2)^2+4\kappa^2\sin^2k}",
         lambda: all(close(reflected_mean(k), (1 - k * k) / (1 + k * k)) for k in (.2, .5, .9))),
        ("A's mirror", r"$\pr B{\sh}\to1/(1+\kappa^2)=(1+\rho)/2$",
         a_mirror),
        ("quarter floor", r"$\pr B{\sh}\ge1/4$ and $E_B\ge\Delta/4$",
         lambda: all(line(x, N).readings()["B2s"] >= .25 for N, x in grid)),
        ("delay", r"For every $x\ge2(N+2)$",
         lambda: all(row["A3p"] + 2 * (row["blue"] + row["B3p"]) <= (N + 2) / x + 1e-12
                     for N, x in grid for row in [line(x, N).readings()])),
        ("eighth floor", r"$\pr B{\sh}(t)\ge1/8$ and $E_B(t)\ge\Delta/8$ at every $Jt\ge2(N+2)$",
         lambda: F(1, 4) - 2 * F(1, 16) == F(1, 8)
         and all(r["floor"] >= .125 for r in data["full"].values())),
        ("decay lemma", r"$x\,(u_n^2+u_{n+1}^2)\le1$", lemma),
        ("four-step recurrence", r"=\frac{n+1}{x}u_{n+1}-\frac{n+3}{x}u_{n+3}.", recurrence),
        ("averaged pulse", r"$\lvert\chi_0\rvert+\lvert\chi_D\rvert\le4L(D+2L)x^{-3/2}$", averaged),
        ("pulse integral", r"$16bL(D+2L)x_1^{-1/2}$", pulse_tail),
        ("early bound", r"\frac{4bJ}{\Delta}+Jt\Bigl[2\delta+\frac{(12b+5b^2)J}{\Delta}\Bigr]",
         early),
        ("contact norm", r"\norm X\le\sqrt6\,bJ\le\tfrac52bJ",
         lambda: 6 <= F(5, 2) ** 2 and emission()),
        ("signs at fixed cuts", r"fix $x\in(0,1/2]$ and a cut $n\ge0$", fixed_cuts),
        ("readings of the full space", r"with $k=0,\dots,79$ and $j=0,\dots,7$",
         lambda: all(r["readings"] == 640 and close(r["last"], 39.5 + 7 / 8 * 2 * math.pi / int(i))
                     for i, r in data["full"].items())),
        ("place of the largest distance", r"The largest distance occurs at $t=\pi/\Delta$",
         lambda: all(close(r["distance_at"], math.pi / int(i)) for i, r in data["full"].items())),
        ("cuts far away", r"\lvert R_n\rvert\le\frac1{100(n-1)}\Bigl(1+\frac{n(n-1)}{K^2}\Bigr)"
                          r"+\frac15\Bigl(\frac1{(n+1)(n+2)}+\frac1{K^2}\Bigr)", far_cuts),
        ("bound part", r"w-g(w)-\frac2w-\bigl(r_{10}^2-r_{01}^2\bigr)\frac J\Delta", bound),
        ("decay window", r"\pr B{\sh}(t)\ge\tfrac14-\Gamma t", window),
        ("standing state", r"$\lvert e_B\rvert^2\to1/25$ and $S_B\to1/50$", standing),
        ("energy balance", r"E_A+E_B+\av{H_F}+\av{H_I}=E",
         lambda: all(close(p["E_A"] + p["E_B"] + p["E_field"] + p["E_int"], 32 / 27, 1e-9)
                     for r in data["full"].values() for p in r["samples"])),
        ("cut arms", r"$\dfrac{x^{M+2}}{(M+2)!}+\dfrac{x^{D+M+2}}{(D+M+2)!}$",
         lambda: close(data["cut_error"] * 1e13, 1e13 * (math.exp(132 * math.log(40) - math.lgamma(133))
                                                         + math.exp(137 * math.log(40) - math.lgamma(138))))),
        ("first upper", r"its $3p$ probability is $s^4P^2$",
         lambda: all(close(r["first_upper"], s ** 4 / 16) for r in circuit.values())),
        ("first stored", r"its $2s$ probability is $R(1-c)^2P^2s^2$",
         lambda: all(close(r["first_stored"], (1 - c) ** 2 * s * s / 64) for r in circuit.values())),
        ("circuit floor", r"\frac{(1-\beta_B^2)\,R\,P^2\,(1-\tau_A)^2}{(1+P^2)^2(1+\tau_A)^2(1+\tau_B)^2}",
         lambda: all(circuit[k]["stored"] >= circuit[k]["floor"] > 0
                     for k in ("open", "quarter", "a_sealed"))
         and circuit["open"]["inside"] < 1e-12         # nothing is left that could move the limit
         and close(circuit["open"]["floor"], (1 / 64) / (1 + 1 / 16) ** 2)),
        ("sealed circuit", r"then $e_B\to0$ and $S_B\to0$",
         lambda: all(circuit[k]["stored"] + circuit[k]["upper"] < 1e-9
                     for k in ("resonant_seal", "detuned_seal"))),
        ("branch", r"\frac{5}{32}\cdot\frac{147456}{9765625}\cdot\frac{512}{9}=\frac{2^{18}}{5^{9}}=0.134217728",
         lambda: F(5, 32) * eng.DIPOLE_2S / eng.DIPOLE_1S == eng.BRANCH == F(2 ** 18, 5 ** 9)
         and float(eng.BRANCH) == .134217728 and abs(h["branch_here"] - .134217728) < 1e-5),
        ("current limits", r"$C_0^2/\alpha^2\to9/512$ and $C_1^2/\alpha^2\to147456/9765625$",
         lambda: close(h["C1s_blue"] ** 2 * data["inputs"]["inverse_alpha"] ** 2, 9 / 512, 1e-4)
         and close(h["C2s_red"] ** 2 * data["inputs"]["inverse_alpha"] ** 2, 147456 / 9765625, 1e-4)),
    ]


# ------------------------------------------------------------------ decimals inside the proof

def enclosure():
    """The decimal bounds in the proof for hydrogen, in exact rational arithmetic."""
    q = F
    blue, red = eng.current_floor()
    g, gp, t, s = q("0.99994"), q("1.99997"), q("1.99996"), q("2.99998")
    small = q(1, 10000)
    lam = q("0.83335")
    m2 = (g + gp + 1) * (g + gp + 2) / lam ** 2
    tests = {
        "0.99994": g ** 2 <= 1 - small, "1.99997": gp ** 2 <= 4 - small,
        "1.99996": t ** 2 <= 2 + 2 * g, "2.99998": s ** 2 <= 5 + 2 * gp,
        "11.9995": (2 + gp) * s * (s - 2) > q("11.9995"),
        "1.99998": s - 1 >= q("1.99998"),
        "0.00012": small * 20 / (10 * q(4, 3) ** 2) <= q("0.00012"),
        "5.99": q("11.9995") * (1 - q("0.00012")) - 6 > q("5.99") and blue > q("5.99"),
        "1.9998": t * (t - 1) >= q("1.9998"),
        "0.49999": q(1, 2) >= q("0.49999"), "0.50002": 1 / (1 + t / 2) <= q("0.50002"),
        "0.83335": 1 / t + 1 / s <= lam, "4.8": q(4) / q(5, 6) == q("4.8"),
        "28.79": m2 >= q("28.79"), "6.0003": 12 * q("0.50002") <= q("6.0003"),
        "0.0003": small * 20 / (10 * q(5, 6) ** 2) <= q("0.0003"),
        "0.0007": small * 42 / (10 * q(5, 6) ** 2) <= q("0.0007"),
        "4.7": (q("1.9998") * q("11.9995") * (1 - q("0.0003")) - (4 + q("6.0003")) * q("4.8")
                + q("0.49999") * q("1.99998") * q("28.79") * (1 - q("0.0007"))) > q("4.7")
        and red > q("4.7"),
        "0.006": q(1, 100) / (1 + g) < q("0.006"),
    }
    for value, ok in tests.items():
        need(ok, f"the proof bound {value} fails")
    return set(tests)


# other decimals in the text: inputs and literature values, each printed once or more
QUOTED = {"137.035999": "inverse coupling", "510998.95": "electron rest energy in eV",
          "1239.841984": "hc in eV nm", "1836.152673": "proton to electron mass ratio",
          "8.229": "two-photon rate per second", "0.12": "lifetime in seconds",
          "2.50": "one-photon rate times 10^6", "2.28": "equation number",
          "0.7": "phase of the delay example", "0.134217728": "branching limit"}


def body(source):
    return source.partition(r"\begin{abstract}")[2].partition(r"\begin{thebibliography}")[0]


def numbers(main, data):
    """compare every computed entry and its place, and return the text without them"""
    need(main, "no body text")
    entries, rest = vals(main)
    need(len(entries) == len({k for k, _ in entries}), "a key is printed twice")
    need(len(entries) == 81, "computed entries are missing")
    value = quantities(data)
    for key, printed in entries:
        compare(key, printed, value(key))
    tables(main)
    return entries, rest


def examine(source, data):
    text = uncomment(source)
    main = body(text)
    entries, rest = numbers(main, data)
    need(plot_blocks(source) == plots(data), "a plotted curve differs from the calculation")
    rest = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", rest, flags=re.S)
    allowed = enclosure() | set(QUOTED)
    stray = [d for d in re.findall(r"(?<![\d.])\d+\.\d+", re.sub(r"\\cite\[[^]]*\]", "", rest))
             if d not in allowed]
    need(not stray, f"decimals without a source: {stray}")
    need(data["inputs"]["two_photon_per_s"] == 8.229 and close(1 / 8.229, .1215, 1e-3), "lifetime")
    need(all(str(data["inputs"][k]) in rest for k in ("inverse_alpha", "electron_eV", "hc_eV_nm", "proton_ratio")),
         "inputs differ from the calculation")
    whole = compact(main)
    listed = formulas(data)
    for name, latex, test in listed:
        need(compact(latex) in whole, f"the paper's statement of '{name}' changed")
        need(test(), f"the statement '{name}' fails numerically")
    marks = {r"\calcd": 8, r"\bound": 3, r"\given": 4}
    for mark, least in marks.items():
        need(len(re.findall(re.escape(mark) + r"(?![a-zA-Z])", main)) >= least, f"too few {mark} marks")
    labels = set(re.findall(r"\\label\{([^}]+)\}", text))
    wanted = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", text))
    need(wanted <= labels, f"missing labels {wanted - labels}")
    cited = {k.strip() for group in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", text)
             for k in group.split(",")}
    items = set(re.findall(r"\\bibitem\{([^}]+)\}", text))
    need(cited == items, f"references differ from citations: {cited ^ items}")
    return {"numbers": len(entries), "formulas": len(listed), "plotted_points":
            sum(b.count("(") for b in plots(data).values()), "proof_bounds": len(enclosure()),
            "references": len(items)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=BASE / "model" / "fixtures.json")
    parser.add_argument("--redraw", action="store_true", help="rewrite the plotted curves in main.tex")
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding="utf-8"))
    paper = BASE / "main.tex"
    source = paper.read_text(encoding="utf-8")
    if args.redraw:
        source = draw(source, data)
        paper.write_text(source, encoding="utf-8")
    print("[Calculated] paper agrees with the calculation:", json.dumps(examine(source, data)))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"The paper and the calculation differ. {exc}") from exc
