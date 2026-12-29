import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from embed import encode_rows, pool


class Embeddings(unittest.TestCase):
    def test_ignores_padding(self):
        hidden = np.array([[[3, 1], [1, 5], [4, 8]]], dtype=np.float32)
        np.testing.assert_equal(pool(hidden, np.array([[1, 1, 0]])), [[2, 3]])

    def test_rejects_stale_cached_embeddings(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "vectors.npy"
            for shape, dtype in [((1, 384), np.float32), ((2, 383), np.float32), ((2, 384), np.float64)]:
                np.save(path, np.ones(shape, dtype=dtype))
                with self.subTest(shape=shape, dtype=dtype), self.assertRaises(ValueError):
                    encode_rows(None, Path(tmp) / "input.tsv", [1, 2], path)
