import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
import sys
sys.path.insert(0, str(HERE.parent / "adapter_candidate_rev4"))
sys.path.insert(0, str(HERE))

import adapter.bounded_writer as bw
from adapter.bounded_writer import BudgetCoordinator, FrozenLimits, HardLimitStop, SpacePause, StateMismatchStop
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
            "directory_entry_allocation_upper_bound_bytes": 8192,
            "budget_semantics": "strict_physical_prewrite",
            "stage_planning_charge_bytes": 0,
            "nonwriter_remaining_peak_bytes": 0,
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

    def test_unproven_directory_bound_config_fails_closed(self):
        raw = json.loads((HERE / "GATE_S_CONFIG_CANDIDATE.json").read_text(encoding="utf-8"))
        raw.pop("status", None)
        path = self.temp / "unproven.json"
        path.write_text(json.dumps(raw), encoding="utf-8")
        cfg = GateSConfig.load(path)
        with self.assertRaisesRegex(ValueError, "directory allocation bound is unproven"):
            GateSCoordinator(self.temp / "unproven-writer", cfg)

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
            tx.write_bytes("nested/value.bin", b"x", component="x", hard_limit_bytes=2)
        self.assertIn(tx.staging_dir, calls)
        self.assertEqual(calls[-1], tx.staging_dir / "nested")

    def test_unknown_writer_root_entry_fails_startup(self):
        GateSCoordinator(self.root, self.cfg)
        (self.root / "unknown.tmp").write_bytes(b"x")
        with self.assertRaises(StateMismatchStop):
            GateSCoordinator(self.root, self.cfg)

    def test_prewrite_physical_cap_rejects_oversize_without_artifact(self):
        root = self.temp / "cap-writer"
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=30000,
            directory_entry_allocation_upper_bound_bytes=1,
        )
        c = BudgetCoordinator(root, limits)
        tx = c.begin_recording("r", 100000)
        target = tx.staging_dir / "payload.bin"
        with self.assertRaises(HardLimitStop):
            tx.write_bytes("payload.bin", b"x" * 30000, component="payload", hard_limit_bytes=31000)
        self.assertFalse(target.exists())

    def test_state_temp_is_not_created_when_prewrite_cap_would_cross(self):
        root = self.temp / "state-cap-writer"
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=12000,
            directory_entry_allocation_upper_bound_bytes=1,
        )
        c = BudgetCoordinator(root, limits)
        state = c._read_state()
        state["large_synthetic_field"] = "x" * 20000
        with self.assertRaises(HardLimitStop):
            c._write_state(state)
        self.assertFalse(c.state_tmp_path.exists())

    def test_directory_mutation_bound_is_checked_before_mkdir(self):
        root = self.temp / "dir-cap-writer"
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=5000,
            directory_entry_allocation_upper_bound_bytes=6000,
        )
        with self.assertRaises(HardLimitStop):
            BudgetCoordinator(root, limits)
        self.assertFalse(root.exists())

    def test_manifest_derived_artifact_count_stops_before_next_file(self):
        root = self.temp / "count-cap-writer"
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=100000,
            directory_entry_allocation_upper_bound_bytes=1,
        )
        c = BudgetCoordinator(root, limits)
        tx = c.begin_recording("r", 100000)
        tx.write_bytes("first", b"x", component="x", hard_limit_bytes=1)
        with self.assertRaisesRegex(HardLimitStop, "artifact count"):
            tx.write_bytes("second", b"x", component="x", hard_limit_bytes=1)
        self.assertFalse((tx.staging_dir / "second").exists())

    def test_path_depth_component_bytes_and_staging_name_are_bounded(self):
        c = GateSCoordinator(self.root, self.cfg)
        with self.assertRaisesRegex(ValueError, "recording_id is too long"):
            c.begin_recording("r" * 223, self.cfg.recording_hard_limit_bytes)
        tx = c.begin_recording("r", self.cfg.recording_hard_limit_bytes)
        with self.assertRaisesRegex(ValueError, "relative depth"):
            tx.write_bytes("a/b/c", b"x", component="x", hard_limit_bytes=1)
        with self.assertRaisesRegex(ValueError, "component exceeds"):
            tx.write_bytes("é" * 128, b"x", component="x", hard_limit_bytes=1)


    def test_observed_mode_charges_next_once_without_preflight_tree_scan(self):
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1000,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=200000,
            directory_entry_allocation_upper_bound_bytes=1,
            nonwriter_remaining_peak_bytes=2000,
            budget_semantics="logical_hard_limit_with_observed_allocation",
            stage_planning_charge_bytes=50000,
        )
        c = BudgetCoordinator(self.temp / "observed", limits)
        c._last_observed_allocation = 10000
        required = 1000 + 2000 + 5000 + (50000 - 10000 - 5000)
        with mock.patch("adapter.bounded_writer._tree_allocated_bytes", side_effect=AssertionError("scan")):
            with mock.patch("adapter.bounded_writer.shutil.disk_usage") as usage:
                usage.return_value = mock.Mock(free=required)
                c._space_preflight(next_allocated_upper_bound=5000)
                usage.return_value = mock.Mock(free=required - 1)
                with self.assertRaises(SpacePause):
                    c._space_preflight(next_allocated_upper_bound=5000)

    def test_observed_mode_checkpoint_stops_after_planning_overrun(self):
        limits = FrozenLimits(
            fixed_data_budget_bytes=100000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=1024,
            writer_allocation_hard_limit_bytes=200000,
            directory_entry_allocation_upper_bound_bytes=1,
            budget_semantics="logical_hard_limit_with_observed_allocation",
            stage_planning_charge_bytes=5000,
        )
        c = BudgetCoordinator(self.temp / "observed-overrun", limits)
        with mock.patch("adapter.bounded_writer._tree_allocated_bytes", return_value=5001):
            with self.assertRaises(bw.ImplementationMismatchStop):
                c.observe_allocation_checkpoint()


if __name__ == "__main__":
    unittest.main()
