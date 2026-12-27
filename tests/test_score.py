import unittest

from score import average


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


if __name__ == "__main__":
    unittest.main()
