"""Draws plain standalone companion figures as SVG files from the CSV tables plus explicit analytic reference overlays.

    python3 make_figures.py <folder with the CSV files> <folder for the SVG files>

Plotted data curves and bars are read from the generated CSV tables, while selected panels also draw
analytic reference overlays (the constant sum = 1 line, classical ceiling 2 and Tsirelson ceiling 2 sqrt(2),
early-act signal curve sin^2 t sqrt(1 - V^2) and zero-signal baseline, threshold theta = 1/12, and decoy
baseline 0). Colour carries one meaning: warm ochre for the aperture / unified binding, blue for the outside
world, red-orange for cut or failed cases, dark ink for totals and zeros. No element relies on colour alone:
every curve uses a distinct dash style and direct label. Standard library only.
"""
from __future__ import annotations

import csv
import math
import os
import sys
from fractions import Fraction

W, H, L, R, T, B = 760, 460, 82, 32, 58, 62
INK, SOFT, HAIR = "#1b1b1f", "#5e5e68", "#e3e3e8"
APERTURE, OUTSIDE, BROKEN, PASS = "#c98f00", "#0089cc", "#d23c0a", "#1f8a52"
EDGE = 'stroke="#ffffff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'


def read(folder, name):
    """rows as dictionaries, headings without their provenance tag"""
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = [h.split(" [")[0] for h in rows[0]]
    return [dict(zip(head, r)) for r in rows[1:]]


def number(text):
    return float(Fraction(text)) if "/" in text else float(text)


class Plot:
    def __init__(self, title, x, y, xs, ys):
        (self.x0, self.x1), (self.y0, self.y1) = xs, ys
        self.back = []
        self.items = [
            f'<text x="{L}" y="28" font-size="16" font-weight="600" fill="{INK}">{title}</text>',
            f'<text x="{(L + W - R) / 2}" y="{H - 16}" font-size="13" text-anchor="middle" fill="{SOFT}">{x}</text>',
            f'<text x="22" y="{(T + H - B) / 2}" font-size="13" text-anchor="middle" fill="{SOFT}" transform="rotate(-90 22 {(T + H - B) / 2})">{y}</text>',
        ]

    def at(self, x, y):
        u = (x - self.x0) / (self.x1 - self.x0)
        v = (y - self.y0) / (self.y1 - self.y0)
        return L + u * (W - L - R), H - B - v * (H - T - B)

    def ticks(self, xs, ys):
        for x, label in xs:
            a, _ = self.at(x, self.y0)
            self.back.append(
                f'<line x1="{a:.2f}" y1="{T}" x2="{a:.2f}" y2="{H - B}" stroke="{HAIR}"/>'
                f'<text x="{a:.2f}" y="{H - B + 20}" font-size="12" text-anchor="middle" fill="{SOFT}">{label}</text>'
            )
        for y, label in ys:
            _, b = self.at(self.x0, y)
            self.back.append(
                f'<line x1="{L}" y1="{b:.2f}" x2="{W - R}" y2="{b:.2f}" stroke="{HAIR}"/>'
                f'<text x="{L - 10}" y="{b + 4:.2f}" font-size="12" text-anchor="end" fill="{SOFT}">{label}</text>'
            )
        self.back.append(f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" fill="none" stroke="{SOFT}" stroke-width="1"/>')

    def line(self, points, color=INK, dash="", width=2.2):
        p = [self.at(x, y) for x, y in points]
        path = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in p)
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<path fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"'
            f' stroke-linecap="{"butt" if dash else "round"}" clip-path="url(#plot)"{dash_attr} d="{path}"/>'
        )

    def dot(self, x, y, color=INK, r=4.5):
        a, b = self.at(x, y)
        self.items.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r}" fill="{color}" stroke="#ffffff" stroke-width="2"/>')

    def word(self, x, y, label, anchor="start", dx=0, dy=0, color=INK, size=12):
        a, b = self.at(x, y)
        self.items.append(f'<text x="{a + dx:.2f}" y="{b + dy:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" {EDGE}>{label}</text>')

    def key(self, x, y, label, color=INK, dash="", width=2.2):
        a, b = self.at(x, y)
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{a:.2f}" y1="{b - 4:.2f}" x2="{a + 26:.2f}" y2="{b - 4:.2f}" stroke="{color}" stroke-width="{width}"{dash_attr}/>'
            f'<text x="{a + 33:.2f}" y="{b:.2f}" font-size="12.5" fill="{INK}" {EDGE}>{label}</text>'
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

    # 1. Even sides: double-entry shares
    even = read(data, "curve_even")
    p = Plot("Double-entry share on two even sides  [Calculated]", "outside likeness V", "share of the thing", (0, 1), (0, 1.05))
    p.ticks([(k / 5, f"{k / 5:.1f}") for k in range(6)], [(k / 5, f"{k / 5:.1f}") for k in range(6)])
    p.line([(0, 1), (1, 1)], INK, "2 4", 1.8)
    p.line([(number(r["V"]), number(r["share"])) for r in even], APERTURE, "", 2.6)
    p.line([(number(r["V"]), number(r["outside"])) for r in even], OUTSIDE, "7 4", 2.4)
    p.key(0.05, 0.94, "sum: share(aperture) + share(outside) = 1", INK, "2 4", 1.8)
    p.key(0.05, 0.85, "aperture share: 1 - H((1 + V)/2)/2", APERTURE, "", 2.6)
    p.key(0.05, 0.76, "outside share: H((1 + V)/2)/2", OUTSIDE, "7 4", 2.4)
    out.append(p.save(folder, "aperture_even"))

    # 2. CHSH signature vs V
    p = Plot("Best Bell signature on two even sides  [Calculated]", "outside likeness V", "CHSH signature", (0, 1), (1.9, 2.95))
    p.ticks([(k / 5, f"{k / 5:.1f}") for k in range(6)], [(2.0, "2.0"), (2.2, "2.2"), (2.4, "2.4"), (2.6, "2.6"), (2.8, "2.8")])
    p.line([(0, 2.0), (1, 2.0)], SOFT, "2 4", 1.5)
    p.line([(0, 2 * math.sqrt(2)), (1, 2 * math.sqrt(2))], SOFT, "6 4", 1.5)
    p.line([(number(r["V"]), number(r["signature"])) for r in even], APERTURE, "", 2.6)
    p.word(0.03, 2.03, "classical ceiling = 2", color=SOFT)
    p.word(0.03, 2 * math.sqrt(2) + 0.03, "Tsirelson ceiling = 2 sqrt(2)", color=SOFT)
    p.key(0.42, 2.18, "signature = 2 sqrt(1 + V^2)", APERTURE, "", 2.6)
    out.append(p.save(folder, "aperture_signature"))

    # 3. Uneven sides
    un = read(data, "curve_uneven")
    p = Plot("Uneven sides: share = 1 - H(L)/(2 H(p))  [Calculated]", "outside likeness V", "aperture share", (0, 1), (0.48, 1.02))
    p.ticks([(k / 5, f"{k / 5:.1f}") for k in range(6)], [(0.5 + k / 10, f"{0.5 + k / 10:.1f}") for k in range(6)])
    styles = [
        ("p_1_2", "p = 1/2 (even)", INK, "", 2.4),
        ("p_7_10", "p = 7/10", OUTSIDE, "8 4", 2.0),
        ("p_9_10", "p = 9/10", APERTURE, "4 3", 2.2),
        ("p_99_100", "p = 99/100", BROKEN, "2 3", 2.2),
    ]
    for idx, (col, label, color, dash, width) in enumerate(styles):
        p.line([(number(r["V"]), number(r[col])) for r in un], color, dash, width)
        p.key(0.05, 0.96 - idx * 0.055, label, color, dash, width)
    out.append(p.save(folder, "aperture_uneven"))

    # 4. Turning dial and signal contrast
    dl = read(data, "curve_dial")
    p = Plot("The turning dial at V = 1/sqrt(2): linear in sin^2 t  [Calculated]", "sin^2 t (fraction handed to aperture)", "share and earlier/later signal", (0, 1), (0, 1.05))
    p.ticks([(k / 5, f"{k / 5:.1f}") for k in range(6)], [(k / 5, f"{k / 5:.1f}") for k in range(6)])
    p.line([(number(r["sin2_t"]), number(r["share"])) for r in dl], APERTURE, "", 2.6)
    p.line([(number(r["sin2_t"]), number(r["outside"])) for r in dl], OUTSIDE, "7 4", 2.2)
    p.line([(0, 0), (1, 0)], INK, "", 2.4)
    p.line([(number(r["sin2_t"]), number(r["sin2_t"]) * math.sqrt(0.5)) for r in dl], BROKEN, "3 3", 2.0)
    r36 = next(r for r in dl if number(r["t_degrees"]) == 36.0)
    s36 = number(r36["sin2_t"])
    p.dot(s36, number(r36["share"]), APERTURE)
    p.dot(s36, s36 * math.sqrt(0.5), BROKEN)
    p.dot(s36, 0.0, INK)
    p.key(0.04, 0.96, "aperture share: cos^2 t share(0) + sin^2 t", APERTURE, "", 2.6)
    p.key(0.04, 0.88, "outside share: cos^2 t outside(0)", OUTSIDE, "7 4", 2.2)
    p.key(0.04, 0.80, "signal of act BEFORE visit: sin^2 t sqrt(1 - V^2)", BROKEN, "3 3", 2.0)
    p.key(0.04, 0.72, "signal of act AFTER visit: 0 at every width", INK, "", 2.4)
    out.append(p.save(folder, "aperture_dial"))

    # 5. Binding score across k
    bd = read(data, "curve_binding")
    p = Plot("Binding score phi vs length parameter k  [Calculated]", "k (rounds m = 4k + 4)", "coherence phi", (0, 42), (-0.01, 0.27))
    p.ticks([(k, str(k)) for k in (1, 10, 20, 30, 40)], [(k / 20, f"{k / 20:.2f}") for k in range(6)])
    p.line([(0, 1 / 12), (42, 1 / 12)], SOFT, "2 4", 1.6)
    p.line([(number(r["k"]), number(r["three_accounts"])) for r in bd], OUTSIDE, "7 4", 2.2)
    p.line([(number(r["k"]), number(r["reference"])) for r in bd], APERTURE, "", 2.6)
    p.line([(number(r["k"]), number(r["embedded"])) for r in bd], PASS, "4 3", 2.2)
    p.line([(1, 0), (41, 0)], BROKEN, "", 2.4)
    p.key(15, 0.255, "three accounts: k / (4(k + 1)) -> 1/4", OUTSIDE, "7 4", 2.2)
    p.key(15, 0.232, "six-account unified web: k / (6(k + 1)) -> 1/6", APERTURE, "", 2.6)
    p.key(15, 0.209, "embedded in bath: k / (8(k + 1)) -> 1/8", PASS, "4 3", 2.2)
    p.key(15, 0.105, "threshold theta = 1/12 (setting)", SOFT, "2 4", 1.6)
    p.key(15, 0.028, "five matched decoys (split, lockstep, one-way, feed-forward, drive): 0", BROKEN, "", 2.4)
    out.append(p.save(folder, "binding_coherence"))

    # 6. Continuity cases bar chart
    ct = read(data, "continuity_cases")
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="32" y="34" font-size="16" font-weight="600" fill="{INK}">Continuity cases after local silence, 16 rounds  [Calculated]</text>',
        f'<text x="32" y="54" font-size="12" fill="{SOFT}">Columns: phi score, handed over, stayed throughout, back at end, met in scored rounds, takes part</text>',
    ]
    cols = [("Case", 32), ("phi", 220), ("Handed", 315), ("Stayed", 400), ("At end", 485), ("Met", 565), ("Takes part", 640)]
    for label, x in cols:
        svg.append(f'<text x="{x}" y="86" font-size="12.5" font-weight="600" fill="{INK}">{label}</text>')
    svg.append(f'<line x1="32" y1="95" x2="{W - 32}" y2="95" stroke="{SOFT}" stroke-width="1"/>')
    for idx, r in enumerate(ct):
        y = 132 + idx * 52
        yes = r["takes_part"] == "yes"
        phi_val = number(r["phi"])
        svg.append(f'<text x="32" y="{y}" font-size="12.5" fill="{INK}">{r["case"].replace("_", " ")}</text>')
        bar_w = max(4.0, phi_val / 0.25 * 72.0)
        svg.append(f'<rect x="220" y="{y - 12}" width="{bar_w:.1f}" height="14" fill="{PASS if yes else APERTURE}" rx="2"/>')
        svg.append(f'<text x="{225 + bar_w:.1f}" y="{y}" font-size="11.5" fill="{INK}">{r["phi"]}</text>')
        for col_name, x in (("handed_over", 315), ("least_there", 400), ("there_at_the_end", 485), ("met_in_scored_rounds", 565)):
            v = number(r[col_name])
            fill = PASS if v >= 1 else BROKEN
            svg.append(f'<circle cx="{x + 16}" cy="{y - 5}" r="7" fill="{fill}"/>')
            svg.append(f'<text x="{x + 30}" y="{y}" font-size="12" fill="{INK}">{"1" if v >= 1 else "0"}</text>')
        badge_fill = PASS if yes else BROKEN
        svg.append(f'<rect x="640" y="{y - 15}" width="64" height="20" rx="10" fill="{badge_fill}"/>')
        svg.append(f'<text x="672" y="{y - 1}" font-size="12" font-weight="600" text-anchor="middle" fill="#ffffff">{r["takes_part"].upper()}</text>')
        svg.append(f'<line x1="32" y1="{y + 20}" x2="{W - 32}" y2="{y + 20}" stroke="{HAIR}" stroke-width="1"/>')
    svg.append("</svg>\n")
    with open(os.path.join(folder, "continuity_cases.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    out.append("continuity_cases")

    return out


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(f"{len(figures(sys.argv[1], sys.argv[2]))} figures")
