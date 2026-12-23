"""Adversarial checks. Run through reproduce.py from a clean directory."""
import pathlib
from fractions import Fraction as F
import unittest
import tempfile
import shutil
import math
from check_paper import check
import model
import consistency

HERE = pathlib.Path(__file__).resolve().parents[1]


class TestChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.tex = self.dir/'main.tex'
        self.csv = self.dir/'angles.csv'
        for name in ('angles.csv', 'main.tex', 'trajectory.csv'):
            shutil.copyfile(HERE/name, self.dir/name)
        self.base = self.tex.read_text('utf8')

    def reject(self, before, after):
        self.assertIn(before, self.base)
        self.tex.write_text(self.base.replace(before, after, 1), encoding='utf8')
        with self.assertRaises(ValueError):
            check(self.tex, self.csv)

    def test_sign(self):
        self.reject(r'x-\beta\mu', r'x+\beta\mu')

    def test_power(self):
        self.reject(r'4-3\beta^2', r'4+3\beta^2')

    def test_normalization(self):
        self.reject(r'4\pi^2\hbar c^3 T', r'2\pi^2\hbar c^3 T')

    def test_absolute_scale(self):
        for strength, mean in ((1, 0.09), (2, 0.18)):
            self.assertAlmostEqual(consistency.absolute_density(strength, .6), mean, places=13)
        self.reject('$0.09$ photons', '$0.18$ photons')

    def test_per_hertz(self):
        self.reject(r'q^2\beta^2}{4}', r'q^2\beta^2}{8}')

    def test_absolute_inputs(self):
        for x, v in ((-1,.6), (math.inf,.6), (1,1), (1,math.nan)):
            with self.assertRaises(ValueError):
                consistency.absolute_density(x, v)
        with self.assertRaises(ValueError):
            consistency.spectrum_integral(.6, samples=10**9)

    def test_inequality(self):
        self.reject('|V|<c', '|V|>c')

    def test_row_swap(self):
        a, b = [s for s in self.base.splitlines() if s.startswith(('$30^', '$60^'))]
        self.reject(a+'\n'+b, b+'\n'+a)

    def test_precision(self):
        self.reject('0.233592', '0.2335920')

    def test_last_digit(self):
        self.reject('0.233592', '0.233593')

    def test_other_text(self):
        self.reject('twelve modes', 'twenty-four modes')

    def test_graph(self):
        self.reject('1-cos(360', '1+cos(360')

    def test_csv(self):
        self.csv.write_text(self.csv.read_text().replace('0.233592', '-0.233592'))
        with self.assertRaises(ValueError):
            check(self.tex, self.csv)

    def test_runaway(self):
        for inputs in ((-3,1,0.6), (90, 1e250, .6), (90,1,-1),
                       (30,1,1.01), (60,0,.6), (60,2,math.nan),
                       (math.inf,1,.5), (30,1,.5,10**9), (30,1,.5,8191)):
            with self.assertRaises(ValueError):
                model.quadrature(*inputs)

    def test_unsupported_series(self):
        for inputs in ((30,F(2)), (15,F(1)), (60,F(1),F(1)), (90,1.5)):
            with self.assertRaises(ValueError):
                model.interval(*inputs)

    def test_straddled_rounding(self):
        with self.assertRaises(ArithmeticError):
            model.rounded(F(1234564,10**7), F(1234566,10**7))

    def test_broadside_and_axis(self):
        self.assertEqual(model.interval(0,F(1)), (0,0))
        self.assertEqual(model.rounded(*model.interval(90,F(1))), '1.000000')

    def test_conjugation_symmetry(self):
        for a in (15,35,55,75):
            self.assertAlmostEqual(model.quadrature(a,1.5,.6),
                                   model.quadrature(180-a,1.5,.6), places=12)
