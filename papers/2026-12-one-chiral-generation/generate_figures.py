"""Generate publication-grade vector PDF figures from exact engine outputs.

Produces:
  - fig2_anomaly_stress_tests.pdf (and .png)
  - fig3_golden_shear_vs_leptons.pdf (and .png)
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager
import numpy as np

from model.engine import build_full_verification_bundle

# House palette matching Exchange Physics papers
DEEP = "#00647C"
BERRY = "#94184D"
SLATE = "#2F3E46"
AMBER = "#A8620C"
MUTED = "#6E7B82"
LIGHT_GRID = "#D9E1E5"
BERRY_BG = "#F8E5ED"
AMBER_BG = "#FBF0DE"
DEEP_BG = "#E5F1F4"
OK_BG = "#F7FAF9"


def _configure_fonts(font_dir: Path | None) -> None:
    family = "DejaVu Serif"
    if font_dir and font_dir.is_dir():
        loaded = False
        for fname in (
            "LibertinusSerif-Regular.otf",
            "LibertinusSerif-Bold.otf",
            "LibertinusSerif-Italic.otf",
            "LibertinusSerif-BoldItalic.otf",
        ):
            fpath = font_dir / fname
            if fpath.is_file():
                font_manager.fontManager.addfont(str(fpath))
                loaded = True
        if loaded:
            family = "Libertinus Serif"

    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": [family, "DejaVu Serif"],
            "mathtext.fontset": "stix",
            "axes.edgecolor": SLATE,
            "axes.linewidth": 0.75,
            "xtick.color": SLATE,
            "ytick.color": SLATE,
            "text.color": "#111111",
            "axes.labelcolor": "#111111",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.08,
        }
    )


def make_figure2_stress_tests(bundle: Dict[str, object], out_dir: Path) -> Path:
    """Figure 2: (a) lambda_c/lambda_w uniqueness curves; (b) 5-anomaly stress-test matrix."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.4, 4.45), gridspec_kw={"width_ratios": [0.96, 1.28]}
    )
    fig.subplots_adjust(wspace=0.20)

    # == Panel (a): Continuous lambda_c/lambda_w sweep (lambda_w = 1/2, r = lambda_c/lambda_w) ==
    r_vals = np.linspace(0.0, 4.0 / 3.0, 400)
    factor = 1.0 - 1.5 * r_vals
    y_grav = 8.0 * factor
    y_col = 6.0 * factor
    y_weak = 4.0 * factor
    y_cubic = factor * (9.0 * r_vals**2 - 6.0 * r_vals + 5.0)

    ax1.axhline(0.0, color=MUTED, linewidth=0.8, linestyle=":", zorder=1)
    ax1.axvline(2.0 / 3.0, color=DEEP, linewidth=0.9, linestyle="--", alpha=0.75, zorder=1)

    ax1.plot(r_vals, y_grav, color=DEEP, lw=2.0, label=r"Gravitational $\sum Y$")
    ax1.plot(r_vals, y_col, color=SLATE, lw=1.6, ls="--", label=r"Mixed color $\sum_{\mathrm{col}} Y$")
    ax1.plot(r_vals, y_weak, color=AMBER, lw=1.6, ls="-.", label=r"Mixed weak $\sum_{\mathrm{dbl}} Y$")
    ax1.plot(r_vals, y_cubic, color=BERRY, lw=2.2, label=r"Cubic $\sum Y^3$")

    ax1.scatter([2.0 / 3.0], [0.0], color=BERRY, edgecolor="white", s=58, linewidth=1.2, zorder=5)
    ax1.annotate(
        r"Unique simultaneous zero" + "\n" + r"$\lambda_c / \lambda_w = 2/3$",
        xy=(2.0 / 3.0, 0.0),
        xytext=(0.74, 4.3),
        fontsize=8.6,
        color=DEEP,
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=DEEP, lw=1.0, connectionstyle="arc3,rad=-0.18"),
        bbox=dict(boxstyle="round,pad=0.28", facecolor=DEEP_BG, edgecolor=DEEP, lw=0.7),
    )

    ax1.set_xlim(0.0, 4.0 / 3.0)
    ax1.set_ylim(-14.0, 9.5)
    ax1.set_xticks([0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0, 4.0 / 3.0])
    ax1.set_xticklabels([r"$0$", r"$1/3$", r"$2/3$", r"$1$", r"$4/3$"], fontsize=9.0)
    ax1.set_xlabel(r"Switch-weight ratio $\lambda_c / \lambda_w$  (fixed $\lambda_w = 1/2$, zero offset)", fontsize=9.4)
    ax1.set_ylabel("Exact anomaly sum on $E_{16}$", fontsize=9.6)
    ax1.set_title("(a) Zero-offset count-linear uniqueness", fontsize=10.2, fontweight="bold", loc="left", pad=8)
    ax1.grid(True, color=LIGHT_GRID, linewidth=0.5, alpha=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower left", frameon=True, facecolor="white", edgecolor=LIGHT_GRID, fontsize=7.9)

    # == Panel (b): Five-anomaly whole-multiplet & non-parity stress-test matrix ==
    ax2.set_axis_off()
    ax2.set_title("(b) Whole-multiplet deletions and non-parity subsets", fontsize=10.2, fontweight="bold", loc="left", pad=8)

    st = bundle["stress_tests"]
    wd = st["whole_multiplet_deletions"]
    nswap = st["nu_R_single_bit_swap_to_10000"]
    fw2 = st["fixed_switch_w2_eq_0"]
    lw2 = st["low_weight_le_2"]
    ce1 = st["counterexample_replace_00000_with_11111"]

    def _fmt_frac(s: str) -> str:
        f = Fraction(s)
        if f == 0:
            return "0"
        sign = "+" if f > 0 else "−"
        f_abs = abs(f)
        if f_abs.denominator == 1:
            return f"{sign}{f_abs.numerator}"
        return f"{sign}{f_abs.numerator}/{f_abs.denominator}"

    def _vals(d: Dict[str, object]) -> List[str]:
        return [
            str(d["gravitational_Y"]),
            str(d["cubic_Y3"]),
            str(d["mixed_color_Y"]),
            str(d["mixed_weak_Y"]),
            str(d["cubic_SU3"]),
            str(d["B_minus_L"]),
        ]

    row_specs = [
        ("Intact $E_{16}$ (16 slots)", ["0", "0", "0", "0", "0", "0"]),
        (r"Delete $Q_L$ (6; Witten odd)", _vals(wd["Q_L"])),
        (r"Delete $u_R^c$ (3 slots)", _vals(wd["u_R^c"])),
        (r"Delete $d_R^c$ (3 slots)", _vals(wd["d_R^c"])),
        (r"Delete $L_L$ (2; Witten odd)", _vals(wd["L_L"])),
        (r"Delete $e_R^c$ (1 slot)", _vals(wd["e_R^c"])),
        (r"Delete $\nu_R^c$ (15 slots)", _vals(wd["nu_R^c"])),
        (r"Swap $\nu_R^c \to 100|00$", _vals(nswap)),
        (r"Fixed $w_2 = 0$ (16)", _vals(fw2)),
        (r"Weight $\leq 2$ (16)", _vals(lw2)),
        (r"Replace $000|00 \to 111|11$", _vals(ce1)),
    ]

    col_headers = [r"$\sum Y$", r"$\sum Y^3$", r"$\sum_{\mathrm{col}} Y$", r"$\sum_{\mathrm{dbl}} Y$", r"$\mathrm{SU}(3)^3$", r"$\sum(B{-}L)$"]
    n_rows = len(row_specs)
    n_cols = len(col_headers)

    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 1.0)

    left_w = 0.37
    col_w = (1.0 - left_w) / n_cols
    header_h = 0.095
    row_h = (1.0 - header_h - 0.015) / n_rows

    ax2.text(0.008, 1.0 - header_h * 0.52, "Configuration", fontsize=8.0, fontweight="bold", va="center", ha="left", color=SLATE)
    for j, ch in enumerate(col_headers):
        x0 = left_w + j * col_w
        ax2.text(x0 + col_w / 2.0, 1.0 - header_h * 0.52, ch, fontsize=7.6, fontweight="bold", va="center", ha="center", color=SLATE)
    ax2.plot([0.0, 1.0], [1.0 - header_h, 1.0 - header_h], color=SLATE, lw=0.9)

    for i, (rlabel, vals) in enumerate(row_specs):
        y_top = 1.0 - header_h - i * row_h
        y_bot = y_top - row_h
        y_mid = 0.5 * (y_top + y_bot)

        ax2.plot([0.0, 1.0], [y_bot, y_bot], color=LIGHT_GRID, lw=0.5)
        ax2.text(0.008, y_mid, rlabel, fontsize=7.4, va="center", ha="left", fontweight="bold" if i == 0 else "normal")

        for j, raw_val in enumerate(vals):
            x0 = left_w + j * col_w
            fval = Fraction(raw_val)
            is_bl_col = (j == 5)
            if fval == 0:
                bg = DEEP_BG if i == 0 else OK_BG
                fg = DEEP if i == 0 else MUTED
                fw = "bold" if i == 0 else "normal"
            else:
                bg = AMBER_BG if is_bl_col else BERRY_BG
                fg = AMBER if is_bl_col else BERRY
                fw = "bold"
            rect = patches.Rectangle(
                (x0 + 0.003, y_bot + 0.003),
                col_w - 0.006,
                row_h - 0.006,
                facecolor=bg,
                edgecolor="none",
            )
            ax2.add_patch(rect)
            ax2.text(x0 + col_w / 2.0, y_mid, _fmt_frac(raw_val), fontsize=7.4, va="center", ha="center", color=fg, fontweight=fw)

    pdf_path = out_dir / "fig2_anomaly_stress_tests.pdf"
    png_path = out_dir / "fig2_anomaly_stress_tests.png"
    fig.savefig(pdf_path)
    fig.savefig(png_path, dpi=220)
    plt.close(fig)
    return pdf_path


def _format_gap_label(data: Dict[str, object]) -> str:
    """Dynamically format percentage and sigma-deviation label from engine outputs."""
    signed_pct = float(data["signed_gap_vs_rung_pct"])
    nearest_n = int(data["nearest_n"])
    sigma_v = float(data["sigma_deviation"])
    direction = "below" if signed_pct < 0 else "above"
    pct_str = f"{signed_pct:+.2f}".replace("-", "−")
    if sigma_v >= 1e5:
        exp_pow = int(np.floor(np.log10(sigma_v)))
        mant = sigma_v / (10.0 ** exp_pow)
        sig_str = rf"{mant:.2f}\times 10^{{{exp_pow}}}\sigma"
    else:
        sig_str = rf"{sigma_v:.0f}\sigma"
    return rf"${pct_str}\%$ {direction} $\varphi^{{{nearest_n}}}$  (${sig_str}$)"


def make_figure3_golden_vs_leptons(bundle: Dict[str, object], out_dir: Path) -> Path:
    """Figure 3: (a) SL(2, Z[i]) discrete price spectrum; (b) PDG 2024 leptons vs phi^n rungs."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.2, 4.35), gridspec_kw={"width_ratios": [1.05, 1.15]}
    )
    fig.subplots_adjust(wspace=0.25)

    # == Panel (a): Continuous J(x) vs discrete SL(2, Z[i]) price spectrum ==
    xs = np.linspace(1.0, 8.2, 400)
    js = 0.5 * (xs + 1.0 / xs) - 1.0

    ax1.axhspan(0.0, 0.5, color=BERRY_BG, alpha=0.55, zorder=0)
    ax1.text(
        5.55,
        0.24,
        r"Forbidden discrete gap ($0 < \mathcal{P} < 1/2$)",
        fontsize=8.2,
        color=BERRY,
        ha="center",
        va="center",
        style="italic",
    )

    ax1.plot(xs, js, color=MUTED, lw=1.4, ls="--", label=r"Continuous $\mathrm{SL}(2,\mathbb{C})$: $\mathcal{P}=J(x)$", zorder=2)

    spec = bundle["gaussian_shear"]["spectrum"]
    occ_x, occ_p, emp_x, emp_p = [], [], [], []
    for row in spec:
        xv = float(row["x_max_sq_singular"])
        pv = float(row["price_float"])
        if row["sl2_count"] > 0:
            occ_x.append(xv)
            occ_p.append(pv)
        else:
            emp_x.append(xv)
            emp_p.append(pv)

    other_x = [x for x, p in zip(occ_x, occ_p) if abs(p - 0.5) > 1e-9]
    other_p = [p for p in occ_p if abs(p - 0.5) > 1e-9]
    ax1.scatter(other_x, other_p, color=DEEP, edgecolor="white", s=54, lw=1.0, zorder=4, label=r"Attained in $\mathrm{SL}(2,\mathbb{Z}[i])$")

    phi_sq = float(bundle["gaussian_shear"]["phi_squared"])
    c_u = spec[0]["sl2_count"]
    c_min = spec[1]["sl2_count"]
    c_7 = spec[5]["sl2_count"]
    ax1.scatter([phi_sq], [0.5], color=BERRY, edgecolor="white", s=78, lw=1.2, zorder=5, label=r"Minimal shear: $x = \varphi^2$, $\mathcal{P} = 1/2$")
    ax1.scatter(emp_x, emp_p, facecolor="white", edgecolor=AMBER, s=62, lw=1.5, ls="--", zorder=5, label=r"Empty gap ($\|M\|_F^2=8$, count $0$)")

    ax1.annotate(
        rf"Unitaries ($Q_8$, {c_u})" + "\n" + r"$x=1,\ \mathcal{P}=0$",
        xy=(1.0, 0.0),
        xytext=(1.22, 0.92),
        fontsize=8.0,
        color=DEEP,
        arrowprops=dict(arrowstyle="->", color=DEEP, lw=0.85),
    )
    ax1.annotate(
        r"Minimal shear $S$" + "\n" + rf"$x=\varphi^2\approx {phi_sq:.3f},\ \sigma_{{\max}}=\varphi$ ({c_min})",
        xy=(phi_sq, 0.5),
        xytext=(4.45, 0.80),
        fontsize=8.1,
        color=BERRY,
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=BERRY, lw=1.0, connectionstyle="arc3,rad=0.12"),
        bbox=dict(boxstyle="round,pad=0.25", facecolor=BERRY_BG, edgecolor=BERRY, lw=0.7),
    )
    ax1.annotate(
        rf"$SS^\dagger$: $x=\varphi^4$ ({c_7})",
        xy=(float(spec[5]["x_max_sq_singular"]), 2.5),
        xytext=(6.10, 1.84),
        fontsize=8.0,
        color=DEEP,
        arrowprops=dict(arrowstyle="->", color=DEEP, lw=0.85),
    )
    ax1.annotate(
        r"Empty gap" + "\n" + r"($\mathcal{P}=3$, count $0$)",
        xy=(emp_x[0], emp_p[0]),
        xytext=(5.45, 2.96),
        fontsize=8.0,
        color=AMBER,
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=0.85),
    )

    ax1.set_xlim(0.8, 8.35)
    ax1.set_ylim(-0.18, 3.35)
    ax1.set_xlabel(r"Larger squared singular value $x = \sigma_{\max}^2$", fontsize=9.8)
    ax1.set_ylabel(r"Exchange price $\mathcal{P}(M) = J(x)$", fontsize=9.8)
    ax1.set_title(r"(a) Discrete $\mathrm{SL}(2,\mathbb{Z}[i])$ price gap", fontsize=10.4, fontweight="bold", loc="left", pad=8)
    ax1.grid(True, color=LIGHT_GRID, linewidth=0.5, alpha=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=LIGHT_GRID, fontsize=7.6)

    # == Panel (b): PDG 2024 charged-lepton ratios vs bracketing integer phi^n rungs (fully dynamic) ==
    lep = bundle["lepton_ladder_falsification"]["ratios"]
    tracks = [
        (r"$m_\tau / m_\mu$", lep["m_tau_over_m_mu"]),
        (r"$m_\mu / m_e$", lep["m_mu_over_m_e"]),
        (r"$m_\tau / m_e$", lep["m_tau_over_m_e"]),
    ]

    y_positions = [2.2, 1.2, 0.2]
    ax2.axvline(0.0, color=DEEP, lw=1.6, zorder=2)
    ax2.axvline(1.0, color=DEEP, lw=1.6, zorder=2)
    ax2.axvspan(0.0, 1.0, color="#FAFBFD", zorder=0)

    for y_pos, (label, data) in zip(y_positions, tracks):
        n_lo = int(data["n_low"])
        n_hi = int(data["n_high"])
        frac = float(data["log_phi"]) - n_lo
        nearest_side = "right" if int(data["nearest_n"]) == n_hi else "left"
        meas_disp = f"{float(data['measured']):.4f}" if float(data["measured"]) < 1000 else f"{float(data['measured']):.2f}"
        gap_text = _format_gap_label(data)

        ax2.plot([0.0, 1.0], [y_pos, y_pos], color=MUTED, lw=1.3, zorder=2)
        ax2.scatter([0.0, 1.0], [y_pos, y_pos], color=DEEP, s=44, zorder=4)

        if nearest_side == "right":
            ax2.plot([frac, 1.0], [y_pos, y_pos], color=BERRY, lw=3.8, alpha=0.65, zorder=3)
            txt_x = 0.48
        else:
            ax2.plot([0.0, frac], [y_pos, y_pos], color=BERRY, lw=3.8, alpha=0.65, zorder=3)
            txt_x = 0.54

        ax2.scatter([frac], [y_pos], marker="D", color=BERRY, edgecolor="white", s=74, lw=1.0, zorder=5)

        ax2.text(
            -0.03,
            y_pos,
            rf"$\varphi^{{{n_lo}}}$" + "\n" + rf"$({float(data['phi_low']):.2f})$",
            fontsize=8.2,
            ha="right",
            va="center",
            color=DEEP,
            fontweight="bold",
        )
        ax2.text(
            1.03,
            y_pos,
            rf"$\varphi^{{{n_hi}}}$" + "\n" + rf"$({float(data['phi_high']):.2f})$",
            fontsize=8.2,
            ha="left",
            va="center",
            color=DEEP,
            fontweight="bold",
        )
        ax2.text(
            0.50,
            y_pos + 0.25,
            rf"{label} = {meas_disp}   ($\log_\varphi R = {float(data['log_phi']):.4f}$)",
            fontsize=8.6,
            ha="center",
            va="bottom",
            color="#111111",
            fontweight="bold",
        )
        ax2.text(
            txt_x,
            y_pos - 0.24,
            gap_text,
            fontsize=8.1,
            ha="center",
            va="top",
            color=BERRY,
            bbox=dict(boxstyle="round,pad=0.2", facecolor=BERRY_BG, edgecolor="none"),
        )

    ax2.set_xlim(-0.26, 1.26)
    ax2.set_ylim(-0.35, 2.85)
    ax2.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax2.set_xticklabels([r"$n_{\mathrm{low}}$", r"$+0.25$", r"$+0.50$", r"$+0.75$", r"$n_{\mathrm{high}}$"], fontsize=8.8)
    ax2.set_yticks([])
    ax2.set_xlabel(r"Fractional rung position $\log_\varphi(R) - n_{\mathrm{low}}$ (PDG 2024)", fontsize=9.8)
    ax2.set_title(r"(b) Bare $\varphi^n$ lepton ladders fail", fontsize=10.4, fontweight="bold", loc="left", pad=8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_visible(False)

    pdf_path = out_dir / "fig3_golden_shear_vs_leptons.pdf"
    png_path = out_dir / "fig3_golden_shear_vs_leptons.png"
    fig.savefig(pdf_path)
    fig.savefig(png_path, dpi=220)
    plt.close(fig)
    return pdf_path


def generate_all_figures(out_dir: Path, font_dir: Path | None = None) -> List[Path]:
    """Regenerate both companion/paper figures cleanly from exact engine outputs."""
    out_dir.mkdir(parents=True, exist_ok=True)
    _configure_fonts(font_dir)
    bundle = build_full_verification_bundle()
    p2 = make_figure2_stress_tests(bundle, out_dir)
    p3 = make_figure3_golden_vs_leptons(bundle, out_dir)
    return [p2, p3]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Refusing to run with -O / PYTHONOPTIMIZE.")
    root = Path(__file__).resolve().parent
    default_fonts = root.parent / "paper" / "fonts"
    out = root / "outputs" / "figures"
    paths = generate_all_figures(out, default_fonts if default_fonts.is_dir() else None)
    for p in paths:
        print(f"Generated: {p}")
