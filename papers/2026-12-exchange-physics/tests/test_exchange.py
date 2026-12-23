"""Negative and positive controls for arithmetic, reconstruction and source comparisons."""
from fractions import Fraction as Q
import hashlib
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import check_paper as checker
import exchange as ex
import reproduce as runner

ROOT = Path(__file__).resolve().parents[1]


class FiniteExample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex = (ROOT / "main.tex").read_text(encoding="utf-8")
        cls.result, cls.files = ex.calculate()

    def reject(self, before, after):
        self.assertIn(before, self.tex)
        with self.assertRaises(ValueError):
            checker.check(self.tex.replace(before, after, 1), self.result)

    def test_original(self):
        checker.check(self.tex, self.result)
        self.assertEqual(self.result["ordered_comparisons"], 36)
        self.assertEqual(self.result["regions"], 96)
        self.assertEqual(len(self.result["rows"]), 4)
        self.assertEqual(self.result["maps"], 3)

    def test_price_precision_and_sign(self):
        for a, b in (("9/8=J(4)", "1.125=J(4)"), ("9/8=J(4)", "9/7=J(4)"),
                     ("129/16", "129/8"), ("33/2", "32/2"), ("4+1/4", "4-1/4"),
                     (r"D(e^\eta)=\tfrac12", r"D(e^\eta)="),
                     (r"e^\eta-e^{-\eta}", r"e^\eta+e^{-\eta}"),
                     ("half the signed difference", "the signed difference"),
                     ("t^2-x^2-y^2-z^2", "t^2-x^2-y^2+z^2"),
                     (r"\omega=2\pi", r"\omega=4\pi")):
            with self.subTest(change=a):
                self.reject(a, b)

    def test_inequalities(self):
        for a, b in ((r"|N_U|\le X_U", r"|N_U|\ge X_U"), ("x>0.", "x<0."),
                     (r"x\ge y>0", r"x\le y>0"), (r"0\le s\le1", r"0\le s\ge1")):
            with self.subTest(change=a):
                self.reject(a, b)

    def test_row_reversal(self):
        rows = [line for line in self.tex.splitlines() if " & " in line and line.startswith("$")]
        self.assertEqual(len(rows), 4)
        self.reject(rows[1] + "\n" + rows[2], rows[2] + "\n" + rows[1])

    def test_table_map_read_and_figure(self):
        for a, b in (("$(2a,c,b,d/2)$", "$(2a,b,c,d/2)$"), ("$prq$ & $pr$", "$prq$ & $rp$"),
                     ("$(2a,2c,b/2,d/2)$", "$(2a,2c,2b,d/2)$"),
                     ("(a,c,b,d).", "(a,b,c,d)."), ("reads $1/2$", "reads $1$"),
                     ("10.8/.7/r/berry", "10.8/.7/q/deep"), ("[Calculated]", "[Estimated]")):
            with self.subTest(change=a):
                self.reject(a, b)

    def test_disjoint_swaps_and_order(self):
        self.assertEqual(ex.connected("pqr"), {"pqr", "qpr"})
        self.assertEqual(ex.connected("rpq"), {"rpq", "rqp"})
        self.assertEqual(ex.connected("prq"), {"prq"})
        self.assertEqual(ex.connected("qrp"), {"qrp"})
        self.assertEqual(ex.action("prq")[0], ex.action("qrp")[0])
        self.assertIn(("p", "q"), ex.forced(ex.local("prq")))
        self.assertNotIn(("p", "q"), ex.forced(ex.local("pqr")))

    def test_acyclic_and_cycle(self):
        self.assertEqual(ex.orders({"A": "eg", "B": "ef", "C": "fg"}, ex.TRIANGLE), {"efg"})
        self.assertEqual(ex.orders({"A": "ge", "B": "ef", "C": "fg"}, ex.TRIANGLE), set())
        with self.assertRaises(ValueError):
            ex.orders({"A": "g", "B": "ef", "C": "fg"}, ex.TRIANGLE)
        for bad in ("", "pr", "ppr", "pqs", "pqrp"):
            with self.assertRaises(ValueError):
                ex.action(bad)

    def test_invalid_gains_and_exact_extremes(self):
        for v in (0, -1, Q(-1, 2), float("nan"), float("inf"), 0.0, True):
            with self.assertRaises(ValueError):
                ex.cost(v)
        for v in (Q(1, 10**80), Q(10**80), Q(10001, 10000)):
            self.assertEqual(1 + ex.cost(v) + ex.signed(v), v)
            self.assertEqual(ex.cost(v), ex.cost(1 / v))

    def test_changed_outputs(self):
        with TemporaryDirectory() as temp:
            tmp = Path(temp)
            for name, text in self.files.items():
                (tmp / name).write_bytes(text.encode())
            checker.verify_files(tmp, self.files)
            with (tmp / "histories.csv").open("ab") as f:
                f.write(b"extra row\n")
            with self.assertRaises(ValueError):
                checker.verify_files(tmp, self.files)

    def test_optimized_interpreter_refused(self):
        for script in ("reproduce.py", "check_paper.py"):
            run = subprocess.run([sys.executable, "-B", "-S", "-O", str(ROOT / script)],
                                 capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("without -O", run.stderr)

    def test_no_cache_reuse(self):
        with TemporaryDirectory() as temp:
            tmp = Path(temp)
            repo = tmp / "code"
            repo.mkdir()
            with self.assertRaises(ValueError):
                runner.new_target(repo / "inside", repo)
            runner.new_target(tmp / "fresh", repo)
            with self.assertRaises(FileExistsError):
                runner.new_target(tmp / "fresh", repo)

    def test_integrity(self):
        with TemporaryDirectory() as temp:
            tmp = Path(temp)
            lines = []
            for name in runner.FILES:
                p = tmp / name
                p.parent.mkdir(exist_ok=True)
                p.write_bytes(name.encode())
                lines.append(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + name)
            (tmp / "SHA256SUMS").write_text("\n".join(lines), encoding="ascii")
            self.assertEqual(set(runner.read_inputs(tmp)), set(runner.SOURCES))
            (tmp / "main.tex").write_bytes(b"changed")
            with self.assertRaises(ValueError):
                runner.read_inputs(tmp)


if __name__ == "__main__":
    unittest.main()
