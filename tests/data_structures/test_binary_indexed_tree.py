from bisect import bisect_left, bisect_right, insort
import random
import unittest

from data_structures.binary_indexed_tree import BIT
from data_structures.binary_indexed_tree import BITAddRange
from data_structures.binary_indexed_tree import BITSortedMultiset


class TestBinaryIndexedTree(unittest.TestCase):
    def test_bit(self):
        bit = BIT(5)
        for i, x in enumerate([3, 1, 4, 1, 5]):
            bit.add(i, x)
        self.assertEqual(bit.sum(1, 4), 6)
        self.assertEqual(bit.get(2), 4)
        bit.set(2, 9)
        self.assertEqual(bit.sum(0, 5), 19)

    def test_add_range(self):
        bit = BITAddRange(5)
        bit.add(1, 4, 2)
        bit.add(2, 5, 3)
        self.assertEqual([bit.get(i) for i in range(5)], [0, 2, 5, 5, 3])

    def test_sorted_multiset(self):
        multiset = BITSortedMultiset(5)
        for x in [3, 1, 3, 5]:
            multiset.add(x)
        self.assertEqual(str(multiset), '[1, 3, 3, 5]')
        self.assertEqual([multiset[i] for i in range(4)], [1, 3, 3, 5])
        multiset.discard(3)
        self.assertEqual(str(multiset), '[1, 3, 5]')

    def test_sorted_multiset_indices(self):
        multiset = BITSortedMultiset(5)
        values = [0, 1, 3, 3, 5]
        for x in values:
            multiset.add(x)
        for i, x in enumerate(values):
            self.assertEqual(multiset[i], x)
            self.assertEqual(multiset[i - len(values)], x)
        self.assertIsNone(multiset[len(values)])
        self.assertIsNone(multiset[-len(values) - 1])
        for x in range(-1, 8):
            self.assertEqual(multiset.index(x), bisect_left(values, x))
            self.assertEqual(multiset.index_right(x), bisect_right(values, x))

    def test_sorted_multiset_pop_and_extrema(self):
        multiset = BITSortedMultiset(5)
        for x in [0, 1, 3, 3, 5]:
            multiset.add(x)
        self.assertEqual(multiset.min(), 0)
        self.assertEqual(multiset.max(), 5)
        self.assertEqual(multiset.pop(), 5)
        self.assertEqual(multiset.pop(0), 0)
        self.assertEqual(multiset.pop(-2), 3)
        self.assertEqual(multiset.pop(1), 3)
        self.assertEqual(multiset.pop(), 1)
        self.assertEqual(len(multiset), 0)
        multiset.add(5)
        self.assertEqual(multiset.min(), 5)
        self.assertEqual(multiset.max(), 5)

    def test_sorted_multiset_invalid_pop(self):
        multiset = BITSortedMultiset(5)
        for method in (multiset.pop, multiset.min, multiset.max):
            with self.assertRaises(IndexError):
                method()
        self.assertIsNone(multiset[0])
        self.assertIsNone(multiset[-1])
        multiset.add(3)
        for i in (1, -2):
            with self.assertRaises(IndexError):
                multiset.pop(i)
        self.assertEqual(len(multiset), 1)
        self.assertEqual(multiset[0], 3)

    def test_sorted_multiset_random_operations(self):
        rng = random.Random(20261224)
        for max_ in (0, 1, 2, 3, 7, 8, 15, 16):
            with self.subTest(max_=max_):
                multiset = BITSortedMultiset(max_)
                values = []
                for _ in range(300):
                    x = rng.randrange(max_ + 1)
                    operation = rng.randrange(3)
                    if operation == 0:
                        multiset.add(x)
                        insort(values, x)
                    elif operation == 1:
                        multiset.discard(x)
                        if x in values:
                            values.remove(x)
                    elif values:
                        i = rng.randrange(-len(values), len(values))
                        self.assertEqual(multiset.pop(i), values.pop(i))
                    self.assertEqual(len(multiset), len(values))
                    self.assertEqual([multiset[i] for i in range(len(values))], values)
                    self.assertEqual(x in multiset, x in values)
                    for query in (-1, 0, x, max_, max_ + 1):
                        self.assertEqual(multiset.index(query), bisect_left(values, query))
                        self.assertEqual(multiset.index_right(query), bisect_right(values, query))
                    if values:
                        self.assertEqual(multiset.min(), values[0])
                        self.assertEqual(multiset.max(), values[-1])

    def test_sorted_multiset_rejects_negative_value(self):
        multiset = BITSortedMultiset(5)
        with self.assertRaises(AssertionError):
            multiset.add(-1)
        with self.assertRaises(AssertionError):
            -1 in multiset
        with self.assertRaises(AssertionError):
            multiset.discard(-1)


if __name__ == '__main__':
    unittest.main()
