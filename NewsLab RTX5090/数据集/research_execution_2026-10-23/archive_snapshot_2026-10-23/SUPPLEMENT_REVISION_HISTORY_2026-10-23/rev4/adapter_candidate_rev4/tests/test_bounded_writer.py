import json
import os
import pickle
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from adapter.bounded_writer import (
    BudgetBreachStop,
    BudgetCoordinator,
    FrozenLimits,
    HardLimitStop,
    NoClobberStop,
    SpacePause,
    StateMismatchStop,
    verify_published_recording,
)
from adapter.format_adapters import write_scenarionet_recording


class BoundedWriterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.root = Path(self.tmp.name)
        self.limits = FrozenLimits(
            fixed_data_budget_bytes=2_000_000,
            reserve_free_bytes=1,
            filesystem_allocation_quantum=4096,
            manifest_hard_limit_bytes=32_768,
        )

    def tearDown(self):
        self.tmp.cleanup()

    def coordinator(self):
        return BudgetCoordinator(self.root, self.limits)

    def test_successful_recording_closes_and_verifies(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        tx.write_bytes("payload.bin", b"abc", component="payload", hard_limit_bytes=8192,
                       billing_units={"artifact_count": 1, "logical_payload_bytes": 3})
        dst = tx.commit({"kind": "synthetic"})
        manifest = verify_published_recording(dst)
        self.assertEqual(manifest["recording_id"], "rec-1")

    def test_artifact_limit_checked_before_creation(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        with self.assertRaises(HardLimitStop):
            tx.write_bytes("too-big.bin", b"x" * 10, component="payload", hard_limit_bytes=9)
        self.assertFalse((tx.staging_dir / "too-big.bin").exists())

    def test_recording_reservation_prevents_budget_oversubscription(self):
        c = self.coordinator()
        c.begin_recording("rec-1", 1_000_000)
        with self.assertRaises(NoClobberStop):
            c.begin_recording("rec-2", 1_000_001)

    def test_same_recording_cannot_be_reserved_twice(self):
        c = self.coordinator()
        c.begin_recording("rec-1", 200_000)
        with self.assertRaises(NoClobberStop):
            c.begin_recording("rec-1", 200_000)

    def test_published_recording_is_no_clobber(self):
        c = self.coordinator()
        tx = c.begin_recording("rec-1", 200_000)
        tx.write_bytes("x", b"x", component="payload", hard_limit_bytes=4096)
        tx.commit()
        with self.assertRaises(NoClobberStop):
            c.begin_recording("rec-1", 200_000)

    def test_space_pause_happens_before_staging_directory(self):
        fake = shutil._ntuple_diskusage(total=1000, used=999, free=1)
        with mock.patch("adapter.bounded_writer.shutil.disk_usage", return_value=fake):
            with self.assertRaises(SpacePause):
                self.coordinator().begin_recording("rec-1", 200_000)
        # Rev3 performs the complete physical-peak preflight before any writer
        # directory mutation, so an empty staging directory need not exist.
        self.assertFalse(self.root.joinpath(".staging").exists())

    def test_path_escape_rejected(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        with self.assertRaises(ValueError):
            tx.write_bytes("../escape", b"x", component="payload", hard_limit_bytes=4096)

    def test_symlink_target_rejected(self):
        if os.name == "nt":
            self.skipTest("unprivileged symlink availability is not guaranteed on Windows")
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        outside = self.root / "outside"
        outside.write_bytes(b"safe")
        (tx.staging_dir / "link").symlink_to(outside)
        with self.assertRaises(NoClobberStop):
            tx.write_bytes("link", b"bad", component="payload", hard_limit_bytes=4096)
        self.assertEqual(outside.read_bytes(), b"safe")

    def test_state_detects_unregistered_published_directory(self):
        (self.root / "published").mkdir(parents=True)
        (self.root / ".staging").mkdir()
        c = self.coordinator()
        (c.published_root / "rogue").mkdir()
        with self.assertRaises(StateMismatchStop):
            BudgetCoordinator(self.root, self.limits)

    def test_tamper_detection(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        tx.write_bytes("payload", b"good", component="payload", hard_limit_bytes=4096)
        dst = tx.commit()
        (dst / "payload").write_bytes(b"evil")
        with self.assertRaises(StateMismatchStop):
            verify_published_recording(dst)

    def test_zero_scenario_recording(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        write_scenarionet_recording(
            tx, [], scenario_hard_limit_bytes=8192,
            summary_hard_limit_bytes=8192, mapping_hard_limit_bytes=8192,
        )
        dst = tx.commit()
        self.assertEqual(pickle.loads((dst / "dataset_summary.pkl").read_bytes()), {})

    def test_scenarionet_components_and_closure(self):
        tx = self.coordinator().begin_recording("rec-1", 300_000)
        scenarios = [("s1", {"metadata": {"city": "x"}, "payload": b"123"})]
        write_scenarionet_recording(
            tx, scenarios, scenario_hard_limit_bytes=16384,
            summary_hard_limit_bytes=16384, mapping_hard_limit_bytes=16384,
        )
        dst = tx.commit()
        manifest = verify_published_recording(dst)
        components = {a["component"] for a in manifest["artifacts"]}
        self.assertTrue({"scenario_pickle", "summary_pickle", "mapping_pickle"}.issubset(components))
        for artifact in manifest["artifacts"]:
            self.assertEqual(sum(artifact["attributed_bytes"].values()), artifact["actual_file_bytes"])
        total = sum(p.stat().st_size for p in dst.rglob("*") if p.is_file())
        self.assertEqual(total, manifest["recording_actual_file_bytes"])

    def test_partial_failure_never_publishes(self):
        tx = self.coordinator().begin_recording("rec-1", 200_000)
        tx.write_bytes("first", b"ok", component="payload", hard_limit_bytes=4096)
        with self.assertRaises(HardLimitStop):
            tx.write_bytes("second", b"x" * 20, component="payload", hard_limit_bytes=10)
        self.assertFalse((self.root / "published" / "rec-1").exists())

    def test_frozen_limits_cannot_change_in_place(self):
        self.coordinator()
        changed = FrozenLimits(2_000_001, 1, 4096, 32768)
        with self.assertRaises(StateMismatchStop):
            BudgetCoordinator(self.root, changed)


if __name__ == "__main__":
    unittest.main()

