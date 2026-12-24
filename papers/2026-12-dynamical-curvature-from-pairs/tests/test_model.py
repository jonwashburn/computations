"""Controls on the model: each test would notice a specific wrong formula or a missing hypothesis."""
from fractions import Fraction as Q
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import calculate  # noqa: E402
import engine as e  # noqa: E402
from engine import C  # noqa: E402

I4 = range(4)


class Numbers(unittest.TestCase):
    def test_equal_numbers_have_equal_hashes(self):
        self.assertEqual(len({C(1), 1, Q(1)}), 1)
        self.assertEqual(len({C(1, 1), C(1, -1), C(1)}), 3)

    def test_bounds_round_upward(self):
        import calculate
        self.assertEqual(calculate.up(Q(1, 3), 3), 0.334)
        self.assertEqual(calculate.up(Q(1, 4), 2), 0.25)

    def test_rational_enclosures(self):
        import calculate
        for x in (Q(2), Q(41, 16), Q(9, 16)):
            r = calculate.above_root(x)
            self.assertTrue(x <= r * r < x + Q(1, 10 ** 11))
        for x in (Q(0), Q(1, 2), Q(5, 2)):
            self.assertTrue(math.exp(x) * (1 - 1e-15) <= calculate.above_exp(x) <= math.exp(x) * (1 + 1e-14))

    def test_reading_stays_rational(self):
        self.assertIsInstance(e.reading((1, 2), (3, 4)), Q)
        self.assertEqual(e.reading((3 ** 40, 0), (1, 0)), Q(3 ** 40, 2))


class Order(unittest.TestCase):
    def test_rotation_leaves_sign(self):
        for w in e.all_orders():
            self.assertEqual({e.slope_sign(w[k:] + w[:k]) for k in range(4)}, {e.slope_sign(w)})

    def test_reversal_and_exchange(self):
        for w in e.all_orders():
            undone = w[::-1].swapcase()
            s0 = {"q": C(1, 2), "p": C(3), "r": C(0, -1)}
            z = C(Q(2, 3), 1)
            self.assertEqual(e.run(undone, e.run(w, s0, z), z), s0)

    def test_conjugate_is_needed_for_a_real_tide(self):
        z = C(1, 1)
        self.assertEqual((z * z).im, 2)
        self.assertEqual((z * z.conj()).im, 0)

    def test_missing_or_repeated_meeting_is_refused(self):
        for bad in ("", "abA", "aabB", "abABa", "abAC"):
            with self.assertRaises(ValueError):
                e.slope_sign(bad)

    def test_price_does_not_see_the_sign(self):
        self.assertEqual(e.price(e.shear(Q(1, 4))), e.price(e.shear(Q(-1, 4))))
        self.assertNotEqual(e.price(e.shear(Q(1, 4))), 4 * e.price(e.shear(Q(1, 2))))


class Wave(unittest.TestCase):
    def test_other_clocks_break_the_null_link(self):
        h, K, q, p = Q(1, 3), (Q(2), Q(0), Q(-2)), (Q(1), Q(2)), (Q(3), Q(-1))
        q2, p2 = e.kick_drift(h, K, q, p)
        def link(c):
            v = lambda a, b: c * (a[0] * b[0] + a[1] * b[1])
            return (2 * h * (v(q2, p2) - v(q, p)) - sum((x - y) ** 2 for x, y in zip(q2, q))
                    + h * h * (K[0] * q[0] ** 2 + K[2] * q[1] ** 2))
        self.assertEqual(link(Q(1, 2)), 0)
        self.assertNotEqual(link(Q(1)), 0)
        self.assertNotEqual(link(Q(-1, 2)), 0)

    def test_wrong_turn_is_not_the_wave(self):
        self.assertTrue(all(x[1] for x in e.compare_trains(Q(1, 5), Q(2), Q(5, 13), Q(12, 13), (1, 0), (0, 1), 6)))
        h, c, s = Q(1, 5), Q(5, 13), Q(12, 13)
        q, p = e.kick_drift(h, (Q(2), 0, Q(-2)), (1, 0), (0, 1))
        wrong = e.turn(c, s, q)
        self.assertNotEqual(wrong, e.device_step(h, Q(2), c, s, (1, 0), (0, 1))[0])

    def test_escape_depends_on_the_start_and_on_the_turn(self):
        size = lambda w, at: math.hypot(*e.rest_ray_float(1, w, 6, at)[0])
        self.assertGreater(size(Q(1, 2), (0, 1)), 100)
        self.assertLessEqual(size(Q(1, 2), (1, 0)), 1)
        self.assertLessEqual(size(Q(5, 4), (0, 1)), 5 / 3 + 1e-12)
        # the closed form solves q'' = -K q and starts at rest
        for w, at in ((Q(5, 4), (1, 1)), (Q(1, 2), (0, 1)), (Q(1, 2), (1, 0))):
            self.assertLess(math.hypot(*e.rest_ray_float(1, w, 0, at)[1]), 1e-15)
            step, u = 1e-5, 0.7
            (q0, p0), (q1, p1), (q, p) = (e.rest_ray_float(1, w, x, at) for x in (u - step, u + step, u))
            a, b, c = e.tide(1.0, math.cos(2 * float(w) * u), math.sin(2 * float(w) * u))
            for i, force in enumerate((a * q[0] + b * q[1], b * q[0] + c * q[1])):
                self.assertAlmostEqual((q1[i] - q0[i]) / (2 * step), p[i], 8)
                self.assertAlmostEqual((p1[i] - p0[i]) / (2 * step), -force, 8)

    def test_wave_derivatives_belong_to_the_stated_label(self):
        # the jets supplied at cos 2wu = 3/5 agree with differences of K(u) around that label
        w, S = Q(5, 4), Q(1)
        at, step = math.atan2(4, 3) / 2.5, 1e-4
        g = e.rotating_wave(S, w, Q(3, 5), Q(4, 5), (0, 0, 1, 0))[0][0]
        K = lambda u: math.cos(2.5 * u)
        self.assertAlmostEqual(float(g.v), K(at), 12)
        self.assertAlmostEqual(float(g.d[0]), (K(at + step) - K(at - step)) / (2 * step), 6)
        self.assertAlmostEqual(float(g.h[0][0]), (K(at + step) - 2 * K(at) + K(at - step)) / step ** 2, 5)
        with self.assertRaises(ValueError):
            e.rotating_wave(S, w, Q(3, 5), Q(3, 5), (0, 0, 1, 0))

    def test_growth_is_linear_at_the_threshold(self):
        # s^2 = omega^2: in the turning frame the ray from rest at (0,1) is (omega u, 1)
        for u in (0.0, 1.0, 50.0):
            (x, y), _ = e.rest_ray_float(Q(1), Q(1), u, (0.0, 1.0))
            self.assertAlmostEqual(math.hypot(x, y), math.hypot(u, 1), 9)
            for a, b in zip((x, y), e.wave_exact_float(Q(1), Q(1), u, (0.0, 1.0), (0.0, 0.0))[0]):
                self.assertAlmostEqual(a, b, 6)

    def test_stretching_the_plane_changes_the_source(self):
        # same area and same clock factor, transverse scales A e^(2F) and A e^(-2F) with F' = f at this event and F = F'' = 0
        r, phi, f = Q(3, 2), Q(2), Q(1, 3)
        plain = e.crossing_metric(r, Q(-1, 2), Q(-1, 3), phi, Q(1, 5))
        u = e.Jet.var(0, 0)
        out = [row[:] for row in plain]
        out[2][2] = plain[2][2] * u.compose(1, 2 * f, 4 * f * f)
        out[3][3] = plain[3][3] * u.compose(1, -2 * f, 4 * f * f)
        want = [[Q(0)] * 4 for _ in range(4)]
        want[0][0], want[1][1] = phi / r ** 2, Q(1, 5) / r ** 2
        self.assertEqual(e.geometry(plain)["G"], want)
        # Ric_uu loses 2 F'^2, and opposite stresses A_v F'/L appear along x and y, with 1/L = r
        want[0][0] -= 2 * f * f
        want[2][2], want[3][3] = Q(-1, 3) * f * r, -Q(-1, 3) * f * r
        g = e.geometry(out)
        self.assertEqual((g["G"], g["Ric"], g["scalar"]), (want, want, 0))

    def test_only_the_trial_function_cancels_the_extra_focusing(self):
        # L(A) = 1 at this event with slope L'(A): Ric_uu = phi/A + (1/(2A^2) + L'/(A L)) A_u^2
        r, phi, Au = Q(3, 2), Q(2), Q(-1, 2)
        A = r * r
        for slope in (Q(0), Q(1, 3), -1 / A, -1 / (2 * A)):
            Ric = e.geometry(e.general_factor_metric(r, Au, Q(-1, 3), phi, Q(1, 5), slope))["Ric"]
            self.assertEqual(Ric[0][0], phi / A + (1 / (2 * A * A) + slope / A) * Au ** 2)
            self.assertEqual(Ric[0][0] == phi / A, slope == -1 / (2 * A))

    def test_integer_derivatives_stay_exact(self):
        # aligned pair with a = d = 1 at t = 2: m = 9, m' = 6, m'' = 2, so G_tt = 3 (3/9)^2 = 1/3
        first, second, zero = (6, 0, 0, 0), ((2, 0, 0, 0),) + ((0,) * 4,) * 3, ((0,) * 4,) * 4
        g = [[e.Jet((9 if i == 0 else -9), tuple((1 if i == 0 else -1) * x for x in first), tuple(tuple((1 if i == 0 else -1) * x for x in r) for r in second))
              if i == j else e.Jet(0, (0,) * 4, zero) for j in I4] for i in I4]
        G = e.geometry(g)["G"]
        self.assertEqual(G[0][0], Q(1, 3))
        self.assertTrue(all(isinstance(x, Q) for row in G for x in row))

    def test_rate_bound_covers_both_senses_of_turning(self):
        self.assertEqual(calculate.rate_bound(Q(1), Q(-5, 4)), calculate.rate_bound(Q(1), Q(5, 4)))
        for omega in (Q(5, 4), Q(-5, 4), Q(3)):
            first, second = calculate.rate_bound(Q(1), omega)
            self.assertGreaterEqual(first, 1)  # dp/du = (-1, 1) at the start
            for k in range(60):
                u, w = k / 10, float(omega)
                q = e.rest_ray_float(1.0, w, u, (1.0, 1.0))[0]
                c, s = math.cos(2 * w * u), math.sin(2 * w * u)
                self.assertLessEqual(max(abs(c * q[0] + s * q[1]), abs(s * q[0] - c * q[1])), float(first) + 1e-9)
        with self.assertRaises(ValueError):
            calculate.rate_bound(Q(1), Q(1, 2))

    def test_composite_price_equals_the_sum_only_at_two(self):
        for size, same in ((Q(1, 2), False), (Q(1), False), (Q(2), True), (Q(3), False)):
            self.assertEqual(size ** 4 / 2 == 4 * (size ** 2 / 2), same)
            self.assertEqual(e.price(e.shear(size ** 2)), size ** 4 / 2)

    def test_a_finite_step_is_not_a_smooth_chord(self):
        q, p = e.kick_drift(1, (1, 0, -1), (1, 0), (0, 0))
        self.assertEqual((q, e.reading(q, p)), ((0, 0), 0))
        # the smooth ray from x = 1 to x = 0 is cos u - cot(1) sin u, and x x'/2 changes by cot(1)/2
        self.assertAlmostEqual(math.cos(1) - math.sin(1) / math.tan(1), 0)
        self.assertGreater(0.5 / math.tan(1), 0.3)

    def test_the_two_axis_clock_needs_the_sum_rule(self):
        cross = lambda q, p: (q[0] * p[1] - q[1] * p[0]) ** 2
        q, p, h = (Q(1), Q(2)), (Q(3), Q(-1)), Q(1, 3)
        moved = tuple(a + h * b for a, b in zip(q, p))
        self.assertEqual(cross(moved, p), cross(q, p))
        self.assertEqual((cross((0, 0), p), cross(q, (0, 0))), (0, 0))
        self.assertNotEqual(cross(q, p), 0)

    def test_balance_on_average_gives_the_same_limit(self):
        # K = (3,1) then (-1,-3): neither step is empty, two steps of size h differ from one pair of (1,-1) steps by order h^2
        def gap(h):
            q, p = (Q(1), Q(2)), (Q(-1), Q(1, 2))
            a = e.kick_drift(h, (-1, 0, -3), *e.kick_drift(h, (3, 0, 1), q, p))
            b = e.kick_drift(h, (1, 0, -1), *e.kick_drift(h, (1, 0, -1), q, p))
            return max(abs(x - y) for x, y in zip(sum(a, ()), sum(b, ())))
        self.assertGreater(gap(Q(1, 10)), 0)
        for h in (Q(1, 10), Q(1, 100), Q(1, 1000)):
            self.assertLessEqual(gap(h), 7 * h * h)
        # on the fixed interval 0 <= u <= 1 the rays approach x = cos u, y = cosh u with an error that halves with the step
        errors = []
        for n in (20, 40, 80, 160):
            q, p, worst = (1.0, 1.0), (0.0, 0.0), 0.0
            for k in range(n):
                q, p = e.kick_drift(1 / n, (3, 0, 1) if k % 2 == 0 else (-1, 0, -3), q, p)
                worst = max(worst, abs(q[0] - math.cos((k + 1) / n)), abs(q[1] - math.cosh((k + 1) / n)))
            errors.append(worst)
        self.assertLess(errors[-1], 0.02)
        for a, b in zip(errors, errors[1:]):
            self.assertTrue(1.8 < a / b < 2.2)

    def test_unbalanced_axes_are_not_vacuum(self):
        g = e.geometry(e.wave_metric((1, 0, Q(-1, 2)), (0, 0, 0), (0, 0, 0), (0, 0, 1, 1)))
        self.assertEqual(g["Ric"][0][0], Q(1, 2))

    def test_threshold(self):
        self.assertEqual(e.frequencies_squared(Q(1), Q(1))[1], 0)
        self.assertGreater(e.frequencies_squared(Q(1), Q(101, 100))[1], 0)
        self.assertLess(e.frequencies_squared(Q(1), Q(99, 100))[1], 0)

    def test_nine_displacements_leave_one_metric(self):
        K = (Q(2), Q(1), Q(-3))
        q = (Q(1), Q(2))
        H = K[0] * q[0] ** 2 + 2 * K[1] * q[0] * q[1] + K[2] * q[1] ** 2
        slopes = [(0, 0), (1, 0), (-1, 0), (2, 0), (-2, 0), (0, 1), (0, -1), (0, 2), (1, 1)]
        pairs = [(i, j) for i in I4 for j in range(i, 4)]
        def rank(rows):
            rows, r = [list(x) for x in rows], 0
            for c in range(len(pairs)):
                k = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
                if k is None:
                    continue
                rows[r], rows[k] = rows[k], rows[r]
                for i in range(r + 1, len(rows)):
                    f = rows[i][c] / rows[r][c]
                    rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
                r += 1
            return r
        rows = []
        for w in slopes:
            d = (Q(1), (Q(w[0] ** 2 + w[1] ** 2) - H) / 2, Q(w[0]), Q(w[1]))
            rows.append([d[i] * d[j] * (1 if i == j else 2) for i, j in pairs])
        self.assertEqual(rank(rows), 9)
        self.assertLess(rank(rows[:8]), 9)


class Expansion(unittest.TestCase):
    def test_phase_decides(self):
        for a, d, good in ((C(2), C(-3), True), (C(1, 1), C(2, 2), True), (C(0), C(1, 5), True), (C(1), C(1, Q(1, 9)), False)):
            t = Q(1, 4)
            s, g = e.pair_state(a, d, t), e.geometry(e.expanding_metric(a, d, t))
            T = e.six_streams(s["m"], s["E"])
            self.assertEqual(all(g["G"][i][j] == T[i][j] for i in I4 for j in I4), good)

    def test_no_rescaled_power_helps(self):
        s, g = e.pair_state(C(0, 1), C(1), Q(1)), e.geometry(e.expanding_metric(C(0, 1), C(1), Q(1)))
        T = e.six_streams(s["m"], s["E"])
        self.assertNotEqual(g["G"][0][0] / T[0][0], g["G"][1][1] / T[1][1])

    def test_normalization_of_the_streams_is_an_input(self):
        s, g = e.pair_state(C(1), C(1), Q(1)), e.geometry(e.expanding_metric(C(1), C(1), Q(1)))
        for C0, good in ((1, True), (Q(1, 2), False), (2, False)):
            T = e.six_streams(s["m"], s["E"], C0)
            self.assertEqual(all(g["G"][i][j] == T[i][j] for i in I4 for j in I4), good)
            self.assertEqual({g["G"][i][i] / T[i][i] for i in I4}, {1 / Q(C0)})

    def test_the_change_can_be_undone(self):
        c, t = C(1, -2), Q(3, 4)
        self.assertEqual(e.mul(e.shear(c * t), e.shear(c * -t)), e.ONE)
        self.assertEqual(e.inverse2(e.shear(c * t)), e.shear(c * -t))

    def test_four_streams_do_not_suffice(self):
        s, g = e.pair_state(C(1), C(1), Q(1)), e.geometry(e.expanding_metric(C(1), C(1), Q(1)))
        self.assertEqual(g["G"][3][3], s["E"] / s["m"])
        self.assertNotEqual(g["G"][0][0], 2 * s["E"] / s["m"])

    def test_zero_scale_is_refused(self):
        with self.assertRaises(ValueError):
            e.expanding_metric(C(1), C(1), -1)


class Streams(unittest.TestCase):
    def test_continuous_power_without_a_rate(self):
        # sqrt t has no Lipschitz constant at 0; the errors stay below T d and T^2 d / 2 with d = sqrt h, the change in a tick
        for n in (16, 64, 256):
            h, D, V = 1 / n, 0.0, 0.0
            for k in range(n):
                D, V = D + h * V + h * h * math.sqrt(k * h) / 2, V + h * math.sqrt(k * h)
            self.assertLessEqual(abs(V - 2 / 3), math.sqrt(h))
            self.assertLessEqual(abs(D - 4 / 15), math.sqrt(h) / 2)

    def test_latest_gain_and_total_gain_differ(self):
        h, z = Q(1, 2), [C(1)] * 4
        latest = [D for D, _ in e.area_history(h, z)]
        self.assertEqual(latest, [n * n * h * h / 2 for n in range(5)])
        running = [sum(latest[:k + 1]) for k in range(5)]
        self.assertNotEqual(latest, running)

    def test_one_stream_leaves_nothing(self):
        g = e.geometry(e.crossing_metric(1, Q(-1, 2), 0, 0, 0))
        self.assertTrue(all(x == 0 for a in g["R"] for b in a for c in b for x in c))

    def test_other_lapse_is_not_vacuum(self):
        J = e.Jet(1, (Q(-1, 2), Q(-1, 2), Q(0), Q(0)))
        g = e.geometry([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -J, 0], [0, 0, 0, -J]])
        self.assertNotEqual(g["Ric"][0][1], 0)

    def test_two_opposed_streams_exclude_one_scale(self):
        # w = 1/scale with both w_uu and w_vv nonzero and all other trace-free entries zero: scalar curvature cannot stay zero
        eta = ((0, 1, 0, 0), (1, 0, 0, 0), (0, 0, -1, 0), (0, 0, 0, -1))
        values = []
        for u in (Q(0), Q(1, 5)):
            U, V = e.Jet.var(0, u), e.Jet.var(1, 0)
            w = 1 + U + U * U + V * V
            W = w.compose(1 / w.v ** 2, -2 / w.v ** 3, 6 / w.v ** 4)
            values.append(e.geometry([[W * eta[i][j] for j in I4] for i in I4])["scalar"])
        self.assertEqual(values, [0, 0])
        V = e.Jet.var(1, Q(1, 5))
        U = e.Jet.var(0, 0)
        w = 1 + U + U * U + V * V
        W = w.compose(1 / w.v ** 2, -2 / w.v ** 3, 6 / w.v ** 4)
        self.assertNotEqual(e.geometry([[W * eta[i][j] for j in I4] for i in I4])["scalar"], 0)


class Curvature(unittest.TestCase):
    def test_flat_space_in_curved_coordinates(self):
        t = e.Jet.var(0, 2)
        g = e.geometry([[1, 0, 0, 0], [0, -(t * t), 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
        self.assertTrue(all(x == 0 for a in g["R"] for b in a for c in b for x in c))
        self.assertNotEqual(g["Gamma"][0][1][1], 0)

    def test_sphere_has_known_curvature(self):
        # unit sphere at latitude with cos = 4/5, sin = 3/5: Ric = g on the sphere factor, up to the sign of the metric
        y = e.Jet.var(2, 0)
        f = y.compose(Q(16, 25), -2 * Q(4, 5) * Q(3, 5), -2 * (Q(16, 25) - Q(9, 25)))
        g = e.geometry([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -f]])
        self.assertEqual((g["Ric"][2][2], g["Ric"][3][3], g["scalar"]), (1, Q(16, 25), -2))

    def test_symmetries(self):
        g = e.geometry(e.crossing_metric(Q(5, 4), Q(-1, 3), Q(-2, 5), Q(1, 2), Q(3, 7)))
        low = lambda i, j, k, l: sum(g["g"][l][m] * g["R"][m][i][j][k] for m in I4)
        for i in I4:
            for j in I4:
                for k in I4:
                    for l in I4:
                        self.assertEqual(low(i, j, k, l), -low(j, i, k, l))
                        self.assertEqual(low(i, j, k, l), low(k, l, i, j))
                        self.assertEqual(low(i, j, k, l) + low(j, k, i, l) + low(k, i, j, l), 0)


if __name__ == "__main__":
    unittest.main()
