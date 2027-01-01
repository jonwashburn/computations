"""Failures must be visible even with the article digest replaced in the test."""
from fractions import Fraction as Q
from unittest import TestCase, mock
import hashlib
import check_paper as c

SOURCE = (c.BASE/"main.tex").read_text(encoding="utf-8")


class Changes(TestCase):
    def reject(self, new):
        self.assertNotEqual(new, SOURCE)
        with mock.patch.object(c, "ARTICLE", hashlib.sha256(new.encode()).hexdigest()):
            with self.assertRaisesRegex(ValueError, "changed expression"):
                c.article_checks(new)

    def test_display_changes(self):
        for old, new in [
            (r"\err\le q^n+M", r"\err\ge q^n+M"),
            (r"1-\err\le q^n", r"1-\err\ge q^n"),
            (r"e^{-R}(r/u)^2<1", r"e^{R}(r/u)^2<1"),
            (r"L=-\log", r"L=\log"),
            (r"(P_{12},P_{13},P_{23})=\frac{(y,1,1)}{2+y}", "1"),
            (r"\frac{8E^2}{B}", r"\frac{4E^2}{B}"),
            (r"\frac{4A^2}{B\sigma}", r"\frac{4.0A^2}{B\sigma}"),
            (r"\(1/5\)", r"\(1/3\)"),
            (r"\(2K_n\) & \(1\)", r"\(2K_n\) & \(2\)"),
            (r"M_n/8\le", r"M_n/8\ge"),
            (r"H=-vX+uS", r"H=vX+uS"),
            (r"2\arctan", r"\arctan"),
        ]:
            with self.subTest(old=old):
                self.reject(SOURCE.replace(old, new, 1))

    def test_row_order(self):
        rows = SOURCE.splitlines(keepends=True)
        i = next(k for k, s in enumerate(rows) if s.startswith("First restriction &"))
        rows[i], rows[i+1] = rows[i+1], rows[i]
        self.reject("".join(rows))

    def test_extra_number(self):
        with self.assertRaisesRegex(ValueError, "unreviewed article change"):
            c.article_checks(SOURCE + "37")

    def test_domains(self):
        for f, args in [
            (c.limits, (0,)), (c.limits, (2, 1, 2, 0)),
            (c.limits, (2, -1)), (c.limits, (1, 1, 0)),
            (c.exact_bits, (0,)), (c.exact_bits, (3,)),
            (c.counts, (0,)), (c.shares, (1,)), (c.shares, (0,)),
            (c.turn, (Q(1, 2),)), (c.turn, (-1,)),
            (c.volumes, (1, 0, Q(1, 4), Q(1, 2))),
            (c.volumes, (0, 1, Q(1, 4), Q(1, 2))),
            (c.volumes, (1, 1, 1, Q(1, 2))),
            (c.volumes, (1, 1, Q(1, 4), 0)),
        ]:
            with self.subTest(f=f.__name__, args=args):
                with self.assertRaises(ValueError):
                    f(*args)

    def test_examples(self):
        self.assertEqual(c.limits(1), (4, 4, 4))
        self.assertEqual(c.limits(2), (2, 4, 8))
        self.assertEqual(c.shares(Q(1, 2)), (Q(1, 3), Q(1, 5)))
        self.assertEqual(c.counts(11), (44, 22, 11))
