"""Compare the manuscript with freshly computed numbers.

Reads main.tex and finds each marked table, each marked sentence and the three
plotted curves. Every number in them must be the model's value rounded to the
printed digits. The angles, speeds, delays and positions they are calculated for
must be printed exactly. The main displayed formulas must appear exactly as typed in
FORMULAS. The program does not understand TeX. A person wrote each formula a
second time as Python, and that version is evaluated against the model or a
direct calculation. Other sentences and equations are not read by this program.
"""
import math
import re
import sys
from collections import Counter
from decimal import ROUND_HALF_EVEN, Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "model"))
import engine as e  # noqa: E402
import results as r  # noqa: E402


class Mismatch(AssertionError):
    pass


def need(ok, message):
    if not ok:
        raise Mismatch(message)


def block(tex, kind, name):
    found = re.findall(r"% " + kind + ":" + name + r"\n(.*?)% end:" + name + r"\n", tex, re.S)
    need(len(found) == 1, f"expected one {kind} block {name}, found {len(found)}")
    return found[0]


def rows(text, columns):
    body = text.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
    out = [[c.strip() for c in line.split("&")] for line in body.replace("\n", " ").split(r"\\") if line.strip()]
    for row in out:
        need(len(row) == columns, f"a row has {len(row)} columns instead of {columns}: {row}")
    return out


def number(cell):
    m = re.fullmatch(r"\$(-?)(\d+(?:\.\d+)?)(?:\^\\circ)?\$", cell)
    need(m is not None, f"not a printed number: {cell!r}")
    return m.group(1) + m.group(2)


def same(printed, value, label):
    d = Decimal(printed)
    rounded = Decimal(repr(value)).quantize(Decimal(1).scaleb(d.as_tuple().exponent), ROUND_HALF_EVEN)
    need(rounded == d, f"{label}: the paper prints {printed}, the model gives {value!r}")
    return 1


def exactly(printed, value, label):
    """For the angle, speed or half-angle a row or column is calculated for. No rounding is allowed."""
    need(Decimal(printed) == Decimal(repr(value)), f"{label}: the paper prints {printed}, the calculation uses {value!r}")
    return 1


EXACT = {
    "$4/3$": 4 / 3, r"$7/6-2\ln2$": 7 / 6 - 2 * math.log(2), r"$1-2\ln2$": 1 - 2 * math.log(2),
    r"$5/6+3\ln(3/4)$": 5 / 6 + 3 * math.log(3 / 4), "$2/3$": 2 / 3,
}


def two_turned(p):
    return r.rays(r.PAIR), r.rays(e.mix(p, r.PAIR))


def bracket(p):
    A, B = two_turned(p)
    return e.contact_entropy(A, B, 4), e.contact_entropy(A, A, 4), e.contact_entropy(B, B, 4)


def delayed(kernel, s):
    """Integral of kernel(v) times the pulse overlap, by Gauss points between the corners of the spline."""
    xs, ws = e.legendre_nodes(16)
    return sum(w / 4 * e.overlap(a + (1 + x) / 4) * kernel(a + (1 + x) / 4, s) for a in (-1, -0.5, 0, 0.5) for x, w in zip(xs, ws))


# relative size of the error allowed in the direct calculations that are not exact to rounding
ROUGH = {"angular kernel": 1e-4, "growth rate": 1e-6, "growth rate, first form": 1e-6, "spectrum": 1e-4, "cone price": 1e-6}


def plateau_area():
    """Area between plateau and exported energy in units of G Gamma, from the pulses themselves."""
    xs, ws = e.legendre_nodes(8)
    return sum(w / 4 * 2 * e.overlap_by_time(a + (1 + x) / 4) for a in (0, 0.5) for x, w in zip(xs, ws))


# name, the formula as typed in main.tex, the same formula in Python, the model or a direct calculation, test points
FORMULAS = (
    ("angular kernel", r"\Lambda(x)=1+\frac x3+2(1-x)\ln\frac{1-x}2,\qquad\Lambda(1)=\tfrac43 .",
     lambda x: 1 + x / 3 + 2 * (1 - x) * math.log((1 - x) / 2), e.kernel_by_rings, ((-1.0,), (-0.4,), (0.3,))),
    ("entropy difference", r"\Gamma(A,B)=2m^2\big[\,2\Sh(A,B)-\Sh(A,A)-\Sh(B,B)\,\big].",
     lambda p: 2 * 4 * (2 * bracket(p)[0] - bracket(p)[1] - bracket(p)[2]), lambda p: e.gamma_pairs(*two_turned(p)),
     ((0.1,), (0.64,), (0.9,))),
    ("two rays", r"\Gamma=4m^2h(p).", lambda p: 4 * 4 * (-p * math.log(p) - (1 - p) * math.log(1 - p)),
     lambda p: e.gamma_pairs(*two_turned(p)), ((0.1,), (0.64,))),
    ("powers", r"\Gamma(A,B)=4\sum_{n=2}^{\infty}\frac{\|M_n(B)-M_n(A)\|^2}{n(n-1)} .",
     lambda p: 4 * sum(e.moment_distance(*two_turned(p), n) / (n * (n - 1)) for n in range(2, 801))
     + 4 * e.direction_energy_square(*two_turned(p)) / 800, lambda p: e.gamma_pairs(*two_turned(p)), ((0.5,), (0.64,))),
    ("plateau", r"W_\infty=\frac83G\Gamma/T", lambda s: 8 / 3, e.work, ((1.0,), (3.0,))),
    ("delay constant", r"N(s)=\frac{2G\Gamma}{\pi\hbar}\left[\ln\frac sT+\frac{25}{12}-\frac{\ln2}3+O\!\left(\frac{T^2}{s^2}\right)\right].",
     lambda s: 2 / math.pi * (math.log(s) + 25 / 12 - math.log(2) / 3), e.distance, ((1e6,), (1e8,))),
    ("growth rate", r"N'(s)=\frac{2G}{\pi\hbar}\int\frac{C(v)}{s-v}\,\dd v=\frac{2G}{\pi\hbar}\left[\frac\Gamma s+\int C(v)\,\frac{v^2}{s(s^2-v^2)}\,\dd v\right].",
     lambda s: 2 / math.pi * (1 / s + delayed(lambda v, s: v * v / (s * (s * s - v * v)), s)),
     lambda s: (e.distance(s + 1e-3) - e.distance(s - 1e-3)) / 2e-3, ((2.0,), (5.0,))),
    ("growth rate, first form", r"N'(s)=\frac{2G}{\pi\hbar}\int\frac{C(v)}{s-v}\,\dd v",
     lambda s: 2 / math.pi * delayed(lambda v, s: 1 / (s - v), s), lambda s: (e.distance(s + 1e-3) - e.distance(s - 1e-3)) / 2e-3,
     ((2.0,), (5.0,))),
    ("spectrum", r"\dd\nu(\omega)=\frac{G}{\pi\hbar}\,\frac{\|\hat f(\omega)\|^2}{\omega}\,\dd\omega",
     lambda s: e._by_frequency(lambda w: 2 * (1 - math.cos(w * s)) * w * (1 / math.pi) * e.pulse_spectrum(w) / w, s, 60, 1), e.work,
     ((0.5,), (1.5,))),
    ("even launch", r"\int(\vp\cdot\vv-z)_+\,\dd\mu(\vv)=\frac M4(1-z)^2 .", lambda z: (1 - z) ** 2 / 4,
     lambda z: sum(w * (1 - z) / 4 * ((1 - z) / 2 * (1 + x)) for x, w in zip(*e.legendre_nodes(8))), ((-0.5,), (0.7,))),
    ("tension signal", r"Y(u)=M-\frac{4M}{D(1-z^2)}\min\!\Big(u,\,D-u,\,\tfrac{D(1-z)}2\Big)",
     lambda u, z: 1 - 4 / (1 - z * z) * min(u, 1 - u, (1 - z) / 2), e.turning_signal_from_source, ((0.1, 0.3), (0.5, 0.6), (0.9, 0.2))),
    ("cone price", r"\frac{M^2}D\left[(1+c)^2\ln\frac{1+c}{1-c}-2c\right]",
     lambda a: (1 + math.cos(a)) ** 2 * math.log((1 + math.cos(a)) / (1 - math.cos(a))) - 2 * math.cos(a),
     lambda a: e.turning_price_multipoles(math.degrees(a)), ((0.1,), (0.7,), (1.4,))),
    ("gain", r"G=\frac{\displaystyle\int_0^\infty[W_\infty-W(s)]\,\dd s}{2m^2\,[2\Sh(A,B)-\Sh(A,A)-\Sh(B,B)]} .",
     lambda p: plateau_area() * e.gamma_pairs(*two_turned(p)) / (2 * 4 * (2 * bracket(p)[0] - bracket(p)[1] - bracket(p)[2])),
     lambda p: 1.0, ((0.3,),)),
)


def check(tex):
    """Returns how many things of each kind were compared. Raises Mismatch at the first disagreement."""
    done = 0
    count = Counter()
    data = r.results()["[Calculated]"]

    got = rows(block(tex, "table", "kernel"), 4)
    need(len(got) == len(data["kernel"]), "kernel rows")
    for row, m in zip(got, data["kernel"]):
        done += exactly(number(row[0]), m["c"], "kernel angle")
        need(row[1] in EXACT and abs(EXACT[row[1]] - m["closed"]) < 1e-14, f"exact kernel entry {row[1]}")
        done += 1 + same(number(row[2]), m["closed"], "kernel") + same(number(row[3]), m["rings"], "kernel by rings")

    got = rows(block(tex, "table", "examples"), 4)
    need(len(got) == len(data["examples"]), "example rows")
    marks = ("$p=1/2$", "$p=16/25$", "$p=1$", "parallel halves", "Three rays")
    for row, m, mark in zip(got, data["examples"], marks):
        need(mark in row[0], f"example label {row[0]}")
        for cell, key in zip(row[1:], ("entropy", "sky", "powers")):
            done += same(number(cell), m[key], f"{m['name']} {key}")

    got = rows(block(tex, "table", "observers"), 3)
    need(len(got) == len(data["observers"]), "observer rows")
    for row, m in zip(got, data["observers"]):
        done += exactly(number(row[0]), m["speed"], "speed") + same(number(row[1]), m["balanced"], "balanced")
        done += same(number(row[2]), m["missing"], "missing")

    got = rows(block(tex, "table", "delay"), 4)
    need(len(got) == len(data["delays"]), "delay rows")
    for row, m in zip(got, data["delays"]):
        p = re.fullmatch(r"\$10\^(\d)\$", row[0])
        exactly("1e" + p.group(1) if p else number(row[0]), m["delay"], "delay")
        for cell, key in zip(row[1:], ("work", "distance", "logarithm")):
            done += same(number(cell), m[key], f"delay {m['delay']} {key}")

    text = block(tex, "table", "cone")
    angles = [c.strip() for c in text.split(r"\toprule")[1].split(r"\\")[0].split("&")][1:]
    need(len(angles) == len(data["cones"]) + 1 and angles[0] == r"$0^\circ$", "cone columns")
    got = rows(text, len(data["cones"]) + 2)
    need([row[0] for row in got] == ["Closed form", "Multipoles"], "cone rows")
    need(got[0][1] == got[1][1] == r"$\infty$" and math.isinf(e.turning_price(0)), "single axis price")
    for i, m in enumerate(data["cones"]):
        done += exactly(number(angles[i + 1]), m["half_angle"], "half-angle")
        done += same(number(got[0][i + 2]), m["price"], "price") + same(number(got[1][i + 2]), m["multipoles"], "multipoles")

    count["table entries"], done = done, 0
    values = re.findall(r"\$([\d.]+)\$", block(tex, "inline", "shapes"))
    need(len(values) == 3, "three comparison factors")
    for v, name in zip(values, ("t^2", "sqrt t", "t log^2 t")):
        done += same(v, next(x["ratio"] for x in data["shapes"] if x["shape"] == name), name)
    need(abs(next(x["ratio"] for x in data["shapes"] if x["shape"] == "t log t") - 1) < 1e-12, "invariant shape")

    lab = r.laboratory()
    m = re.search(r"\$2\\times10\^6\$ J .*\$10\^\{-9\}\$ s\..*\$([\d.]+)\\times10\^\{-31\}\$ J", block(tex, "inline", "lab"), re.S)
    need(m is not None and lab["energy_joule"] == 2e6 and lab["duration_second"] == 1e-9, "laboratory sentence")
    done += same(m.group(1), lab["least_export_joule"] * 1e31, "least energy")
    m = re.search(r"\$([\d.]+)\\times10\^9\$ J .*\$([\d.]+)\$", block(tex, "inline", "planck"), re.S)
    need(m is not None, "Planck sentence")
    done += same(m.group(1), lab["planck_energy_joule"] / 1e9, "Planck energy")
    done += same(m.group(2), lab["quanta_per_efold_at_planck_energy"], "slope factor")

    count["numbers in sentences"], done = done, 0
    for name, typed, transcription, model, points in FORMULAS:
        need(tex.count(typed) == 1, f"displayed formula: {name}")
        count["formula strings"] += 1
        for x in points:
            need(math.isclose(transcription(*x), model(*x), rel_tol=ROUGH.get(name, 1e-9), abs_tol=1e-12), f"formula {name} at {x}")
            count["formula evaluations"] += 1

    for name, f in (("work", lambda x: e.work(10 ** x)), ("distance", lambda x: e.distance(10 ** x)), ("price", e.turning_price)):
        line = re.findall(r"% plot:" + name + r"\n(.*?)% end:" + name + r"\n", tex, re.S)
        need(len(line) == 1, f"curve {name}")
        pts = re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", line[0])
        need([Decimal(x) for x, _ in pts] == [Decimal(repr(round(x, 2))) for x in XS[name]], f"curve {name}: the horizontal positions")
        for x, y in pts:
            count["plotted points"] += same(y, f(float(x)), f"curve {name} at {x}")
    return count


LOG_DELAYS = [round(-1.25 + 0.05 * i, 2) for i in range(56)] + [1.75 + 0.25 * i for i in range(18)]
XS = {"work": LOG_DELAYS, "distance": LOG_DELAYS,
      "price": [0.7, 0.85, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20, 23, 26, 30, 34, 38, 42, 46, 50, 55,
                60, 65, 70, 75, 80, 85, 90]}


def curves():
    """The three plotted curves as they stand in main.tex."""
    out = []
    for name, f, style, form in (("work", lambda x: e.work(10 ** x), "sea", "({:.2f},{:.3f})"),
                                 ("distance", lambda x: e.distance(10 ** x), "wine", "({:.2f},{:.3f})"),
                                 ("price", e.turning_price, "wine", "({:g},{:.2f})")):
        pts = " ".join(form.format(x, f(x)) for x in XS[name])
        out.append(f"% plot:{name}\n \\draw[{style},line width=1.3pt] plot[smooth] coordinates {{{pts}}};\n% end:{name}\n")
    return "".join(out)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    if sys.argv[1:] == ["--curves"]:
        print(curves(), end="")
    else:
        n = check((here / "main.tex").read_text(encoding="utf-8"))
        print(f"[Calculated] The manuscript agrees with the model in {n['table entries']} table entries, {n['numbers in sentences']} numbers "
              f"in sentences and {n['plotted points']} plotted points. {n['formula strings']} formula strings stand as typed, and their Python "
              f"versions agree with a separate calculation at {n['formula evaluations']} points.")
