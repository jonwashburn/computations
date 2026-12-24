"""Deliberate errors. An altered manuscript or model must be rejected by check_paper.py.

The class Mistakes is different. It shows that common slips change the number, without the manuscript.
"""
import math
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "model")]
import check_paper as c  # noqa: E402
import engine as e  # noqa: E402
import reproduce  # noqa: E402
import results as r  # noqa: E402

TEX = (ROOT / "main.tex").read_text(encoding="utf-8")


class Manuscript(unittest.TestCase):
    def reject(self, old, new):
        self.assertIn(old, TEX, f"test text missing: {old}")
        with self.assertRaises(c.Mismatch):
            c.check(TEX.replace(old, new, 1))

    def test_original_passes(self):
        self.assertEqual(dict(c.check(TEX)), {"table entries": 89, "numbers in sentences": 6, "plotted points": 185, "formula strings": 13,
                                              "formula evaluations": 29})

    def test_wrong_digit_in_every_table(self):
        for old, new in (("$1.33333$", "$1.33334$"), ("$1.1994$", "$1.1995$"), ("$9.8230$", "$9.8330$"),
                         ("$2.6448$", "$2.6449$"), ("$13.74$", "$13.75$")):
            with self.subTest(old):
                self.reject(old, new)

    def test_wrong_sign(self):
        self.reject("$-0.38629$", "$0.38629$")

    def test_wrong_exact_form(self):
        self.reject(r"$1-2\ln2$", r"$1+2\ln2$")

    def test_swapped_rows(self):
        body = c.block(TEX, "table", "observers")
        lines = [x for x in body.splitlines(True) if re.match(r"\s*\$0?\.?\d", x)]
        self.assertGreaterEqual(len(lines), 3)
        swapped = body.replace(lines[1], "@").replace(lines[2], lines[1]).replace("@", lines[2])
        self.assertNotEqual(swapped, body)
        with self.assertRaises(c.Mismatch):
            c.check(TEX.replace(body, swapped))

    def test_changed_setting(self):
        # The numbers a row or column is calculated for must be exact. A rounded one describes another experiment.
        for table, old, new in (("kernel", "$0.5$", "$0$"), ("kernel", "$0.5$", "$1$"), ("observers", "$0.6$", "$1$"),
                                ("observers", "$0.6$", "$0.61$"), ("delay", "$0.25$", "$0.2$"), ("delay", "$0.25$", "$0.25000000000000001$"), ("delay", "$10^4$", "$10^3$"),
                                ("cone", r"$5^\circ$", r"$4^\circ$")):
            body = c.block(TEX, "table", table)
            with self.subTest((table, new)):
                self.assertIn(old, body)
                with self.assertRaises(c.Mismatch):
                    c.check(TEX.replace(body, body.replace(old, new, 1)))

    def test_missing_row(self):
        body = c.block(TEX, "table", "delay")
        line = next(x for x in body.splitlines(True) if "$100$" in x)
        with self.assertRaises(c.Mismatch):
            c.check(TEX.replace(line, "", 1))

    def test_finite_beam_price(self):
        self.reject(r"$\infty$", "$99.9$")

    def test_wrong_sentence_numbers(self):
        self.reject(r"\times10^{-31}$ J", r"\times10^{-30}$ J")
        self.reject("$1.765$", "$1.756$")

    def test_bent_curve(self):
        self.reject("(6.00,9.974)", "(6.00,9.874)")
        self.reject("(6.00,9.974)", "(6.00,9.975)")
        self.reject("(6.00,9.974)", "")
        self.reject("(6.00,9.974)", "(6.00000000000000001,9.974)")
        self.reject("(5.75,9.608) (6.00,9.974)", "(6.00,9.974) (5.75,9.608)")

    def test_extra_and_missing_columns(self):
        self.reject("$1.33333$ & $1.33333$", "$1.33333$ & $1.33333$ & $0$")
        self.reject("$10.4547$ & $9.9453$", "$10.4547$")

    def test_wrong_displayed_formulas(self):
        for old, new in (
            (r"\Lambda(x)=1+\frac x3+2(1-x)", r"\Lambda(x)=1-\frac x3+2(1-x)"),
            (r"\Gamma(A,B)=2m^2\big[\,2\Sh(A,B)", r"\Gamma(A,B)=2m^2\big[\,\Sh(A,B)"),
            (r"\Gamma(A,B)=2m^2\big[", r"\Gamma(A,B)=m^2\big["),
            (r"\Gamma=4m^2h(p).", r"\Gamma=2m^2h(p)."),
            (r"\|M_n(B)-M_n(A)\|^2}{n(n-1)} .", r"\|M_n(B)-M_n(A)\|^2}{n(n+1)} ."),
            (r"W_\infty=\frac83G\Gamma/T", r"W_\infty=\frac43G\Gamma/T"),
            (r"\frac{25}{12}-\frac{\ln2}3+O", r"\frac{25}{12}+\frac{\ln2}3+O"),
            (r"\frac{v^2}{s(s^2-v^2)}", r"\frac{v^2}{s(s^2+v^2)}"),
            (r"N'(s)=\frac{2G}{\pi\hbar}\int\frac{C(v)}{s-v}", r"N'(s)=\frac{G}{\pi\hbar}\int\frac{C(v)}{s-v}"),
            (r"N(s)=\frac{2G\Gamma}{\pi\hbar}\left[\ln\frac sT", r"N(s)=\frac{G\Gamma}{\pi\hbar}\left[\ln\frac sT"),
            (r"\dd\nu(\omega)=\frac{G}{\pi\hbar}", r"\dd\nu(\omega)=\frac{G}{2\pi\hbar}"),
            (r"\dd\mu(\vv)=\frac M4(1-z)^2", r"\dd\mu(\vv)=\frac M2(1-z)^2"),
            (r"Y(u)=M-\frac{4M}{D(1-z^2)}", r"Y(u)=M+\frac{4M}{D(1-z^2)}"),
            (r"(1+c)^2\ln\frac{1+c}{1-c}-2c\right]", r"(1+c)^2\ln\frac{1+c}{1-c}+2c\right]"),
            (r"{2m^2\,[2\Sh(A,B)-\Sh(A,A)-\Sh(B,B)]} .", r"{[2\Sh(A,B)-\Sh(A,A)-\Sh(B,B)]} ."),
        ):
            with self.subTest(old):
                self.reject(old, new)

    def test_missing_marker(self):
        self.reject("% end:kernel\n", "")


class Formula(unittest.TestCase):
    def test_kernel_with_wrong_logarithm(self):
        def wrong(x):
            return 1 + x / 3 + (2 * (1 - x) * math.log(1 - x) if x < 1 else 0)
        with mock.patch.object(e, "sky_kernel", wrong), self.assertRaises(c.Mismatch):
            c.check(TEX)

    def test_entropy_in_bits(self):
        right = e.shannon
        with mock.patch.object(e, "shannon", lambda v: right(v) / math.log(2)), self.assertRaises(c.Mismatch):
            c.check(TEX)

    def test_frequency_weight(self):
        # Counting energy where quanta belong makes the count level off.
        with mock.patch.object(e, "distance", e.work), self.assertRaises(c.Mismatch):
            c.check(TEX)

    def test_tension_left_out(self):
        # The two fronts without the strip give another signal, and the manuscript formula is rejected.
        fronts = e.turning_signal_from_source
        with mock.patch.object(c, "FORMULAS", tuple((n, x, f, (lambda u, z: fronts(u, z, strip=False)) if n == "tension signal" else m, p)
                                                    for n, x, f, m, p in c.FORMULAS)), self.assertRaises(c.Mismatch):
            c.check(TEX)

    def test_price_with_odd_multipoles(self):
        def wrong(a, top=400):
            k = e.cone_coefficient(math.cos(math.radians(a)), top)
            return 8 * math.fsum((2 * l + 1) / ((l - 1) * (l + 2)) * k[l] ** 2 for l in range(2, top + 1))
        with mock.patch.object(e, "turning_price_multipoles", wrong), self.assertRaises(c.Mismatch):
            c.check(TEX)


class Mistakes(unittest.TestCase):
    def test_mixed_entropy_without_its_factor_two(self):
        A, B = r.rays(r.PAIR), r.rays(e.mix(0.64, r.PAIR))
        wrong = 8 * (e.contact_entropy(A, B, 4) - e.contact_entropy(A, A, 4) - e.contact_entropy(B, B, 4))
        self.assertLess(wrong, 0)
        self.assertGreater(abs(wrong - e.gamma_sky(A, B)), 1)

    def test_signals_squared_before_adding(self):
        # Adding intensities ray by ray would give 4/3 per ray and lose every cross term.
        A, B = r.rays(r.PAIR), r.rays(e.mix(0.64, r.PAIR))
        self.assertGreater(abs(4 * 4 / 3 - e.gamma_sky(A, B)), 1)


class Stored(unittest.TestCase):
    def test_small_laboratory_values_are_compared(self):
        self.assertEqual(reproduce.compare({"laboratory": {"x": 3e-31}}, {"laboratory": {"x": 3e-31}}), 1)
        with self.assertRaises(SystemExit):
            reproduce.compare({"laboratory": {"x": 3e-31}}, {"laboratory": {"x": 0.0}})

    def test_size_of_the_allowed_difference(self):
        self.assertEqual(reproduce.compare([3.0536153633487], [3.0536153633488]), 1)
        with self.assertRaises(SystemExit):
            reproduce.compare([3.0536153633487], [3.0536153634198])


if __name__ == "__main__":
    unittest.main()
