import unittest

from score import average, describe


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class DescribeTest(unittest.TestCase):
    def test_adds_thousands_separator(self):
        self.assertEqual(describe(1234), "1,234점")
        self.assertEqual(describe(1234567), "1,234,567점")

    def test_no_separator_below_thousand(self):
        self.assertEqual(describe(999), "999점")


if __name__ == "__main__":
    unittest.main()
