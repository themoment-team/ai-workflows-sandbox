import unittest

from score import average


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)

    def test_empty_list(self):
        result = average([])
        self.assertEqual(result, 0.0)
        self.assertIsInstance(result, float)


if __name__ == "__main__":
    unittest.main()
