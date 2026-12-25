"""Perturbations exercise the manuscript comparisons without reading any manifest."""
import os
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Use Python without -O or PYTHONOPTIMIZE.")

import csv
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import encounters
import tables
from encounters import (B0, C0, I, Law, Q, Z, at_peak, bound, gram, read_rows,
                        results, rounded, run, run_rows, variation)
from tables import verify_tables, write_tables
from check_paper import compare, Mismatch


class Calculations(unittest.TestCase):
    def test_actual_preparations_and_contact(self):
        # Observe the rows passed into the calculation, independently of the
        # text emitted by the writer. The common divisor after a miss is sqrt(2).
        zero, one, phase = Z(0), Z(1), Z(0, 1)
        B, C = (one, zero), (zero, one)
        with patch.object(encounters, "run_rows", wraps=run_rows) as observe:
            data = results()
        self.assertEqual(observe.call_args_list, [
            call((one, phase), B, C),
            call((one, Z(1, -2)), B, C),
        ])
        updated = ((one, phase), (phase, one))
        self.assertEqual(encounters.mix(B, C), updated)
        self.assertEqual(encounters.mix(C, B), updated[::-1])
        self.assertEqual(data["one_orientation"], (data["h"].q/2)**2)
        k = data["k"]
        self.assertEqual(data["alt"], Law(k.a, k.b, k.q, k.c))

    def test_reject_changed_generator_descriptions(self):
        # Mutate the writer itself. Leave the altered constants in place
        # during verification so a reader sharing them would miss the error.
        data = results()
        variants = [
            {"ASSUMPTIONS": tables.ASSUMPTIONS.replace("+i", "-i")},
            {"ASSUMPTIONS": tables.ASSUMPTIONS.replace("equiprobable", "unequal")},
        ]
        for key, wrong in (("equal", "A=(1,-i)"), ("unequal", "A=(1,1+2i)"),
                           ("both", "B=(0,1), C=(1,0)"),
                           ("unrestricted_cycle", "Use the unequal rates with v=-c.")):
            variants.append({"PREPARATIONS": {**tables.PREPARATIONS, key: wrong}})
        for changes in variants:
            with self.subTest(changes=changes), tempfile.TemporaryDirectory() as name:
                path = Path(name)
                with patch.multiple(tables, **changes):
                    write_tables(path, data)
                    with self.assertRaisesRegex(ValueError, "results.json has incorrect law"):
                        verify_tables(path)

    def test_prefix_and_exact_count(self):
        h = results()["h"]
        self.assertEqual(h.prefix(2), Q(1, 9))
        self.assertEqual(h.marked(2), (Q(1, 27), Q(1, 27)))
        self.assertEqual(sum(h.marked(2)), Q(2, 27))
        self.assertEqual(h.prefix(2) - h.prefix(3), sum(h.marked(2)))
        self.assertEqual(h.conditional_B(2), Q(1, 2))
        self.assertEqual((h.F-h.S)/h.prefix(2), Q(3, 5))
        self.assertEqual(results()["one_orientation"], Q(1, 36))

    def test_four_return_positions(self):
        # Vary A's second coordinate. Read the post-contact rows directly.
        for z, same, changed in [(Z(1, -2), [1, 4], [1]), (I, [2, 4], [2]),
                                 (Z(1, 2), [3, 4], [3]), (Z(2, 1), [4], []),
                                 (Z(1), [1, 2, 3, 4], []), (Z(2), [4], [])]:
            with self.subTest(z=z):
                _, states = run(z)
                h = states[0]
                rates = lambda t: (t.a, t.b, t.q)
                returns = [n for n in range(1, 5) if rates(states[n]) == rates(h)]
                self.assertEqual(returns, same)
                self.assertEqual([n for n in returns if states[n].F != h.F], changed)
                for n in changed:
                    self.assertGreater(h.prefix(n), 0)
                    self.assertEqual(states[n].v, -h.v)

    def test_phase_variation(self):
        # All rows scaled by 5 so lambda in {1, ±i, (±3±4i)/5} is exact.
        A, C = (Z(5), Z(5)), (Z(0), Z(5))
        T = gram(A, (Z(5), Z(0)), C, 1)
        forecasts = set()
        for phase in [Z(5), Z(0, 5), Z(0, -5), Z(3, 4), Z(3, -4), Z(-3, 4)]:
            B = (phase, Z(0))
            self.assertEqual(gram(A, B, C, 1), T)
            _, states = run_rows(A, B, C)
            h = states[0]
            self.assertEqual((h.a, h.b, h.q), (Q(1, 3),)*3)
            self.assertEqual(h.v, Q(-phase.im, 15))
            self.assertEqual(h.F, Q(1, 2)-Q(phase.im, 50))
            self.assertTrue(h.compatible(h.S))
            forecasts.add(h.F)
        self.assertEqual(forecasts, {Q(2, 5), Q(3, 5), Q(1, 2), Q(21, 50), Q(29, 50)})

    def test_zero_products_and_impossible_misses(self):
        for A in (B0, C0):
            _, states = run_rows(A, B0, C0)
            h = states[0]
            self.assertEqual((h.q, h.a*h.b, h.v, h.radius_squared), (Q(1, 2), 0, 0, 0))
            self.assertTrue(h.compatible(h.S))
            for sign in (-1, 1):
                self.assertFalse(h.compatible(h.S + Q(sign, 10**20)))
        # B and C are collinear. The algebraic rotation is possible on paper
        # but every nonempty miss prefix has probability zero.
        _, states = run_rows(C0, B0, (I, Z(0)))
        h = states[0]
        self.assertEqual((h.q, h.v, h.F, h.S), (0, Q(-1, 2), h.a, h.a))
        self.assertEqual(h.conditional_B(0), h.a)
        for n in range(1, 5):
            self.assertEqual((h.prefix(n), h.marked(n)), (0, (0, 0)))
            with self.assertRaises(ValueError):
                h.conditional_B(n)

    def test_exact_interface(self):
        x = Law(1, 0, 0, 0)
        for p in (x.a, x.b, x.q, x.v, x.c, x.u, x.F, x.S, x.radius_squared,
                  x.conditional_B(0), bound(1)):
            self.assertIs(type(p), Q)
        h = Law(0, Q(1, 3), Q(2, 3), 0)
        self.assertTrue(h.compatible(Q(1, 9)))
        self.assertFalse(h.compatible(Q.from_float(1/9)))
        for bad in (1/9, 0.0, float("nan"), float("inf"), True, "0"):
            for operation in (h.compatible, h.prefix, h.conditional_B, h.exit, bound, Z,
                              lambda p: rounded(p, 3), lambda p: Law(p, 1, 0, 0)):
                with self.subTest(value=bad, operation=operation), self.assertRaises(TypeError):
                    operation(bad)
        for operation in (h.prefix, h.exit, h.conditional_B, h.marked):
            with self.assertRaises(ValueError):
                operation(-1)

    def test_endpoints(self):
        self.assertEqual(bound(Q(1, 3)), Q(1, 5))
        self.assertEqual(at_peak(lambda r: r/2, 6), "0.207107")
        self.assertEqual(at_peak(lambda r: 50-25*r, 2), "39.64")
        self.assertEqual(at_peak(lambda r: 50+25*r, 2), "60.36")
        self.assertEqual(at_peak(lambda r: 50*r, 2), "20.71")
        self.assertEqual((bound(0), bound(1)), (0, 0))
        h = Law(Q(1, 3), Q(2, 3), 0, 0)
        self.assertEqual(h.F, h.a)
        self.assertTrue(h.compatible(h.a))
        self.assertFalse(h.compatible(h.a + Q(1, 10000)))
        with self.assertRaises(ValueError):
            h.conditional_B(1)

    def test_domains(self):
        zero = (Z(0), Z(0))
        with self.assertRaises(ValueError):
            read_rows(zero, zero, zero, 1, 0)
        for values in [(0, 0, 1, 0), (0, 0, 0, 0), (1, -1, 1, 0),
                       (Q(1, 3), Q(1, 3), Q(1, 3), Q(1, 2))]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                Law(*values)
        for q in (Q(-1, 2), Q(3, 2)):
            with self.assertRaises(ValueError):
                bound(q)
        for value in (float("inf"), float("nan"), 0.5):
            with self.assertRaises(TypeError):
                bound(value)

    def test_sharp_constraint(self):
        r = results()
        h, j, k, alt = r["h"], r["j"], r["k"], r["alt"]
        self.assertEqual((h.S, j.S), (Q(1, 3), Q(5, 9)))
        self.assertTrue(h.compatible(h.S) and h.compatible(j.S))
        self.assertFalse(h.compatible(h.S - Q(1, 10**15)))
        self.assertFalse(h.compatible(j.S + Q(1, 10**15)))
        self.assertEqual((k.S, alt.S), (Q(40, 49), Q(41, 49)))
        self.assertTrue(k.compatible(k.S))
        self.assertFalse(k.compatible(alt.S))
        for sign in (-1, 1):
            # Bracket sqrt(5) with independent rational witnesses.
            inside, outside = Q(2236067977, 10**9), Q(2236067978, 10**9)
            self.assertLess(inside**2, 5)
            self.assertGreater(outside**2, 5)
            self.assertTrue(k.compatible((38+sign*inside)/49))
            self.assertFalse(k.compatible((38+sign*outside)/49))
        with self.assertRaises(ValueError):
            variation(h, k)

    def test_output(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name)
            write_tables(path, results())
            verify_tables(path)
            def read(filename):
                with (path / filename).open(encoding="utf-8", newline="") as file:
                    rows = list(csv.DictReader(file))
                self.assertTrue(all(x["status"] == "[Calculated]" for x in rows))
                return rows
            self.assertEqual(len(read("snapshots.csv")), 5)
            self.assertEqual(len(read("orbit.csv")), 4)
            masses = read("waits.csv")
            self.assertEqual([int(x["units"]) for x in masses], [54, 18, 6, 2])
            self.assertEqual(sum(int(x["B_units_initial"]) for x in masses), 32)
            self.assertEqual(sum(int(x["B_units_after_two"]) for x in masses), 48)
            curve = read("bound.csv")
            self.assertEqual(len(curve), 602)
            self.assertEqual(max(curve, key=lambda x: x["L_decimal"])["q"], "sqrt(2)-1")
            self.assertEqual(curve[200]["L"], "1/5")
            output = json.loads((path / "results.json").read_text(encoding="utf-8"))
            self.assertEqual(output["[Calculated]"]["values"]["tail_B"], "1/15")

    def test_reject_bad_data(self):
        # Change one field in a fresh fixture. The reader must detect every
        # change even though the manuscript and calculation sources agree.
        mutations = [
            ("snapshots.csv", "J=B,2/5,3/5", "J=B,3/5,2/5"),
            ("orbit.csv", "3,-v,u,u=-v", "3,-v,u,u=v"),
            ("waits.csv", "9/40,18,0,18", "9/40,18,1,18"),
            ("bound.csv", "0.333333333333", "0.333333333334"),
            ("bound.csv", "0.207106781187", "0.207106781186"),
            ("bound.csv", ",1/2,1/5,", ",1/2,1/6,"),
            ("bound.csv", ",1,0,1.000000000000", ",1,1,1.000000000000"),
            ("results.json", '"N_eq_2": "2/27"', '"N_eq_2": "1/9"'),
            ("results.json", '"excess": "', '"excess": "1'),
        ]
        with tempfile.TemporaryDirectory() as name:
            path = Path(name)
            write_tables(path, results())
            for filename, before, after in mutations:
                with self.subTest(filename=filename, value=before):
                    file = path / filename
                    text = file.read_text(encoding="utf-8")
                    self.assertIn(before, text)
                    file.write_text(text.replace(before, after, 1), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, filename):
                        verify_tables(path)
                    file.write_text(text, encoding="utf-8")

    def test_optimized_interpreter(self):
        for args, env in ((["-O"], {}), ([], {"PYTHONOPTIMIZE": "1"})):
            proc = subprocess.run([sys.executable, "-B", "-S", *args,
                                   str(ROOT / "check_paper.py")],
                                  cwd=ROOT, env={**os.environ, **env},
                                  text=True, capture_output=True)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("PYTHONOPTIMIZE", proc.stderr)


class Manuscript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (ROOT / "main.tex").read_text(encoding="utf-8")
        cls.data = results()

    def test_unchanged(self):
        compare(self.text, self.data)

    def reject(self, source, replacement, reason):
        self.assertIn(source, self.text)
        mutated = self.text.replace(source, replacement, 1)
        self.assertNotEqual(self.text, mutated)
        with self.assertRaisesRegex(Mismatch, reason):
            compare(mutated, self.data)

    def test_flip_signs(self):
        self.reject(r"(v,-u).", r"(v,u).", "equation turn")
        self.reject(r"\frac{u+qv}", r"\frac{u-qv}", "equation forecast")
        self.reject(r"q^n(c-w_n)", r"q^n(c+w_n)", "equation marked")
        self.reject(r"\frac{q\Delta}{1-q^2}", r"\frac{q\Delta}{1+q^2}", "equation tv")

    def test_reverse_inequalities(self):
        self.reject(r"(S-a-qc)^2\le", r"(S-a-qc)^2\ge", "equation test")
        self.reject(r"|F'-F|\le", r"|F'-F|\ge", "equation bound")
        self.reject("9/49>5/49", "9/49<5/49", "inline section 8")
        self.reject("D=\\det T>0", "D=\\det T<0", "inline section 2")

    def test_swap_rows(self):
        rows = self.text.splitlines(keepends=True)
        i = next(j for j, line in enumerate(rows) if line.startswith("A's first partner is B &"))
        self.reject(rows[i] + rows[i+1], rows[i+1] + rows[i], "table 1")
        self.reject("$(-u,-v)$", "$(-u,v)$", "table 2")
        self.reject("$1$ & $0$ & $1$", "$1$ & $1$ & $0$", "table 3")

    def test_prose(self):
        self.reject(r"40\% to 60\%", r"41\% to 60\%", "prose numbers")
        self.reject("nine times", "eight times", "prose nine")
        self.reject("20.71", "20.710", "inline section 6")
        self.reject("39.64", "39.65", "inline section 6")
        self.reject("41/50", "41/51", "inline section 5")
        self.reject("(54,18,6,2)", "(54,6,18,2)", "display")
        self.reject("27+18+3+0=48", "27+18+3+0=49", "inline section 7")

    def test_unchanged_numbers_wrong_events(self):
        self.reject("the runs that begin with two BC contacts",
                    "the runs in which A misses exactly two contacts before participating",
                    "table 1 conditioning")
        self.reject("at least two initial misses", "exactly two initial misses", "prose prefix")
        self.reject("A next meets B rises", "A next meets C rises", "prose direction")
        self.reject("at matching rates", "at all rates", "prose maximizers")
        self.reject("one specified pair", "any pair", "prose prefix")
        self.reject("number of further meetings", "elapsed time", "prose remaining count")
        self.reject("leaves the classical explanation available",
                    "excludes the classical explanation", "prose interpretation")

    def test_curve(self):
        self.reject(r"\x*(1-\x)", r"\x*(1+\x)", "figure")
        self.reject(".414214,.207107", ".414214,.207108", "figure")


if __name__ == "__main__":
    unittest.main()
