import unittest

from score import average, grade


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class GradeTest(unittest.TestCase):
    def test_grade_boundaries(self):
        for score, expected in (
            (0, "C"), (79.5, "C"), (80, "B"),
            (89.5, "B"), (90, "A"), (100, "A"),
        ):
            with self.subTest(score=score):
                self.assertEqual(grade(score), expected)

    def test_out_of_range(self):
        for score in (-1, 101):
            with self.subTest(score=score):
                with self.assertRaises(ValueError):
                    grade(score)


if __name__ == "__main__":
    unittest.main()
