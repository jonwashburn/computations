"""Sensitivity of the direct current integration to the printed conventions."""

import unittest
from unittest.mock import patch

import spinor


class Spinor(unittest.TestCase):
    def test_direct_current(self):
        result = spinor.diagnostic()
        self.assertEqual(result["a_eV_8g"], "0.00028307622")
        values = result["links"]
        self.assertEqual(set(values), set(range(-3, 6)))
        self.assertLess(abs(values[-1]/values[1] - 1), 5e-11)
        self.assertGreaterEqual(values[0]/spinor.SIGMA, 1 - 3*spinor.ALPHA**2)
        self.assertLessEqual(values[2], spinor.SIGMA * spinor.ALPHA**2)
        self.assertLess(result["max_link_mesh_relative"], 5e-11)
        self.assertEqual(values, spinor.links(fine=True))

    def test_azimuth_orientation(self):
        # Reversing every azimuth preserves the integrated allowed links.
        # It changes the observed winding of the individual components.
        original = spinor.orbital
        with patch.object(spinor, "orbital", lambda j, u, p: original(j, u, -p)):
            with self.assertRaisesRegex(ArithmeticError, "spinor discrepancy"):
                spinor._integrate.__wrapped__(False)

    def test_wave_direction(self):
        # The full integral alone is insensitive to reversal of the wave.
        with patch.object(spinor, "K", -spinor.K):
            with self.assertRaisesRegex(ArithmeticError, "forward-wave phase"):
                spinor._integrate.__wrapped__(False)

    def test_orbital_sign(self):
        original = spinor.orbital

        def wrong(j, u, p):
            v = original(j, u, p)
            return tuple(-z for z in v) if j == 3 else v

        with patch.object(spinor, "orbital", wrong):
            with self.assertRaises(ArithmeticError):
                spinor._integrate.__wrapped__(False)

    def test_norm_factor(self):
        original = spinor.norm_reference
        with patch.object(spinor, "norm_reference", lambda n: original(n)/2):
            with self.assertRaisesRegex(ArithmeticError, "spinor discrepancy"):
                spinor._integrate.__wrapped__(False)
