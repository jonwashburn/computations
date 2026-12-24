import unittest
from pathlib import Path
import copy
import model,check_paper,independent

class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex=Path("main.tex").read_text(encoding="utf8")
        cls.d=model.calculate()
    def test_valid(self):
        check_paper.verify(self.tex,self.d)
    def test_swap(self):
        a,b,c=self.tex.split("\\midrule")[1].split("\\bottomrule")[0].strip().splitlines()
        with self.assertRaises(ValueError):
            check_paper.verify(self.tex.replace(a+"\n"+b,b+"\n"+a),self.d,False)
    def test_changes_without_hash(self):
        for x,y in ((r"-\mathrm i s/2",r"\mathrm i s/2"),(r"\le c^r",r"\ge c^r"),("1/256","1/255"),
                    ("1/32","0.03125"),("110","109"),("109","108"),(r"m\ge",r"m\le"),
                    ("0/3,1/2","0/3,2/2"),("Y_{A+\\bar z B}","Y_{A+zB}"),
                    ("1&0\\\\0&1","1&0\\\\0&2"),("c^{r+n}","c^{r-n}"),("3/21","3/12")):
            with self.subTest(x=x):
                self.assertIn(x,self.tex)
                with self.assertRaises(ValueError):check_paper.verify(self.tex.replace(x,y),self.d,False)
    def test_false_model(self):
        bad=copy.deepcopy(self.d)
        bad["rows"][1]["conditional"]="1/4"
        with self.assertRaises(ValueError):check_paper.verify(self.tex,bad,False)
        def flipped(h,n):
            return {w:z.bar() for w,z in model.law(h,n).items()}
        with self.assertRaises(AssertionError):independent.compare(flipped,(model.H,model.G),self.d)
    def test_boundaries(self):
        self.assertEqual(model.law(model.G,0),{():model.A})
        self.assertEqual(model.budget(0,4),4)
        for v in [-1,True,1.5,float("inf"),float("nan")]:
            with self.assertRaises(ValueError):model.budget(v,0)
        with self.assertRaises(ValueError):model.check(((model.O,model.O),)*3)
        self.assertEqual(model.pulse(model.G,(1,2)),model.O)
        self.assertEqual(model.pulse(model.G,(0,0)),model.O)
        self.assertEqual(model.pulse(model.G,(0,1)),-model.pulse(model.G,(1,0)))
        self.assertEqual(model.turn(model.G,(1,1)),model.G)
        self.assertEqual(model.turn(model.G,(1,0)),model.turn(model.G,(0,1)))

