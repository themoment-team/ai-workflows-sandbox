import unittest

from score import average, lowest


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class LowestTest(unittest.TestCase):
    def test_lowest(self):
        self.assertEqual(lowest([90, 80, 100]), 80)

    def test_empty_scores(self):
        with self.assertRaises(ValueError):
            lowest([])


if __name__ == "__main__":
    unittest.main()
