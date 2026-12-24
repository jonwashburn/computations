"""Deliberate damage to the paper and to the physics. Every change must be caught."""

import copy
import json
from pathlib import Path
import sys
import unittest
from unittest import mock

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "model")]
import check_paper as guard
import engine as eng

SOURCE = (ROOT / "main.tex").read_text(encoding="utf-8")
DATA = json.loads((ROOT / "model" / "fixtures.json").read_text(encoding="utf-8"))


class PaperDamage(unittest.TestCase):
    def swap(self, old, new, count=1):
        self.assertGreaterEqual(SOURCE.count(old), 1, old)
        return SOURCE.replace(old, new, count)

    def rejected(self, source):
        with self.assertRaises((ValueError, KeyError)):
            guard.examine(source, DATA)

    def test_the_paper_as_written_passes(self):
        guard.examine(SOURCE, DATA)

    def test_each_printed_number_is_read(self):
        """raise the last digit of every computed entry, one at a time"""
        main = guard.body(guard.uncomment(SOURCE))
        entries, _ = guard.numbers(main, DATA)
        for key, printed in entries:
            mantissa, power = guard.parse(printed)
            if key in guard.CEILINGS:
                damaged = f"$10^{{{power - 25}}}$"
            else:
                step = guard.Decimal(1).scaleb(mantissa.as_tuple().exponent)
                damaged = str(mantissa + step)
                if power:
                    damaged = f"${damaged}\\times10^{{{power}}}$"
            old = f"\\val{{{key}}}{{{printed}}}"
            self.assertEqual(main.count(old), 1)
            with self.subTest(key=key), self.assertRaises(ValueError):
                guard.numbers(main.replace(old, f"\\val{{{key}}}{{{damaged}}}"), DATA)

    def test_swapped_rows(self):
        a = r"\val{line.6.B2s}{0.3649}"
        b = r"\val{line.24.B2s}{0.4658}"
        source = SOURCE.replace(a, "@").replace(b, r"\val{line.24.B2s}{0.3649}")
        self.rejected(source.replace("@", r"\val{line.6.B2s}{0.4658}"))

    def test_entries_moved_with_their_keys(self):
        """correct numbers in the wrong row, the wrong column or under the wrong heading"""
        def swapped(a, b):
            self.assertTrue(SOURCE.count(a) == SOURCE.count(b) == 1, (a, b))
            return SOURCE.replace(a, "@").replace(b, a).replace("@", b)
        self.rejected(swapped(r"\val{line.6.B2s}{0.3649}", r"\val{line.24.B2s}{0.4658}"))
        self.rejected(swapped(r"\val{line.12.E_A}{0.5022}", r"\val{line.12.E_B}{0.4517}"))
        self.rejected(swapped(r"\val{hydrogen.r01}{0.92673}", r"\val{hydrogen.r10}{1.07898}"))
        self.rejected(self.swap(r"& $E_A/\Delta$ & $E_B/\Delta$", r"& $E_B/\Delta$ & $E_A/\Delta$"))

    def test_numbers_in_the_readme(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"the smallest value after the stated delay is {min(r['floor'] for r in DATA['full'].values()):.2f}", text)
        self.assertIn(f"still gives {DATA['strong_floor']:.2f} when the hopping rate", text)

    def test_altered_statements(self):
        for old, new in (
                (r"\frac{\kappa^2}{1+\kappa^2}=\frac{1-\rho}{2}", r"\frac{\kappa^2}{1+\kappa^2}=\frac{1+\rho}{2}"),
                (r"$\pr B{\sh}\ge1/4$", r"$\pr B{\sh}\le1/4$"),
                (r"$x\ge2(N+2)$", r"$x\ge(N+2)$"),
                (r"(12b+5b^2)", r"(12b-5b^2)"),
                (r"$s^4P^2$", r"$s^2P^2$"),
                (r"(1+\tau_B)^2}\;>0", r"(1-\tau_B)^2}\;>0"),
                (r"\frac{2^{18}}{5^{9}}", r"\frac{2^{19}}{5^{9}}"),
                (r"\frac{1-\kappa^2}{1+\kappa^2}", r"\frac{1+\kappa^2}{1-\kappa^2}"),
                (r"\tfrac14-\Gamma t", r"\tfrac14-\tfrac12\Gamma t"),
                (r"$S_B\to1/50$", r"$S_B\to1/25$"),
                (r"with $k=0,\dots,79$ and $j=0,\dots,7$", r"with $k=0,\dots,79$ and $j=1,\dots,8$"),
                (r"\frac1{100(n-1)}", r"\frac1{1000(n-1)}"),
                (r"\bigl(r_{10}^2-r_{01}^2\bigr)\frac J\Delta", r"\bigl(r_{01}^2-r_{10}^2\bigr)\frac J\Delta"),
                (r"E_A+E_B+\av{H_F}+\av{H_I}=E", r"E_A+E_B+\av{H_F}-\av{H_I}=E")):
            with self.subTest(old=old):
                self.rejected(self.swap(old, new))

    def test_altered_proof_bound(self):
        self.rejected(self.swap("28.79", "28.81"))

    def test_decimal_without_a_source(self):
        self.rejected(self.swap("What must happen for energy to stay?}", "What must happen?} It is 0.337."))

    def test_moved_point_on_a_curve(self):
        block = guard.plot_blocks(SOURCE)["exit"]
        point = block.split()[40]
        x, y = point.strip("();").split(",")
        self.rejected(self.swap(point, f"({x},{float(y) + .001:.4f})"))

    def test_unused_or_missing_reference(self):
        self.rejected(self.swap(r"\cite{cirac}", ""))
        self.rejected(self.swap(r"\cite{cirac}", r"\cite{nobody}"))

    def test_different_inputs(self):
        self.rejected(self.swap("137.035999", "137.036999"))

    def test_changed_data(self):
        for path in (("line", "12", "B2s"), ("mirror", "0.5", "direct"), ("full", "40", "floor"),
                     ("circuit", "open", "stored"), ("hydrogen", "r01"), ("trapped", "upper"),
                     ("window", "end_ms")):
            data = copy.deepcopy(DATA)
            node = data
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] *= 1.01
            with self.subTest(path=path), self.assertRaises(ValueError):
                guard.examine(SOURCE, data)


class PhysicsDamage(unittest.TestCase):
    def test_wrong_exit_law(self):
        """kappa in place of kappa squared, and the reciprocal law"""
        late = eng.Line(2000, 2, .5, 4).readings()["B2s"]
        self.assertLess(abs(late - eng.escape_share(.5)), 1e-5)
        self.assertGreater(abs(late - .5 / 1.5), .1)
        self.assertGreater(abs(late - 1 / 1.25), .1)

    def test_one_sided_emission_breaks_the_books(self):
        host = eng.FullHost(2, 30, 1 / 20, ((1, .9), (1.1, 1)))

        def one_way(v):
            out = [p * a for p, a in zip(host.central, v)]
            for a, b, s in host.links:
                out[b] += 1j * s * v[a]
                out[a] -= 1j * s * v[b]
            for a, b, s in host.contacts:
                out[b] += s * v[a]
            return out

        with mock.patch.object(host, "apply", one_way):
            v = host.advance(host.start(), 2.0)
        self.assertGreater(abs(host.readings(v)["norm"] - 1), .1)

    def test_link_signs_change_no_probability(self):
        """the phases of the links are a choice of basis on an open chain"""
        u = eng.chain(1.0, 20, 20)
        self.assertAlmostEqual(sum(a * a for a in u), 1, delta=1e-12)
        bonds = {n: -1.0 if n % 2 else 1.0 for n in range(-20, 20)}
        w = eng.chain(1.0, 20, 20, bonds)
        self.assertAlmostEqual(sum(a * a for a in w), 1, delta=1e-12)
        self.assertAlmostEqual(w[25] ** 2, u[25] ** 2, delta=1e-14)

    def test_sealed_and_open_exits_differ(self):
        ends = []
        for beta in (0.0, .9, 1.0):
            run = eng.Circuit(1.0, .25, .25, 6, .7, (0.0, beta), (1, 2))
            for _ in range(3000):
                run.step()
            ends.append(run.stored(1))
        self.assertGreater(ends[0], .03)
        self.assertGreater(ends[1], eng.circuit_floor(1.0, .25, .25, (0.0, .9), (1, 2)))
        self.assertLess(ends[2], 1e-30)

    def test_misread_level(self):
        """swapping the two lower levels at B loses the energy balance"""
        host = eng.FullHost(2, 30, 1 / 20, ((1, .9), (1.1, 1)))
        r = host.readings(host.advance(host.start(), 9.0))
        self.assertGreater(abs(r["E_A"] + r["E_field"] + r["E_int"] - 32 / 27), .1)

    def test_blind_enclosure_is_not_trivial(self):
        blue, red = eng.current_floor()
        self.assertLess(blue, 6)
        self.assertLess(red, 5)
        self.assertGreater(red, 4.7)


if __name__ == "__main__":
    unittest.main()
