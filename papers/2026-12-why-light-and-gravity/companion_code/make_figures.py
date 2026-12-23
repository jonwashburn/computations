"""Draws plain standalone SVG plots from the regenerated CSV files alone.

    python3 make_figures.py <folder with the CSV files> <folder for the SVG files>

No line is distinguished by colour alone: every curve carries its own dash pattern
and direct label. Standard library only.
"""
from __future__ import annotations

import csv
import math
import os
import sys
from fractions import Fraction

W, H, L, R, T, B = 760, 460, 78, 30, 58, 62
INK, SOFT, HAIR = "#1b1b1f", "#6b6b74", "#e3e3e8"
LIGHT, GRAV, BROKEN, ACCENT = "#0089cc", "#c98f00", "#c93a10", "#e6007e"
EDGE = 'stroke="#ffffff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'


def read(folder, name):
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = [h.split(" [")[0] for h in rows[0]]
    return [dict(zip(head, r)) for r in rows[1:]]


def number(text):
    return float(Fraction(text)) if "/" in text else float(text)


class Plot:
    def __init__(self, title, x, y, xs, ys, xlog=False, ylog=False):
        (self.x0, self.x1), (self.y0, self.y1) = xs, ys
        self.xlog, self.ylog = xlog, ylog
        self.back, self.items = [], [
            f'<text x="{L}" y="28" font-size="16" fill="{INK}">{title}</text>',
            f'<text x="{(L + W - R) / 2}" y="{H - 16}" font-size="13" text-anchor="middle" fill="{SOFT}">{x}</text>',
            f'<text x="20" y="{(T + H - B) / 2}" font-size="13" text-anchor="middle" fill="{SOFT}" transform="rotate(-90 20 {(T + H - B) / 2})">{y}</text>',
        ]

    def at(self, x, y):
        u = math.log(x / self.x0) / math.log(self.x1 / self.x0) if self.xlog else (x - self.x0) / (self.x1 - self.x0)
        v = math.log(y / self.y0) / math.log(self.y1 / self.y0) if self.ylog else (y - self.y0) / (self.y1 - self.y0)
        return L + u * (W - L - R), H - B - v * (H - T - B)

    def ticks(self, xs, ys):
        for x, t in xs:
            a, _ = self.at(x, self.y0)
            self.back.append(f'<line x1="{a:.2f}" y1="{T}" x2="{a:.2f}" y2="{H - B}" stroke="{HAIR}"/><text x="{a:.2f}" y="{H - B + 20}" font-size="12" text-anchor="middle" fill="{SOFT}">{t}</text>')
        for y, t in ys:
            _, b = self.at(self.x0, y)
            self.back.append(f'<line x1="{L}" y1="{b:.2f}" x2="{W - R}" y2="{b:.2f}" stroke="{HAIR}"/><text x="{L - 9}" y="{b + 4:.2f}" font-size="12" text-anchor="end" fill="{SOFT}">{t}</text>')

    def line(self, points, color=INK, dash="", width=2.2):
        p = [self.at(x, y) for x, y in points]
        path = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in p)
        self.items.append(
            f'<path fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="{"butt" if dash else "round"}" clip-path="url(#plot)"'
            + (f' stroke-dasharray="{dash}"' if dash else "") + f' d="{path}"/>'
        )

    def bar(self, x, y, width_px=28, color=INK, dash="", hollow=False):
        a, b = self.at(x, y)
        _, b0 = self.at(x, 0)
        top, h = min(b, b0), abs(b0 - b)
        fill = "#ffffff" if hollow else color
        self.items.append(
            f'<rect x="{a - width_px / 2:.2f}" y="{top:.2f}" width="{width_px:.2f}" height="{max(h, 2):.2f}" fill="{fill}" stroke="{color}" stroke-width="2"'
            + (f' stroke-dasharray="{dash}"' if dash else "") + '/>'
        )

    def dot(self, x, y, color=INK, r=4.5):
        a, b = self.at(x, y)
        self.items.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r}" fill="{color}" stroke="#ffffff" stroke-width="1.8"/>')

    def word(self, x, y, text, anchor="start", dx=0, dy=0, color=INK, size=12):
        a, b = self.at(x, y)
        self.items.append(f'<text x="{a + dx:.2f}" y="{b + dy:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" {EDGE}>{text}</text>')

    def key(self, x, y, text, color=INK, dash="", width=2.2):
        a, b = self.at(x, y)
        self.items.append(
            f'<line x1="{a:.2f}" y1="{b - 4:.2f}" x2="{a + 26:.2f}" y2="{b - 4:.2f}" stroke="{color}" stroke-width="{width}"'
            + (f' stroke-dasharray="{dash}"' if dash else "")
            + f'/><text x="{a + 33:.2f}" y="{b:.2f}" font-size="13" fill="{INK}" {EDGE}>{text}</text>'
        )

    def save(self, folder, name):
        with open(os.path.join(folder, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">'
                f'<clipPath id="plot"><rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}"/></clipPath>'
                f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n'
                + "\n".join(self.back + self.items)
                + "\n</svg>\n"
            )
        return name


def figures(data, folder):
    os.makedirs(folder, exist_ok=True)
    out = []

    # 1. Free strengths on the ladder of counts (4 ends at an angle)
    p = Plot("Free strengths at four deflected ends across counts 0 to 8  [Calculated]", "count n (twice helicity)", "free strengths", (-0.6, 8.6), (0, 4.6))
    p.ticks([(n, str(n)) for n in range(9)], [(k, str(k)) for k in range(5)])
    for r in read(data, "counts_ladder"):
        n = int(r["count"])
        fs = r["free_strengths"]
        if fs == "none":
            p.word(n, 0.35, "odd", "middle", color=SOFT, size=11)
        else:
            v = int(fs)
            if n == 0:
                p.bar(n, v, color=SOFT, dash="5 3", hollow=True)
                p.word(n, v + 0.18, "open (4)", "middle", color=SOFT, size=11)
            elif n == 2:
                p.bar(n, v, color=LIGHT)
                p.word(n, v + 0.18, "light (3)", "middle", color=LIGHT, size=11)
            elif n == 4:
                p.bar(n, v, color=GRAV)
                p.word(n, v + 0.18, "gravity (1)", "middle", color=GRAV, size=11)
            else:
                p.bar(n, 0.04, color=BROKEN)
                p.word(n, 0.25, "0", "middle", color=BROKEN, size=11)
    out.append(p.save(folder, "counts_ladder"))

    # 2. Conservation miss vs deflection angle
    p = Plot("Deflection miss for equal strengths across counts 2, 4, 6 and 8  [Calculated]", "deflection angle (degrees)", "length of (in - out) over length of (in)", (0, 180), (-0.05, 1.35))
    p.ticks([(a, str(a)) for a in range(0, 181, 30)], [(k / 4, f"{k / 4:g}") for k in range(6)])
    rows = read(data, "deflection_curve")
    p.line([(number(r["theta_deg"]), number(r["count 8"])) for r in rows], BROKEN, "7 4", 2.4)
    p.line([(number(r["theta_deg"]), number(r["count 6"])) for r in rows], ACCENT, "", 2.4)
    p.line([(number(r["theta_deg"]), number(r["count 4"])) for r in rows], GRAV, "", 2.6)
    p.line([(number(r["theta_deg"]), number(r["count 2"])) for r in rows], LIGHT, "3 4", 2.0)
    p.key(10, 1.24, "count 8: sqrt(3/2) sin(theta)", BROKEN, "7 4")
    p.key(10, 1.12, "count 6: sin(theta)", ACCENT, "")
    p.key(10, 1.00, "count 2 and count 4: 0 at every angle", GRAV, "")
    out.append(p.save(folder, "deflection_miss"))

    # 3. Tipped strength miss at count 4
    p = Plot("Count 4: miss when one particle's strength is tipped by delta  [Calculated]", "deflection angle (degrees)", "miss in units of energy: 2 |delta| sin(theta/2)", (0, 180), (0, 0.44))
    p.ticks([(a, str(a)) for a in range(0, 181, 30)], [(k / 10, f"{k / 10:g}") for k in range(5)])
    rows = read(data, "equal_strength_tipped_curve")
    for col, label, color, dash, y in (
        ("delta -0.2", "delta = -0.20 (20% weaker)", BROKEN, "", 0.39),
        ("delta 0.05", "delta = +0.05 (5% stronger)", GRAV, "7 4", 0.34),
        ("delta 0.01", "delta = +0.01 (1% stronger)", LIGHT, "2 4", 0.29),
    ):
        p.line([(number(r["theta_deg"]), number(r[col])) for r in rows], color, dash)
        p.key(10, y, label, color, dash)
    out.append(p.save(folder, "tipped_miss"))

    # 4. Shift clause: light decays as 1/(1+z), gravity grows as (2+z)^2/(1+z)
    p = Plot("Shifting momentum by z: light decays, gravity grows  [Calculated]", "1 + z (log scale)", "|weight| (log scale)", (0.8, 1500), (5e-4, 2500), xlog=True, ylog=True)
    p.ticks([(1, "1"), (10, "10"), (100, "100"), (1000, "1000")], [(1e-3, "0.001"), (1e-2, "0.01"), (1e-1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")])
    rows = read(data, "shift_clause_sample")
    pts_l = [(1 + number(r["z"]), abs(number(r["light"]))) for r in rows]
    pts_g = [(1 + number(r["z"]), abs(number(r["gravity"]))) for r in rows]
    p.line(pts_l, LIGHT, "6 4", 2.4)
    p.line(pts_g, GRAV, "", 2.4)
    for x, y in pts_l:
        p.dot(x, y, LIGHT)
    for x, y in pts_g:
        p.dot(x, y, GRAV)
    p.key(1.2, 600, "gravity (count 4): (2 + z)^2 / (1 + z) grows linearly", GRAV, "")
    p.key(1.2, 180, "light (count 2): 1 / (1 + z) vanishes", LIGHT, "6 4")
    out.append(p.save(folder, "shift_growth"))

    # 5. Soft marks across 20 directions on the sky
    p = Plot("Permanent soft marks for histories A and B across 20 sky directions  [Calculated]", "sky direction index", "length of mark", (0.5, 20.5), (0, 6.8))
    p.ticks([(k, str(k)) for k in (1, 5, 10, 15, 20)], [(k, str(k)) for k in range(7)])
    rows = read(data, "marks_sky")
    idx = list(range(1, len(rows) + 1))
    p.line([(i, number(r["push A"])) for i, r in zip(idx, rows)], LIGHT, "", 2.0)
    p.line([(i, number(r["push B"])) for i, r in zip(idx, rows)], ACCENT, "6 4", 2.0)
    p.line([(i, number(r["shift A"])) for i, r in zip(idx, rows)], GRAV, "2 3", 2.2)
    p.line([(i, number(r["shift B"])) for i, r in zip(idx, rows)], BROKEN, "8 3 2 3", 2.2)
    p.key(1.0, 6.4, "light push, history A", LIGHT, "")
    p.key(1.0, 5.9, "light push, history B", ACCENT, "6 4")
    p.key(10.5, 6.4, "gravity shift, history A", GRAV, "2 3")
    p.key(10.5, 5.9, "gravity shift, history B", BROKEN, "8 3 2 3")
    out.append(p.save(folder, "marks_sky"))

    return out


if __name__ == "__main__":
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    names = figures(sys.argv[1], sys.argv[2])
    print(f"{len(names)} SVG files")
