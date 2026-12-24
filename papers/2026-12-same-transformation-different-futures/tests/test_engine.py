#!/usr/bin/env python3
"""Stress tests of the reference model itself."""
import random
import subprocess
import sys
from decimal import Decimal as D
from fractions import Fraction as Fr
from math import exp, log
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from model import counts as C, curve, engine as E  # noqa: E402

TESTS = []


def test(f):
    TESTS.append(f)
    return f


def raises(kind, f):
    try:
        f()
    except kind:
        return True
    return False


@test
def total_energy_is_constant():
    rng = random.Random(1)
    for _ in range(300):
        sig = tuple(Fr(rng.randint(0, 9), rng.randint(1, 9)) for _ in range(4))
        l, r = Fr(3), Fr(7)
        total = sum(sig) + l + r
        for _ in range(12):
            sig, l, r = E.step(sig, l, r, rng.choice("pqrs"))
            assert sum(sig) + l + r == total


@test
def pulse_and_inverse_route_cancel():
    for port in "AD":
        for word in E.loops(port):
            assert E.ideal_map(word) == E.IDENTITY
            assert E.run(word, (Fr(1, 3), Fr(1), Fr(1), Fr(1, 7)))[1] == (Fr(1, 3), Fr(1), Fr(1), Fr(1, 7))


@test
def a_run_stops_at_the_first_unpaid_letter():
    done, sig, l, r, n = E.run("qqq", right=Fr(14))
    assert not done and n == 1 and r == 11 and sig == (0, 1, 4, 0)
    assert E.run("q", right=Fr(3))[0] and not E.run("q", right=Fr(3), strict=True)[0]


@test
def smooth_drive_matches_exact_runs_when_funded():
    rng = random.Random(2)
    for _ in range(200):
        word = "".join(rng.choice("pqr") for _ in range(9))
        need = E.cost(word)
        b, c, v = E.drive(word, float(need) + 1e-9)
        sig = E.run(word, left=Fr(50), right=need)[1]
        assert abs(b - float(sig[1])) < 1e-9 * (1 + b) and abs(c - float(sig[2])) < 1e-9 * (1 + c)


@test
def smooth_drive_loses_output_when_short_by_three_tenths():
    rng = random.Random(3)
    for _ in range(200):
        word = "".join(rng.choice("pqr") for _ in range(9))
        need = float(E.cost(word))
        if need < .8:
            continue
        ideal = E.run(word, left=Fr(50), right=Fr(10 ** 9))[1]
        b, c, v = E.drive(word, need - .3)
        assert b * c < float(ideal[1] * ideal[2]) * (1 - 1e-6) and v > -.5


@test
def a_tiny_shortage_is_decided_by_the_exact_run():
    """Supply 2.999 against a bill of 3. The deficit never passes 0.001, so by
    Eq. 40 the loss is at most L(0.001), which is under 3e-217. The double
    precision pulse shows the full gain to rounding."""
    assert not E.run("q", right=Fr(2999, 1000))[0] and E.run("q", right=Fr(3))[0]
    top = C.certified(C.lost, Fr(1, 1000))
    assert 0 < top.lo <= top.hi < D("3e-217")
    assert abs(E.pulse(2.999, 1.0)[0] - E.K) < 1e-15 and E.pulse(2.9, 1.0)[0] < E.K - 1e-5


@test
def balances_never_pass_the_cutoff():
    """Default settings, starting next to the cutoff, intensities up to a million."""
    for k in range(60):
        v = -.499 + k * .05
        for u in (.01, 1.0, 30.0, 1024.0, 1e6):
            f, v2 = E.pulse(v, u)
            assert (v2 > -.5 or 3 * u <= v) and 0 <= f <= E.K + 1e-12


@test
def pulse_lies_between_two_sided_sums():
    rng = random.Random(6)
    for law, cut in ((E.loss, .5), (E.quadratic(1.0), E.K ** .5), (E.quadratic(9.0), E.K ** .5 / 3)):
        for _ in range(25):
            v, u = rng.uniform(-.9 * cut, 3), 10 ** rng.uniform(-1, 4)
            if 3 * u <= v:
                continue
            lo, hi = E.pulse_bracket(v, u, law, cut, 4000)
            assert lo - 1e-9 <= E.pulse(v, u, law)[0] <= hi + 1e-9 and hi - lo < 3e-3


@test
def unknown_letters_and_negative_signals_are_refused():
    for f in (E.run, E.ideal_map, E.exposures, E.quadratures, lambda w: E.drive(w, 1.0), E.cost):
        assert raises(ValueError, lambda: f("pxq"))
    assert raises(ValueError, lambda: E.drive("ps", 1.0))
    for f in (lambda: E.run("q", (0, 0, -1, 0)), lambda: E.cost("q", (0, 1, 1)), lambda: E.pulse(1.0, -1.0), lambda: E.strict_count(1, 0)):
        assert raises(ValueError, f)


@test
def outer_swap_leaves_the_inner_quadratures_alone():
    for word in ("qs", "sq", "psrsq"):
        assert E.quadratures(word, right=.3) == E.quadratures(word.replace("s", ""), right=.3)


@test
def strict_completion_needs_positive_supplies_at_the_start():
    assert not E.run("p", left=Fr(0), strict=True)[0] and E.run("p", left=Fr(0))[0]
    assert not E.run("p", left=Fr(-1))[0]


@test
def stray_limits_look_at_every_pair():
    """Neighboring pairs alone would certify 11/24 here. The pair (0, 3) fails first."""
    x, y = E.loops("A")
    words = [x * 8, y * 3, y * 4, y * 5]
    yes, _ = E.stray_limits(words, 1)
    assert yes == Fr(17, 48)
    light = lambda z: (z, Fr(1), Fr(1), Fr(0))
    assert E.run(words[0] * 2, light(yes))[0] and not E.run(words[0] * 2, light(yes + Fr(1, 10 ** 9)))[0]


@test
def stray_limits_match_direct_runs():
    for n in (1, 2):
        M, words = 4 ** n, [E.T(m, n) for m in range(4 ** n)]
        yes, no = E.stray_limits(E.T, n)
        def right_answers(z, side):
            sig = (z, Fr(1), Fr(1), z)
            return all(E.run(words[m] + words[M - 1 - k], sig)[0] == (m <= k)
                       for m in range(M) for k in range(M) if (m <= k) == side)
        tiny = Fr(1, 10 ** 9)
        assert right_answers(yes, True) and not right_answers(yes + tiny, True)
        assert right_answers(no - tiny, False) and not right_answers(no, False)


@test
def undecided_counts_are_refused():
    """Counts too long for the last precision are refused, not rounded."""
    assert raises(ArithmeticError, lambda: C.pulse_floor(Fr(2, 4096), Fr(1, 4096)))
    assert raises(ArithmeticError, lambda: C.long_test(Fr(3, 2), Fr(2, 4096), Fr(1, 4096)))
    assert raises(ValueError, lambda: C.long_test(Fr(3, 2), Fr(1, 8), Fr(1, 8)))
    assert C.pulse_floor(Fr(1, 8), Fr(1, 8)) is None and C.ceiling(Fr(1, 8), Fr(1, 16)) is None


@test
def pulse_counts_are_exact_integers():
    """A case with a closed form: for u = 1/2^30, D = 2u, H = 1 and L = d^2 the
    summed bound is u^2 (N + 8/3 (1 - 1/4^N) + 16/15 (1 - 1/16^N)). For N > 40
    the two powers lie between 0 and their values at 40."""
    u = Fr(1, 2 ** 30)
    N = C.pulse_floor(2 * u, u, 1, 1)
    above = lambda n: u * u * (n + Fr(8, 3) + Fr(16, 15))
    below = lambda n: u * u * (n + Fr(8, 3) * (1 - Fr(1, 4 ** 40)) + Fr(16, 15) * (1 - Fr(1, 16 ** 40)))
    assert N == 2 ** 60 - 3 and above(N - 1) < 1 <= below(N)


@test
def counts_take_a_coefficient_and_not_a_function():
    """A function in place of kappa, a subclass included, is an error."""
    class Twice(E.quadratic):
        def __call__(self, d):
            return min(E.K, 2 * self.rate * d * d) if d > 0 else 0.0
    for law in (E.loss, E.quadratic(1), Twice(1), lambda d: d):
        assert raises(TypeError, lambda: C.pulse_floor(Fr(1, 8), Fr(1, 16), kappa=law))
        assert raises(TypeError, lambda: C.ceiling(Fr(1, 8), Fr(1, 4), kappa=law))
        assert raises(TypeError, lambda: C.long_test(Fr(3, 2), Fr(1, 8), Fr(1, 16), kappa=law))
    assert [C.pulse_floor(Fr(1, 8), Fr(1, 16), kappa=k) for k in (1, 2)] == [174, 85]
    for k, total in ((1, Fr(1, 15)), (2, Fr(2, 15))):
        z = C.ceiling(Fr(1, 4), Fr(1, 4), kappa=k)
        assert Fr(z.lo) <= total <= Fr(z.hi) and z.hi - z.lo < D("1e-20")
    for bad in ((0, Fr(1, 4)), (Fr(1, 4), 0), (Fr(-1, 4), Fr(1, 4))):
        assert raises(ValueError, lambda: C.pulse_floor(*bad)) and raises(ValueError, lambda: C.ceiling(*bad))
    assert raises(ValueError, lambda: C.pulse_floor(Fr(1, 8), Fr(1, 16), kappa=0)) and raises(ValueError, lambda: E.quadratic(0))


@test
def the_summed_bound_is_not_the_largest_loss():
    """At D = 1/8, u = 1/4 only the last pulse can lose. It takes in at least
    1/16, and its loss stays below half of the summed bound."""
    total, one = C.ceiling(Fr(1, 8), Fr(1, 4)), C.certified(C.lost, Fr(1, 8))
    assert total.lo <= one.hi and one.lo <= total.hi and total.hi - total.lo < D("1e-20")
    for a in (1 / 16, .07, 1 / 12, .1, 1 / 8, .3, 1.0):
        gone = E.K - E.pulse(3 * a - 1 / 8, a, steps=512)[0]
        assert 0 <= gone < float(total.lo) / 2
    assert E.K - E.pulse(1 / 16, 1 / 16, steps=512)[0] > 1e-4


@test
def long_words_stay_inside_the_supply():
    """Every cut at depths 2 and 3 and every seventeenth at depth 4, with the exact bill recomputed."""
    for n in (2, 3, 4):
        M = 4 ** n
        for k in range(0, M - 1, 1 if n < 4 else 17):
            V = 21 - Fr(7, 2 * M) - E.history_cost(k, n)
            stages, N, y, J = C.long_test(V, Fr(2, M), Fr(1, M))
            left = V - C.bill(stages)
            assert 0 <= left < Fr(7, 2) * y + 2 * Fr(C.certified(C.lost, Fr(1, M)).hi)
            assert sum(w.count("q") * z for w, z in stages) == N >= C.pulse_floor(Fr(2, M), Fr(1, M))


@test
def long_words_outside_the_proof_are_refused():
    """D = 81/16 has a plan that fits its supply, but the low run would not lose
    the 10^6 asked for. The proof needs D - u and the reserve below 3/4 together."""
    assert raises(ValueError, lambda: C.long_test(Fr(97, 16), Fr(81, 16), Fr(1, 16), H=10 ** 6))
    assert raises(ValueError, lambda: C.long_test(Fr(3), Fr(13, 16), Fr(1, 16), kappa=Fr(1, 100)))
    assert raises(ValueError, lambda: C.long_test(Fr(50), Fr(33, 8), Fr(4), kappa=1))
    assert C.long_test(Fr(50), Fr(9, 8), Fr(1), kappa=1)[1] > 0


@test
def accepted_long_words_do_what_the_proof_says():
    """100 random accepted words, run through the drive in double precision. At
    supply V each is funded and ends with both intensities at least u. At and
    below V - D the output at C and the product lose the contrast asked for."""
    rng, done = random.Random(4), 0
    while done < 100:
        V, u = Fr(rng.randint(8, 60), 8), rng.choice((Fr(rng.randint(1, 140), 128), Fr(1, 4 ** rng.randint(0, 4))))
        D, kappa, H = u + Fr(rng.randint(1, 60), 160), rng.choice((None, Fr(1, 2), 1, 3, 20)), rng.choice((None, Fr(1, 10), Fr(2)))
        try:
            stages, N, _, _ = C.long_test(V, D, u, H, kappa)
        except (ValueError, ArithmeticError):
            continue
        if N > 4000:
            continue
        done += 1
        law, left = E.loss if kappa is None else E.quadratic(kappa), exp(-(log(2) if H is None else float(H)))
        b, c, v = E.drive_stages(stages, float(V), law)
        assert v >= -1e-9 and min(b, c) >= float(u) - 1e-9
        for v in (V - D, V - D - Fr(1, 16), min(V - D, Fr(1, 4))):
            lb, lc, _ = E.drive_stages(stages, float(v), law)
            assert max(lc / c, lb * lc / (b * c)) <= left * (1 + 1e-9)


@test
def a_bill_adds_up_letter_by_letter():
    stages = [("prqr", 3), ("p", 1), ("prqr", 2), ("rprqr", 1), ("qrpr", 5), ("q", 1)]
    assert C.bill(stages) == E.cost("".join(w * z for w, z in stages))


@test
def integer_inputs_are_exact():
    """A deficit of 2^-60 decides the answer when signals are plain integers."""
    tiny = Fr(1, 2 ** 60)
    for need, sig in ((Fr(9, 4), (0, 1, 1, 1)), (Fr(3), (0, 1, 1, 0))):
        assert E.run("q", sig, right=need)[0] and not E.run("q", sig, right=need - tiny)[0]
        assert not E.run("q", sig, right=need, strict=True)[0] and E.run("q", sig, right=need + tiny, strict=True)[0]
        assert E.cost("q", sig) == need
    assert E.run("p", (1, 1, 0, 0), left=Fr(9, 4))[0] and not E.run("p", (1, 1, 0, 0), left=Fr(9, 4) - tiny)[0]


@test
def comparison_of_outputs_is_exact_for_integers():
    import reproduce as Q
    assert Q.same([1479146, "1/3", 0.1], [1479146, "1/3", 0.1 + 1e-12]) is None
    assert Q.same(1479146, 1479147) and Q.same("1/3", "2/6") and Q.same(0.1, 0.1001) and Q.same(1, 1.0)
    inf, nan = float("inf"), float("nan")
    assert all(Q.same(x, y) and Q.same(y, x) for x in (inf, -inf, nan) for y in (0.1, inf, nan))


@test
def new_folder_inside_the_package_is_not_an_error():
    """The documented command writes its output beside the package's files."""
    import tempfile
    with tempfile.TemporaryDirectory(dir=ROOT, prefix="fresh-") as d:
        (Path(d) / "results.json").write_text("{}")
        import reproduce as Q
        assert not [x for x in Q.sums() if "fresh-" in x]


@test
def pulse_converges_at_fourth_order():
    """Smooth loss that stays strictly inside the transition region."""
    law = lambda d: E.K * .5 * (1 + (d + 2.0) / 8)
    exact = E.pulse(1.0, 1.0, law, 4096)[0]
    e1, e2 = (abs(E.pulse(1.0, 1.0, law, n)[0] - exact) for n in (8, 16))
    assert 12 < e1 / e2 < 20


@test
def loss_bounds_hold_pulse_by_pulse():
    rng = random.Random(4)
    for _ in range(500):
        v, u = rng.uniform(-.45, 3), rng.uniform(.01, 2)
        f, v2 = E.pulse(v, u, steps=256)
        assert E.loss(-v) - 1e-6 <= E.K - f <= E.loss(-v2) + 1e-6


@test
def more_supply_never_hurts():
    rng = random.Random(5)
    for _ in range(100):
        word = "".join(rng.choice("pqr") for _ in range(12))
        outs = [E.drive(word, v) for v in (.2, .6, 1.4, 2.9, 5.0)]
        prod = [b * c for b, c, _ in outs]
        assert all(x <= y + 1e-9 for x, y in zip(prod, prod[1:]))


@test
def intervals_refuse_bad_input():
    assert raises(ValueError, lambda: curve.I(2, 1))
    assert raises(TypeError, lambda: curve.I.of(0.5))
    assert raises(ZeroDivisionError, lambda: curve.I(1) / curve.I(-1, 1))
    assert raises(ArithmeticError, lambda: curve.I(-1, 1).sign())
    assert raises(ArithmeticError, lambda: curve.I("0.1234", "0.1236").show(3))
    assert raises(ArithmeticError, lambda: curve.bracket(lambda x: curve.I(1), D(0), D(1), D("0.1")))


@test
def interval_curve_agrees_with_floating_point_search():
    for a in (.25, 1.0, 2.0):
        best = max((E.contrast(a, j / 2000), j / 2000) for j in range(1, 20000))
        k, t, x = curve.peak(str(a))
        assert abs(float(x.lo) - best[0]) < 1e-7 and abs(float(t.lo) - best[1]) < 1e-2


@test
def critical_value_solves_the_equation():
    a, y = curve.critical()
    assert abs(max(E.contrast(float(a), j / 5000) for j in range(1, 30000)) - log(2)) < 1e-7
    assert abs(float(y) - 2 * float(a) / 3) < 1e-9


@test
def meter_matches_the_stretch():
    for i in range(50):
        th = i * .13
        z, y = E.pair_pulse(1.0, 0.0, th, True)
        assert abs(z * z + y * y - E.meter(th)) < 1e-12


@test
def optimized_mode_is_refused():
    p = subprocess.run([sys.executable, "-O", str(ROOT / "reproduce.py")], capture_output=True, text=True)
    assert p.returncode != 0 and "without -O" in p.stderr


@test
def existing_directory_is_refused():
    p = subprocess.run([sys.executable, "-B", str(ROOT / "reproduce.py"), "--from-scratch", str(ROOT)],
                       capture_output=True, text=True)
    assert p.returncode != 0 and "already exists" in p.stderr


if __name__ == "__main__":
    bad = 0
    for f in TESTS:
        try:
            f()
            print("PASS", f.__name__)
        except Exception as err:
            bad += 1
            print("FAIL", f.__name__, repr(err))
    print("%d of %d solver tests passed" % (len(TESTS) - bad, len(TESTS)))
    raise SystemExit(1 if bad else 0)
