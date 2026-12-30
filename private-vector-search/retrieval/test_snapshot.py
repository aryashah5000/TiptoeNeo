import tempfile
import unittest
from pathlib import Path

import numpy as np

from snapshot import build, load_replica, pack, publish, write_replica


class SnapshotTests(unittest.TestCase):
    def test_rebuild_has_identical_slots_and_digest(self):
        vectors = np.random.default_rng(9).normal(size=(513, 128))
        left = build(vectors, 128, 4, "synthetic")
        right = build(vectors, 128, 4, "synthetic")
        np.testing.assert_array_equal(left.ids, right.ids)
        self.assertEqual(left.digest, right.digest)
        self.assertEqual(left.ids.dtype, np.uint32)
        self.assertEqual(left.coordinates.dtype, np.int16)
        real = left.valid.astype(bool)
        np.testing.assert_array_equal(np.sort(left.ids[real]), np.arange(513))
        np.testing.assert_array_equal(left.coordinates[~real], 0)
        first = vectors[left.ids[0, 0]]
        expected = np.rint(first / np.linalg.norm(first) * 16384)
        np.testing.assert_array_equal(left.coordinates[0, 0], expected)

    def test_refuse_99_even_when_the_other_partition_has_spare_capacity(self):
        vectors = np.ones((205, 128)) / np.sqrt(128)
        with self.assertRaisesRegex(ValueError, "occupancy"):
            pack(vectors, np.repeat([0, 1], [99, 106]), 2, "fixture")

    def test_replica_gate_and_client_view(self):
        vectors = np.zeros((205, 128))
        vectors[:, 0] = -1
        left = build(vectors, 128, 2, "fixture")
        right = build(vectors, 128, 2, "fixture")
        digest = left.digest
        metadata = publish(left, right, digest, "offline-1")
        self.assertEqual(metadata["layout_binding"], "offline-1")
        self.assertEqual(set(metadata), {"schema", "layout_binding", "N", "C", "S", "d",
                                         "metric", "scale", "ring_bits", "k_limit", "router"})
        self.assertNotIn(digest, str(metadata))
        self.assertNotIn("fixture", str(metadata))
        for problem in ("duplicate", "swapped", "changed validity", "changed coordinates"):
            with self.subTest(problem=problem):
                bad = build(vectors, 128, 2, "fixture")
                if problem == "duplicate":
                    bad.ids[0, 1] = bad.ids[0, 0]
                elif problem == "swapped":
                    for slots in (bad.ids, bad.coordinates, bad.valid):
                        slots[0, :2] = slots[0, 1::-1].copy()
                elif problem == "changed validity":
                    bad.valid[0, 0] = False
                else:
                    bad.coordinates[0, 0, 0] += 1
                with self.assertRaises(ValueError):
                    publish(left, bad, digest, "offline-1")

    def test_padding_cannot_beat_negative_scores(self):
        vectors = np.zeros((205, 128))
        vectors[:, 0] = -1
        layout = pack(vectors, np.repeat([0, 1], [100, 105]), 2, "fixture")
        self.assertEqual(layout.ids.shape, (2, 105))
        ids, coordinates = layout.real_items(0)
        self.assertTrue((coordinates[:, 0] < 0).all())
        np.testing.assert_array_equal(ids, np.arange(100))

    def test_replica_round_trip(self):
        built = build(np.random.default_rng(8).normal(size=(500, 128)), 128, 4, "fixture")
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root) / "replica"
            write_replica(folder, built)
            frozen = load_replica(folder)
            self.assertEqual(frozen.digest, built.digest)
            self.assertFalse(frozen.ids.flags.writeable)
            with self.assertRaises(FileExistsError):
                write_replica(folder, built)

    def test_mismatched_dataset_and_stale_replicas_are_rejected(self):
        vectors = np.random.default_rng(3).normal(size=(501, 128))
        current = build(vectors, 128, 3, "current")
        stale = build(vectors, 128, 3, "stale")
        for replicas in ((current, stale), (stale, stale)):
            with self.assertRaisesRegex(ValueError, "digest"):
                publish(*replicas, current.digest, "offline-1")

    def test_binding_is_public_version_and_slots_are_canonical(self):
        vectors = np.random.default_rng(3).normal(size=(501, 128))
        layout = build(vectors, 128, 3, "fixture")
        for binding in ({"occupancy": [101]}, ["secret"], "", layout.digest):
            with self.subTest(binding=binding), self.assertRaises(ValueError):
                publish(layout, layout, layout.digest, binding)
        layout.ids[0, :2] = layout.ids[0, 1::-1]
        with self.assertRaisesRegex(ValueError, "order"):
            publish(layout, layout, layout.digest, "offline-1")
