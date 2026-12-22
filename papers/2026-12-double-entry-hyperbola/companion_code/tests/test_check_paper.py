"""Damages a manuscript in every way we could think of and asks that check_paper.py notices each time.

    python3 tests/test_check_paper.py

The manuscript is tests/stub_paper.tex, a small one. The real one is damaged as well, if it is there: every single printed number,
every cell of every table and every sign in every displayed formula and theorem, one after another. It lies in ../paper/main.tex,
beside the package, and in paper/main.tex in a run of reproduce.py.
"""
import contextlib
import copy
import io
import json
import os
import re
import sys
import tempfile
import unittest
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import check_paper as cp  # noqa: E402


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


FILE = next(p for p in ("out/fixtures.json", "published/fixtures.json") if os.path.isfile(os.path.join(ROOT, p)))      # new numbers, or the published ones
NUMBERS = load(FILE)
STUB = cp.read_source(os.path.join(HERE, "stub_paper.tex"))
MANUSCRIPT = cp.find_manuscript(ROOT)
PLAN = load("tests/stub_map.json")


def defects(tex, numbers=NUMBERS, plan=PLAN):
    return cp.check(tex, numbers, plan)[0]


class Stub(unittest.TestCase):
    def change(self, old, new, count=1, say=None):
        """replaces `old`, which has to be there, and asks for at least one defect that contains `say`"""
        self.assertIn(old, STUB)
        found = defects(STUB.replace(old, new, count))
        self.assertTrue(found, f"not noticed: {old} -> {new}")
        if say:
            self.assertTrue(any(say in d for d in found), found)

    def test_the_undamaged_manuscript_passes(self):
        self.assertEqual(defects(STUB), [])

    # --- signs
    def test_sign_of_a_fraction(self):
        self.change(r"other_side_W}{-\frac{3}{4}}", r"other_side_W}{\frac{3}{4}}", say="computed -3/4")

    def test_sign_of_a_decimal(self):
        self.change("{-0.1340}", "{0.1340}", say="wrong sign")
        self.change("{-0.75}", "{0.75}", say="wrong sign")

    def test_sign_of_a_cut_decimal(self):
        self.change(r"{-0.133\ldots}", r"{0.133\ldots}", say="wrong sign")

    def test_sign_in_a_table(self):
        self.change("points.i.J}{-1}", "points.i.J}{1}", say="points.i.J")

    def test_sign_of_a_power(self):
        self.change(r"2.1225\times10^{-6}", r"2.1225\times10^{6}")

    def test_signs_of_a_complex_number(self):
        for old, new in ((r"{-1+\frac{3}{4}i}", r"{-1-\frac{3}{4}i}"), (r"{-1+\frac{3}{4}i}", r"{1+\frac{3}{4}i}"), (r"\frac{272+225i}{353}", r"\frac{272-225i}{353}"), ("{0.7705+0.6374i}", "{0.7705-0.6374i}"), (r"{2\pi i}", r"{-2\pi i}")):
            self.change(old, new, say="computed")

    # --- digits and rounding
    def test_last_digit(self):
        for old, new in (("{-0.1340}", "{-0.1341}"), ("{-0.1340}", "{-0.1339}"), ("{42.9799}", "{42.9798}"), (r"{2.1225\times", r"{2.1226\times"), ("{0.0009}", "{0.0008}"), ("{1.7512}", "{1.7511}"), ("{5.196}", "{5.197}"), ("{0.7705+", "{0.7706+")):
            self.change(old, new)

    def test_cut_instead_of_rounded(self):
        self.change("{-0.1340}", "{-0.1339}")
        self.change(r"{-0.133\ldots}", r"{-0.134\ldots}")

    def test_fractions(self):
        for old, new in (("two.J}{1/4}", "two.J}{1/5}"), ("two.J}{1/4}", "two.J}{3/4}"), ("{25/12}", "{25/13}"), ("{25/12}", "{-25/12}"), (r"two.W}{\frac{3}{4}}", r"two.W}{\frac{4}{3}}"), ("two.J}{1/4}", "two.J}{1/0}")):
            self.change(old, new)

    def test_integers(self):
        for old, new in (("{2{,}000}", "{2{,}001}"), ("{2{,}000}", "{20{,}00}"), ("{2{,}000}", "{200}"), ("J.re}{-1}", "J.re}{-2}")):
            self.change(old, new)

    def test_too_few_digits(self):
        self.change("{1.7512}", "{2}", say="one digit")
        self.change("{0.8756}", "{0.9}", say="one digit")
        self.change("{0.8756}", "{0.0}", say="zero")

    def test_one_digit_that_is_the_whole_number(self):
        """3/5 may be printed as 0.6; an uncertainty may have one digit, if it is the right one"""
        for key, good, bad in (("mass_shell.cases.z_2.speed", ("0.6", "3/5", "0.60"), ("0.7", "0.5", "0.61", "-0.6", "2/3")),
                               ("solar_tests.measured.redshift_error", ("6", "6.0"), ("7", "-6", "5.9"))):
            for t in good:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
            for t in bad:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")

    def test_closed_forms(self):
        for old, new in ((r"{3\sqrt{3}}", r"{3\sqrt{2}}"), (r"{3\sqrt{3}}", r"{2\sqrt{3}}"), (r"{3\sqrt{3}}", r"{-3\sqrt{3}}"), (r"{3\sqrt{3}}", r"{\sqrt{3}}"), (r"{2\pi i}", r"{\pi i}"), (r"{2\pi i}", r"{2\pi}"), (r"{\frac{\sqrt{3}}{2}-1}", r"{\frac{\sqrt{3}}{2}+1}")):
            self.change(old, new, say="computed")

    # --- inequalities
    def test_flipped_inequality(self):
        self.change("{<10^{-14}}", "{>10^{-14}}", say="wrong way")
        self.change("{<10^{-14}}", r"{\ge 10^{-14}}", say="wrong way")

    def test_tightened_or_loosened_limit(self):
        self.change("{<10^{-14}}", "{<10^{-16}}", say="tested limit")
        self.change("{<10^{-14}}", "{<10^{-3}}", say="tested limit")

    def test_a_miss_printed_as_a_number(self):
        self.change("{<10^{-14}}", r"{1.4\times10^{-49}}", say="rounding of the machine")

    def test_ranges(self):
        for old, new in ((r"{J \ge 0}", r"{J \le 0}"), (r"{J \ge 0}", "{J > 0}"), (r"{-2 \le J \le 0}", r"{-2 \ge J \ge 0}"), (r"{-2 \le J \le 0}", r"{-2 \le J \le 1}"), (r"{J \le -2}", r"{J \le 2}"), ("{-J-2}", "{-J+2}")):
            self.change(old, new)

    def test_an_inequality_for_an_ordinary_number(self):
        self.assertEqual(defects(STUB.replace("bending_arcsec}{0.8756}", "bending_arcsec}{<1}")), [])
        self.change("bending_arcsec}{0.8756}", "bending_arcsec}{<0.8}", say="does not hold")
        self.change("bending_arcsec}{0.8756}", "bending_arcsec}{>0.9}", say="does not hold")
        self.change("bending_arcsec}{0.8756}", "bending_arcsec}{<50}", say="factor of ten")

    # --- tables
    ROW = {"turn": r"turn & $\val{contours.kinds.turn.J}{-2 \le J \le 0}$ & \val{contours.kinds.turn.price}{0} & $\val{surface.points.i.J}{-1}$ \\",
           "boost": r"boost & $\val{contours.kinds.boost.J}{J \ge 0}$ & $\val{contours.kinds.boost.price}{J}$ & \val{surface.points.six.J}{25/12} \\[2pt]"}

    def test_two_rows_change_places(self):
        a, b = self.ROW["turn"], self.ROW["boost"]
        self.assertIn(a, STUB)
        self.assertIn(b, STUB)
        found = defects(STUB.replace(a, "@@@").replace(b, a).replace("@@@", b))
        self.assertTrue(any("row 2" in d for d in found) and any("row 3" in d for d in found), found)

    def test_two_labels_change_places(self):
        found = defects(STUB.replace("turn & $", "@@@ & $").replace("boost & ", "turn & ").replace("@@@ & ", "boost & "))
        self.assertTrue(any("row 2, column 1: 'boost', in the list 'turn'" in d for d in found), found)

    def test_two_laws_change_places(self):
        found = defects(STUB.replace("cost and skew &", "@@@ &").replace("clocks alone &", "cost and skew &").replace("@@@ &", "clocks alone &"))
        self.assertEqual(len([d for d in found if "tab:sun" in d]), 2, found)

    def test_two_headings_change_places(self):
        self.change("Kind & Cost & Price &", "Kind & Price & Cost &", say="row 1, column 2: 'Price', in the list 'Cost'")
        self.change(r"Example \\", r"An example \\", say="row 1, column 4")

    def test_two_printed_values_change_places(self):
        found = defects(STUB.replace("points.i.J}{-1}", "points.i.J}{25/12}").replace("points.six.J}{25/12}", "points.six.J}{-1}"))
        self.assertEqual(len([d for d in found if "surface.points." in d]), 2, found)

    def test_two_whole_cells_change_places(self):
        found = defects(STUB.replace(r"$\val{surface.points.i.J}{-1}$", "@@@").replace(r"\val{surface.points.six.J}{25/12}", r"$\val{surface.points.i.J}{-1}$").replace("@@@", r"\val{surface.points.six.J}{25/12}"))
        self.assertEqual(len([d for d in found if "column 4" in d]), 2, found)

    def test_two_columns_change_places(self):
        self.change(r"$\val{contours.kinds.turn.J}{-2 \le J \le 0}$ & \val{contours.kinds.turn.price}{0}", r"\val{contours.kinds.turn.price}{0} & $\val{contours.kinds.turn.J}{-2 \le J \le 0}$", say="column 2")

    def test_a_column_is_missing(self):
        self.change(r" & \val{contours.kinds.turn.price}{0}", "", say="3 columns, 4 in the list")

    def test_a_row_is_missing(self):
        self.change(self.ROW["turn"], "", say="3 rows, 4 in the list")

    def test_a_row_is_there_twice(self):
        self.change(self.ROW["turn"], self.ROW["turn"] + "\n" + self.ROW["turn"], say="5 rows, 4 in the list")

    def test_a_small_table_in_the_text(self):
        """one without a caption and a label, which holds formulas and no computed number"""
        self.change(r"$z \to -z$", r"$z \to z$", say="after tab:words, row 2, column 2")
        self.change(r"other side & $z \to 1/z$ \\ ", "", say="after tab:words: 1 rows, 2 in the list")
        plan = copy.deepcopy(PLAN)
        del plan["tables"]["after tab:words"]
        self.assertTrue(any("after tab:words: this table is not in the list" in d for d in defects(STUB, plan=plan)))

    def test_a_table_is_missing_or_new(self):
        i, j = STUB.index(r"\begin{table}"), STUB.index(r"\end{table}") + len(r"\end{table}")
        self.assertTrue(any("not in the paper" in d for d in defects(STUB[:i] + STUB[j:])))
        self.assertTrue(any("not in the list" in d for d in defects(STUB.replace("tab:kinds", "tab:other"))))
        with self.assertRaises(ValueError):                               # the second would hide the first
            defects(STUB.replace("tab:sun", "tab:kinds"))

    # --- formulas and theorems
    def test_a_sign_in_a_formula(self):
        for old, new, name in (("1 + J + W,", "1 + J - W,", "eq:back"), ("= 1 + J - W .", "= 1 - J - W .", "eq:back"), ("(1+J)^2 - W^2 = 1", "(1+J)^2 + W^2 = 1", "eq:hyperbola"), ("(1+J)^2 - W^2 = 1", "(1-J)^2 - W^2 = 1", "eq:hyperbola"),
                               (r"J\,(J+2)", r"J\,(J-2)", "after eq:hyperbola"), ("$W(1/z) = -W(z)$", "$W(1/z) = W(z)$", "thm:sides"), ("$J(1/z) = J(z)$", "$J(1/z) = -J(z)$", "thm:sides"), (r"$z \ne 0$", "$z > 0$", "thm:sides")):
            self.change(old, new, say=f"{name}: another formula")

    def test_a_number_in_a_formula(self):
        for old, new in ((r"\frac1z = 1", r"\frac1z = 2"), ("W^2 = 1 .", "W^2 = 0 ."), ("4z^2", "2z^2"), ("(J+2). ", "(J+1). "), ("(z+1)^2}", "(z+1)}"), ("$J(1/z) = J(z)$", "$J(2/z) = J(z)$")):
            self.change(old, new, say="another formula")

    def test_a_formula_or_a_theorem_is_missing_or_new(self):
        self.change(r"\[ W^2 = \frac{(z-1)^2 (z+1)^2}{4z^2} = J\,(J+2). \]", "", say="after eq:hyperbola: in the list of formulas, not in the paper")
        self.change(r"\begin{proof}", r"\begin{proof} \[ J = 0 \]", say="after eq:hyperbola: another formula")
        self.change(r"\begin{proof}", r"\begin{proof} \[ J = 0 \]", say="after eq:hyperbola, 2: this formula is not in the list")
        self.change(r"$W(1/z) = -W(z)$", "", say="thm:sides: another formula")
        self.change(r"\begin{theorem}[Two sides]\label{thm:sides}", r"\begin{theorem}[Two sides]\label{thm:other}", say="thm:other: this statement is not in the list")
        self.change(r"\end{theorem}", "\\end{theorem}\n\\begin{corollary}\\label{cor:new} $J = 0$ \\end{corollary}", say="cor:new: this statement is not in the list")
        for old, new in ((r"\begin{equation}\label{eq:back}", r"\begin{equation*}"), ("eq:back", "eq:front")):
            text = STUB.replace(old, new)
            self.assertTrue(any("eq:back: in the list of formulas, not in the paper" in d for d in defects(text if "*" not in new else text.replace("\\end{equation}\n\\begin{theorem}", "\\end{equation*}\n\\begin{theorem}"))), new)
        with self.assertRaises(ValueError):
            defects(STUB.replace("eq:hyperbola", "eq:back"))

    def test_a_formula_in_the_other_forms(self):
        """$$ $$, a starred environment and \\( \\) are read like the others"""
        self.assertEqual(defects(STUB.replace(r"\[ W^2", "$$ W^2").replace(r"(J+2). \]", "(J+2). $$").replace("$J(1/z) = J(z)$", r"\(J(1/z) = J(z)\)")), [])
        self.assertEqual(defects(STUB.replace(r"\[ W^2", r"\begin{align*} W^2").replace(r"(J+2). \]", r"(J+2). \end{align*}")), [])
        self.assertTrue(defects(STUB.replace(r"\[ W^2", r"\begin{align*} -W^2").replace(r"(J+2). \]", r"(J+2). \end{align*}")))

    def test_another_layout_is_the_same_formula(self):
        for old, new in (("1 + J + W,", r"1+J\;+\;W,"), (r"\qquad", r"\quad"), ("(1+J)^2", r"\bigl(1+J\bigr)^2"), ("= 1 .", "= 1,"), (r"J\,(J+2)", r"J (J+2)"), ("z = 1 + J + W", "z &= 1 + J + W")):
            self.assertIn(old, STUB)
            self.assertEqual(defects(STUB.replace(old, new, 1)), [], new)

    # --- where numbers come from
    def test_a_tag_is_missing(self):
        self.change(r"\caption{Three kinds. \Calc}", r"\caption{Three kinds.}", say="does not say so")

    def test_a_tag_is_wrong(self):
        self.change(r"{0.00012} & \Input", r"{0.00012} & \Calc", say="[Model input] number and is marked")
        self.change(r"{0.8756} & \Calc", r"{0.8756} & \Assumed", say="[Calculated] number and is marked")

    # --- keys
    def test_unknown_key(self):
        self.change("surface.points.two.J}", "surface.points.twelve.J}", say="no number with this key")
        self.change("surface.points.two.J}", "surface.points.two}", say="group")
        self.change("surface.points.two_i.J.im}", "surface.points.two_i.J.up}", say="no number with this key")

    def test_right_number_wrong_key(self):
        self.change(r"other_side_W}{-0.75}", r"other_side_J}{-0.75}", say="computed 1/4")
        self.change("two_i.J.im}{3/4}", "two_i.J.re}{3/4}", say="computed -1")

    def test_unreadable_number(self):
        for bad in ("{about 0.8756}", "{0.8.756}", r"{1/2\pi}", r"{\sqrt{-3}}", "{0.8756?}"):
            self.change("{0.8756}", bad, say="cannot read")
        self.change(r"\frac{272+225i}{353}", r"\frac{272+225i}{353i}", say="cannot read")

    # --- numbers without a key
    def test_numbers_without_a_key(self):
        for new in ("0.501", r"$10^{-7}$", r"$3\times10^{8}$", "12{,}345", "12,345", "1024", r"$\frac{17}{32}$", r"$\frac9{25}$", r"$\frac1{27}$", r"$\frac{17}8$", r"$\tfrac{25}{3}$", "17/32", "99.5", r"$\frac{40+9i}{41}$", r"$\frac{40+9\,\mathrm{i}}{41}$", "$(272+225i)/353$"):
            found = defects(STUB.replace("nothing here is a result", f"nothing here is {new}"))
            self.assertTrue(any("has no key" in d for d in found), new)

    def test_a_list_is_read_number_by_number(self):
        found = defects(STUB.replace("nothing here is a result", r"nothing here is $1,2,12,120,1680,\dots$"))
        self.assertEqual([re.search(r"the number (\S+) has no key", d)[1] for d in found], ["120", "1680"])

    def test_an_angle_with_digits_behind_the_point(self):
        found = defects(STUB.replace("nothing here is a result", r"nothing here is $39.60^\circ$"))
        self.assertTrue(any("39.60 has no key" in d for d in found), found)

    def test_a_number_that_only_looks_like_a_year(self):
        for new in ("$1928$", "$n=2000$", "1680 histories", "2050", r"$1950\,\mathrm{GeV}$", "$x_{2020}$"):
            found = defects(STUB.replace("nothing here is a result", f"nothing here is {new}"))
            self.assertTrue(any("has no key" in d for d in found), new)

    def test_harmless_numbers_pass(self):
        for new in ("(1957)", "Nobody in 1913, 1957 or 2007 knew", r"22 December 2026\par", r"at $60^\circ$, $90^\circ$ and $120^\circ$", r"$180^{\circ}$", "120 degrees", "in 2007", r"$\frac{1}{2}$", r"$\frac12$", r"$\frac83$", r"$\frac1{12}$", r"$\frac1{2\pi}$", "12 histories", r"\cite[p.~345]{a}", r"\hspace{12.5pt}", "arXiv:hep-th/0501052",
                    r"\url{https://arxiv.org/abs/1234.56789}", r"$u_0 v_1$", r"$4\pi$", r"$\frac{(z-1)^2}{2z}$", r"$\frac{3+4i}{5}$", r"$\frac{15\pi}{4}$"):
            self.assertEqual(defects(STUB.replace("nothing here is a result", f"nothing here is a result, {new}")), [], new)

    def test_a_key_is_taken_off(self):
        self.change(r"\val{solar_tests.measured.mercury_arcsec}{42.9799}", "42.9799", say="has no key")

    def test_a_listed_number_disappears(self):
        self.change("The page number 144 of a book is listed as allowed.", "", say="does not print it")

    def test_a_number_that_must_be_printed(self):
        self.change(r"has the cost \val{surface.points.two.J}{1/4}", "has a cost", say="has to print")

    def test_commented_out(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "main.tex")
            with open(p, "w", encoding="utf-8") as f:
                f.write(STUB.replace("The exchange $z=2$ has the cost", "%The exchange $z=2$ has the cost"))
            self.assertTrue(any("has to print" in x for x in defects(cp.read_source(p))))

    def test_included_files_are_read(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "part.tex"), "w", encoding="utf-8") as f:
                f.write(r"A trade by the same ratio costs $\val{contours.trades.x_2.J}{+9/4}$.")
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(STUB.replace(r"\begin{thebibliography}", "\\input{part}\n\\begin{thebibliography}"))
            self.assertTrue(any("contours.trades.x_2.J" in x for x in defects(cp.read_source(os.path.join(d, "main.tex")))))
            for text, error in ((r"\input{nowhere}", FileNotFoundError), (r"\input{main}", ValueError), ("\\input\n{part}", ValueError)):
                with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                    f.write(text)
                with self.assertRaises(error):
                    cp.read_source(os.path.join(d, "main.tex"))

    def test_a_defect_is_reported_where_it_stands(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "sections"))
            files = {"main.tex": "\\begin{document}\nfirst % \\input{no}\n\\input{sections/one} and 0.111 behind\n0.222\n\\end{document}",
                     "sections/one.tex": "0.333\nnothing\n0.444 \\input{sections/two} 0.555\n0.666", "sections/two.tex": "x\n0.777"}
            for name, text in files.items():
                with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                    f.write(text)
            tex = cp.read_source(os.path.join(d, "main.tex"))
            found = {shown: cp.place_of(tex, i) for shown, i in cp.bare_numbers(tex)}
            one, two = os.path.join("sections", "one.tex"), os.path.join("sections", "two.tex")
            self.assertEqual(found, {"0.333": one + ":1", "0.444": one + ":3", "0.777": two + ":2", "0.555": two + ":2", "0.666": one + ":4", "0.111": one + ":4", "0.222": "main.tex:4"})

    # --- the numbers change, the manuscript does not
    def test_changed_numbers(self):
        for path, new in (("swap.examples.two.other_side_W", {"value": [0.75, 0.0], "exact": ["3/4", "0"]}), ("surface.points.two.J", {"value": [0.2, 0.0], "exact": ["1/5", "0"]}), ("contours.turns.deg_30.J", {"value": -0.1345}),
                          ("four_point.checks.bend.worst_miss", {"value": 2e-14}), ("dissipation.random_pairs.tested", {"value": 2001, "exact": "2001"}), ("triangle.cases.r_ln4.exp_i_phi", {"value": [0.77, 0.63], "exact": ["271/353", "225/353"]}),
                          ("winding.both_ends.total", {"value": [0.0, 12.566370614359172]})):
            n = copy.deepcopy(NUMBERS)
            cp.look_up(n, path).update(new)
            self.assertTrue(any(path in d or path.split(".")[-1] in d for d in defects(STUB, n)), path)


class CommandLine(unittest.TestCase):
    def run_it(self, text):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(text)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cp.main(["--paper", os.path.join(d, "main.tex"), "--map", os.path.join(HERE, "stub_map.json"), "--numbers", os.path.join(ROOT, FILE)])
            return code, out.getvalue()

    def test_exit_codes(self):
        self.assertEqual(self.run_it(STUB)[0], 0)
        self.assertEqual(self.run_it(STUB.replace("{1.7512}", "{1.7513}"))[0], 1)

    def test_a_manuscript_that_cannot_be_read(self):
        for text, say in ((STUB.replace("{1.7512}", "{1.7512"), "not closed"), ("", "holds no"), (STUB.replace("In 1916,", r"In 1916, \input{nowhere}"), "not there")):
            code, out = self.run_it(text)
            self.assertEqual(code, 1, text[:40])
            self.assertIn(say, out)


class WhereTheManuscriptLies(unittest.TestCase):
    def test_beside_the_package_and_in_a_run(self):
        with tempfile.TemporaryDirectory() as d:
            def put(*path):
                os.makedirs(os.path.join(d, *path[:-1]), exist_ok=True)
                with open(os.path.join(d, *path), "w", encoding="utf-8") as f:
                    f.write("x")
            package, run = os.path.join(d, "package"), os.path.join(d, "run")
            os.makedirs(run)
            put("package", "published", "fixtures.json")
            self.assertEqual((cp.find_manuscript(package), cp.find_manuscript(run)), (None, None))
            put("paper", "main.tex")
            self.assertTrue(os.path.samefile(cp.find_manuscript(package), os.path.join(d, "paper", "main.tex")))
            self.assertIsNone(cp.find_manuscript(run))                    # a run without the paper takes none from outside
            put("run", "paper", "main.tex")
            self.assertTrue(os.path.samefile(cp.find_manuscript(run), os.path.join(run, "paper", "main.tex")))


class Printing(unittest.TestCase):
    def test_ways_to_print_one_number(self):
        good = {"swap.examples.two.other_side_W": ["-3/4", r"-\tfrac{3}{4}", r"-\dfrac34", "$-0.75$", "\u22120.75", "-0.750", r"\approx -0.75", r"{-}0.75", r"\mathbf{-0.75}"],
                "solar_tests.laws.cost_and_skew.redshift": [r"2.12\times10^{-6}", r"2.1225 \cdot 10^{-6}", "0.0000021225", "0.00000212"],
                "dissipation.random_pairs.tested": ["2000", "2{,}000", "2,000", r"2\,000"],
                "four_point.checks.bend.worst_miss": ["<10^{-14}", r"< 10^{-14}", r"\lt 10^{-14}", r"<1.0\times10^{-14}"], "four_point.checks.bend.bound": ["<10^{-14}", r"\le 10^{-14}", "10^{-14}"],
                "triangle.cases.r_ln4.phi_deg": ["39.6", "39.598", "40", "39.5978"], "schwarzschild.places.light_ring.closest_aim": [r"3\sqrt3", r"\sqrt{27}", "5.2", ">5"],
                "triangle.cases.r_ln2.exp_i_phi": [r"\frac{40+9i}{41}", "(40+9i)/41", r"\tfrac{40}{41}+\tfrac{9}{41}\,i", "0.976+0.220i", r"0.9756+0.2195\,\mathrm{i}"], "winding.one_end.total": [r"-2\ln2", r"-2\ln{2}", "-1.3863"],
                "surface.points.i.W": ["i", r"\mathrm{i}"], "surface.points.two_i.W": [r"\frac54i", r"\frac{5i}{4}", "5i/4", "1.25i"]}
        for key, texts in good.items():
            for t in texts:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
        bad = {"swap.examples.two.other_side_W": ["-3/5", "-0.74", "-0.751", "-1", "3/4", "0.75"], "solar_tests.laws.cost_and_skew.redshift": [r"2.12\times10^{-5}", r"2.13\times10^{-6}", "0.000002"],
               "dissipation.random_pairs.tested": ["2{,}001", "2.000", "200"], "four_point.checks.bend.bound": [">10^{-14}", "<10^{-13}", "10^{-13}", "10^{14}"], "four_point.checks.bend.worst_miss": ["10^{-14}", ">10^{-14}"],
               "triangle.cases.r_ln4.phi_deg": ["39.5", "39.597", "41", "4"], "schwarzschild.places.light_ring.closest_aim": [r"3\sqrt2", r"\sqrt{26}", "5.1", "<5", ">0.1"],
               "triangle.cases.r_ln2.exp_i_phi": [r"\frac{9+40i}{41}", "(40+9i)/40", "0.976", "0.976+0.221i", "0.220+0.976i"], "winding.one_end.total": [r"2\ln2", r"-\ln2", "-1.3862"], "surface.points.i.W": ["-i", "1", "2i"], "surface.points.two_i.W": [r"\frac45i", "5/4", "1.26i"]}
        for key, texts in bad.items():
            for t in texts:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")


@unittest.skipUnless(MANUSCRIPT, "no manuscript here")
class Manuscript(unittest.TestCase):
    """damages the real manuscript: every printed number, one at a time"""

    @classmethod
    def setUpClass(cls):
        cls.tex = cp.read_source(MANUSCRIPT)
        cls.plan = load("paper_map.json")

    def test_every_number_is_read(self):
        tex, start = self.tex, cp.body_start(self.tex)
        missed = []
        for key, shown, a, b in cp.values_in(tex, start):
            digit = re.search(r"\d(?=\D*$)", shown)
            wrong = []
            if digit:                                                     # another last digit
                wrong.append(shown[:digit.start()] + str((int(digit[0]) + 5) % 10) + shown[digit.end():])
            leaf = cp.look_up(NUMBERS, key)
            v = leaf.get("value") if isinstance(leaf, dict) else leaf
            if v not in (0, None, [0, 0]) and "<" not in shown and not re.search(r"\\(ln|pi|sqrt)", shown):                   # the other sign
                wrong.append(shown.replace("-", "", 1) if re.match(r"[\s${]*-", shown) else "-" + shown.strip("$"))
            for r1, r2 in (("<", ">"), (r"\le", r"\ge"), (r"\ge", r"\le")):
                if r1 in shown:
                    wrong.append(shown.replace(r1, r2))
            missed += [(key, w) for w in wrong if cp.compare(key, w, NUMBERS) is None]
        self.assertEqual(missed, [])

    def test_every_table_cell(self):
        """in every table of the list: two rows change places, two neighbours in a row change places, a cell is emptied"""
        plan, missed, tried = self.plan["tables"], [], 0
        for name, t in cp.tables_in(self.tex).items():
            if name not in plan:
                continue
            text, rows = cp.flat_matrices(t["text"]), [r["raw"].strip() for r in t["rows"]]
            self.assertEqual(self.found(text, name), [])
            damaged = []
            for a, b in zip(rows, rows[1:]):
                if text.count(a) == text.count(b) == 1:
                    damaged.append((a, text.replace(a, "@@@").replace(b, a).replace("@@@", b)))
            for row in rows:
                cells = cp.cells_of(row)
                for j, c in enumerate(cells):
                    if cp.cell_text(c):
                        damaged.append((c.strip(), text.replace(row, "&".join(cells[:j] + [" "] + cells[j + 1:]), 1)))
                    if j and cp.cell_text(c) != cp.cell_text(cells[j - 1]):
                        damaged.append((c.strip(), text.replace(row, "&".join(cells[:j - 1] + [c, cells[j - 1]] + cells[j + 1:]), 1)))
            self.assertTrue(all(new != text for _, new in damaged), name)                  # the damage has been done
            tried += len(damaged)
            missed += [(name, what) for what, new in damaged if not self.found(new, name)]
        self.assertEqual(missed, [])
        self.assertGreater(tried, 100)

    def test_every_formula(self):
        """in every displayed formula and every theorem: another sign, another digit, one after another"""
        tex, start, missed, tried = self.tex, cp.body_start(self.tex), [], 0
        self.assertEqual(cp.check_formulas(tex, self.plan)[0], [])
        no_formula = re.compile(r"\\label\s*\{[^}]*\}|\\\\\s*\[[^\]]*\]|\\(?:c?ref|eqref|cite\w*)\s*\{[^}]*\}|\\(?:begin|end)\s*\{[^}]*\}(?:\[[^\]]*\])?")
        for places, read in ((cp.DISPLAY, cp.formulas_in), (cp.STATEMENT, cp.statements_in)):
            for m in places.finditer(tex, start):
                text = m[0]
                skip = {i for x in no_formula.finditer(text) for i in range(*x.span())} | {i for *_, a, b in cp.values_in(text) for i in range(a, b)}
                inside = range(len(text)) if places is cp.DISPLAY else [i for x in re.finditer(r"(?<!\\)\$.+?(?<!\\)\$", cp.DISPLAY.sub(lambda d: " " * len(d[0]), text), re.S) for i in range(*x.span())]
                want, first = [f["text"] for f in read(text).values()], True
                for i in inside:
                    other = {"+": "-", "-": "+", "=": "<", "<": ">", ">": "<"}.get(text[i]) or (str((int(text[i]) + 1) % 10) if text[i].isdigit() else None)
                    if i in skip or not other:
                        continue
                    tried += 1
                    wrong = text[:i] + other + text[i + 1:]
                    noticed = [f["text"] for f in read(wrong).values()] != want
                    if first:                                                       # once for each formula through the whole program
                        noticed, first = noticed and len(cp.check_formulas(tex[:m.start()] + wrong + tex[m.end():], self.plan)[0]) > 0, False
                    if not noticed:
                        missed.append(text[max(0, i - 20):i + 20])
        self.assertEqual(missed, [])
        self.assertGreater(tried, 500)

    def found(self, text, name):
        """the defects of one table; one without a label of its own is named after the label before it"""
        alone = name.startswith("after ")
        short = name.split(",")[0]
        whole = "\\label{" + short[6:] + "}" + text if alone else "\\begin{table}" + text + "\\end{table}"
        return cp.check_tables(whole, NUMBERS, {short: self.plan["tables"][name]})[0]


class TheReadme(unittest.TestCase):
    """README.md gives some of the numbers too. Each one stands here with the words around it and with its key; any other number is a defect."""

    SAID = [("and the cost is {} for both of you", "1/4", lambda n: n("surface.points.two.J")), ("Your skew is {},", "3/4", lambda n: n("surface.points.two.W")), ("the other side's is {}.", "-3/4", lambda n: n("surface.points.half.W")),
            ("nothing rounded | {} | no exception | | A real cost", "500", lambda n: n("surface.random_ratios.tested") + n("surface.random_ratios.failed")),
            ("its imaginary part is below {} |", "1e-45", lambda n: n("checks.three_lines.limit")), ("its imaginary part is below  | {} | no exception", "625", lambda n: n("contours.sweep.points") + n("contours.sweep.exceptions")),
            ("the segment from {} to 0,", "-2", lambda n: n("contours.end_points.J_minus_2.J")), ("the segment from  to {},", "0", lambda n: n("contours.end_points.J_0.J")),
            ("along the path | {} | misses", "6", lambda n: n("checks.laps.cases")), ("along the path |  | misses below {} |", "1e-14", lambda n: max(n(f"winding.{k}.check.bound") for k in ("both_ends", "both_ends_three_laps", "both_ends_backwards", "one_end", "one_end_twice", "neither_end"))),
            ("nothing rounded | {} | no exception | | The turn", "300", lambda n: n("two_exchanges.random_pairs.tested") + n("two_exchanges.random_pairs.failed")),
            ("its area added up | {} | misses", "10", lambda n: n("checks.triangle.cases")), ("its area added up |  | misses below {} |", "1e-14", lambda n: n("triangle.check.bound")),
            ("built from the momenta | {} | misses", "18", lambda n: n("four_point.points_tested")), ("built from the momenta |  | misses below {} |", "1e-14", lambda n: n("four_point.checks.gauge.bound")),
            ("from the literature | {} | misses", "18", lambda n: n("four_point.points_tested")), ("from the literature |  | misses below {} |", "1e-14", lambda n: max(n("four_point.checks.skew.bound"), n("four_point.checks.direct.bound"))),
            ("in fractions | {} | no exception", "24", lambda n: n("schwarzschild.empty_space.places_tested") + n("schwarzschild.empty_space.places_failed")),
            ("lies between {} and twice the mean cost | random", "0", lambda n: 0), ("with fifty digits and a slack of {} |", "1e-40", lambda n: Fr(cp.look_up(NUMBERS, "checks.mismatch.limit")["note"].split("a slack of ")[1])),
            ("and a slack of  | {} | no exception", "2,000", lambda n: n("dissipation.random_pairs.tested") + n("dissipation.random_pairs.failed")),
            ("the law gives it the cost {}.", "0", lambda n: n("breaks.at.z_2.law")), ("for costs alone has to, and the answer is {}.", "9/16", lambda n: n("breaks.at.z_2.loop")), ("never negative, and the answer is {}.", "9/8", lambda n: n("breaks.at.z_2.sheets")),
            ("and it is {}. - **Gravitons.**", "-9/16", lambda n: n("breaks.at.z_2.mirror")),
            ("the graviton amplitude by {} percent", "200", lambda n: 100 * n("four_point.wrong_rules.square_of_one_order.relative_miss_at_60_deg")), ("alone misses it by {} percent", "25", lambda n: 100 * n("four_point.wrong_rules.one_order_alone.relative_miss_at_60_deg")),
            ("At {} degrees the square", "60", lambda n: n("four_point.at_angle.deg_60.theta_deg")), ("agrees at all {} points", "18", lambda n: n("four_point.points_tested")),
            ("is bent by {} arcseconds", "1.7512", lambda n: n("solar_tests.laws.cost_and_skew.bending_arcsec")), ("The measured value lies {} of its error away", "0.67", lambda n: TheReadme.errors(n, "cost_and_skew", "bending")),
            ("the bending would be {} arcseconds,", "0.8756", lambda n: n("solar_tests.laws.clock_only.bending_arcsec")), ("arcseconds, {} errors away", "8,333", lambda n: TheReadme.errors(n, "clock_only", "bending")),
            ("would turn by {} arcseconds in a century", "57.31", lambda n: n("solar_tests.laws.no_self_action.mercury_arcsec")), ("and {} are measured", "42.98", lambda n: n("solar_tests.measured.mercury_arcsec")),
            ("has the probability {} in the reversed process", "1/1000", lambda n: n("dissipation.the_two_is_sharp.q_1_1000.q")), ("the factor is {}. Close to", "1.9990", lambda n: n("dissipation.the_two_is_sharp.q_1_1000.excess_over_mean_cost")),
            ("is farther from one than {},", "3/1000", lambda n: n("dissipation.approach.e_1_1000.largest_mismatch")), ("it is {}. ## What the programs", "0.99933", lambda n: n("dissipation.approach.e_1_1000.excess_over_mean_cost")),
            ("You need Python {} or newer", "3.9", lambda n: Fr(39, 10))]

    @staticmethod
    def errors(n, law, effect):
        """how many errors of the measurement a law lies away from the measured value"""
        return abs(n(f"solar_tests.laws.{law}.{effect}_arcsec") - n(f"solar_tests.measured.{effect}_arcsec")) / n(f"solar_tests.measured.{effect}_error")

    @staticmethod
    def number(key):
        leaf = cp.look_up(NUMBERS, key)
        x = leaf.get("exact", leaf["value"])
        if isinstance(x, list):          # a complex number; the README prints real ones only
            assert Fr(x[1]) == 0, key
            x = x[0]
        return Fr(x)

    @staticmethod
    def read():
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            return f.read()

    @classmethod
    def prose(cls):
        """in one line, without commands, and with every formula and name in `` taken out"""
        lines = [line for line in cls.read().split("\n") if not line.startswith("    ")]
        return " ".join(re.sub(r"`[^`]*`", "`", "\n".join(lines)).split())

    def wrong(self, text):
        out = []
        for words, shown, work_out in self.SAID:
            before, after = words.split("{}")
            m = re.search(re.escape(before) + r"(-?[\d.,/e-]*\d)" + re.escape(after), text)
            if not m:
                out.append(f"not found: {words}")
                continue
            value, p = Fr(work_out(self.number)), m[1].replace(",", "")
            decimals = len(p.split(".")[1]) if "." in p else 0
            rounded = value.denominator > 10 ** 6 and re.fullmatch(r"-?\d+(\.\d+)?", p)          # a fraction and a limit have to be met exactly, any other value to the last digit printed
            if m[1] != shown or abs(Fr(p) - value) > (Fr(1, 2 * 10 ** decimals) if rounded else abs(value) / 10 ** 15):
                out.append(f"{words}: {m[1]} is printed, {float(value)} is computed")
            text = text[:m.start(1)] + text[m.end(1):]
        return out + [f"a number that is not in the list: ...{text[max(0, m.start() - 40):m.end() + 20]}..." for m in re.finditer(r"\d[\d.,/]*", text)]

    def test_every_number_is_the_computed_one(self):
        self.assertEqual(self.wrong(self.prose()), [])

    def test_a_wrong_number_is_noticed(self):
        """every digit outside formulas, one after another"""
        text = self.prose()
        places = [i for i, c in enumerate(text) if c.isdigit()]
        self.assertGreater(len(places), 100)
        for i in places:
            self.assertTrue(self.wrong(text[:i] + str((int(text[i]) + 1) % 10) + text[i + 1:]), text[max(0, i - 40):i + 20])
        self.assertTrue(self.wrong(text + " The law misses by 3 errors."))

    def test_the_two_formulas(self):
        """as they stand at the top, on fractions"""
        lines = re.findall(r"^    ([JW]) = (.*?)   +", self.read(), re.M)
        self.assertEqual([n for n, _ in lines], ["J", "W"])
        formulas = {n: f.replace("^", "**").replace("2 z", "2 * z").replace(") (", ") * (") for n, f in lines}
        for z in (Fr(2), Fr(1, 2), Fr(-3), Fr(7, 5), Fr(-2, 9)):
            j, w = (eval(formulas[n], {"__builtins__": {}}, {"z": z}) for n in "JW")
            self.assertEqual((j, w), ((z + 1 / z) / 2 - 1, (z - 1 / z) / 2))
            self.assertEqual(((1 + j) ** 2 - w ** 2, 1 + j + w), (1, z))

    def test_the_files_and_options_it_names(self):
        text = self.read()
        for name in re.findall(r"`((?:tests/)?\w+\.(?:py|json))`", text):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, name)) or name == "fixtures.json", name)
        with open(os.path.join(ROOT, "reproduce.py"), encoding="utf-8") as f:
            program = f.read()
        for option in set(re.findall(r"(?<![\w-])--[a-z][a-z-]+", text)):
            self.assertIn(f'"{option}"', program)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
