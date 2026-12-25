import unittest
from main import q_sorting


class Task1(unittest.TestCase):
    def test_example(self):
        result = q_sorting([1, 2, 2, 5], [0, 2, 3, 5, 8])
        self.assertEqual(result, [0, 3, 3, 4, 4])

    def test_after_equal_values(self):
        self.assertEqual(q_sorting([2, 2, 2], [2]), [3])

    def test_single_value(self):
        self.assertEqual(q_sorting([4], [3, 4, 5]), [0, 1, 1])

    def test_negative_values(self):
        self.assertEqual(q_sorting([-5, -2, -2, 0], [-3, -2, -6]), [1, 3, 0])

    def test_independent_queries(self):
        values = [1, 4, 7]
        result = q_sorting(values, [6, 2, 6])
        self.assertEqual(result, [2, 1, 2])
        self.assertEqual(values, [1, 4, 7])


if __name__ == "__main__":
    unittest.main()
