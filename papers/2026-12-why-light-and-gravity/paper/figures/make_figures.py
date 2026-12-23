"""Draws the five vector PDF figures of "Why Light and Gravity Are the Only Long-Range Forces".

    python3 make_figures.py [fixtures.json]

Every curve and marked point is verified against fixtures.json before drawing.
Pictures are written as TikZ and compiled with LuaLaTeX (using local Libertinus fonts if present,
or Latin Modern fallback otherwise).
Every visual distinction uses line style, shape, or direct text in addition to color.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PLACES = [
    os.path.join(HERE, "..", "..", "companion_code", "published", "fixtures.json"),
    os.path.join(HERE, "..", "..", "model", "fixtures.json"),
]
NUMBERS = sys.argv[1] if len(sys.argv) > 1 else next((p for p in PLACES if os.path.isfile(p)), PLACES[0])
FONTS = os.path.join(HERE, "..", "fonts")
FACES = ("LibertinusSerif-Regular.otf", "LibertinusSerif-Italic.otf", "LibertinusSerif-Bold.otf", "LibertinusMath-Regular.otf")
WIDTH = 158.0  # mm, exact text width of A4 with 26 mm margins

with open(NUMBERS, encoding="utf-8") as f:
    DATA = json.load(f)

compared = 0


def leaf(path):
    x = DATA
    for part in path.split("."):
        x = x[part]
    return x


def val(path):
    v = leaf(path)["value"]
    if isinstance(v, list):
        return complex(*v) if v[1] else v[0]
    return v


def rows(path):
    t = leaf(path)
    for r in t["rows"]:
        yield {c: complex(*x) if isinstance(x, list) else x for c, x in zip(t["columns"], r)}


def same(a, b, what, tol=1e-9):
    global compared
    compared += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        sys.exit(f"{what}: formula gives {a}, fixtures gives {b}")


def num(v):
    t = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def pts(points):
    return " -- ".join(f"({num(x)},{num(y)})" for x, y in points)


def span(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


class Figure:
    def __init__(self, name, height):
        self.name, self.height, self.items = name, height, []

    def raw(self, text):
        self.items.append(text)

    def line(self, points, style):
        self.raw(f"\\draw[{style}] {pts(points)};")

    def rect(self, x0, y0, x1, y1, style):
        self.raw(f"\\draw[{style}] ({num(x0)},{num(y0)}) rectangle ({num(x1)},{num(y1)});")

    def fillrect(self, x0, y0, x1, y1, style):
        self.raw(f"\\fill[{style}] ({num(x0)},{num(y0)}) rectangle ({num(x1)},{num(y1)});")

    def text(self, x, y, words, anchor="center", style=""):
        self.raw(f"\\node[anchor={anchor}{',' + style if style else ''}] at ({num(x)},{num(y)}) {{{words}}};")

    def dot(self, x, y, style="dot"):
        self.raw(f"\\path ({num(x)},{num(y)}) node[{style}] {{}};")

    def clipped(self, box, items):
        self.raw("\\begin{scope}\\clip (%s,%s) rectangle (%s,%s);" % tuple(num(v) for v in box))
        self.items += items
        self.raw("\\end{scope}")


class Panel:
    def __init__(self, fig, left, bottom, width, height, xs, ys, xlog=False, ylog=False):
        self.fig, self.l, self.b, self.w, self.h = fig, left, bottom, width, height
        self.xs, self.ys, self.xlog, self.ylog = xs, ys, xlog, ylog

    def at(self, x, y):
        (x0, x1), (y0, y1) = self.xs, self.ys
        u = math.log(x / x0) / math.log(x1 / x0) if self.xlog else (x - x0) / (x1 - x0)
        v = math.log(y / y0) / math.log(y1 / y0) if self.ylog else (y - y0) / (y1 - y0)
        return self.l + u * self.w, self.b + v * self.h

    def map(self, points):
        return [self.at(x, y) for x, y in points]

    def frame(self, xticks, yticks, xname, yname, grid=True):
        f = self.fig
        l, b, r, t = self.l, self.b, self.l + self.w, self.b + self.h
        if grid:
            for y, _ in yticks:
                _, v = self.at(self.xs[0], y)
                f.line([(l, v), (r, v)], "grid")
        f.line([(l, b), (r, b)], "axis")
        f.line([(l, b), (l, t)], "axis")
        for x, name in xticks:
            u, _ = self.at(x, self.ys[0])
            f.line([(u, b), (u, b - 1.1)], "axis")
            f.text(u, b - 1.4, name, "north", "tick")
        for y, name in yticks:
            _, v = self.at(self.xs[0], y)
            f.line([(l, v), (l - 1.1, v)], "axis")
            f.text(l - 1.4, v, name, "east", "tick")
        f.text((l + r) / 2, b - 5.8, xname, "north", "name")
        if yname:
            f.text(l - 0.5, t + 1.8, yname, "south west", "name,inner sep=0pt")

    def draw(self, points, style, clip=True):
        text = f"\\draw[{style}] {pts(self.map(points))};"
        if clip:
            self.fig.clipped((self.l, self.b, self.l + self.w, self.b + self.h), [text])
        else:
            self.fig.raw(text)


# ==================================================================================================== 1: Ladder of counts + acts census
def fig1_ladder():
    f = Figure("fig1_ladder", 78.0)
    # Left panel: free strengths at four deflected ends across counts 0..8, with two-turn phase rosettes above
    p = Panel(f, 10.5, 13.0, 82.0, 42.0, (-0.7, 8.7), (0.0, 4.7))
    p.frame([(n, f"${n}$") for n in range(9)], [(k, f"${k}$") for k in range(5)],
            r"count $n$ (twice helicity)", r"free strengths at four deflected ends", grid=True)

    # Verify ladder values against fixtures.json
    for n in range(9):
        c_obj = leaf(f"counts.{n}")
        same(n, c_obj["count"]["value"], f"count {n}")
        fs = c_obj["free_strengths"]
        x, y0 = p.at(n, 0.0)
        bw = 3.1
        if "text" in fs:
            # Odd count: cannot leave helicity unchanged
            same(n % 2, 1, f"odd count {n}")
            if n == 1:
                f.text(x, y0 + 2.5, r"\textsc{matter}", "west", "tick,rotate=90,text=black!70")
            elif n == 3:
                f.text(x, y0 + 2.5, r"\textsc{open (odd)}", "west", "tick,rotate=90,text=black!65")
            else:
                f.text(x, y0 + 2.2, r"odd", "south", "tick,text=black!50")
        else:
            v = fs["value"]
            _, y1 = p.at(n, v)
            if n == 0:
                same(v, 4, "count 0 free strengths")
                f.rect(x - bw, y0, x + bw, y1, "openbar")
                f.text(x, y1 + 1.1, r"open", "south", "tick,text=black!65")
            elif n == 2:
                same(v, 3, "count 2 free strengths")
                f.fillrect(x - bw, y0, x + bw, y1, "fill=plus!85,draw=plus,line width=.7pt")
                f.text(x, y1 + 1.1, r"light", "south", "tick,text=plus!90!black")
            elif n == 4:
                same(v, 1, "count 4 free strengths")
                f.fillrect(x - bw, y0, x + bw, y1, "fill=total!90,draw=total!90!black,line width=.7pt")
                f.text(x, y1 + 1.1, r"gravity", "south", "tick,text=total!80!black")
            else:
                same(v, 0, f"count {n} free strengths")
                f.line([(x - bw, y0 + 0.5), (x + bw, y0 + 0.5)], "broken,line width=1.6pt")
                f.text(x, y0 + 1.5, r"$0$", "south", "tick,text=broken")

        # Small phase rosette r = 1 + 0.28 cos(n phi / 2) along top strip (y = 67.5 mm)
        rx, ry, R = x, 67.5, 2.9
        style = "plus,line width=.8pt" if n == 2 else (
            "total!85!black,line width=.9pt" if n == 4 else (
                "black!55,dash pattern=on 1.6pt off 1.2pt,line width=.6pt" if n in (0, 3) else (
                    "broken!85,line width=.6pt" if n in (6, 8) else "black!50,line width=.55pt"
                )
            )
        )
        # First turn (0..2pi) solid or styled; for odd counts, second turn (2pi..4pi) lighter to show 4pi periodicity
        if n % 2 == 0:
            curve = [(rx + R * (1 + 0.28 * math.cos(n * t / 2)) * math.cos(t),
                      ry + R * (1 + 0.28 * math.cos(n * t / 2)) * math.sin(t)) for t in span(0, 2 * math.pi, 72)]
            f.line(curve, style)
        else:
            c1 = [(rx + R * (1 + 0.28 * math.cos(n * t / 2)) * math.cos(t),
                   ry + R * (1 + 0.28 * math.cos(n * t / 2)) * math.sin(t)) for t in span(0, 2 * math.pi, 72)]
            c2 = [(rx + R * (1 + 0.28 * math.cos(n * t / 2)) * math.cos(t),
                   ry + R * (1 + 0.28 * math.cos(n * t / 2)) * math.sin(t)) for t in span(2 * math.pi, 4 * math.pi, 72)]
            f.line(c2, "black!25,line width=.45pt")
            f.line(c1, style)
    f.text(10.0, 74.2, r"two-turn phase profile $r(\phi)=1+a\cos(n\phi/2)$", "west", "tick,text=black!70")

    # Right panel: census of all 224 three-end acts up to count 8
    total_acts = val("counts.acts.all")
    cats = [
        ("pair bound", val("counts.acts.by_rule.frame"), "black!32", "draw=black!60,fill=black!16"),
        ("reads nothing", val("counts.acts.read_nothing"), "black!55", "draw=black!55,fill=black!8"),
        ("room bound", val("counts.acts.by_rule.room"), "broken", "draw=broken,fill=broken!20"),
        ("passing channel", val("counts.acts.by_rule.passes"), "broken", "draw=broken,fill=broken!35"),
        ("chain descent", val("counts.acts.by_rule.chain"), "broken", "draw=broken,fill=broken!50"),
        ("survive (2, 3, 4)", val("counts.acts.left"), "lamp", "draw=lamp,fill=lamp!85"),
    ]
    same(sum(c[1] for c in cats), total_acts, "acts census total")
    same(val("counts.acts.left_count_2") + val("counts.acts.left_count_3") + val("counts.acts.left_count_4"),
         val("counts.acts.left"), "surviving acts breakdown")

    lx, rx_end, by, ty = 123.5, 155.5, 13.0, 57.0
    f.text(105.0, ty + 1.8, r"census of $224$ acts ($|c_i|\le 8$)", "south west", "name,inner sep=0pt")
    f.line([(lx, by), (rx_end, by)], "axis")
    f.line([(lx, by), (lx, ty)], "axis")
    for xv in (0, 40, 80):
        ux = lx + (xv / 90.0) * (rx_end - lx)
        f.line([(ux, by), (ux, by - 1.1)], "axis")
        f.text(ux, by - 1.4, f"${xv}$", "north", "tick")
    f.text((lx + rx_end) / 2, by - 5.8, r"number of acts", "north", "name")

    n_cats = len(cats)
    step = (ty - by) / n_cats
    for idx, (label, cnt, _, bstyle) in enumerate(cats):
        yc = ty - (idx + 0.5) * step
        bh = 2.3
        ux = lx + (cnt / 90.0) * (rx_end - lx)
        f.fillrect(lx, yc - bh, ux, yc + bh, bstyle + ",line width=.6pt")
        f.text(lx - 1.5, yc, label, "east", "tick")
        f.text(ux + 1.0, yc, f"${int(cnt)}$", "west", "tick")
    return f


# ==================================================================================================== 2: Deflection miss + 1% tip
def fig2_deflection():
    f = Figure("fig2_deflection", 66.0)
    # Left panel: deflection miss for counts 2, 4, 6, 8
    curve = list(rows("deflection.curve"))
    for r in curve:
        th = math.radians(r["theta_deg"])
        same(r["count 2"], 0.0, "deflection count 2")
        same(r["count 4"], 0.0, "deflection count 4")
        same(r["count 6"], abs(math.sin(th)) if r["theta_deg"] % 180 else 0.0, "deflection count 6")
        same(r["count 8"], math.sqrt(1.5) * abs(math.sin(th)) if r["theta_deg"] % 180 else 0.0, "deflection count 8")

    p = Panel(f, 11.5, 12.0, 62.0, 45.0, (0, 180), (-0.06, 1.38))
    p.frame([(a, f"${a}^\\circ$") for a in (0, 45, 90, 135, 180)],
            [(0, "$0$"), (0.5, r"$\frac{1}{2}$"), (1.0, "$1$"), (1.25, r"$\frac{5}{4}$")],
            r"deflection angle $\theta$", r"fractional conservation miss")
    p.draw([(r["theta_deg"], r["count 8"]) for r in curve], "broken,dashes,line width=1.25pt")
    p.draw([(r["theta_deg"], r["count 6"]) for r in curve], "minus,line width=1.25pt")
    p.draw([(0, 0), (180, 0)], "total,line width=1.7pt")
    p.draw([(0, 0), (180, 0)], "plus,dash pattern=on 3pt off 3pt,line width=1.1pt")
    for deg in (30, 45, 60, 90, 120):
        c6 = val(f"deflection.angles.{deg}.count_6")
        c8 = val(f"deflection.angles.{deg}.count_8")
        same(c6, math.sin(math.radians(deg)), f"angle {deg} count 6", 1e-12)
        same(c8, math.sqrt(1.5) * math.sin(math.radians(deg)), f"angle {deg} count 8", 1e-12)
        f.dot(*p.at(deg, c6), "ring")
        f.dot(*p.at(deg, c8), "ring")
    f.text(*p.at(90, 1.24), r"$n=8$: $\sqrt{3/2}\sin\theta$", "south", "tick,halo,text=broken,yshift=0.7mm")
    f.text(*p.at(90, 0.96), r"$n=6$: $\sin\theta$", "north", "tick,halo,text=minus,yshift=-0.8mm")
    f.text(*p.at(90, 0.06), r"$n=2,4$: $0$", "south", "tick,halo,text=black!85")

    # Right panel: count 4 tipped strength miss
    tcurve = list(rows("equal_strength.tipped.curve"))
    for r in tcurve:
        th = math.radians(r["theta_deg"])
        same(r["delta 0.01"], 2 * 0.01 * math.sin(th / 2), "tip 0.01")
        same(r["delta 0.05"], 2 * 0.05 * math.sin(th / 2), "tip 0.05")
        same(r["delta -0.2"], 2 * 0.2 * math.sin(th / 2), "tip -0.2")

    q = Panel(f, 92.5, 12.0, 62.0, 45.0, (0, 180), (0.0, 0.44))
    q.frame([(a, f"${a}^\\circ$") for a in (0, 45, 90, 135, 180)],
            [(0, "$0$"), (0.1, "$0.1$"), (0.2, "$0.2$"), (0.3, "$0.3$"), (0.4, "$0.4$")],
            r"deflection angle $\theta$", r"count-$4$ miss, $2|\delta|\sin(\theta/2)$")
    q.draw([(r["theta_deg"], r["delta -0.2"]) for r in tcurve], "broken,line width=1.25pt")
    q.draw([(r["theta_deg"], r["delta 0.05"]) for r in tcurve], "total,dashes,line width=1.25pt")
    q.draw([(r["theta_deg"], r["delta 0.01"]) for r in tcurve], "plus,dash pattern=on 1.6pt off 1.6pt,line width=1.25pt")
    for deg in (60, 90, 180):
        v = val(f"equal_strength.tipped.deg_{deg}")
        same(v, 2 * 0.01 * math.sin(math.radians(deg) / 2), f"tipped {deg}")
        f.dot(*q.at(deg, v), "small dot")
    f.text(*q.at(122, 0.365), r"$\delta=-0.20$", "south east", "tick,halo,text=broken")
    f.text(*q.at(138, 0.115), r"$\delta=+0.05$", "south", "tick,halo,text=total!80!black")
    f.text(*q.at(142, 0.030), r"$\delta=+0.01$", "south", "tick,halo,text=plus!90!black")
    return f


# ==================================================================================================== 3: Self-interaction weights & channel structure
def fig3_self_weights():
    f = Figure("fig3_self_weights", 66.0)
    # Left panel: four-quantum tree amplitudes at E = 1
    p = Panel(f, 12.0, 12.0, 68.0, 45.0, (0, 180), (0.45, 260.0), ylog=True)
    p.frame([(a, f"${a}^\\circ$") for a in (0, 45, 90, 135, 180)],
            [(1, "$1$"), (10, "$10$"), (100, "$100$")],
            r"scattering angle $\theta$", r"four-quantum size $|W|$ ($E=1$)")
    grid = span(8, 172, 164)
    g4 = lambda deg: 16.0 / (math.sin(math.radians(deg)) ** 2)
    g2a = lambda deg: 2.0 / (1.0 - math.cos(math.radians(deg)))
    g2b = lambda deg: 2.0 / (1.0 + math.cos(math.radians(deg)))

    p.draw([(a, g4(a)) for a in grid], "total,line width=1.4pt")
    p.draw([(a, g2a(a)) for a in grid], "plus,line width=1.2pt")
    p.draw([(a, g2b(a)) for a in grid], "minus,dashes,line width=1.15pt")

    # Verify marked points against fixtures.json
    th_345 = math.degrees(math.acos(3 / 5))
    same(g4(th_345), val("self_action.weights.at_3_4_5.count_4"), "w4 3-4-5")
    same(g2a(th_345), val("self_action.weights.at_3_4_5.count_2_one_order"), "w2a 3-4-5")
    same(g2b(th_345), val("self_action.weights.at_3_4_5.count_2_other_order"), "w2b 3-4-5")
    for deg, key in ((th_345, "at_3_4_5"), (60.0, "deg_60"), (90.0, "deg_90")):
        f.dot(*p.at(deg, val(f"self_action.weights.{key}.count_4")), "ring")
        f.dot(*p.at(deg, val(f"self_action.weights.{key}.count_2_one_order")), "ring")
    f.dot(*p.at(th_345, val("self_action.weights.at_3_4_5.count_2_other_order")), "ring")
    same(g4(60), val("self_action.weights.deg_60.count_4"), "w4 60")
    same(g2a(60), val("self_action.weights.deg_60.count_2_one_order"), "w2a 60")
    same(g4(90), val("self_action.weights.deg_90.count_4"), "w4 90")
    same(g2a(90), val("self_action.weights.deg_90.count_2_one_order"), "w2a 90")

    f.text(*p.at(90, 52.0), r"gravity ($n=4$): $16/\sin^2\theta$", "south", "tick,halo,text=total!80!black")
    f.text(*p.at(28, 3.0), r"$\dfrac{2}{1-\cos\theta}$", "west", "tick,halo,text=plus!90!black")
    f.text(*p.at(152, 3.0), r"$\dfrac{2}{1+\cos\theta}$", "east", "tick,halo,text=minus")
    f.text(*p.at(90, 0.56), r"abelian light ($n=2$): $0$ at lowest order", "south", "tick,halo,text=black!65")

    # Right panel: structured comparison box of the three self-action regimes
    bx, by, bw, bh = 90.0, 12.0, 66.0, 45.0
    f.text(bx, by + bh + 1.8, r"four-end channel balance ($S$, $T$, $U$)", "south west", "name,inner sep=0pt")
    rows_spec = [
        ("Abelian light ($n=2$, $1$ kind)", r"$S = T - U = 0$", r"two orders match; $g_{\text{self}}=0$", "plus", 0),
        (r"Gauge ($n=2$, $\ge 3$ kinds)", r"$S = T - U \ne 0$", r"$20$ ternary: all $\mathrm{U}(3)$-eq.\ $\mathfrak{so}(3)$ ($2$ real $\mathfrak{so}_3$, $18\,\mathfrak{sl}_2$)", "minus", 1),
        ("Gravity ($n=4$, $1$ kind)", r"$S = T = U$", r"universal: $g_{\text{self}}/g_{\text{matter}}=1$", "total", 2),
    ]
    same(val("self_action.tables_of_three_kinds.tried"), 19682, "tables tried")
    same(val("self_action.tables_of_three_kinds.pass"), 20, "tables pass")
    same(val("self_action.tables_of_three_kinds.compact_so3"), 2, "tables compact_so3")
    same(val("self_action.tables_of_three_kinds.split_sl2r"), 18, "tables split_sl2r")
    same(val("self_action.tables_of_three_kinds.degenerate_solvable"), 0, "tables degenerate_solvable")
    same(val("self_action.tables_of_three_kinds.unitary_so3"), 20, "tables unitary_so3")
    same(val("self_action.gravity_on_itself_over_on_everything"), 1, "gravity self ratio")
    same(val("self_action.light_on_light"), 0, "light on light")

    row_h = bh / 3.0
    for title, eq, note, col, idx in rows_spec:
        ytop = by + bh - idx * row_h - 1.2
        ybot = ytop - row_h + 2.4
        f.fillrect(bx, ybot, bx + bw, ytop, f"fill={col}!8,draw={col}!80!black,line width=.7pt,rounded corners=1.2mm")
        f.fillrect(bx, ybot, bx + 2.0, ytop, f"fill={col}!85,draw=none")
        f.text(bx + 4.0, ytop - 2.6, r"\textbf{" + title + "}", "north west", "tick")
        f.text(bx + bw - 2.2, ytop - 2.6, eq, "north east", f"tick,text={col}!75!black")
        f.text(bx + 4.0, ybot + 2.2, note, "south west", "tick,text=black!75")
    return f


# ==================================================================================================== 4: Shift obstruction + 2x2 switch phase diagram
def fig4_shift_and_worlds():
    f = Figure("fig4_shift_and_worlds", 66.0)
    # Left panel: log-log shift growth vs decay
    p = Panel(f, 13.0, 12.0, 68.0, 45.0, (0.8, 1400.0), (5e-4, 2400.0), xlog=True, ylog=True)
    p.frame([(1, "$1$"), (10, "$10$"), (100, "$10^2$"), (1000, "$10^3$")],
            [(1e-3, "$10^{-3}$"), (1e-1, "$10^{-1}$"), (10, "$10$"), (1e3, "$10^3$")],
            r"shifted parameter $1+z$", r"amplitude magnitude $|F(z)|$ ($c=1$)")
    zs = [math.exp(t) - 1.0 for t in span(math.log(1.0), math.log(1100.0), 140)]
    fl = lambda z: 1.0 / (1.0 + z)
    fg = lambda z: ((2.0 + z) ** 2) / (1.0 + z)
    p.draw([(1.0 + z, fl(z)) for z in zs], "plus,dashes,line width=1.3pt")
    p.draw([(1.0 + z, fg(z)) for z in zs], "total,line width=1.4pt")
    for z in (0, 9, 99, 999):
        vl = abs(val(f"shift_clause.sample.light.z_{z}"))
        vg = abs(val(f"shift_clause.sample.gravity.z_{z}"))
        same(vl, fl(z), f"shift light z={z}")
        same(vg, fg(z), f"shift gravity z={z}")
        f.dot(*p.at(1.0 + z, vl), "ring")
        f.dot(*p.at(1.0 + z, vg), "dot")
    f.text(*p.at(1.25, 360.0), r"gravity ($n=4$): $(2+z)^2/(1+z)\sim z^{+1}$", "west", "tick,halo,text=total!80!black")
    f.text(*p.at(1.25, 0.0022), r"light ($n=2$): $1/(1+z)\sim z^{-1}$", "west", "tick,halo,text=plus!90!black")

    # Right panel: 2x2 phase diagram of Shift Clause vs PAIR
    sw = list(rows("shift_clause.switches"))
    # Verify switch table
    expected_sw = {(0, 0): (1, 1), (0, 1): (0, 1), (1, 0): (1, 0), (1, 1): (0, 0)}
    for r in sw:
        key = (int(r["shift rule demanded of count 4"]), int(r["charge and mirror still read"]))
        got = (int(r["light alone"]), int(r["light and gravity"]))
        same(got[0], expected_sw[key][0], f"switch light {key}")
        same(got[1], expected_sw[key][1], f"switch grav {key}")

    bx, by, cw, ch = 96.0, 12.0, 29.0, 21.0
    f.text(bx, by + 2 * ch + 4.8, r"axioms ($|c|\le 2$): \textsc{pair} vs.\ shift", "south west", "name,inner sep=0pt")
    # Column headers: PAIR off / on
    f.text(bx + 0.5 * cw, by + 2 * ch + 1.2, r"\textsc{pair} off", "south", "tick")
    f.text(bx + 1.5 * cw, by + 2 * ch + 1.2, r"\textsc{pair} on", "south", "tick")
    # Row headers: Shift off (top) / on (bottom)
    f.text(bx - 1.5, by + 1.5 * ch, r"\shortstack[r]{shift\\off}", "east", "tick")
    f.text(bx - 1.5, by + 0.5 * ch, r"\shortstack[r]{shift\\on}", "east", "tick")

    cells = [
        (0, 1, "lamp!12", "lamp", r"\textbf{both allowed}", r"$\kappa\in\mathbb{C}$ free (incl.\ $0$)"),
        (1, 1, "total!16", "total!85!black", r"\textbf{gravity forced}", r"$\kappa\ne 0$ required"),
        (0, 0, "plus!12", "plus", r"\textbf{light only}", r"$\kappa=0$ forced"),
        (1, 0, "broken!14", "broken", r"\textbf{contradiction}", r"no world survives"),
    ]
    for cx, cy, fillc, drawc, head, sub in cells:
        x0, y0 = bx + cx * cw, by + cy * ch
        f.fillrect(x0 + 0.8, y0 + 0.8, x0 + cw - 0.8, y0 + ch - 0.8,
                   f"fill={fillc},draw={drawc},line width=.8pt,rounded corners=1.2mm")
        f.text(x0 + cw / 2, y0 + ch * 0.62, head, "center", f"tick,text={drawc}")
        f.text(x0 + cw / 2, y0 + ch * 0.32, sub, "center", "tick,text=black!80")
    return f


# ==================================================================================================== 5: Soft marks across 20 sky directions
def fig5_soft_marks():
    f = Figure("fig5_soft_marks", 66.0)
    sky = list(rows("marks.sky"))
    same(len(sky), 20, "sky directions count")

    # Left: electromagnetic push length |K|
    p = Panel(f, 11.0, 12.0, 64.0, 45.0, (0.5, 20.5), (0.0, 9.2))
    p.frame([(1, "$1$"), (5, "$5$"), (10, "$10$"), (15, "$15$"), (20, "$20$")],
            [(0, "$0$"), (2, "$2$"), (4, "$4$"), (6, "$6$"), (8, "$8$")],
            r"sky direction index", r"electromagnetic push $|\mathbf{K}|$")
    p.draw([(i + 1, r["push A"]) for i, r in enumerate(sky)], "plus,line width=1.2pt")
    p.draw([(i + 1, r["push B"]) for i, r in enumerate(sky)], "minus,dashes,line width=1.2pt")
    for i, r in enumerate(sky):
        f.dot(*p.at(i + 1, r["push A"]), "small dot")
    # Reference summary in wide-open upper band (all curves stay <= 6.8)
    ka = val("marks.history_a.push_length")
    kb = val("marks.history_b.push_length")
    same(ka * ka, val("marks.history_a.push_length_square"), "push A len2")
    same(kb * kb, val("marks.history_b.push_length_square"), "push B len2")
    f.text(*p.at(20.1, 8.75), r"history A (out along $\pm x$, solid)", "east", "tick,halo,text=plus!90!black")
    f.text(*p.at(20.1, 7.95), r"history B (out along $\pm y$, dashed)", "east", "tick,halo,text=minus")
    f.text(*p.at(1.2, 7.05), rf"at $(\frac23,\frac13,\frac23)$: $|\mathbf{{K}}_A|={ka:.3f}$, $|\mathbf{{K}}_B|={kb:.3f}$",
           "west", "tick,halo,text=black!80")

    # Right: gravitational shift length |H|
    q = Panel(f, 92.0, 12.0, 64.0, 45.0, (0.5, 20.5), (0.0, 5.4))
    q.frame([(1, "$1$"), (5, "$5$"), (10, "$10$"), (15, "$15$"), (20, "$20$")],
            [(0, "$0$"), (1, "$1$"), (2, "$2$"), (3, "$3$"), (4, "$4$"), (5, "$5$")],
            r"sky direction index", r"gravitational shift $|H|$")
    q.draw([(i + 1, r["shift A"]) for i, r in enumerate(sky)], "total,line width=1.25pt")
    q.draw([(i + 1, r["shift B"]) for i, r in enumerate(sky)], "broken,dashes,line width=1.2pt")
    for i, r in enumerate(sky):
        f.dot(*q.at(i + 1, r["shift A"]), "small dot")
    ha = val("marks.history_a.shift_length")
    hb = val("marks.history_b.shift_length")
    same(ha * ha, val("marks.history_a.shift_length_square"), "shift A len2")
    same(hb * hb, val("marks.history_b.shift_length_square"), "shift B len2")
    f.text(*q.at(1.2, 5.05), r"history A (solid)", "west", "tick,halo,text=total!80!black")
    f.text(*q.at(1.2, 4.45), r"history B (dashed)", "west", "tick,halo,text=broken")
    f.text(*q.at(20.1, 3.75), rf"at $(\frac23,\frac13,\frac23)$: $|H_A|={ha:.3f}$, $|H_B|={hb:.3f}$",
           "east", "tick,halo,text=black!80")
    return f


HEAD = r"""\documentclass{article}
\usepackage[paperwidth=@W@mm,paperheight=@H@mm,margin=0mm]{geometry}
\usepackage{amsmath,fontspec,unicode-math,tikz}
\IfFileExists{fonts/LibertinusSerif-Regular.otf}{%
  \setmainfont{LibertinusSerif-Regular.otf}[Path=fonts/,ItalicFont=LibertinusSerif-Italic.otf,BoldFont=LibertinusSerif-Bold.otf]%
  \setmathfont{LibertinusMath-Regular.otf}[Path=fonts/]%
}{%
  \setmainfont{Latin Modern Roman}%
  \setmathfont{Latin Modern Math}%
}
\usetikzlibrary{arrows.meta}
\pdfvariable suppressoptionalinfo 1023\relax
\definecolor{plus}{HTML}{0089CC}
\definecolor{minus}{HTML}{E6007E}
\definecolor{total}{HTML}{C98F00}
\definecolor{lamp}{HTML}{0B7A43}
\definecolor{broken}{HTML}{C93A10}
\tikzset{x=1mm,y=1mm,every node/.style={inner sep=1.2pt,font=\fontsize{9.2}{11}\selectfont},
  tick/.style={font=\fontsize{8.2}{9.8}\selectfont},name/.style={font=\fontsize{9.2}{11}\selectfont},
  halo/.style={fill=white,fill opacity=.88,text opacity=1,rounded corners=.6mm},
  axis/.style={draw=black!75,line width=.48pt},grid/.style={draw=black!14,line width=.42pt},
  plus/.style={draw=plus,line cap=round,line join=round},
  minus/.style={draw=minus,line cap=round,line join=round},
  total/.style={draw=total,line cap=round,line join=round},
  lamp/.style={draw=lamp,line cap=round,line join=round},
  broken/.style={draw=broken,line cap=round,line join=round},
  dashes/.style={dash pattern=on 4.2pt off 2.2pt},
  openbar/.style={draw=black!65,fill=white,line width=.75pt,dash pattern=on 2.5pt off 1.8pt},
  dot/.style={circle,fill=black,draw=white,line width=.7pt,inner sep=0pt,minimum size=2.1mm},
  small dot/.style={circle,fill=black,inner sep=0pt,minimum size=1.15mm},
  ring/.style={circle,fill=white,draw=black,line width=.75pt,inner sep=0pt,minimum size=2.1mm}}
\pagestyle{empty}\parindent=0pt\topskip=0pt
\begin{document}\begin{tikzpicture}
\useasboundingbox (0,0) rectangle (@W@,@H@);
"""


def main():
    figs = [fig1_ladder(), fig2_deflection(), fig3_self_weights(), fig4_shift_and_worlds(), fig5_soft_marks()]
    work = tempfile.mkdtemp(prefix="counts_figures_")
    env = dict(os.environ)
    if not shutil.which("lualatex"):
        tiny = os.path.expanduser("~/Library/TinyTeX/bin/universal-darwin")
        if os.path.isdir(tiny):
            env["PATH"] = tiny + ":" + env.get("PATH", "")
    has_fonts = all(os.path.isfile(os.path.join(FONTS, face)) for face in FACES)
    jobs = []
    for fig in figs:
        folder = os.path.join(work, fig.name)
        os.makedirs(os.path.join(folder, "fonts"))
        if has_fonts:
            for face in FACES:
                shutil.copy2(os.path.join(FONTS, face), os.path.join(folder, "fonts", face))
        head = HEAD.replace("@W@", num(WIDTH)).replace("@H@", num(fig.height))
        with open(os.path.join(folder, fig.name + ".tex"), "w", encoding="utf-8") as out:
            out.write(head + "\n".join(fig.items) + "\n\\end{tikzpicture}\\end{document}\n")
        jobs.append((fig, folder, subprocess.Popen(
            ["lualatex", "-interaction=nonstopmode", "-halt-on-error", fig.name + ".tex"],
            cwd=folder, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )))
    failed = False
    for fig, folder, job in jobs:
        code = job.wait()
        with open(os.path.join(folder, fig.name + ".log"), encoding="utf-8", errors="replace") as log:
            text = log.read()
        if code or "Missing character" in text:
            failed = True
            print(fig.name, "FAILED:", "\n".join(
                x for x in text.splitlines() if x.startswith("!") or x.startswith("l.") or "Missing character" in x
            )[:1500])
        else:
            shutil.copy(os.path.join(folder, fig.name + ".pdf"), os.path.join(HERE, fig.name + ".pdf"))
    if failed:
        sys.exit("see " + work)
    shutil.rmtree(work)
    print(f"5 figures compiled cleanly, {compared} numerical comparisons (tol 1e-9) against fixtures.json")


if __name__ == "__main__":
    main()
