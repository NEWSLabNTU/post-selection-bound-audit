"""Round-one regressions using synthetic controls, SQLite and process workers."""
import json
import sqlite3
import sys
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v2 as boundary
import formal_data_extract_v2 as extraction
import formal_data_load_v2 as loading
import formal_nuplan_source_v2 as source
from test_formal_data_v2 import (Fixture, FakeProcessor, REAL_WORKER, authorize_artifacts,
                                 bomb, fake_nuplan_modules, synthetic_a_worker)


def ordinary_reader_bomb_worker(scope, output, deadline):
    with patch.object(source, "readonly_queries", bomb):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=bomb)


def slow_initialization_worker(scope, output, deadline):
    def slow_processor(request):
        (output.parent / "initialization-entered").write_text("synthetic marker", encoding="utf-8")
        time.sleep(20)
        raise AssertionError("slow initialization should have been terminated")
    with patch.object(extraction, "make_processor", slow_processor):
        return REAL_WORKER(scope, output, deadline)


def slow_input_worker(scope, output, deadline):
    class SlowInputs(source.NuPlanInputs):
        def read_inputs(self, anchor, history):
            (output.parent / "input-entered").write_text("synthetic marker", encoding="utf-8")
            time.sleep(20)
            return super().read_inputs(anchor, history)
    class Targets:
        def read_targets(self, *args):
            (output.parent / "target-read").write_text("unexpected", encoding="utf-8")
            return np.zeros((30, 2))
    with patch.dict(sys.modules, fake_nuplan_modules()):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: SlowInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=lambda item: Targets())


class EmptyMapProcessor(FakeProcessor):
    def collect_agents(self):
        values = super().collect_agents()
        self.agent_tokens = ["ego"]
        return values[:1]

    def get_map_features(self):
        return np.empty((0, 20, 32), dtype=np.float32)


def empty_map_worker(scope, output, deadline):
    with patch.dict(sys.modules, fake_nuplan_modules()), patch.object(source.NuPlanTargets, "read_targets", bomb):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, EmptyMapProcessor, lambda *_: object()),
                           target_factory=bomb)


class RegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def controls_for_fake_artifact(self, role="D0"):
        fixture = Fixture(self.root, role)
        fixture.request["data_artifacts"] = {role: {"inputs": {
            "path": str(self.root / "never-open.json"), "sha256": "0" * 64,
            "parent_logs": [fixture.names[role]]}}}
        return fixture

    def test_file_loader_rejects_B_parent_disguised_as_D0_before_open(self):
        for parent_kind in ("B", "outside"):
            with self.subTest(parent_kind=parent_kind):
                # Reuse controls; no database operation is necessary for the loader.
                fixture = self.controls_for_fake_artifact() if parent_kind == "B" else fixture
                parent = fixture.names["B"] if parent_kind == "B" else "unlisted-parent"
                fixture.request["data_artifacts"]["D0"]["inputs"]["parent_logs"] = [parent]
                data, hashes = boundary.load_controls(fixture.write())
                with patch.object(loading, "read_verified", bomb), self.assertRaises(boundary.BoundaryError):
                    loading.load_inputs(data, hashes, role="D0", authorization_key="formal_data_extraction")

    def test_file_loader_rejects_unbound_path_or_engineering_permission_before_open(self):
        fixture = self.controls_for_fake_artifact()
        data, hashes = boundary.load_controls(fixture.write())
        changed = json.loads(data["request"])
        changed["data_artifacts"]["D0"]["inputs"]["path"] = str(self.root / "other.json")
        changed_data = dict(data, request=boundary.canonical(changed))
        changed_hashes = dict(hashes, request=boundary.digest(changed_data["request"]))
        with patch.object(loading, "read_verified", bomb):
            with self.assertRaises(boundary.BoundaryError):
                loading.load_inputs(changed_data, changed_hashes, role="D0", authorization_key="formal_data_extraction")
            with self.assertRaises(boundary.BoundaryError):
                loading.load_inputs(data, hashes, role="D0", authorization_key="local_engineering_pilot")

    def test_actual_anchor_and_history_metadata_checked_before_ordinary_token_query(self):
        fixture = Fixture(self.root)
        scope = boundary.load_scope(fixture.write())
        backend = source.NuPlanInputs(scope, FakeProcessor, lambda *_: object())
        frames = backend.timeline(scope.parents[0])
        anchor = next(row for row in frames if row["timestamp_us"] == 3000000)
        history = extraction.history_window(frames, anchor)
        with patch.object(source, "readonly_queries", bomb):
            future_anchor = dict(anchor, pose_timestamp_us=3000001)
            with self.assertRaises(boundary.BoundaryError):
                backend.read_inputs(future_anchor, history)
            future_history = [dict(row) for row in history]
            future_history[-1]["pose_timestamp_us"] = 3000001
            with self.assertRaises(boundary.BoundaryError):
                backend.read_inputs(anchor, future_history)
            early_history = [dict(row) for row in history]
            early_history[0]["pose_timestamp_us"] = 999999
            with self.assertRaises(boundary.BoundaryError):
                backend.read_inputs(anchor, early_history)

    def test_full_A_pipeline_rejects_future_actual_pose_before_any_ordinary_query(self):
        fixture = Fixture(self.root)
        with closing(sqlite3.connect(str(fixture.database))) as db:
            db.execute("UPDATE ego_pose SET timestamp=timestamp+120000")
            db.commit()
        fixture.request["db_files"][0]["mtime_ns"] = fixture.database.stat().st_mtime_ns
        with patch.object(extraction, "_run_worker", ordinary_reader_bomb_worker):
            report = extraction.run(fixture.write(), self.root / "out")
        self.assertEqual(report["records"], 0)
        self.assertGreater(report["exclusions"], 0)
        self.assertFalse((self.root / "out" / "targets.json").exists())

    def test_deadline_terminates_processor_initialization_with_no_output(self):
        fixture = Fixture(self.root)
        fixture.request["max_seconds"] = 3
        entries = fixture.write()
        started = time.monotonic()
        with patch.object(extraction, "_run_worker", slow_initialization_worker):
            with self.assertRaisesRegex(boundary.BoundaryError, "time budget"):
                extraction.run(entries, self.root / "out")
        self.assertLess(time.monotonic() - started, 5)
        self.assertTrue((self.root / "initialization-entered").exists())
        self.assertFalse((self.root / "out").exists())

    def test_deadline_terminates_blocked_input_before_targets_or_output(self):
        fixture = Fixture(self.root, "D0")
        fixture.request["max_seconds"] = 3
        entries = fixture.write()
        started = time.monotonic()
        with patch.object(extraction, "_run_worker", slow_input_worker):
            with self.assertRaisesRegex(boundary.BoundaryError, "time budget"):
                extraction.run(entries, self.root / "out")
        self.assertLess(time.monotonic() - started, 5)
        self.assertTrue((self.root / "input-entered").exists())
        self.assertFalse((self.root / "target-read").exists())
        self.assertFalse((self.root / "out").exists())

    def test_post_input_deadline_recheck_prevents_target_call(self):
        fixture = Fixture(self.root, "D0")
        scope = boundary.load_scope(fixture.write())
        class Inputs(source.NuPlanInputs):
            def read_inputs(self, anchor, history):
                result = super().read_inputs(anchor, history)
                time.sleep(0.03)
                return result
        inputs = Inputs(scope, FakeProcessor, lambda *_: object())
        with patch.dict(sys.modules, fake_nuplan_modules()):
            with self.assertRaisesRegex(boundary.BoundaryError, "time budget"):
                extraction.extract(scope, inputs, type("Targets", (), {"read_targets": bomb})(),
                                   deadline=time.monotonic() + 0.02)

    def test_zero_lane_zero_neighbor_roundtrip_restores_empty_shapes(self):
        fixture = Fixture(self.root)
        with patch.object(extraction, "_run_worker", empty_map_worker):
            extraction.run(fixture.write(), self.root / "out")
        data, hashes = authorize_artifacts(fixture, self.root / "out", "A")
        rows = loading.load_inputs(data, hashes, role="A", authorization_key="formal_data_extraction")
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(row["agents"].shape, (1, 20, 9))
            self.assertEqual(row["matrix"].shape, (0, 20, 32))
            self.assertEqual(row["map_valid_mask"].shape, (0, 20))


if __name__ == "__main__":
    unittest.main()
