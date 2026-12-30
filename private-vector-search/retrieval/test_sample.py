import tempfile
import unittest
from pathlib import Path

from sample import select


class Selection(unittest.TestCase):
    def test_repeatable_dense_mapping_and_disjoint_query_texts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = "".join(f"{i}\trow {i}\n" for i in range(10))
            (root / "collection.tsv").write_text(rows)
            (root / "queries.train.tsv").write_text(rows + "10\t ROW   1\n")
            sample = select(root, 6, (6, 2, 2), 4)
            self.assertEqual(sample, select(root, 6, (6, 2, 2), 4))
            self.assertEqual([len(group) for group in sample.values()], [6, 6, 2, 2])
            ids = [idx for name in ("train", "validation", "held_out") for idx in sample[name]]
            self.assertEqual(sorted(ids), list(range(10)))

    def test_ambiguous_query_id_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "collection.tsv").write_text("0\ta\n")
            (root / "queries.train.tsv").write_text("0\ta\n1\tb\n1\ta\n2\tc\n")
            with self.assertRaises(ValueError):
                select(root, 1, (1, 1, 1), 4)
