"""Mutation tests. Numerical tests deliberately turn the whole-edition lock off."""
from fractions import Fraction as F
from pathlib import Path
import unittest
import model as m
from check_paper import check, light_rows

class Release(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=m.calculate()
        cls.text=(Path(__file__).resolve().parents[1]/"main.tex").read_text()

    def test_baseline(self):
        self.assertEqual(len(check(self.text,self.data)),24)

    def test_all_six_light_readings(self):
        rows=list(light_rows())
        self.assertEqual([(name,s,lim) for name,s,_,_,lim in rows],
                         [("A",1,20),("A",-1,20),("B",1,58),("B",-1,106),
                          ("conjugate",1,106),("conjugate",-1,58)])
        for name,s,h,value,lim in rows:
            self.assertEqual(h,"1/4096")
            self.assertLess(abs(float(value)-lim),.02)

    def test_three_step_counterexample(self):
        self.assertEqual(m.side(m.I)[0], F(7,486))
        self.assertEqual(m.side(-m.I)[0], F(13,486))
        self.rejects("10+8c-3s", "10+8c+3s", "side probability")
        self.rejects("7/486", "13/486", "side reading")

    def test_sensitivity_and_scope(self):
        self.rejects(r"|\theta|^3/162",r"|\theta|^2/162","side sensitivity")
        self.rejects("fixed mass $M>0$", "mass $M>0$", "network premises")

    def rejects(self, old, new, marker):
        self.assertIn(old,self.text)
        with self.assertRaisesRegex(ValueError,marker):
            check(self.text.replace(old,new,1),self.data,lock=False)

    def test_sign(self):
        self.rejects(r"-24s\operatorname{Im}",r"+24s\operatorname{Im}","photon coefficients")

    def test_flip_input(self):
        self.rejects(r"1&-i\\1&i",r"1&i\\1&-i","preparation")

    def test_spin_swap(self):
        self.rejects("58 & 106", "106 & 58", "Table 1")

    def test_reversed_ratios(self):
        self.rejects("$1$, $58/106$ and $106/58$", "$1$, $106/58$ and $58/106$", "Table 1 ratios")
        self.rejects("$1$, $58/106$", "$2$, $58/106$", "Table 1 ratios")
        self.rejects("five times as much", "eight times as much", "ratio text")

    def test_swap_whole_rows(self):
        old=self.text.split(r"\midrule")[1].split(r"\bottomrule")[0]
        rows=old.strip().splitlines()
        self.rejects(old,"\n"+"\n".join([rows[1],rows[0],rows[2]])+"\n","Table 1")

    def test_precision(self):
        self.rejects("20 & 20", "20.0 & 20", "Table 1")
        self.rejects("{1/27}/{5/27}", "{0.037}/{5/27}", "Figure 1 values")

    def test_inequalities(self):
        self.rejects(r"\ge\ \frac19",r"\le\ \frac19","straight lower bound")
        self.rejects(r"\ge\frac{2|p_n|",r"\le\frac{2|p_n|","two-step bound")
        self.rejects(r"S\le1",r"S\ge1","support")
        self.rejects(r"^{N-1}>0",r"^{N-1}<0","support")

    def test_scale(self):
        self.rejects(r"7.20*\a",r"7.30*\a","common scale")
        self.rejects(r"\gamma^2\kappa^2h^4/81",r"\gamma^2\kappa^2h^2/81","normalization")

    def test_other_drift(self):
        with self.assertRaisesRegex(ValueError,"edition lock"):
            check(self.text.replace("0,7.5","0,7.6"),self.data)

    def test_reject_bad_inputs(self):
        with self.assertRaises(TypeError):
            m.turn(m.G(1,2.0**-40))
        for z in (m.G(),m.G(10**60),m.G(1,F(1,10**40))):
            with self.assertRaises(ValueError):
                m.walk(z)
        for h in [0,-1,1e200,float("nan"),float("inf")]:
            with self.assertRaises(ValueError):
                m.finite_light(m.I,1,h)
        with self.assertRaises(ValueError):
            m.walk(m.I,10**70)
        with self.assertRaises(ValueError):
            m.screen(0)
        with self.assertRaises(ValueError):
            m.same_spin(m.I,0)

if __name__=="__main__":
    unittest.main()
