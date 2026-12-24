"""Physics tests. The closed forms meet calculations that do not use them."""

from fractions import Fraction
import json
import math
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import engine as eng

DATA = json.loads((Path(__file__).resolve().parents[1] / "model" / "fixtures.json").read_text(encoding="utf-8"))


class TheLine(unittest.TestCase):
    def test_closed_form_against_integration(self):
        for x, N, kappa, m in ((2.5, 1, 1.0, 2), (9.0, 3, .35, 4), (14.0, 2, .8, 6), (11.0, 5, 0.0, 7)):
            line = eng.Line(x, N, kappa, m)
            left = right = int(2 * x) + 30 + m
            u = eng.chain(x, left, right, {m: kappa}, .05)
            for n in range(-20, 21):
                self.assertAlmostEqual(u[n + left], line.amplitude(n), delta=1e-12)

    def test_open_line_at_the_times_of_the_table(self):
        """a direct integration, with the arms so long that their ends do not matter"""
        at, u, left = 0.0, None, 230
        for x in (6, 12, 24, 48, 96):
            u, at = eng.chain(x - at, left, left + 5, step=.05, start=u), x
            row = DATA["line"][str(x)]
            stored, upper = math.fsum(a * a for a in u[left + 6:]), u[left + 5] ** 2
            other = math.fsum(a * a for a in u[:left])
            for name, value in (("A3p", u[left] ** 2), ("B3p", upper), ("B2s", stored),
                                ("E_A", 32 / 27 * u[left] ** 2 + other), ("E_B", 32 / 27 * upper + stored)):
                self.assertAlmostEqual(row[name], value, delta=1e-10)

    def test_every_plotted_point(self):
        """the six curves again by direct integration, one long run for each mirror"""
        xs, left, D = DATA["curves"]["x"], 100, 5
        for rho, wanted in DATA["curves"]["stored"].items():
            kappa, u, at = eng.mirror_strength(float(rho)), None, 0.0
            for i, x in enumerate(xs):
                if x > at or u is None:
                    u, at = eng.chain(x - at, left, left + D, {D + 2: kappa}, .05, start=u), x
                stored = math.fsum(a * a for a in u[left + D + 1:])
                self.assertAlmostEqual(stored, wanted[i], delta=1e-10)
                if float(rho) == 0:
                    other, light = math.fsum(a * a for a in u[:left]), math.fsum(a * a for a in u[left + 1:left + D])
                    energy = {"A": 32 / 27 * u[left] ** 2 + other, "B": 32 / 27 * u[left + D] ** 2 + stored,
                              "field": 32 / 27 * light + 5 / 27 * (other + stored)}
                    for name, value in energy.items():
                        self.assertAlmostEqual(DATA["curves"]["energy"][name][i], value, delta=1e-10)

    def test_share_ignores_distance_and_mirror_position(self):
        kappa = .6
        for N in (1, 4, 11):
            for extra in (0, 1, 6):
                late = eng.Line(3000, N, kappa, N + 1 + extra).readings()["B2s"]
                self.assertAlmostEqual(late, eng.escape_share(kappa), delta=2e-6)

    def test_first_atom_exit_shut(self):
        for x, N in ((4.0, 4), (12.5, 2)):
            J = eng.bessel(2 * x, 60)
            u = eng.chain(x, 0, 70)
            for n in range(30):
                self.assertAlmostEqual(u[n], J[n] + J[n + 2], delta=1e-12)
        J = eng.bessel(400.0, 12)
        near = math.fsum((J[n] + J[n + 2]) ** 2 for n in range(6))
        self.assertLess(near, 1e-4)             # all but one part in ten thousand is with the second atom

    def test_amplitude_beyond_the_mirror_ignores_its_position(self):
        x, kappa = 17.0, .45
        near, far = eng.Line(x, 3, kappa, 4), eng.Line(x, 3, kappa, 12)
        for n in range(13, 30):
            self.assertAlmostEqual(near.amplitude(n), far.amplitude(n), delta=1e-14)

    def test_mirror_beside_atom_a(self):
        for link in (-1, -4):
            u = eng.chain(40.0, 100, 100, {link: .5}, .05)
            self.assertAlmostEqual(sum(v * v for v in u[:101 + link]), .2, delta=1e-3)

    def test_quarter_after_the_stated_delay(self):
        for N in range(1, 13):
            for i in range(60):
                x = 2 * (N + 2) * (1 + i / 20)
                self.assertGreaterEqual(eng.Line(x, N).readings()["B2s"], .25)

    def test_first_motion(self):
        """signs of the transfer for 0 < x <= 1/2, from the amplitudes at one time"""
        for N in (1, 2, 6):
            for x in (.05, .25, .5):
                u = [eng.Line(x, N).amplitude(n) for n in range(N + 3)]
                flow = [2 * a * b for a, b in zip(u, u[1:])]
                self.assertTrue(all(f > 0 for f in flow))
                self.assertGreater(flow[N], flow[N + 1])


    def test_bessel_against_its_integral(self):
        """J_n(z) is the mean of cos(n a - z sin a), summed on a uniform grid"""
        for z in (.3, 7.5, 80.0):
            values = eng.bessel(z, 40)
            for n in (0, 1, 5, 17, 40):
                mean = math.fsum(math.cos(n * a - z * math.sin(a))
                                 for a in (2 * math.pi * i / 400 for i in range(400))) / 400
                self.assertAlmostEqual(values[n], mean, delta=1e-14)

    def test_two_mirrors_depend_on_their_places(self):
        """with a defect in each arm the late share is no longer free of the positions"""
        shares = []
        for left, right in ((-1, 3), (-3, 3), (-1, 5)):
            u = eng.chain(70.0, 150, 153, {left: .5, right: .5}, .05)
            shares.append(math.fsum(a * a for a in u[154:]))
        self.assertGreater(max(shares) - min(shares), .02)

    def test_shorter_steps_and_longer_sums(self):
        coarse, fine = eng.chain(20.0, 80, 80, {4: .6}, .05), eng.chain(20.0, 80, 80, {4: .6}, .0125)
        self.assertLess(max(abs(a - b) for a, b in zip(coarse, fine)), 1e-11)
        line, total = eng.Line(20.0, 2, .6, 4), 0.0
        for n in range(-line.reach - 25, line.m + line.reach + 26):
            total += line.chance(n)
        self.assertAlmostEqual(total, 1, delta=1e-13)
        self.assertAlmostEqual(math.fsum(line.readings().values()), 1, delta=1e-13)

    def test_two_level_atoms_lose_everything(self):
        """each atom is one more cell, and B is excited with the chance J_D(2x)^2"""
        J = eng.bessel(2 * 5000.0, 5)
        self.assertLess(J[5] ** 2, 1e-3)

    def test_window_when_the_middle_level_decays(self):
        for N, rate in ((1, .002), (4, .004)):
            for x in (2 * (N + 2), 25.0, .125 / rate):
                reach = int(2 * x) + 40
                u = eng.chain(x, reach, N + 1 + reach, step=.05, loss=rate, second=N + 1)
                stays = math.fsum(v * v for v in u[reach + N + 2:])
                self.assertGreaterEqual(stays, .25 - rate * x)
                self.assertLess(stays, eng.Line(x, N).readings()["B2s"])


class FarCuts(unittest.TestCase):
    """r_11(y) = 1 + (y/Delta)^2, r_00 = 1, no wrong transitions, N = 1, x = 1/10

    The arithmetic is rational. Two truncations remain, the order of the exponential series
    and the length of the arms. Every row of the generator has absolute sum at most 2.1, so
    neither can change an amplitude near the cut by more than (2.1 x)^k/k! with k = 40.
    That is below 1e-74, and the smallest flow used here is above 1e-64.
    """

    def flows(self, coupling, cuts):
        D, M, x, extra = 2, 42, Fraction(1, 10), coupling ** 2
        self.assertLessEqual(2 + 6 * extra, Fraction(21, 10))
        self.error = 4 * Fraction(21, 100) ** 40 / math.factorial(40)
        self.assertLess(self.error, Fraction(1, 10 ** 74))
        links = [(k, k + 1, Fraction(1)) for k in range(-M, D + M) if k not in (-1, D)]
        links += [(D, D + 1, 1 + extra), (D, D + 3, -extra), (-1, 0, 1 + extra), (-3, 0, -extra)]

        def rate(u):
            out = dict.fromkeys(u, Fraction(0))
            for a, b, s in links:
                out[b] += s * u[a]
                out[a] -= s * u[b]
            return out
        u = {k: Fraction(int(k == 0)) for k in range(-M, D + M + 1)}
        term = dict(u)
        for order in range(1, 45):
            term = {k: v * x / order for k, v in rate(term).items()}
            u = {k: u[k] + term[k] for k in u}
        move, self.u = rate(u), u
        return [2 * sum(u[k] * move[k] for k in u if k > n) for n in cuts]

    def test_the_cut_that_turns_around(self):
        """Delta/J = 10 K for four values of K, with the amplitudes inside the bounds of the proof"""
        for steps in (5, 9, 11, 16):
            flows = self.flows(Fraction(1, 10 * steps), range(steps + 1))
            for n in (steps, steps + 1):
                scaled = self.u[n] * 10 ** n * math.factorial(n)
                error = scaled - 1 + Fraction(n * (n - 1), steps ** 2)
                bound = (Fraction(1, 100 * (n - 1)) * (1 + Fraction(n * (n - 1), steps ** 2))
                         + Fraction(1, 5) * (Fraction(1, (n + 1) * (n + 2)) + Fraction(1, steps ** 2)))
                self.assertLess(abs(error), bound)
            self.assertGreater(min(map(abs, flows)), Fraction(1, 10 ** 64))
            self.assertTrue(all(f > 10 ** 6 * self.error for f in flows[:-1]))
            self.assertLess(flows[-1], -10 ** 6 * self.error)

    def test_each_fixed_cut_is_served_by_weaker_coupling(self):
        self.assertLess(self.flows(Fraction(1, 50), [5])[0], 0)
        for inverse in (90, 200, 1000):
            self.assertGreater(self.flows(Fraction(1, inverse), [5])[0], 0)


class BothTransitions(unittest.TestCase):
    ratios = ((1.0, .926734228683), (1.07898133315, 1.0))

    def host(self, **change):
        setup = dict(N=2, arm=45, g=1 / 25, ratios=self.ratios)
        setup.update(change)
        return eng.FullHost(**setup)

    def test_energy_and_total_probability(self):
        for change in ({}, {"slope": .03}, {"kappa": .5, "m": 4}, {"g": 1 / 3}):
            host = self.host(**change)
            v = host.start()
            for _ in range(3):
                v = host.advance(v, 3.7)
                r = host.readings(v)
                self.assertAlmostEqual(r["norm"], 1, delta=1e-11)
                self.assertAlmostEqual(r["total"], 32 / 27, delta=1e-11)

    def test_symmetric_generator(self):
        host = self.host(slope=.04, kappa=.7, m=3)
        size = host.size
        a = [complex(math.sin(3 * i + 1), math.cos(5 * i)) for i in range(size)]
        b = [complex(math.cos(2 * i), math.sin(7 * i + 2)) for i in range(size)]
        left = sum(x.conjugate() * y for x, y in zip(a, host.apply(b)))
        right = sum(x.conjugate() * y for x, y in zip(host.apply(a), b))
        self.assertAlmostEqual(abs(left - right), 0, delta=1e-9)

    def test_matched_host_is_the_line(self):
        host = self.host(ratios=((1.0, 0.0), (0.0, 1.0)))
        v = host.advance(host.start(), 9.0)
        self.assertLess(host.distance(v, eng.Line(9.0, 2)), 1e-11)
        self.assertAlmostEqual(host.readings(v)["E_int"], 0, delta=1e-12)

    def test_arm_length_does_not_matter_in_the_window(self):
        short, long = self.host(arm=45), self.host(arm=60)
        a = short.readings(short.advance(short.start(), 12.0))
        b = long.readings(long.advance(long.start(), 12.0))
        for key in ("A3p", "A2s", "B3p", "B2s", "E_int"):
            self.assertAlmostEqual(a[key], b[key], delta=1e-11)

    def test_wrong_transitions_fade_with_the_coupling(self):
        far = []
        for inverse in (25, 50, 100):
            host = self.host(g=1 / inverse)
            v = host.advance(host.start(), 8.0)
            far.append(host.distance(v, eng.Line(8.0, 2)))
        self.assertGreater(far[0], 1.5 * far[1])
        self.assertGreater(far[1], 1.5 * far[2])

    def test_contacts_that_depend_on_the_frequency(self):
        """r_cd(y) = r_cd + y/(2 Delta): the distance to the line still falls with the coupling"""
        far = []
        for inverse in (50, 100, 200):
            host = self.host(arm=30, g=1 / inverse, slope=.5 / inverse)
            v = host.advance(host.start(), 8.0)
            self.assertAlmostEqual(host.readings(v)["total"], 32 / 27, delta=1e-11)
            far.append(host.distance(v, eng.Line(8.0, 2)))
        self.assertGreater(far[0], 1.6 * far[1])
        self.assertGreater(far[1], 1.6 * far[2])

    def test_mirror_in_either_arm(self):
        """without wrong transitions the full space gives the matched line, wherever the mirror stands"""
        for m in (-1, -4, 3, 6):
            host = self.host(ratios=((1.0, 0.0), (0.0, 1.0)), kappa=.4, m=m)
            r = host.readings(host.advance(host.start(), 9.0))
            u = eng.chain(9.0, 45, 48, {m: .4}, .03)
            self.assertAlmostEqual(r["A3p"], u[45] ** 2, delta=1e-10)
            self.assertAlmostEqual(r["B3p"], u[48] ** 2, delta=1e-10)
            self.assertAlmostEqual(r["A2s"], math.fsum(a * a for a in u[:45]), delta=1e-10)
            self.assertAlmostEqual(r["B2s"], math.fsum(a * a for a in u[49:]), delta=1e-10)
        # a sealed first atom sends nothing to its own arm, also with wrong transitions active
        host = self.host(kappa=0.0, m=-1)
        v = host.advance(host.start(), 9.0)
        self.assertEqual(sum(abs(a) for s, a in zip(host.states, v) if s[0] in (0, 1) and s[2] < 0), 0)
        self.assertAlmostEqual(host.readings(v)["total"], 32 / 27, delta=1e-11)

    def test_a_small_part_can_stay_bound(self):
        """the state built from the reduced equation is an eigenstate of the full space, N = 1"""
        r01, r10, arm = self.ratios[0][1], self.ratios[1][0], 3500
        root = eng.bound_part(20, r01, r10)
        w, upper = 2 + root["above"], (1.0, root["ratio"])
        host = eng.FullHost(1, arm, 1 / 20, self.ratios)
        v = [0j] * host.size
        fall = {}
        for state, i in host.index.items():
            if state[0] in ("A", "B"):
                place, value = (0 if state[0] == "A" else 2), upper[state[1]]
            else:
                dA, dB, place = state
                y = w - host.central[i]
                if place == 1:
                    value = (self.ratios[0][dA] * upper[dB] + self.ratios[0][dB] * upper[dA]) / y
                else:
                    near, other, far = (dA, dB, -place) if place < 0 else (dB, dA, place - 2)
                    value = self.ratios[1][near] * upper[other] * fall.setdefault(y, eng.outside(y)) ** far
            v[i] = value * 1j ** (place % 4)
        size = sum(abs(a) ** 2 for a in v)
        gap = math.sqrt(sum(abs(a - w * b) ** 2 for a, b in zip(host.apply(v), v)) / size)
        self.assertLess(gap, 1e-8)
        self.assertAlmostEqual(1 / size, root["weight"], delta=1e-9)
        in_upper = sum(abs(v[host.index["B", d]]) ** 2 for d in (0, 1)) / size
        start = abs(v[host.index["A", 0]]) ** 2 / size
        self.assertAlmostEqual(start * in_upper / root["average"], 1, delta=1e-7)

    def test_strong_coupling_is_outside_the_result(self):
        host = self.host(g=1.0)
        v = host.advance(host.start(), 8.0)
        self.assertGreater(host.distance(v, eng.Line(8.0, 2)), .5)


class SharpDelay(unittest.TestCase):
    def grid(self):
        for i in range(40):
            f = lambda k: (math.sin(12.9898 * (i + 1) + 78.233 * k) * 43758.5453) % 1
            P = .05 + .3 * f(1)
            R = (1 - 2 * P) * (.1 + .9 * f(2))
            yield dict(theta=.3 + 2.4 * f(3), P=P, R=R, delay=1 + int(6 * f(4)), phase=6.28 * f(5),
                       beta=(f(6), .95 * f(7)), loop=(1 + int(5 * f(8)), 1 + int(5 * f(9))),
                       turn=(6.28 * f(10), 6.28 * f(11)))

    def test_open_exit_floor_and_first_arrival(self):
        for setup in self.grid():
            run = eng.Circuit(**setup)
            for _ in range(setup["delay"] + 1):
                self.assertEqual(run.upper(1) + run.stored(1), 0)
                run.step()
            s, c = math.sin(setup["theta"]), math.cos(setup["theta"])
            P, R = setup["P"], setup["R"]
            self.assertAlmostEqual(run.upper(1), s ** 4 * P * P, delta=1e-13)
            self.assertAlmostEqual(run.stored(1), R * ((1 - c) * P * s) ** 2, delta=1e-13)
            for _ in range(1200):
                run.step()
            self.assertAlmostEqual(run.weight(), 1, delta=1e-10)
            floor = eng.circuit_floor(setup["theta"], P, R, setup["beta"], setup["loop"])
            self.assertGreaterEqual(run.out_red[1], floor)        # already escaped, so it stays

    def test_floor_near_the_edge_of_its_range(self):
        """almost no contact and a full return at A: 1 - cos(theta) must keep its digits"""
        for theta in (1e-9, 1e-5):
            exact = (theta ** 2 / 2) ** 2 / 64 / (17 / 16) ** 2 / 4
            floor = eng.circuit_floor(theta, .25, .25, (1.0, 0.0), (1, 1))
            self.assertAlmostEqual(floor / exact, 1, delta=1e-8)
        self.assertAlmostEqual(eng.circuit_floor(1.0, .25, .25), 4 / 289, delta=1e-15)

    def test_sealed_exit_drains_at_resonance_and_away_from_it(self):
        for loop, turn in ((1, 3.141592653589793), (2, 0.0), (3, 0.0), (2, .9)):
            run = eng.Circuit(1.1, .22, .3, 4, .5, (.3, 1.0), (2, loop), (0.0, turn))
            for _ in range(2500):
                run.step()
            self.assertLess(run.stored(1) + run.upper(1), 1e-6)

    def test_no_outlet_at_all(self):
        """a standing state survives with both exits sealed, and the upper level stays occupied"""
        run = eng.Circuit(math.pi / 2, .25, .5, 1, 0.0, (1.0, 1.0), (1, 1), (math.pi, math.pi))
        for _ in range(400):
            run.step()
        self.assertAlmostEqual(run.upper(1), 1 / 25, delta=1e-12)
        self.assertAlmostEqual(run.stored(1), 1 / 50, delta=1e-12)
        # one leak at A is enough to empty B
        leak = eng.Circuit(math.pi / 2, .25, .5, 1, 0.0, (.5, 1.0), (1, 1), (math.pi, math.pi))
        for _ in range(3000):
            leak.step()
        self.assertLess(leak.upper(1) + leak.stored(1), 1e-9)

    def test_silent_preparation(self):
        run = eng.Circuit(1.0, .25, .25, 3, .7, (.5, .5), (2, 2), excited=False)
        for _ in range(50):
            run.step()
        self.assertEqual(run.weight(), 0)


class HydrogenStates(unittest.TestCase):
    def test_radial_equations(self):
        for alpha in (.01, 1 / 137.035999, .001):
            atom = eng.Hydrogen(alpha)
            for name in ("1s", "2s", "3p"):
                for r in (.02, .3, 1.7, 6.0, 20.0):
                    self.assertLess(atom.residual(name, r), 1e-11)

    def test_norms_and_angles_by_quadrature(self):
        """the two pieces that both routes to the currents share"""
        atom = eng.Hydrogen(1 / 137.035999)
        for name in ("1s", "2s", "3p"):
            g, lam, G, F = atom.states[name]
            h, total = 12 / 6000, 0.0
            for i in range(1, 6001):                        # r = y^2
                r = (i * h) ** 2
                size = ((G[0] + G[1] * r) ** 2 + (F[0] + F[1] * r) ** 2) * r ** (2 * g) * math.exp(-2 * lam * r)
                total += (4 if i % 2 else 2 if i < 6000 else 1) * size * 2 * i * h
            self.assertAlmostEqual(total * h / 3 / atom.norm(name), 1, delta=1e-10)
        for y in (.004, .3, 2.0):
            # |Y_11|^2 cos(y cos t) over the sphere, by the midpoint rule in t
            count = 4000
            total = math.fsum(math.sin(t) ** 3 * math.cos(y * math.cos(t))
                              for t in (math.pi * (i + .5) / count for i in range(count)))
            self.assertAlmostEqual(.75 * total * math.pi / count, eng.window(y), delta=1e-9)

    def test_two_routes_to_each_current(self):
        atom = eng.Hydrogen(1 / 137.035999)
        for name in ("1s", "2s"):
            for k in (atom.blue, atom.red, .01):
                ratio = atom.current(name, k) / atom.current_by_quadrature(name, k)
                self.assertAlmostEqual(ratio, 1, delta=1e-10)
                self.assertGreater(atom.current(name, k), 0)

    def test_weak_binding_limit(self):
        atom = eng.Hydrogen(1e-4)
        self.assertAlmostEqual((atom.current("1s", atom.blue) / 1e-4) ** 2, float(eng.DIPOLE_1S), delta=1e-8)
        self.assertAlmostEqual((atom.current("2s", atom.red) / 1e-4) ** 2, float(eng.DIPOLE_2S), delta=1e-8)


class BadInput(unittest.TestCase):
    def test_rejected(self):
        bad = [lambda: eng.Line(-1, 2), lambda: eng.Line(1, 0), lambda: eng.Line(1, 2, 1.2),
               lambda: eng.Line(1, 4, .5, 3), lambda: eng.mirror_strength(1.5),
               lambda: eng.Circuit(1, .5, .4, 2), lambda: eng.Circuit(1, .25, .25, 0),
               lambda: eng.Hydrogen(.02), lambda: eng.FullHost(0, 10, .1),
               lambda: eng.FullHost(2, 10, .1, m=1), lambda: eng.FullHost(2, 10, .1, m=-12),
               lambda: eng.FullHost(2, 10, .1, kappa=1.2), lambda: eng.Circuit(1, .25, .25, 1, beta=(0, 1.1)),
               lambda: eng.Circuit(1, .25, .25, 1, loop=(0, 1)), lambda: eng.circuit_floor(0, .25, .25),
               lambda: eng.FullHost(2, 10, .1).start(excited=False)]
        for call in bad:
            with self.assertRaises(ValueError):
                call()


if __name__ == "__main__":
    unittest.main()
