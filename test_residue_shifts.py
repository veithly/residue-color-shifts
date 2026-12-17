from itertools import product
from random import Random
import unittest

from residue_shifts import multipliers


def naive(labels):
    p = len(labels)
    return [a for a in range(1, p)
            if all(labels[i] == labels[a * i % p] for i in range(p))]


class Tests(unittest.TestCase):
    def test_bad_lengths(self):
        for n in (0, 1, 4, 6, 8, 9, 25, 49, 121, 561):
            with self.assertRaises(ValueError):
                multipliers([0] * n)

    def test_binary(self):
        for p in (2, 3, 5, 7, 11, 13):
            for word in product(range(2), repeat=p - 1):
                data = (17,) + word
                self.assertEqual(multipliers(data), naive(data))

    def test_long_border_not_a_period(self):
        self.assertEqual(multipliers([0, 4, 5, 2, 2, 4, 4]),
                         naive([0, 4, 5, 2, 2, 4, 4]))

    def test_subgroups(self):
        for p in (2, 3, 7, 13, 43, 97, 127, 257):
            for d in range(1, p):
                if (p - 1) % d == 0:
                    data = [pow(i, d, p) for i in range(p)]
                    ans = multipliers(data)
                    self.assertEqual(len(ans), d)
                    self.assertEqual(ans, naive(data))

    def test_mixed_integer_labels(self):
        rng = Random(187)
        for p in (2, 3, 5, 7, 11, 17, 19, 31, 47, 73, 83, 113):
            for _ in range(100):
                data = [rng.choice((-10**99, 0, p, p * 2)) for _ in range(p)]
                self.assertEqual(multipliers(data), naive(data))

    def test_zero_fixed(self):
        for z in (1, 4, -10**100):
            self.assertEqual(multipliers([z] + [0] * 6), list(range(1, 7)))
            self.assertEqual(multipliers([z, 1, 2, 3, 4, 5, 6]), [1])


if __name__ == "__main__":
    unittest.main()
