"""Draws plain versions of the figures as SVG files, from the CSV files alone.

    python3 make_figures.py <folder with the CSV files> <folder for the SVG files>

Lines run through the computed points. Where a line is curved it is drawn smoothly through them. Colour never stands alone: a second
mark, a dash or a word says the same. Standard library only.
"""
from __future__ import annotations

import csv
import math
import os
import sys

W, H, L, R, T, B = 760, 440, 76, 24, 56, 60
INK, SOFT, CREDIT, DEBT, LIGHT, RED = "#1b1b1f", "#8a8a92", "#0a7f96", "#b0247a", "#b8860b", "#c93a10"


def read(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


class Plot:
    def __init__(self, title, x, y, xs, ys, xlog=False, ylog=False):
        self.x0, self.x1, self.y0, self.y1, self.xlog, self.ylog = *xs, *ys, xlog, ylog
        self.items = [f'<text x="{L}" y="26" font-size="17" fill="{INK}">{title}</text>',
                      f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" fill="none" stroke="{SOFT}"/>',
                      f'<text x="{(L + W - R) / 2}" y="{H - 14}" font-size="13" text-anchor="middle" fill="{INK}">{x}</text>',
                      f'<text x="18" y="{(T + H - B) / 2}" font-size="13" text-anchor="middle" fill="{INK}" transform="rotate(-90 18 {(T + H - B) / 2})">{y}</text>']

    def at(self, x, y):
        f = lambda v, a, b, log: (math.log(v / a) / math.log(b / a)) if log else (v - a) / (b - a)
        return L + f(x, self.x0, self.x1, self.xlog) * (W - L - R), H - B - f(y, self.y0, self.y1, self.ylog) * (H - T - B)

    def ticks(self, xs, ys):
        for x, t in xs:
            a, _ = self.at(x, self.y0)
            self.items.append(f'<line x1="{a:.2f}" y1="{H - B}" x2="{a:.2f}" y2="{H - B + 5}" stroke="{SOFT}"/><text x="{a:.2f}" y="{H - B + 20}" font-size="12" text-anchor="middle" fill="{INK}">{t}</text>')
        for y, t in ys:
            _, b = self.at(self.x0, y)
            self.items.append(f'<line x1="{L - 5}" y1="{b:.2f}" x2="{L}" y2="{b:.2f}" stroke="{SOFT}"/><text x="{L - 9}" y="{b + 4:.2f}" font-size="12" text-anchor="end" fill="{INK}">{t}</text>')

    def line(self, pts, colour, dash="", width=2):
        """through every point; between two points the direction at each is that of its two neighbours"""
        p = [self.at(x, y) for x, y in pts]
        path = f"M{p[0][0]:.2f},{p[0][1]:.2f}"
        for i in range(len(p) - 1):
            a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
            path += f"C{b[0] + (c[0] - a[0]) / 6:.2f},{b[1] + (c[1] - a[1]) / 6:.2f} {c[0] - (d[0] - b[0]) / 6:.2f},{c[1] - (d[1] - b[1]) / 6:.2f} {c[0]:.2f},{c[1]:.2f}"
        self.items.append(f'<path fill="none" stroke="{colour}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else "") + f' d="{path}"/>')

    def dot(self, x, y, colour, r=3.5, shape="circle"):
        a, b = self.at(x, y)
        self.items.append({"circle": f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r}" fill="{colour}"/>',
                           "square": f'<rect x="{a - r:.2f}" y="{b - r:.2f}" width="{2 * r}" height="{2 * r}" fill="#ffffff" stroke="{colour}" stroke-width="1.5"/>',
                           "diamond": f'<path d="M{a:.2f},{b - 1.5 * r:.2f}l{1.5 * r},{1.5 * r}l{-1.5 * r},{1.5 * r}l{-1.5 * r},{-1.5 * r}z" fill="{colour}"/>'}[shape])

    def bar(self, x, y, e, colour):
        (a, b), (_, c) = self.at(x, y - e), self.at(x, y + e)
        self.items.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{a:.2f}" y2="{c:.2f}" stroke="{colour}" stroke-width="2"/>')

    def word(self, x, y, text, colour=INK, anchor="start"):
        a, b = self.at(x, y)
        self.items.append(f'<text x="{a:.2f}" y="{b:.2f}" font-size="13" text-anchor="{anchor}" fill="{colour}">{text}</text>')

    def save(self, folder, name, *beside):
        """writes the drawing, with others to its right"""
        inside = "\n".join(f'<g transform="translate({i * W} 0)">' + "\n".join(p.items) + "</g>" for i, p in enumerate((self, *beside)))
        w = W * (1 + len(beside))
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" font-family="Helvetica, Arial, sans-serif"><rect width="{w}" height="{H}" fill="#ffffff"/>{inside}</svg>\n')
        return name


def webs(data):
    """the random webs whose diagrams do not add to zero: (closed loops, histories, sum of the diagrams, sum over histories), and the number of the others"""
    head, rows = read(data, "random_webs_each.csv")
    at = {name: i for i, name in enumerate(head)}
    number = lambda r, what: complex(float(r[at[f"{what}, real part"]]), float(r[at[f"{what}, imaginary part"]]))
    some = [(int(r[at["loops"]]), int(r[at["histories"]]), number(r, "sum of the diagrams"), number(r, "sum over histories")) for r in rows if r[at["relative difference"]]]
    return some, len(rows) - len(some)


def figures(data, folder):
    os.makedirs(folder, exist_ok=True)
    out = []

    # cost against chance
    p = Plot("Twice the cost, four times as rare  [Calculated]", "size of the cost J", "chance over (g1 g2)\u00b2", (0.1, 100), (0.0003, 500), True, True)
    p.ticks([(0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")], [(0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")])
    _, rows = read(data, "cost_and_chance_by_angle.csv")
    p.line([(0.1 * 1000 ** (i / 60), 4 / (0.1 * 1000 ** (i / 60)) ** 2) for i in range(61)], SOFT, "4 4", 1)
    for col, colour, word, y, shape in ((1, CREDIT, "turns (size of the cost 0 to 2)", 0.0045, "circle"), (2, DEBT, "boosts (0 and up)", 0.0019, "square"), (3, LIGHT, "trades (2 and up)", 0.0008, "diamond")):
        for r in rows:
            J, c = abs(float(r[col])), float(r[col + 3])
            if 0.1 <= J <= 100:
                p.dot(J, c, colour, 3, shape)
        p.dot(0.135, y * 1.25, colour, 3, shape)
        p.word(0.15, y, word, colour)
    out.append(p.save(folder, "cost_and_chance.svg"))

    # two electrons
    p = Plot("Two polarized electrons: asymmetry by angle, and two instruments on one beam  [Calculated]", "angle in degrees", "asymmetry", (0, 180), (-1, 1.05))
    p.ticks([(a, str(a)) for a in (0, 45, 90, 135, 180)], [(-1, "-1"), (-7 / 9, "-7/9"), (-1 / 3, "-1/3"), (0, "0"), (1, "1")])
    _, rows = read(data, "electrons_by_angle.csv")
    for col, colour, dash in ((1, INK, ""), (2, RED, "6 4"), (3, SOFT, "2 4")):
        p.line([(float(r[0]), float(r[col])) for r in rows], colour, dash)
    _, two = read(data, "two_instruments.csv")
    p.bar(90, -float(two[2][1]), float(two[2][2]), LIGHT)
    p.dot(90, -float(two[2][1]), LIGHT, 3)
    p.word(90, -0.91, "the law, and two instruments on one beam", anchor="middle")
    p.word(90, -0.24, "factor in front left out", RED, "middle")
    p.word(101, 0.9, "plus sign between the readings", SOFT)
    out.append(p.save(folder, "two_electrons.svg"))

    # the 144
    _, rows = read(data, "loop_with_light_144.csv")
    a, b = list(dict.fromkeys(r[1] for r in rows)), list(dict.fromkeys(r[2] for r in rows))
    alive = [r for r in rows if r[3] != "zero"]
    order = lambda books, col: sorted(books, key=lambda x: (x not in {r[col] for r in alive}, x.index("1") > x.index("2"), books.index(x)))
    ra, rb = order(a, 1), order(b, 2)
    p = Plot("", "", "", (0, 1), (0, 1))
    p.items = [f'<text x="40" y="26" font-size="17" fill="{INK}">All 144 histories of the loop with light  [Calculated]</text>']
    for r in rows:
        x, y = 40 + 44 * rb.index(r[2]), 50 + 30 * ra.index(r[1])
        fill = {"zero": "#ececef", "in order": CREDIT, "crossed": DEBT}[r[3]]
        p.items.append(f'<rect x="{x}" y="{y}" width="40" height="26" fill="{fill}"/>' + (f'<path d="M{x + 13},{y + 6}l14,14m0,-14l-14,14" stroke="#ffffff" stroke-width="1.5"/>' if r[3] == "crossed" else ""))
    _, sums = read(data, "loop_with_light_sums.csv")
    for i, (r, colour) in enumerate(zip(sums[:4], (SOFT, CREDIT, DEBT, INK))):
        p.items.append(f'<text x="590" y="{80 + 24 * i}" font-size="14" fill="{colour}">{r[1]} {r[0]}: {r[2]}</text>')
    for i, words in enumerate(("Rows: the 12 books of", "account 1. Columns:", "the 12 books of account 2.", "A cross: the two books", "disagree about which", "exchange came first.")):
        p.items.append(f'<text x="590" y="{190 + 18 * i}" font-size="12" fill="{INK}">{words}</text>')
    out.append(p.save(folder, "loop_with_light.svg"))

    # random webs: the sizes, and beside them the difference of the complex numbers, both from the real and imaginary parts in the table
    some, others = webs(data)
    lo, hi = min(min(abs(d), abs(h)) for _, _, d, h in some) / 2, max(max(abs(d), abs(h)) for _, _, d, h in some) * 2
    p = Plot("Random webs: all histories against all Feynman diagrams  [Calculated]", "size of the sum of all diagrams (Dirac matrices)", "size of the sum over histories", (lo, hi), (lo, hi), True, True)
    powers = [k for k in range(math.ceil(math.log10(lo)), math.floor(math.log10(hi)) + 1) if k % 2 == 0]
    ten = lambda k: f'10<tspan dy="-5" font-size="9">{str(k).replace("-", chr(0x2212))}</tspan>'
    p.ticks([(10.0 ** k, ten(k)) for k in powers], [(10.0 ** k, ten(k)) for k in powers])
    p.line([(lo, lo), (hi, hi)], SOFT, "", 1)
    q = Plot("Relative difference of the complex numbers, phase included  [Calculated]", "number of histories in the web", "|diagrams \u2212 histories| / |diagrams|", (0.7, 2500), (1e-17, 1e-8), True, True)
    q.ticks([(k, str(k)) for k in (1, 10, 100, 1000)], [(10.0 ** k, ten(k)) for k in (-17, -15, -13, -11, -9)])
    q.line([(0.7, 1e-9), (2500, 1e-9)], RED, "6 4")
    q.word(0.8, 1.6e-9, "limit set before the run  [Model input]", RED)
    for loops, n, d, h in some:
        colour, shape = (DEBT, "circle") if loops else (CREDIT, "square")
        p.dot(abs(d), abs(h), colour, 2, shape)
        q.dot(n, max(abs(d - h) / abs(d), 1e-17), colour, 2, shape)
    for plot, x, y in ((p, lo * 3, (hi / 8, hi / 40)), (q, 0.85, (2.2e-10, 6e-11))):
        for (colour, shape, words), height in zip(((DEBT, "circle", "with a closed loop"), (CREDIT, "square", "without")), y):
            plot.dot(x, height, colour, 3, shape)
            plot.word(x * (2 if plot is p else 1.09), height / 1.35, words, colour)
    q.word(2350, 2.5e-17, f"{len(some)} webs. In {others} more both sums are zero; see the table", SOFT, "end")
    out.append(p.save(folder, "random_webs.svg", q))

    # count two and count four
    _, rows = read(data, "count_2_and_4.csv")
    p = Plot("Same cost, more energy: a quantum that counts two or four  [Calculated]", "energy", "chance over (g1 g2)\u00b2 at cost 1", (0.9, 4.5), (1, 3000), True, True)
    p.ticks([(k, str(k)) for k in (1, 2, 3, 4)], [(1, "1"), (10, "10"), (100, "100"), (1000, "1000")])
    for col, colour, dash, shape in ((3, CREDIT, "", "circle"), (4, LIGHT, "7 4", "diamond")):
        p.line([(float(r[0]), float(r[col])) for r in rows], colour, dash)
        for r in rows:
            p.dot(float(r[0]), float(r[col]), colour, 4, shape)
    p.word(2.45, 5.6, "count 2: the same at every energy", CREDIT, "middle")
    p.word(1.95, 150, "count 4: the fourth power of the energy", LIGHT, "end")
    out.append(p.save(folder, "count_two_and_four.svg"))

    # growth
    _, rows = read(data, "growth.csv")
    _, meas = read(data, "growth_measured.csv")
    p = Plot("Growth of g\u00b2, and so of alpha, since 1.81 GeV\u00b2, as a fraction  [Calculated], measured  [Model input]", "Q\u00b2 in GeV\u00b2", "growth", (1.5, 6.5), (0, 0.006))
    p.ticks([(k, str(k)) for k in (2, 3, 4, 5, 6)], [(k / 1000, f"{k / 1000:g}") for k in range(0, 7)])
    p.line([(float(r[0]), float(r[1])) for r in rows], INK)
    p.line([(float(r[0]), float(r[2])) for r in rows], CREDIT, "7 4")
    p.bar(6.07, float(meas[0][1]), float(meas[0][2]), LIGHT)
    p.dot(6.07, float(meas[0][1]), LIGHT, 3)
    p.word(5.9, 0.0044, "measured", LIGHT, "end")
    p.word(4.4, 0.0018, "three leptons with their masses", CREDIT, "end")
    p.word(5.9, 0.0005, "one electron without mass", INK, "end")
    out.append(p.save(folder, "growth.svg"))
    return out


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(f"{len(figures(sys.argv[1], sys.argv[2]))} figures")
