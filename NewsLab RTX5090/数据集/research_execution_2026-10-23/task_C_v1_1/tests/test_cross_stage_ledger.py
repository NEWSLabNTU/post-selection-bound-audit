#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))

from cross_stage_ledger import (  # noqa: E402
    Budget, BudgetRejected, DiskRejected, ExtensionRequired, LedgerConfig, LedgerScheduler,
    StateRejected,
)


FLOOR = 4_000_000_000_000


class MutableFree:
    def __init__(self, value: int): self.value = value
    def __call__(self, _path: Path) -> int: return self.value


def make_config(root: Path, legacy: int = 100) -> LedgerConfig:
    budgets = {
        "scenes": Budget("scenes", 900_000_000_000, 4_294_967_296),
        "wayformer_h5": Budget("wayformer_h5", 2_250_000_000_000, 4_294_967_296),
        "autobot_h5": Budget("autobot_h5", 1_100_000_000_000, 4_294_967_296),
    }
    seed = ({
        "artifact_id": "legacy-test", "task_id": "legacy", "stage": "scenes",
        "component": "legacy_published", "path": str(root / "legacy"),
        "actual_allocated_bytes": legacy, "sha256": None,
    },)
    return LedgerConfig(root, root / "ledger" / "test.sqlite3", FLOOR, budgets, seed,
                        {"kind": "tcp", "host": "127.0.0.1", "port": 0}, 4096, 65536)


class CrossStageLedgerTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="task-c-ledger-")
        self.root = Path(self.temp.name).resolve()
        self.free = MutableFree(FLOOR + 1000)
        self.scheduler = LedgerScheduler(make_config(self.root), self.free)

    def tearDown(self):
        self.scheduler.close()
        self.temp.cleanup()

    def test_append_reservation_then_refuse_next_extension(self):
        first = self.scheduler.reserve(
            task_id="h5-wf-001", stage="wayformer_h5", component="h5_and_indices",
            output_root=str(self.root / "wf"), bytes_requested=600,
        )
        extended = self.scheduler.extend(token=first["token"], additional_bytes=300)
        self.assertEqual(extended["reserved_bytes"], 900)
        with self.assertRaises(DiskRejected):
            self.scheduler.extend(token=first["token"], additional_bytes=101)
        status = self.scheduler.status()
        active = next(r for r in status["reservations"] if r["token"] == first["token"])
        self.assertEqual(active["reserved_bytes"], 900)

    def test_written_bytes_are_not_deducted_twice_and_overrun_requires_extension(self):
        first = self.scheduler.reserve(
            task_id="h5-ab-001", stage="autobot_h5", component="h5_and_indices",
            output_root=str(self.root / "ab"), bytes_requested=900,
        )
        # 600 bytes have reached disk, so df has already fallen by 600.  The gate
        # subtracts only the remaining 300 reservation bytes.
        self.free.value = FLOOR + 400
        checkpoint = self.scheduler.authorize_write(
            token=first["token"], actual_written_bytes=600, next_write_bytes=300
        )
        self.assertEqual(checkpoint["disk_gate"]["inflight_unwritten_bytes"], 300)
        self.assertEqual(checkpoint["disk_gate"]["projected_free_bytes"], FLOOR + 100)
        with self.assertRaises(ExtensionRequired):
            self.scheduler.authorize_write(
                token=first["token"], actual_written_bytes=600, next_write_bytes=301
            )
        self.scheduler.extend(token=first["token"], additional_bytes=1)
        self.scheduler.authorize_write(
            token=first["token"], actual_written_bytes=600, next_write_bytes=301
        )

    def test_project_gate_counts_legacy_reserved_and_fixed(self):
        self.free.value = FLOOR + 2_000_000_000_000
        usage = self.scheduler.status()["stages"]["scenes"]
        maximum = usage["cap_bytes"] - usage["committed_bytes"] - usage["fixed_overhead_bytes"]
        with self.assertRaises(BudgetRejected):
            self.scheduler.reserve(
                task_id="scene-over", stage="scenes", component="all_outputs",
                output_root=str(self.root / "scene"), bytes_requested=maximum + 1,
            )

    def test_commit_converts_reservation_to_committed_without_deleting_output(self):
        self.free.value = FLOOR + 1000
        first = self.scheduler.reserve(
            task_id="scene-ok", stage="scenes", component="all_outputs",
            output_root=str(self.root / "scene-ok"), bytes_requested=500,
        )
        self.scheduler.authorize_write(token=first["token"], actual_written_bytes=400, next_write_bytes=0)
        committed = self.scheduler.commit(
            token=first["token"], actual_allocated_bytes=400,
            artifact_path=str(self.root / "scene-ok"), sha256="0" * 64,
        )
        self.assertEqual(committed["committed_bytes"], 400)
        status = self.scheduler.status()
        self.assertEqual(status["stages"]["scenes"]["committed_bytes"], 500)
        self.assertEqual(status["stages"]["scenes"]["reserved_bytes"], 0)

    def test_close_held_counts_residual_and_releases_only_unused_reservation(self):
        output = self.root / "failed-smoke"
        output.mkdir()
        residual = output / "failure.log"
        residual.write_bytes(b"retained evidence")
        first = self.scheduler.reserve(
            task_id="failed-smoke-v1", stage="scenes", component="all_outputs",
            output_root=str(output), bytes_requested=1000,
        )
        with self.assertRaises(StateRejected):
            self.scheduler.close_held(
                token=first["token"], expected_task_id="failed-smoke-v1",
                expected_output_root=str(output),
            )
        self.scheduler.hold(token=first["token"], actual_written_bytes=20, reason="synthetic failure")
        self.scheduler._process_refs = lambda _root, _ignore: [{"pid": 123, "reasons": ["cmdline"]}]
        with self.assertRaises(StateRejected):
            self.scheduler.close_held(
                token=first["token"], expected_task_id="failed-smoke-v1",
                expected_output_root=str(output),
            )
        self.scheduler._process_refs = lambda _root, _ignore: []
        self.scheduler._sleep = lambda _seconds: None
        result = self.scheduler.close_held(
            token=first["token"], expected_task_id="failed-smoke-v1",
            expected_output_root=str(output),
        )
        actual = result["committed_residual_bytes"]
        self.assertEqual(result["released_unused_bytes"], 1000 - actual)
        self.assertFalse(result["files_modified_or_deleted"])
        self.assertTrue(residual.is_file())
        self.assertEqual(residual.read_bytes(), b"retained evidence")
        status = self.scheduler.status()
        self.assertEqual(status["stages"]["scenes"]["committed_bytes"], 100 + actual)
        self.assertEqual(status["stages"]["scenes"]["reserved_bytes"], 0)
        row = next(r for r in status["reservations"] if r["token"] == first["token"])
        self.assertEqual(row["state"], "CLOSED_RESIDUAL")

    def test_close_held_refuses_a_changing_residual_tree(self):
        output = self.root / "changing-smoke"
        output.mkdir()
        residual = output / "failure.log"
        residual.write_bytes(b"before")
        first = self.scheduler.reserve(
            task_id="changing-smoke-v1", stage="scenes", component="all_outputs",
            output_root=str(output), bytes_requested=1000,
        )
        self.scheduler.hold(token=first["token"], actual_written_bytes=6, reason="synthetic failure")
        self.scheduler._process_refs = lambda _root, _ignore: []
        self.scheduler._sleep = lambda _seconds: residual.write_bytes(b"changed while checking")
        with self.assertRaises(StateRejected):
            self.scheduler.close_held(
                token=first["token"], expected_task_id="changing-smoke-v1",
                expected_output_root=str(output),
            )
        status = self.scheduler.status()
        row = next(r for r in status["reservations"] if r["token"] == first["token"])
        self.assertEqual(row["state"], "HELD")
        self.assertEqual(status["stages"]["scenes"]["reserved_bytes"], 1000)

if __name__ == "__main__":
    unittest.main(verbosity=2)
