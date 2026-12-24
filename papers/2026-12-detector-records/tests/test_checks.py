"""Adversarial inputs to the public checks. No third-party test tools required."""
from fractions import Fraction as F
from pathlib import Path
import tempfile
import unittest
import math
import model as m
import consistency as c
import diagnostics as diag
import check_paper as paper


class ExampleTests(unittest.TestCase):
    def test_tables(self):
        self.assertEqual(m.masked('A')[1:],(0,F(1,2),F(1,2),0,0))
        self.assertEqual(m.masked('B')[1:],(F(1,2),0,0,F(1,2),1))
        self.assertEqual(m.window(F(3,5))[3:5],(F(-15,4),F(-5,4)))

    def test_echo(self):
        self.assertEqual(m.echo(F(1,7),2),F(1503469062315649,1628413597910449))
        self.assertEqual(m.echo(0,1),0)
        self.assertEqual(m.echo(1,3),1)
        self.assertEqual(m.width_error(F(1,100000),3,8),F(192,100000))

    def test_reversed_order(self):
        a,b=c.profile(2,0)
        self.assertGreater(c.receiver(a,b,True),.02)
        self.assertLess(c.receiver(a,b,False),1e-12)
        self.assertLess(c.receiver(a,b,True,2),1e-12)
        self.assertGreater(c.receiver(a,b,False,2),.923)

    def test_bad_inputs(self):
        for f,args in [(m.powers,(-1,2)),(m.powers,(2,1)),(m.echo,(F(11,10),2)),
                       (m.echo,(F(-1,3),1)),(m.echo,(F(1,2),-1)),(m.echo,(math.inf,3)),
                       (m.echo,(math.nan,2)),(m.window,(1,)),(m.window,(-1,)),
                       (m.window,(0,2,2)),(m.width_error,(0,1,2)),
                       (m.zero_delay,([1,1],)),(m.zero_delay,([2,-1],)),
                       (m.separated_bound,(1,0,2)),(c.geometry,(5,5,F(1,10))),
                       (c.geometry,(-6,5,F(1,10))),(c.geometry,(1,5,0))]:
            with self.subTest(f=f.__name__,args=args):
                with self.assertRaises(ValueError):
                    f(*args)

    def test_pulse_domain(self):
        for width,speed in [(0,0),(.1,.7),(math.inf,0),(.2,math.nan)]:
            with self.assertRaises(ValueError):
                diag.live([1],width,speed,2,[(1,1)])
        for eps,N in [(0,64),(.25,8),(math.nan,64)]:
            with self.assertRaises(ValueError):
                diag.path_grid(eps,N)

    def test_inconsistent_input(self):
        with self.assertRaises(ArithmeticError):
            c.pulse([1,0,0],0,[1.001],1)
        with self.assertRaises(ArithmeticError):
            c.check(math.nan,1)
        with self.assertRaises(ArithmeticError):
            c.check(math.inf,math.inf)

    def test_critical_points(self):
        self.assertEqual(m.powers(0,2),[1])
        self.assertEqual(m.powers(2,2),[F(2,7),F(3,7),F(2,7)])
        self.assertEqual(m.decimal(F(1,8),2),'0.12')
        self.assertEqual(m.decimal(F(3,8),2),'0.38')


class FaultTests(unittest.TestCase):
    text = Path('main.tex').read_text(encoding='utf8')

    def mutation(self,old,new):
        self.assertIn(old,self.text)
        wrong=self.text.replace(old,new,1)
        self.assertNotEqual(wrong,self.text)
        # Disable the secondary full-file check to exercise the actual comparisons.
        with self.assertRaises(ValueError):
            paper.check_text(wrong,verify_hash=False)

    def test_mirror_clock(self):
        self.mutation('[-15/4,-5/4]','[15/4,5/4]')

    def test_wrong_phase(self):
        self.mutation(r'\pi-y',r'\pi+y')
        self.mutation(r'-2\ii\epsilon\Delta^0',r'+2\ii\epsilon\Delta^0')

    def test_row_swap(self):
        a,b=paper.table_text()[1].splitlines(keepends=True)
        self.mutation(a+b,b+a)

    def test_rounding(self):
        self.mutation('0.923272','0.92327')
        self.mutation('0.431555','0.431556')
        self.mutation('0.00192','0.000192')

    def test_wrong_area(self):
        self.mutation(r'$(\pi,\pi),\ (0,\pi)',r'$(\pi,\pi),\ (\pi,0)')

    def test_wrong_inequality(self):
        self.mutation(r'8smJ<a_*^2/4',r'8smJ>a_*^2/4')
        self.mutation(r'\abs{G_\epsilon-1/Q}\le',r'\abs{G_\epsilon-1/Q}\ge')
        self.mutation('gap exceeds $0.919$','gap is below $0.919$')

    def test_assumptions(self):
        self.mutation(r'M_0\ge\pi',r'M_0\le\pi')
        self.mutation(r'|\alpha|,|\beta|\le M_0',r'|\alpha|,|\beta|\ge M_0')
        self.mutation('The drives conserve','The drives vary')
        self.mutation('distinct orthogonal input','shared input')
        self.mutation('no extra current','a new current')

    def test_agreement_outside_band(self):
        self.assertEqual(m.before_arrival(m.examples()[0]),F(25,49))
        with self.assertRaises(ValueError):
            m.before_arrival([0,0,1])
        self.mutation('B probability $25/49$','B probability $1/49$')
        self.mutation(r'change the delay to $y=2\pi/3$',r'change the delay to $y=\pi/3$')

    def test_provenance(self):
        self.mutation(r'\calc\ Joint probabilities',r'\assumed\ Joint probabilities')

    def test_other_drift(self):
        with self.assertRaisesRegex(ValueError,'Unreviewed'):
            paper.check_text(self.text+'\n')

    def test_wrong_file(self):
        with tempfile.TemporaryDirectory() as d:
            m.generate(d)
            m.write(Path(d)/'crosschecks.csv',['quantity','value'],c.crosschecks())
            m.write(Path(d)/'diagnostics.csv',['quantity','value'],diag.all_rows())
            paper.check_results(Path(d))
            note = Path('README.md').read_text(encoding='utf8')
            paper.check_diagnostic_rows(Path(d),note)
            with self.assertRaisesRegex(ValueError,'README diagnostic'):
                paper.check_diagnostic_rows(Path(d),note.replace('-0.0000048094','0.0000048094'))
            with self.assertRaisesRegex(ValueError,'README assumptions'):
                paper.check_diagnostic_rows(Path(d),note.replace('phases to zero','phases to one'))
            path=Path(d)/'echo.csv'
            path.write_text(path.read_text().replace('1/49','1/48'))
            with self.assertRaisesRegex(ValueError,'echo.csv'):
                paper.check_results(Path(d))
