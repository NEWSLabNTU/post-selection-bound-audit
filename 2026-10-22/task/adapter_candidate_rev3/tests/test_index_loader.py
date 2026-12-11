import tempfile
import unittest
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None

from adapter.bounded_writer import BudgetCoordinator, FrozenLimits, StateMismatchStop
from adapter.format_adapters import write_unitraj_recording
from adapter.index_loader import load_unitraj_recording_indices


@unittest.skipIf(np is None, "numpy unavailable")
class IndexLoaderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.root = Path(self.tmp.name)
        self.c = BudgetCoordinator(self.root, FrozenLimits(20_000_000, 1, 4096, 65536))

    def tearDown(self):
        self.tmp.cleanup()

    def publish(self, recording_id, target_id):
        tx = self.c.begin_recording(recording_id, 5_000_000)
        write_unitraj_recording(
            tx,
            [(target_id, {"x": np.arange(4)}, {"scenario_id": recording_id})],
            max_targets_per_shard=2,
            shard_hard_limit_bytes=500_000,
            index_hard_limit_bytes=100_000,
        )
        return tx.commit()

    def test_merge_preserves_loader_metadata_and_paths(self):
        self.publish("rec-1", "target-1")
        self.publish("rec-2", "target-2")
        merged = load_unitraj_recording_indices(self.root)
        self.assertEqual(set(merged), {"target-1", "target-2"})
        self.assertEqual(merged["target-1"]["scenario_id"], "rec-1")
        self.assertTrue(Path(merged["target-1"]["h5_path"]).is_file())
        self.assertEqual(merged["target-1"]["group"], "target-1")

    def test_duplicate_target_fails_closed(self):
        self.publish("rec-1", "same")
        self.publish("rec-2", "same")
        with self.assertRaises(StateMismatchStop):
            load_unitraj_recording_indices(self.root)


if __name__ == "__main__":
    unittest.main()
