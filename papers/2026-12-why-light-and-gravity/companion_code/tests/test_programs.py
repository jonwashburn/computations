"""Adversarial bad-input tests and wrong-physics mutation tests for counts_engine.py and build_fixtures.py.

    python3 tests/test_programs.py

Every deliberate sign flip, power shift, ghost state, or broken law injected into counts_engine.py
MUST cause build_fixtures.py to fail.
"""
from __future__ import annotations

import os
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
import counts_engine as ce  # noqa: E402
from counts_engine import Q  # noqa: E402


class Noticed(Exception):
    pass


class ShortLog(bf.Log):
    """stops at the first failing test"""

    def test(self, what, expected, compute, source=bf.HAND, tol=0.0):
        before = len(self.failed)
        got = super().test(what, expected, compute, source=source, tol=tol)
        if len(self.failed) > before:
            raise Noticed(self.failed[-1])
        return got


def run_section(fn, *args):
    """runs a section of build_fixtures.py and returns failing test names (exceptions count as failures)"""
    with tempfile.TemporaryDirectory() as d:
        log = ShortLog(os.path.join(d, "T.txt"))
        try:
            fn(log, *args)
        except Noticed:
            pass
        except (ArithmeticError, ValueError, TypeError, AssertionError, KeyError, IndexError) as e:
            log.failed.append(f"raised: {e!r}")
        finally:
            log.file.close()
        return log.failed


FOUR = ce.head_on(Q(Fr(3, 10), Fr(4, 10)))


class BadInput(unittest.TestCase):
    """exact arithmetic and domain guards must refuse invalid or non-exact inputs"""

    def test_float_refused_in_Q(self):
        self.assertRaises(TypeError, Q, 1.0)
        self.assertRaises(TypeError, Q, 0, 0.5)
        self.assertFalse(Q(1, 1) == 1.0 + 1.0j)

    def test_Q_hash_matches_int_and_fraction(self):
        self.assertEqual(Q(1), 1)
        self.assertEqual(hash(Q(1)), hash(1))
        self.assertEqual(len({Q(1), 1, Fr(1)}), 1)
        self.assertEqual(len({Q(Fr(3, 4)), Fr(3, 4)}), 1)

    def test_zero_division(self):
        self.assertRaises(ZeroDivisionError, Q(0).inverse)
        self.assertRaises(ZeroDivisionError, lambda: Q(1) / Q(0))

    def test_odd_counts_and_bad_lengths_refused(self):
        q = ce.direction(Q(Fr(1, 3), Fr(2, 3)))
        ref = ce.pair(1, 0)
        for odd in (1, 3, 5, 7):
            self.assertRaises(ValueError, ce.mirror_sign, odd)
            self.assertRaises(ValueError, ce.free_strengths, [FOUR], odd)
            self.assertRaises(ValueError, ce.faint_sum, FOUR, (1, -1, -1, 1), q, ref, odd)
            self.assertRaises(ValueError, ce.faint_sum_negative, FOUR, (1, -1, -1, 1), q, ref, odd)
            self.assertRaises(ValueError, ce.not_conserved, FOUR, (1, -1, -1, 1), ref, ref, odd)
        self.assertRaises(ValueError, ce.faint_sum, FOUR, (1, -1), q, ref, 2)
        self.assertRaises(ValueError, ce.faint_sum_negative, FOUR, (1, -1), q, ref, 2)
        self.assertRaises(ValueError, ce.faint_sum, FOUR, (1, -1, -1, 1), q, ref, 0)

    def test_meeting_only_defined_for_counts_2_and_4(self):
        e = ce.chart(2, 1, 1, 1)
        for bad in (0, 1, 3, 6, 8):
            self.assertRaises(ValueError, ce.meeting, bad, 1, e)
        self.assertRaises(ValueError, ce.meeting, 2, 1, e, 1, "fn")
        self.assertRaises(ValueError, ce.meeting, 4, 1, e, 1, "bad")

    def test_non_square_rational_root_refused(self):
        for bad in (Fr(2), Fr(3, 4), Fr(5, 9)):
            self.assertRaises(ValueError, ce.root, bad)
        self.assertEqual(ce.root(Fr(9, 16)), Fr(3, 4))

    def test_body_reading_invalid_order_refused(self):
        p = ce.vector(5, 3, 0, 4)
        for bad in (-1, 3, 4):
            self.assertRaises(ValueError, ce.body_reading, p, bad)

    def test_collinear_soft_quantum_refused(self):
        q = ce.direction(0)  # collinear with FOUR[0]
        self.assertRaises(ZeroDivisionError, ce.faint_sum, FOUR, (1, -1, -1, 1), q, ce.pair(1, 0), 2)

    def test_odd_preserving_counts_and_shift_boundaries(self):
        # Boundary guard: act, takes_in, takes_in_mirror must agree on Q(0) for odd preserving count (0, 3, 0)
        e = ce.chart(1, 1, 1, 1)
        self.assertEqual(ce.act(1, (0, 3, 0), [ce.pair(1, 0), ce.pair(0, 1), ce.pair(1, 1)]), Q(0))
        self.assertEqual(ce.takes_in(1, 3, 0, e["f"], e["p"], e["n"]), Q(0))
        self.assertEqual(ce.takes_in_mirror(1, 3, 0, e["f"], e["p"], e["n"]), Q(0))
        # Boundary guard: shift_degree_exact must handle high-degree (+6) and pole-at-z=1 charts cleanly
        self.assertEqual(ce.shift_degree_exact(4, 4, 2, 1, 1, 1, reverse=True), 6)
        self.assertEqual(ce.shift_degree_exact(4, -4, 2, 1, 1, 1, reverse=False), 6)
        self.assertEqual(ce.shift_degree_exact(2, 1, -1, 1, 1, 1), -1)
        # Scaling invariance: count8_web_check must be invariant under internal little-group scaling (lM/fac, fac*tM)
        for fac in (1, 2, 3):
            self.assertEqual(ce.count8_web_check(2, 3, 1, 5, scale=fac), (Q(1), Q(1)))

    def test_optimized_python_refused_by_every_script(self):
        for script in ("build_fixtures.py", "make_tables.py", "make_figures.py", "check_paper.py"):
            for flag in (["-O"], ["-OO"]):
                r = subprocess.run([sys.executable, "-B", *flag, os.path.join(ROOT, script)], capture_output=True, text=True)
                self.assertNotEqual(r.returncode, 0, f"{script} {flag}")
                self.assertIn("without -O", r.stderr, f"{script} {flag}")


class WrongPhysicsMutations(unittest.TestCase):
    """mutates counts_engine.py with plausible wrong rules and verifies build_fixtures catches every one"""

    def check_caught(self, section_fn, args, **patches):
        with mock.patch.multiple(ce, **patches):
            failed = run_section(section_fn, *args)
        self.assertTrue(failed, f"mutation was NOT caught by {section_fn.__name__}: {list(patches)}")

    def test_wrong_mirror_sign(self):
        self.check_caught(bf.counts, (FOUR,), mirror_sign=lambda n: 1)
        self.check_caught(bf.counts, (FOUR,), mirror_sign=lambda n: -((-1) ** (n // 2)))
        self.check_caught(bf.mirror, (), mirror_sign=lambda n: 1)

    def test_wrong_powers_read_or_room(self):
        self.check_caught(bf.counts, (FOUR,), powers_read=lambda n: Fr(n, 2))
        self.check_caught(bf.counts, (FOUR,), room=lambda n: 3 - n // 2)  # would falsely give count 6 room = 0

    def test_wrong_reading_acts_filter(self):
        real = ce.reading_acts
        def leak_count_6(limit):
            out = real(limit)
            out["left"] = out["left"] + [(6, 0, 0)]
            return out
        self.check_caught(bf.counts, (FOUR,), reading_acts=leak_count_6)

    def test_wrong_deflection_miss(self):
        self.check_caught(bf.deflection, (), miss=lambda deg, n: 0.0)
        self.check_caught(bf.deflection, (), missing_square=lambda c, n, strengths=(1, 1, 1, 1): Fr(0))
        real_eig = ce.eigenvalues_of_the_miss
        self.check_caught(bf.deflection, (), eigenvalues_of_the_miss=lambda c, n: [x * 0 for x in real_eig(c, n)])

    def test_wrong_soft_factor_exponent_or_sign(self):
        def bad_faint(ends, strengths, q, reference, count):
            s = count // 2 - 1  # wrong power
            l, t = q
            out = Q(0)
            for g, (a, b) in zip(strengths, ends):
                along = ce.area(l, a) * ce.area(b, reference) / ce.area(t, reference)
                out = out + Q.of(g) * along ** s / (ce.area(l, a) * ce.area(t, b))
            return out
        self.check_caught(bf.faint, ({},), faint_sum=bad_faint)
        # Swapping positive and negative helicity soft factors breaks D1 scaling tests
        self.check_caught(bf.faint, ({},), faint_sum_negative=ce.faint_sum)
        self.check_caught(bf.faint, ({},), not_conserved=lambda ends, g, y, b, n: Q(0))

    def test_wrong_three_end_act_reversal(self):
        real = ce.takes_in
        self.check_caught(bf.mirror, (), takes_in=lambda s, n, c, e, q, o: real(s, n, c, e, q, o) if c >= 0 else -real(s, n, c, e, q, o))

    def test_wrong_equal_strength_tipping_or_web(self):
        self.check_caught(bf.equal_strength, (), tipped=lambda deg, delta: abs(delta) * abs(ce.cosine_of(deg)))
        self.check_caught(bf.equal_strength, (), tipped=lambda deg, delta: 2 * abs(delta) * abs(1 - float(ce.cosine_of(deg))))
        self.check_caught(bf.equal_strength, (), free_in_web=lambda kinds, ex: [[Q(1)] * len(kinds), [Q(0)] * len(kinds)])

    def test_wrong_self_action_relations(self):
        # Flipping Jacobi sign S == T + U instead of S == T - U
        def wrong_rel(h, S, T, U):
            if h == 1:
                return S == T + U
            return ce.own_relations.__wrapped__(h, S, T, U) if hasattr(ce.own_relations, "__wrapped__") else (S == T == U if h == 2 else S == 0)
        self.check_caught(bf.self_action, (FOUR,), own_relations=wrong_rel)
        # Allowing spin-3 self-interaction
        real_rel = ce.own_relations
        self.check_caught(bf.self_action, (FOUR,), own_relations=lambda h, S, T, U: True if h == 3 else real_rel(h, S, T, U))
        # Breaking gravity self-coupling residue equality
        real_places = ce.places
        self.check_caught(bf.self_action, (FOUR,), places=lambda c, acc, al, be, ga, de, strength=1, own=None: real_places(c, acc, al, be, ga, de, strength, own=2 * Q.of(strength) if own is None else own))

    def test_wrong_missing_rule_or_shift_growth(self):
        self.check_caught(bf.missing_rule, (), mirror_sign=lambda n: -1)  # would hide gravity
        self.check_caught(bf.missing_rule, (), wrong_branch_fq=lambda c, acc, be, ga, de, s=1: Q(0))  # hides c=2 pole
        self.check_caught(bf.missing_rule, (), wrong_branch_fp=lambda c, acc, s=1, ends=None: Q(1))  # non-vanishing 6th branch
        self.check_caught(bf.missing_rule, (), bare_light_fn_residues=lambda *a: (Q(1), Q(0), Q(0), Q(0)))
        self.check_caught(bf.missing_rule, (), mixed_scalar_photon_fn=lambda kappa=1: (Q(1), Q(1), Q(0), Q(0)))
        self.check_caught(bf.self_action, (FOUR,), scalar_fixed_s_weight=lambda g, s, t, c: Fr(0))
        self.check_caught(bf.self_action, (FOUR,), count8_web_check=lambda *a, **kw: (Q(0), Q(0)))  # breaks count-8 web check
        self.check_caught(bf.self_action, (FOUR,), count8_all_branches_check=lambda: (90, 1, Q(1)))
        self.check_caught(bf.self_action, (FOUR,), classify_tables_of_three=lambda: (19682, 20, 2, 6, 12))  # old diagonal-only bug!
        real_swap = ce.swap_coupling_sign
        self.check_caught(bf.mirror, (), swap_coupling_sign=lambda K, c2, c3: -1 if (K == 2 and {c2, c3} == {0, 1}) else real_swap(K, c2, c3))
        self.check_caught(bf.mirror, (), graded_sew_verify=lambda: {"relabel_failures": 1, "mirror_failures": 0, "thm36_count": 504, "thm36_failures": 0, "susy_failures": 0, "h1_s_residue": Q(Fr(5, 6)), "h2_s_residue": Q(Fr(25, 36)), "h_failures": 0, "branch_count": 180, "branch_failures": 0})
        self.check_caught(bf.shift_clause, (), growth_under_shift=lambda n, c, reverse=False: n - 3 - c)
        self.check_caught(bf.shift_clause, (), shift_degree_exact=lambda n, c, al, be, ga, de, s=1, reverse=False: -1)
        real_meet = ce.meeting
        self.check_caught(bf.shift_clause, (), meeting=lambda count, acc, ends, strength=1, without=None: -real_meet(count, acc, ends, strength, without))

    def test_wrong_atom_anomaly_rings(self):
        self.check_caught(bf.atom, (), solve_family=lambda step=1, colors=3: (Fr(1), Fr(0), Fr(0), Fr(-1)))
        self.check_caught(bf.atom, (), ring_sums=lambda u, d, v, e, colors=3: {"weak": Fr(0), "light": Fr(0), "gravity": Fr(0)})

    def test_wrong_soft_marks_projection_or_sign(self):
        real_push = ce.push
        real_stretch = ce.stretch
        self.check_caught(bf.marks, (), push=lambda a, b, n: tuple(-x for x in real_push(a, b, n)))
        self.check_caught(bf.marks, (), stretch=lambda a, b, n: tuple(tuple(-x for x in r) for r in real_stretch(a, b, n)))
        # Dropping relativistic denominator 1/(1 - n.v) breaks exact memory amplitudes
        def no_denom_stretch(comes_in, goes_out, n):
            out = [[Fr(0)] * 3 for _ in range(3)]
            for sign, side in ((-1, comes_in), (1, goes_out)):
                for _, energy, v in side:
                    w = ce.across(v, n)
                    size = ce.dot(w, w)
                    for i in range(3):
                        for j in range(3):
                            out[i][j] += sign * energy * (w[i] * w[j] - size * ((1 if i == j else 0) - n[i] * n[j]) / 2)
            return tuple(tuple(r) for r in out)
        self.check_caught(bf.marks, (), stretch=no_denom_stretch)
        # Dropping transverse projection breaks transversality n . h = 0
        def raw_v_stretch(comes_in, goes_out, n):
            out = [[Fr(0)] * 3 for _ in range(3)]
            for sign, side in ((-1, comes_in), (1, goes_out)):
                for _, energy, v in side:
                    for i in range(3):
                        for j in range(3):
                            out[i][j] += sign * energy * v[i] * v[j] / (1 - ce.dot(n, v))
            return tuple(tuple(r) for r in out)
        self.check_caught(bf.marks, (), stretch=raw_v_stretch)
        # Direct tracelessness check on an asymmetric single-particle kick (where antipodal trace cancellation does not hide a missing trace term)
        n = (Fr(2, 3), Fr(1, 3), Fr(2, 3))
        asym_in = [(Fr(1), Fr(1), (Fr(0), Fr(0), Fr(0)))]
        asym_out = [(Fr(1), Fr(1), (Fr(1, 2), Fr(0), Fr(0)))]
        h_clean = ce.stretch(asym_in, asym_out, n)
        self.assertEqual(sum(h_clean[i][i] for i in range(3)), 0)
        w = ce.across((Fr(1, 2), Fr(0), Fr(0)), n)
        trace_without_sub = ce.dot(w, w) / (1 - ce.dot(n, (Fr(1, 2), Fr(0), Fr(0))))
        self.assertNotEqual(trace_without_sub, 0)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} adversarial engine tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
