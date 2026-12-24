#!/usr/bin/env python3
"""Adversarial mutation test suite for the companion verification package.
Verifies that check_paper.py, model/engine.py, and reproduce.py reject:
  1. Final-displayed-digit drift in Part I table and prose
  2. Table row swaps in Part II 24-page table
  3. Inequality direction flips (P_orig >= 1/144 -> <= 1/144)
  4. Sign flip in Theorem 2 antiderivative (-Im G_eps = +C pi^2 F'_eps -> -C pi^2 F'_eps)
  5. Factor error in Theorem 9 Frobenius formula ((1/2)||MJM^T||_F^2 -> (1/4)||MJM^T||_F^2)
  6. Factor error in P_parallel = 2wI
  7. Final-displayed-digit drift in scientific-notation cell of Table 7 (2.371 -> 2.372)
  8. Final-displayed-digit drift in Part III digital lamp table
  9. Mildly non-Hermitian generator input to engine.exp_minus_i_t_H
 10. Optimized Python execution (-O) refusal on engine.py and check_paper.py
 11. Non-empty output directory refusal under reproduce.py --from-scratch
 12. Relabeling-preserving reflection-breaking mutation on B(u) destroys D == X
 13. Removal or cross-section relocation of a single provenance tag (\assumed)
 14. Alteration of transverse wraparound, 3D interacting block, or noncollision regression numbers
 15. Alteration of Table 6 exposure-time label ($t=0.02$ -> $t=0.05$)
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Refusing optimized run (-O).")


def expect_fail(fn, label: str) -> None:
    try:
        fn()
    except AssertionError:
        print(f"  [PASS] rejected mutation: {label}")
        return
    raise AssertionError(f"Mutation was NOT rejected: {label}")


def main() -> None:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    sys.path.insert(0, str(root / "model"))

    import check_paper  # type: ignore
    import engine  # type: ignore

    tex_path = root / "main.tex"
    fx_path = root / "model/fixtures.json"
    orig_tex = tex_path.read_text(encoding="utf-8")

    print("Running adversarial mutation tests...")

    res = check_paper.verify(tex_path, fx_path)
    assert res["tables_checked"] == 8 and res["assertions_passed"] >= 200
    print(f"  [PASS] baseline check_paper.py ({res['assertions_passed']} checks)")

    with tempfile.TemporaryDirectory(prefix="lep-adv-") as tmp:
        td = Path(tmp)

        # Mutation 1: Final-displayed-digit drift in Part I table and prose
        m1 = td / "m1.tex"
        cell1 = "$30^\\circ$ & 0.233592"
        assert cell1 in orig_tex
        m1.write_text(orig_tex.replace(cell1, "$30^\\circ$ & 0.233593", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m1, fx_path), "Final-digit drift in Part I table")

        m1b = td / "m1b.tex"
        prose1 = "$0.233592$"
        assert prose1 in orig_tex
        m1b.write_text(orig_tex.replace(prose1, "$0.233593$", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m1b, fx_path), "Final-digit drift in prose")

        # Mutation 2: Swap two rows in Part II 24-page table
        m2 = td / "m2.tex"
        r1 = "0.25 & 0.014986 & 0.000000 & 0.029973 & 0.059945 & 0.061189 \\\\"
        r2 = "0.50 & 0.052846 & 0.000000 & 0.105692 & 0.211383 & 0.229545 \\\\"
        assert r1 in orig_tex and r2 in orig_tex
        m2.write_text(orig_tex.replace(r1 + "\n" + r2, r2 + "\n" + r1, 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m2, fx_path), "Row swap in Part II 24-page table")

        # Mutation 3: Flip inequality direction on original hit bound
        m3 = td / "m3.tex"
        assert r"P_{\rm orig} \ge 1/144" in orig_tex
        m3.write_text(orig_tex.replace(r"P_{\rm orig} \ge 1/144", r"P_{\rm orig} \le 1/144", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m3, fx_path), "Inequality flip P_orig >= 1/144 -> <= 1/144")

        # Mutation 4: Theorem 2 antiderivative sign flip
        m4 = td / "m4.tex"
        sig2 = r"-\ImPart G_\epsilon(t,x) = +C\pi^2 F'_\epsilon(t)"
        assert sig2 in orig_tex
        m4.write_text(orig_tex.replace(sig2, r"-\ImPart G_\epsilon(t,x) = -C\pi^2 F'_\epsilon(t)", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m4, fx_path), "Theorem 2 antiderivative sign flip")

        # Mutation 5: Theorem 9 Frobenius factor error
        m5 = td / "m5.tex"
        frob = r"\frac{1}{2}\sum_{r\in R}\sum_{u}\bigl\|M J_{r,u} M^{\mathsf T}\bigr\|_F^2"
        assert frob in orig_tex
        m5.write_text(orig_tex.replace(frob, r"\frac{1}{4}\sum_{r\in R}\sum_{u}\bigl\|M J_{r,u} M^{\mathsf T}\bigr\|_F^2", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m5, fx_path), "Theorem 9 Frobenius factor mutation")

        # Mutation 6: Factor error in P_parallel = 2wI
        m6 = td / "m6.tex"
        assert r"P_\parallel(\psi; u, t) = 2 w\,I(u,t)" in orig_tex
        m6.write_text(orig_tex.replace(r"P_\parallel(\psi; u, t) = 2 w\,I(u,t)", r"P_\parallel(\psi; u, t) = 4 w\,I(u,t)", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m6, fx_path), "Factor error in P_parallel = 2wI")

        # Mutation 7: Final-digit drift in scientific-notation cell of Table 7
        m7s = td / "m7s.tex"
        sci7 = r"$2.371\times 10^{-5}$"
        assert sci7 in orig_tex
        m7s.write_text(orig_tex.replace(sci7, r"$2.372\times 10^{-5}$", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m7s, fx_path), "Final-digit drift in scientific-notation cell of Table 7")

        # Mutation 8: Final-digit drift in Part III digital lamp table
        m8 = td / "m8.tex"
        cell8 = "2 & 1 & 0.343750"
        assert cell8 in orig_tex
        m8.write_text(orig_tex.replace(cell8, "2 & 1 & 0.343751", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m8, fx_path), "Final-digit drift in Part III digital lamp table")

        # Mutation 9: Mildly non-Hermitian matrix rejected immediately by Hermiticity check
        mild_bad_H = [[1.0 + 0j, 1.0 + 0j], [1.0 + 1e-6j, 1.0 + 0j]]
        expect_fail(lambda: engine.exp_minus_i_t_H(mild_bad_H, 0.01), "Mildly non-Hermitian generator in exp_minus_i_t_H")

        # Mutation 10: Optimized Python (-O) refused with explicit refusal message
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        p_eng = subprocess.run([sys.executable, "-O", str(root / "model/engine.py"), str(td / "o_out")], env=env, capture_output=True, text=True)
        assert p_eng.returncode != 0 and "Refusing" in (p_eng.stderr + p_eng.stdout), f"Unexpected -O output: {p_eng.stderr}"
        p_chk = subprocess.run([sys.executable, "-O", str(root / "check_paper.py"), str(tex_path), str(fx_path)], env=env, capture_output=True, text=True)
        assert p_chk.returncode != 0 and "Refusing" in (p_chk.stderr + p_chk.stdout), f"Unexpected -O output: {p_chk.stderr}"
        print("  [PASS] rejected -O optimized execution on engine.py and check_paper.py (verified refusal message)")

        # Mutation 11: Non-empty output directory refused with explicit refusal message
        non_empty = td / "nonempty_out"
        non_empty.mkdir()
        (non_empty / "stale.txt").write_text("stale", encoding="utf-8")
        repro_script = root / "reproduce.py"
        assert repro_script.is_file(), f"Missing reproduce.py at {repro_script}"
        p_ne = subprocess.run([sys.executable, "-B", str(repro_script), "--from-scratch", str(non_empty)], env=env, capture_output=True, text=True)
        assert p_ne.returncode != 0 and "non-empty" in (p_ne.stderr + p_ne.stdout), f"Unexpected non-empty output: {p_ne.stderr}"
        print("  [PASS] rejected non-empty output directory under reproduce.py --from-scratch (verified refusal message)")

        # Mutation 12: Relabeling-preserving, reflection-breaking mutation on B(u) destroys D == X
        B_bad = engine._bare_6x6(1.0)
        # Preserve relabeling R (0<->1, 2<->3, 4<->5) while breaking mirror M (2<->3)
        B_bad[2][0] = B_bad[0][2] = 0.8 + 0j
        B_bad[3][1] = B_bad[1][3] = 0.8 + 0j
        B_bad[3][0] = B_bad[0][3] = 0.2 + 0j
        B_bad[2][1] = B_bad[1][2] = 0.2 + 0j
        R6 = engine.zeros(6)
        for a, b in [(0, 1), (1, 0), (2, 3), (3, 2), (4, 5), (5, 4)]:
            R6[a][b] = 1.0 + 0j
        assert engine.mat_max_diff(engine.mat_mul(R6, B_bad), engine.mat_mul(B_bad, R6)) < 1e-15
        U_bad = engine.exp_minus_i_t_H(B_bad, 0.5)
        assert abs(U_bad[2][0] - U_bad[2][1]) > 0.1, "Reflection-breaking mutation failed to separate D and X!"
        print("  [PASS] verified relabeling-preserving reflection-breaking mutation destroys D == X")

        # Mutation 13: Relocating Part II's \assumed tag into Part I preserves global count yet is caught
        m13 = td / "m13.tex"
        idx_part2 = orig_tex.index(r"\section{Part II:")
        idx_ass2 = orig_tex.index(r"\assumed", idx_part2)
        idx_part1 = orig_tex.index(r"\section{Part I:")
        relocated = orig_tex[:idx_part1 + 20] + r"\assumed " + orig_tex[idx_part1 + 20:idx_ass2] + orig_tex[idx_ass2 + len(r"\assumed"):]
        m13.write_text(relocated, encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m13, fx_path), "Relocation of Part II \\assumed tag into Part I")

        # Mutation 14: Alteration of transverse wraparound, 3D interacting block, or noncollision regression numbers
        m14a = td / "m14a.tex"
        assert "1.168764" in orig_tex and "0.249950" in orig_tex and "0.003051" in orig_tex
        m14a.write_text(orig_tex.replace("1.168764", "1.168765", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m14a, fx_path), "Final-digit drift in transverse wraparound regression")
        m14b = td / "m14b.tex"
        m14b.write_text(orig_tex.replace("0.249950", "0.249951", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m14b, fx_path), "Final-digit drift in noncollision counterexample regression")
        m14c = td / "m14c.tex"
        m14c.write_text(orig_tex.replace("0.003051", "0.003052", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m14c, fx_path), "Final-digit drift in 3D interacting Lemma 3 regression")

        # Mutation 15: Alteration of Table 6 exposure-time label (t=0.02 -> t=0.05)
        m15 = td / "m15.tex"
        assert "($t=0.02$)" in orig_tex
        m15.write_text(orig_tex.replace("($t=0.02$)", "($t=0.05$)", 1), encoding="utf-8")
        expect_fail(lambda: check_paper.verify(m15, fx_path), "Alteration of Table 6 exposure-time label")

    print("ALL 15 ADVERSARIAL MUTATION TESTS PASSED.")


if __name__ == "__main__":
    main()
