import unittest
from my_math import abs, pow, sqrt, floor, is_prime

class TestMyMath(unittest.TestCase):

    # ----- abs -----
    def test_abs_basic(self):
        self.assertAlmostEqual(abs(-5), 5.0)
        self.assertAlmostEqual(abs(5), 5.0)
        self.assertAlmostEqual(abs(0), 0.0)
        self.assertAlmostEqual(abs(-3.7), 3.7)

    def test_abs_bad_inputs(self):
        self.assertFalse(abs("hello"))
        self.assertFalse(abs(None))
        self.assertFalse(abs([1, 2]))

    def test_abs_relation(self):
        self.assertEqual(abs(-10), abs(10))
        self.assertEqual(abs(-0.5), abs(0.5))


    # ----- pow -----
    def test_pow_basic(self):
        self.assertAlmostEqual(pow(2, 3), 8.0)
        self.assertAlmostEqual(pow(5, 0), 1.0)
        self.assertAlmostEqual(pow(9, 0.5), 3.0)
        self.assertAlmostEqual(pow(2, -1), 0.5)

    def test_pow_bad_inputs(self):
        self.assertFalse(pow("a", 2))
        self.assertFalse(pow(2, "b"))
        self.assertFalse(pow(None, None))

    def test_pow_relation(self):
        self.assertAlmostEqual(pow(2, 3), pow(2, 2) * pow(2, 1))
        self.assertAlmostEqual(pow(3, 4), pow(3, 2) * pow(3, 2))


    # ----- sqrt -----
    def test_sqrt_basic(self):
        self.assertAlmostEqual(sqrt(4),   2.0,  delta=0.02)
        self.assertAlmostEqual(sqrt(9),   3.0,  delta=0.02)
        self.assertAlmostEqual(sqrt(2),   1.41, delta=0.02)
        self.assertAlmostEqual(sqrt(0),   0.0,  delta=0.02)

    def test_sqrt_negatives(self):
        # your sqrt flips negatives to positive before computing
        self.assertAlmostEqual(sqrt(-4), 2.0, delta=0.02)
        self.assertAlmostEqual(sqrt(-9), 3.0, delta=0.02)

    def test_sqrt_bad_inputs(self):
        self.assertFalse(sqrt("hello"))
        self.assertFalse(sqrt(None))

    def test_sqrt_relation(self):
        self.assertAlmostEqual(sqrt(4) * sqrt(4), 4.0, delta=0.05)
        self.assertAlmostEqual(sqrt(9) * sqrt(9), 9.0, delta=0.05)


    # ----- floor -----
    def test_floor_basic(self):
        self.assertEqual(floor(3.7),  3)
        self.assertEqual(floor(3.0),  3)
        self.assertEqual(floor(0),    0)
        self.assertEqual(floor(-2.7), -3)
        self.assertEqual(floor(-2.0), -2)

    def test_floor_bad_inputs(self):
        self.assertFalse(floor("hello"))
        self.assertFalse(floor(None))
        self.assertFalse(floor([1, 2]))

    def test_floor_relation(self):
        self.assertTrue(floor(3.7) <= 3.7)
        self.assertTrue(floor(-1.1) <= -1.1)
        self.assertTrue(floor(5.0) <= 5.0)

    # ----- is_prime -----
    def test_is_prime_basic(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(13))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(9))

    def test_is_prime_bad_inputs(self):
        self.assertFalse(is_prime(3.5))
        self.assertFalse(is_prime("hello"))
        self.assertFalse(is_prime(None))

    def test_is_prime_negatives_and_zero(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(-7))
        self.assertFalse(is_prime(-1))

    def test_is_prime_relation(self):
        # all even numbers > 2 are not prime
        self.assertFalse(is_prime(8))
        self.assertFalse(is_prime(100))
        # known primes
        self.assertTrue(is_prime(11))
        self.assertTrue(is_prime(17))
if __name__ == "__main__":
    unittest.main(verbosity=2)