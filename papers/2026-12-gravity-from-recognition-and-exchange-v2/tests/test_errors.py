import unittest
from pathlib import Path
import check_paper as c

src=Path(__file__).resolve().parents[1].joinpath("main.tex").read_text()
class NegativeControls(unittest.TestCase):
    def rejects(self,func,old,new):
        self.assertIn(old,src)
        with self.assertRaises(AssertionError):
            func(src.replace(old,new,1))

    def test_contact(self):
        self.rejects(c.contacts,r"After  & \(1/2\) & \(8/25\)",r"After  & \(1/2\) & \(9/50\)")

    def test_swap(self):
        rows=[l for l in src.splitlines() if l.startswith(("0.05 &","0.10 &"))]
        self.assertEqual(len(rows),2)
        self.rejects(c.clocks,"\n".join(rows),"\n".join(reversed(rows)))

    def test_sign(self):
        self.rejects(c.clocks,r"\exp\left[-2\int_r^R",r"\exp\left[2\int_r^R")

    def test_bounds(self):
        self.rejects(c.modes,r"\nu_*-\nu\le(gM)",r"\nu_*-\nu\ge(gM)")
        self.rejects(c.scale.check,"6.6744214640","6.6744214641")

    def test_domain(self):
        for e in (float("inf"),float("nan"),-1,1e30):
            with self.assertRaises(ValueError):
                c.shell(e)
