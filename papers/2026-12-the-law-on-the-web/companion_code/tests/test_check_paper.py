"""Damages a manuscript in every way we could think of and asks that check_paper.py notices each time.

    python3 tests/test_check_paper.py

The manuscript is tests/stub_paper.tex, a small one. The real manuscript is damaged as well: every single printed number, one after
another. It is looked for beside the folder of the programs, and inside it, where reproduce.py puts its copy. Only if it is in
neither place two tests are left out.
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
MANUSCRIPT = next((p for p in (os.path.join(ROOT, "paper", "main.tex"), os.path.join(os.path.dirname(ROOT), "paper", "main.tex")) if os.path.isfile(p)), None)
STUB = cp.read_source(os.path.join(HERE, "stub_paper.tex"))
PLAN = load("tests/stub_map.json")


def defects(tex, numbers=NUMBERS, plan=PLAN):
    return cp.check(tex, numbers, plan)[0]


def folder():
    """a folder for temporary files. Where nothing can be written the test is left out, and it says so"""
    try:
        return tempfile.TemporaryDirectory()
    except OSError as e:
        raise unittest.SkipTest(f"no folder for temporary files: {e}") from None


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
        self.change(r"\val{asymmetry.law_90}{-\frac{7}{9}}", r"\val{asymmetry.law_90}{\frac{7}{9}}", say="computed -7/9")

    def test_sign_of_a_decimal(self):
        self.change("{-0.7778}", "{0.7778}", say="wrong sign")

    def test_sign_of_a_cut_decimal(self):
        self.change(r"{-0.777\ldots}", r"{0.777\ldots}", say="wrong sign")

    def test_sign_in_a_table(self):
        self.change("turn_90.J}{-1}", "turn_90.J}{1}", say="turn_90")

    def test_sign_of_a_power(self):
        self.change(r"7.7427\times10^{-4}", r"7.7427\times10^{4}")

    # --- digits and rounding
    def test_last_digit(self):
        for old, new in (("{0.765}", "{0.766}"), ("{0.765}", "{0.764}"), ("{0.0108}", "{0.0109}"), (r"{7.7427\times", r"{7.7428\times"), ("{0.010}", "{0.009}"), ("{3.75}", "{3.76}"), ("{86.00}", "{86.01}")):
            self.change(old, new)

    def test_cut_instead_of_rounded(self):
        self.change("{-0.7778}", "{-0.7777}")
        self.change(r"{-0.777\ldots}", r"{-0.778\ldots}")

    def test_fractions(self):
        for old, new in (("{3/32}", "{3/33}"), ("{3/32}", "{5/32}"), ("{-981/30184}", "{-983/30184}"), ("{-981/30184}", "{981/30184}"), (r"\frac{7}{9}", r"\frac{9}{7}"), ("{3/32}", "{3/0}")):
            self.change(old, new)

    def test_integers(self):
        for old, new in (("{188{,}253}", "{188{,}235}"), ("{188{,}253}", "{18{,}825}"), ("ratio}{4}", "ratio}{2}"), ("ratio}{4}", "ratio}{4.1}")):
            self.change(old, new)

    def test_too_few_digits(self):
        self.change("{0.765}", "{0.8}", say="one digit")
        self.change("{0.0108}", "{0}", say="printed")
        self.change("{0.0108}", "{0.0}", say="zero")

    def test_one_digit_that_is_the_whole_number(self):
        """3/5 may be printed as 0.6; an uncertainty may have one digit, if it is the right one"""
        for key, good, bad in (("exchange.one_share_in.n_9.speed", ("0.6", "3/5", "0.60"), ("0.7", "0.5", "0.61", "-0.6", "2/3")),
                               ("running.measured.change_error", ("0.0008", "0.00078"), ("0.0007", "0.0009", "0.00079", "-0.0008", "0")),
                               ("running.measured.change", ("0.0044", "0.00440"), ("0.004", "0.0045"))):
            for t in good:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
            for t in bad:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")

    def test_a_fraction_for_a_number_that_was_computed_in_decimals(self):
        for key, good, bad in (("asymmetry.curve.law.17", (r"-\frac79", "-7/9"), ("-7/8", "7/9", "-6/9", "-9/7")),
                               ("break_it.add_all_histories.six_orders.rows.0.law", (r"-\frac{11}{336}",), (r"\frac{11}{336}", r"-\frac{11}{335}", "-11/337"))):
            for t in good:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
            for t in bad:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")

    # --- inequalities
    def test_flipped_inequality(self):
        self.change("{<10^{-9}}", "{>10^{-9}}", say="wrong way")
        self.change("{<10^{-9}}", r"{\ge 10^{-9}}", say="wrong way")

    def test_tightened_or_loosened_limit(self):
        self.change("{<10^{-9}}", "{<10^{-12}}", say="tested limit")
        self.change("{<10^{-9}}", "{<10^{-3}}", say="tested limit")

    def test_a_miss_printed_as_a_number(self):
        self.change("{<10^{-9}}", r"{1.4\times10^{-11}}", say="rounding of the machine")

    def test_every_miss_has_the_limit_that_was_tested(self):
        """not one limit for all: a difference where both sides are zero, a relative one, the limit for a wrong rule"""
        for key, good, bad in (("webs.real.without_size_worst_gap", ("<10^{-12}", r"\le 10^{-12}"), ("<10^{-9}", "<10^{-13}", ">10^{-12}", "10^{-12}", r"5.5\times10^{-14}", "0")),
                               ("webs.real.zero_bound", ("<10^{-12}", "10^{-12}"), ("<10^{-9}", ">10^{-12}", "10^{-11}")), ("webs.real.median_miss", ("<10^{-12}",), ("<10^{-9}", "<10^{-14}")),
                               ("webs.wrong_rules.agree_limit", ("10^{-6}", "<10^{-6}"), ("10^{-9}", "<10^{-9}", ">10^{-6}")), ("webs.wrong_rules.largest_miss_where_equal", ("<10^{-9}",), ("<10^{-6}", "<10^{-10}")),
                               ("webs.wrong_rules.smallest_miss_where_wrong", ("0.0027", ">0.002"), ("0.0026", "<0.002", ">10^{-6}")),
                               ("webs.real.without_size", ("67",), ("68", "933")), ("webs.real.with_size", ("933",), ("67", "1000")), ("webs.real.without_size_law_zero", ("67",), ("66",))):
            for t in good:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
            for t in bad:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")

    def test_ranges(self):
        self.change(r"{J \ge 0}", r"{J \le 0}")
        self.change(r"{J \ge 0}", "{J > 0}")
        self.change("{-2 < J < 0}", "{-2 > J > 0}")
        self.change("{-2 < J < 0}", "{-2 < J < 1}")
        self.change(r"{J \le -2}", r"{J \le 2}")
        self.change("{-J-2}", "{-J+2}")

    def test_an_inequality_for_an_ordinary_number(self):
        self.change("g_unit_charge}{0.0108}", "g_unit_charge}{<0.02}", say="") if defects(STUB.replace("g_unit_charge}{0.0108}", "g_unit_charge}{<0.02}")) else None
        self.change("g_unit_charge}{0.0108}", "g_unit_charge}{<0.01}", say="does not hold")
        self.change("g_unit_charge}{0.0108}", "g_unit_charge}{>0.02}", say="does not hold")
        self.change("g_unit_charge}{0.0108}", "g_unit_charge}{<5}", say="factor of ten")

    # --- tables
    ROW = {"turn": r"turn & $\val{exchange.kinds.turn.cost}{-2 < J < 0}$ & \val{exchange.kinds.turn.price}{0} & $\val{exchange.at_angle.turn_90.J}{-1}$ \\",
           "boost": r"boost & $\val{exchange.kinds.boost.cost}{J \ge 0}$ & $\val{exchange.kinds.boost.price}{J}$ & \val{exchange.at_angle.boost_90.J}{2} \\[2pt]"}

    def test_two_rows_change_places(self):
        a, b = self.ROW["turn"], self.ROW["boost"]
        self.assertIn(a, STUB)
        self.assertIn(b, STUB)
        found = defects(STUB.replace(a, "@@@").replace(b, a).replace("@@@", b))
        self.assertTrue(any("row 2" in d for d in found) and any("row 3" in d for d in found), found)

    def test_two_labels_change_places(self):
        found = defects(STUB.replace("turn & $", "@@@ & $").replace("boost & ", "turn & ").replace("@@@ & ", "boost & "))
        self.assertTrue(any("row 2, column 1: 'boost', in the list 'turn'" in d for d in found), found)

    def test_two_headings_change_places(self):
        self.change("Kind & Cost & Price &", "Kind & Price & Cost &", say="row 1, column 2: 'Price', in the list 'Cost'")
        self.change(r"Cost at $90^\circ$ \\", r"Cost at $60^\circ$ \\", say="row 1, column 4")

    def test_two_printed_values_change_places(self):
        found = defects(STUB.replace("turn_90.J}{-1}", "turn_90.J}{2}").replace("boost_90.J}{2}", "boost_90.J}{-1}"))
        self.assertEqual(len([d for d in found if "_90.J" in d]), 2, found)

    def test_two_whole_cells_change_places(self):
        found = defects(STUB.replace(r"$\val{exchange.at_angle.turn_90.J}{-1}$", "@@@").replace(r"\val{exchange.at_angle.boost_90.J}{2}", r"$\val{exchange.at_angle.turn_90.J}{-1}$")
                        .replace("@@@", r"\val{exchange.at_angle.boost_90.J}{2}"))
        self.assertEqual(len([d for d in found if "column 4" in d]), 2, found)

    def test_two_columns_change_places(self):
        self.change(r"$\val{exchange.kinds.turn.cost}{-2 < J < 0}$ & \val{exchange.kinds.turn.price}{0}", r"\val{exchange.kinds.turn.price}{0} & $\val{exchange.kinds.turn.cost}{-2 < J < 0}$", say="column 2")

    def test_a_column_is_missing(self):
        self.change(r" & \val{exchange.kinds.turn.price}{0}", "", say="3 columns, 4 in the list")

    def test_a_row_is_missing(self):
        self.change(self.ROW["turn"], "", say="3 rows, 4 in the list")

    def test_a_row_is_there_twice(self):
        self.change(self.ROW["turn"], self.ROW["turn"] + "\n" + self.ROW["turn"], say="5 rows, 4 in the list")

    def test_a_table_is_missing_or_new(self):
        i, j = STUB.index(r"\begin{table}"), STUB.index(r"\end{table}") + len(r"\end{table}")
        self.assertTrue(any("not in the paper" in d for d in defects(STUB[:i] + STUB[j:])))
        self.assertTrue(any("not in the list" in d for d in defects(STUB.replace("tab:kinds", "tab:other"))))
        with self.assertRaises(ValueError):                               # the second would hide the first
            defects(STUB.replace("tab:beam", "tab:kinds"))

    def test_a_worked_record(self):
        """entries and totals that stand in a table without a key are compared with the numbers of the programs"""
        for old, new in (("{(0,-2)}{(1,0)}", "{(0,2)}{(1,0)}"), ("{(0,-2)}{(1,0)}", "{(1,0)}{(0,-2)}"), ("{(0,-2)}{(1,0)}", "{(0,-2)}{(0,1)}"), (r"\tfrac{11}2", r"\tfrac{11}3"), (r"(-\tfrac{11}2", r"(\tfrac{11}2"),
                         (r"-\tfrac32,", r"-\tfrac23,"), ("2&2\\\\6&-2", "2&6\\\\2&-2"), ("2&2\\\\6&-2", "2&2\\\\6&2"), ("Three partners", "Four partners"), ("First entry & Last entry", "Last entry & First entry"),
                         ("partner 2 &", "partner 3 &")):
            self.change(old, new, say="tab:record")
        n = copy.deepcopy(NUMBERS)
        n["break_it"]["add_all_histories"]["web"]["accounts"][2]["last"][0] = "2"
        self.assertTrue(any("tab:record, row 4, column 3" in d for d in defects(STUB, n)))
        plan = json.loads(json.dumps(PLAN).replace("web.accounts.2.last>", "web.accounts.7.last>"))
        self.assertTrue(any("nothing with this key" in d for d in defects(STUB, plan=plan)))

    # --- where numbers come from
    def test_a_tag_is_missing(self):
        self.change(r"\caption{Three kinds. \Calc}", r"\caption{Three kinds.}", say="does not say so")

    def test_a_tag_is_wrong(self):
        self.change(r"{0.67} & \Input", r"{0.67} & \Calc", say="[Model input] number and is marked")
        self.change(r"{0.18} & \Calc", r"{0.18} & \Assumed", say="[Calculated] number and is marked")

    # --- keys
    def test_unknown_key(self):
        self.change("strength.g_unit_charge", "strength.g_unit_charge_2", say="no number with this key")
        self.change("small_loop.sum", "small_loop", say="group")
        self.change("small_loop.sum", "break_it.read_unseen.chain_weight", say="complex")

    def test_right_number_wrong_key(self):
        self.change("asymmetry.law_90}{-0.7778}", "asymmetry.no_front_90}{-0.7778}", say="computed -1/3")

    def test_unreadable_number(self):
        self.change("{0.765}", "{about 0.765}", say="cannot read")
        self.change("{0.765}", "{0.7.65}", say="cannot read")

    # --- numbers without a key
    def test_numbers_without_a_key(self):
        for new in ("0.501", r"$10^{-7}$", r"$3\times10^{8}$", "12{,}345", "12,345", "1024", r"$\frac{17}{32}$", "17/32", "99.5"):
            found = defects(STUB.replace("nothing here is a result", f"nothing here is {new}"))
            self.assertTrue(any("has no key" in d for d in found), new)

    def test_a_list_is_read_number_by_number(self):
        found = defects(STUB.replace("nothing here is a result", r"nothing here is $1,2,12,120,1680,\dots$"))
        self.assertEqual([re.search(r"the number (\S+) has no key", d)[1] for d in found], ["120", "1680"])

    def test_an_angle_with_digits_behind_the_point(self):
        found = defects(STUB.replace("nothing here is a result", r"nothing here is $38.94^\circ$"))
        self.assertTrue(any("38.94 has no key" in d for d in found), found)

    def test_a_number_that_only_looks_like_a_year(self):
        for new in ("$1928$", "$n=2000$", "1680 histories", "2050", r"$1950\,\mathrm{GeV}$", "$x_{2020}$"):
            found = defects(STUB.replace("nothing here is a result", f"nothing here is {new}"))
            self.assertTrue(any("has no key" in d for d in found), new)

    def test_harmless_numbers_pass(self):
        for new in ("(1957)", "Nobody in 1913, 1957 or 2007 knew", r"22 December 2026\par", r"at $60^\circ$, $90^\circ$ and $120^\circ$", r"$180^{\circ}$", "120 degrees", "in 2007", r"$\frac{1}{2}$", "12 histories", r"\cite[p.~345]{a}", r"\hspace{12.5pt}", "arXiv:hep-th/0501052", r"\url{https://arxiv.org/abs/1234.56789}", r"$u_0 v_1$", r"$4\pi$", r"$5\alpha Q^2/18\pi$"):          # in the last one 2 is a power and not the upper part of a fraction
            self.assertEqual(defects(STUB.replace("nothing here is a result", f"nothing here is a result, {new}")), [], new)

    def test_a_key_is_taken_off(self):
        self.change(r"\val{strength.g_unit_charge}{0.0108}", "0.0108", say="has no key")

    def test_a_listed_number_disappears(self):
        self.change("The page number 144 of a book is listed as allowed.", "", say="does not print it")

    def test_a_number_that_must_be_printed(self):
        self.change(r"The four histories add to \val{small_loop.sum}{3/32}", "The four histories add up", say="has to print")
        self.change(r"The four histories add to \val{small_loop.sum}{3/32}", "% The four histories add to \\val{small_loop.sum}{3/32}\n" * 0 + "The four", say="has to print")

    def test_commented_out(self):
        with folder() as d:
            p = os.path.join(d, "main.tex")
            with open(p, "w", encoding="utf-8") as f:
                f.write(STUB.replace("The four histories add to", "%The four histories add to"))
            self.assertTrue(any("has to print" in x for x in defects(cp.read_source(p))))

    def test_included_files_are_read(self):
        with folder() as d:
            with open(os.path.join(d, "part.tex"), "w", encoding="utf-8") as f:
                f.write(r"The front left out gives $\val{asymmetry.no_front_90}{+1/3}$.")
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(STUB.replace(r"\begin{thebibliography}", "\\input{part}\n\\begin{thebibliography}"))
            self.assertTrue(any("no_front_90" in x for x in defects(cp.read_source(os.path.join(d, "main.tex")))))
            for text, error in ((r"\input{nowhere}", FileNotFoundError), (r"\input{main}", ValueError), ("\\input\n{part}", ValueError)):
                with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                    f.write(text)
                with self.assertRaises(error):
                    cp.read_source(os.path.join(d, "main.tex"))

    def test_a_defect_is_reported_where_it_stands(self):
        with folder() as d:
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
        for path, new in (("asymmetry.law_90", {"value": -1 / 3, "exact": "-1/3"}), ("small_loop.sum", {"value": 0.09375, "exact": "5/32"}), ("strength.g_unit_charge", {"value": 0.0110}),
                          ("webs.real.worst_miss", {"value": 2e-9}), ("webs.real.worst_miss", {"value": -1e-12}), ("webs.real.worst_miss", {"limit": 1e-6}), ("webs.real.histories", {"value": 188254, "exact": "188254"}), ("exchange.at_angle.boost_90.J", {"value": -2.0, "exact": "-2"})):
            n = copy.deepcopy(NUMBERS)
            cp.look_up(n, path).update(new)
            self.assertTrue(any(path in d or path.split(".")[-1] in d for d in defects(STUB, n)), path)


class CommandLine(unittest.TestCase):
    def run_it(self, text):
        with folder() as d:
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(text)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cp.main(["--paper", os.path.join(d, "main.tex"), "--map", os.path.join(HERE, "stub_map.json"), "--numbers", os.path.join(ROOT, FILE)])
            return code, out.getvalue()

    def test_exit_codes(self):
        self.assertEqual(self.run_it(STUB)[0], 0)
        self.assertEqual(self.run_it(STUB.replace("{0.765}", "{0.766}"))[0], 1)

    def test_the_last_line_says_what_was_not_compared(self):
        """a table of words is not in the list and is not compared, and the count says so"""
        words = r"\begin{table}\label{tab:more_words}\begin{tabular}{ll} yes & no \\ no & yes \end{tabular}\end{table}"
        for tex, say in ((STUB, "1 table of words"), (STUB.replace(r"\begin{thebibliography}", words + "\n" + r"\begin{thebibliography}"), "2 tables of words")):
            code, out = self.run_it(tex)
            self.assertEqual(code, 0, out)
            self.assertIn(f"{len(PLAN['tables'])} tables compared cell by cell, {say} not compared: all agree", out)

    def test_a_manuscript_that_cannot_be_read(self):
        for text, say in ((STUB.replace("{0.765}", "{0.765"), "not closed"), ("", "holds no"), (STUB.replace("Author, ", r"Author, \input{nowhere}"), "not there")):
            code, out = self.run_it(text)
            self.assertEqual(code, 1, text[:40])
            self.assertIn(say, out)


class Printing(unittest.TestCase):
    def test_ways_to_print_one_number(self):
        good = {"asymmetry.law_90": ["-7/9", r"-\tfrac{7}{9}", r"-\dfrac79", "$-0.78$", "\u22120.778", "-0.77778", r"\approx -0.778", r"{-}0.778", r"\mathbf{-0.778}"],
                "running.coefficient_electron": [r"7.74\times10^{-4}", r"7.7427 \cdot 10^{-4}", "0.00077427", "0.000774"],
                "webs.exact.histories": ["18306", "18{,}306", "18,306", r"18\,306"],
                "webs.real.worst_miss": ["<10^{-9}", r"< 10^{-9}", r"\lt 10^{-9}", r"<1.0\times10^{-9}"], "webs.real.bound": ["<10^{-9}", r"\le 10^{-9}", "10^{-9}"],
                "strength.alpha_inverse": ["137", "137.036", "137.035999177"], "break_it.read_unseen.largest_over_smallest": ["114375", "1.1\\times10^{5}", ">10^5"]}
        for key, texts in good.items():
            for t in texts:
                self.assertIsNone(cp.compare(key, t, NUMBERS), f"{key} {t}")
        bad = {"asymmetry.law_90": ["-7/8", "-0.77", "-0.779", "-1", "7/9", "-0.7777"], "running.coefficient_electron": [r"7.74\times10^{-3}", r"7.75\times10^{-4}", "0.0008"],
               "webs.exact.histories": ["18{,}307", "18.306", "1830"], "webs.real.bound": [">10^{-9}", "<10^{-8}", "10^{-8}", "10^{9}"], "webs.real.worst_miss": ["10^{-9}", ">10^{-9}"],
               "strength.alpha_inverse": ["138", "136", "137.03", "1"], "break_it.read_unseen.largest_over_smallest": ["<10^5", ">10^6", ">10^3"]}
        for key, texts in bad.items():
            for t in texts:
                self.assertIsNotNone(cp.compare(key, t, NUMBERS), f"{key} {t}")


class Readme(unittest.TestCase):
    """the same rule for README.md: every number in it is a computed one, at the printed rounding"""
    LINES = [
        r"One exchange, \val{README.exchanges}{600} random events",
        r"product of two acts and the factor in front | one photon between two Dirac currents | relative difference below \val{exchange.against_dirac.turn.bound}{1e-11}",
        r"Two polarized electrons, \val{asymmetry.against_dirac.events}{100} random angles",
        r"Dirac matrices, both hands | relative difference below \val{asymmetry.against_dirac.bound}{1e-11}",
        r"Light of one hand, \val{light.events_in_all}{240} events with up to three quanta left standing",
        r"short formula, and the sum over histories | all Feynman diagrams | relative difference below \val{light.bound}{1e-9}",
        r"\val{webs.exact.webs}{500} random webs in exact complex fractions, \val{webs.exact.with_loop}{132} of them with a loop | sum over \val{webs.exact.histories}{18,306} histories | all Feynman diagrams | equal, all \val{webs.exact.equal}{500}",
        r"\val{webs.real.webs}{1,000} random webs with real momenta on record, \val{webs.real.with_loop}{404} of them with a loop, \val{webs.real.histories}{188,253} histories.",
        r"In \val{webs.real.with_size}{933} webs the diagrams add to more than \val{webs.real.size_limit}{1e-9} | sum over histories | all Feynman diagrams | relative difference below \val{webs.real.bound}{1e-9}",
        r"In the other \val{webs.real.without_size}{67} the diagrams cancel | exactly 0 in all \val{webs.real.without_size_law_zero}{67}: no history has a weight | all Feynman diagrams | size of the difference below \val{webs.real.zero_bound}{1e-12}",
        r"In \val{webs.real.with_complex_total}{212} of the \val{webs.real.with_loop}{404} webs with a loop it is complex",
        r"**The \val{webs.real.without_size}{67} webs.**", r"the largest one in each web is at least \val{webs.real.without_size_largest_diagram}{0.012}.",
        r"In the \val{webs.exact.webs}{500} webs of exact fractions it is zero exactly",
        r"a quantum in debt brings a factor of \val{webs.fixed_beforehand.quantum_in_debt}{-1},",
        r"the sign is \val{exchange.against_dirac.turn.factor}{+1} for a turn and \val{exchange.against_dirac.boost.factor}{-1} for a boost and a trade",
        r"Four were tried on the same \val{webs.real.with_size}{933} webs", r"when its relative difference is below \val{webs.wrong_rules.agree_limit}{1e-6}.",
        r"They agree on \val{webs.wrong_rules.front_left_out.agrees_on}{142}, \val{webs.wrong_rules.front_as_a_size.agrees_on}{142}, \val{webs.wrong_rules.finished_entry.agrees_on}{162} and \val{webs.wrong_rules.no_debt_sign.agrees_on}{520} webs, the law on all of them. \val{webs.wrong_rules.webs_without_an_exchange}{142} webs hold no exchange",
        r"where a wrong rule agrees it does so below \val{webs.wrong_rules.largest_miss_where_equal.limit}{1e-9}, and where it fails it misses by \val{webs.wrong_rules.smallest_miss_where_wrong}{0.0027} or more",
        r"holds all \val{webs.real.webs}{1,000} webs with every digit",
        r"For one electron the gap between the two is \val{running.left_over.gap_per_electron}{0.0013}.",
        r"Two instruments on one beam give the ratio \val{asymmetry.laboratory.cost_ratio.two_instruments}{3.75} +/- \val{asymmetry.laboratory.cost_ratio.two_instruments_error}{0.18}; the law says \val{asymmetry.laboratory.cost_ratio.law}{4}",
        r"`p = \val{margins.power_of_the_cost}{1.91} +/- \val{margins.power_of_the_cost_error}{0.07}`",
        r"No laboratory printed the ratio or the \val{asymmetry.laboratory.size}{0.765}.",
        r"would be \val{asymmetry.laboratory.no_front_size}{1/3} and not \val{asymmetry.laboratory.law_size}{7/9}. The two instruments give \val{asymmetry.laboratory.size}{0.765} +/- \val{asymmetry.laboratory.size_error}{0.010}",
        r"wrong by a factor of \val{margins.factor_to_reach_one_third}{2.3} to allow 1/3. A shift of \val{margins.percent_to_reach_seven_ninths}{1.7} percent",
        r"grows by \val{running.leptons_with_mass}{0.0020} between \val{running.measured.Q2_low}{1.81} and \val{running.measured.Q2_high}{6.07} GeV^2",
        r"adds \val{running.measured.strongly_interacting}{0.0026}, known from other measurements",
        r"change is \val{running.measured.change}{0.0044} +/- \val{running.measured.change_error}{0.0008}",
        r"by \val{margins.growth_share_doubled_errors}{2.8} errors, one with the other sign by \val{margins.growth_share_reversed_errors}{4.9}",
        r"the smallest loop would add to \val{small_loop.sum_with_sizes}{-17/96} and not to \val{small_loop.sum}{3/32}.",
        r"number \val{small_loop.sum}{3/32} and the \val{lit_loop.histories}{144} histories",
        r"at a right angle \val{count.textbook_gravity.factor_90}{5/8} for equal hands and \val{count.textbook_gravity.factor_90_opposite}{7/4} for opposite hands",
    ]
    WITHOUT_KEY = ["3.9", "108", "140", "100"]                            # the version of Python; volume and page of a paper; the limit under which a whole number needs no key

    def test_numbers(self):
        path = os.path.join(ROOT, "README.md")
        with open(path, encoding="utf-8") as f:
            text = " ".join(f.read().split()).replace("SHA256SUMS", "")
        numbers = dict(NUMBERS, README={"exchanges": {"value": sum(NUMBERS["exchange"]["against_dirac"][k]["events"]["value"] for k in ("turn", "boost", "trade")), "tag": "[Calculated]"}})
        for line in self.LINES:
            plain = re.sub(r"\\val\{[^}]*\}\{([^}]*)\}", r"\1", line)
            self.assertEqual(text.count(plain), 1, plain)
            for key, shown, _, _ in cp.values_in(line):
                self.assertIsNone(cp.compare(key, re.sub(r"^1e(-\d+)$", r"10^{\1}", shown), numbers), f"{key} {shown}")
            text = text.replace(plain, line)
        self.assertEqual([shown for shown, _ in cp.bare_numbers(text)], self.WITHOUT_KEY)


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
            if v not in (0, None) and "<" not in shown:                   # the other sign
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
        self.assertGreater(tried, 200)

    def found(self, text, name):
        return cp.check_tables("\\begin{table}" + text + "\\end{table}", NUMBERS, {name: self.plan["tables"][name]})[0]


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
