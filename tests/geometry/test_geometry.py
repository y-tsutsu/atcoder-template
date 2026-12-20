import math
import unittest
from fractions import Fraction

from geometry.geometry import Line
from geometry.geometry import SortableVec
from geometry.geometry import calc_distance
from geometry.geometry import calc_distance_squared
from geometry.geometry import calc_intersection_point
from geometry.geometry import calc_triangle_area
from geometry.geometry import calc_triangle_area_origin
from geometry.geometry import intersect
from geometry.geometry import is_collinear
from geometry.geometry import rotate
from geometry.geometry import rotate_origin
from geometry.geometry import segment_intersection


class TestGeometry(unittest.TestCase):
    def test_collinear_and_area(self):
        self.assertTrue(is_collinear((0, 0), (1, 2), (2, 4)))
        self.assertFalse(is_collinear((0, 0), (1, 2), (2, 5)))
        self.assertEqual(calc_triangle_area((0, 0), (4, 0), (0, 3)), 6)
        self.assertEqual(calc_triangle_area_origin((4, 0), (0, 3)), 6)

    def test_rotate(self):
        x, y = rotate_origin(1, 0, math.pi / 2)
        self.assertAlmostEqual(x, 0)
        self.assertAlmostEqual(y, 1)
        x, y = rotate(2, 1, 1, 1, math.pi / 2)
        self.assertAlmostEqual(x, 1)
        self.assertAlmostEqual(y, 2)

    def test_sortable_vec(self):
        xy = [(0, -1), (-1, 0), (1, -1), (0, 1), (1, 0), (-1, 1), (1, 1), (-1, -1)]
        vectors = sorted(SortableVec(x, y) for x, y in xy)
        self.assertEqual(
            [(v.x, v.y) for v in vectors],
            [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)],
        )

    def test_sortable_vec_same_direction(self):
        self.assertEqual(SortableVec(1, 2), SortableVec(2, 4))
        self.assertNotEqual(SortableVec(1, 2), SortableVec(-1, -2))
        self.assertEqual(SortableVec(1, 0).get_quadrant(), 0)
        self.assertEqual(SortableVec(-1, 0).get_quadrant(), 1)
        with self.assertRaises(AssertionError):
            SortableVec(0, 0)

    def test_standard_form_of_line(self):
        self.assertEqual(Line(0, 1, 2, 1), Line(5, 1, 8, 1))
        self.assertEqual(Line(2, 0, 2, 3), Line(2, -5, 2, 10))
        with self.assertRaises(AssertionError):
            Line(1, 1, 1, 1)

    def test_line_relationships(self):
        line = Line(0, 0, 2, 2)
        parallel = Line(0, 1, 2, 3)
        perpendicular = Line(0, 2, 2, 0)
        self.assertTrue(line.contains(3, 3))
        self.assertFalse(line.contains(3, 4))
        self.assertTrue(line.is_parallel(parallel))
        self.assertFalse(line.is_parallel(perpendicular))
        self.assertTrue(line.is_perpendicular(perpendicular))
        self.assertFalse(line.is_perpendicular(parallel))

    def test_line_intersection(self):
        line1 = Line(0, 0, 2, 2)
        line2 = Line(0, 2, 2, 0)
        x, y = line1.intersection(line2)
        self.assertAlmostEqual(x, 1)
        self.assertAlmostEqual(y, 1)
        self.assertIsNone(line1.intersection(Line(0, 1, 2, 3)))
        intersection = line1.intersection(Line(3, 3, 4, 4))
        self.assertIsInstance(intersection, Line)
        self.assertEqual(intersection, line1)

    def test_perpendicular_line(self):
        line = Line(0, 0, 2, 0)
        perpendicular = line.perpendicular(3, 4)
        self.assertTrue(perpendicular.contains(3, 4))
        self.assertTrue(line.is_perpendicular(perpendicular))
        self.assertEqual(perpendicular, Line(3, 0, 3, 10))

    def test_line_distance_and_projection(self):
        line = Line(0, 0, 2, 2)
        self.assertAlmostEqual(line.distance(0, 1), math.sqrt(0.5))
        x, y = line.projection(0, 2)
        self.assertAlmostEqual(x, 1)
        self.assertAlmostEqual(y, 1)

    def test_distance_to_segment(self):
        self.assertEqual(calc_distance(5, 3, 0, 0, 10, 0), 3)
        self.assertEqual(calc_distance(3, 5, 0, 0, 0, 10), 3)
        self.assertEqual(calc_distance(-3, 4, 0, 0, 10, 0), 5)
        self.assertEqual(calc_distance(3, 4, 0, 0, 0, 0), 5)
        self.assertAlmostEqual(calc_distance(0, 1, 0, 0, 2, 2), math.sqrt(0.5))

    def test_line_distance_squared(self):
        cases = [
            ((0, 0, 2, 2), (0, 1), Fraction(1, 2)),
            ((0, 3, 2, 3), (0, 0), Fraction(9)),
            ((2, 0, 2, 3), (-1, 0), Fraction(9)),
            ((0, 0, 2, 2), (3, 3), Fraction(0)),
            ((1, 3, 3, 1), (0, 0), Fraction(8)),
        ]
        for endpoints, point, expected in cases:
            with self.subTest(endpoints=endpoints, point=point):
                result = Line(*endpoints).distance_squared(*point)
                self.assertIsInstance(result, Fraction)
                self.assertEqual(result, expected)

    def test_distance_squared_to_segment(self):
        cases = [
            ((5, 3, 0, 0, 10, 0), Fraction(9)),
            ((3, 5, 0, 0, 0, 10), Fraction(9)),
            ((-3, 4, 0, 0, 10, 0), Fraction(25)),
            ((13, 4, 0, 0, 10, 0), Fraction(25)),
            ((0, 3, 0, 0, 10, 0), Fraction(9)),
            ((3, 4, 0, 0, 0, 0), Fraction(25)),
            ((0, 1, 0, 0, 2, 2), Fraction(1, 2)),
            ((1, 1, 0, 0, 2, 2), Fraction(0)),
            ((0, 0, 1, 3, 3, 1), Fraction(8)),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                result = calc_distance_squared(*args)
                self.assertIsInstance(result, Fraction)
                self.assertEqual(result, expected)
                px, py, ax, ay, bx, by = args
                self.assertEqual(calc_distance_squared(px, py, bx, by, ax, ay), result)
                self.assertAlmostEqual(calc_distance(*args) ** 2, float(result))

    def test_distance_squared_large_near_boundary(self):
        radius = 500000000
        expected = Fraction(radius ** 4, radius ** 2 + 1)
        line = Line(radius, 0, radius - 1, radius)
        self.assertEqual(line.distance_squared(0, 0), expected)
        result = calc_distance_squared(0, 0, radius, 0, radius - 1, radius)
        self.assertEqual(result, expected)
        self.assertLess(result, radius ** 2)
        self.assertEqual(float(result), float(radius ** 2))

    def test_intersection_point(self):
        x, y = calc_intersection_point(5, 3, 0, 0, 10, 0)
        self.assertAlmostEqual(x, 5)
        self.assertAlmostEqual(y, 0)

    def test_segment_intersection(self):
        self.assertTrue(intersect(0, 0, 2, 2, 0, 2, 2, 0))
        self.assertTrue(intersect(0, 0, 2, 0, 2, 0, 3, 1))
        self.assertTrue(intersect(0, 0, 3, 0, 1, 0, 4, 0))
        self.assertFalse(intersect(0, 0, 1, 0, 2, 0, 3, 0))
        self.assertTrue(intersect(0, 1, 0, 1, 0, 0, 0, 2))
        self.assertFalse(intersect(0, 3, 0, 3, 0, 0, 0, 2))

    def test_segment_intersection_point(self):
        self.assertEqual(segment_intersection(0, 0, 2, 2, 0, 2, 2, 0), (1.0, 1.0))
        self.assertEqual(segment_intersection(0, 0, 1, 0, 1, 0, 2, 1), (1.0, 0.0))
        self.assertEqual(segment_intersection(0, 0, 3, 0, 1, 0, 4, 0), ((1.0, 0.0), (3.0, 0.0)))
        self.assertEqual(segment_intersection(0, 0, 3, 3, 1, 1, 2, 2), ((1.0, 1.0), (2.0, 2.0)))
        self.assertEqual(segment_intersection(1, 1, 1, 1, 0, 0, 2, 2), (1.0, 1.0))
        self.assertIsNone(segment_intersection(0, 0, 1, 0, 2, 0, 3, 0))


if __name__ == '__main__':
    unittest.main()
