"""Feeds invalid inputs and a finite suite of deliberately broken rules to the engine and build_fixtures.py.

    python3 tests/test_programs.py

Verifies that invalid inputs and optimized runs (-O) are refused, exact rational / adaptive-precision
regressions hold, and representative sign, formula, decoy, cut, and causal mutations are caught.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as Fr
from unittest import mock

from mpmath import mp, mpf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import aperture_binding_engine as ab  # noqa: E402
import build_fixtures as bf  # noqa: E402

SECTIONS = ("aperture", "binding", "ladder", "unchanged", "obstructions", "whole", "continuity", "curves")


class Noticed(Exception):
    pass


class ShortLog(bf.Log):
    def _shut(self, got, ok):
        super()._shut(got, ok)
        if not ok:
            raise Noticed


def failures(*names, log=ShortLog):
    with tempfile.TemporaryDirectory() as d:
        lg = log(os.path.join(d, "T.txt"))
        try:
            for n in names:
                getattr(bf, n)(lg)
        except Noticed:
            pass
        except (ArithmeticError, ValueError, TypeError, AttributeError, AssertionError, LookupError) as e:
            lg.failed.append(f"stopped: {e!r}")
        finally:
            lg.file.close()
        return lg.failed


class BadInput(unittest.TestCase):
    def test_uneven_p_out_of_range(self):
        for bad_p in (0, 1, Fr(0), Fr(1), -0.1, 1.1):
            self.assertRaises(ValueError, ab.share_uneven, bad_p, Fr(1, 2))

    def test_product_state_has_no_share(self):
        self.assertRaises(ValueError, ab.share, {(0, 0, 0): mpf(1)}, [0], [1])
        self.assertRaises(ValueError, ab.share, {(0, 0, 0): mp.sqrt(mpf("0.5")), (0, 1, 1): mp.sqrt(mpf("0.5"))}, [0], [1])

    def test_bottleneck_too_many_accounts(self):
        edges = [(Fr(1, 2), frozenset((0, 1, 2)), (0, (1,), (2,)), 10)]
        self.assertRaises(ValueError, ab.bottleneck, range(15), edges)

    def test_takes_part_rejects_mixed_inputs_and_normalizes_zeros(self):
        mixed_start = {3: {0: 1, 1: 1}}
        self.assertRaises(ValueError, ab.takes_part, (3, 4, 5), ab.three(3, 4, 5, 8), mixed_start)
        # Empty or all-zero input maps and zero-only input columns are rejected consistently across all continuity helpers
        for fn in (
            lambda s: ab.takes_part((3, 4, 5), ab.three(3, 4, 5, 8), s),
            lambda s: ab.least_weight((3, 4, 5), ab.three(3, 4, 5, 8), s),
            lambda s: ab.most_weight((3, 4, 5), ab.three(3, 4, 5, 8), s),
            lambda s: ab.all_norm_inside((3, 4, 5), ab.three(3, 4, 5, 8), s),
        ):
            self.assertRaises(ValueError, fn, {})
            self.assertRaises(ValueError, fn, {3: {0: 0}, 4: {1: 0}})
            self.assertRaises(ValueError, fn, {3: {0: 1, 1: 0}})
        # Successor sets smaller than two accounts must be rejected rather than passing vacuously
        self.assertRaises(ValueError, ab.takes_part, (3,), [], {3: {0: 1}})
        self.assertRaises(ValueError, ab.takes_part, (), [], {3: {0: 1}})
        # Explicit zero entry on an account for an otherwise-live input never alters takes_part on Appendix B's h_0
        sl_h = ab.ping(3, 6, 0) + [(5, 6, ab.SWAP)] + ab.ping(3, 4, 0) + ab.ping(3, 5, 0) + [(6, 5, ab.SWAP), (3, 3, ab.SWAP)]
        for j in range(28):
            sl_h += ab.ping(3, 4, j % 2) + ab.ping(3, 5, 1 if (j + int(j >= 14)) % 3 == 2 else 0) + ab.ping(3, 6, 1 if j % 3 == 2 else 0)
        res_clean = ab.takes_part(range(3, 7), sl_h, {5: {0: 1}})
        res_zero = ab.takes_part(range(3, 7), sl_h, {4: {0: 0}, 5: {0: 1}})
        self.assertEqual(res_clean[0], False)
        self.assertEqual(res_zero, res_clean)

    def test_unknown_continuity_case(self):
        self.assertRaises(ValueError, ab.continuity, "unknown_case", 8)

    def test_exact_fractions_stay_exact(self):
        v = ab.phi(ab.CLUSTER_M, ab.reference(16))
        self.assertEqual(v, Fr(1, 8))
        self.assertIsInstance(v, Fr)

    def test_two_account_always_zero_regression(self):
        h = ab.rounds(lambda j: ab.ping(0, 1, ab.fast(j)) + ab.ping(2, 0, ab.slow(j)), 8)
        self.assertEqual(ab.phi({0, 1}, h), Fr(0))
        self.assertEqual(ab.phi({0, 2}, h), Fr(0))
        self.assertEqual(ab.phi({1, 2}, h), Fr(0))

    def test_exact_rational_ordering_and_strict_perspectives_regression(self):
        # N = 10^30, round 0 (gap ~1.25e-61): bottleneck stays 1/8
        g30 = ab.three(0, 1, 2, 8) + ab.three(3, 2, 4, 8)
        n30 = 10 ** 30
        d30, s30 = Fr(2 * n30, n30 * n30 + 1), Fr(n30 * n30 - 1, n30 * n30 + 1)
        g30[32] = (3, 2, ((d30, s30), (s30, -d30)))
        self.assertEqual(ab.phi(range(5), g30), Fr(1, 8))
        # N = 10^22, round 1 (gap ~1.25e-45): {0, 1, 2} survives as a strict perspective
        g22 = ab.three(0, 1, 2, 8) + ab.three(3, 2, 4, 8)
        n22 = 10 ** 22
        d22, s22 = Fr(2 * n22, n22 * n22 + 1), Fr(n22 * n22 - 1, n22 * n22 + 1)
        g22[36] = (3, 2, ((d22, s22), (s22, -d22)))
        edges22 = ab.edges_of(g22)
        self.assertEqual(ab.bottleneck(range(5), edges22), Fr(1, 8) - d22 * d22 / 32)
        persp22 = sorted(tuple(sorted(B)) for B, _ in ab.perspectives(ab.passing_sets(range(5), edges22)))
        self.assertEqual(persp22, [(0, 1, 2), (0, 1, 2, 3, 4)])

    def test_signature_of_pair_maximally_mixed_floor(self):
        mixed = {(a, b, a, b): Fr(1, 2) for a in (0, 1) for b in (0, 1)}
        self.assertEqual(ab.signature_of_pair(mixed), mpf(2))

    def test_least_weight_mixed_input_gram_infimum(self):
        mixed_start = {3: {0: Fr(3, 5), 1: Fr(4, 5)}, 4: {0: Fr(-4, 5), 1: Fr(3, 5)}}
        self.assertEqual(ab.least_weight([3], [], mixed_start), mpf(0))
        self.assertLess(abs(ab.most_weight([3], [], mixed_start) - 1), mpf("1e-40"))
        # Complex unit-norm Hermitian diagonal must not raise TypeError
        self.assertEqual(ab.least_weight([3, 4], [], {3: {0: 1j}, 4: {1: 1}}), 1)
        self.assertEqual(ab.most_weight([3, 4], [], {3: {0: 1j}, 4: {1: 1}}), 1)

    def test_mixed_fraction_mpf_bottleneck_total_order(self):
        from itertools import permutations
        weights = [Fr(1, 8) - Fr(1, 10 ** 80), mpf("0.125"), Fr(1, 8)]
        for perm in permutations(weights):
            edges = [(w, frozenset((0, 1, 2)), (0, (1,), (2,)), 10) for w in perm]
            got = ab.bottleneck((0, 1, 2), edges)
            self.assertEqual(got, Fr(1, 8))
            self.assertIsInstance(got, Fr)
        # above(x, y) and strictly_below(y, x) must agree strictly on mixed exact/dyadic values
        x, y = Fr(1, 8) + Fr(1, 10 ** 80), mpf("0.125")
        self.assertTrue(ab.above(x, y))
        self.assertTrue(ab.strictly_below(y, x))

    def test_adaptive_share_precision_and_unresolved_refusal(self):
        # Product of pure pairs on (0,1) and (2,3) with tiny S(R) << S(A), S(RA): exact shares are (1, 1, 0)
        for N in (10 ** 25, 10 ** 27, 10 ** 30):
            v = (Fr(N * N - 1, N * N + 1), Fr(2 * N, N * N + 1))
            s = {(i, 1 - i, j, 1 - j): x * y for i, x in enumerate(v) for j, y in enumerate((Fr(3, 5), Fr(4, 5)))}
            self.assertLess(abs(ab.share(s, [0], [1]) - 1), mpf("1e-45"))
            self.assertLess(abs(ab.share(s, [0], [1, 2]) - 1), mpf("1e-45"))
            self.assertLess(abs(ab.share(s, [0], [3])), mpf("1e-45"))
        # Approximate 50-digit mpf copy at N = 10^30 cannot resolve S(R) ~ 1e-58 against O(1) S(A) and must refuse
        N = 10 ** 30
        v = (Fr(N * N - 1, N * N + 1), Fr(2 * N, N * N + 1))
        s_approx = {(i, 1 - i, j, 1 - j): ab.high(x * y) for i, x in enumerate(v) for j, y in enumerate((Fr(3, 5), Fr(4, 5)))}
        self.assertRaises(ValueError, ab.share, s_approx, [0], [1, 2])
        self.assertRaises(ValueError, ab.share, s_approx, [0], [3])

    def test_exact_rational_gram_leakage_and_all_norm_inside_regressions(self):
        for exp_n in (30, 80):
            N = 10 ** exp_n
            d, s = Fr(2 * N, N * N + 1), Fr(N * N - 1, N * N + 1)
            start = {3: {0: 1}, 4: {1: 1}, 5: {2: 1}}
            leaky = [(4, 6, ((s, -d), (d, s)))]
            lw = ab.least_weight([3, 4, 5], leaky, start)
            self.assertEqual(lw, s * s)
            self.assertLess(lw, 1)
            self.assertFalse(ab.all_norm_inside([3, 4, 5], leaky, start, at_all_prefixes=True))
            self.assertFalse(ab.all_norm_inside([3, 4, 5], leaky, start, at_all_prefixes=False))
            inv = [(4, 6, ((s, d), (-d, s)))]
            inv_start = {4: {1: s}, 6: {1: d}}
            self.assertEqual(ab.most_weight([3, 4, 5], inv, inv_start), 1)
            self.assertEqual(ab.least_weight([3, 4, 5], inv, inv_start), s * s)
            self.assertTrue(ab.all_norm_inside([3, 4, 5], inv, inv_start, at_all_prefixes=False))
            self.assertFalse(ab.all_norm_inside([3, 4, 5], inv, inv_start, at_all_prefixes=True))

    def test_extreme_imbalance_share_uneven_stability(self):
        v51 = ab.share_uneven(mpf("1e-51"), Fr(1, 2))
        v52 = ab.share_uneven(mpf("1e-52"), Fr(1, 2))
        v60 = ab.share_uneven(Fr(10 ** 60 - 1, 10 ** 60), Fr(1, 2))
        self.assertLess(abs(v51 - mpf("0.624089089746441511006029")), mpf("1e-22"))
        self.assertLess(abs(v52 - mpf("0.624106462160098623779599")), mpf("1e-22"))
        self.assertLess(abs(v60 - mpf("0.624224744383470182015839")), mpf("1e-22"))
        # Direct share(relation(...)) at p = 1e-40 and 1e-41 agrees with share_uneven via SVD Schmidt weights
        for ps in ("1e-40", "1e-41"):
            p = mpf(ps)
            self.assertLess(abs(ab.share(ab.relation(Fr(1, 2), p), [0], [1]) - ab.share_uneven(p, Fr(1, 2))), mpf("1e-40"))

    def test_phi_known_scope_limits_and_counterexamples(self):
        # Shifted non-affine voices beta_j and beta_{j+1} give phi = 0 at m = 16 and m = 1032
        for m in (16, 1032):
            h_shift = ab.rounds(lambda j: ab.ping(0, 1, ab.slow(j)) + ab.ping(0, 2, ab.slow(j + 1)), m)
            self.assertEqual(ab.phi((0, 1, 2), h_shift), Fr(0))
        # Uniform six-spoke star hub on periodic (alpha, beta) voices stays below theta = 1/12
        for k, m in ((3, 16), (257, 1032)):
            h_star6 = ab.rounds(
                lambda j: ab.ping(0, 1, ab.fast(j)) + ab.ping(0, 2, ab.slow(j))
                + ab.ping(0, 3, ab.fast(j)) + ab.ping(0, 4, ab.slow(j))
                + ab.ping(0, 5, ab.fast(j)) + ab.ping(0, 6, ab.slow(j)),
                m,
            )
            self.assertEqual(ab.phi(range(7), h_star6), Fr(k, 12 * (k + 1)))
            self.assertLess(ab.phi(range(7), h_star6), ab.THETA)
        # Non-(alpha, beta) 6- and 7-spoke stars and true 6-neighbor non-uniform concatenation DO exceed 1/12
        p3 = lambda j: 1 if (1, 1, -1)[j % 3] == -1 else 0
        h6_p3 = ab.rounds(lambda j: [e for s in range(6) for e in ab.ping(0, s + 1, j % 2 if s % 2 == 0 else p3(j))], 15)
        h7_p3 = ab.rounds(lambda j: [e for s in range(7) for e in ab.ping(0, s + 1, j % 2 if s % 2 == 0 else p3(j))], 27)
        self.assertEqual(ab.phi(range(7), h6_p3), Fr(4, 45))
        self.assertEqual(ab.phi(range(8), h7_p3), Fr(16, 189))
        h_d6 = ab.three(0, 1, 2, 16) + ab.three(3, 0, 4, 8) + ab.three(5, 0, 6, 8) + ab.three(7, 0, 8, 8) + ab.three(9, 0, 10, 8)
        self.assertEqual(sorted({b if a == 0 else a for a, b, _ in h_d6 if 0 in (a, b) and a != b}), [1, 2, 3, 5, 7, 9])
        self.assertEqual(ab.phi(range(11), h_d6), Fr(3, 32))
        # Alternating-order lockstep (single common round sign) exceeds 1/12 on 3 accounts and shift-free 3-order 8 accounts
        sig8 = (1, -1, 1, -1, -1, 1, -1, 1)
        h_alt3 = ab.rounds(lambda j: ab.ping(0, 1 if (j // 2) % 2 == 0 else 2, 1 if sig8[j % 8] == -1 else 0) + ab.ping(0, 2 if (j // 2) % 2 == 0 else 1, 1 if sig8[j % 8] == -1 else 0), 64)
        self.assertEqual(ab.phi((0, 1, 2), h_alt3), Fr(1, 8))
        # Fixed-order 8-round common-sign triple passes phi = 3/16 and C1-C4
        h_fix8 = [e for s in (0, 1, 0, 1, 0, 0, 1, 0) for e in (ab.ping(3, 4, s) + ab.ping(3, 5, s))]
        self.assertEqual(ab.phi((3, 4, 5), h_fix8), Fr(3, 16))
        self.assertTrue(ab.takes_part((3, 4, 5), h_fix8, {3: {0: 1}, 4: {1: 1}, 5: {2: 1}})[0])
        # Single do-nothing event fragility on h_ref(8200)
        h_ref = ab.reference(8200)
        idx = 12 * 2050 + 1
        h_frag = h_ref[:idx] + [(1, 1, ab.SWAP)] + h_ref[idx:]
        self.assertEqual(ab.phi(ab.CLUSTER_M, h_frag), Fr(1, 24600))
        # Aperiodic square-defect signs stay well above 1/12 (bare aperiodicity does not force washout)
        import math
        h_sq = ab.rounds(lambda j: ab.ping(0, 1, 1 if ((-1 if (j > 0 and math.isqrt(j) ** 2 == j) else 1) * ((-1) ** j)) == -1 else 0) + ab.ping(0, 2, 1 if ((-1 if (j > 0 and math.isqrt(j) ** 2 == j) else 1) * ((-1) ** (j // 2))) == -1 else 0), 1032)
        self.assertEqual(ab.phi((0, 1, 2), h_sq), Fr(17025, 88408))
        # Opposite angles (t, -t) on the two receivers satisfy the same affine share law
        V, s2 = mp.sqrt(mpf("0.5")), mp.sin(mp.pi / 5) ** 2
        c, s = mp.sqrt(1 - s2), mp.sqrt(s2)
        h_opp = ab.ten_exchanges(V, 0)[:8] + [(6, 4, c, s), (7, 5, c, -s)]
        self.assertLess(abs(ab.share(ab.run(h_opp), ab.FAR, ab.APERTURE) - ab.share_turned(V, s2)), mpf("1e-40"))
        # Determinant check for SWAP and FLIP
        self.assertEqual((ab.determinant(ab.SWAP), ab.determinant(ab.FLIP)), (-1, 1))

    def test_optimized_python_is_refused(self):
        for name in ("build_fixtures.py", "make_tables.py", "make_figures.py", "check_paper.py"):
            for flag in ("-O", "-OO"):
                r = subprocess.run([sys.executable, "-B", flag, os.path.join(ROOT, name)], capture_output=True, text=True)
                self.assertNotEqual(r.returncode, 0, f"{name} {flag}")
                self.assertIn("without -O", r.stderr, f"{name} {flag}")


class WrongRules(unittest.TestCase):
    def wrong(self, section, **patches):
        with mock.patch.multiple(ab, **patches):
            found = failures(section)
        self.assertTrue(found, f"nobody noticed mutated {', '.join(patches)} in {section}")

    def test_unmutated_passes_all_sections(self):
        self.assertEqual(failures(*SECTIONS, log=bf.Log), [])

    # --- Part 1 mutations
    def test_share_even_sign_and_rivals(self):
        self.wrong("aperture", share_even=lambda V: 1 + ab.coin((1 + ab.high(V)) / 2) / 2)
        self.wrong("aperture", share_even=lambda V: ab.high(V))
        self.wrong("aperture", share_even=lambda V: (1 + ab.high(V)) / 2)
        self.wrong("aperture", share_even=lambda V: 1 - ab.coin((1 + ab.high(V)) / 2) * mp.log(2) / 2)

    def test_share_uneven_sign_and_even_substitution(self):
        self.wrong("aperture", share_uneven=lambda p, V: ab.share_even(V))
        self.wrong("aperture", larger_weight=lambda p, V: (1 - mp.sqrt(1 - 4 * ab.high(p) * (1 - ab.high(p)) * (1 - ab.high(V) ** 2))) / 2)

    def test_signature_sign_and_linear_rival(self):
        self.wrong("aperture", signature=lambda V: 2 * mp.sqrt(1 - ab.high(V) ** 2))
        self.wrong("aperture", signature=lambda V: 2 + (2 * mp.sqrt(2) - 2) * ab.high(V))

    def test_dial_swapped_weights(self):
        self.wrong("aperture", turned=lambda before, with_outsider, sin2: ab.high(sin2) * ab.high(before) + (1 - ab.high(sin2)) * ab.high(with_outsider))

    def test_earlier_act_sign_flip(self):
        self.wrong("aperture", best_chance_of_earlier_act=lambda V, sin2: (1 - ab.high(sin2) * mp.sqrt(1 - ab.high(V) ** 2)) / 2)

    def test_entropy_natural_log(self):
        self.wrong("aperture", entropy=lambda w: -mp.fsum(x * mp.log(x) for x in map(ab.high, w) if x > ab.TINY))
        self.wrong("aperture", coin=lambda x: -(ab._small_side(x) * mp.log(ab._small_side(x)) + (1 - ab._small_side(x)) * mp.log1p(-ab._small_side(x))) if ab._small_side(x) > 0 else mpf(0))

    # --- Part 2 mutations
    def test_tau_forgetting_sign_or_conjugate(self):
        """Forgetting the sign of tau collapses FLIP into SWAP (reference -> 0); dropping conjugation breaks gauge invariance."""
        self.wrong("binding", tau=lambda U: abs(U[1][0] * U[0][1]))
        self.wrong("binding", tau=lambda U: 1)
        self.wrong("unchanged", tau=lambda U: U[1][0] * U[0][1])

    def test_weight_wrong_factor_or_zero(self):
        orig = ab.weight
        self.wrong("binding", weight=lambda z, ends: orig(z, ends) / 2)
        self.wrong("binding", weight=lambda z, ends: 0)

    def test_bottleneck_missing_cuts_or_max_instead_of_min(self):
        """Using max over edges instead of min over cuts misses the split decoy."""
        self.wrong("binding", bottleneck=lambda B, edges: max((w for w, V, *_ in edges if V <= frozenset(B)), default=Fr(0)))

    def test_swap_reference_with_decoys(self):
        for decoy in ("split", "lockstep", "one_way", "feed_forward", "outside_drive"):
            with mock.patch.dict(bf.SHAPES, {decoy: ab.reference}):
                self.assertTrue(failures("binding"), f"nobody noticed {decoy} replaced by reference")
        with mock.patch.dict(bf.SHAPES, {"reference": ab.lockstep}):
            self.assertTrue(failures("binding"), "nobody noticed reference replaced by lockstep")

    def test_orientation_flip_disabled(self):
        self.wrong("obstructions", upward=lambda h: list(h))

    # --- Part 3 mutations
    def test_whole_swapped_bridge(self):
        orig_web = ab.web
        self.wrong("whole", web=lambda m, joined=True: orig_web(m, True))

    def test_continuity_swapped_witness_and_dead_wire(self):
        orig = ab.continuity
        self.wrong("continuity", continuity=lambda name, m: orig("dead_wire" if name == "witness" else name, m))
        self.wrong("continuity", continuity=lambda name, m: orig("witness" if name == "parked_inside" else name, m))

    def test_takes_part_ignoring_activity_passes_dead_wire(self):
        self.wrong("continuity", takes_part=lambda B_after, after, start, theta=ab.THETA: (ab.above(ab.phi(B_after, after), theta), {}, 0))

    def test_causal_future_not_trimming_past(self):
        self.wrong("continuity", causal_future=lambda A, h: list(h))


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} engine tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
