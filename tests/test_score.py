import unittest

from score import average, rank, top


class AverageTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([80, 90, 100]), 90)


class TopTest(unittest.TestCase):
    def test_highest_three(self):
        self.assertEqual(top([50, 100, 80, 90]), [100, 90, 80])

    def test_preserves_order(self):
        scores = [50, 100, 80, 90]
        top(scores)
        self.assertEqual(scores, [50, 100, 80, 90])

    def test_count(self):
        self.assertEqual(top([50, 100, 80, 90], count=2), [100, 90])


class RankTest(unittest.TestCase):
    def test_highest_and_lowest(self):
        scores = [50, 80, 100]
        self.assertEqual(rank(scores, 100), 1)
        self.assertEqual(rank(scores, 50), 3)

    def test_ties(self):
        scores = [100, 100, 90]
        self.assertEqual(rank(scores, 100), 1)
        self.assertEqual(rank(scores, 90), 3)

    def test_missing_score(self):
        with self.assertRaises(ValueError):
            rank([50, 80, 100], 90)


if __name__ == "__main__":
    unittest.main()
