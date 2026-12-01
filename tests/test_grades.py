"""Unit tests for grade calculation.

Thresholds: A >= 90, B >= 80, C >= 70, D >= 60, F < 60 (marks 0-100).
"""
import unittest

from services import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    def test_normal_values(self):
        self.assertEqual(calculate_grade(95), "B")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(30), "F")

    def test_boundary_values(self):
        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89.9), "B")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(79.9), "C")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59.9), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)
        with self.assertRaises(ValueError):
            calculate_grade(100.1)
        with self.assertRaises(TypeError):
            calculate_grade("90")
        with self.assertRaises(TypeError):
            calculate_grade(None)


if __name__ == "__main__":
    unittest.main()