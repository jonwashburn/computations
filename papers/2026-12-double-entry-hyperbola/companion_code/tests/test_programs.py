"""Feeds the programs bad input, and puts wrong rules into them on purpose. The tests in build_fixtures.py have to notice every one.

    python3 tests/test_programs.py
"""
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest
from fractions import Fraction as Fr
from unittest import mock

from mpmath import mp, mpc, mpf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import build_fixtures as bf  # noqa: E402
import exact_algebra as ea  # noqa: E402
import yinyang_engine as yy  # noqa: E402
from exact_algebra import Letter, Q  # noqa: E402

SECTIONS = ("surface", "contours", "swap", "winding", "triangle", "two_exchanges", "four_point", "schwarzschild", "solar_tests", "mass_shell", "dissipation", "curves", "breaks", "identities")


class Noticed(Exception):
    pass


class ShortLog(bf.Log):
    """the log of the tests, which stops at the first failure"""

    def _shut(self, got, ok):
        super()._shut(got, ok)
        if not ok:
            raise Noticed


def failures(*names, log=ShortLog):
    """runs sections of the tests; the numbers of the tests that fail. A program that stops counts as a failure."""
    with tempfile.TemporaryDirectory() as d:
        log = log(os.path.join(d, "T.txt"))
        try:
            for n in names:
                getattr(bf, n)(log)
        except Noticed:
            pass
        except (ArithmeticError, ValueError, TypeError, AttributeError, AssertionError, LookupError) as e:
            log.failed.append(f"stopped: {e!r}")
        finally:
            log.file.close()
        return log.failed


def failed_tests(section, module=bf):
    """runs a section to its end; the titles of the tests that fail"""
    titles = []

    class TitleLog(module.Log):
        def _open(self, what, expected, source):
            super()._open(what, expected, source)
            self.what = what.strip()

        def _shut(self, got, ok):
            super()._shut(got, ok)
            if not ok:
                titles.append(self.what)
    with tempfile.TemporaryDirectory() as d:
        log = TitleLog(os.path.join(d, "T.txt"))
        try:
            getattr(module, section)(log)
        finally:
            log.file.close()
    return titles


def worked_out_once(f):
    """a function that is called in the same order in every run: from the second run on it repeats its answers. Call the result once for each run"""
    kept = []

    def for_one_run():
        place = iter(range(10 ** 9))

        def g(*a, **k):
            i = next(place)
            if i == len(kept):
                kept.append(f(*a, **k))
            return kept[i]
        return g
    return for_one_run


def builder_with(old, new):
    """build_fixtures.py with one piece of its text replaced"""
    with open(os.path.join(ROOT, "build_fixtures.py"), encoding="utf-8") as f:
        text = f.read()
    assert text.count(old) == 1, old
    module = types.ModuleType("another_builder")
    module.__file__ = os.path.join(ROOT, "build_fixtures.py")
    exec(compile(text.replace(old, new), "another_builder", "exec"), module.__dict__)
    return module


class BadInput(unittest.TestCase):
    """the programs refuse what has no answer, and they answer the hard cases that have one"""

    def test_a_ratio_of_zero(self):
        for zero in (0, Fr(0), 0.0, mpf(0), mpc(0), Q(0, 0)):
            self.assertRaises(ValueError, yy.cost, zero)
            self.assertRaises(ValueError, yy.skew, zero)
        self.assertRaises(ZeroDivisionError, yy.there_and_back, Fr(0))

    def test_names_that_do_not_exist(self):
        self.assertRaises(ValueError, yy.exchange, "jump", amount=1)
        self.assertRaises(ValueError, yy.there_and_back, Fr(2), "all")
        self.assertRaises(LookupError, yy.redshift, "another_law")

    def test_a_price_for_a_complex_cost(self):
        for J in (mpc(1, 1), 1 + 1j, Q(1, 1)):
            self.assertEqual(yy.kind_of_cost(J), "middle")
            self.assertRaises(ValueError, yy.price, J)

    def test_the_edges_between_the_kinds(self):
        e = Fr(1, 10 ** 30)
        self.assertEqual([yy.kind_of_cost(x) for x in (-2 - e, Fr(-2), -2 + e, -e, Fr(0), e)], ["trade", "turn", "turn", "turn", "turn", "boost"])
        self.assertEqual([yy.price(x) for x in (-2 - e, Fr(-2), Fr(-1), Fr(0), e)], [e, 0, 0, 0, e])

    def test_a_walk_through_an_end_of_the_cut(self):
        """W is zero there, and nobody can say which root comes next"""
        for centre, radius, start in ((Fr(1, 4), Fr(1, 4), mp.sqrt(mpf(5) / 4)), (Fr(-9, 4), Fr(1, 4), mp.sqrt(0))):
            self.assertRaises(ValueError, yy.walk, *yy.circle(centre, radius), start)

    def test_a_walk_that_starts_with_a_wrong_skew(self):
        path = yy.circle(0, Fr(1, 4))
        for start in (5, 0.7, 0, mpc(0, 0.75)):
            self.assertRaises(ValueError, yy.walk, *path, start)
        W, total = yy.walk(*path, -0.75)                                      # the same walk seen from the other side
        self.assertLess(max(abs(W - 0.75), abs(total - 2 * mp.log(2))), 1e-40)

    def test_a_walk_close_to_an_end(self):
        """one millionth away, round it and not round it"""
        e, start = Fr(1, 10 ** 6), mp.sqrt((mpf(1) / 2 - mpf("1e-6")) * (mpf(5) / 2 - mpf("1e-6")))
        W, total = yy.walk(*yy.circle(Fr(1, 4), Fr(1, 4) - e), start)
        self.assertLess(max(abs(W - start), abs(total)), 1e-35)
        start = mp.sqrt((mpf(1) / 2 + mpf("1e-6")) * (mpf(5) / 2 + mpf("1e-6")))
        W, total = yy.walk(*yy.circle(Fr(1, 4), Fr(1, 4) + e), start)
        self.assertLess(max(abs(W + start), abs(mp.exp(total) * (1 + mpf(1) / 2 + mpf("1e-6") + start) ** 2 - 1)), 1e-35)

    def test_very_fast_boosts(self):
        """the entries of the tables have 26, 87 and 174 digits, and what is left is a turn by a right angle"""
        for r in (30, 100, 200):
            turn, home, rest = yy.turn_of_closed_walk(r, r)
            self.assertLess(max(abs(mp.pi / 2 - turn - 4 * mp.exp(-r)), rest), 1e-20)
            self.assertLess(abs(home - 2 * r + mp.log(2)), 1e-20)

    def test_light_that_is_caught(self):
        """the Sun's mass within 2.7 km is smaller than the circle on which light goes round, within 3 km it is larger"""
        self.assertRaises(ValueError, yy.bending, "cost_and_skew", dict(yy.SUN, R="2700"))
        self.assertGreater(yy.bending("cost_and_skew", dict(yy.SUN, R="2800")), 3)
        self.assertGreater(yy.bending("cost_and_skew", dict(yy.SUN, R="2800")), yy.bending("cost_and_skew", dict(yy.SUN, R="3000")))

    def test_an_orbit_that_does_not_exist(self):
        self.assertRaises(ValueError, yy.perihelion, "cost_and_skew", dict(yy.SUN, mercury_a="6000"))
        self.assertGreater(yy.perihelion("cost_and_skew", dict(yy.SUN, mercury_a="60000")), 0)

    def test_circles_where_there_are_none(self):
        self.assertRaises(ZeroDivisionError, yy.circle_orbit, Fr(1))          # only light goes round there
        self.assertRaises(ZeroDivisionError, yy.aim2, Fr(0))                  # nothing comes back from the horizon
        self.assertLess(yy.circle_orbit(Fr(1, 2))[1], 0)                      # below J = 1 the square of the spin would be negative

    def test_particles_that_do_not_collide(self):
        for c, s in ((1, 0), (0, 1)):                                         # straight on and straight back: an invariant is zero
            self.assertRaises(ZeroDivisionError, yy.four_point, Fr(1), Fr(c), Fr(s), Q(1))

    def test_a_table_without_an_inverse(self):
        self.assertRaises(ZeroDivisionError, yy.table_cost, ((Fr(1), Fr(2)), (Fr(2), Fr(4))))

    def test_a_body_with_a_negative_price(self):
        self.assertRaises(ValueError, yy.moving_body, Fr(-1, 2))
        self.assertEqual(yy.moving_body(Fr(0))["speed"], 0)

    def test_shares_that_are_no_shares(self):
        half = Fr(1, 2)
        for f in (yy.excess, yy.mean_cost, yy.chi_square):
            for P, R in (((half, half), (half, Fr(1, 4), Fr(1, 4))), ((Fr(3, 2), -half), (half, half)), ((half, half), (Fr(1), Fr(0))), ((half, half), (Fr(3, 2), -half)), ((half, half), (half, Fr(1, 4)))):
                self.assertRaises(ValueError, f, P, R)

    def test_exact_numbers_stay_exact(self):
        self.assertEqual((yy.cost(2), type(yy.cost(2)), yy.skew(-2), type(yy.skew(-2))), (Fr(1, 4), Fr, Fr(-3, 4), Fr))
        z = Q(Fr(1, 3), Fr(-2, 7))
        self.assertEqual((z * (1 / z), z ** 3 / z ** 2, z ** -1), (1, z, 1 / z))
        self.assertIsInstance(yy.cost(z), Q)
        self.assertRaises(ZeroDivisionError, lambda: 1 / Q(0))
        self.assertRaises(ZeroDivisionError, lambda: 1 / (Letter("z") - Letter("z")))
        self.assertFalse(Q(1, 1) == 1.0 + 1.0j)                               # a rounded number is not equal to an exact one by accident

    def test_optimized_python_is_refused(self):
        for name in ("build_fixtures.py", "make_tables.py", "make_figures.py", "check_paper.py"):
            for python in (["-O"], ["-OO"]):
                r = subprocess.run([sys.executable, "-B", *python, os.path.join(ROOT, name)], capture_output=True, text=True)
                self.assertNotEqual(r.returncode, 0, name)
                self.assertIn("without -O", r.stderr, name)


def size(z):
    """|z|^2 of any kind of number"""
    return z.size2() if isinstance(z, Q) else abs(z) ** 2


class WrongRules(unittest.TestCase):
    """each entry: what is broken, how, and the section of the tests that has to notice"""

    def wrong(self, section, target=yy, **patches):
        with mock.patch.multiple(target, **patches):
            found = failures(section)
        self.assertTrue(found, f"nobody noticed: {', '.join(patches)}")

    def wrong_law(self, section, law, rule):
        with mock.patch.dict(yy.LAWS, {law: rule}):
            self.assertTrue(failures(section), f"nobody noticed another {law}")

    def test_nothing_is_broken(self):
        self.assertEqual(failures(*SECTIONS, log=bf.Log), [])

    # --- the pair
    def test_cost_with_another_sign_or_factor(self):
        for section in ("surface", "swap", "identities"):
            self.wrong(section, cost=lambda z: (z + 1) ** 2 / (2 * z))
        self.wrong("surface", cost=lambda z: (z - 1) ** 2 / z)

    def test_cost_without_the_one(self):
        for section in ("surface", "swap", "identities"):
            self.wrong(section, cost=lambda z: (z + Fr(1) / z) / 2 if isinstance(z, int) else (z + 1 / z) / 2)

    def test_cost_that_loses_its_digits(self):
        """the subtracting form in 16 digits: right on paper"""
        self.wrong("surface", cost=lambda z: (complex(z) + 1 / complex(z)) / 2 - 1)

    def test_cost_that_is_not_the_same_from_both_sides(self):
        self.wrong("swap", cost=lambda z: (z - 1) ** 2 / 2)

    def test_skew_with_the_other_sign(self):
        right = yy.skew
        for section in ("surface", "contours", "swap", "identities"):
            self.wrong(section, skew=lambda z: -right(z))

    def test_skew_that_forgets_the_side(self):
        right = yy.skew
        self.wrong("swap", skew=lambda z: right(z) if size(z) >= 1 else -right(z))
        self.wrong("breaks", skew=lambda z: right(z) if isinstance(z, Letter) or size(z) >= 1 else -right(z))

    # --- the three lines
    def test_kinds_the_other_way(self):
        right, other = yy.kind_of_cost, {"boost": "trade", "trade": "boost"}
        self.wrong("contours", kind_of_cost=lambda J: other.get(right(J), right(J)))
        self.wrong("curves", kind_of_cost=lambda J: "turn" if 0 < J < 1 else right(J))

    def test_an_end_point_in_the_wrong_kind(self):
        right = yy.kind_of_cost
        self.wrong("contours", kind_of_cost=lambda J: "boost" if J == 0 else right(J))
        self.wrong("contours", kind_of_cost=lambda J: "trade" if J == -2 else right(J))

    def test_price_with_a_wrong_rule(self):
        self.wrong("contours", price=lambda J: abs(1 + J))
        self.wrong("contours", price=lambda J: abs(J))
        self.wrong("contours", price=lambda J: max(J, 0 * J))

    def test_the_imaginary_part_with_the_other_sign(self):
        right = yy.cost_at
        self.wrong("surface", cost_at=lambda u, t: mp.conj(right(u, t)))
        self.wrong("contours", cost_at=lambda u, t: mpc(right(u, t).real, mp.sinh(u) * mp.cos(t)))

    # --- laps
    def test_the_root_that_a_computer_offers(self):
        """the principal root at every step, without following it"""
        def principal(path, speed, start, laps=1, panels=48, nodes=16, marks=0):
            n, end = marks or 360, 2 * mp.pi * laps
            root = lambda J: mp.sqrt(J * (J + 2))
            total, listed = mpc(0), [(mpf(0), path(mpf(0)), mpc(start), mpc(0))]
            for k in range(n):
                t = end * (k + mpf(1) / 2) / n
                total += end / n * speed(t) / root(path(t))
                listed.append((end * (k + 1) / n, path(end * (k + 1) / n), root(path(end * (k + 1) / n)), total))
            return (listed[-1][2], total, listed) if marks else (listed[-1][2], total)
        self.wrong("winding", walk=principal)

    def test_a_walk_that_does_not_count_laps(self):
        right = yy.walk
        self.wrong("winding", walk=lambda path, speed, start, laps=1, **k: right(path, speed, start, **k))

    def test_a_walk_that_always_comes_home(self):
        right = yy.walk
        self.wrong("winding", walk=lambda path, speed, start, **k: (mpc(start), *right(path, speed, start, **k)[1:]))

    def test_a_running_total_of_another_kind(self):
        """dJ instead of dJ/W: the cost by itself counts no laps"""
        right = yy.walk
        self.wrong("winding", walk=lambda path, speed, start, **k: (right(path, speed, start, **k)[0], mpc(0), *right(path, speed, start, **k)[2:]))

    def test_a_walk_that_does_not_come_back(self):
        """the running totals of the two walks are added up from the cost and the skew. A second walk that goes on, one that stops half way and a
        total that forgets the skew have to be noticed there"""
        way, walk = "2 * mp.pi * min(k, 36 - k) / 36", worked_out_once(yy.walk)          # the other walks of this section stay as they are
        for old, new in ((way, "2 * mp.pi * k / 36"), (way, "2 * mp.pi * min(k, 18) / 36"), (" / yy.skew(mp.expj(t))", ""), (" / yy.skew(mp.expj(t))", " / -yy.skew(mp.expj(t))")):
            with mock.patch.object(yy, "walk", walk()):
                found = failed_tests("winding", builder_with(old, new))
            self.assertTrue(any(t.startswith("the totals of dJ/W at the end") for t in found), (new, found))

    # --- three boosts
    def test_a_closed_walk_without_a_turn(self):
        self.wrong("triangle", way_home=lambda P: (P, ((mpc(1), mpc(0)), (mpc(0), mpc(1)))))

    def test_a_turn_the_other_way(self):
        right = yy.turn_of_closed_walk
        self.wrong("triangle", turn_of_closed_walk=lambda a, b, order="xy": right(a, b, {"xy": "yx", "yx": "xy"}[order]))

    def test_boosts_of_the_whole_rapidity(self):
        right = yy.boost_in_plane
        self.wrong("triangle", boost_in_plane=lambda angle, r: right(angle, 2 * yy.high(r)))

    def test_a_flat_triangle(self):
        self.wrong("triangle", triangle_area_by_sum=lambda a, b: yy.high(a) * yy.high(b) / 2)
        self.wrong("triangle", triangle_area_by_angles=lambda a, b: mp.pi - mp.atan(mp.tanh(a) / mp.sinh(b)) - mp.atan(mp.tanh(b) / mp.sinh(a)))

    # --- two exchanges
    def test_a_cost_of_tables_with_a_wrong_rule(self):
        self.wrong("two_exchanges", table_cost=lambda A: A[0][1] * A[1][0] / yy.det(A))
        self.wrong("two_exchanges", table_cost=lambda A: 2 * A[0][1] * A[1][0])
        self.wrong("two_exchanges", table_cost=lambda A: 2 * A[0][0] * A[1][1] / yy.det(A))

    def test_the_yang_term_with_a_wrong_sign_or_factor(self):
        right = yy.one_after_the_other
        for factor in (-1, 2, 0):
            for section in ("two_exchanges", "identities"):
                self.wrong(section, one_after_the_other=lambda a, b: (lambda yin, yang, both: (yin, factor * yang, both))(*right(a, b)))

    def test_the_loop_with_another_function(self):
        self.wrong("two_exchanges", two_costs=lambda J1, W1, J2, W2, loop: (1 + J1) * (1 + J2) + W1 * W2)
        self.wrong("two_exchanges", two_costs=lambda J1, W1, J2, W2, loop: (1 + J1) * (1 + J2) + W1 * W2 * mp.cos(mp.radians(loop)) ** 2)

    def test_exchanges_whose_phases_do_not_cancel(self):
        def kinds(kind, z=None, amount=None, phi=0):
            (a, b), (c, d) = right(kind, z, amount, phi)
            return (a, b), (c * mp.expj(2 * yy.high(phi)), d)
        right = yy.exchange
        self.wrong("two_exchanges", exchange=kinds)

    def test_the_loop_angle_with_a_wrong_rule(self):
        """the angle that the two tables themselves hold: with the other sign, the other way round, or read off tables whose turn begins elsewhere"""
        right, table = yy.loop_phase, yy.exchange
        for other in (lambda *a: -right(*a), lambda *a: 1 / right(*a), lambda *a: 1):
            with mock.patch.object(yy, "loop_phase", other):
                found = failed_tests("two_exchanges")
            self.assertTrue(any("random pairs of any two kinds" in t for t in found) and any(t.startswith("the loop angle read off") for t in found), found)
        with mock.patch.object(yy, "exchange", lambda kind, z=None, amount=None, phi=0: table(kind, z, amount, phi + (mp.pi / 2 if kind == "turn" else 0))):
            self.assertTrue(any(t.startswith("the loop angle read off") for t in failed_tests("two_exchanges")))

    def test_a_turn_that_is_written_like_a_boost(self):
        right = yy.exchange
        self.wrong("two_exchanges", exchange=lambda kind, z=None, amount=None, phi=0: right("boost" if kind == "turn" else kind, z, amount, phi))

    def test_two_boosts_that_turn_the_wrong_way(self):
        right = yy.turn_after_two
        self.wrong("two_exchanges", turn_after_two=lambda a, b, loop: -right(a, b, loop))

    def test_the_breaks_in_the_wrong_order(self):
        right, other = yy.there_and_back, {"loop": "sheets", "sheets": "loop"}
        self.wrong("breaks", there_and_back=lambda z, broken=None: right(z, other.get(broken, broken)))
        self.wrong("breaks", there_and_back=lambda z, broken=None: right(z, broken or "loop"))

    # --- four particles
    def broken_collision(self, change):
        right = yy.four_point

        def other(*a, **k):
            f = right(*a, **k)
            return dict(f, **change(f))
        self.wrong("four_point", four_point=other)

    def test_the_two_orders_exchanged(self):
        self.broken_collision(lambda f: {"order_t": f["order_u"], "order_u": f["order_t"]})

    def test_gravitons_with_a_wrong_rule(self):
        self.broken_collision(lambda f: {"gravity": f["order_t"] * f["order_u"]})          # without the energy
        self.broken_collision(lambda f: {"gravity": f["s"] * f["order_t"] ** 2})          # one order twice
        self.broken_collision(lambda f: {"gravity": f["t"] * f["order_t"] * f["order_u"]})          # another invariant in front
        self.broken_collision(lambda f: {"gravity_direct": 2 * f["gravity_direct"]})

    def test_invariants_with_a_wrong_sign(self):
        self.broken_collision(lambda f: {"t": -f["t"]})
        self.broken_collision(lambda f: {"t": f["u"], "u": f["t"]})

    def test_a_bracket_with_a_plus_sign(self):
        self.wrong("four_point", bracket=lambda a, b: a[0] * b[1] + a[1] * b[0])

    def test_momenta_that_do_not_add_up(self):
        right = yy.spinors

        def other(c, s, e):
            left, r = right(c, s, e)
            return left, r[:3] + [(-r[3][0], -r[3][1])]
        self.wrong("four_point", spinors=other)

    def test_a_schwarzian_derivative_with_a_wrong_factor(self):
        right = yy.bend_of_cost
        half = lambda z: Fr(1, 2) if isinstance(z, (int, Fr, Q, Letter)) else mpf(1) / 2
        for section in ("four_point", "curves", "identities"):
            self.wrong(section, bend_of_cost=lambda z: right(z) + half(z) * (2 * z / (z ** 2 - 1)) ** 2)          # f''/f' squared taken once and not one and a half times
            self.wrong(section, bend_of_cost=lambda z: -right(z))
        self.wrong("four_point", bend_of_cost=lambda z: right(z) / z ** 2)

    # --- clocks
    def broken_field(self, **change):
        right = yy.field

        def other(z):
            f = right(z)
            return dict(f, **{k: v(f) for k, v in change.items()})
        self.wrong("schwarzschild", field=other)

    def test_a_clock_with_a_wrong_rule(self):
        self.broken_field(clock=lambda f: f["J"] / (f["J"] + 2))
        self.broken_field(clock=lambda f: f["W"] / (f["J"] + 1))
        self.broken_field(distance=lambda f: f["J"] + 1)
        self.broken_field(distance=lambda f: 2 * f["J"] + 2)

    def test_field_equations_with_a_wrong_sign(self):
        right = yy.empty_field
        for k in range(3):
            self.wrong("schwarzschild", empty_field=lambda N2, S2: tuple(x + (1 if i == k else 0) for i, x in enumerate(right(N2, S2))))
        self.wrong("schwarzschild", empty_field=lambda N2, S2: (Letter.of(0),) * 3)          # equations that everything fulfils

    def test_curvature_with_a_wrong_rule(self):
        right = ea.curvature
        self.wrong("schwarzschild", target=bf, curvature=lambda g: ([[0] * 4 for _ in range(4)], right(g)[1]))          # every space is empty
        self.wrong("schwarzschild", target=bf, curvature=lambda g: (right(g)[0], right(g)[1] / 2))

        def without_products(self, o):
            p, q = self.c, ea.Jet.of(o).c
            return ea.Jet(p[0] * q[0], p[0] * q[1] + p[1] * q[0], p[0] * q[2] + p[2] * q[0], p[0] * q[3] + p[3] * q[0], p[0] * q[4] + p[4] * q[0], p[0] * q[5] + p[5] * q[0])
        self.wrong("schwarzschild", target=ea.Jet, __mul__=without_products)

    def test_another_metric(self):
        right = yy.metric_inside
        self.wrong("schwarzschild", metric_inside=lambda k: [-right(k)[0], *right(k)[1:]])
        outside = yy.metric_at
        for k in (1, 2):                                                      # rulers that are too long along the radius, or along one angle
            self.wrong("schwarzschild", metric_at=lambda z, law="cost_and_skew": [g * (2 if i == k else 1) for i, g in enumerate(outside(z, law))])

    def test_another_clock_unit_changes_nothing(self):
        """time counted in another unit, and an angle counted in another unit: the same geometry, so nobody has to notice"""
        outside = yy.metric_at
        with mock.patch.object(yy, "metric_at", lambda z, law="cost_and_skew": [g * (Fr(2, 3) if i == 0 else 2 if i == 3 else 1) for i, g in enumerate(outside(z, law))]):
            self.assertEqual(failures("schwarzschild"), [])

    def test_circles_from_a_wrong_slope(self):
        self.wrong("schwarzschild", circle_orbit=lambda J: (J / (J + 2) * (1 + 1 / J), 1 / J))          # Newton's circles
        self.wrong("schwarzschild", aim2=lambda J: (J + 2) ** 2 / J)

    # --- the Sun
    def test_the_sun_with_another_law(self):
        for section in ("schwarzschild", "solar_tests"):
            self.wrong_law(section, "cost_and_skew", lambda U: (1 - U, (1 + U / 2) ** 2))
            self.wrong_law(section, "cost_and_skew", lambda U: ((1 - U / 2) / (1 + U / 2), 1 + U / 2))
        self.wrong_law("solar_tests", "clock_only", yy.LAWS["cost_and_skew"])
        self.wrong_law("solar_tests", "scalar", yy.LAWS["clock_only"])
        self.wrong_law("solar_tests", "no_self_action", yy.LAWS["cost_and_skew"])
        self.wrong_law("solar_tests", "unequal_columns", yy.LAWS["cost_and_skew"])

    def test_the_four_effects_with_a_wrong_factor(self):
        for name, factor in (("bending", 0.5), ("bending", -1), ("echo_delay", 0.5), ("echo_delay", 2), ("perihelion", 36500 / mpf(36525)), ("perihelion", 1 / mpf(415)), ("redshift", -1), ("redshift", 2), ("second_of_arc", 2)):
            right = getattr(yy, name)
            self.wrong("solar_tests", **{name: lambda *a, right=right, factor=factor, **k: factor * right(*a, **k)})

    def test_the_measured_values_can_say_no(self):
        """gamma is read off the integrals and compared with what was measured: an echo that is one part in a hundred too long and light that is bent
        by one part in a thousand too much lie outside the error"""
        for name, factor, title in (("echo_delay", mpf("1.01"), "echo: gamma"), ("echo_delay", mpf("0.99"), "echo: gamma"), ("bending", mpf("1.001"), "bending: gamma"), ("bending", mpf("0.999"), "bending: gamma"), ("perihelion", mpf("1.0001"), "Mercury, seconds of arc")):
            right = getattr(yy, name)
            with mock.patch.object(yy, name, lambda *a, right=right, factor=factor, **k: factor * right(*a, **k)):
                found = failed_tests("solar_tests")
            self.assertTrue(any(t.startswith(title) for t in found), (name, factor, found))

    def test_a_redshift_that_is_seen_from_nowhere(self):
        right = yy.redshift
        self.wrong("solar_tests", redshift=lambda law, sun=yy.SUN, seen_from=None: right(law, sun))

    # --- a moving body
    def test_a_moving_body_with_a_wrong_rule(self):
        right = yy.moving_body

        def other(**change):
            return lambda p, m=1: dict(right(p, m), **{k: v(p, m, right(p, m)) for k, v in change.items()})
        self.wrong("mass_shell", moving_body=other(momentum=lambda p, m, b: m * mp.sqrt(2 * yy.high(p))))          # Newton's momentum
        self.wrong("mass_shell", moving_body=other(energy=lambda p, m, b: m * p))          # without the rest energy
        self.wrong("mass_shell", moving_body=other(energy=lambda p, m, b: 1 + p))          # without the mass
        self.wrong("mass_shell", moving_body=other(speed=lambda p, m, b: b["momentum"]))
        self.wrong("mass_shell", moving_body=other(lab_time=lambda p, m, b: 1 / (1 + p)))

    # --- two histories
    def test_the_mean_cost_with_a_wrong_factor(self):
        right = yy.mean_cost
        self.wrong("dissipation", mean_cost=lambda P, R: 2 * right(P, R))
        self.wrong("dissipation", mean_cost=lambda P, R: right(R, P) if min(P) > 0 else right(P, R))

    def test_entropy_with_a_wrong_rule(self):
        right = yy.excess
        self.wrong("dissipation", excess=lambda P, R: right(R, P) if min(P) > 0 else right(P, R))
        self.wrong("dissipation", excess=lambda P, R: right(P, R) / mp.log(2))
        self.wrong("dissipation", excess=lambda P, R: -right(P, R))

    def test_pearsons_distance_from_the_wrong_side(self):
        self.wrong("dissipation", chi_square=lambda P, R: sum((p - q) ** 2 / p for p, q in zip(P, R)))

    def test_a_limit_that_is_too_small(self):
        self.wrong("dissipation", excess_limit=lambda e: e / (6 * (1 - e) ** 2))

    # --- the arithmetic under all of it
    def test_letters_that_are_always_equal(self):
        """an identity test that says yes to everything is found out by the wrong identities"""
        for section in ("identities", "schwarzschild"):
            self.wrong(section, target=Letter, __eq__=lambda self, o: True)

    def test_letters_that_are_never_equal(self):
        self.wrong("identities", target=Letter, __eq__=lambda self, o: False)

    def test_a_wrong_slope(self):
        right = Letter.slope
        self.wrong("identities", target=Letter, slope=lambda self, name: -right(self, name))

    def test_complex_fractions_with_a_wrong_product(self):
        for section in ("surface", "swap", "four_point"):
            self.wrong(section, target=Q, __mul__=lambda a, b: (lambda b: Q(a.re * b.re + a.im * b.im, a.re * b.im + a.im * b.re))(Q.of(b)))


class TheLog(unittest.TestCase):
    """the tool that says PASS and FAIL"""

    def verdict(self, use):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "T.txt")
            log = bf.Log(p)
            log.head("one test")
            try:
                use(log)
            finally:
                log.file.close()
                with open(p, encoding="utf-8") as f:
                    self.text = f.read()
            self.assertEqual(log.passed + len(log.failed), 1)
            self.assertIn("PASS" if log.passed else "FAIL", self.text)
            return bool(log.passed)

    def test_what_is_expected_stands_there_first(self):
        """a computation that stops leaves EXPECTED without GOT"""
        with self.assertRaises(ZeroDivisionError):
            self.verdict(lambda log: log.equal("stops", 1, lambda: 1 / 0, bf.HAND))
        self.assertIn("EXPECTED  1", self.text)
        self.assertNotIn("GOT", self.text)

    def test_equal(self):
        nan, third = mpf("nan"), Fr(1, 3)
        for want, got, tol, good in ((third, third, 0, True), (third, Fr(1, 4), 0, False), (third, float(third), 0, False), (third, float(third), 1e-15, True), (mpf(2), mpf(2) * (1 + mpf(10) ** -9), 1e-9, True), (mpf(2), mpf(2) * (1 + mpf(10) ** -8), 1e-9, False),
                                     (mpf(0), mpf("1e-46"), 1e-45, True), (mpf(0), mpf("1e-44"), 1e-45, False), (mpf(1), nan, 1e-3, False), (nan, nan, 1e-3, False), ((1, 2), (1, 2), 0, True), ((1, 2), (2, 1), 0, False), ((mpf(1), mpf(2)), (mpf(1),), 1e-3, False),
                                     ((mpf(1), mpf("1e-9")), (mpf(1), mpf(0)), 1e-12, False), ("turn", "boost", 0, False), (True, False, 0, False), (mpc(1, 1), mpc(1, -1), 1e-9, False)):
            self.assertEqual(self.verdict(lambda log: log.equal("", want, lambda: got, bf.HAND, tol)), good, (want, got, tol))

    def test_limits(self):
        for name, got, good in (("under", 0.5, True), ("under", 1.0, True), ("under", 1.5, False), ("under", mpf("nan"), False), ("over", 1.5, True), ("over", 0.5, False), ("over", mpf("nan"), False)):
            self.assertEqual(self.verdict(lambda log: getattr(log, name)("", 1.0, lambda: got)), good, (name, got))

    def test_letters(self):
        z = Letter("z")
        self.assertTrue(self.verdict(lambda log: log.holds("", lambda: (z + 1) ** 2 == z * z + 2 * z + 1)))
        self.assertFalse(self.verdict(lambda log: log.holds("", lambda: (z + 1) ** 2 == z * z + 1)))
        self.assertTrue(self.verdict(lambda log: log.breaks("", lambda: (z + 1) ** 2 == z * z + 1)))
        self.assertFalse(self.verdict(lambda log: log.breaks("", lambda: (z + 1) ** 2 == z * z + 2 * z + 1)))


class Tags(unittest.TestCase):
    def test_every_number_says_where_it_comes_from(self):
        place = next(p for p in ("out", "published") if os.path.isfile(os.path.join(ROOT, p, "fixtures.json")))
        with open(os.path.join(ROOT, place, "fixtures.json"), encoding="utf-8") as f:
            numbers = json.load(f)
        bare, count = [], 0

        def look(x, path, tagged):
            nonlocal count
            if isinstance(x, dict):
                if "tag" in x:
                    self.assertIn(x["tag"], (bf.CALC, bf.INPUT, bf.EST, bf.ASSUMED), path)
                    tagged = True
                for k, v in x.items():
                    if k != "tol":
                        look(v, f"{path}.{k}", tagged)
            elif isinstance(x, list):
                for i, v in enumerate(x):
                    look(v, f"{path}[{i}]", tagged)
            elif isinstance(x, (int, float)) and not isinstance(x, bool):
                count += 1
                if not tagged:
                    bare.append(path)
        look({k: v for k, v in numbers.items() if k != "meta"}, "", False)
        self.assertEqual(bare, [])
        self.assertGreater(count, 5000)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
