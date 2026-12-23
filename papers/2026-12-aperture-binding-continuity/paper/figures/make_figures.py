"""Draws the vector PDF figures of the paper directly from the companion fixtures, in the fonts of the paper.

    python3 make_figures.py [--numbers ../../companion_code/published/fixtures.json]

Colour has one meaning across all figures:
  inside (#A86A00)  = what the aperture has (share, bound coherence)
  outside (#0B62A8) = what the world outside has
  cutred (#B4311A)  = what is cut, broken, or missing
Every distinction is also carried by line style, mark, or direct label.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "fonts") + "/"
HAS_LOCAL_FONTS = os.path.isfile(os.path.join(FONTS, "LibertinusSerif-Regular.otf"))
INK, SOFT, HAIR, PALE = "#111111", "#555555", "#C4C4C4", "#F4F3EF"
INSIDE, OUTSIDE, CUTRED = "#A86A00", "#0B62A8", "#B4311A"
if HAS_LOCAL_FONTS:
    os.environ["OSFONTDIR"] = FONTS
    FONT_PREAMBLE = [
        r"\setmainfont{LibertinusSerif-Regular.otf}[Path=%s,BoldFont=LibertinusSerif-Bold.otf,ItalicFont=LibertinusSerif-Italic.otf]" % FONTS,
        r"\setmathfont{LibertinusMath-Regular.otf}[Path=%s]" % FONTS,
    ]
else:
    FONT_PREAMBLE = [
        r"\setmainfont{Latin Modern Roman}",
        r"\setmathfont{Latin Modern Math}",
    ]
WIDTH = 6.22  # textwidth of A4 with 26 mm margins, in inches

plt.rcParams.update({
    "pgf.texsystem": "lualatex",
    "pgf.rcfonts": False,
    "text.usetex": False,
    "pgf.preamble": "\n".join([
        r"\makeatletter\@namedef{ver@underscore.sty}{2020/01/01}\makeatother",
        r"\usepackage{amsmath}\usepackage{fontspec,unicode-math}",
        *FONT_PREAMBLE,
    ]),
    "font.family": "serif",
    "font.size": 9.0,
    "axes.titlesize": 9.5,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 7.8,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 3.0,
    "ytick.major.size": 3.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round",
    "axes.grid": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})


def save(fig, name):
    out = os.path.join(HERE, name + ".pdf")
    fig.savefig(out, metadata={"Creator": None, "Producer": None, "CreationDate": None})
    plt.close(fig)
    print("drawn", name)


def ring(ax, x, y, mark="o", size=5.2, face=INSIDE, edge=INK, z=6):
    ax.plot([x], [y], mark, ms=size + 2.2, color="white", mec="white", zorder=z - 0.1)
    ax.plot([x], [y], mark, ms=size, mfc=face, mec=edge, mew=0.85, zorder=z)


# ============================================================================ Figure 1: Two sides and the dial

def fig_aperture_dial(N):
    even = np.array(N["curves"]["even"]["rows"], dtype=float)
    uneven = np.array(N["curves"]["uneven"]["rows"], dtype=float)
    dial = np.array(N["curves"]["dial"]["rows"], dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 3.05), gridspec_kw=dict(wspace=0.35))

    # Left panel: share(A), share(O), uneven sides, and rival (1+V^2)/2
    V = even[:, 0]
    ax1.plot(V, even[:, 1], color=INSIDE, lw=1.7, label=r"$\mathrm{share}(A)$, $p=1/2$")
    ax1.plot(V, even[:, 2], color=OUTSIDE, lw=1.4, ls="--", label=r"$\mathrm{share}(O)$, $p=1/2$")
    ax1.plot(uneven[:, 0], uneven[:, 3], color=INSIDE, lw=1.1, ls=":", label=r"uneven $p=9/10$")
    ax1.plot(uneven[:, 0], uneven[:, 4], color=INK, lw=0.95, ls="-.", label=r"uneven $p=99/100$")
    ax1.plot(V, 0.5 * (1.0 + V ** 2), color=SOFT, lw=0.95, ls=(0, (4, 1.5, 1, 1.2, 1, 1.5)), label=r"rival $(1+V^2)/2$")

    V0 = N["aperture"]["history"]["V"]["value"]
    s0 = N["aperture"]["history"]["after_8"]["share"]["value"]
    ring(ax1, V0, s0, face=INSIDE)
    ax1.annotate(r"$V=1/\sqrt{2}$", (V0, s0), xytext=(2, -20), textcoords="offset points",
                 ha="center", va="top", fontsize=7.6, color=INK,
                 arrowprops=dict(arrowstyle="-", lw=0.6, color=SOFT, shrinkA=1, shrinkB=4))
    ax1.axhline(0.5, color=HAIR, lw=0.6, zorder=0)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(-0.02, 1.05)
    ax1.set_xlabel(r"outside overlap $V$")
    ax1.set_ylabel(r"normalized share")
    ax1.set_title("Two-sided marks ($V_A=0$)", pad=6)
    ax1.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.01, 1.00), handlelength=1.8, labelspacing=0.26)

    # Right panel: dial linear in sin^2 t (share on left y, signature on right y)
    s2 = dial[:, 1]
    sh = dial[:, 2]
    out_sh = dial[:, 3]
    sig = dial[:, 4]

    ax2.plot(s2, sh, color=INSIDE, lw=1.7, label=r"$\mathrm{share}(A)$")
    ax2.plot(s2, out_sh, color=OUTSIDE, lw=1.4, ls="--", label=r"$\mathrm{share}(O)$")
    ax2.plot(s2, sh + out_sh, color=INK, lw=0.9, ls=":", label=r"sum $=1$")

    s2_36 = N["aperture"]["history"]["sin2_t"]["value"]
    sh_36 = N["aperture"]["history"]["after_10"]["share"]["value"]
    sig_36 = N["aperture"]["history"]["after_10"]["signature"]["value"]
    ring(ax2, s2_36, sh_36, face=INSIDE)

    ax2.set_xlim(0, 1)
    ax2.set_ylim(-0.02, 1.08)
    ax2.set_xlabel(r"dial weight $\sin^2 t$")
    ax2.set_ylabel(r"share", color=INSIDE)
    ax2.tick_params(axis="y", colors=INSIDE)
    ax2.set_title(r"The dial ($V=1/\sqrt{2}$)", pad=6)

    ax2r = ax2.twinx()
    ax2r.spines["top"].set_visible(False)
    ax2r.spines["left"].set_visible(False)
    ax2r.spines["right"].set_linewidth(0.6)
    ax2r.spines["right"].set_color(INK)
    ax2r.plot(s2, sig, color=INK, lw=1.35, ls="-.", label=r"signature $\mathcal{B}_{\max}$")
    ring(ax2r, s2_36, sig_36, mark="s", size=4.6, face="white", edge=INK)
    ax2r.set_ylim(2.0, 2.95)
    ax2r.set_ylabel(r"Bell signature $\mathcal{B}_{\max}$", color=INK)
    ax2r.annotate(r"$t=36^\circ$" + "\n" + rf"($\mathcal{{B}}={sig_36:.4f}$)", (s2_36, sig_36),
                  xytext=(-8, -22), textcoords="offset points", ha="center", va="top", fontsize=7.4, color=INK,
                  arrowprops=dict(arrowstyle="-", lw=0.6, color=SOFT, shrinkA=1, shrinkB=4))

    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="center right",
               bbox_to_anchor=(1.00, 0.36), handlelength=1.7, labelspacing=0.26)

    fig.subplots_adjust(left=0.085, right=0.91, top=0.89, bottom=0.17)
    save(fig, "fig_aperture_dial")


# ============================================================================ Figure 2: Silence vs pre-visit chain

def fig_silence(N):
    by_m = np.array(N["aperture"]["silence"]["by_moment"]["rows"], dtype=float)
    by_w = np.array(N["aperture"]["silence"]["by_width"]["rows"], dtype=float)
    dial = np.array(N["curves"]["dial"]["rows"], dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 2.85), gridspec_kw=dict(wspace=0.33))

    # Left: signal bias by moment of far-side swap
    steps = by_m[:, 0]
    sigs = by_m[:, 1]
    colors = [INSIDE if s > 0 else OUTSIDE for s in sigs]
    ax1.bar(steps, sigs, width=0.56, color=colors, edgecolor=INK, linewidth=0.7, zorder=3)
    for x, s in zip(steps, sigs):
        ax1.text(x, s + 0.010, f"{s:.4f}" if s > 0 else "0", ha="center", va="bottom", fontsize=7.5, color=INK)
    ax1.axvline(7.5, color=CUTRED, lw=0.9, ls="--", zorder=2)
    ax1.text(6.0, 0.325, "before visit ends", ha="center", va="top", fontsize=7.6, color=INSIDE)
    ax1.text(7.65, 0.325, "after outsider\nleaves $R$", ha="left", va="top", fontsize=7.6, color=CUTRED)
    ax1.set_xticks(steps)
    ax1.set_xticklabels([f"{int(n)}" for n in steps])
    ax1.set_ylim(0, 0.345)
    ax1.set_xlabel("far-side swap inserted after exchange $n$")
    ax1.set_ylabel(r"aperture signal $2P_{\mathrm{opt}}-1$")
    ax1.set_title(r"Chain versus silence ($V=1/\sqrt{2}$, $t=36^\circ$)", pad=6)

    # Right: far-side reduced-state change vs dial width, overlaid with signature
    s2_w = by_w[:, 1]
    diff_w = by_w[:, 2]
    ax2.plot(s2_w, diff_w, color=OUTSIDE, lw=1.8, marker="o", ms=3.5, mfc="white", mec=OUTSIDE,
             label=r"far-side state shift $\Delta\rho_R$")
    ax2.set_xlim(-0.02, 1.02)
    ax2.set_ylim(-0.03, 0.345)
    ax2.set_xlabel(r"dial weight $\sin^2 t$")
    ax2.set_ylabel(r"max entry change $\Delta\rho_R$", color=OUTSIDE)
    ax2.tick_params(axis="y", colors=OUTSIDE)
    ax2.set_title(r"Zero far-side signal at every width", pad=6)
    ax2.text(0.5, 0.024, r"$\Delta\rho_R = 0$ identically ($<10^{-13}$)", ha="center", va="bottom",
             fontsize=7.6, color=OUTSIDE)

    ax2r = ax2.twinx()
    ax2r.spines["top"].set_visible(False)
    ax2r.spines["left"].set_visible(False)
    ax2r.spines["right"].set_linewidth(0.6)
    ax2r.plot(dial[:, 1], dial[:, 4], color=INK, lw=1.3, ls="--", label=r"Bell signature $\mathcal{B}_{\max}$")
    ax2r.set_ylim(2.0, 2.95)
    ax2r.set_ylabel(r"Bell signature $\mathcal{B}_{\max}$", color=INK)
    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="upper left",
               handlelength=1.8, labelspacing=0.28)

    fig.subplots_adjust(left=0.09, right=0.91, top=0.88, bottom=0.18)
    save(fig, "fig_silence")


# ============================================================================ Figure 3: Binding curves & laminar nesting

def fig_binding(N):
    rows = np.array(N["curves"]["binding"]["rows"], dtype=float)
    ks = rows[:, 0]
    ref_v, emb_v, tri_v = rows[:, 2], rows[:, 3], rows[:, 4]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 3.05), gridspec_kw=dict(width_ratios=[1.12, 1.0], wspace=0.18))

    # Left: closed-form curves vs k with clean direct labels (zero overlap)
    ax1.plot(ks, tri_v, color=INK, lw=1.35, ls=":", marker="^", ms=2.9, markevery=4)
    ax1.plot(ks, ref_v, color=INSIDE, lw=1.75, marker="o", ms=3.1, markevery=4)
    ax1.plot(ks, emb_v, color=OUTSIDE, lw=1.45, ls="--", marker="s", ms=2.7, markevery=4)
    ax1.axhline(1.0 / 12.0, color=SOFT, lw=0.85, ls="-.")
    ax1.plot(ks, np.zeros_like(ks), color=CUTRED, lw=1.6)

    for asym in (1 / 4, 1 / 6, 1 / 8):
        ax1.axhline(asym, color=HAIR, lw=0.55, zorder=0)

    ax1.text(24.0, 0.256, r"$3$-account $k/(4(k+1))\to 1/4$", ha="center", va="bottom", fontsize=7.3, color=INK)
    ax1.text(26.0, 0.174, r"reference $k/(6(k+1))\to 1/6$", ha="center", va="bottom", fontsize=7.3, color=INSIDE)
    ax1.text(27.0, 0.132, r"embedded $k/(8(k+1))\to 1/8$", ha="center", va="bottom", fontsize=7.3, color=OUTSIDE)
    ax1.text(40.5, 1 / 12 + 0.005, r"threshold $\theta=1/12$", ha="right", va="bottom", fontsize=7.3, color=SOFT)
    ax1.text(24.0, 0.011, r"all $5$ matched decoys ($\phi=0$)", ha="center", va="bottom", fontsize=7.3, color=CUTRED)

    ax1.set_xlim(0, 42.0)
    ax1.set_ylim(-0.015, 0.285)
    ax1.set_xlabel(r"horizon parameter $k$ ($m=4k+4$ rounds)")
    ax1.set_ylabel(r"coherence $\phi$")
    ax1.set_title("Matched histories and asymptotes", pad=6)

    # Right: laminar nesting diagram of 9-account embedded history at m=8200
    ax2.set_xlim(-2.15, 2.95)
    ax2.set_ylim(-1.82, 1.48)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title(r"Laminar nesting ($m=8200$)", pad=6)

    # Outer perspective {0..5}
    outer = FancyBboxPatch((-1.92, -1.38), 3.16, 2.52, boxstyle="round,pad=0.06,rounding_size=0.32",
                           facecolor="#FBF6EA", edgecolor=OUTSIDE, lw=1.25, ls="--", zorder=1)
    ax2.add_patch(outer)
    # Inner perspective {0,1,2,3}
    inner = FancyBboxPatch((-1.78, -0.96), 2.16, 1.92, boxstyle="round,pad=0.04,rounding_size=0.26",
                           facecolor="#F4E6C5", edgecolor=INSIDE, lw=1.5, zorder=2)
    ax2.add_patch(inner)

    pos = {
        0: (-0.65, 0.02),
        1: (-1.40, 0.62),
        2: (-1.40, -0.58),
        3: (0.12, 0.02),
        4: (0.86, 0.64),
        5: (0.86, -0.60),
        6: (1.72, 0.02),
        7: (2.42, 0.58),
        8: (2.42, -0.54),
    }
    for a, b, col, lw, ls in (
        (0, 1, INSIDE, 1.4, "-"), (0, 2, INSIDE, 1.4, "-"), (0, 3, INSIDE, 1.6, "-"),
        (3, 4, OUTSIDE, 1.3, "-"), (3, 5, OUTSIDE, 1.3, "-"),
        (3, 6, SOFT, 0.9, ":"), (6, 7, SOFT, 0.9, ":"), (6, 8, SOFT, 0.9, ":"),
    ):
        ax2.plot([pos[a][0], pos[b][0]], [pos[a][1], pos[b][1]], color=col, lw=lw, ls=ls, zorder=3)

    for idx, (x, y) in pos.items():
        face = INSIDE if idx <= 3 else (OUTSIDE if idx <= 5 else "white")
        edge = INK if idx <= 5 else SOFT
        txtcol = "white" if idx <= 5 else SOFT
        c = Circle((x, y), 0.17, facecolor=face, edgecolor=edge, lw=0.9, zorder=5)
        ax2.add_patch(c)
        ax2.text(x, y, str(idx), ha="center", va="center", fontsize=8.0, color=txtcol, zorder=6)

    inner_exact = N["binding"]["ladder"]["k2049"]["inner"]["exact"]
    outer_exact = N["binding"]["ladder"]["k2049"]["outer"]["exact"]
    ax2.text(-0.34, -1.07, rf"inner $\{{\,0,1,2,3\,\}}$: $\phi={inner_exact}$", ha="center", va="top", fontsize=7.1, color=INSIDE)
    ax2.text(-0.34, -1.53, rf"outer $\{{\,0,\dots,5\,\}}$: $\phi={outer_exact}$", ha="center", va="top", fontsize=7.1, color=OUTSIDE)
    ax2.text(2.15, -1.00, "bath\n$\\{6,7,8\\}$\n(excluded)", ha="center", va="top", fontsize=7.3, color=SOFT)

    fig.subplots_adjust(left=0.09, right=0.985, top=0.89, bottom=0.16)
    save(fig, "fig_binding")


# ============================================================================ Figure 4: Six post-cessation histories

def fig_continuity(N):
    T = N["continuity"]["table"]
    order = ["witness", "dead_wire", "parked_outside", "parked_inside", "fetched_back_first", "sent_off_at_the_end"]
    labels = ["Witness", "Dead wire", "Parked outside", "Parked inside", "Fetched back first", "Sent off at end"]

    theta = N["binding"]["theta"]["value"]
    phis = [T[k]["phi"]["value"] for k in order]
    c1 = [int(T[k]["phi"]["value"] > theta) for k in order]
    c2 = [int(T[k]["there_at_the_end"]["value"] == 1) for k in order]
    c3 = [int(T[k]["least_there"]["value"] == 1) for k in order]
    c4 = [1 if T[k]["takes_part"]["text"] == "yes" else 0 for k in order]
    mat = np.array([c1, c2, c3, c4]).T  # 6 x 4

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 2.90), gridspec_kw=dict(width_ratios=[1.15, 1.0], wspace=0.14))
    y = np.arange(len(order))

    # Left: horizontal bars of phi(B_post, fut)
    bar_cols = [INSIDE if k == "witness" else (OUTSIDE if c4[i] else CUTRED) for i, k in enumerate(order)]
    ax1.barh(y, phis, height=0.56, color=bar_cols, edgecolor=INK, lw=0.7, zorder=3)
    ax1.axvline(1.0 / 12.0, color=SOFT, lw=0.9, ls="--", zorder=2)
    ax1.text(1.0 / 12.0 + 0.004, -0.62, r"$\theta=1/12$", ha="left", va="center", fontsize=7.6, color=SOFT)
    for i, k in enumerate(order):
        exact = T[k]["phi"]["exact"]
        ax1.text(phis[i] + 0.005, i, f"${exact}$", ha="left", va="center", fontsize=8.0, color=INK)
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels)
    ax1.set_ylim(5.55, -0.88)
    ax1.set_xlim(0, 0.245)
    ax1.set_xlabel(r"post-cessation score $\phi(B_{\mathrm{post}},\mathrm{Fut})$")
    ax1.set_title("All six clear $\\theta$ ($m=16$)", pad=6)

    # Right: 6 x 4 criterion checklist matrix
    ax2.set_xlim(-0.5, 3.5)
    ax2.set_ylim(5.55, -0.88)
    ax2.set_xticks([0, 1, 2, 3])
    ax2.set_xticklabels([r"\textbf{C1}" + "\nscore", r"\textbf{C2}" + "\nend", r"\textbf{C3}" + "\nretain", r"\textbf{C4}" + "\nwork"], fontsize=8.0)
    ax2.set_yticks([])
    for spine in ("top", "right", "left", "bottom"):
        ax2.spines[spine].set_visible(False)
    ax2.tick_params(length=0)
    ax2.set_title("Four continuity tests", pad=6)

    for i in range(6):
        for j in range(4):
            ok = mat[i, j] == 1
            face = "#F3E5C3" if (ok and i == 0) else ("#E5F0F9" if ok else "#FADFD9")
            edge = INSIDE if (ok and i == 0) else (OUTSIDE if ok else CUTRED)
            txt = "pass" if ok else "fail"
            rect = FancyBboxPatch((j - 0.40, i - 0.30), 0.80, 0.60,
                                  boxstyle="round,pad=0.02,rounding_size=0.08",
                                  facecolor=face, edgecolor=edge, lw=0.85)
            ax2.add_patch(rect)
            ax2.text(j, i, txt, ha="center", va="center", fontsize=7.8, color=INK if ok else CUTRED)

    fig.subplots_adjust(left=0.21, right=0.985, top=0.88, bottom=0.19)
    save(fig, "fig_continuity")


def main():
    root = os.path.dirname(os.path.dirname(HERE))
    default_path = os.path.join(root, "companion_code", "published", "fixtures.json")
    p = argparse.ArgumentParser()
    p.add_argument("--numbers", default=default_path)
    args = p.parse_args()
    with open(args.numbers, encoding="utf-8") as f:
        N = json.load(f)
    fig_aperture_dial(N)
    fig_silence(N)
    fig_binding(N)
    fig_continuity(N)


if __name__ == "__main__":
    main()
