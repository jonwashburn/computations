"""Adversarial changes must fail for a specific reason, before the digest test."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import math
import unittest
from angles import grid, inverse, ratio, moments, MAXIMAL, poly, text
from examples import heat, observer, survival, spectrum, bell_cut, dephase, bias_budget, patch, block_loss
from check_paper import check, read_sources, calculate, csv_bytes, TAG


class Manuscript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = read_sources()
        cls.tables = calculate()

    def change(self, key, old, new, reason):
        before=self.sources[key]
        self.assertIn(old,before)
        after=before.replace(old,new,1)
        with self.assertRaisesRegex(ValueError,reason):
            check({**self.sources,key:after},self.tables)

    def test_baseline(self):
        check(self.sources, self.tables)
        for key,table in self.tables.items():
            self.assertEqual(csv_bytes(key,table).count(TAG.encode()),len(table[1]))

    def test_sign(self):
        self.change("cut","-1.811419556","1.811419556","cut samples")

    def test_decimal(self):
        self.change("cut","-0.092649470","-0.09264947","cut samples")

    def test_rows(self):
        a = r"Product, early ports first & 0 & 1 & 2 & 1 & 0\\"
        b = r"Product, each pair together & 0 & 1 & 0 & 1 & 0\\"
        self.change("radiation",a+"\n"+b,b+"\n"+a,"schedules")

    def test_reverse(self):
        self.change("cut",r"087 < \|M",r"087 > \|M","condition interval")
        self.change("area",r"\cosh\delta\le",r"\cosh\delta\ge","thermal bound")

    def test_figure(self):
        self.change("beam",r"1.7*\i",r"1.8*\i","spacing")
        self.change("radiation","2/2,3/1","2/1,3/1","entropy dots")

    def test_area_graphics(self):
        self.change("area","1.41421356237","1.41421356238","patch scale")
        self.change("area",r"(\k,.3*\k)",r"(\k,.4*\k)","plotted slope")
        self.change("area",r"$\ln(5/4)$",r"$\ln(3/2)$","bias increment")

    def test_sqrt(self):
        self.change("area",r"$2-\sqrt{3}$",r"$2+\sqrt{3}$","odds")

    def test_lab_labels_and_signs(self):
        self.change("beam", r"(7.45,0){$e$}", r"(7.45,0){$e/4$}", "density")
        self.change("beam", r"q(X_u)=-\tr", r"q(X_u)=+\tr", "spatial sign")
        self.change("beam", r"G(W_\pm)=\pm", r"G(W_\pm)=\mp", "branch sign")

    def test_branch_geometry(self):
        self.change("beam","x=.5cm,y=.5cm","x=.6cm,y=.5cm","branch scale")
        self.change("beam","(0,0)--(-4,4)","(0,0)--(-3,4)","branch orientation")
        self.change("beam","{$q=-z$}","{$q=+z$}","branch label")

    def test_tidal_entries(self):
        import copy
        wrong = copy.deepcopy(self.tables)
        wrong["tidal"][1][1][1] = -1
        with self.assertRaisesRegex(ValueError,"tidal basis"):
            check(self.sources, wrong)

    def test_shift(self):
        self.change("area",r"$-1$ & $(5,8)$",r"$1$ & $(5,8)$","heat")

    def test_formulas(self):
        self.change("cut",r"+n_1p(1-4p",r"+n_1p(1+4p","spin basis")

    def test_provenance(self):
        self.change("beam",r"\compiled Equal",r"\premise Equal","provenance")

    def test_other_text(self):
        self.change("beam","What One Light Beam","What Two Light Beams","source differs")


class InputDomains(unittest.TestCase):
    def test_transfer(self):
        self.assertEqual([bell_cut(k) for k in range(5)], [0,F(3,2),F(5,2),F(3,2),0])
        self.assertEqual(dephase([[F(1,3),F(-1,4)],[F(-1,4),F(2,3)]]),
                         [[F(1,3),0],[0,F(2,3)]])
        self.assertEqual(dephase([[1,0],[0,0]]),[[1,0],[0,0]])

    def test_small_residual(self):
        self.assertEqual(block_loss(2,F(1,4)), F(7,16))
        for n in (2,3,8,16,32):
            self.assertTrue(F(1,n+1) < block_loss(n,F(1,n*n)) < F(1,n))
        self.assertEqual(block_loss(10,0),0)
        self.assertEqual(block_loss(10,1),1)
        self.assertRaises(ValueError,block_loss,0,0)
        self.assertRaises(ValueError,block_loss,2,F(-1,3))

    def test_exact_rounding(self):
        self.assertEqual(text(F(-1,8),2),"-0.12")
        self.assertEqual(text(F(3,8),2),"0.38")
        self.assertEqual(text(F(1,8)+F(1,10**100),2),"0.13")
        self.assertEqual(text(F(999,1000),2),"1.00")
        self.assertRaises(ValueError,text,1,10**9)

    def test_singular(self):
        self.assertRaises(ValueError,inverse,[[1]*4]*4)
        self.assertRaises(ValueError,inverse,[[1,2],[3,4]])
        self.assertRaises(ValueError,poly,MAXIMAL[:-1])
        self.assertRaises(ValueError,grid,(1,2,2,4))
        self.assertRaises(ValueError,grid,(1,2,3,4,5))

    def test_samples(self):
        for x in (-10**20,-1,0,5,10**20,True,math.inf,math.nan):
            self.assertRaises(ValueError,ratio,x)
            self.assertRaises(ValueError,moments,x)

    def test_finite_cases(self):
        self.assertRaises(ValueError,heat,0,1,2,3,4)
        self.assertRaises(ValueError,heat,1,-1,2,3,4)
        self.assertRaises(ValueError,observer,-1,1)
        self.assertRaises(ValueError,observer,0,0)
        self.assertRaises(ValueError,survival,[F(-1,3)])
        self.assertRaises(ValueError,survival,[F(10001,10000)])
        self.assertRaises(ValueError,spectrum,[[0,1,2,3]]*2,[0])
        self.assertRaises(ValueError,spectrum,[[0,0,0,0],[0,1,0,0],[1,1,0,0]],[0])
        self.assertEqual(survival([]),1)
        self.assertEqual(survival([0,1]),0)

    def test_patch(self):
        self.assertEqual(patch(2,4,1),2)
        self.assertEqual(patch(2,8,2),2)
        self.assertEqual(patch(2,8,1),4)
        self.assertEqual(patch(2,4,2),1)
        self.assertRaises(ValueError,patch,2,4,0)

    def test_tolerance(self):
        xs = [F(1,2),2,1,1]
        cap = F(25,16)
        self.assertEqual(bias_budget(xs,2,cap),(2,cap,True))
        self.assertEqual(bias_budget(xs,2,cap-F(1,10**6)),(2,cap,False))
        self.assertEqual(bias_budget([3,F(2,3)],2,2),(1,F(65,36),True))
        self.assertRaises(ValueError,bias_budget,[0],2,2)
        self.assertRaises(ValueError,bias_budget,[1],1,2)

    def test_heat_path(self):
        v,w,u,q,r = map(F,(1,7,13,-8,-12))
        s = r+(q-u*(w-v))/w
        for a in (0,-4,F(100000,3)):
            self.assertEqual(heat(v,w,r+a,s+a,u-r-a),(u,q))


def legendre(n,x):
    prev,now = D(1),x
    for k in range(2,n+1):
        prev,now = now,((2*k-1)*x*now-(k-1)*prev)/k
    return now,n*(prev-x*now)/(1-x*x)

def nodes(n):
    for i in range(n):
        x=D(str(math.cos(math.pi*(i+.75)/(n+.5))))
        for _ in range(11):
            fx,df=legendre(n,x)
            x-=fx/df
        fx,df=legendre(n,x)
        assert abs(fx) < D("1e-77")
        yield (1+x)/2, 1/((1-x*x)*df**2)

def sensitivity(n):
    """Integrate the paired powers directly after the angular reduction."""
    items = list(nodes(n))
    assert abs(sum(v for _,v in items)-1)<D("1e-76")
    a=[]
    pure=[]
    for r in (1,2,3,4):
        row=[D(0)]*4
        d=D(0)
        for t,w in items:
            s=1-t
            weight = 2*w/((r+1)**2*(r+t)*t*s)
            for k in range(1,8):
                row[abs(k-4)]+=weight*t**k*s**(8-k)
            d+=weight*(t**8+s**8-1)
        a.append(row)
        pure.append(d)
    return a,pure

def minor(a,i,j):
    return [r[:j]+r[j+1:] for r in a[:i]+a[i+1:]]
def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*x*det(minor(a,0,j)) for j,x in enumerate(a[0]))
def adjugate_inverse(a):
    determinant=det(a)
    return [[(-1)**(i+j)*det(minor(a,j,i))/determinant for j in range(4)] for i in range(4)]
def norm(a):
    return max(sum(abs(x) for x in row) for row in a)

class AngularIntegration(unittest.TestCase):
    """Independent numerical comparison. The paper's bounds use rational arithmetic."""

    def test_against_quadrature(self):
        samples, floor, matrix = grid()
        with localcontext() as ctx:
            ctx.prec = 85
            for order in (40,56):
                with self.subTest(order=order):
                    a,pure = sensitivity(order)
                    self.assertEqual([[format(x,".35f") for x in row] for row in a],matrix)
                    self.assertEqual([format(x,".9f") for x in pure],[r[-1] for r in samples])
                    gain = norm(adjugate_inverse(a))
                    self.assertTrue(321314930856 < gain < 321314930857)
                    self.assertTrue(floor < norm(a)*gain < floor+1)


if __name__=="__main__":
    unittest.main()
