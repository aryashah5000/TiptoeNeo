import unittest

import numpy as np

from oracle import cross_check


class ExactSearch(unittest.TestCase):
    def test_tie_at_cutoff_uses_smaller_id(self):
        vectors = np.zeros((6, 128))
        vectors[:, :2] = [[0, 1], [2, 0], [3, 4], [1, 0], [4, 0], [-1, 0]]
        query = vectors[[1]]
        np.testing.assert_array_equal(cross_check(vectors, query, 128, 2), [[1, 3]])

    def test_rejects_bad_inputs_on_both_sides(self):
        good = [[1, 0]]
        for bad in ([[0, 0]], [[np.nan, 1]], [[np.inf, 0]], [[1]], []):
            for items, queries in ((bad, good), (good, bad)):
                with self.subTest(items=items, queries=queries), self.assertRaises(ValueError):
                    cross_check(items, queries, 2, 1)

    def test_384_dimensions_with_negative_scores(self):
        rng = np.random.default_rng(42)
        items = rng.normal(size=(140, 384))
        queries = np.array([items[12], -items[12]])
        ids = cross_check(items, queries, 384, 100)
        self.assertEqual(ids.dtype, np.uint32)
        self.assertEqual(ids[0, 0], 12)
        self.assertNotIn(12, ids[1])
        self.assertEqual(len(set(ids[1])), 100)

    def test_public_k_limits(self):
        for k in (True, 1.5, 0, 101):
            with self.assertRaises(ValueError):
                cross_check([[1]] * 101, [[1]], 1, k)
