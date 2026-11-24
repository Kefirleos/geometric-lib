import unittest
from math import pi

import circle
import rectangle
import sphere
import square
import triangle


class GeometryTestCase(unittest.TestCase):
    def test_circle_area(self):
        self.assertAlmostEqual(circle.area(3), 9 * pi)

    def test_circle_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * pi)

    def test_square_area(self):
        self.assertEqual(square.area(3), 9)

    def test_square_perimeter(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_rectangle_area(self):
        self.assertEqual(rectangle.area(3, 5), 15)

    def test_rectangle_area_with_zero_side(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_rectangle_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_triangle_area_with_integer_result(self):
        result = triangle.area(4, 5)
        self.assertEqual(result, 10)
        self.assertIs(type(result), int)

    def test_triangle_area_with_fractional_result(self):
        result = triangle.area(3, 3)
        self.assertEqual(result, 4.5)
        self.assertIs(type(result), float)

    def test_triangle_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_sphere_area(self):
        self.assertAlmostEqual(sphere.area(2), 16 * pi)

    def test_sphere_volume(self):
        self.assertAlmostEqual(sphere.volume(2), 32 * pi / 3)