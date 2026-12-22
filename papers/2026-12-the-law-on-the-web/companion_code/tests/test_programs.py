"""Feeds the programs bad input, and puts wrong rules into them on purpose. The tests in build_fixtures.py have to notice every one.
Checks as well that no result in the log was ready before the line EXPECTED, and that the tables hold what their heads say.

    python3 tests/test_programs.py
"""
import contextlib
import copy
import io
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as Fr
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import build_fixtures as bf  # noqa: E402
import dirac_reference as dr  # noqa: E402
import make_figures as mf  # noqa: E402
import make_tables as mt  # noqa: E402
import web_check as wc  # noqa: E402
import weblaw_engine as wl  # noqa: E402

FILE = next(p for p in (os.path.join(ROOT, d, "fixtures.json") for d in ("out", "published")) if os.path.isfile(p))
with open(FILE, encoding="utf-8") as _f:
    NUMBERS = json.load(_f)
SECTIONS = {"exchange": bf.one_exchange, "electrons": bf.two_electrons, "breaks": bf.break_it, "loops": bf.worked_loops, "light": bf.light, "webs": bf.random_webs, "count": bf.counts, "strength": bf.strengths,
            "stretch": bf.stretch, "margins": lambda T: bf.margins(T, NUMBERS), "quoted": bf.quoted, "factor": lambda T: bf.cost_in_front(T, NUMBERS)}


def run(log, *names):
    """runs sections of the tests with small batches. A program that stops counts as a failure."""
    with mock.patch.multiple(bf, EXACT_WEBS=60, REAL_WEBS=80, EVENTS=20):
        try:
            for n in names:
                SECTIONS[n](log)
        except (ZeroDivisionError, ValueError, TypeError, AssertionError, OverflowError, ArithmeticError, IndexError, KeyError) as e:
            log.failed.append(f"stopped: {e!r}")
    return log


def failures(*names):
    """the names of the tests that fail"""
    return run(bf.Log(io.StringIO()), *names).failed


def folder():
    """a folder for temporary files. Where nothing can be written the test is left out, and it says so"""
    try:
        return tempfile.TemporaryDirectory()
    except OSError as e:
        raise unittest.SkipTest(f"no folder for temporary files: {e}") from None


class BadInput(unittest.TestCase):
    def test_entries_that_are_multiples_of_each_other(self):
        u, v = (Fr(1), Fr(2)), (Fr(3), Fr(1))
        for f in (lambda: wl.act(Fr(1), u, (2 * u[0], 2 * u[1])), lambda: wl.exchange_matrix(u, u, v, v), lambda: wl.exchange_by_acts(1, 1, u, v, u, v), lambda: wl.chance(Fr(0))):
            self.assertRaises(ZeroDivisionError, f)

    def test_costs_and_prices_that_do_not_exist(self):
        for f in (lambda: wl.angle_at_cost("turn", -2.5), lambda: wl.angle_at_cost("turn", 0.5), lambda: wl.angle_at_cost("boost", -0.5), lambda: wl.angle_at_cost("trade", -1.0),
                  lambda: wl.rapidity_of_price(-0.5), lambda: wl.angle_at_cost("jump", 1.0), lambda: wl.cost_at_angle("jump", 1.0), lambda: wl.asymmetry_closed(1.0, "other")):
            self.assertRaises(ValueError, f)

    def test_the_edges_between_the_kinds(self):
        self.assertEqual([wl.kind_of(x) for x in (Fr(-2), Fr(-1999, 1000), Fr(-1, 1000), Fr(0), Fr(1))], ["trade", "turn", "turn", "boost", "boost"])
        self.assertEqual(wl.price_of_cost(Fr(-2)), 0)
        self.assertEqual(wl.price_of_cost(Fr(0)), 0)

    def test_a_closed_book_at_the_edge(self):
        with self.assertRaises((ZeroDivisionError, ValueError)):
            wl.closed_book_share(1.0)
        self.assertGreater(abs(wl.closed_book_share(1 - 1e-9)), abs(wl.closed_book_share(0.9)))

    def test_a_record_that_does_not_balance(self):
        """the sum over histories of a record that is out of balance is not the textbook's number"""
        web = wl.small_loop_web()
        web["exchanges"][0] = dict(web["exchanges"][0], total=((Fr(1), Fr(1)), (Fr(0), Fr(3))))
        self.assertNotEqual(wl.balance_miss(web), 0)
        D = dr.Dirac(wl.CQ(0, 1), Fr(1, 2))
        self.assertNotEqual(wc.web_diagrams(D, web, []), 4 * wl.web_amplitude(web)[0])

    def test_a_middle_that_stands(self):
        """a middle whose total has determinant zero can stand in the record; the weight is infinite there and not a number"""
        l, k = (Fr(1), Fr(0)), (Fr(0), Fr(1))
        lt = (Fr(1), Fr(1))
        stands = wl.plus(wl.tensor(l, lt), wl.tensor(l, (Fr(1), Fr(-3))))
        self.assertEqual(wl.det(stands), 0)
        with self.assertRaises(ZeroDivisionError):
            K = {("x", 0): wl.tensor(l, (Fr(1), Fr(-3))), ("x", 1): ((Fr(1), Fr(2)), (Fr(3), Fr(4)))}
            tree = ("p", (("x", 0),), ("m", ("x", 0)), ("m", ("x", 1)))
            wl.lay_out(tree, l, lt, k, (Fr(2), Fr(1)), K)

    def test_near_a_pole_the_two_sides_stay_together(self):
        """webs that come closer and closer to a pole: both sides grow, their ratio stays 1 up to rounding"""
        rng = random.Random(4)
        shape = (2, [(0, 1), (0, 1)], [], 1, 4)
        web = wc.exact_web(rng, shape)
        acc = web["accounts"][0]
        base = wl.plus(wl.tensor(acc["last"], acc["last_other"]), wl.scaled(-1, wl.tensor(acc["first"], acc["first_other"])))
        sizes = []
        for k in (1, 3, 6, 9):
            e = Fr(1, 10 ** k)
            p, q = (Fr(2), Fr(1)), (Fr(1), Fr(3))
            mid = wl.plus(wl.tensor(p, q), ((e, Fr(0)), (Fr(0), e)))       # the total in the middle of book 1, nearly an entry
            first = wl.plus(mid, wl.scaled(-1, wl.tensor(acc["first"], acc["first_other"])))
            web["exchanges"][0]["total"], web["exchanges"][1]["total"] = first, wl.plus(base, wl.scaled(-1, first))
            book, law, _, _ = wc.compare_exact(web, rng)
            self.assertEqual(book, law)
            sizes.append(abs(law))
        self.assertGreater(sizes[-1], 1e5 * sizes[0])

    def test_exact_numbers_stay_exact(self):
        z = wl.CQ(Fr(1, 3), Fr(-2, 7))
        self.assertEqual(z * (1 / z), 1)
        self.assertEqual(z ** 3 / z ** 2, z)
        self.assertEqual(z ** -1, 1 / z)
        self.assertRaises(ZeroDivisionError, lambda: 1 / wl.CQ(0))

    def test_optimized_python_is_refused(self):
        for name in ("build_fixtures.py", "make_tables.py", "make_figures.py", "check_paper.py"):
            r = subprocess.run([sys.executable, "-B", "-O", os.path.join(ROOT, name)], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, name)
            self.assertIn("without -O", r.stderr, name)


class WrongRules(unittest.TestCase):
    """each entry: what is broken, how, and the sections of the tests that have to notice"""

    def wrong(self, sections, target=wl, **patches):
        with mock.patch.multiple(target, **patches):
            found = failures(*sections)
        self.assertTrue(found, f"nobody noticed: {patches}")

    def test_nothing_is_broken(self):
        self.assertEqual(failures(*SECTIONS), [])

    def test_area_with_a_plus_sign(self):
        self.wrong(["exchange"], area=lambda u, v: u[0] * v[1] + u[1] * v[0])

    def test_cost_without_the_two(self):
        self.wrong(["exchange"], cost=lambda A: A[0][1] * A[1][0] / wl.det(A))

    def test_cost_without_the_determinant(self):
        self.wrong(["exchange"], cost=lambda A: 2 * A[0][1] * A[1][0])

    def test_price_without_the_one(self):
        self.wrong(["exchange"], price=lambda A: sum(wl.size2(x) for r in A for x in r) / 2)

    def test_chance_with_the_first_power(self):
        self.wrong(["exchange"], chance=lambda J, gg=1: 4 * gg * gg / abs(J))

    def test_kinds_the_other_way(self):
        self.wrong(["exchange"], kind_of=lambda J: "boost" if J <= -2 else ("trade" if J >= 0 else "turn"))

    def test_the_act_the_other_way(self):
        self.wrong(["exchange"], act=lambda g, last, nxt: g / wl.area(nxt, last), front=lambda u, v: -wl.area(u, v) * wl.area(v, u))

    def test_front_factor_squared_instead_of_both_ways(self):
        self.wrong(["exchange"], front=lambda u, v: wl.area(u, v) ** 2)

    def test_front_factor_left_out(self):
        self.wrong(["electrons"], front=lambda u, v: 1)

    def test_debt_written_like_credit(self):
        self.wrong(["breaks"], mirror=lambda u, side=1: (wl.conj(u[0]), wl.conj(u[1])))

    def test_a_middle_with_the_wrong_amount(self):
        right = wl.middle

        def twice(l, kt, M):
            x, rate, m, mt = right(l, kt, M)
            return 2 * x, rate, m, mt
        self.wrong(["loops"], middle=twice)

    def test_a_passing_that_weighs_the_square(self):
        right = wl.lay_out

        def square(tree, l, lt, k, kt, K, finished=False):
            P, w, x = right(tree, l, lt, k, kt, K, finished)
            return P, w * w, x
        self.wrong(["loops"], lay_out=square)

    def test_the_finished_entry(self):
        right = wl.lay_out
        self.wrong(["loops"], lay_out=lambda tree, l, lt, k, kt, K, finished=False: right(tree, l, lt, k, kt, K, True))

    def test_one_order_only(self):
        self.wrong(["light"], _orders=lambda items: iter([tuple(items)]))

    def test_light_on_the_wrong_side(self):
        right = wl.quantum_act
        self.wrong(["webs"], quantum_act=lambda g, q, place: right(g, dict(q, way="out" if q["way"] == "in" else "in"), place))

    def test_a_history_is_left_out(self):
        right = wl.books
        self.wrong(["loops"], books=lambda names: right(names)[:-1] if len(names) > 1 else right(names))
        self.wrong(["stretch"], books=lambda names: right(names)[:-1] if len(tuple(names)) > 3 else right(names))

    def test_a_history_is_counted_twice(self):
        right = wl.books
        self.wrong(["loops"], books=lambda names: right(names) + right(names)[:1] if len(tuple(names)) > 1 else right(names))

    def test_all_histories_of_both_rules(self):
        right = wl.web_amplitude

        def both(web, **kw):
            t, n, a = right(web, **kw)
            return 2 * t, 2 * n, a
        self.wrong(["breaks"], web_amplitude=both)

    def test_strength_without_the_two(self):
        self.wrong(["strength"], strength_squared=lambda alpha, charge=1.0: alpha * charge ** 2 / math.pi ** 3)

    def test_growth_with_the_other_number(self):
        self.wrong(["strength"], growth_per_account=lambda g2: math.pi ** 2 / 2 * g2)

    def test_a_lepton_share_that_loses_digits(self):
        """the same formula with b - 1 written out: right on paper, wrong from the ninth digit on for an electron"""
        def short(alpha, m, Q2):
            r = 4 * m * m / Q2
            b = math.sqrt(1 + r)
            return alpha / (3 * math.pi) * (-5 / 3 + r + (1 - r / 2) * b * math.log((b + 1) / (b - 1)))
        self.wrong(["strength"], target=bf, lepton=short)

    def test_a_lepton_share_with_a_wrong_number(self):
        right = bf.lepton
        self.wrong(["strength"], target=bf, lepton=lambda alpha, m, Q2: right(alpha, m, Q2) * (1 + 1e-9))

    def test_closed_book_with_a_wrong_sign(self):
        self.wrong(["strength"], closed_book_share=lambda U: -(math.pi ** 2 / 4) * ((U ** 3 / 3 + U) * math.log(abs((U + 1) / (U - 1))) - 2 * U * U / 3 - 4 / 3 * math.log(abs(U * U - 1))))

    def test_closed_book_with_one_order(self):
        right = wl.closed_book_at
        self.wrong(["strength"], closed_book_at=lambda m, side, meets: right(m, side, meets) / 2)

    def test_count_with_a_wrong_sign(self):
        right = wl.exchange_with_count

        def plus(m, *a):
            w, s = right(m, *a)
            return w * (-1) ** m, s
        self.wrong(["count"], exchange_with_count=plus)

    def test_a_quantum_that_counts_the_wrong_way(self):
        self.wrong(["count"], act_with_quantum=lambda m, g, l, q, n: wl.front(l, q) * wl.act(g, l, n) * (wl.area(l, n) / (wl.area(l, q) * wl.area(q, n))) ** m)

    def test_count_four_without_energy(self):
        right = wl.exchange_with_count
        self.wrong(["count"], exchange_with_count=lambda m, *a: right(0, *a))

    def test_dirac_matrices_with_a_wrong_metric(self):
        self.wrong(["webs"], target=dr, METRIC=(1, 1, 1, 1))

    def test_a_propagator_is_missing(self):
        right = dr.line_tensor

        def half(D, column, row, p0, photons):
            return {k: v / 2 for k, v in right(D, column, row, p0, photons).items()}
        self.wrong(["loops"], target=dr, line_tensor=half)


class Order(unittest.TestCase):
    """the line EXPECTED is written first, and what stands behind GOT is computed after it"""

    class Watched(bf.Log):
        """knows whether a test is open: between its line EXPECTED and its line GOT"""
        inside = False

        def _open(self, *a):
            super()._open(*a)
            self.inside = True

        def _shut(self, *a):
            self.inside = False
            super()._shut(*a)

    def test_a_computation_that_stops_leaves_only_what_is_expected(self):
        log = bf.Log(io.StringIO())
        log.head("one test")
        with self.assertRaises(ZeroDivisionError):
            log.equal("stops", 1, lambda: 1 / 0, bf.HAND)
        self.assertIn("EXPECTED  1", log.file.getvalue())
        self.assertNotIn("GOT", log.file.getvalue())

    RESULTS = {wl: ["act", "asymmetry", "asymmetry_closed", "chance", "closed_book_at", "closed_book_share", "closed_book_share_trade", "cost", "cost_at_angle", "curve_amounts", "curve_weight", "electron_rates", "exchange_by_acts",
                    "exchange_with_count", "front", "growth_per_account", "histories", "light_formula", "neighbour_histories", "nested_histories", "price", "price_of_cost", "rapidity_of_price", "rates_of", "strength_squared", "web_amplitude"],
               wc: ["compare_exact", "compare_exchange", "compare_light", "dirac_electron_rates", "exact_batch", "real_batch", "web_diagrams"], dr: ["line_tensor", "self_test"], bf: ["lepton", "lepton_by_integral"]}

    def test_no_result_was_ready_before(self):
        """every function that gives a result gives a wrong one while no test is open. If one of the tests used it, that test would fail."""
        log, spoiled = self.Watched(io.StringIO()), set()

        def wrong(x):
            if isinstance(x, (tuple, list)):
                return type(x)(wrong(y) for y in x)
            return x if x is None or isinstance(x, (bool, str)) else 3 * x + 1

        def spoil(name, right):
            def f(*a, **k):
                r = right(*a, **k)
                if log.inside:
                    return r
                spoiled.add(name)
                return [(trees, wrong(w)) for trees, w in r] if name == "histories" else wrong(r)
            return f
        with contextlib.ExitStack() as patches:
            for module, names in self.RESULTS.items():
                patches.enter_context(mock.patch.multiple(module, **{n: spoil(n, getattr(module, n)) for n in names}))
            run(log, *SECTIONS)
            self.assertEqual(log.failed, [])
            self.assertGreater(log.passed, 200)
            self.assertIn("histories", spoiled)                           # the spoiling has been done: the lists for the pictures are made between the tests
            ready = wl.chance(Fr(2))                                      # and it is noticed when a result was ready before
            log.equal("chance at cost 2", 1, lambda: ready, bf.HAND)
            log.equal("chance at cost 2", 1, lambda: wl.chance(Fr(2)), bf.HAND)
            self.assertEqual(len(log.failed), 1)

    def test_the_log_says_which_tests_call_no_program(self):
        """counts the calls once more, by watching the interpreter, and compares with the mark (arithmetic) in the log"""
        programs, calls, wrong = {m.__file__ for m in (wl, wc, dr)}, [0], []

        def watch(frame, event, arg):
            if event == "call" and (frame.f_code.co_filename in programs or frame.f_code.co_name in ("lepton", "lepton_by_integral")):
                calls[0] += 1

        class Counting(bf.Log):
            def _open(self, *a):
                super()._open(*a)
                calls[0] = 0

            def _shut(self, *a):
                n, before = calls[0], self.before
                super()._shut(*a)
                if (n == 0) != (self.before > before):
                    wrong.append((self.name, n))
        log = Counting(io.StringIO())
        try:
            sys.setprofile(watch)
            run(log, "electrons", "breaks", "loops", "strength", "stretch", "margins", "quoted", "factor")
        finally:
            sys.setprofile(None)
        self.assertEqual(wrong, [])
        self.assertEqual(log.failed, [])
        self.assertEqual(log.file.getvalue().count("(arithmetic)"), log.before)
        self.assertGreater(log.before, 20)


class Tables(unittest.TestCase):
    """the CSV files and the figure of the random webs"""

    @classmethod
    def setUpClass(cls):
        cls.keep = folder()
        cls.names = mt.tables(NUMBERS, cls.keep.name)
        head, rows = mf.read(cls.keep.name, "random_webs_each.csv")
        cls.webs = [dict(zip(head, r)) for r in rows]

    @classmethod
    def tearDownClass(cls):
        cls.keep.cleanup()

    @staticmethod
    def sums(row):
        """the sum of the diagrams and the sum over histories, from their real and imaginary parts"""
        return [complex(float(row[f"{what}, real part"]), float(row[f"{what}, imaginary part"])) for what in ("sum of the diagrams", "sum over histories")]

    def test_every_difference_can_be_worked_out_from_the_file(self):
        real, some = NUMBERS["webs"]["real"], []
        for r in self.webs:
            d, h = self.sums(r)
            self.assertEqual(abs(d - h), float(r["size of the difference"]), r["web"])
            if abs(d) > real["size_limit"]["value"]:
                some.append(r)
                self.assertEqual(abs(d - h) / abs(d), float(r["relative difference"]), r["web"])
                self.assertLess(abs(d - h) / abs(d), real["bound"]["value"], r["web"])
                self.assertGreater(int(r["histories with a weight"]), 0)
            else:
                self.assertEqual((r["relative difference"], h, int(r["histories with a weight"])), ("", 0, 0), r["web"])
                self.assertLess(abs(d - h), real["zero_bound"]["value"], r["web"])
                self.assertGreaterEqual(float(r["largest single diagram, where they add to zero"]), 0.999999 * real["without_size_largest_diagram"]["value"], r["web"])
        count = lambda rows, name: sum(r[name] == "yes" if r[name] in ("yes", "no") else int(r[name]) > 0 for r in rows)
        self.assertEqual([int(r["web"]) for r in self.webs], list(range(real["webs"]["value"])))
        self.assertEqual((len(some), len(self.webs) - len(some)), (real["with_size"]["value"], real["without_size"]["value"]))
        self.assertEqual((count(self.webs, "loops"), count(self.webs, "complex total inside"), sum(int(r["histories"]) for r in self.webs)), tuple(real[k]["value"] for k in ("with_loop", "with_complex_total", "histories")))

    def test_a_wrong_phase_would_show(self):
        """the sizes alone would hide it, the relative difference of the complex numbers does not"""
        turned = 0
        for r in self.webs:
            d, h = self.sums(r)
            if r["relative difference"]:
                turned += abs(d - h * complex(math.cos(1e-6), math.sin(1e-6))) / abs(d) > NUMBERS["webs"]["real"]["bound"]["value"]
        self.assertEqual(turned, NUMBERS["webs"]["real"]["with_size"]["value"])

    def test_the_figure_comes_from_the_file_alone(self):
        some, others = mf.webs(self.keep.name)
        self.assertEqual((len(some), others), (NUMBERS["webs"]["real"]["with_size"]["value"], NUMBERS["webs"]["real"]["without_size"]["value"]))
        with folder() as d:
            mf.figures(self.keep.name, d)
            with open(os.path.join(d, "random_webs.svg"), encoding="utf-8") as f:
                left, right = f.read().split("translate(760 0)")
        marks = lambda part: len(re.findall(r'<circle [^>]*r="2"|<rect [^>]*width="4" height="4"', part))
        self.assertEqual((marks(left), marks(right)), (len(some), len(some)))

    def test_the_rows_of_the_textbook_come_from_the_textbook(self):
        """another result of the Dirac matrices changes the row of the diagrams, and no other row"""
        rows = {"small_loop": "small_loop.csv", "lit_loop": "loop_with_light_sums.csv", "add_all_histories": "three_meetings_orders.csv"}
        F = copy.deepcopy(NUMBERS)
        for box in (F["small_loop"], F["lit_loop"], F["break_it"]["add_all_histories"]):
            box["dirac"].update(value=5.0, exact="5")
        with folder() as d:
            mt.tables(F, d)
            for key, name in rows.items():
                old, new = mf.read(self.keep.name, name)[1], mf.read(d, name)[1]
                changed = [a[0] for a, b in zip(old, new) if a != b]
                self.assertEqual([w.split(",")[0] for w in changed], ["diagrams with Dirac matrices"], key)


class InMemory(unittest.TestCase):
    """build_fixtures.py --compare: the same tests and numbers without a file"""

    def compared(self, numbers, failed=()):
        out, log = io.StringIO(), bf.Log(io.StringIO())
        log.passed, log.failed = 5, list(failed)
        with mock.patch.object(bf, "build", lambda: (log, numbers)), contextlib.redirect_stdout(out):
            code = bf.compare(FILE)
        return code, out.getvalue().strip().split("\n")

    def test_it_compares(self):
        numbers = copy.deepcopy(NUMBERS)
        self.assertEqual(self.compared(numbers)[0], 0)
        self.assertEqual(self.compared(numbers, ["1.1"])[0], 1)
        numbers["asymmetry"]["law_90"]["value"] *= -1
        code, lines = self.compared(numbers)
        self.assertEqual(code, 1)
        self.assertIn("asymmetry.law_90", lines[0])
        self.assertIn("1 differences", lines[-1])

    def test_no_file_is_opened_for_it(self):
        """the whole run of the calculator, with every way to write a file taken away"""
        right = open

        def only_read(file, mode="r", *a, **k):
            self.assertIn(mode, ("r", "rb"), file)
            return right(file, mode, *a, **k)
        small = {n: (lambda *a: {}) for n in ("one_exchange", "two_electrons", "break_it", "light", "random_webs", "margins", "stretch", "quoted", "cost_in_front")}
        small.update({"worked_loops": lambda T: ({}, {}), "counts": lambda T: ({}, {}), "strengths": lambda T: ({}, {}, {})})
        with mock.patch.multiple(bf, **small), mock.patch("builtins.open", only_read), mock.patch("os.makedirs", side_effect=AssertionError):
            log, numbers = bf.build()
        self.assertIn("meta", numbers)
        self.assertTrue(log.file.getvalue().startswith("Tests of the Web Law calculator"))


class Text(unittest.TestCase):
    def test_every_number_has_a_tag(self):
        F, bare = NUMBERS, []

        def walk(x, path, tagged):
            if isinstance(x, dict):
                if "tag" in x:
                    self.assertIn(x["tag"], (bf.CALC, bf.INPUT, bf.EST, bf.ASSUMED), path)
                    tagged = True
                for k, v in x.items():
                    if k != "tol":
                        walk(v, f"{path}.{k}", tagged)
            elif isinstance(x, list):
                for i, v in enumerate(x):
                    walk(v, f"{path}[{i}]", tagged)
            elif isinstance(x, float) and not tagged:
                bare.append(path)
        walk({k: v for k, v in F.items() if k != "meta"}, "", False)
        labels = [p for p in bare if not re.search(r"\.(U|n|t|m|count|theta_deg)$", p)]      # names of rows, not results
        self.assertEqual(labels, [])


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
