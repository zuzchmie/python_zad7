import unittest
from fracs import Frac

class TestFrac(unittest.TestCase):

    def test_str(self):
        self.assertEqual(str(Frac(3, 4)), "3/4")
        self.assertEqual(str(Frac(5)), "5")

    def test_repr(self):
        self.assertEqual(repr(Frac(3, 4)), "Frac(3, 4)")

    def test_equality(self):
        self.assertTrue(Frac(1, 2) == Frac(2, 4))
        self.assertTrue(Frac(1, 2) == 0.5)

    def test_add(self):
        self.assertEqual(Frac(1, 2) + Frac(1, 3), Frac(5, 6))
        self.assertEqual(Frac(1, 2) + 1, Frac(3, 2))
        self.assertEqual(1 + Frac(1, 2), Frac(3, 2))
        self.assertEqual(Frac(1, 2) + 0.5, Frac(1))

    def test_sub(self):
        self.assertEqual(Frac(1, 2) - Frac(1, 3), Frac(1, 6))
        self.assertEqual(1 - Frac(1, 2), Frac(1, 2))

    def test_mul(self):
        self.assertEqual(Frac(2, 3) * Frac(3, 4), Frac(1, 2))
        self.assertEqual(Frac(2, 3) * 3, Frac(2))

    def test_div(self):
        self.assertEqual(Frac(1, 2) / Frac(1, 4), Frac(2))
        self.assertEqual(1 / Frac(1, 2), Frac(2))

    def test_neg(self):
        self.assertEqual(-Frac(3, 4), Frac(-3, 4))

    def test_invert(self):
        self.assertEqual(~Frac(3, 4), Frac(4, 3))

    def test_float(self):
        self.assertAlmostEqual(float(Frac(1, 2)), 0.5)

    def test_zero_denominator(self):
        with self.assertRaises(ValueError):
            Frac(1, 0)

    def test_div_by_zero(self):
        with self.assertRaises(ValueError):
            Frac(1, 2) / Frac(0)

if __name__ == "__main__":
    unittest.main()
