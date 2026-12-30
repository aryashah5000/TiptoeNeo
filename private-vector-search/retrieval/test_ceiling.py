import unittest

import numpy as np

from ceiling import best_partition


class CeilingTests(unittest.TestCase):
    def test_hand_counted_split(self):
        # Partitions of the five neighbors are 2, 1, 2, 0, 2.
        groups = np.array([1, 2, 0, 2, 2])
        self.assertEqual(best_partition(groups, np.array([1, 0, 3, 2, 4])), (2, 3 / 5))

    def test_tied_maximum_uses_smallest_partition(self):
        groups = np.array([2, 1, 2, 1, 0])
        self.assertEqual(best_partition(groups, np.arange(5)), (1, 2 / 5))

    def test_repeated_neighbor_would_inflate_coverage(self):
        with self.assertRaises(ValueError):
            best_partition(np.array([0, 1]), np.array([0, 0]))

    def test_oracle_coverage_is_independent_of_judged_hit(self):
        from ceiling import evaluate
        # Top 5 belong to groups [1, 0, 0, 1, 0]. Group 0 wins, and
        # a judged item outside the global top 5 enters its local top 5.
        groups = np.array([1, 0, 0, 1, 0, 0, 0, 1, 1, 1])
        slots = [np.array([1, 2, 4, 5, 6]), np.array([0, 3, 7, 8, 9])]
        vectors = np.ones((10, 2), dtype=np.float32)
        query = np.ones(2, dtype=np.float32)
        row = evaluate(query, np.arange(5), groups, slots, vectors, {6})
        self.assertEqual(row["partition"], 0)
        self.assertEqual(row["coverage"], 3 / 5)
        self.assertEqual(row["hit"], 1)
        self.assertEqual(row["rr"], 1 / 5)
        row = evaluate(query, np.arange(5), groups, slots, vectors, {0})
        self.assertEqual(row["coverage"], 3 / 5)
        self.assertEqual(row["hit"], 0)

    def test_judgments_map_external_ids_and_exclude_unsampled_passages(self):
        from ceiling import judgments
        records = ["2 0 42 1", "2 0 99 1", "3 0 11 0", "7 0 42 1"]
        self.assertEqual(judgments(records, [2, 3], [11, 42]),
                         ({2: {1}, 3: set()}, {2}))

    def test_prefix_diagnostic_distinguishes_internal_swap_from_changed_top_k(self):
        from ceiling import compare_prefixes
        ranks = np.array([np.arange(100)])
        alternate = ranks.copy()
        alternate[0, 3:5] = [4, 3]
        self.assertEqual(compare_prefixes(ranks, alternate), {1: 0, 5: 0, 10: 0, 20: 0, 50: 0, 100: 0})
        alternate[0, 0:2] = [1, 0]
        self.assertEqual(compare_prefixes(ranks, alternate)[1], 1)
