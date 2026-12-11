import tempfile
import unittest
from pathlib import Path

try:
    import h5py
    import numpy as np
except ImportError:
    h5py = None
    np = None

from adapter.bounded_writer import BudgetCoordinator, FrozenLimits, HardLimitStop, verify_published_recording
from adapter.format_adapters import write_unitraj_recording


@unittest.skipIf(h5py is None, "h5py unavailable")
class HDF5AdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.root = Path(self.tmp.name)
        self.c = BudgetCoordinator(
            self.root,
            FrozenLimits(20_000_000, 1, 4096, 65536),
        )

    def tearDown(self):
        self.tmp.cleanup()

    def targets(self, n=5):
        for i in range(n):
            yield f"target-{i}", {
                "agent": np.arange(48, dtype=np.float32).reshape(12, 4),
                "mask": np.ones(12, dtype=np.uint8),
                "scenario_id": f"scene-{i}",
            }

    def test_core_image_is_readable_and_sharded(self):
        tx = self.c.begin_recording("rec-1", 5_000_000)
        write_unitraj_recording(tx, self.targets(), max_targets_per_shard=2,
                                shard_hard_limit_bytes=500_000, index_hard_limit_bytes=100_000)
        dst = tx.commit()
        verify_published_recording(dst)
        shards = sorted((dst / "h5").glob("*.h5"))
        self.assertEqual(len(shards), 3)
        groups = []
        for shard in shards:
            with h5py.File(shard, "r") as handle:
                groups.extend(handle.keys())
                for group in handle.values():
                    self.assertIsInstance(group["scenario_id"][()], bytes)
        self.assertEqual(len(groups), 5)

    def test_h5_limit_failure_writes_no_shard(self):
        tx = self.c.begin_recording("rec-1", 5_000_000)
        with self.assertRaises(HardLimitStop):
            write_unitraj_recording(tx, self.targets(1), max_targets_per_shard=1,
                                    shard_hard_limit_bytes=10, index_hard_limit_bytes=100_000)
        self.assertFalse((tx.staging_dir / "h5").exists())

    def test_zero_target_index_is_valid(self):
        tx = self.c.begin_recording("rec-1", 5_000_000)
        write_unitraj_recording(tx, [], max_targets_per_shard=2,
                                shard_hard_limit_bytes=500_000, index_hard_limit_bytes=100_000)
        dst = tx.commit()
        self.assertTrue((dst / "file_list.pkl").is_file())


if __name__ == "__main__":
    unittest.main()

