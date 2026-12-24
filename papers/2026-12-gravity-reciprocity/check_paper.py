"""Lockstep verification comparing regenerated CSV tables and key formulas against the six LaTeX manuscripts."""
import csv
import hashlib
import io
import os
import re
import sys
from pathlib import Path

assert __debug__ and not sys.flags.optimize and not os.environ.get("PYTHONOPTIMIZE"), "Run without -O."

ROOT = Path(__file__).resolve().parent

from verify_part1 import calculate_part1
from verify_part2 import calculate_part2


def calculate_all() -> dict[str, list[dict]]:
    tables = {}
    t1 = calculate_part1()
    t2 = calculate_part2()
    overlap = set(t1) & set(t2)
    assert not overlap, f"Overlapping table names: {overlap}"
    tables.update(t1)
    tables.update(t2)
    assert len(tables) == 21, f"Expected 21 tables, got {len(tables)}"
    for name, rows in tables.items():
        assert rows, f"Empty table: {name}"
        for row in rows:
            assert "provenance" in row, f"Missing provenance tag in {name}"
            assert row["provenance"] in (
                "[Calculated]",
                "[Model input / derived bound]",
                "[Assumed]",
                "[Estimated]",
            ), f"Invalid provenance tag in {name}: {row['provenance']}"
    return tables


def csv_bytes(rows: list[dict]) -> bytes:
    buf = io.StringIO()
    fields = list(rows[0].keys())
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow(row)
    return buf.getvalue().encode("utf-8")


def check_tex_lockstep(papers_root: Path, tables: dict[str, list[dict]]) -> int:
    """Verify key numbers, fractions, matrices, and equations directly in each main.tex."""
    checks = 0

    def must(text: str, needle: str, label: str) -> None:
        nonlocal checks
        if needle not in text:
            raise AssertionError(f"Lockstep mismatch ({label}): expected {needle!r}")
        checks += 1

    # Paper 1: Two Pressure Tests for the Sign of Gravity
    t1 = (papers_root / "TwoPressureTestsForGravity/main.tex").read_text(encoding="utf-8")
    for row in tables["paper1_table1_preparations"]:
        # Each rational energy and stress value appears in Table 1
        must(t1, str(row["count"]), "p1-count")
        must(t1, str(row["energy"]), "p1-energy")
    for needle in (
        r"Pair on $x$ & 2 & $5/2$ & $9/10$ & 0\\",
        r"Pair on $y$ & 2 & $5/2$ & 0 & $9/10$\\",
        r"Eight slow groups & 32 & 40 & $36/5$ & $36/5$\\",
        r"Three fast groups and twenty at rest & 32 & 40 & $32/5$ & $32/5$\\",
        r"C=\frac{100}{81}P+\frac{25}{16}D",
        r"L=\frac{100}{81}P-\frac{25}{16}D",
        r"-\frac{\pi^2}{2}R",
        r"\frac{D}{P}=\frac{64}{81}\,\frac{1-\gamma}{1+\gamma}",
        r"G_{\rm N}=A/(8\pi)>0",
    ):
        must(t1, needle, "p1-formula")

    # Paper 2: Nine Light Directions and the Gravitational Wave Equation
    t2 = (papers_root / "NineLightDirections/main.tex").read_text(encoding="utf-8")
    for needle in (
        r"Rank of $D$ & 3 & 2 & 1 & 0\\",
        r"Rank of $L_D$ & 6 & 4 & 3 & 0\\",
        r"Number of independent modes & 0 & 2 & 3 & 6\\",
        r"$(1,0),(0,1)$ & $(1,0,0,\mp1)$",
        r"$(1,\pm1)$ & $(1,\mp1,0,0)$",
        r"$(1,\pm i)$ & $(1,0,\mp1,0)$",
        r"$(1,2)$ & $(5,-4,0,3)$",
        r"$(1,2i)$ & $(5,0,-4,3)$",
        r"$(1,1+i)$ & $(3,-2,-2,1)$",
        r"k_0^2-k_x^2-k_y^2-k_z^2+k_x k_y=0",
        r"G=\frac{1}{16\pi b}",
        r"M(<r)=8\pi r^3/(1+r)^3",
    ):
        must(t2, needle, "p2-formula")
    assert len(tables["paper2_table2_nine_directions"]) == 9
    checks += 1

    # Paper 3: Ten Light Trials for the Linearized Einstein Equation
    t3 = (papers_root / "TenLightTrialsForGravity/main.tex").read_text(encoding="utf-8")
    for row in tables["paper3_table1_ten_trials"]:
        # Format each integer cell as LaTeX minus sign when negative
        def fmt(v) -> str:
            iv = int(str(v))
            return f"$-{-iv}$" if iv < 0 else str(iv)

        line = (
            f"{fmt(row['t'])}&{fmt(row['x'])}&{fmt(row['y'])}&"
            f"{fmt(row['two_n0'])}&{fmt(row['two_nx'])}&{fmt(row['two_ny'])}&{fmt(row['two_nz'])}&"
        )
        must(t3, line, f"p3-row-{row['row']}")
    for needle in (
        r"g^2=-|\tau|^2/4",
        r"\frac{P}{P_0}=|\beta|^6|\tau|^2",
        r"T_s/k_0^2=-\tfrac18 A^2\diag(1,q_v,q_v)",
        r"16ba=A^2",
        r"G^{(1)}_{ab}(h)=\frac{1}{4d}\,T_{ab}",
        r"G^{(1)}_{ij}=\delta_{ij}\nabla^2(\Phi-\Psi)-\partial_i\partial_j(\Phi-\Psi)",
        r"G=1/(32\pi d)",
        r"k_0^2=(1-\delta)|\mathbf k|^2",
    ):
        must(t3, needle, "p3-formula")

    # Paper 4: Five Exchange Responses and Four Tests for Gravity
    t4 = (papers_root / "FiveExchangeResponsesForGravity/main.tex").read_text(encoding="utf-8")
    for needle in (
        r"$T,T,T$ &1&1&1&1&1\\",
        r"$T,T,N$ &0&$1/4$&$1/4$&0&$1/4$\\",
        r"$T,N,T$ &0&$1/4$&0&$1/4$&$1/4$\\",
        r"$N,T,T$ &0&0&$1/4$&$1/4$&$1/4$\\",
        r"$N,M,J$ &0&0&0&0&$1/8$",
        r"\Ein=A+C+D-I-2W=-\det G",
        r"b=-4H(N,M,J)",
        r"2a+4c+3w=0",
        r"(i+a)k^2+(c+d+w)k_0^2",
        r"G_{\rm N}=\frac{1}{16\pi b}",
    ):
        must(t4, needle, "p4-formula")

    # Paper 5: The Sign of Gravity from Cyclic Work
    t5 = (papers_root / "SignOfGravityFromCyclicWork/main.tex").read_text(encoding="utf-8")
    for needle in (
        r"\frac{1}{20b}",
        r"\RN=\frac{1}{16\pi b}",
        r"W_m(A)=\frac{c}{2\prod_j(1+s_j^2)}",
        r"J_{\rm tot}(2,1)=4V(1,1)+k+2(e-d)",
        r"z\le k/4+\delta",
        r"60z",
        r"J(\lambda)=\frac{\lambda+\lambda^{-1}}{2}-1=\frac{|z|^2}{2}",
    ):
        must(t5, needle, "p5-formula")

    # Paper 6: The Wave After the Source Stops
    t6 = (papers_root / "WaveAfterTheSourceStops/main.tex").read_text(encoding="utf-8")
    for needle in (
        r"g(x)=2\e^x-15\e^{2x}+30\e^{3x}-17\e^{4x}",
        r"g'(0^-)=-6",
        r"y(t)=-\frac{c}{10}(3\cos t+\sin t)",
        r"Z_A=\frac{3+\ii}{10},\quad W(A)=\frac{c}{20}",
        r"B[s^n]=(-1)^n",
        r"-p_D b^2",
        r"\mathcal W(A_0+p_z)=\frac c2|\e^{-\ii a}Z_A-z|^2",
        r"a_r=-\frac{c}{16\pi}\frac{M(r)}{r^2}",
    ):
        must(t6, needle, "p6-formula")

    return checks


def check_csv_dir(csv_dir: Path, tables: dict[str, list[dict]]) -> int:
    expected_files = {f"{k}.csv" for k in tables}
    actual_files = {p.name for p in csv_dir.glob("*.csv")}
    assert actual_files == expected_files, f"CSV file set mismatch: {actual_files ^ expected_files}"
    for key, rows in tables.items():
        expected = csv_bytes(rows)
        actual = (csv_dir / f"{key}.csv").read_bytes()
        assert actual == expected, f"CSV byte mismatch for {key}.csv"
    return len(tables)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_paper.py <csv_dir>")
    csv_dir = Path(sys.argv[1]).resolve()
    tables = calculate_all()
    n_csv = check_csv_dir(csv_dir, tables)
    n_tex = check_tex_lockstep(ROOT / "papers", tables)
    print(f"[Calculated] check_paper.py passed: {n_csv} CSV tables matched byte-for-byte, {n_tex} LaTeX lockstep assertions passed.")


if __name__ == "__main__":
    main()
