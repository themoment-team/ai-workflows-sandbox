import unittest

from score import average, highest


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class HighestTest(unittest.TestCase):
    def test_highest(self):
        self.assertEqual(highest([80, 100, 90]), 100)

    def test_empty_scores(self):
        with self.assertRaises(ValueError):
            highest([])


if __name__ == "__main__":
    unittest.main()
