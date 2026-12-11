import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
import sys
sys.path.insert(0, str(HERE.parent / "adapter_candidate_rev3"))
sys.path.insert(0, str(HERE))

import adapter.bounded_writer as bw
from adapter.bounded_writer import HardLimitStop, SpacePause, StateMismatchStop
from gate_s_runtime import GateSConfig, GateSCoordinator


class Rev3RegressionTests(unittest.TestCase):
    def setUp(self):
        raw = json.loads((HERE / "GATE_S_CONFIG_CANDIDATE.json").read_text(encoding="utf-8"))
        raw.update({
            "max_recordings": 1,
            "stage_data_budget_bytes": 200000,
            "fixed_data_budget_bytes": 200000,
            "reserve_free_bytes": 1000,
            "manifest_hard_limit_bytes": 65536,
            "recording_hard_limit_bytes": 200000,
            "scenario_pickle_hard_limit_bytes": 100000,
            "summary_hard_limit_bytes": 20000,
            "mapping_hard_limit_bytes": 20000,
            "audit_log_hard_limit_bytes": 4096,
            "control_state_hard_limit_bytes": 65536,
            "writer_allocation_hard_limit_bytes": 2000000,
        })
        raw.pop("status", None)
        base = HERE / "_rev3_regression_tmp"
        base.mkdir(exist_ok=True)
        self.temp = Path(tempfile.mkdtemp(dir=base))
        cfg_path = self.temp / "cfg.json"
        cfg_path.write_text(json.dumps(raw), encoding="utf-8")
        self.cfg = GateSConfig.load(cfg_path)
        self.root = self.temp / "writer"

    def test_many_small_artifacts_do_not_use_false_file_count_derivation(self):
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        for index in range(40):
            tx.write_bytes(
                f"scenarios/{index:08d}.pkl", b"x",
                component="scenario_pickle", hard_limit_bytes=2,
            )
        self.assertEqual(len(tx.records), 40)
        self.assertLessEqual(c._assert_writer_allocation(), self.cfg.writer_allocation_hard_limit_bytes)

    def test_df_preflight_reserves_complete_remaining_physical_cap(self):
        c = GateSCoordinator(self.root, self.cfg)
        current = bw._tree_allocated_bytes(self.root)
        required = self.cfg.reserve_free_bytes + self.cfg.writer_allocation_hard_limit_bytes - current
        with mock.patch("adapter.bounded_writer.shutil.disk_usage") as usage:
            usage.return_value = mock.Mock(free=required - 1)
            with self.assertRaises(SpacePause):
                c._space_preflight()
            usage.return_value = mock.Mock(free=required)
            c._space_preflight()

    def test_bootstrap_space_pause_precedes_writer_root_creation(self):
        root = self.temp / "never-created"
        with mock.patch("adapter.bounded_writer.shutil.disk_usage") as usage:
            usage.return_value = mock.Mock(free=0)
            with self.assertRaises(SpacePause):
                GateSCoordinator(root, self.cfg)
        self.assertFalse(root.exists())

    def test_replace_failure_leaves_one_fixed_recovery_residue(self):
        c = GateSCoordinator(self.root, self.cfg)
        state = c._read_state()
        with mock.patch("adapter.bounded_writer.os.replace", side_effect=OSError("synthetic replace failure")):
            with self.assertRaises(OSError):
                c._write_state(state)
            with self.assertRaises(StateMismatchStop):
                c._write_state(state)
        residue = list(self.root.glob("budget_state.next.tmp"))
        self.assertEqual(len(residue), 1)
        self.assertEqual(len(list(self.root.glob(".budget_state.*.tmp"))), 0)
        with self.assertRaises(StateMismatchStop):
            GateSCoordinator(self.root, self.cfg)

    def test_nested_parent_is_fsynced_after_artifact(self):
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        calls = []
        with mock.patch("adapter.bounded_writer._fsync_dir", side_effect=lambda path: calls.append(Path(path))):
            tx.write_bytes("nested/deeper/value.bin", b"x", component="x", hard_limit_bytes=2)
        self.assertIn(tx.staging_dir, calls)
        self.assertIn(tx.staging_dir / "nested", calls)
        self.assertEqual(calls[-1], tx.staging_dir / "nested" / "deeper")

    def test_unknown_writer_root_entry_fails_startup(self):
        GateSCoordinator(self.root, self.cfg)
        (self.root / "unknown.tmp").write_bytes(b"x")
        with self.assertRaises(StateMismatchStop):
            GateSCoordinator(self.root, self.cfg)


if __name__ == "__main__":
    unittest.main()
