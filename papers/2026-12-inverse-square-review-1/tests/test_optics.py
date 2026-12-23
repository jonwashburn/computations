import copy
from pathlib import Path
import unittest
import sympy as s
from check_paper import check
from optics import minimum, results, zero

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex=Path("main.tex").read_text()
        cls.data=results()

    def change(self,old,new,why):
        self.assertIn(old,self.tex)
        with self.assertRaisesRegex(ValueError,why):
            check(self.tex.replace(old,new,1),self.data)

    def test_control(self):
        check(self.tex,self.data)

    def test_sign(self):
        self.change(r'=-R(K,E,K,E)',r'=R(K,E,K,E)',"reading")
        self.change(r'-h^2\sigma Q',r'+h^2\sigma Q',"move")
        self.change(r'a_r=-f',r'a_r=f',"orientation")

    def test_exponent(self):
        self.change(r'\frac{M(r)}{r^2}',r'\frac{M(r)}{r^3}',"mass")

    def test_inequality(self):
        self.change(r'\alpha>0',r'\alpha<0',"inequalities")

    def test_column_and_order(self):
        self.change(r'$1/2$ & $1/2$ & $1$',r'$1/2$ & $1/2$ & $0$',"weights")
        lines=self.tex.splitlines(keepends=True)
        i=next(j for j,l in enumerate(lines) if l.startswith('$i$ then'))
        lines[i],lines[i+1]=lines[i+1],lines[i]
        with self.assertRaisesRegex(ValueError,"order"):
            check(''.join(lines),self.data)

    def test_drawings(self):
        self.change('6/.34','6/.35','ratio')
        self.change(r'{-\x/(1+\x)^3}',r'{\x/(1+\x)^3}','signed curves')
        data=copy.deepcopy(self.data)
        data['[Calculated] profile'][10][1]="0"
        with self.assertRaisesRegex(ValueError,'figure data'):
            check(self.tex,data)

    def test_unstable_or_flat_quadratic(self):
        for a,b in [(-1,2),(0,1),(0,0),(1,s.oo),(s.nan,1)]:
            with self.assertRaises(ValueError):
                minimum(s.sympify(a),s.sympify(b))
        self.assertEqual(minimum(s.Integer(4),s.Integer(-2)),s.Rational(1,2))
        with self.assertRaises(ArithmeticError):
            zero(s.Integer(1))
