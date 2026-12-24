"""Tests of the formulas in the paper on examples. Standard library only."""
import math
import random
import sys
import unittest
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "model")]
import check_paper as c  # noqa: E402
import engine as e  # noqa: E402
import results as r  # noqa: E402

TURN = 0.64


def turned(p=TURN):
    return r.rays(r.PAIR), r.rays(e.mix(p, r.PAIR))


def random_change(seed, count=3):
    rng = random.Random(seed)
    rows = [(complex(rng.gauss(0, 1), rng.gauss(0, 1)), complex(rng.gauss(0, 1), rng.gauss(0, 1))) for _ in range(count)]
    return r.rays(rows), r.rays(e.apply_matrix(r.THIRD, rows))


def arctangent(n):
    """arctan(1/n) in the current decimal precision, by its series."""
    out, term, k = Decimal(0), Decimal(1) / n, 0
    while abs(term) > Decimal(10) ** -398:
        out, term, k = out + (-1) ** k * term / (2 * k + 1), term / (n * n), k + 1
    return out


class Crossings(unittest.TestCase):
    def test_table_is_a_distribution(self):
        for seed in range(5):
            A, B = random_change(seed)
            m2 = e.dot(e.total(A), e.total(A))
            self.assertLess(e.balance_defect(A, B), 1e-12 * m2)
            for X, Y in ((A, A), (A, B), (B, B)):
                table = [x for row in e.contact_table(X, Y, m2) for x in row]
                self.assertGreaterEqual(min(table), -1e-15)
                self.assertAlmostEqual(math.fsum(table), 1, 12)

    def test_rows_and_columns_of_the_table(self):
        # Lemma 1, for packets of unequal energies, at rest and seen by a moving observer.
        for seed in range(5):
            for speed in (0, 0.8):
                A, B = ([e.boost(p, (1, 2, -1), speed) for p in packet] for packet in random_change(seed))
                P = e.total(A)
                m2 = e.dot(P, P)
                for X, Y in ((A, A), (A, B), (B, B)):
                    self.assertGreater(min(e.dot(p, q) + 1e-13 * p[0] * q[0] for p in X for q in Y), 0)
                    table = e.contact_table(X, Y, m2)
                    for line, rays in ((table, X), (list(zip(*table)), Y)):
                        for cells, k in zip(line, rays):
                            self.assertAlmostEqual(math.fsum(cells), e.dot(k, P) / m2, 11)

    def test_two_rays(self):
        for p in (0.001, 0.1, 0.5, 0.64, 0.999):
            A, B = turned(p)
            self.assertAlmostEqual(e.gamma_entropy(A, B), 16 * e.binary_entropy(p), 11)

    def test_determinant_is_the_product(self):
        rng = random.Random(3)
        for _ in range(20):
            (a, b), (c, d) = [(complex(rng.gauss(0, 1), rng.gauss(0, 1)), complex(rng.gauss(0, 1), rng.gauss(0, 1))) for _ in "ab"]
            self.assertAlmostEqual(abs(a * d - b * c) ** 2, 2 * e.dot(e.momentum((a, b)), e.momentum((c, d))), 11)


    def test_nearly_parallel_rays(self):
        rows = [(1, 0), (1, 1e-9)]
        self.assertAlmostEqual(e.gamma_from_pairs(rows, e.mix(0.3, rows)) / (4e-18 * e.binary_entropy(0.3)), 1, 9)
        with self.assertRaises(ValueError):
            e.gamma_from_pairs(rows, [(1, 0), (1, 1e-3)])

    def test_cancellation_in_the_determinant(self):
        # Here ab' and ba' agree to every stored digit of the product. Rounded arithmetic would give zero.
        t = 2.0 ** -28
        rows = [(1, 1 + t), (1 - t, 1)]
        self.assertEqual((1 + t) * (1 - t), 1.0)
        self.assertEqual(e.crossing(*rows), t ** 4 / 2)
        self.assertEqual(e.gamma_from_pairs(rows, rows), 0)
        with self.assertRaises(ValueError):
            e.gamma_from_pairs(rows, e.mix(0.3, rows))

    def test_tiny_changes_with_exactly_equal_totals(self):
        # Rays (u,v),(-v,u) become (u,-v),(v,u). Both totals are exact, and p = (2uv/(u^2+v^2))^2 can be as small as we like.
        for k in (1, 4, 10, 20, 27, 60, 200):
            for unit in (2.0 ** -30, 1.0, 2.0 ** 30):
                u, v = unit * 2.0 ** k, unit * 2.0 ** -k
                A, B = ((u, v), (-v, u)), ((u, -v), (v, u))
                m2 = (u * u + v * v) ** 2
                g = e.gamma_from_pairs(A, B)
                self.assertGreater(g, 0)
                self.assertAlmostEqual(g / (4 * m2 * e.binary_entropy((2 * u * v) ** 2 / m2)), 1, 13)
        # The second pair has m^2 near 2^1200, beyond a float. The answer is not.
        for k in (20, 300):
            u, v = 2.0 ** k, 2.0 ** -k
            self.assertAlmostEqual(e.gamma_from_pairs(((u, v), (-v, u)), ((u, -v), (v, u))) / (16 * (1 + (4 * k - 2) * math.log(2))), 1, 14)

    def test_changes_below_the_rounding_are_refused(self):
        u, v = 2.0 ** 20, 2.0 ** -20
        A, B = [[e.momentum(x) for x in X] for X in (((u, v), (-v, u)), ((u, -v), (v, u)))]
        for f in (e.gamma_entropy, e.gamma_pairs):
            with self.assertRaises(ValueError):
                f(A, B)
        for p in (1e-3, 1e-6, 1e-9, 1e-12, 1e-15, 1e-18):
            for f, X, Y in ((e.gamma_from_pairs, r.PAIR, e.mix(p, r.PAIR)), (e.gamma_entropy, *turned(p))):
                try:
                    self.assertAlmostEqual(f(X, Y) / (16 * e.binary_entropy(p)), 1, 5)
                except ValueError:
                    self.assertLess(p, 1e-9)

    def test_answers_too_small_for_double_precision(self):
        # The true value is ln 2 times the smallest positive number. Rounding would change it by 44 percent.
        for power, fits in ((-269, False), (-260, False), (-250, True)):
            u, h = 2.0 ** power, (1 + 1j) / 2
            packets = ((u, 0), (0, u)), ((h * u, h * u), (-h.conjugate() * u, h.conjugate() * u))
            if fits:
                self.assertAlmostEqual(e.gamma_from_pairs(*packets) * 2.0 ** (-4 * power), 4 * math.log(2), 11)
            else:
                with self.assertRaises(ValueError):
                    e.gamma_from_pairs(*packets)

    def test_unequal_totals_are_refused(self):
        # Sixteen pieces of one ray and a slightly stronger opposite ray. The entropies alone would give a negative number.
        up, down, d = (1.0, 0.0, 0.0, 1.0), (1.0, 0.0, 0.0, -1.0), 2.0 ** -29
        A, pieces = [up, down], [tuple(x / 16 for x in up)] * 16
        B = pieces + [tuple((1 + d) * x for x in down)]
        self.assertLess(e.gamma_three_entropies(A, B), 0)
        self.assertAlmostEqual(e.gamma_pairs(A, [tuple((1 + 2.0 ** -10) * x for x in down), up]) / (4 / 3 * 2.0 ** -20), 1, 6)
        for shift in (d, 2.0 ** -41, 2.0 ** -50):
            with self.assertRaises(ValueError):
                e.gamma_entropy(A, pieces + [tuple((1 + shift) * x for x in down)])
        self.assertEqual(e.gamma_entropy(A, pieces + [down]), 0)
        root = math.sqrt(2)
        with self.assertRaises(ValueError):
            e.gamma_from_pairs([(root, 0), (0, root)], [(root / 4, 0)] * 16 + [(0, root * (1 + 2.0 ** -30))])

    def test_a_fast_observer_sees_the_missing_part(self):
        # The totals differ by one part in 2^51 of one ray. Seen by an observer moving close to the speed of light this is a large energy.
        u, v, h = 2.0 ** 40, 2.0 ** -40, (1 + 1j) / 2
        A = ((u, 0), (0, v))
        self.assertAlmostEqual(e.gamma_from_pairs(A, ((h * u, h * v), (-h.conjugate() * u, h.conjugate() * v))), 4 * math.log(2), 13)
        q = 1 + 2.0 ** -52
        with self.assertRaises(ValueError):
            e.gamma_from_pairs(A, ((q * h * u, q * h * v), (-h.conjugate() * u, h.conjugate() * v)))

    def test_very_unequal_energies(self):
        # Two strong rays turn by a right angle. A third ray, weaker by 2^-1100 in energy, does nothing.
        u, v = 2.0 ** 50, 2.0 ** -500
        g = e.gamma_from_pairs(((u, u), (u, -u), (v, 0)), ((u, 1j * u), (u, -1j * u), (v, 0)))
        self.assertAlmostEqual(g / (16 * u ** 4 * math.log(2)), 1, 14)

    def test_answers_and_refusals_on_random_changes(self):
        # Turns from p=1e-14 up, unequal energies, damaged totals, split rays. Each answer is compared with the double sum of the kernel in 60 digits.
        def sky(rows_a, rows_b):
            def digits(x):
                return Decimal(x.numerator) / x.denominator
            s = [(sign * e.pair_energy(r), r) for sign, X in ((-1, rows_a), (1, rows_b)) for r in X]
            out = Decimal(0)
            for x, a in s:
                for y, b in s:
                    w = e.exact_crossing(a, b) / abs(x * y)
                    out += digits(x * y) * (1 + digits(1 - w) / 3 + (2 * digits(w) * (digits(w) / 2).ln() if w else 0))
            return float(out)
        rng, answers = random.Random(1), [0, 0]
        with localcontext() as ctx:
            ctx.prec = 60
            for _ in range(400):
                n, size = rng.choice((2, 3, 4)), 10 ** rng.uniform(-6, 6)
                rows = [tuple(size * 10 ** rng.uniform(-3, 3) * complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in "ab") for _ in range(n)]
                new = list(rows)
                new[0], new[1] = e.mix(10 ** rng.uniform(-14, 0) / 2, rows[:2], rng.uniform(0, 6))
                if rng.random() < 0.3:
                    new[0] = tuple((1 + 10 ** rng.uniform(-16, -9)) * x for x in new[0])
                if rng.random() < 0.3:
                    new = new[:-1] + [tuple(math.sqrt(0.5) * x for x in new[-1])] * 2
                truth = sky(rows, new)
                aa, ab, bb = [[[e.exact_crossing(a, b) for b in Y] for a in X] for X, Y in ((rows, rows), (rows, new), (new, new))]
                terms = e.frame_terms([e.exact_momentum(x) for x in rows], [e.exact_momentum(x) for x in new], sum(map(sum, aa)))
                self.assertAlmostEqual(float(e.entropy_difference(aa, ab, bb) + sum(terms)) / truth, 1, 12)
                for i, f in enumerate((lambda: e.gamma_from_pairs(rows, new), lambda: e.gamma_entropy(r.rays(rows), r.rays(new)))):
                    try:
                        value = f()
                    except ValueError:
                        continue
                    answers[i] += 1
                    self.assertAlmostEqual(value / truth, 1, delta=2e-6)
        self.assertGreater(min(answers), 50)

    def test_light_like_totals_are_refused(self):
        with self.assertRaises(ValueError):
            e.gamma_entropy([(1.0, 0.0, 0.0, 1.0)], [(1.0, 0.0, 0.0, 1.0)])
        with self.assertRaises(ValueError):
            e.gamma_from_pairs([(1, 0)], [(1, 0)])

    def test_three_entropies_of_a_split_ray(self):
        A = r.rays(r.PAIR)
        for X, Y, value in ((A, A, 2), (A, r.halves(A), 4), (r.halves(A), r.halves(A), 8)):
            self.assertAlmostEqual(e.contact_entropy(X, Y, 4), math.log(value), 14)
        self.assertAlmostEqual(e.gamma_three_entropies(A, r.halves(A)), 0, 13)
        for seed in range(4):
            A, B = random_change(seed)
            self.assertAlmostEqual(e.gamma_three_entropies(A, B) / e.gamma_entropy(A, B), 1, 11)

    def test_units_of_energy(self):
        # Energies scale with the square of the pairs and the average with the square of the energies.
        rows = [(1 + 2j, 0.3), (-0.4j, 1.7), (0.2, -1 + 0.5j)]
        g = e.gamma_from_pairs(rows, e.apply_matrix(r.THIRD, rows))
        for unit in (1e-8, 3e-3, 7.0, 1e8):
            big = [tuple(unit * x for x in row) for row in rows]
            for value in (e.gamma_from_pairs(big, e.apply_matrix(r.THIRD, big)), e.gamma_entropy(r.rays(big), r.rays(e.apply_matrix(r.THIRD, big)))):
                self.assertAlmostEqual(value / g / unit ** 4, 1, 11)


class Sky(unittest.TestCase):
    def test_signal_next_to_the_ray(self):
        n, b, f = e.frame(0.3, 1.1)
        self.assertEqual(e.ray_signal(n, b, f, n), 0)
        slant = (0.6, 0.8, 0.0)
        self.assertEqual(e.ray_signal(slant, (0.8 * 0.8, -0.6 * 0.8, -0.6), (-0.48, 0.36, -0.8), slant), 0)
        for angle in (1e-3, 1e-7, 1e-12):
            a = tuple(math.cos(angle) * x + math.sin(angle) * y for x, y in zip(n, b))
            self.assertAlmostEqual(abs(e.ray_signal(n, b, f, a)), 2, 5)
        self.assertEqual(e.ray_signal((0, 0, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)), 0)

    def test_signal_as_defined(self):
        rng = random.Random(12)
        for _ in range(20):
            n, b, f = e.frame(rng.uniform(-1, 1), rng.uniform(0, 6))
            a, _, _ = e.frame(rng.uniform(-1, 1), rng.uniform(0, 6))
            w = complex(sum(x * y for x, y in zip(b, a)), sum(x * y for x, y in zip(f, a)))
            self.assertAlmostEqual(abs(e.ray_signal(n, b, f, a) - w * w / (1 - sum(x * y for x, y in zip(n, a)))), 0, 10)

    def test_kernel_by_rings(self):
        for c in (-1, -0.5, -0.1, 0, 0.5, 0.8, 1):
            self.assertAlmostEqual(e.sky_kernel(c), e.kernel_by_rings(c), 5)

    def test_entropy_equals_the_sky_average(self):
        for seed in (1, 2):
            A, B = random_change(seed)
            g = e.gamma_entropy(A, B)
            self.assertAlmostEqual(e.gamma_pairs(A, B) / g, 1, 11)
            self.assertAlmostEqual(e.gamma_sky(A, B, 240, 480) / g, 1, delta=1e-4)

    def test_powers(self):
        A, B = random_change(4)
        g = e.gamma_entropy(A, B)
        tail = 4 * e.direction_energy_square(A, B) / 400
        self.assertAlmostEqual((e.gamma_moments(A, B, 400) + tail) / g, 1, 4)
        self.assertAlmostEqual(e.moment_array_distance(A, B, 3), e.moment_distance(A, B, 3), 10)

    def test_error_of_the_tail(self):
        # Two opposite rays turned by p. The exact terms are 4[1-(1-p)^n-p^n], so the error is a sum of (1-p)^n + p^n.
        for p in (2.0 ** -42, 1e-9, 1e-6, 1e-3, 0.02, 0.3):
            A, B = turned(p)
            self.assertAlmostEqual(e.direction_energy_square(A, B), 4, 9)
            for top in (10, 400):
                q = 1 - p
                error = 16 * (math.fsum((q ** n + p ** n) / (n * (n - 1)) for n in range(top + 1, 60001)) + q ** 60001 / 60000 * (p < 1e-5))
                bound = e.tail_error_bound(A, B, top)
                self.assertGreater(bound, 0)
                self.assertLessEqual(error, bound * (1 + 1e-9))
        A, B = turned(1e-6)
        self.assertGreater(e.tail_error_bound(A, B, 400), 100 * e.gamma_entropy(A, B))

    def test_same_sky_gives_zero(self):
        A, _ = random_change(5)
        self.assertAlmostEqual(e.gamma_entropy(A, r.halves(A)), 0, 10)
        A, B = turned(1)
        self.assertAlmostEqual(e.gamma_entropy(A, B), 0, 10)

    def test_visible_ray_bound(self):
        A, B = turned()
        # net energy 1 along each outgoing ray, nearest other direction at the turning angle
        gap = 1 - max(abs(2 * TURN - 1), -1)
        self.assertGreater(e.gamma_entropy(A, B), 4 * gap / (2 - gap))


class Observers(unittest.TestCase):
    def test_balanced_is_the_same_for_every_observer(self):
        rng = random.Random(8)
        A, B = random_change(6)
        g = e.gamma_entropy(A, B)
        for _ in range(8):
            axis, speed = [rng.gauss(0, 1) for _ in range(3)], rng.uniform(0, 0.97)
            moved = [[e.boost(k, axis, speed) for k in X] for X in (A, B)]
            self.assertAlmostEqual(e.gamma_entropy(*moved) / g, 1, 9)

    def test_unbalanced_is_not(self):
        values = [row["missing"] for row in r.observer_table()]
        self.assertGreater(max(values) - min(values), 0.2)

    def test_only_one_shape_survives(self):
        for row in r.shape_table():
            if row["shape"] == "t log t":
                self.assertAlmostEqual(row["ratio"], 1, 12)
            else:
                self.assertGreater(abs(row["ratio"] - 1), 0.2)


class Delay(unittest.TestCase):
    def test_energy_levels_off(self):
        self.assertEqual({round(e.work(s), 12) for s in (1, 1.5, 7, 1e5)}, {round(8 / 3, 12)})
        self.assertLess(e.work(0.5), e.work(1))
        self.assertAlmostEqual(r.deficit_area(), 1, 5)

    def test_number_against_the_frequency_integral(self):
        for s in (0.25, 1.0, 3.0, 10.0):
            self.assertAlmostEqual(e.distance(s), e.distance_by_frequency(s, top=2000.0), 6)

    def test_number_against_ninety_digits(self):
        # The complete count at every delay plotted in Figure 2, at the change of method at s=2 and far beyond.
        delays = [10 ** x for x in c.LOG_DELAYS] + [0.01, 1.99, 2.0, 2.01, 19.0, 20.0, 21.0, 1e9]
        self.assertEqual(len(c.LOG_DELAYS), 74)
        self.assertLess(max(abs(e.distance(s) - e.distance_reference(s)) for s in delays), 1e-13)
        self.assertAlmostEqual(e.distance(19), 3.0536153633487, 12)

    def test_short_delays_have_all_their_digits(self):
        # The exact cubic for the energy, and the formula of the count with enough digits for its own cancellation.
        for x in list(range(-149, 0, 4)) + [-0.75, -0.61, -0.6, -0.35, -0.3, -0.1]:
            s = 10.0 ** x
            q = Fraction(s)
            exact = 16 * q * q * (1 - q) if 2 * q <= 1 else Fraction(8, 3) - Fraction(16, 3) * (1 - q) ** 3
            self.assertLess(abs(e.work(s) / float(exact) - 1), 1e-15)
            self.assertLess(abs(e.distance(s) / e.distance_reference(s, 90 - 2 * math.floor(x)) - 1), 1e-13)
        self.assertEqual((e.work(0), e.distance(0)), (0, 0))
        self.assertEqual(e.work(2.0 ** -30), 2.0 ** -56 * (1 - 2.0 ** -30))
        self.assertGreater(e.distance(2.0 ** -54), e.distance(2.0 ** -55))
        for s in (0.1, 0.4, 0.5, 0.6, 0.9, 1, 3):
            self.assertAlmostEqual(e.work(s), 2 * (e.overlap(0) - e.overlap(s)), 14)
        for f in (e.work, e.distance):
            for s in (-1, 1e-200, math.inf, math.nan):
                with self.assertRaises(ValueError):
                    f(s)

    def test_moments_of_the_overlap(self):
        xs, ws = e.legendre_nodes(20)
        for k in (0, 1, 2, 3, 10):
            direct = math.fsum(w / 4 * ((h + x) / 4 + q) ** (2 * k) * e.overlap((h + x) / 4 + q) * 2
                               for h, q in ((1, 0), (1, 0.5)) for x, w in zip(xs, ws))
            self.assertAlmostEqual(direct, float(e.overlap_moment(k)), 14)

    def test_number_grows_as_a_logarithm(self):
        for s in (1e2, 1e4, 1e7):
            self.assertAlmostEqual(e.distance(math.e * s) - e.distance(s), 2 / math.pi, 4)

    def test_bound_on_the_error(self):
        second = 2 * math.fsum(((j + 0.5) / 2000) ** 2 * e.overlap((j + 0.5) / 2000) for j in range(2000)) / 2000
        for s1, s2 in ((2.1, 3), (3, 50), (10, 1e4)):
            error = abs(e.distance(s2) - e.distance(s1) - 2 / math.pi * math.log(s2 / s1))
            self.assertLessEqual(error, 4 * second / (3 * math.pi * s1 ** 2) + 1e-12)

    def test_overlap_from_the_pulse(self):
        for s in (0, 0.1, 0.25, 0.4, 0.5, 0.7, 0.99, 1, 1.5):
            self.assertAlmostEqual(e.overlap(s), e.overlap_by_time(s), 13)

    def test_spectrum_from_the_pulse(self):
        for w in (0.1, 1, 5, 20, 40):
            self.assertAlmostEqual(e.pulse_spectrum(w), (math.sin(w / 4) / (w / 4)) ** 4, 12)
        for s in (0.25, 1.0, 10.0):
            self.assertAlmostEqual(e.work_by_frequency(s), e.work(s), 5)

    def test_early_reversal_can_cost_more(self):
        # f(u) = g(u) - g(u-2)/2 with the tent g. The two parts do not overlap.
        def f(u):
            return e.pulse(u) - e.pulse(u - 2) / 2

        def work(s, n=4000):
            return math.fsum((f(8 * (i + 0.5) / n) - f(8 * (i + 0.5) / n - s)) ** 2 for i in range(n)) * 8 / n
        self.assertGreater(work(2), work(4) + 1)

    def test_number_can_fall_for_a_while(self):
        # The tent followed by nine tenths of its reverse. The change left at the end is a tenth of the tent.
        def number(s):
            def part(x):
                return 1.81 * e.log_potential(x) - 0.9 * e.log_potential(x - 2) - 0.9 * e.log_potential(x + 2)
            return 2 / math.pi * (part(s) - part(0))
        self.assertLess(number(14), number(7))
        self.assertAlmostEqual(number(1e9) - number(1e8), 0.01 * 2 / math.pi * math.log(10), 9)

    def test_recovered_spectrum_predicts_other_delays(self):
        # Algebra of Proposition 12 on point masses, including two where one of the factors is zero.
        def d(s, w):
            return 2 * (1 - math.cos(w * s))
        nu = {0.3: 1.1, 2 * math.pi: 0.4, math.sqrt(2) * math.pi: 0.7, 40.0: 0.02}
        one, root = ({w: d(s, w) * x for w, x in nu.items()} for s in (1, math.sqrt(2)))
        for w, x in nu.items():
            found = (one[w] + root[w]) / (d(1, w) + d(math.sqrt(2), w))
            for s in (0.1, 3.0, 17.0):
                self.assertAlmostEqual(d(s, w) * found, d(s, w) * x, 12)


class EvenLaunch(unittest.TestCase):
    def test_ring_mean_of_a_launch(self):
        # Density 1 + k P2 about an axis. The mean signal on every ring vanishes only for k = 0.
        def ring(z, x):
            return 4 * max(x - z, 0) / (1 - z * z) - (1 - z) * (1 + (2 + z) * x) / (1 + z)

        def mean(z, k):
            xs, ws = e.legendre_nodes(12)
            return math.fsum(w * (hi - lo) / 4 * ring(z, x) * (1 + k * (3 * x * x - 1) / 2)
                             for lo, hi in ((-1, z), (z, 1)) for q, w in zip(xs, ws) for x in ((lo + hi) / 2 + (hi - lo) / 2 * q,))
        for z in (-0.6, 0.0, 0.5):
            self.assertAlmostEqual(mean(z, 0), 0, 12)
            self.assertGreater(abs(mean(z, 0.3)), 0.01)


class Tension(unittest.TestCase):
    def test_conservation(self):
        def psi(t, x):
            return math.sin(1.3 * t + 0.7 * x) + t * x * x

        def slope_t(t, x):
            return 1.3 * math.cos(1.3 * t + 0.7 * x) + x * x

        def slope_x(t, x):
            return 0.7 * math.cos(1.3 * t + 0.7 * x) + 2 * t * x
        for b in ((1, 0), (0, 1), (0.4, -1.2)):
            inside, boundary = e.tension_balance(psi, slope_t, slope_x, b)
            self.assertAlmostEqual(inside, boundary, 11)
            inside, boundary = e.tension_balance(psi, slope_t, slope_x, b, strip=False)
            self.assertGreater(abs(inside - boundary), 0.1)

    def test_signal_against_the_source(self):
        rng = random.Random(9)
        for _ in range(30):
            u, z = rng.uniform(0.001, 0.999), rng.uniform(0, 0.99)
            self.assertAlmostEqual(e.turning_signal(u, z), e.turning_signal_from_source(u, z), 9)
        self.assertGreater(abs(e.turning_signal(0.5, 0.3) - e.turning_signal_from_source(0.5, 0.3, strip=False)), 0.5)

    def test_price_against_the_multipoles(self):
        for angle in (0.5, 1, 5, 15, 30, 60, 89, 90):
            self.assertAlmostEqual(e.turning_price(angle), e.turning_price_multipoles(angle), 5)

    def test_price_near_ninety_degrees(self):
        # The price vanishes like 4 c^2 + (8/3) c^3 with c the cosine of the half-angle.
        for gap in (1e-3, 1e-6, 1e-10, 2.0 ** -46):
            c = math.radians(90 - (90 - gap))
            self.assertLess(abs(e.turning_price(90 - gap) / (4 * c * c + 8 / 3 * c ** 3) - 1), 1e-8)
        self.assertEqual(e.turning_price(90), 0)
        c = math.cos(math.radians(60))
        self.assertAlmostEqual(e.turning_price(60), (1 + c) ** 2 * math.log((1 + c) / (1 - c)) - 2 * c, 14)
        self.assertAlmostEqual(e.turning_price(59.9999999999), e.turning_price(60), 10)

    def test_price_in_long_arithmetic(self):
        # Equation (37) as printed, with c the sine of 90 degrees minus the half-angle.
        with localcontext() as ctx:
            ctx.prec = 400
            pi = Decimal(16) * arctangent(5) - Decimal(4) * arctangent(239)
            for angle in (1e-150, 1e-100, 1e-20, 1e-6, 0.1, 5, 44.9, 45, 59.9, 60, 75, 89, 89.9999, 90 - 1e-9, 90 - 2.0 ** -46):
                y = (90 - Decimal(angle)) * pi / 180
                c, term, k = Decimal(0), y, 1
                while abs(term) > Decimal(10) ** -395:
                    c, term, k = c + term, -term * y * y / ((k + 1) * (k + 2)), k + 2
                exact = (1 + c) ** 2 * ((1 + c) / (1 - c)).ln() - 2 * c
                self.assertLess(abs(Decimal(e.turning_price(angle)) / exact - 1), Decimal("1e-14"))
        with self.assertRaises(ValueError):
            e.turning_price(2.0 ** -1074)

    def test_size_of_the_errors_of_the_second_calculations(self):
        for angle in (0.1, 0.2, 0.5, 1, 2, 5, 15, 30, 60, 80, 89, 90):
            self.assertLess(abs(e.turning_price_multipoles(angle) - e.turning_price(angle)), 1e-6)
        for angle in (1, 2, 80):
            self.assertLess(abs(e.turning_price_direct(angle) / e.turning_price(angle) - 1), 0.01)
        self.assertLess(e.turning_price_direct(90), 1e-6)

    def test_price_against_quadrature(self):
        for angle, digits in ((5, 2), (15, 3), (30, 4), (60, 4), (80, 4)):
            self.assertAlmostEqual(e.turning_price_direct(angle) / e.turning_price(angle), 1, digits)

    def test_narrow_cones(self):
        for angle in (0.1, 0.01, 1e-4):
            self.assertAlmostEqual(e.turning_price(angle), 8 * math.log(2 / math.radians(angle)) - 2, 2)

    def test_angles_outside_the_cone(self):
        for angle in (-1, 91, 120):
            for f in (e.turning_price, e.turning_price_multipoles, e.turning_price_direct):
                with self.assertRaises(ValueError):
                    f(angle)
        self.assertEqual((e.turning_price(0), e.turning_price_multipoles(0)), (math.inf, math.inf))
        for f, angle in ((e.turning_price_multipoles, 0.05), (e.turning_price_direct, 0), (e.turning_price_direct, 0.5)):
            with self.assertRaises(ValueError):
                f(angle)
        self.assertAlmostEqual(e.turning_price_multipoles(0.1), e.turning_price(0.1), 5)

    def test_single_axis_has_no_finite_price(self):
        self.assertGreater(e.beam_partial(20000) - e.beam_partial(200), 8 * math.log(100) - 0.1)
        self.assertGreater(e.beam_price(1e-9), e.beam_price(1e-6) + 27)
        self.assertEqual(e.turning_price(90), 0)

    def test_subtraction_in_the_corollary(self):
        self.assertEqual(e.largest_survivor(1, [0.5, 0.5]), 0)
        self.assertEqual(e.largest_survivor(1, []), 1)
        self.assertAlmostEqual(e.largest_survivor(1, [0.1, 0.1]), 0.8, 12)
        self.assertEqual(e.largest_survivor(1.0, iter([0.5, 0.5])), 0)
        for total, beams in ((1, [0.7, 0.7]), (1, [-0.1, 0.5]), (1, [math.nan]), (math.inf, [1])):
            with self.assertRaises(ValueError):
                e.largest_survivor(total, beams)


if __name__ == "__main__":
    unittest.main()
