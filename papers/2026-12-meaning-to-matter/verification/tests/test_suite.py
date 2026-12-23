"""Adversarial changes to actual generated text, finite computations and controls."""
import sys
sys.dont_write_bytecode = True
import unittest
from unittest.mock import patch
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal
import subprocess

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import model as m
from check_paper import check, regenerated, compare
import reproduce as r


class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contents = regenerated()
        cls.tex = cls.contents["paper/main.tex"].decode()

    def reject(self, text):
        self.assertNotEqual(text, self.tex)
        source = HERE.parent/"paper/main.tex"
        original = Path.read_bytes
        def changed(path):
            return text.encode() if path == source else original(path)
        with patch.object(Path, "read_bytes", changed):
            with self.assertRaisesRegex(ValueError, "main.tex differs"):
                check(HERE.parent)

    def test_sign(self):
        self.reject(self.tex.replace("AB-W^2", "AB+W^2", 1))

    def test_direction(self):
        self.reject(self.tex.replace(r"F_{ij}\ge1",r"F_{ij}\le1",1))

    def test_precision(self):
        self.reject(self.tex.replace("0.392699", "0.39270", 1))

    def test_numeric(self):
        self.reject(self.tex.replace(r"\frac{64}{15625}", r"\frac{63}{15625}", 1))

    def test_row_order(self):
        lines = self.tex.splitlines(keepends=True)
        i = next(i for i,x in enumerate(lines) if x.startswith("$UU$"))
        lines[i], lines[i+1] = lines[i+1], lines[i]
        self.reject("".join(lines))

    def test_graph_and_data(self):
        self.reject(self.tex.replace("12.00000000","11.99999999",1))
        for k, data in self.contents.items():
            if k.endswith((".csv",".json")):
                with self.assertRaises(ValueError):
                    compare(HERE.parent/k,data+b" ")

    def test_extremes(self):
        for x in (0, -4, 10**40, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                m.standing(x)
        for x in ("NaN", "Infinity", "1e100"):
            with self.assertRaises(ValueError):
                m.cosine(Decimal(x))
        for pairs in ([], [(1,0)], [(1,1)]*65, [(1,10**60)]):
            with self.assertRaises(ValueError):
                m.repair(pairs)
        for odds in ([1,1,1], [1,1,4,2], [1,1,10,10], [1,0,1,1]):
            with self.assertRaises(ValueError):
                m.inverse(odds)

    def test_examples(self):
        d = m.dataset()
        self.assertEqual(d["rotor"]["turns"][0][1:4],[F(1,2),F(9,50),F(8,25)])
        self.assertEqual(d["chiral"]["signed"],F(1,144))
        self.assertEqual(d["chiral"]["combined"],F(1,18))
        self.assertEqual(d["price"]["erase"],F(32,289))
        self.assertEqual(d["reference"]["undo"],F(1,16))
        self.assertEqual([a["weight"] for a in d["reference"]["paths"]],[F(1,64)]*2)
        self.assertEqual(d["reference"]["m2"],32)
        self.assertEqual([d["repair"][1][k] for k in ("D","W","m")],[4,6,4])
        self.assertEqual([z[0] for z in d["standing"]["escaping"]],[1,3,7,15,31,63])
        self.assertEqual(d["probes"][1]["G_and_m2"],(F(5,4),F(5,4),0,F(-1,4),F(3,2)))
        self.assertEqual(d["trusted"],[[F(1,3),F(1,9),F(9,10)],[3,9,F(1,10)]])

    def test_other_controls(self):
        self.assertEqual([row[2] for row in m.mask_control()], [F(1,4), F(1,8), 0, F(1,8)])
        self.assertGreater(m.conditioning()[-1][-1], F(9,100))
        self.assertEqual(m.chirality()["reader"][0][-1], (1+F(64,15625))/2)
        with self.assertRaisesRegex(ValueError, "rational square root"):
            m.repair([(1,1),(1,2)])
        self.reject(self.tex.replace("97.5", "96.5", 1))

    def test_instruments(self):
        self.assertEqual(m.writing_control()["agreement"], F(257,289))
        graph = m.graph_control()
        self.assertEqual([graph["leading"],graph["remainder"]], [112,48])
        d = m.standing(16)
        self.assertEqual(d["fixed"], [1]*6)
        self.assertLess(abs(Decimal(d["elapsed"])-11*Decimal(d["radius"])), Decimal("1e-24"))

    def test_direct(self):
        self.assertEqual(m.direct_rows(), 121)
        original = m.rotate
        with patch.object(m, "rotate", lambda p, k: original(p, "-" if k == "+" else k)):
            with self.assertRaisesRegex(ValueError, "raw phase coordinates"):
                m.direct_rows()

    def test_sampling(self):
        x = m.chirality()
        n, u, v, z = x["window"][-1]
        self.assertEqual(z, F(64,15625)*F(43,75)**24)
        count = x["sampling"]["variance_ratio"]
        self.assertLess(10**14, count)
        self.assertLess(count, 12*10**13)
        self.assertEqual(count*z*z, u*(1-u)+v*(1-v))
        self.reject(self.tex.replace("10^{-9}", "10^{-8}", 1))

    def test_cache_manifest(self):
        source = HERE.parent
        r.verify(source)
        real = Path.rglob
        with patch.object(Path,"rglob",lambda p,g: list(real(p,g))+[p/"__pycache__"]):
            with self.assertRaisesRegex(ValueError,"cache"):
                r.verify(source)
        with patch.object(r, "inventory", return_value=b""):
            with self.assertRaisesRegex(ValueError,"digest"):
                r.verify(source)

    def test_target(self):
        with self.assertRaises(ValueError):
            r.reproduce(HERE/"new")
        with self.assertRaises(FileExistsError):
            r.reproduce(HERE.parent.parent)

    def test_optimized(self):
        for flags, env in [(["-O"],{}),([],{"PYTHONOPTIMIZE":"0"})]:
            proc = subprocess.run([sys.executable,"-B","-S"]+flags+[str(HERE/"reproduce.py")],
                                  env=env,capture_output=True)
            self.assertNotEqual(proc.returncode,0)
            self.assertIn(b"Refusing optimized",proc.stderr)


if __name__ == "__main__":
    print(m.CAL, "Adversarial consistency tests", flush=True)
    unittest.main(verbosity=2)
