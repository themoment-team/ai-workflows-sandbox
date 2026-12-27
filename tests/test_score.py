import unittest

from score import average, passed


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class PassedTest(unittest.TestCase):
    def test_average_at_minimum(self):
        self.assertIs(passed([50, 70]), True)

    def test_average_above_minimum(self):
        self.assertIs(passed([50, 80]), True)

    def test_average_below_minimum(self):
        self.assertIs(passed([50, 69]), False)

    def test_custom_minimum(self):
        self.assertIs(passed([60, 80], minimum=75), False)

    def test_custom_minimum_at_boundary(self):
        self.assertIs(passed([60, 80], minimum=70), True)

    def test_empty_scores(self):
        self.assertIs(passed([]), False)


if __name__ == "__main__":
    unittest.main()
