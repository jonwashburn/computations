"""Draws the data figures of the paper as vector PDF files, in the fonts of the paper.

    python3 make_figures.py [--numbers ../../companion_code/published/fixtures.json] [--programs ../../companion_code] [name ...]

Numbers come from fixtures.json of the companion package. The random webs are drawn again by the package's own program and are
kept in random_webs.csv beside this file, so the figure can be drawn without them. Needs matplotlib, numpy and LuaLaTeX.

Colour has one meaning in all figures: blue is a credit, magenta a debt, gold is light. Everything else is ink, and every
difference is also drawn with a line style, a mark or a word.
"""
import argparse
import csv
import json
import math
import os
import sys

import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator, NullFormatter, NullLocator

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "fonts") + "/"
INK, SOFT, HAIR, PALE = "#111111", "#5a5a5a", "#b9b9b9", "#eeeeee"
CREDIT, DEBT, LIGHT = "#0B72B9", "#B8216B", "#B07800"
os.environ["OSFONTDIR"] = FONTS                                 # LuaLaTeX embeds the fonts of the paper from here
WIDTH = 6.22                                                    # the text width of the paper, in inches

plt.rcParams.update({
    "pgf.texsystem": "lualatex", "pgf.rcfonts": False, "text.usetex": False,
    "pgf.preamble": "\n".join([
        r"\makeatletter\@namedef{ver@underscore.sty}{2020/01/01}\makeatother",       # no label has an underscore outside mathematics
        r"\usepackage{amsmath}\usepackage{fontspec,unicode-math}",
        r"\setmainfont{LibertinusSerif-Regular.otf}[Path=%s,BoldFont=LibertinusSerif-Bold.otf,ItalicFont=LibertinusSerif-Italic.otf]" % FONTS,
        r"\setmathfont{LibertinusMath-Regular.otf}[Path=%s]" % FONTS]),
    "font.family": "serif", "font.size": 9.5, "axes.titlesize": 10, "axes.labelsize": 9.5,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 9,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "text.color": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 3, "ytick.major.size": 3,
    "axes.spines.top": False, "axes.spines.right": False, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
    "axes.grid": False, "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white"})


def look_up(numbers, key):
    x = numbers
    for part in key.split("."):
        x = x[int(part)] if isinstance(x, list) else x[part]
    return x["value"] if isinstance(x, dict) and "value" in x else x


def save(fig, name):
    fig.savefig(os.path.join(HERE, name + ".pdf"), metadata={"Creator": None, "Producer": None, "CreationDate": None})
    plt.close(fig)
    print("drawn", name)


def ring(ax, x, y, mark="o", size=6.5, face=INK, edge="white", width=1.2, z=5, **kw):
    """a mark with a white ring, so that it stays readable on a line"""
    ax.plot([x], [y], mark, ms=size + 2 * width, color="white", mec="white", zorder=z - 0.1, **kw)
    ax.plot([x], [y], mark, ms=size, mfc=face, mec=INK, mew=0.9, zorder=z, **kw)


# ------------------------------------------------------------------------------------------------ the line of costs

def fig_cost_line(N):
    fig, (top, low) = plt.subplots(2, 1, figsize=(WIDTH, 4.5), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.25], hspace=0.12))
    lo, hi = -9, 9
    for ax in (top, low):
        ax.axvspan(-2, 0, color=PALE, lw=0, zorder=0)
        ax.axvline(0, color=HAIR, lw=0.7, zorder=1)
        ax.axvline(-2, color=HAIR, lw=0.7, zorder=1)
        ax.set_xlim(lo, hi)
    t, b = np.linspace(lo, -2, 50), np.linspace(0, hi, 50)
    top.plot(t, -t - 2, color=INK, lw=1.6)
    top.plot([-2, 0], [0, 0], color=INK, lw=1.6)
    top.plot(b, b, color=INK, lw=1.6)
    top.set_ylim(-0.6, 9.4)
    top.set_ylabel("price $p$")
    top.set_yticks([0, 2, 4, 6, 8])
    for x, w in ((-5.5, "trades: $p=-J-2$"), (-1, "turns"), (4.5, "boosts: $p=J$")):
        top.text(x, 9.75, w, ha="center", va="baseline")
    top.text(-1, 1.0, "$p=0$", ha="center", va="bottom")
    J = np.concatenate([np.linspace(lo, -0.02, 3000), [np.nan], np.linspace(0.02, hi, 3000)])
    low.semilogy(J, 4 / J ** 2, color=INK, lw=1.6)
    low.set_ylim(0.016, 400)
    low.set_ylabel("relative chance $4/J^2$")
    low.set_xlabel("cost $J$")
    low.set_xticks(range(-8, 9, 2))
    low.set_yticks([0.1, 1, 10, 100])
    low.set_yticklabels(["0.1", "1", "10", "100"])
    low.yaxis.set_minor_locator(NullLocator())
    marks = {"turn": "o", "boost": "s", "trade": "D"}
    for kind, mark in marks.items():
        for angle in (60, 90, 120):
            e = N["exchange"]["at_angle"][f"{kind}_{angle}"]
            j, p, c = (e[k]["value"] for k in ("J", "price", "chance_over_g"))
            size = 5.6 if mark != "D" else 5.0
            ring(top, j, p, mark, size)
            ring(low, j, c, mark, size)
            side = 1 if j < 0 else -1                               # the angle stands under the line
            offset, ha, va = ((7, 1), "left", "center") if kind == "boost" and angle == 60 else ((3 * side, -6), "left" if side > 0 else "right", "top")
            low.annotate(f"${angle}^\\circ$", (j, c), xytext=offset, textcoords="offset points", ha=ha, va=va, color=SOFT, fontsize=8.5)
    # twice the cost, a quarter of the chance: two steps down the line of boosts
    for a in (2, 4):
        x, y = a, 4 / a ** 2
        low.annotate("", (2 * a, y), (a, y), arrowprops=dict(arrowstyle="-", lw=0.8, color=SOFT, shrinkA=4, shrinkB=0))
        low.annotate("", (2 * a, y / 4), (2 * a, y), arrowprops=dict(arrowstyle="-|>", lw=0.8, color=SOFT, shrinkA=0, shrinkB=1, mutation_scale=7))
    low.text(3, 1.2, r"cost $\times 2$", ha="center", va="bottom", color=SOFT, fontsize=8.5)
    low.text(4.15, 0.55, r"chance $\div 4$", ha="left", va="center", color=SOFT, fontsize=8.5)
    low.text(0.3, 230, "cost zero: no deflection", ha="left", va="center", color=SOFT, fontsize=8.5)
    fig.subplots_adjust(left=0.09, right=0.985, top=0.94, bottom=0.1)
    save(fig, "fig_cost_line")


# ------------------------------------------------------------------------------------------------ two polarized electrons

def fig_asymmetry(N):
    c = N["asymmetry"]["curve"]
    fig, ax = plt.subplots(figsize=(WIDTH * 0.92, 3.35))
    th = np.linspace(0, 180, 361)
    co, si = np.cos(np.radians(th)), np.sin(np.radians(th))
    law = -(7 + co ** 2) * si ** 2 / (3 + co ** 2) ** 2
    plain = -si ** 2 / (3 + co ** 2)
    t, u = -(1 - co) / 2, -(1 + co) / 2
    opposite = u ** 4 + t ** 4
    plus = (opposite - (u - t) ** 2) / (opposite + (u - t) ** 2)     # equal hands: (1/t - 1/u)^2, times (t u)^2
    for i, a in enumerate(c["theta_deg"]):                         # the formulas drawn are the numbers of the package
        for curve, name in ((law, "law"), (plain, "no_front"), (plus, "plus")):
            assert abs(np.interp(a, th, curve) - c[name][i]) < 1e-9, (name, a)
    ax.axhline(0, color=HAIR, lw=0.7, zorder=1)
    ax.plot(th, law, color=INK, lw=1.8)
    ax.plot(th, plain, color=INK, lw=1.4, dashes=(5, 2.6))
    ax.plot(th, plus, color=SOFT, lw=1.4, dashes=(1.2, 2.0))
    ax.set_xlim(0, 180)
    ax.set_ylim(-1.02, 1.08)
    ax.set_xticks(range(0, 181, 30))
    ax.set_xticklabels([f"${a}^\\circ$" for a in range(0, 181, 30)])
    ax.set_yticks([-1, -7 / 9, -1 / 3, 0, 1])
    ax.set_yticklabels(["$-1$", r"$-\frac{7}{9}$", r"$-\frac{1}{3}$", "$0$", "$+1$"])
    ax.set_xlabel(r"deflection $\theta$")
    ax.set_ylabel("asymmetry")
    size, error = look_up(N, "asymmetry.laboratory.size"), look_up(N, "asymmetry.laboratory.size_error")
    ax.errorbar([90], [-size], yerr=[error], color=INK, lw=1.2, capsize=0, zorder=4)
    ring(ax, 90, -size, "o", 5.2)
    ax.text(143, -0.60, "the law", ha="left", va="center")
    ax.text(90, -0.16, "without the factor in front", ha="center", va="center")
    ax.text(119, 0.62, "the two readings added", ha="left", va="center", color=SOFT)
    # the neighbourhood of the measured point, enlarged
    z = ax.inset_axes([0.035, 0.60, 0.195, 0.36])
    z.plot(th, law, color=INK, lw=1.6)
    z.errorbar([90], [-size], yerr=[error], color=INK, lw=1.2, capsize=2.5, zorder=4)
    ring(z, 90, -size, "o", 5.2)
    z.set_xlim(80, 100)
    z.set_ylim(-0.795, -0.735)
    z.set_xticks([80, 90, 100])
    z.set_xticklabels([r"$80^\circ$", r"$90^\circ$", r"$100^\circ$"], fontsize=8)
    z.yaxis.tick_right()
    z.set_yticks([-0.78, -0.76, -0.74])
    z.set_yticklabels(["$-0.78$", "$-0.76$", "$-0.74$"], fontsize=8)
    for s in z.spines.values():
        s.set_visible(True)
        s.set_color(HAIR)
    z.tick_params(length=2, color=HAIR)
    ax.annotate("two instruments\non one beam", (90, -size - 0.03), xytext=(45, -0.86), ha="center", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-", lw=0.6, color=SOFT, shrinkA=2, shrinkB=2))
    fig.subplots_adjust(left=0.10, right=0.965, top=0.985, bottom=0.145)
    save(fig, "fig_asymmetry")


# ------------------------------------------------------------------------------------------------ the lit loop

def fig_lit_loop(N):
    d = N["lit_loop"]
    rows, cols = d["picture_rows"], d["picture_columns"]
    fig, ax = plt.subplots(figsize=(WIDTH, 4.0))
    fig.subplots_adjust(left=0.112, right=0.655, top=0.848, bottom=0.004)
    ax.set_xlim(0, 12)
    ax.set_ylim(12, 0)
    ax.set_aspect("equal")
    ax.axis("off")
    for (x, y) in ((3, 0), (0, 3)):                                # the blocks in which the two books disagree
        ax.add_patch(Rectangle((x, y), 3, 3, fc="#dedede", ec="none", zorder=0))
    for k in range(13):
        strong = k in (0, 6, 12)
        ax.plot([0, 12], [k, k], color=SOFT if strong else HAIR, lw=0.8 if strong else 0.35, zorder=1)
        ax.plot([k, k], [0, 12], color=SOFT if strong else HAIR, lw=0.8 if strong else 0.35, zorder=1)
    side = lambda a: 0.98 * abs(a) ** 0.25                          # the area goes as the square root of the size
    cell = WIDTH * (0.655 - 0.112) / 12 * 72                        # points

    def square(x, y, a):
        s = side(a)
        line = min(1.0, 0.24 * s * cell)                            # a thin outline keeps the smallest open squares open
        ax.add_patch(Rectangle((x - s / 2, y - s / 2), s, s, fc=INK if a > 0 else "white", ec=INK, lw=line, zorder=3, clip_on=False))
    total, seen = 0, 0
    for h in d["list"]:
        if h["class"] == "zero":
            continue
        square(cols.index(h["column"]) + 0.5, rows.index(h["row"]) + 0.5, h["weight"])
        total, seen = total + h["weight"], seen + 1
    assert seen == 36 and abs(total - look_up(N, "lit_loop.sum")) < 1e-12
    book = lambda s: "$" + s[1:-1].replace("in", r"\mathrm{in}").replace("out", r"\mathrm{out}").replace("|", r"\,|\,") + "$"
    for i, r in enumerate(rows):
        ax.text(-0.25, i + 0.5, book(d["books_1"][r]), ha="right", va="center", fontsize=8)
    for i, c in enumerate(cols):
        ax.text(i + 0.62, -0.25, book(d["books_2"][c]), ha="left", va="bottom", fontsize=8, rotation=55, rotation_mode="anchor")
    # what the marks mean, and the sums
    X = 13.0
    ax.text(X, 0.45, "amplitude", va="center")
    for k, (a, w) in enumerate(((0.1, r"$+\frac{1}{10}$"), (-0.1, r"$-\frac{1}{10}$"), (0.001, r"$+\frac{1}{1000}$"), (-0.001, r"$-\frac{1}{1000}$"))):
        square(X + 0.35 + 3.2 * (k // 2), 1.6 + 1.25 * (k % 2), a)
        ax.text(X + 1.0 + 3.2 * (k // 2) - 0.25 * (k // 2), 1.6 + 1.25 * (k % 2), w, va="center")
    lines = [(r"white ground", r"the books agree", "in_order", "sum_in_order", r"-\frac{3257}{30184}"),
             (r"grey ground", r"the books disagree", "crossed", "sum_crossed", r"\frac{569}{7546}")]
    y = 4.9
    for ground, words, count, key, shown in lines:
        ax.add_patch(Rectangle((X, y - 0.42), 0.8, 0.8, fc="white" if "white" in ground else "#dedede", ec=HAIR, lw=0.6, clip_on=False))
        ax.text(X + 1.15, y, f"{look_up(N, 'lit_loop.' + count)}: {words}", va="center")
        ax.text(X + 1.15, y + 1.15, f"sum ${shown}$", va="center")
        y += 2.55
    ax.text(X, y, f"{look_up(N, 'lit_loop.zero')} weigh nothing", va="center")
    ax.plot([X, X + 5.6], [y + 0.7, y + 0.7], color=INK, lw=0.7, clip_on=False)
    ax.text(X, y + 1.6, f"all {look_up(N, 'lit_loop.histories')}: sum " + r"$-\frac{981}{30184}$", va="center")
    from fractions import Fraction as F
    assert F(-3257, 30184) + F(569, 7546) == F(-981, 30184)
    for key, v in (("sum_in_order", F(-3257, 30184)), ("sum_crossed", F(569, 7546)), ("sum", F(-981, 30184))):
        assert abs(look_up(N, "lit_loop." + key) - v) < 1e-14
    save(fig, "fig_lit_loop")


# ------------------------------------------------------------------------------------------------ one record, a curve of histories

def fig_curve(N):
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 3.1), gridspec_kw=dict(width_ratios=[1, 1.22], wspace=0.17))
    # the three postings
    a.set_xlim(-0.35, 3.35)
    a.set_ylim(-1.75, 1.95)
    a.axis("off")
    xs = [0, 1, 2, 3]
    a.plot(xs, [0] * 4, color=INK, lw=1.0, zorder=1)
    style = {"x": dict(color=INK, lw=1.5), "y": dict(color=INK, lw=1.5, dashes=(5, 2.6)), "w": dict(color=INK, lw=1.7, dashes=(1.2, 1.9))}

    def arc(x0, x1, h, name):
        s = np.linspace(0, 1, 60)
        X, Y = x0 + (x1 - x0) * s, 4 * h * s * (1 - s)
        a.plot(X, Y, zorder=2, **style[name])
        d = np.array([X[-1] - X[-4], Y[-1] - Y[-4]])
        a.annotate("", (X[-1], Y[-1]), (X[-1] - d[0], Y[-1] - d[1]), arrowprops=dict(arrowstyle="-|>", lw=0, color=INK, mutation_scale=11, shrinkA=0, shrinkB=4), zorder=4)
        a.text((x0 + x1) / 2, h + (0.13 if h > 0 else -0.13), f"${name}$", ha="center", va="bottom" if h > 0 else "top", fontsize=11)
    arc(0, 2, 0.75, "x")
    arc(1, 3, -0.75, "y")
    arc(0, 3, 1.45, "w")
    for x, name, full in ((0, r"l", True), (1, r"m_1", False), (2, r"m_2", False), (3, r"k", True)):
        ring(a, x, 0, "o", 6.8, face=INK if full else "white")
        a.text(x, -0.2 if x != 1 else 0.2, f"${name}$", ha="center", va="top" if x != 1 else "bottom")
    for x, n in ((0.5, 1), (1.5, 2), (2.5, 3)):
        a.plot([x], [0], "|", ms=8, color=INK, mew=1.0)
        a.text(x, -0.17, f"{n}", ha="center", va="top", fontsize=8.5, color=SOFT)
    a.text(1.5, -1.42, "full: entries on record\nopen: middles that nobody recorded", ha="center", va="center", color=SOFT, fontsize=8.5, linespacing=1.15)
    # the amounts along the curve; both axes are bent so that infinity has a place
    squeeze = lambda v: 2 / math.pi * np.arctan(v)
    where = lambda t: 2 / math.pi * np.arctan((t + 7.0) / 9.0)
    fx, fy = (lambda t: -(t + 2) / (t + 10)), (lambda t: -(t + 22) / (t - 6))
    fw = lambda t: -16 * (t + 8) / ((t - 6) * (t + 6))
    for r in N["break_it"]["add_all_histories"]["curve"]["rows"]:   # the formulas are the numbers of the package
        for f, k in ((fx, "x_value"), (fy, "y_value"), (fw, "w_value")):
            if r.get(k) is not None:
                assert abs(f(r["t"]) - r[k]) < 1e-9, (r["t"], k)
    s = np.linspace(-1, 1, 40001)[1:-1]
    t = 9.0 * np.tan(math.pi / 2 * s) - 7.0
    for f, k in ((fx, "x"), (fy, "y"), (fw, "w")):
        v = squeeze(f(t))
        v[np.abs(np.diff(v, prepend=v[0])) > 0.5] = np.nan          # do not join the two sides of a pole
        b.plot(s, v, **style[k])
    b.axhline(0, color=HAIR, lw=0.8, zorder=0)
    b.set_xlim(-1, 1)
    b.set_ylim(-1, 1)
    for sp in b.spines.values():
        sp.set_visible(True)
    b.set_yticks([-1, squeeze(-3), -0.5, 0, 0.5, squeeze(3), 1])
    b.set_yticklabels([r"$-\infty$", "$-3$", "$-1$", "$0$", "$1$", "$3$", r"$\infty$"])
    b.set_xticks([-1, where(-22), where(-8), where(-2), 1])
    b.set_xticklabels([r"$\infty$", "$-22$\n" + r"$\{x,w\}$", "$-8$\n" + r"$\{x,y\}$", "$-2$\n" + r"$\{w,y\}$", r"$\infty$" + "\n" + r"$\{x,y\}$"])
    b.set_xlabel("$t$, a parameter of the curve")
    b.set_ylabel("amount", labelpad=1)
    for tt, full in ((-22, True), (-2, True), (-8, False)):
        ring(b, where(tt), 0, "o", 6.0, face=INK if full else "white")
    for e in (-1, 1):
        ring(b, e, 0, "o", 6.0, face="white", clip_on=False)
    b.text(-0.66, 0.41, "$w$", fontsize=11, ha="center", va="center")
    b.text(-0.90, -0.76, "$x$", fontsize=11, ha="center", va="center")
    b.text(-0.93, -0.26, "$y$", fontsize=11, ha="center", va="center")
    fig.subplots_adjust(left=0.0, right=0.965, top=0.975, bottom=0.215)
    save(fig, "fig_curve")


# ------------------------------------------------------------------------------------------------ a pair that comes and goes

def share(U):
    return -(math.pi ** 2 / 4) * ((U ** 3 / 3 + U) * np.log(np.abs((U + 1) / (U - 1))) - 2 * U * U / 3 + 4 / 3 * np.log(np.abs(U * U - 1)))


def fig_growth(N):
    for v in N["running"]["share"]["values"].values():
        assert abs(share(float(v["U"])) - v["S"]["value"]) < 1e-9
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.85), gridspec_kw=dict(wspace=0.30))
    q = np.logspace(0, 2, 400)
    a.semilogx(q, math.pi ** 2 / 3 * np.log(q ** 2), color="#c4c4c4", lw=4.2, solid_capstyle="butt", zorder=1)
    for E, kw in ((100, dict(lw=1.6)), (10, dict(lw=1.4, dashes=(5, 2.6)))):
        x = q[q < 1.96 * E]
        a.semilogx(x, share(2 * E / x) - share(2.0 * E), color=INK, zorder=3, **kw)
    a.set_xlim(1, 100)
    a.set_ylim(0, 32)
    a.set_xticks([1, 10, 100])
    a.set_xticklabels(["1", "10", "100"])
    a.xaxis.set_minor_formatter(NullFormatter())
    a.set_yticks([0, 10, 20, 30])
    a.set_xlabel("$Q/Q_0$")
    a.set_ylabel(r"$S(2E/Q)-S(2E/Q_0)$")
    a.text(12.5, 21.6, "$E=10\\,Q_0$", ha="right", va="center")
    a.text(40, 22.3, "$E=100\\,Q_0$", ha="left", va="center")
    a.annotate(r"$\frac{\pi^2}{3}\ln\frac{Q^2}{Q_0^2}$", (9.5, math.pi ** 2 / 3 * math.log(9.5 ** 2) - 0.4), xytext=(24, 7.0), ha="center", va="center",
               arrowprops=dict(arrowstyle="-", lw=0.6, color=SOFT, shrinkA=1, shrinkB=2))
    # what is measured
    lo, hi = look_up(N, "running.measured.Q2_low"), look_up(N, "running.measured.Q2_high")
    alpha = look_up(N, "strength.alpha")
    q2 = np.linspace(lo, hi, 200)

    def lepton(m, s):
        r = 4 * m * m / s
        k = np.sqrt(1 + r)
        return alpha / (3 * math.pi) * (-5 / 3 + r + (1 - r / 2) * k * np.log((k + 1) ** 2 / r))
    masses = [v["value"] for v in N["running"]["lepton_masses_GeV"].values()]
    three = sum(lepton(m, q2) - lepton(m, lo) for m in masses)
    one = alpha / (3 * math.pi) * np.log(q2 / lo)
    assert abs(three[-1] - look_up(N, "running.leptons_with_mass")) < 1e-12 and abs(one[-1] - look_up(N, "running.electron_without_mass")) < 1e-12
    b.plot(q2, 1000 * one, color=INK, lw=1.6)
    b.plot(q2, 1000 * three, color=INK, lw=1.4, dashes=(5, 2.6))
    m, e = look_up(N, "running.measured.change"), look_up(N, "running.measured.change_error")
    b.errorbar([hi], [1000 * m], yerr=[1000 * e], color=INK, lw=1.2, capsize=3, zorder=4)
    ring(b, hi, 1000 * m, "o", 6.0)
    ring(b, hi - 0.17, 1000 * look_up(N, "running.measured.standard_model"), "D", 4.6, face="white")
    b.set_xlim(1.7, 6.35)
    b.set_ylim(0, 5.6)
    b.set_xticks([2, 3, 4, 5, 6])
    b.set_yticks([0, 1, 2, 3, 4, 5])
    b.set_xlabel(r"$Q^2$ in $\mathrm{GeV}^2$")
    b.set_ylabel(r"change of $g^2$, in $10^{-3}$")
    b.text(6.1, 0.27, "one electron without mass", ha="right", va="center")
    b.text(4.5, 1.95, "three leptons with masses", ha="right", va="center")
    b.text(5.72, 4.02, "measured", ha="right", va="center")
    b.text(5.62, 4.78, "standard value", ha="right", va="center")
    fig.subplots_adjust(left=0.085, right=0.99, top=0.97, bottom=0.17)
    save(fig, "fig_growth")


# ------------------------------------------------------------------------------------------------ random webs

def random_webs(programs):
    """(with a loop, histories, size of the diagrams, size of the sum over histories, relative miss) of every web"""
    path = os.path.join(HERE, "random_webs.csv")
    if programs:
        sys.dont_write_bytecode = True
        sys.path.insert(0, programs)
        import web_check
        from build_fixtures import REAL_WEBS, SEED
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["loops", "histories", "size of the diagrams", "size of the sum over histories", "relative miss"])
            for r in web_check.real_batch(SEED, REAL_WEBS):
                if r["miss"] is not None:
                    w.writerow([r["loops"], r["histories"], f"{abs(r['book']):.9g}", f"{abs(r['law']):.9g}", f"{r['miss']:.3g}"])
    with open(path, encoding="utf-8", newline="") as f:
        return [[float(x) for x in row] for row in list(csv.reader(f))[1:]]


def fig_webs(N, programs):
    rows = np.array(random_webs(programs))
    assert len(rows) == look_up(N, "webs.real.with_size")
    loop = rows[:, 0] > 0
    bound = look_up(N, "webs.real.bound")
    assert rows[:, 4].max() < bound
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.95), gridspec_kw=dict(wspace=0.30))
    lo, hi = 10.0 ** math.floor(math.log10(rows[:, 2:4].min())), 10.0 ** math.ceil(math.log10(rows[:, 2:4].max()))
    a.plot([lo, hi], [lo, hi], color=HAIR, lw=0.8, zorder=1)
    for ax, x, y in ((a, rows[:, 2], rows[:, 3]), (b, rows[:, 1], rows[:, 4])):
        ax.plot(x[~loop], y[~loop], "o", ms=2.6, mfc="white", mec=INK, mew=0.5, zorder=2)
        ax.plot(x[loop], y[loop], "o", ms=2.4, mfc=INK, mec=INK, mew=0.3, zorder=3, alpha=0.75)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
    a.set_xlim(lo, hi)
    a.set_ylim(lo, hi)
    e = [k for k in range(int(math.log10(lo)), int(math.log10(hi)) + 1) if k % 2 == 0]
    a.set_xticks([10.0 ** k for k in e])
    a.set_yticks([10.0 ** k for k in e])
    a.set_xticklabels([f"$10^{{{k}}}$" for k in e])
    a.set_yticklabels([f"$10^{{{k}}}$" for k in e])
    a.set_xlabel("size of the sum of Feynman diagrams")
    a.set_ylabel("size of the sum over histories")
    b.axhline(bound, color=SOFT, lw=1.2, dashes=(5, 2.6))
    b.text(1.05, bound * 1.9, "bound set beforehand", ha="left", va="bottom", color=SOFT)
    b.set_ylim(1e-17, 1e-7)
    b.set_xlim(0.8, 2500)
    b.set_xticks([1, 10, 100, 1000])
    b.set_xticklabels(["1", "10", "100", "1000"])
    k = [-17, -15, -13, -11, -9, -7]
    b.set_yticks([10.0 ** i for i in k])
    b.set_yticklabels([f"$10^{{{i}}}$" for i in k])
    assert rows[:, 4].min() > 1e-17                                # every miss is on the drawing
    b.set_xlabel("histories in the web")
    b.set_ylabel("relative miss")
    a.plot([], [], "o", ms=3.2, mfc=INK, mec=INK, label="with a closed loop")
    a.plot([], [], "o", ms=3.4, mfc="white", mec=INK, mew=0.6, label="without")
    a.legend(loc="upper left", frameon=False, handletextpad=0.1, borderpad=0.0, borderaxespad=0.2)
    fig.subplots_adjust(left=0.09, right=0.99, top=0.975, bottom=0.165)
    save(fig, "fig_webs")


# ------------------------------------------------------------------------------------------------ the second road

def fig_poles(N):
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.85), gridspec_kw=dict(wspace=0.28))
    J = np.concatenate([np.linspace(-4, -1e-3, 2000), [np.nan], np.linspace(1e-3, 4, 2000)])
    H = np.concatenate([np.linspace(-4, 1 - 1e-3, 2000), [np.nan], np.linspace(1 + 1e-3, 4, 2000)])
    a.axhline(0, color=HAIR, lw=0.8, zorder=0)
    a.axvline(0, color=HAIR, lw=0.8, zorder=0)
    a.axvline(1, color=HAIR, lw=0.8, zorder=0, dashes=(5, 2.6))
    a.plot(J, 2 / J, color=INK, lw=1.7)
    a.plot(H, 2 / (H - 1), color=INK, lw=1.4, dashes=(5, 2.6))
    a.set_xlim(-4, 4)
    a.set_ylim(-9, 9)
    a.set_xticks([-4, -2, 0, 1, 2, 4])
    a.set_xticklabels(["$-4$", "$-2$", "$0$", "$J_0$", "$2$", "$4$"])
    a.set_yticks([-8, -4, 0, 4, 8])
    a.set_xlabel("cost $J$")
    a.set_ylabel("amplitude")
    a.text(-0.2, 6.6, "the law, $2/J$:\na quantum\ncan stand", ha="right", va="center", linespacing=1.15)
    a.text(1.95, 6.6, "$2/(J-J_0)$:\nno entry\ncan stand", ha="left", va="center", linespacing=1.15)
    rows = N["count"]["rows"]["rows"]
    s = np.linspace(1, 4, 100)
    b.semilogy(s, 4 + 0 * s, color=INK, lw=1.6)
    b.semilogy(s, 4 * s ** 4, color=INK, lw=1.4, dashes=(5, 2.6))
    for r in rows:
        assert abs(r["count_2"] - 4) < 1e-9 and abs(r["count_4"] - 4 * r["energy"] ** 4) < 1e-9
        ring(b, r["energy"], r["count_4"], "D", 4.8, face="white")
        ring(b, r["energy"], r["count_2"], "o", 5.6)
    b.set_xlim(0.85, 4.25)
    b.set_ylim(1, 2500)
    b.set_xticks([1, 2, 3, 4])
    b.set_yticks([1, 10, 100, 1000])
    b.set_yticklabels(["1", "10", "100", "1000"])
    b.yaxis.set_minor_locator(NullLocator())
    b.set_xlabel(r"energy $\sqrt{s}$")
    b.set_ylabel("chance at the cost $J=-1$")
    b.text(4.12, 6.0, "count two: the same at every energy", ha="right", va="center")
    b.text(2.42, 330, "count four:\nfourth power\nof the energy", ha="right", va="center", linespacing=1.15)
    fig.subplots_adjust(left=0.075, right=0.99, top=0.975, bottom=0.17)
    save(fig, "fig_poles")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--numbers", default=os.path.join(HERE, "..", "..", "companion_code", "published", "fixtures.json"))
    ap.add_argument("--programs", default="", help="folder of the companion package: draws the random webs again")
    ap.add_argument("names", nargs="*")
    o = ap.parse_args()
    with open(o.numbers, encoding="utf-8") as f:
        numbers = json.load(f)
    all_figures = {"cost_line": lambda: fig_cost_line(numbers), "asymmetry": lambda: fig_asymmetry(numbers), "lit_loop": lambda: fig_lit_loop(numbers),
                   "curve": lambda: fig_curve(numbers), "growth": lambda: fig_growth(numbers),
                   "webs": lambda: fig_webs(numbers, os.path.abspath(o.programs) if o.programs else ""), "poles": lambda: fig_poles(numbers)}
    for name in o.names or all_figures:
        all_figures[name]()
