import copy
from pathlib import Path
import unittest
from unittest.mock import patch
import sympy as s
from check_paper import check
import optics
from optics import exterior, minimum, results, zero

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

    def test_one_turn(self):
        self.assertEqual(self.data["[Calculated] single"],
                         [["2","5/9","4/9","4","4"],["1/2","5/9","4/9","1","1"]])
        self.change("2I_2/I_1","2I_1/I_2","equation single")
        self.change(r"yet $J$ is $4$",r"yet $J$ is $1$","one-turn comparison")
        changed = copy.deepcopy(self.data)
        changed["[Calculated] single"][1][3] = "4"
        with self.assertRaisesRegex(ValueError,"one-turn comparison"):
            check(self.tex,changed)

    def test_display_changes(self):
        self.change(r"H_{ij}=(\Phi+\Psi)_{,ij}+",r"H_{ij}=(\Phi+\Psi)_{,ij}-","equation tidal")
        self.change(r"3\mu b^2",r"2\mu b^2","equation integrated")
        self.change(r"2c_0 r}{3}",r"2c_0 r}{5}","equation boundary")
        self.change(r"+\sigma^2 S(0)\nu(K)",r"+\sigma S(0)\nu(K)","equation full")
        self.change("[Assumed] Test bodies.","[Calculated] Test bodies.","motion premise")
        self.change("[Assumed] Local work.","[Calculated] Local work.","optical premises")

    def test_exterior(self):
        for k in (-3,3):
            self.assertEqual(exterior(k,7,2,5),[[1,1,"1"],[2,4,"1/4"],[4,16,"1/16"]])
            self.assertEqual(-optics.solve_gradient(k,7,5),-7*k/(200*s.pi))
        changed = copy.deepcopy(self.data)
        changed["[Calculated] exterior"][2][-1] = "1/8"
        with self.assertRaisesRegex(ValueError,"exterior series"):
            check(self.tex,changed)

    def test_undefined_ratio_or_non_exterior(self):
        for args in [(0,1,1,2),(1,0,1,2),(1,-1,1,2),(1,1,1,1),(1,1,2,1),
                     (1,1,-1,1),(1,1,0,0),(s.oo,1,0,1),(1,1,0,s.nan)]:
            with self.subTest(args=args),self.assertRaises(ValueError):
                exterior(*args)

    def test_wrong_fields(self):
        # Reversing the sign preserves every magnitude ratio. Test signed flux too.
        for wrong in [lambda k,m,r: -k*m/(8*s.pi*r**2),
                      lambda k,m,r: k*m/(8*s.pi*r**3)]:
            with patch("optics.solve_gradient",side_effect=wrong),self.assertRaises(ArithmeticError):
                exterior(3,7,2,5)

    def test_trace_alone_misses_shear(self):
        # Both reversed signs and a spurious off-diagonal entry preserve the trace.
        tide = s.diag(-3,3)
        for wrong in [-tide,tide+s.Matrix([[0,1],[1,0]])]:
            self.assertEqual(wrong.trace(),0)
            with self.assertRaises(ArithmeticError):
                optics.compare(wrong,tide,s.zeros(4),3)
        with self.assertRaises(ArithmeticError):
            optics.compare(tide,tide,s.diag(1,0,0,0),3)

    def test_primitive_needs_more_than_endpoint_values(self):
        true = optics.primitive
        def wrong(mu,b,z):
            return true(mu,b,z)+mu/(z**2+b**2)
        with patch("optics.primitive",side_effect=wrong),self.assertRaises(ArithmeticError):
            optics.integrated()

    def test_additional_accelerations(self):
        boundary = self.data["[Calculated] boundary"]
        r,c,eps = s.symbols("r c0 epsilon")
        extra = s.sympify(boundary["extra acceleration"])
        slip = s.sympify(boundary["example extra acceleration"])
        zero(extra+2*c*r/3)
        zero(slip+eps/r**3)
        zero(s.sympify(boundary["Lambda"])-2*c)
        # Normalize the exterior coefficient to 1 and compare radii 1 and 2.
        base = -1/r**2
        def ratio(a):
            return abs(a.subs(r,2)/a.subs(r,1))
        self.assertEqual(ratio(base),s.Rational(1,4))
        self.assertEqual(ratio(base+extra.subs(c,s.Rational(3,2))),s.Rational(9,8))
        self.assertEqual(ratio(base+slip.subs(eps,1)),s.Rational(3,16))

    def test_full_price_depends_on_center(self):
        o,nu,S,Q = s.symbols("o nu S Q")
        source = s.sympify(self.data["[Calculated] full"]["full source"],locals={"Q":Q,"S":S})
        zero(source.subs(S,0)-o*Q)
        zero(source.diff(S)-nu*o**2)
        self.assertEqual(source.subs({o:-2,nu:3,S:4,Q:5}),38)
