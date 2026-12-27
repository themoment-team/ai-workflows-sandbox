import unittest

from score import average, median


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class MedianTest(unittest.TestCase):
    def test_odd_count(self):
        self.assertEqual(median([100, 70, 80]), 80)

    def test_even_count(self):
        self.assertEqual(median([100, 70, 85, 80]), 82.5)

    def test_single_score(self):
        self.assertEqual(median([90]), 90)

    def test_does_not_change_input(self):
        scores = [100, 70, 80]
        median(scores)
        self.assertEqual(scores, [100, 70, 80])

    def test_empty(self):
        with self.assertRaises(ValueError) as caught:
            median([])
        # 하위 클래스인 StatisticsError가 그대로 새어 나오지 않는지 확인한다.
        self.assertIs(type(caught.exception), ValueError)


if __name__ == "__main__":
    unittest.main()
