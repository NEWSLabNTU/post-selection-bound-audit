import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ADAPTER_ROOT = HERE.parent / "adapter_candidate_rev4"
sys.path.insert(0, str(ADAPTER_ROOT))
sys.path.insert(0, str(HERE))

from adapter.bounded_writer import HardLimitStop, NoClobberStop, SpacePause, StateMismatchStop
from gate_s_runtime import GateSConfig, GateSCoordinator, run_recording


class GateSRuntimeTests(unittest.TestCase):
    def setUp(self):
        raw = json.loads((HERE / "GATE_S_CONFIG_CANDIDATE.json").read_text(encoding="utf-8"))
        raw.update({
            "max_recordings": 2,
            "stage_data_budget_bytes": 240000,
            "fixed_data_budget_bytes": 300000,
            "reserve_free_bytes": 1,
            "manifest_hard_limit_bytes": 8192,
            "recording_hard_limit_bytes": 120000,
            "scenario_pickle_hard_limit_bytes": 20000,
            "summary_hard_limit_bytes": 8000,
            "mapping_hard_limit_bytes": 8000,
            "audit_log_hard_limit_bytes": 4096,
            "control_state_hard_limit_bytes": 16384,
            "writer_allocation_hard_limit_bytes": 1000000,
            "directory_entry_allocation_upper_bound_bytes": 8192,
        })
        raw.pop("status", None)
        scratch = HERE / "_test_tmp"
        scratch.mkdir(exist_ok=True)
        self.cfg_path = Path(tempfile.mkdtemp(dir=scratch)) / "cfg.json"
        self.cfg_path.write_text(json.dumps(raw), encoding="utf-8")
        self.cfg = GateSConfig.load(self.cfg_path)
        self.root = self.cfg_path.parent / "writer"

    def test_success_and_existing_output_accumulates(self):
        p = run_recording(self.root, self.cfg, "r1", [("s1", {"x": b"abc"})], [{"event": "start"}])
        self.assertTrue((p / "recording_manifest.json").is_file())
        p2 = run_recording(self.root, self.cfg, "r2", [("s2", {"x": b"def"})], [])
        state = json.loads((self.root / "budget_state.json").read_text())
        self.assertEqual(set(state["published"]), {"r1", "r2"})
        with self.assertRaises(HardLimitStop):
            run_recording(self.root, self.cfg, "r3", [], [])

    def test_log_limit_is_prewrite(self):
        with self.assertRaises(HardLimitStop):
            run_recording(self.root, self.cfg, "r1", [], [{"x": "z" * 5000}])

    def test_concurrent_reservation_and_crash_residue_fail_closed(self):
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        with self.assertRaises(NoClobberStop):
            c.begin_recording("r2", self.cfg.recording_hard_limit_bytes)
        with self.assertRaises(StateMismatchStop):
            run_recording(self.root, self.cfg, "r2", [], [])
        self.assertTrue(tx.staging_dir.exists())

    def test_path_escape_and_symlink(self):
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        with self.assertRaises(ValueError):
            tx.write_bytes("../escape", b"x", component="x", hard_limit_bytes=2)
        link = tx.staging_dir / "link"
        try:
            os.symlink(self.root, link, target_is_directory=True)
        except OSError:
            self.skipTest("symlink privilege unavailable")
        with self.assertRaises(NoClobberStop):
            tx.write_bytes("link", b"x", component="x", hard_limit_bytes=2)

    def test_dynamic_space_recheck(self):
        c = GateSCoordinator(self.root, self.cfg)
        with mock.patch("adapter.bounded_writer.shutil.disk_usage") as usage:
            usage.return_value = mock.Mock(free=0)
            with self.assertRaises(SpacePause):
                c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)

    def test_wrapper_does_not_spawn_child_or_use_external_writer(self):
        with mock.patch.object(subprocess, "Popen", side_effect=AssertionError("child forbidden")) as popen:
            run_recording(self.root, self.cfg, "r1", [("s1", {"x": b"abc"})], [])
            popen.assert_not_called()

    def test_scenario_limit_stops_and_retains_ledgered_residue(self):
        with self.assertRaises(HardLimitStop):
            run_recording(
                self.root,
                self.cfg,
                "r1",
                [("s1", {"x": b"z" * self.cfg.scenario_pickle_hard_limit_bytes})],
                [],
            )
        state = json.loads((self.root / "budget_state.json").read_text())
        self.assertEqual(len(state["reservations"]), 1)
        self.assertEqual(len(list((self.root / ".staging").iterdir())), 1)

    def test_control_state_cap(self):
        tiny = self.cfg.__class__(**{**self.cfg.__dict__, "control_state_hard_limit_bytes": 32})
        with self.assertRaises(HardLimitStop):
            GateSCoordinator(self.root, tiny)

    def test_peak_is_mechanical_and_includes_residue_envelope(self):
        peak = self.cfg.stage_peak_bound()
        self.assertEqual(
            peak["required_free_before_empty_stage_bytes"],
            peak["gate_s_writer_root_peak_bytes"] + self.cfg.reserve_free_bytes,
        )
        self.assertEqual(peak["gate_s_writer_root_peak_bytes"], 1000000)

    def test_actual_root_allocation_is_checked(self):
        c = GateSCoordinator(self.root, self.cfg)
        self.assertGreaterEqual(c.assert_writer_root_allocation_within_peak(), 0)
        tiny = self.cfg.__class__(**{**self.cfg.__dict__, "writer_allocation_hard_limit_bytes": 1})
        other = self.cfg_path.parent / "tiny-writer"
        with self.assertRaises(HardLimitStop):
            GateSCoordinator(other, tiny)


if __name__ == "__main__":
    unittest.main()
