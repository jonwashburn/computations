"""Draws plain versions of the figures as SVG files, from the CSV files alone.

    python3 make_figures.py <folder with the CSV files> <folder for the SVG files>

Lines run through the computed points. Colour names the kind of an exchange: boosts, trades and turns have one each, everything else is
ink. No line is told apart by color alone: each has a dash or a place of its own and its name beside it. Standard library only.
"""
from __future__ import annotations

import csv
import math
import os
import sys
from fractions import Fraction

W, H, L, R, T, B = 760, 460, 76, 28, 58, 62
INK, SOFT, HAIR = "#1b1b1f", "#6b6b74", "#e3e3e8"
KIND = {"boost": "#0089cc", "trade": "#e6007e", "turn": "#c98f00"}
EDGE = 'stroke="#ffffff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'          # keeps a label readable where a line of the grid runs through it


def read(folder, name):
    """rows as dictionaries, headings without the tag"""
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = [h.split(" [")[0] for h in rows[0]]
    return [dict(zip(head, r)) for r in rows[1:]]


def number(text):
    return float(Fraction(text)) if "/" in text else float(text)


def low(letter, index):
    """a letter with an index"""
    return f'{letter}<tspan dy="4" font-size="10">{index}</tspan><tspan dy="-4">\u200b</tspan>'


def same_scale(xs):
    """the range upwards, evenly about zero, in which one unit is as long as one unit to the right"""
    half = (xs[1] - xs[0]) * (H - T - B) / (W - L - R) / 2
    return -half, half


class Plot:
    def __init__(self, title, x, y, xs, ys, ylog=False):
        (self.x0, self.x1), (self.y0, self.y1), self.ylog = xs, ys, ylog
        self.back, self.items = [], [f'<text x="{L}" y="28" font-size="17" fill="{INK}">{title}</text>',
                                     f'<text x="{(L + W - R) / 2}" y="{H - 16}" font-size="13" text-anchor="middle" fill="{SOFT}">{x}</text>',
                                     f'<text x="20" y="{(T + H - B) / 2}" font-size="13" text-anchor="middle" fill="{SOFT}" transform="rotate(-90 20 {(T + H - B) / 2})">{y}</text>']

    def at(self, x, y):
        v = math.log(y / self.y0) / math.log(self.y1 / self.y0) if self.ylog else (y - self.y0) / (self.y1 - self.y0)
        return L + (x - self.x0) / (self.x1 - self.x0) * (W - L - R), H - B - v * (H - T - B)

    def ticks(self, xs, ys):
        for x, t in xs:
            a, _ = self.at(x, self.y0)
            self.back.append(f'<line x1="{a:.2f}" y1="{T}" x2="{a:.2f}" y2="{H - B}" stroke="{HAIR}"/><text x="{a:.2f}" y="{H - B + 20}" font-size="12" text-anchor="middle" fill="{SOFT}">{t}</text>')
        for y, t in ys:
            _, b = self.at(self.x0, y)
            self.back.append(f'<line x1="{L}" y1="{b:.2f}" x2="{W - R}" y2="{b:.2f}" stroke="{HAIR}"/><text x="{L - 9}" y="{b + 4:.2f}" font-size="12" text-anchor="end" fill="{SOFT}">{t}</text>')

    def line(self, points, color=INK, dash="", width=2):
        """through every point; between two points the direction at each is that of its two neighbours"""
        p = [self.at(x, y) for x, y in points]
        path = f"M{p[0][0]:.2f},{p[0][1]:.2f}"
        for i in range(len(p) - 1):
            a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
            path += f"C{b[0] + (c[0] - a[0]) / 6:.2f},{b[1] + (c[1] - a[1]) / 6:.2f} {c[0] - (d[0] - b[0]) / 6:.2f},{c[1] - (d[1] - b[1]) / 6:.2f} {c[0]:.2f},{c[1]:.2f}"
        self.items.append(f'<path fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="{"butt" if dash else "round"}" clip-path="url(#plot)"' + (f' stroke-dasharray="{dash}"' if dash else "") + f' d="{path}"/>')

    def dot(self, x, y, color=INK):
        a, b = self.at(x, y)
        self.items.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="2"/>')

    def word(self, x, y, text, anchor="start", dx=0, dy=0):
        a, b = self.at(x, y)
        self.items.append(f'<text x="{a + dx:.2f}" y="{b + dy:.2f}" font-size="13" text-anchor="{anchor}" fill="{INK}" {EDGE}>{text}</text>')

    def key(self, x, y, text, color=INK, dash="", width=2):
        """a short piece of a line with its name to the right of it"""
        a, b = self.at(x, y)
        self.items.append(f'<line x1="{a:.2f}" y1="{b - 4:.2f}" x2="{a + 26:.2f}" y2="{b - 4:.2f}" stroke="{color}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else "") + f'/><text x="{a + 33:.2f}" y="{b:.2f}" font-size="13" fill="{INK}" {EDGE}>{text}</text>')

    def save(self, folder, name):
        with open(os.path.join(folder, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif"><clipPath id="plot"><rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}"/></clipPath><rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(self.back + self.items) + "\n</svg>\n")
        return name


def figures(data, folder):
    os.makedirs(folder, exist_ok=True)
    out = []
    whole = lambda *n: [(k, str(k).replace("-", "\u2212")) for k in n]

    # one curve, three lines
    p = Plot("Where the cost is a real number: (1 + J)\u00b2 \u2212 W\u00b2 = 1  [Calculated]", "1 + J", "W on the two branches, W/i on the circle", (-4, 4), same_scale((-4, 4)))
    p.ticks(whole(-4, -3, -2, -1, 0, 1, 2, 3, 4), whole(-2, -1, 0, 1, 2))
    boosts = [(1 + number(r["J"]), number(r["W"])) for r in read(data, "boosts_by_rapidity")]
    branch = [(x, -w) for x, w in reversed(boosts[1:])] + boosts
    p.line(branch, KIND["boost"])
    p.line([(-x, w) for x, w in branch], KIND["trade"])
    p.line([(1 + number(r["J"]), number(r["W_over_i"])) for r in read(data, "turns_by_angle")], KIND["turn"])
    p.key(2.35, 0.12, "boosts, J \u2265 0", KIND["boost"])
    p.key(-3.75, 0.12, "trades, J \u2264 \u22122", KIND["trade"])
    p.key(-0.62, 0.05, "turns", KIND["turn"])
    out.append(p.save(folder, "three_lines"))

    # two walks round the cut
    p = Plot("Two walks in the plane of costs  [Calculated]", "real part of J", "imaginary part of J", (-3, 1.6), same_scale((-3, 1.6)))
    p.ticks(whole(-3, -2, -1, 0, 1), whole(-1, 0, 1))
    p.line([(-2, 0), (0, 0)], KIND["turn"], width=5)
    p.line([(number(r["J.re"]), number(r["J.im"])) for r in read(data, "walk_round_both_ends")])
    p.line([(number(r["J.re"]), number(r["J.im"])) for r in read(data, "walk_round_one_end")], dash="6 4")
    p.word(-1, 0.09, "the cut: all turns, from J = \u22122 to 0", "middle")
    p.key(-2.9, 1.06, "once round both ends: J and W come home, the total of dJ/W is 2\u03c0i")
    p.key(-2.9, 0.92, "once round one end: J comes home, W arrives as \u2212W", dash="6 4")
    out.append(p.save(folder, "two_walks"))

    # two exchanges in a row
    p = Plot("Two boosts in a row: the cost depends on the angle between them  [Calculated]", "loop angle in degrees", "cost of both together, " + low("J", "12"), (0, 360), (0, 7.5))
    p.ticks([(a, str(a)) for a in (0, 60, 120, 180, 240, 300, 360)], whole(0, 1, 2, 3, 4, 5, 6, 7))
    rows = read(data, "cost_against_loop")
    for col, name, dash, x, y in (("four_four", "z = 4, then z = 4", "", 138, 6.65), ("two_three", "z = 2, then z = 3", "7 4", 138, 6.2), ("two_two", "z = 2, then z = 2", "2 4", 138, 5.75)):
        p.line([(number(r["loop_deg"]), number(r[col])) for r in rows], dash=dash)
        p.key(x, y, name, dash=dash)
    out.append(p.save(folder, "two_exchanges"))

    # four massless particles
    p = Plot("Four massless particles: the two orders of gluons, and gravity  [Calculated]", "scattering angle in degrees", "amplitude without its coupling", (0, 180), (0.8, 1200), True)
    p.ticks([(a, str(a)) for a in (0, 30, 60, 90, 120, 150, 180)], [(1, "1"), (10, "10"), (100, "100"), (1000, "1000")])
    rows = read(data, "four_particles_by_angle")
    for col, name, dash, y, width in (("gravity_over_kappa2_s", "gravity over \u03ba\u00b2s: 4/|W|\u00b2, the product of the two", "", 600, 2.5), ("gauge_t", f"gluons, order 1 2 4 3: 2/|{low('J', 't')}|", "7 4", 370, 2), ("gauge_u", f"gluons, order 1 2 3 4: 2/|{low('J', 'u')}|", "2 4", 228, 2)):
        p.line([(number(r["theta_deg"]), number(r[col])) for r in rows], dash=dash, width=width)
        p.key(46, y, name, dash=dash, width=width)
    out.append(p.save(folder, "four_particles"))

    # clocks outside a body at rest
    p = Plot("Clocks outside a body at rest: N = J/W at the distance 2 + J  [Calculated]", "distance R in units of GM/c\u00b2", "rate of a clock at rest", (2, 12), (0, 1))
    p.ticks(whole(*range(2, 13, 2)), [(k / 4, f"{k / 4:g}") for k in range(5)])
    p.line([(number(r["distance"]), number(r["clock"])) for r in read(data, "field_outside")], KIND["boost"])
    for r in read(data, "field_places"):
        name = {"z_1": "horizon, J = 0", "light_ring": "light goes round, J = 1", "last_bound_circle": "last bound circle, J = 2", "last_stable_circle": "last stable circle, J = 4"}.get(r["place"])
        if name:
            p.dot(number(r["distance"]), number(r["clock"]), KIND["boost"])
            p.word(number(r["distance"]), number(r["clock"]), name, dx=12, dy=14 if r["place"] != "z_1" else -4)
    out.append(p.save(folder, "clocks"))

    # the price of motion
    p = Plot("The price of motion is its energy  [Calculated]", "speed over the speed of light", "energy of motion over rest energy", (0, 1), (0, 4))
    p.ticks([(k / 5, f"{k / 5:g}") for k in range(6)], whole(0, 1, 2, 3, 4))
    rows = read(data, "motion_by_price")
    p.line([(number(r["speed"]), number(r["price"])) for r in rows], KIND["boost"])
    p.line([(k / 20, (k / 20) ** 2 / 2) for k in range(21)], SOFT, "6 4", 1.5)
    p.key(0.05, 3.65, "the price J of the boost", KIND["boost"])
    p.key(0.05, 3.38, "half the square of the speed", SOFT, "6 4", 1.5)
    out.append(p.save(folder, "motion"))

    # one mismatch
    p = Plot("One mismatch p against q: entropy between zero and twice the cost  [Calculated]", "p/q", "share of the sum, over q", (0, 3), (0, 2))
    p.ticks(whole(0, 1, 2, 3), [(k / 2, f"{k / 2:g}") for k in range(5)])
    rows = read(data, "mismatch")
    for col, name, dash, y in (("twice_x_J", "twice the cost, (p/q \u2212 1)\u00b2", "2 4", 1.83), ("x_J", "the cost, (p/q \u2212 1)\u00b2/2", "7 4", 1.7), ("entropy_term", "entropy, (p/q) ln(p/q) \u2212 p/q + 1", "", 1.57)):
        p.line([(number(r["x"]), number(r[col])) for r in rows], dash=dash)
        p.key(0.55, y, name, dash=dash)
    out.append(p.save(folder, "mismatch"))
    return out


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(f"{len(figures(sys.argv[1], sys.argv[2]))} figures")
