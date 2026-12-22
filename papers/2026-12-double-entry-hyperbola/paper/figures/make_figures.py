"""Draws the six figures of "The Double-Entry Hyperbola" as vector PDF files.

    python3 make_figures.py [fixtures.json]

Every curve is drawn from a formula of the paper. Before a curve is drawn, the formula is compared with the computed values in the
number file, and the script stops if they differ. Marked points are read from the number file. The pictures are written as TikZ and
typeset with LuaLaTeX in the fonts of the paper. The PDF files go to the folder of this script.

Every line can be told apart without color: boosts are solid, trades dashed, turns thick.
"""
import cmath
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PLACES = [os.path.join(HERE, "..", "..", *p) for p in (("companion_code", "published", "fixtures.json"), ("model", "fixtures.json"))]
NUMBERS = sys.argv[1] if len(sys.argv) > 1 else next((p for p in PLACES if os.path.isfile(p)), PLACES[0])
FONTS = os.path.join(HERE, "..", "fonts")
FACES = ("LibertinusSerif-Regular.otf", "LibertinusSerif-Italic.otf", "LibertinusSerif-Bold.otf", "LibertinusMath-Regular.otf")
WIDTH = 158.0          # mm, the text width of the paper

with open(NUMBERS, encoding="utf-8") as f:
    DATA = json.load(f)

compared = 0


def leaf(path):
    x = DATA
    for part in path.split("."):
        x = x[part]
    return x


def value(path):
    v = leaf(path)["value"]
    if isinstance(v, list):
        return complex(*v) if v[1] else v[0]
    return v


def rows(path):
    t = leaf(path)
    for r in t["rows"]:
        yield {c: complex(*x) if isinstance(x, list) else x for c, x in zip(t["columns"], r)}


def same(a, b, what, tol=1e-9):
    """stops the script when a formula and the number file disagree"""
    global compared
    compared += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        sys.exit(f"{what}: the formula gives {a}, the number file {b}")


# ---------------------------------------------------------------------------------------------------- formulas of the paper
def J(z):
    return (z + 1 / z) / 2 - 1


def W(z):
    return (z - 1 / z) / 2


# ---------------------------------------------------------------------------------------------------- drawing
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

    def area(self, points, style):
        self.raw(f"\\fill[{style}] {pts(points)} -- cycle;")

    def text(self, x, y, words, anchor="center", style=""):
        self.raw(f"\\node[anchor={anchor}{',' + style if style else ''}] at ({num(x)},{num(y)}) {{{words}}};")

    def dot(self, x, y, style="dot"):
        self.raw(f"\\path ({num(x)},{num(y)}) node[{style}] {{}};")

    def arrow(self, x, y, dx, dy, style="black"):
        """an arrowhead at (x, y) that points along (dx, dy)"""
        n = math.hypot(dx, dy)
        self.raw(f"\\draw[{style},head] ({num(x - dx / n * 1.2)},{num(y - dy / n * 1.2)}) -- ({num(x + dx / n * 1.2)},{num(y + dy / n * 1.2)});")

    def clipped(self, box, items):
        self.raw("\\begin{scope}\\clip (%s,%s) rectangle (%s,%s);" % tuple(num(v) for v in box))
        self.items += items
        self.raw("\\end{scope}")


class Panel:
    """a frame with two scales; at() gives millimeters on the page"""
    def __init__(self, fig, left, bottom, width, height, xs, ys, log=False):
        self.fig, self.l, self.b, self.w, self.h, self.xs, self.ys, self.log = fig, left, bottom, width, height, xs, ys, log

    def at(self, x, y):
        (x0, x1), (y0, y1) = self.xs, self.ys
        v = math.log(y / y0) / math.log(y1 / y0) if self.log else (y - y0) / (y1 - y0)
        return self.l + (x - x0) / (x1 - x0) * self.w, self.b + v * self.h

    def map(self, points):
        return [self.at(x, y) for x, y in points]

    def inside(self, points):
        """clips to the frame"""
        return self.l, self.b, self.l + self.w, self.b + self.h

    def frame(self, xticks, yticks, xname, yname, grid=False, up=None):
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
        f.text((l + r) / 2, b - 5.6, xname, "north", "name")
        if yname:
            f.text(l - 1.0, t + 1.6 if up is None else up, yname, "south west", "name,inner sep=0pt")

    def draw(self, points, style, clip=True):
        text = f"\\draw[{style}] {pts(self.map(points))};"
        if clip:
            self.fig.clipped((self.l, self.b, self.l + self.w, self.b + self.h), [text])
        else:
            self.fig.raw(text)


# ==================================================================================================== 1 the surface
def surface():
    f = Figure("fig1_surface", 75.0)
    for r in rows("curves.ellipses"):
        z = cmath.rect(r["R"], math.radians(r["t_deg"]))
        same(J(z), r["J"], "surface")
        u, t = math.log(r["R"]), math.radians(r["t_deg"])
        same(complex(math.cosh(u) * math.cos(t) - 1, math.sinh(u) * math.sin(t)), r["J"], "surface in u and theta")
    # left: height u over the plane of J, seen from slightly above; the axis of real J stays level
    R, V, tilt, cx, cy, top = 12.3, 1.4 * 12.3, math.radians(18), 46.5, 37.6, 1.6

    def at(u, t):
        x, y = math.cosh(u) * math.cos(t) - 1, math.sinh(u) * math.sin(t)
        return cx + R * (x + 1), cy + V * u * math.cos(tilt) + R * y * math.sin(tilt), y

    def wire(curve):
        """near parts darker than far ones, in five steps"""
        step = lambda y: min(4, max(0, int((y / 2.6 + 1) * 2.5)))
        run, level = [curve[0][:2]], None
        for a, b in zip(curve, curve[1:]):
            k = step((a[2] + b[2]) / 2)
            if level is not None and k != level:
                f.line(run, f"wire{level}")
                run = [a[:2]]
            level = k
            run.append(b[:2])
        f.line(run, f"wire{level}")

    far_first = []
    for i in range(1, 9):
        for s in (1, -1):
            far_first.append([at(s * 0.2 * i, t) for t in span(0, 2 * math.pi, 144)])
    for i in range(24):
        if i % 12:
            far_first.append([at(u, i * math.pi / 12) for u in span(-top, top, 64)])
    for c in far_first:
        wire(c)
    # the axis of real cost
    f.line([(cx + R * (-2.75), cy), (cx + R * 2.75, cy)], "axis,arrow")
    f.text(cx + R * 2.75 + 0.4, cy, "$J$", "west", "name")
    for x in (-3, 1):
        f.line([(cx + R * (x + 1), cy), (cx + R * (x + 1), cy - 1.1)], "axis")
        f.text(cx + R * (x + 1), cy - 1.5, f"${x}$", "north", "tick")
    end = 1.62
    f.line([at(u, math.pi)[:2] for u in span(-end, end, 80)], "trade")
    f.line([at(u, 0)[:2] for u in span(-end, end, 80)], "boost")
    f.line([(cx - R, cy), (cx + R, cy)], "turn")
    f.text(cx - R - 1.0, cy - 0.9, "$-2$", "north east", "tick,halo")
    # one exchange and its other side
    z = value("surface.points.two.z")
    same(J(z), value("surface.points.two.J"), "marked exchange")
    x = cx + R * (J(z) + 1)
    h = V * math.log(z) * math.cos(tilt)
    f.line([(x, cy - h), (x, cy + h)], "plumb")
    f.dot(x, cy + h)
    f.dot(x, cy - h)
    f.dot(x, cy, "small dot")
    f.text(x + 1.6, cy + h - 0.6, "$z=2$", "west", "halo")
    f.text(x + 1.6, cy - h + 0.6, r"$z=\frac12$", "west", "halo")
    f.text(x + 1.3, cy + 0.8, r"$J=\frac14$", "south west", "halo")
    f.text(cx, cy - 1.5, "turns", "north", "halo")
    f.text(cx + R * 1.98, cy + 1.13 * V * math.cos(tilt), "boosts", "west")
    f.text(cx - R * 1.98, cy + 1.13 * V * math.cos(tilt), "trades", "east")
    # height
    hx = 1.8
    f.line([(hx, cy - 1.45 * V * math.cos(tilt)), (hx, cy + 1.55 * V * math.cos(tilt))], "axis,arrow")
    for u in (-1, 0, 1):
        f.line([(hx, cy + u * V * math.cos(tilt)), (hx + 1.1, cy + u * V * math.cos(tilt))], "axis")
        f.text(hx + 1.6, cy + u * V * math.cos(tilt), f"${u}$", "west", "tick")
    f.text(hx - 1.0, cy + 1.55 * V * math.cos(tilt) + 1.2, r"$u=\ln|z|$", "south west", "name,inner sep=0pt")

    # right: the plane from above
    S, ox, oy = 9.95, 123.6, 36.4

    def flat(c):
        return ox + S * (c.real + 1), oy + S * c.imag
    outer = math.log(6)
    for a in (30, 60, 90, 120, 150):
        t = math.radians(a)
        for sign in (1, -1):
            f.line([flat(J(cmath.rect(math.exp(u), sign * t))) for u in span(0, outer, 48)], "level")
        px, py = flat(J(cmath.rect(math.exp(outer * 1.025), t)))
        f.text(px, py, f"${a}^\\circ$", {30: "south west", 60: "south", 90: "south", 120: "south", 150: "south east"}[a], "tick,inner sep=0.6pt")
    for m in (2, 3, 4, 6):
        f.line([flat(J(cmath.rect(m, t))) for t in span(0, 2 * math.pi, 180)], "level")
        px, py = flat(J(cmath.rect(m, -math.pi / 2)))
        f.text(px, py, f"$|z|={m}$" if m == 6 else f"${m}$", "center", "tick,halo")
    far = J(6) + 0.30
    f.line([flat(complex(-2, 0)), flat(complex(-2 - far, 0))], "trade")
    f.line([flat(complex(0, 0)), flat(complex(far, 0))], "boost")
    f.line([flat(complex(-2, 0)), flat(complex(0, 0))], "turn")
    for c in (0, -2):
        f.dot(*flat(complex(c, 0)))
    px, py = flat(complex(-2, 0))
    f.text(px - 1.0, py - 1.0, "$-2$", "north east", "tick,halo")
    px, py = flat(complex(0, 0))
    f.text(px + 1.0, py - 1.0, "$0$", "north west", "tick,halo")
    f.text(ox, oy + 1.4, "turns", "south", "halo")
    f.text(ox + S * (2.55), oy + 1.2, "boosts", "south", "halo")
    f.text(ox - S * (2.55), oy + 1.2, "trades", "south", "halo")
    return f


# ==================================================================================================== 2 loops
def loops():
    f = Figure("fig2_loops", 64.0)
    S, ox, oy = 31.5, 84.5, 31.5          # left panel: J = 0 lies at (ox, oy)

    def flat(c):
        return ox + S * c.real, oy + S * c.imag
    both = lambda t: J(cmath.rect(2, t))
    one = lambda t: cmath.rect(0.25, t)

    def followed(path, n=720):
        """the running integral of dJ/W, with the square root followed step by step"""
        total, w, out = 0j, 0.75 + 0j, [0j]
        z = 2 + 0j
        for k in range(1, n + 1):
            c = path(2 * math.pi * k / n)
            r = cmath.sqrt(c * (c + 2))
            w = r if abs(r - w) < abs(r + w) else -r
            new = 1 + c + w                      # z = 1 + J + W
            total += cmath.log(new / z)
            z = new
            out.append(total)
        return out, w
    run_both, w_both = followed(both)
    run_one, w_one = followed(one)
    for name, path, run, w in (("both_ends", both, run_both, w_both), ("one_end", one, run_one, w_one)):
        for r in rows(f"winding.{name}.steps"):
            t = math.radians(r["t_deg"])
            same(path(t), r["J"], name)
            same(run[round(r["t_deg"] * 2)], r["total"], name + ", total")
        same(w, value(f"winding.{name}.end_W"), name + ", skew at the end")
    # axes
    f.line([flat(complex(-2.55, 0)), flat(complex(0.62, 0))], "axis,arrow")
    f.text(flat(0.62)[0] + 0.5, oy, "$J$", "west", "name")
    for x in (-2, -1):
        px, py = flat(complex(x, 0))
        f.line([(px, py), (px, py - 1.2)], "axis")
        f.text(px, py - 1.6, f"${x}$", "north", "tick,halo")
    px, py = flat(-2.42)[0], None
    f.line([(px, oy - S * 0.8), (px, oy + S * 0.8)], "axis")
    for y, name in ((-0.75, r"$-\frac34\,\mathrm{i}$"), (0.75, r"$\frac34\,\mathrm{i}$")):
        f.line([(px, oy + S * y), (px - 1.2, oy + S * y)], "axis")
        f.text(px - 1.5, oy + S * y, name, "east", "tick")
    f.line([flat(complex(-2, 0)), flat(0j)], "turn")
    f.line([flat(both(t)) for t in span(0, 2 * math.pi, 180)], "loop")
    f.line([flat(one(t)) for t in span(0, 2 * math.pi, 120)], "loop,dashes")
    for a in (60, 200, 300):
        t = math.radians(a)
        p, q = flat(both(t)), flat(both(t + 0.01))
        f.arrow(*p, q[0] - p[0], q[1] - p[1])
    for a in (120, 235):
        t = math.radians(a)
        p, q = flat(one(t)), flat(one(t + 0.01))
        f.arrow(*p, q[0] - p[0], q[1] - p[1])
    for c in (0, -2):
        f.dot(*flat(complex(c, 0)), "end dot")
    px, py = flat(0j)
    f.text(px - 0.6, py - 1.6, "$0$", "north", "tick,halo")
    px, py = flat(complex(0.25, 0))
    f.dot(px, py)
    f.text(px + 1.3, py + 1.0, r"start, $W=\frac34$", "south west", "halo")
    f.text(*flat(complex(-1.0, 0.75)), "round both ends", "south", "halo,yshift=1mm")
    f.text(flat(complex(-0.27, 0.27))[0], flat(complex(-0.27, 0.27))[1], "round one end", "south east", "halo")
    # right: the running integral in its own plane
    s, rx, ry = 7.75, 131.0, 8.0

    def plane(c):
        return rx + s * c.real, ry + s * c.imag
    f.line([plane(-1.75), plane(0.75)], "axis,arrow")
    f.line([plane(0), plane(6.75j)], "axis,arrow")
    f.text(plane(0.75)[0] + 0.4, ry, "Re", "west", "tick")
    f.text(plane(6.75j)[0] - 1.2, plane(6.75j)[1], "Im", "north east", "tick")
    f.text(plane(0.55 + 3.2j)[0], plane(3.2j)[1], r"$\displaystyle\int\frac{\mathrm dJ}W$", "west")
    f.line([plane(c) for c in run_both], "loop,line width=1.5pt")
    f.line([plane(c) for c in run_one[::6]], "loop,dashes")
    p = plane(run_both[240])
    f.arrow(*p, 0, 1)
    p, q = plane(run_one[360]), plane(run_one[364])
    f.arrow(*p, q[0] - p[0], q[1] - p[1])
    f.dot(*plane(0))
    f.text(plane(0)[0] + 0.6, ry - 1.2, "$0$", "north", "tick")
    f.dot(*plane(run_both[-1]), "end dot")
    f.text(plane(run_both[-1])[0] + 1.8, plane(run_both[-1])[1], r"$2\pi\mathrm i$, $W=\frac34$", "west", "halo")
    f.dot(*plane(run_one[-1]), "end dot")
    f.text(plane(run_one[-1])[0] - 1.2, plane(run_one[-1])[1] + 0.6, r"$-2\ln2$,", "south east", "halo")
    f.text(plane(run_one[-1])[0] - 1.2, plane(run_one[-1])[1] - 0.2, r"$W=-\frac34$", "north east", "halo")
    return f


# ==================================================================================================== 3 two exchanges in a row
def compose():
    f = Figure("fig3_compose", 68.0)
    j1, w1, j2, w2 = J(2), W(2), J(3), W(3)
    law = lambda deg: (1 + j1) * (1 + j2) + w1 * w2 * math.cos(math.radians(deg)) - 1
    for r in rows("curves.loops"):
        same(law(r["loop_deg"]), r["two_three"], "two exchanges")
    mean = value("two_exchanges.examples.two_three.yin_alone")
    same(j1 * j2 + j1 + j2, mean, "mean over the loop angle")
    p = Panel(f, 11.0, 12.0, 73.0, 47.0, (0, 360), (0, 2.35))
    p.frame([(a, f"${a}^\\circ$") for a in (0, 90, 180, 270, 360)], [(0, "0"), (0.5, r"$\frac12$"), (1, "1"), (1.5, r"$\frac32$"), (2, "2")],
            r"loop angle $\varphi$", "$J_{12}$")
    p.draw([(0, mean), (360, mean)], "mean", False)
    p.draw([(a, law(a)) for a in span(0, 360, 180)], "boost", False)
    for a in (60, 240):
        p.draw([(a, mean), (a, law(a))], "plumb", False)
        f.dot(*p.at(a, law(a)))
    f.text(*p.at(34, 2.2), r"$J(xy)=\frac{25}{12}$", "west")
    same(law(0), 25 / 12, "at 0 degrees")
    f.dot(*p.at(0, law(0)), "end dot")
    f.text(*p.at(180, 0.5), r"$J(x/y)=\frac1{12}$", "center")
    same(law(180), 1 / 12, "at 180 degrees")
    f.dot(*p.at(180, law(180)), "end dot")
    f.text(*p.at(352, mean), r"mean, $\frac{13}{12}$", "south east", "halo,yshift=0.6mm")
    same(mean, 13 / 12, "mean")

    # right: a quarter of Poincare's disk with rest at its center. The walk is one leg, a second leg at a right angle, and the way home
    ox, oy, S = 99.0, 8.5, 54.0
    r = value("triangle.cases.r_ln4.r")
    a = math.tanh(r / 2)
    at = lambda q: (ox + S * q.real, oy + S * q.imag)
    moved = lambda w: (w + a) / (1 + a * w)          # the disk moved along the first leg
    first = [complex(x, 0) for x in span(0, a, 40)]
    second = [moved(complex(0, y)) for y in span(0, a, 80)]
    far = second[-1]
    home = [far * (1 - x) for x in span(0, 1, 60)]
    length = lambda path: sum(2 * abs(q - p) / (1 - abs((p + q) / 2) ** 2) for p, q in zip(path, path[1:]))
    same(length(first), r, "first leg", 2e-3)
    same(length(second), r, "second leg", 2e-3)
    same(length(home), value("triangle.cases.r_ln4.home_rapidity"), "way home", 2e-3)
    angle, turn = value("triangle.cases.r_ln4.far_angle_deg"), value("triangle.cases.r_ln4.phi_deg")
    same(math.degrees(cmath.phase((second[1] - second[0]) / (first[1] - first[0]))), 90, "right angle", 1e-2)
    same(math.degrees(cmath.phase(far)), angle, "angle at rest", 1e-6)
    arrival = 1j * (1 - a * a) / (1 + 1j * a * a) ** 2          # direction in which the second leg arrives
    same(math.degrees(cmath.phase(arrival / far)), angle, "angle at the far end", 1e-6)
    same(90 - 2 * angle, turn, "area and turn")
    f.area([at(q) for q in first + second], "shade")
    f.line([at(cmath.rect(1, t)) for t in span(0, math.pi / 2, 90)], "axis")
    f.line([at(0j), at(1 + 0j)], "axis")
    f.line([at(0j), at(1j)], "axis")
    for path in (first, second, home):
        f.line([at(q) for q in path], "boost")
    f.line([at(moved(complex(-0.09, 0))), at(moved(complex(-0.09, 0.09))), at(moved(complex(0, 0.09)))], "axis")
    for path in (first, second, home):
        k = len(path) // 2
        f.arrow(*at(path[k]), (path[k + 1] - path[k]).real, (path[k + 1] - path[k]).imag)
    for q in (0j, first[-1], far):
        f.dot(*at(q))
    f.text(*at(0.405 + 0.075j), rf"$\omega={turn:.1f}^\circ$", "center")
    f.line([(at(0j)[0] + 11 * math.cos(math.radians(angle * x)), at(0j)[1] + 11 * math.sin(math.radians(angle * x))) for x in span(0, 1, 12)], "axis")
    back = math.degrees(cmath.phase(home[1] - home[0]))
    f.line([(at(far)[0] + 9.5 * math.cos(math.radians(back + angle * x)), at(far)[1] + 9.5 * math.sin(math.radians(back + angle * x))) for x in span(0, 1, 12)], "axis")
    f.text(at(0j)[0] + 9.6, at(0j)[1] + 5.2, rf"${angle:.1f}^\circ$", "south east", "tick,halo")
    f.text(at(far)[0] + 0.8, at(far)[1] + 1.2, rf"${angle:.1f}^\circ$", "south west", "tick,halo")
    f.text(*at(a / 2 - 0.015j), r"$z=4$", "north", "tick,yshift=-0.6mm")
    f.text(at(second[40])[0] + 1.6, at(second[40])[1], r"$z=4$", "west", "tick")
    f.text(*at(-0.015j), "at rest", "north", "tick,yshift=-0.6mm")
    f.text(*at(0.74 + 0.74j), "speed of light", "south west", "tick,rotate=-45,anchor=south,yshift=0.2mm")
    return f


# ==================================================================================================== 4 amplitudes
def amplitudes():
    f = Figure("fig4_amplitudes", 68.0)
    cost = lambda deg: math.cos(math.radians(deg)) - 1
    one, other = lambda a: 2 / abs(cost(a)), lambda a: 2 / abs(cost(a) + 2)
    both = lambda a: 4 / math.sin(math.radians(a)) ** 2
    for r in rows("curves.four_point"):
        a = r["theta_deg"]
        same(one(a), r["gauge_t"], "one color order")
        same(other(a), r["gauge_u"], "the other color order")
        same(both(a), r["gravity_over_kappa2_s"], "gravity")
        same(8 / 3 * r["bend"], both(a), "Schwarzian derivative")
        same(one(a) * other(a), both(a), "product of the two orders")
    points = [p for name, p in leaf("four_point.points").items() if name.startswith("E_1_")]
    v = lambda p, key: p[key]["value"]
    ticks = [(a, f"${a}^\\circ$") for a in (0, 45, 90, 135, 180)]
    left = Panel(f, 11.0, 12.0, 60.0, 47.0, (0, 180), (0.8, 200), log=True)
    right = Panel(f, 95.0, 12.0, 60.0, 47.0, (0, 180), (0.8, 200), log=True)
    high = [(1, "1"), (10, "10"), (100, "100")]
    left.frame(ticks, high, r"scattering angle $\theta$", "gluons, $|A|$", grid=True)
    right.frame(ticks, high, r"scattering angle $\theta$", r"gravitons, $|M|/\kappa^2\symsf s$", grid=True)
    grid = span(4, 176, 172)
    left.draw([(a, one(a)) for a in grid], "loop")
    left.draw([(a, other(a)) for a in grid], "loop,dashes")
    right.draw([(a, both(a)) for a in grid], "loop")
    for p in points:
        a = v(p, "theta_deg")
        same(v(p, "gauge_t_from_spinors"), one(a), "spinors, one order")
        same(v(p, "gauge_u_from_spinors"), other(a), "spinors, other order")
        f.dot(*left.at(a, v(p, "gauge_t_from_spinors")), "ring")
        f.dot(*left.at(a, v(p, "gauge_u_from_spinors")), "ring")
        s = v(p, "s")
        same(v(p, "gravity_from_spinors") / s, both(a), "spinors, gravity")
        f.dot(*right.at(a, v(p, "gravity_from_spinors") / s), "ring")
        x, y = right.at(a, 8 / 3 * v(p, "bend"))
        f.line([(x - 0.95, y - 0.95), (x + 0.95, y + 0.95)], "cross")
        f.line([(x - 0.95, y + 0.95), (x + 0.95, y - 0.95)], "cross")
    x, y = left.at(38, one(38))
    f.text(x + 1.6, y + 0.6, r"$\dfrac2{|J|}$", "south west", "halo,inner sep=1pt")
    x, y = left.at(142, other(142))
    f.text(x - 1.6, y + 0.6, r"$\dfrac2{|J+2|}$", "south east", "halo,inner sep=1pt")
    x, y = right.at(90, both(90))
    f.text(x, y + 9.5, r"$\dfrac4{|W|^2}$", "south", "halo,inner sep=1pt")
    x, y = 100.0, 18.0
    f.dot(x, y, "ring")
    f.text(x + 1.6, y, "spinors", "west", "tick")
    x += 21
    f.line([(x - 0.95, y - 0.95), (x + 0.95, y + 0.95)], "cross")
    f.line([(x - 0.95, y + 0.95), (x + 0.95, y - 0.95)], "cross")
    f.text(x + 1.6, y, r"$\frac83\,|z^2\{J,z\}|$", "west", "tick")
    return f


# ==================================================================================================== 5 clocks
def clocks():
    f = Figure("fig5_clocks", 69.0)
    for r in rows("curves.field"):
        z = r["z"]
        same(J(z), r["J"], "outside")
        same(W(z), r["W"], "outside, skew")
        if r["J"]:
            same(J(z) / W(z), r["clock"], "clock")
        same(J(z) + 2, r["distance"], "area radius")
    for r in rows("curves.inside"):
        c = r["J"]
        same(c / (c + 2), r["clock_squared"], "inside", 1e-8)
    S, ox, oy = 8.0, 46.0, 23.5              # left: the point (0, 0) lies at (ox, oy)
    at = lambda w, j: (ox + S * w, oy + S * j)
    f.line([at(-5.5, -2), at(5.55, -2)], "axis")
    f.text(*at(-5.5, -2.12), "$J=-2$", "north west", "tick,inner sep=1pt")
    f.line([at(-5.5, 0), at(5.55, 0)], "axis,arrow")
    f.text(at(5.55, 0)[0] + 0.3, oy, "$W$", "west", "name")
    f.line([at(0, -2), at(0, 4.9)], "axis,arrow")
    f.text(at(0, 4.9)[0], at(0, 4.9)[1] + 0.2, "$J$", "south", "name")
    ends = 5.35
    curve = [(w, math.sqrt(1 + w * w) - 1) for w in span(0, ends, 90)]
    f.line([at(-w, j) for w, j in curve], "boost,far side")
    f.line([at(w, j) for w, j in curve], "boost")
    circles = ("light_ring", "last_bound_circle", "last_stable_circle")
    for name in circles:                     # the dotted lines first, so that no letter lies under one
        w = value(f"schwarzschild.places.{name}.W")
        f.line([at(w, -2), at(w, value(f"schwarzschild.places.{name}.J"))], "plumb")
    for name in circles:
        j, w = value(f"schwarzschild.places.{name}.J"), value(f"schwarzschild.places.{name}.W")
        n = value(f"schwarzschild.places.{name}.clock")
        same(j / w, n, name)
        same(n * n, value(f"schwarzschild.places.{name}.clock_squared"), name + ", squared")
        f.line([at(0, 0), at(w, j)], "chord")
        f.dot(*at(w, j))
        x, y = at(w, j)
        if name == "light_ring":             # in the middle between its own dotted line and the next
            x = (x + at(value("schwarzschild.places.last_bound_circle.W"), j)[0]) / 2
            f.text(x, y - 1.3, f"$J={j}$", "north", "halo")
        elif name == "last_bound_circle":
            f.text(x + 1.5, y - 0.9, f"$J={j}$", "west", "halo")
        else:
            f.text(x - 1.8, y + 0.4, f"$J={j}$", "south east", "halo")
        f.text(at(w, -2)[0], at(w, -2)[1] - 0.8, f"${value(f'schwarzschild.places.{name}.distance')}$", "north", "tick")
    f.text(at(-0.3, -2)[0], at(0, -2)[1] - 0.8, r"$R/\mu=$", "north west", "tick,xshift=1.2mm")
    f.dot(*at(0, 0))
    f.text(*at(-0.25, -0.1), "horizon", "north east", "halo")
    f.text(*at(-2.15, 3.1), "other side", "center")
    steep = value("schwarzschild.places.last_stable_circle.clock")
    f.text(*at(2.35, 2.35 * steep), rf"slope $N={steep:.2f}$", "south", f"rotate={num(math.degrees(math.atan(steep)))},yshift=0.7mm")

    p = Panel(f, 107.0, 12.0, 48.0, 47.0, (-6.5, 5), (-3.2, 4.4))
    for r in rows("curves.cost_line"):
        c = r["J"]
        if c not in (0, -2):
            same(c * c / r["W_squared"], c / (c + 2), "square of the clock rate")
    square = lambda c: c / (c + 2)
    x0, y0 = p.at(-6.5, 0)
    x1, _ = p.at(5, 0)
    f.line([(x0, y0), (x1, y0)], "axis,arrow")
    f.text(x1 + 0.3, y0, "$J$", "west", "name")
    f.line([p.at(0, -3.2), p.at(0, 4.4)], "axis,arrow")
    f.text(p.at(0, 4.4)[0], p.at(0, 4.4)[1] + 0.2, "$N^2$", "south", "name")
    f.line([p.at(-6.5, 1), p.at(5, 1)], "grid")
    f.line([p.at(-2, -3.2), p.at(-2, 4.4)], "grid")
    f.text(p.at(0, 1)[0] - 0.6, p.at(0, 1)[1] + 0.2, "1", "south east", "tick,halo")
    f.text(p.at(-2, 0)[0] - 0.7, p.at(-2, 0)[1] - 0.6, "$-2$", "north east", "tick,halo")
    f.text(p.at(0, 0)[0] + 0.6, p.at(0, 0)[1] - 0.6, "$0$", "north west", "tick,halo")
    p.draw([(c, square(c)) for c in span(-6.5, -2.4, 160)], "trade")
    p.draw([(c, square(c)) for c in span(-1.55, 0, 120)], "turn")
    p.draw([(c, square(c)) for c in span(0, 5, 120)], "boost")
    f.text(p.at(2.6, 0)[0], p.at(0, 1.05)[1], "outside", "south", "halo")
    f.text(p.at(-0.2, 0)[0], p.at(0, -2.5)[1], "inside", "west", "halo,xshift=1.4mm")
    f.text(p.at(-6.4, 0)[0], p.at(0, 4.3)[1], r"negative\\mass", "north west", "align=left,inner sep=0pt")
    return f


# ==================================================================================================== 6 processes
def processes():
    f = Figure("fig6_dissipation", 68.0)
    for name, c in leaf("dissipation.logarithm.cases").items():
        z = c["z"]["value"]
        same(W(z) - J(z), c["skew_minus_cost"]["value"], "lower bound")
        same(math.log(z), c["log"]["value"], "logarithm")
        same(W(z) + J(z), c["skew_plus_cost"]["value"], "upper bound")
    p = Panel(f, 11.0, 12.0, 58.0, 47.0, (0, 4), (-3, 3))
    zs = [math.exp(t) for t in span(math.log(0.02), math.log(4), 240)]
    low, high = [(z, W(z) - J(z)) for z in zs], [(z, W(z) + J(z)) for z in zs]
    f.clipped(p.inside(None), [f"\\fill[shade] {pts(p.map(low + high[::-1]))} -- cycle;"])
    p.frame([(k, f"${k}$") for k in range(5)], [(-3, "$-3$"), (-2, "$-2$"), (-1, "$-1$"), (0, "0"), (1, "1"), (2, "2"), (3, "3")], "ratio $z$", "entropy of one history")
    p.draw([(0, 0), (4, 0)], "grid")
    p.draw(high, "bound")
    p.draw(low, "bound")
    p.draw([(z, math.log(z)) for z in span(0.04, 4, 200)], "loop,line width=1.4pt")
    f.text(*p.at(2.55, 2.0), "$W+J$", "south east", "halo,xshift=0.5mm")
    f.text(*p.at(3.95, math.log(4) + 0.08), r"$\ln z$", "south east")
    f.text(*p.at(3.95, 0.62), "$W-J$", "north east")

    def ratio(d):
        """D over the mean cost for P = (3/4 (1 - d), 1/4 (1 + 3 d)), Q = (3/4, 1/4)"""
        pairs = ((0.75 * (1 - d), 0.75), (0.25 * (1 + 3 * d), 0.25))
        cost = sum((a - b) ** 2 / (2 * b) for a, b in pairs)
        kl = sum(a * math.log(a / b) for a, b in pairs if a > 0)
        return kl / cost
    bound = lambda e: e / (3 * (1 - e) ** 2)
    marks = []
    for name in ("e_1_4", "e_1_10", "e_1_100"):
        r = leaf("dissipation.approach." + name)
        d, e = r["e"]["value"], r["largest_mismatch"]["value"]
        same(e, 3 * d, "largest deviation")
        same(ratio(d), r["excess_over_mean_cost"]["value"], "entropy over cost", 1e-7)
        same(bound(e), r["miss_limit"]["value"], "bound")
        marks.append((e, r["excess_over_mean_cost"]["value"]))
    q = Panel(f, 91.0, 12.0, 64.0, 47.0, (0, 1), (-0.15, 2.35))
    es = span(0, 0.999, 300)
    f.clipped(q.inside(None), [f"\\fill[shade] {pts(q.map([(e, max(0, 1 - bound(e))) for e in es] + [(e, min(2, 1 + bound(e))) for e in es[::-1]]))} -- cycle;"])
    q.frame([(0, "0"), (0.5, "0.5"), (1, "1")], [(0, "0"), (1, "1"), (2, "2")],
            r"largest deviation $\varepsilon$", r"$D\,/\,\mathrm E_P[J]$")
    f.line([q.at(0, 2), q.at(1, 2)], "mean")
    f.line([q.at(0, 0), q.at(1, 0)], "mean")
    q.draw([(e, 1 + bound(e)) for e in es if 1 + bound(e) <= 2], "bound", False)
    q.draw([(e, 1 - bound(e)) for e in es if bound(e) <= 1], "bound", False)
    q.draw([(e, ratio(e / 3)) for e in span(1e-3, 1, 160)], "loop,line width=1.4pt", False)
    q.draw([(e, ratio(-e / 3)) for e in span(1e-3, 0.999, 160)], "loop,dashes,line width=1.4pt", False)
    for m in marks:
        f.dot(*q.at(*m))
    f.text(*q.at(0.985, ratio(1 / 3) - 0.05), r"$\delta>0$", "north east")
    f.text(*q.at(0.80, ratio(-0.80 / 3) + 0.06), r"$\delta<0$", "south east")
    f.text(*q.at(0.30, 1.62), r"bound (e)", "center")
    f.text(*q.at(0.02, 2.02), r"$D=2\,\mathrm E_P[J]$", "south west")
    return f


# ==================================================================================================== typesetting
HEAD = r"""\documentclass{article}
\usepackage[paperwidth=@W@mm,paperheight=@H@mm,margin=0mm]{geometry}
\usepackage{amsmath,fontspec,unicode-math,tikz}
\setmainfont{LibertinusSerif-Regular.otf}[Path=fonts/,ItalicFont=LibertinusSerif-Italic.otf,BoldFont=LibertinusSerif-Bold.otf]
\setmathfont{LibertinusMath-Regular.otf}[Path=fonts/]
\usetikzlibrary{arrows.meta}
\pdfvariable suppressoptionalinfo 1023\relax
\definecolor{boost}{HTML}{0089CC}\definecolor{trade}{HTML}{E6007E}\definecolor{turn}{HTML}{C98F00}
\tikzset{x=1mm,y=1mm,every node/.style={inner sep=1.2pt,font=\fontsize{9.5}{11.4}\selectfont},
  tick/.style={font=\fontsize{8.6}{10.3}\selectfont},name/.style={font=\fontsize{9.5}{11.4}\selectfont},
  halo/.style={fill=white,fill opacity=.86,text opacity=1,rounded corners=.6mm},
  axis/.style={draw=black!72,line width=.45pt},grid/.style={draw=black!16,line width=.45pt},
  arrow/.style={-{Stealth[length=1.9mm,width=1.4mm]}},head/.style={-{Stealth[length=2.6mm,width=2.1mm]},line width=.8pt},
  level/.style={draw=black!42,line width=.4pt},
  wire0/.style={draw=black!62,line width=.42pt},wire1/.style={draw=black!52,line width=.38pt},wire2/.style={draw=black!42,line width=.34pt},
  wire3/.style={draw=black!31,line width=.3pt},wire4/.style={draw=black!23,line width=.28pt},
  boost/.style={draw=boost,line width=1.35pt,line cap=round,line join=round},
  trade/.style={draw=trade,line width=1.35pt,dash pattern=on 5pt off 2.4pt},
  turn/.style={draw=turn,line width=2.7pt,line join=round},
  far side/.style={opacity=.45},
  loop/.style={draw=black,line width=1.1pt,line join=round},dashes/.style={dash pattern=on 3.6pt off 2pt},
  mean/.style={draw=black!65,line width=.8pt,dash pattern=on 5pt off 3pt},
  bound/.style={draw=black!62,line width=.7pt},chord/.style={draw=black!75,line width=.6pt},
  plumb/.style={draw=black!70,line width=.5pt,dash pattern=on 1pt off 1.4pt},cross/.style={draw=black,line width=.9pt},
  shade/.style={fill=black!11},
  dot/.style={circle,fill=black,draw=white,line width=.8pt,inner sep=0pt,minimum size=2.5mm},
  small dot/.style={circle,fill=black,inner sep=0pt,minimum size=1.1mm},
  end dot/.style={circle,fill=white,draw=black,line width=.9pt,inner sep=0pt,minimum size=1.9mm},
  ring/.style={circle,fill=white,draw=black,line width=.8pt,inner sep=0pt,minimum size=2.5mm}}
\pagestyle{empty}\parindent=0pt\topskip=0pt
\begin{document}\begin{tikzpicture}
\useasboundingbox (0,0) rectangle (@W@,@H@);
"""


def main():
    figures = [surface(), loops(), compose(), amplitudes(), clocks(), processes()]
    work = tempfile.mkdtemp(prefix="figures_")
    jobs = []
    for f in figures:
        folder = os.path.join(work, f.name)
        # LuaLaTeX remembers under which path it met a font. The paper says fonts/, so the figures say the same.
        os.makedirs(os.path.join(folder, "fonts"))
        for face in FACES:
            shutil.copy2(os.path.join(FONTS, face), os.path.join(folder, "fonts", face))
        head = HEAD.replace("@W@", num(WIDTH)).replace("@H@", num(f.height))
        with open(os.path.join(folder, f.name + ".tex"), "w", encoding="utf-8") as out:
            out.write(head + "\n".join(f.items) + "\n\\end{tikzpicture}\\end{document}\n")
        jobs.append((f, folder, subprocess.Popen(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f.name + ".tex"], cwd=folder,
                                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)))
    failed = False
    for f, folder, job in jobs:
        code = job.wait()
        with open(os.path.join(folder, f.name + ".log"), encoding="utf-8", errors="replace") as log:
            text = log.read()
        if code or "Missing character" in text:
            failed = True
            print(f.name, "failed:", "\n".join(x for x in text.splitlines() if x.startswith("!") or x.startswith("l.") or "Missing character" in x)[:1500])
        else:
            shutil.copy(os.path.join(folder, f.name + ".pdf"), os.path.join(HERE, f.name + ".pdf"))
    if failed:
        sys.exit("see " + work)
    shutil.rmtree(work)
    print(f"6 figures, {compared} comparisons with the number file, none failed")


if __name__ == "__main__":
    main()
