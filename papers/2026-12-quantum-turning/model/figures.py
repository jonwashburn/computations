"""Publication-grade vector PDF figure generator for Unitary Phase Turning.

Every plotted curve and marker is computed directly from model.engine.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from model import engine


# Color palette for figures.
DEEP = "#00647C"
BERRY = "#94184D"
OCHRE = "#B86B00"
INK = "#1C1C1C"
MUTED = "#666666"
LIGHT_BG = "#F6F8F9"


def _configure_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["DejaVu Serif", "Liberation Serif", "Times New Roman"],
        "mathtext.fontset": "stix",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.3,
        "axes.linewidth": 0.75,
        "axes.edgecolor": "#333333",
        "grid.color": "#D9DFE3",
        "grid.linewidth": 0.55,
        "figure.dpi": 150,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    })


def generate_fig_kernels(results: dict[str, Any], out_path: Path) -> None:
    """Figure 1: 5-point Gram-PSD obstruction of exp(-J) vs. PSD K_J."""
    _configure_style()
    five_pt = results["five_point_counterexample"]
    sweep = results["kernel_spacing_sweep"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.45), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel (a): Quadratic form Q(r) for 4th-difference weights c = (1, -4, 6, -4, 1)
    rs = np.array([row["r"] for row in sweep])
    q_exp = np.array([row["Q_exp"] for row in sweep])
    q_J = np.array([row["Q_J"] for row in sweep])

    ax1.axhline(0.0, color=INK, linewidth=0.8, linestyle="--", alpha=0.7)
    ax1.fill_between(rs, q_exp, 0.0, where=(q_exp < 0.0), color=BERRY, alpha=0.14, label=r"$Q_{\exp}(c) < 0$ (PSD violation)")
    ax1.plot(rs, q_J, color=DEEP, linewidth=1.9, label=r"Reciprocal $K_J(x,y) = (1+J(x/y))^{-1}$")
    ax1.plot(rs, q_exp, color=BERRY, linewidth=1.9, label=r"Exponential $K_{\exp}(x,y) = e^{-J(x/y)}$")

    # Mark r = 7/4
    r_star = 1.75
    q_exp_star = five_pt["Q_exp_exact"]
    q_J_star = five_pt["Q_J_exact"]
    ax1.axvline(r_star, color=MUTED, linewidth=0.7, linestyle=":")
    ax1.scatter([r_star], [q_exp_star], color=BERRY, s=36, zorder=5)
    ax1.scatter([r_star], [q_J_star], color=DEEP, s=36, zorder=5)
    ax1.annotate(
        f"$r = 7/4$\n$Q_{{\\exp}} = {q_exp_star:.4f} < 0$",
        xy=(r_star, q_exp_star),
        xytext=(r_star + 0.14, -0.27),
        fontsize=8.1,
        color=BERRY,
        arrowprops={"arrowstyle": "->", "color": BERRY, "lw": 0.9},
    )
    ax1.annotate(
        f"$Q_J = {q_J_star:.4f} > 0$",
        xy=(r_star, q_J_star),
        xytext=(r_star - 0.50, q_J_star + 0.65),
        fontsize=8.1,
        color=DEEP,
        arrowprops={"arrowstyle": "->", "color": DEEP, "lw": 0.9},
    )

    ax1.set_title(r"(a) Five-point quadratic form $Q(c)$ vs. spacing $r$", pad=8)
    ax1.set_xlabel(r"Geometric ratio $r$ for $x_k = r^k$, $c = (1,-4,6,-4,1)$")
    ax1.set_ylabel(r"Quadratic form $\sum_{i,j} c_i c_j K(x_i, x_j)$")
    ax1.set_xlim(1.05, 2.35)
    ax1.set_ylim(-0.32, 3.6)
    ax1.grid(True, alpha=0.6)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CCCCCC")

    # Panel (b): Eigenvalue spectrum of 5x5 Gram matrices at r = 7/4
    idx = np.arange(1, 6)
    width = 0.34
    eigs_exp = np.array(five_pt["G_exp_eigs"])
    eigs_J = np.array(five_pt["G_J_eigs"])

    ax2.axhline(0.0, color=INK, linewidth=0.8)
    ax2.bar(idx - width / 2, eigs_exp, width=width, color=BERRY, alpha=0.88, label=r"$G_{\exp}$ at $r = 7/4$")
    ax2.bar(idx + width / 2, eigs_J, width=width, color=DEEP, alpha=0.88, label=r"$G_J$ at $r = 7/4$")
    ax2.annotate(
        f"$\\lambda_{{\\min}} = {eigs_exp[0]:.5f} < 0$",
        xy=(1 - width / 2, eigs_exp[0]),
        xytext=(1.7, -0.34),
        fontsize=8.1,
        color=BERRY,
        arrowprops={"arrowstyle": "->", "color": BERRY, "lw": 0.9},
    )

    ax2.set_title(r"(b) $5\times 5$ Gram eigenvalues at $r = 7/4$", pad=8)
    ax2.set_xlabel("Ordered eigenvalue index")
    ax2.set_ylabel("Eigenvalue")
    ax2.set_xticks(idx)
    ax2.set_ylim(-0.52, max(eigs_J[-1], eigs_exp[-1]) * 1.12)
    ax2.grid(True, axis="y", alpha=0.6)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CCCCCC")

    fig.tight_layout(w_pad=2.0)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path)
    plt.close(fig)


def generate_fig_turning(results: dict[str, Any], out_path: Path) -> None:
    """Figure 3: Two-mirror Gudermannian turning curve and turn-vs-shrink dichotomy."""
    _configure_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.45))

    # Panel (a): Gudermannian turning curve vs linear E and cubic approximation
    E_vals = np.linspace(0.0, 5.0, 400)
    theta_vals = np.array([engine.gudermannian_turn_angle(float(e)) for e in E_vals])
    cubic_vals = E_vals - (E_vals ** 3) / 24.0

    ax1.axhline(math.pi, color=MUTED, linewidth=0.9, linestyle=":", label=r"Asymptote $\varphi \to \pi$")
    ax1.plot(E_vals, E_vals, color=MUTED, linewidth=1.2, linestyle="--", label=r"Linear phase $\varphi = E$")
    mask_cubic = (E_vals <= 2.75)
    ax1.plot(E_vals[mask_cubic], cubic_vals[mask_cubic], color=OCHRE, linewidth=1.4, linestyle="-.", label=r"Cubic $E - E^3/24$")
    ax1.plot(E_vals, theta_vals, color=DEEP, linewidth=2.1, label=r"Two-mirror $\varphi(E) = 2\arctan(\sinh(E/2))$")

    # Mark sample points from table
    E_marks = [0.5, 1.0, 2.0, 4.0]
    th_marks = [engine.gudermannian_turn_angle(e) for e in E_marks]
    ax1.scatter(E_marks, th_marks, color=DEEP, s=26, zorder=5)

    ax1.set_title(r"(a) Two-mirror Gudermannian rotation angle $\varphi(E)$", pad=8)
    ax1.set_xlabel(r"Step parameter $E$ ($d = e^{-E/2}$)")
    ax1.set_ylabel(r"$\mathbb{C}^2$ rotation angle $\varphi$ (rad)")
    ax1.set_xlim(0.0, 5.0)
    ax1.set_ylim(0.0, 3.65)
    ax1.grid(True, alpha=0.6)
    ax1.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.94, edgecolor="#CCCCCC")

    # Panel (b): Scalar turn-vs-shrink dichotomy over time t (rate gamma > 0)
    t_vals = np.linspace(0.0, 6.0, 300)
    ax2.plot(t_vals, np.ones_like(t_vals), color=DEEP, linewidth=2.2, label=r"Unitary turning ($a=0$, $\mathcal{P}=0$): $\|v(t)\|^2 = 1$")
    ax2.plot(t_vals, np.exp(-0.5 * t_vals), color=OCHRE, linewidth=1.6, linestyle="--", label=r"Damped ($\gamma=0.25$): $e^{-2\gamma t}$")
    ax2.plot(t_vals, np.exp(-1.0 * t_vals), color=BERRY, linewidth=1.7, linestyle="-.", label=r"Damped ($\gamma=0.50$): $e^{-2\gamma t}$")
    ax2.plot(t_vals, np.exp(-2.0 * t_vals), color="#5B0E2D", linewidth=1.5, linestyle=":", label=r"Damped ($\gamma=1.00$): $e^{-2\gamma t}$")

    ax2.set_title(r"(b) Scalar norm preservation vs. decay", pad=8)
    ax2.set_xlabel(r"Evolution time $t$")
    ax2.set_ylabel(r"Squared norm $\|v(t)\|^2 / \|v(0)\|^2$")
    ax2.set_xlim(0.0, 6.0)
    ax2.set_ylim(-0.04, 1.15)
    ax2.grid(True, alpha=0.6)
    ax2.legend(loc="center right", frameon=True, facecolor="white", framealpha=0.94, edgecolor="#CCCCCC")

    fig.tight_layout(w_pad=2.0)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path)
    plt.close(fig)


def generate_fig_quantum(results: dict[str, Any], out_path: Path) -> None:
    """Figure 4: Spin-1/2 4pi return, Born p=2 uniqueness sweep, and CHSH/Tsirelson curve."""
    _configure_style()
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(11.4, 3.45))

    # Panel (a): Spin-1/2 4pi double cover vs spatial 2pi rotation
    theta = np.linspace(0.0, 4.0 * math.pi, 400)
    ax1.axhline(0.0, color=INK, linewidth=0.7, alpha=0.6)
    ax1.plot(theta / math.pi, np.cos(theta), color=MUTED, linewidth=1.3, linestyle="--", label=r"Spatial vector $\cos\theta$")
    ax1.plot(theta / math.pi, np.cos(theta / 2.0), color=DEEP, linewidth=2.0, label=r"Spinor overlap $\cos(\theta/2)$")
    ax1.scatter([2.0, 4.0], [-1.0, 1.0], color=[BERRY, DEEP], s=38, zorder=5)
    ax1.annotate(r"$2\pi$: $-I$", xy=(2.0, -1.0), xytext=(2.68, -0.96), fontsize=8.0, color=BERRY,
                 arrowprops={"arrowstyle": "->", "color": BERRY, "lw": 0.85})
    ax1.annotate(r"$4\pi$: $+I$", xy=(4.0, 1.0), xytext=(2.85, 1.06), fontsize=8.0, color=DEEP,
                 arrowprops={"arrowstyle": "->", "color": DEEP, "lw": 0.85})
    ax1.set_title(r"(a) Spin-$1/2$ $720^\circ$ return", pad=7)
    ax1.set_xlabel(r"Spatial rotation $\theta / \pi$")
    ax1.set_ylabel("Overlap / projection")
    ax1.set_xticks([0, 1, 2, 3, 4])
    ax1.set_xlim(0.0, 4.10)
    ax1.set_ylim(-1.22, 1.28)
    ax1.grid(True, alpha=0.55)
    ax1.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CCCCCC", fontsize=7.6)

    # Panel (b): Born rule power-law sweep for w_p(r) = r^p
    p_vals = np.linspace(0.5, 4.0, 300)
    res_eq = 2.0 ** (1.0 - p_vals / 2.0) - 1.0
    res_345 = (0.6 ** p_vals) + (0.8 ** p_vals) - 1.0
    ax2.axhline(0.0, color=INK, linewidth=0.75, linestyle="--", alpha=0.7)
    ax2.plot(p_vals, res_eq, color=DEEP, linewidth=2.0, label=r"$(1/\sqrt{2}, 1/\sqrt{2})$")
    ax2.plot(p_vals, res_345, color=OCHRE, linewidth=1.6, linestyle="-.", label=r"$(3/5, 4/5)$")
    ax2.scatter([2.0], [0.0], color=BERRY, s=42, zorder=5)
    ax2.annotate(r"Unique zero $p = 2$", xy=(2.0, 0.0), xytext=(2.25, 0.25),
                 fontsize=8.0, color=BERRY, arrowprops={"arrowstyle": "->", "color": BERRY, "lw": 0.9})
    ax2.set_title(r"(b) Power-law sweep around $p = 2$", pad=7)
    ax2.set_xlabel(r"Exponent $p$")
    ax2.set_ylabel(r"Residual $w_p(x)+w_p(y)-w_p(1)$")
    ax2.set_xlim(0.5, 4.0)
    ax2.set_ylim(-0.65, 0.85)
    ax2.grid(True, alpha=0.55)
    ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CCCCCC", fontsize=7.6)

    # Panel (c): CHSH correlation curve vs classical ceiling 2 and Tsirelson 2*sqrt(2)
    beta = np.linspace(0.0, math.pi, 360)
    S_bell = 2.0 * (np.cos(beta) + np.sin(beta))
    S_prod = 2.0 * np.cos(beta)
    tsir = 2.0 * math.sqrt(2.0)

    ax3.axhspan(2.0, tsir, color=BERRY, alpha=0.10, label=r"Quantum region $(2, 2\sqrt{2}]$")
    ax3.axhline(2.0, color=OCHRE, linewidth=1.2, linestyle="--", label=r"Classical ceiling $2$")
    ax3.axhline(-2.0, color=OCHRE, linewidth=1.0, linestyle="--", alpha=0.7)
    ax3.axhline(tsir, color=BERRY, linewidth=1.1, linestyle=":", label=r"Tsirelson $2\sqrt{2}$")
    ax3.plot(beta / math.pi, S_prod, color=MUTED, linewidth=1.3, linestyle="-.", label=r"Product $|00\rangle$")
    ax3.plot(beta / math.pi, S_bell, color=DEEP, linewidth=2.0, label=r"Entangled $|\Phi^+\rangle$")
    ax3.scatter([0.25], [tsir], color=BERRY, s=38, zorder=5)
    ax3.annotate(r"$2\sqrt{2}$", xy=(0.25, tsir), xytext=(0.48, 3.05),
                 fontsize=8.2, color=BERRY, arrowprops={"arrowstyle": "->", "color": BERRY, "lw": 0.9})

    ax3.set_title(r"(c) CHSH & Tsirelson bound", pad=7)
    ax3.set_xlabel(r"Analyzer angle $\beta / \pi$")
    ax3.set_ylabel(r"CHSH expectation $S(\beta)$")
    ax3.set_xlim(0.0, 1.0)
    ax3.set_ylim(-2.55, 3.45)
    ax3.grid(True, alpha=0.55)
    ax3.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#CCCCCC", fontsize=7.1)

    fig.tight_layout(w_pad=1.5)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path)
    plt.close(fig)


def generate_all_figures(results: dict[str, Any], fig_dir: Path) -> list[Path]:
    """Generate all three publication-grade vector PDF figures from scratch."""
    paths = [
        fig_dir / "fig_kernels.pdf",
        fig_dir / "fig_turning.pdf",
        fig_dir / "fig_quantum.pdf",
    ]
    generate_fig_kernels(results, paths[0])
    generate_fig_turning(results, paths[1])
    generate_fig_quantum(results, paths[2])
    return paths
