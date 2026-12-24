import unittest,copy
from pathlib import Path
from model import R,F,Z,S,ONE,PATH,PAIRS,trial,law,generate,turn,minor,rest,tables,recover,product,node
from check_paper import evaluate,FIVE
I=Z(R(),R(1))
def conj(z):return Z(z.r,-z.i)
def read(h):
    # i=0, j=1, k=2. Evaluate the case split using only calls for joint probabilities.
    def p(prefix,edge):
        a=law(h,prefix)
        if not a:raise ValueError("forbidden denominator")
        return 2*law(h,prefix+(edge,))/a
    if not p((),'02') or not p((),'12'):return Z()
    def excess(w,ij,partner):
        return p(w+(ij,),'02')-(p(w,'02')+p(w,partner))/2
    u=('02',)
    im=excess((),'01','12') if p((),'01') else excess(u,'01','12')/S
    y=excess((),'12','01')
    re=excess(u,'12','01')/S-y if p(u,'12') else y
    return Z(re,im)
class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex=(Path(__file__).resolve().parents[1]/'main.tex').read_text()
        cls.generated=generate()
    def mutate(self,a,b,diagnostic):
        self.assertIn(a,self.tex)
        with self.assertRaises(ValueError) as exc: evaluate(self.tex.replace(a,b,1),self.generated)
        self.assertTrue(str(exc.exception).startswith(diagnostic),str(exc.exception))
    def test_typographic_mutants(self):
        checks=['missing exact expression']*2+['figure scale','missing exact expression']+['pair, orientation']*2+['missing exact expression']*2+['third radius']
        for diagnostic,(a,b) in zip(checks,[(r'1-q',r'1+q'),(r'D>0',r'D<0'),(r'1.837',r'1.836'),(r'1/3888',r'1/3889'),
                    (r'\Result{10}{0}',r'\Result{10}{1}'),(r'{1/216}',r'{1/218}'),(r'2P(p,ij)',r'P(p,ij)'),
                    (r'\ii s(1-q)',r'-\ii s(1-q)'),(r'1.061mm',r'1.06mm')],strict=True):
            with self.subTest(a=a):self.mutate(a,b,diagnostic)
    def test_digest(self):
        self.mutate('Exchange Physics','Exchange  Physics','manuscript changed outside the parsed fields')
    def test_specialization(self):
        for q in (0,2,-2):
            with self.assertRaisesRegex(ValueError,'Trial sign'):node(q,('02',))
    def test_swap(self):
        rows=[s for s in self.tex.splitlines() if s.startswith(r'\Result')]
        self.mutate(rows[1]+'\n'+rows[2],rows[2]+'\n'+rows[1],'pair, orientation')
    def test_stale_value(self):
        flawed=copy.deepcopy(self.generated)
        flawed['layers']['-1']['021201']=['0','0']
        with self.assertRaises(ValueError):evaluate(self.tex,flawed)
    def test_impossible(self):
        bad=target=tables()[1].copy()
        bad[('02','12')]=R()
        with self.assertRaises(ValueError):recover(target)
        self.assertEqual(law(trial(1),('01','12','02')),R())
        self.assertEqual(law(trial(-1),('00',)),R())
        with self.assertRaises(ValueError):law(trial(1),('03',))
        with self.assertRaises(ValueError):law(((ONE,ONE),(I,I)),('01',))
        with self.assertRaises(TypeError):R(.5)
    def test_label_after_zero(self):
        for w in [('03',),('01','03'),('00','03'),('01','03','02'),('01',(-1,1))]:
            with self.subTest(w=w):
                with self.assertRaisesRegex(ValueError,'unknown label'):law(trial(1),iter(w))
                with self.assertRaisesRegex(ValueError,'unknown label'):node(1,w)
        self.assertEqual(law(trial(1),iter([(0,2),(1,2),(0,1)])),R())
    def test_cancellation(self):
        # B=i C, B'=0. The real component must still be recovered.
        zero=Z()
        h=((ONE,zero),(ONE+I,ONE-I),(zero,ONE))
        self.assertTrue(law(h,('02',)))
        self.assertFalse(law(h,('02','12')))
        self.assertTrue(read(h).r)
        self.assertEqual(read(h)*Z(rest(h)),minor(h,0,2)*conj(minor(h,1,2)))
    def test_complex_and_zero(self):
        for x,y in [(ONE+I,I),(I,Z()),(ONE,Z()),(Z(),I),(Z(),Z()),(ONE+I,ONE+I)]:
            h=((ONE,Z()),(x,y),(Z(),ONE))
            self.assertEqual(read(h)*Z(rest(h)),minor(h,0,2)*conj(minor(h,1,2)))
    def test_complex_coordinate(self):
        # A non-real middle row catches a missing conjugation in recover itself.
        h=((ONE,Z()),(I,Z()),(Z(),ONE))
        source={w:law(h,w) for n in range(4) for w in product(PAIRS,repeat=n)}
        chart=recover(source)
        self.assertEqual(chart,h)
        self.assertEqual(chart[1],(I,Z()))
        for w,p in source.items():
            self.assertEqual(law(chart,w),p,w)
    def test_nonunitary_basis(self):
        for h in [trial(1),trial(-1),((ONE,I),(ONE+I,ONE),(I,Z()))]:
            g=tuple((Z(R(2))*x,x*I+y) for x,y in h)
            self.assertEqual(rest(g),4*rest(h))
            for w in [('02',),PATH,FIVE,('21','20','01','10','12','21')]:
                self.assertEqual(law(h,w),law(g,w))
    def test_two_vs_three(self):
        for w in product(PAIRS,repeat=2):self.assertEqual(law(trial(1),w),law(trial(-1),w))
        self.assertNotEqual(law(trial(1),PATH),law(trial(-1),PATH))
        self.assertEqual(law(trial(1),('02','12','12')),law(trial(-1),('02','12','12')))
    def test_qbook(self):
        for q in (1,-1):
            h=trial(q)
            for edge in PAIRS:
                i,j=map(int,edge)
                g=turn(h,i,j)
                self.assertEqual(rest(g),rest(h))
                self.assertEqual(minor(g,i,j),minor(h,i,j))
                self.assertEqual(g,turn(h,j,i))

