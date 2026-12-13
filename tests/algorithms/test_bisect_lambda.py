import random
import unittest
from fractions import Fraction
from math import floor

from algorithms.bisect_lambda import bisect_ng_ok
from algorithms.bisect_lambda import bisect_ok_ng
from algorithms.bisect_lambda import kth_smallest
from algorithms.bisect_lambda import kth_smallest_floor


class TestBisectLambda(unittest.TestCase):
    def test_bisect_ng_ok(self):
        self.assertEqual(bisect_ng_ok(0, 10, lambda x: x >= 4), 4)
        self.assertEqual(bisect_ng_ok(0, 10, lambda x: True), 0)
        self.assertEqual(bisect_ng_ok(0, 10, lambda x: False), 11)

    def test_bisect_ok_ng(self):
        self.assertEqual(bisect_ok_ng(0, 10, lambda x: x <= 6), 6)
        self.assertEqual(bisect_ok_ng(0, 10, lambda x: True), 10)
        self.assertEqual(bisect_ok_ng(0, 10, lambda x: False), -1)

    def test_random_boundary(self):
        random.seed(0)
        for _ in range(100):
            boundary = random.randrange(-20, 21)
            self.assertEqual(bisect_ng_ok(-20, 20, lambda x: x >= boundary), boundary)
            self.assertEqual(bisect_ok_ng(-20, 20, lambda x: x <= boundary), boundary)

    def test_kth_smallest(self):
        a = [-3, -3, 0, 2, 5]

        def check(k):
            return lambda x: sum(v <= x for v in a) >= k

        for k, value in enumerate(a, start=1):
            self.assertEqual(kth_smallest(-3, 5, k, check), value)
        self.assertEqual(kth_smallest(5, 5, 1, lambda k: lambda x: int(5 <= x) >= k), 5)

    def test_kth_smallest_floor(self):
        for a in ([2, 2, 2], [1, Fraction(3, 2), 2, 2, Fraction(5, 2), 3],
                  [Fraction(-5, 2), -2, Fraction(-1, 2), 0], [5]):
            def check(k):
                return lambda x: sum(v < x for v in a) < k

            for k, value in enumerate(a, start=1):
                self.assertEqual(kth_smallest_floor(floor(a[0]), floor(a[-1]), k, check), floor(value))

    def test_kth_smallest_floor_random(self):
        rng = random.Random(1)
        for _ in range(100):
            a = sorted(Fraction(rng.randrange(-30, 31), rng.randrange(1, 6))
                       for _ in range(rng.randrange(1, 20)))
            def check(k):
                return lambda x: sum(v < x for v in a) < k

            for k, value in enumerate(a, start=1):
                self.assertEqual(kth_smallest_floor(-30, 30, k, check), floor(value))


if __name__ == '__main__':
    unittest.main()
