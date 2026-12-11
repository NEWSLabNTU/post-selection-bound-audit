"""Synthetic round-3 regressions for the explicit user decisions; no real data."""
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v3 as boundary
import formal_data_extract_v3 as extraction
import formal_data_load_v3 as loading
import formal_nuplan_source_v3 as source
from formal_time_grid_v3 import sample_grid, validate_times, record_timing
from test_formal_data_v3 import (Fixture, authorize_artifacts, bomb, synthetic_d0_worker,
                                  synthetic_a_worker, REAL_WORKER, FakeProcessor, fake_nuplan_modules)
import sys


def no_numeric_worker(scope, output, deadline):
    with patch.object(source, "readonly_queries", bomb):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=lambda item: type("Targets", (), {"read_targets": bomb})())


def route_bomb_worker(scope, output, deadline):
    modules = fake_nuplan_modules()
    modules["nuplan.database.nuplan_db.nuplan_scenario_queries"].get_roadblock_ids_for_lidarpc_token_from_db = bomb
    with patch.dict(sys.modules, modules), patch.object(source.NuPlanTargets, "read_targets", bomb):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=bomb)


def metadata(anchor=3000000, pose_offset=0):
    a = {"timestamp_us": anchor, "pose_timestamp_us": anchor + pose_offset}
    history = [{"timestamp_us": anchor + i * 100000, "pose_timestamp_us": anchor + i * 100000}
               for i in range(-20, 0)]
    future = [{"timestamp_us": anchor + i * 100000, "pose_timestamp_us": anchor + i * 100000}
              for i in range(1, 31)]
    return a, history, future


def refresh_db(fixture):
    info = fixture.database.stat()
    fixture.request["db_files"][0].update(size_bytes=info.st_size, mtime_ns=info.st_mtime_ns)


class FinalRoundTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_missing_and_mismatched_tool_SHA_refuse_both_loaders_before_artifact_open(self):
        fixture = Fixture(self.root, "D0")
        for case in ("missing", "actual_mismatch"):
            data, hashes = boundary.load_controls(fixture.write())
            policy, request = json.loads(data["policy"]), json.loads(data["request"])
            auth = policy["formal_data_extraction"]
            if case == "missing":
                del auth["tool_sha256"]
            else:
                request["code_sha256"]["formal_data_load_v3.py"] = "0" * 64
                auth["tool_sha256"] = request["code_sha256"]
                data["request"] = boundary.canonical(request)
                hashes["request"] = boundary.digest(data["request"])
                auth["request_sha256"] = hashes["request"]
            data["policy"] = boundary.canonical(policy)
            hashes["policy"] = boundary.digest(data["policy"])
            with self.subTest(case=case), patch.object(loading, "read_verified", side_effect=bomb) as opened:
                with self.assertRaises(boundary.BoundaryError):
                    loading.load_inputs(data, hashes, role="D0", authorization_key="formal_data_extraction")
                with self.assertRaises(boundary.BoundaryError):
                    loading.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction", input_records=[])
                opened.assert_not_called()

    def test_nearest_tie_earlier_and_strict_tolerance(self):
        frames = [{"timestamp_us": value} for value in (950000, 1050000)]
        self.assertEqual(sample_grid(frames, [1000000])[0]["timestamp_us"], 950000)
        self.assertIsNone(sample_grid([{"timestamp_us": 850000}], [1000000]))

    def test_anchor_pose_on_either_side_and_causal_constraints(self):
        for delta in (-20000, 20000):
            a, h, f = metadata(pose_offset=delta)
            self.assertIsNone(validate_times(a, h, f))
        a, h, f = metadata(pose_offset=100000)
        self.assertEqual(validate_times(a, future=f), "future_pose_order_or_gap")
        a, h, f = metadata(pose_offset=-100000)
        self.assertEqual(validate_times(a, h, f), "history_pose_order_or_gap")
        a, h, f = metadata(pose_offset=20000)
        for row in h:
            row["pose_timestamp_us"] += 100001
        self.assertEqual(validate_times(a, h), "history_after_anchor_lidar")
        a, h, f = metadata(pose_offset=-20000)
        for row in f:
            row["pose_timestamp_us"] -= 100000
        self.assertEqual(validate_times(a, future=f), "future_not_after_anchor_lidar")

    def test_110ms_and_compressed_future_rejected_by_pointwise_rule(self):
        for step in (110000, 10000):
            a, h, f = metadata()
            for i, frame in enumerate(f, 1):
                frame["pose_timestamp_us"] = a["timestamp_us"] + i * step
            self.assertEqual(validate_times(a, h, f), "future_grid_offset")

    def test_lidar_and_pose_offsets_have_same_strict_boundary(self):
        a, h, f = metadata()
        h[0]["timestamp_us"] -= 150000
        self.assertEqual(validate_times(a, h, f), "history_grid_offset")
        a, h, f = metadata()
        f[-1]["pose_timestamp_us"] += 150000
        self.assertEqual(validate_times(a, h, f), "future_grid_offset")

    def test_jittered_20Hz_pipeline_roundtrip_no_false_overlap(self):
        fixture = Fixture(self.root, "D0")
        rng = np.random.default_rng(707)
        with closing(sqlite3.connect(str(fixture.database))) as db:
            for i in range(241):
                token = i.to_bytes(8, "big")
                lidar = 1000000 + i * 50000 + int(rng.integers(-2000, 2001))
                pose = lidar + int(rng.integers(-2000, 2001))
                db.execute("UPDATE lidar_pc SET timestamp=? WHERE token=?", (lidar, token))
                db.execute("UPDATE ego_pose SET timestamp=? WHERE token=?", (pose, token))
            db.commit()
        refresh_db(fixture)
        with patch.object(extraction, "_run_worker", synthetic_d0_worker):
            report = extraction.run(fixture.write(), self.root / "jitter")
        self.assertEqual(report["records"], 2)
        reasons = json.loads((self.root / "jitter" / "exclusions.json").read_bytes())["exclusions"]
        self.assertFalse(any("overlap" in item["reason"] for item in reasons))
        data, hashes = authorize_artifacts(fixture, self.root / "jitter", "D0")
        inputs = loading.load_inputs(data, hashes, role="D0", authorization_key="formal_data_extraction")
        targets = loading.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction", input_records=inputs)
        self.assertEqual(set(targets), {row["record_id"] for row in inputs})
        for row in inputs:
            offsets = np.asarray(row["history_lidar_timestamps_us"]) - (row["anchor_timestamp_us"] + np.arange(-20, 0) * 100000)
            self.assertLessEqual(int(np.abs(offsets).max()), 4000)

    def test_single_dropped_frame_uses_nearest_but_wide_gap_is_invalid(self):
        frames = [{"timestamp_us": v, "pose_timestamp_us": v} for v in range(1000000, 6050001, 50000)]
        frames = [row for row in frames if row["timestamp_us"] != 4000000]
        a, h, _ = metadata()
        f = sample_grid(frames, range(3100000, 6000001, 100000))
        self.assertEqual(f[9]["timestamp_us"], 3950000)
        self.assertIsNone(validate_times(a, h, f))
        frames = [row for row in frames if not 3800000 <= row["timestamp_us"] <= 4200000]
        self.assertIsNone(sample_grid(frames, range(3100000, 6000001, 100000)))
        self.assertEqual(validate_times(a, h, []), "missing_future_grid")

    def test_invalid_extraction_and_loader_agree_without_numeric_queries(self):
        fixture = Fixture(self.root, "D0")
        with patch.object(extraction, "_run_worker", synthetic_d0_worker):
            extraction.run(fixture.write(), self.root / "baseline")
        baseline = self.root / "baseline"
        inputs = json.loads((baseline / "inputs.json").read_bytes())
        targets = json.loads((baseline / "targets.json").read_bytes())
        record = min(inputs["records"], key=lambda row: row["anchor_timestamp_us"])
        target = next(row for row in targets["records"] if row["record_id"] == record["record_id"])
        for step in (110000, 10000):
            with self.subTest(step=step):
                modified = dict(target, pose_timestamps_us=[3000000 + i * step for i in range(1, 31)])
                expected = validate_times(*record_timing(record, modified))
                self.assertEqual(expected, "future_grid_offset")
                bundle = dict(targets, records=[modified])
                path = self.root / ("target-" + str(step) + ".json")
                path.write_bytes(boundary.canonical(bundle))
                fixture.request["data_artifacts"] = {"D0": {"targets": {
                    "path": str(path), "sha256": boundary.digest(path.read_bytes()), "parent_logs": [fixture.names["D0"]]}}}
                data, hashes = boundary.load_controls(fixture.write())
                with self.assertRaisesRegex(boundary.BoundaryError, expected):
                    loading.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction", input_records=[record])
                with closing(sqlite3.connect(str(fixture.database))) as db:
                    db.execute("DELETE FROM lidar_pc WHERE timestamp>7000000")
                    for i in range(1, 61):
                        token = (40 + i).to_bytes(8, "big")
                        db.execute("UPDATE ego_pose SET timestamp=? WHERE token=?", (3000000 + i * step // 2, token))
                    db.commit()
                refresh_db(fixture)
                with patch.object(extraction, "_run_worker", no_numeric_worker):
                    result = extraction.run(fixture.write(), self.root / ("invalid-" + str(step)))
                self.assertEqual(result["records"], 0)
                excluded = json.loads((self.root / ("invalid-" + str(step)) / "exclusions.json").read_bytes())["exclusions"]
                self.assertEqual([item["reason"] for item in excluded], [expected])

    def test_A_pipeline_and_loader_accept_anchor_pose_before_and_after_lidar(self):
        fixture = Fixture(self.root)
        for delta in (-20000, 20000):
            with closing(sqlite3.connect(str(fixture.database))) as db:
                db.execute("UPDATE ego_pose SET timestamp=? WHERE token=?", (3000000 + delta, (40).to_bytes(8, "big")))
                db.commit()
            refresh_db(fixture)
            output = self.root / ("anchor-" + str(delta))
            with patch.object(extraction, "_run_worker", synthetic_a_worker):
                self.assertEqual(extraction.run(fixture.write(), output)["records"], 3)
            data, hashes = authorize_artifacts(fixture, output, "A")
            rows = loading.load_inputs(data, hashes, role="A", authorization_key="formal_data_extraction")
            row = min(rows, key=lambda item: item["anchor_timestamp_us"])
            self.assertEqual(row["anchor_pose_timestamp_us"], 3000000 + delta)

    def test_route_and_future_readers_are_bombs_for_A_pipeline(self):
        fixture = Fixture(self.root)
        with patch.object(extraction, "_run_worker", route_bomb_worker):
            report = extraction.run(fixture.write(), self.root / "input")
        self.assertEqual(report["records"], 3)
        self.assertFalse(hasattr(source.InputScenario, "get_route_roadblock_ids"))


if __name__ == "__main__":
    unittest.main()
