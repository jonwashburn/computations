"""Basis, signs and dynamics in the N=3 window."""

from decimal import Decimal as D, getcontext, setcontext
import unittest

import physics
import window as w


class Window(unittest.TestCase):
    def setUp(self):
        self.addCleanup(setcontext, getcontext().copy())
        getcontext().prec = w.PREC
        self.args = w.parameters()
        self.g, self.k, self.c, _, _ = self.args
        self.a = self.c[1]

    def test_input_scales(self):
        reference = physics.example()
        for value, key in ((self.g, "g"), (self.k, "k"), (self.a, "a")):
            self.assertLess(abs(value/reference[key]-1), D("1e-37"))

    def test_charge_spin_and_caps(self):
        for start, dimension, twice_j, edges in ((w.I0, 39, 0, 92), (w.A0, 24, 1, 48),
                                                (w.X, 62, 3, 160)):
            basis = w.labels(start)
            self.assertEqual(len(set(basis)), dimension)
            for s, p, u, b in basis:
                self.assertEqual(len(s), len(start[0]))
                self.assertIn(p, range(4))
                self.assertIn(u, range(4))
                self.assertIn(b, range(2 if start == w.X else 1))
                r = w.FILLED
                delta = sum(2*j+1 for j in s-r)-sum(2*j+1 for j in r-s)
                self.assertEqual(delta + 2*(p-u+b), twice_j)
            h = w.matrix(start, basis, *self.args)
            self.assertEqual(sum(bool(v) for i, row in enumerate(h)
                                 for j, v in enumerate(row) if i != j), 2*edges)

    def test_vacancies_both_directions_and_switch(self):
        basis = w.labels(w.X)
        h = w.matrix(w.X, basis, *self.args)
        x, y = basis.index(w.X), basis.index(w.Y)
        self.assertEqual(sum(bool(v) for v in h[x]), 3)
        for source, target, j in ((-1, 0, 0), (2, 3, 3)):
            i = basis.index(((w.X[0]-{source}) | {target}, 0, 1, 0))
            self.assertEqual(h[i][x], self.c[j])
            self.assertEqual(h[x][i], self.c[j])
            self.assertGreater(h[i][i], D(1_000_000))
        occupied = (w.Y[0]-{2}) | {1}
        pair = basis.index((occupied, 2, 0, 0))
        fired = basis.index((occupied, 1, 0, 1))
        self.assertEqual(h[y][pair], D(2).sqrt()*self.c[2])
        self.assertEqual(h[fired][pair], D(2).sqrt()*self.a)
        self.assertEqual(h[pair][fired], h[fired][pair])

    def test_missing_state_and_wrong_sign(self):
        basis = w.labels(w.X)
        with self.assertRaises(ValueError):
            w.matrix(w.X, [label for label in basis if label != w.Z], *self.args)
        self.c[0] *= -1
        with self.assertRaises(ValueError):
            w.matrix(w.X, basis, *self.args)

    def test_resonant_compression_and_phase(self):
        basis = w.labels(w.X)
        h = w.matrix(w.X, basis, *self.args)
        ids = [basis.index(label) for label in (w.X, w.Y, w.Z)]
        sub = [[h[i][j] for j in ids] for i in ids]
        values, vectors, _, _, _ = w.jacobi(sub)
        duration = physics.PI/(D(2).sqrt()*self.a)
        alternate, _ = w.double_angle(sub, 0, duration)
        half, inv = D("0.5"), 1/D(2).sqrt()
        expected = (([half, 0, -half], [0, -inv, 0]), ([0, 0, -1], [0, 0, 0]))
        for t, target, test in zip([duration/2, duration], expected, alternate):
            state = w.propagate(values, vectors, 0, t)
            self.assertLess(w.distance(state, target), D("1e-26"))
            self.assertLess(w.distance(test, target), D("1e-26"))
        sub[2][1] *= -1
        with self.assertRaises(ValueError):
            w.jacobi(sub)

    def test_work_sign(self):
        basis = w.labels(w.X)
        h = w.matrix(w.X, basis, *self.args)
        x, y, z = (basis.index(label) for label in (w.X, w.Y, w.Z))
        for sign in (-1, 1):
            real, imag = [D(0)]*len(h), [D(0)]*len(h)
            # Connected energy g+k, with opposite x and z amplitudes.
            real[x], real[y], real[z] = D("-0.5"), sign/D(2).sqrt(), D("0.5")
            events, _ = w.observations(h, basis, (real, imag), self.k)
            self.assertEqual(events["P_receiver"], D("0.25"))
            expected = -sign*self.a/(D(2).sqrt()*self.k)
            self.assertLess(abs(events["W_over_k"]-expected), D("1e-40"))
