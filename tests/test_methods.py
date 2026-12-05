import itertools
import random
import unittest

from gisclassify import (class_counts, compare, equal_interval,
                         geometric_progression, gvf, natural_breaks,
                         quantile, recommend, standard_deviation)

DATA = [6, 15, 30, 66, 105]


class MethodTests(unittest.TestCase):
    def test_equal_interval(self):
        self.assertEqual(equal_interval(DATA, 3), [39, 72, 105])

    def test_quantile(self):
        self.assertEqual(quantile(range(1, 11), 5), [2, 4, 6, 8, 10])

    def test_geometric_progression_has_constant_ratio(self):
        self.assertEqual([round(b) for b in geometric_progression([1, 1000], 3)],
                         [10, 100, 1000])

    def test_geometric_progression_rejects_zero(self):
        with self.assertRaises(ValueError):
            geometric_progression([0, 1, 2], 2)

    def test_natural_breaks_matches_brute_force(self):
        random.seed(1)
        for _ in range(50):
            data = sorted(random.sample(range(1000), 9))
            best = max(gvf(data, [data[i - 1], data[j - 1], data[-1]])
                       for i, j in itertools.combinations(range(1, 9), 2))
            self.assertAlmostEqual(gvf(data, natural_breaks(data, 3)), best)

    def test_standard_deviation_ends_at_max(self):
        self.assertEqual(standard_deviation(DATA)[-1], 105)

    def test_counts_cover_all_values(self):
        for result in compare(DATA, 3).values():
            self.assertEqual(sum(result["counts"]), len(DATA))

    def test_ties_reduce_class_count(self):
        data = [1, 1, 1, 1, 2]
        self.assertEqual(natural_breaks(data, 5), [1, 2])
        self.assertEqual(class_counts(data, quantile(data, 4)), [4, 1])

    def test_recommend_dominant_value(self):
        self.assertEqual(recommend([0] * 20 + list(range(1, 10)))[0], "manual")


if __name__ == "__main__":
    unittest.main()
