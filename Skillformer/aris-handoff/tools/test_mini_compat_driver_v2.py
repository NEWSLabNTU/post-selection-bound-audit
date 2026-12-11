"""Synthetic tests for the MINI_ENGINEERING compatibility driver v2; no real data."""
import ast
import hashlib
import json
import os
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import numpy as np

import mini_compat_driver_v2 as mini
from formal_data_boundary_v3 import BoundaryError, Scope
from formal_data_extract_v3 import extract

TOOLS = Path(__file__).resolve().parent
HISTORICAL, IN_ROLE, FIRST, LATER = ("2021.01.01.00.00.00_veh-01", "2021.01.02.00.00.00_veh-02",
                                     "2021.01.03.00.00.00_veh-03", "2021.01.04.00.00.00_veh-04")
T0 = 1_600_000_000_000_000
S = 1_000_000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def timeline(db, variant="hole"):
    """20 Hz frames for 30 s, poses 10 ms before lidar, plus one defect per variant."""
    step_us = 300000 if variant == "no_origin" else 50000
    frames = []
    for step in range(30 * S // step_us):
        lidar = T0 + step * step_us
        pose = lidar - 10000
        if variant == "hole" and T0 + 5200000 <= lidar <= T0 + 5600000:
            continue
        if variant == "anchor_offset" and lidar == T0 + 12 * S:
            pose = lidar - 200000
        if variant == "pose_gap" and lidar == T0 + 6 * S:
            pose = lidar + 120000
        frames.append({"timestamp_us": lidar, "pose_timestamp_us": pose, "token": "%032x" % step, "db": db})
    return frames


class FakeInputs:
    """Input stub: reading at/after the anchor, or past the record budget, is a failure."""

    def __init__(self, scope, variant="hole", limit=3, touch=False):
        self.db, self.variant, self.limit, self.touch, self.calls = scope.db_files[0], variant, limit, touch, 0

    def timeline(self, parent):
        if self.touch:
            info = os.stat(self.db["path"])
            os.utime(self.db["path"], ns=(info.st_atime_ns, info.st_mtime_ns + 10 ** 9))
        return timeline(self.db, self.variant)

    def read_inputs(self, anchor, history):
        self.calls += 1
        if self.limit is not None and self.calls > self.limit:
            raise AssertionError("inputs read beyond the record budget")
        if any(frame["timestamp_us"] >= anchor["timestamp_us"] for frame in history):
            raise AssertionError("future frame requested by the input path")
        agents = np.zeros((2, 20, 9), dtype=np.float32)
        agents[0, :, 0] = np.arange(20)
        agent_mask = np.zeros((2, 20), dtype=bool)
        agent_mask[0] = True
        agent_mask[1, 10:] = True
        agents[1, 10:, 1] = 1.0
        return agents, np.ones((3, 20, 32), dtype=np.float32), agent_mask, np.ones((3, 20), dtype=bool), (1.0, 2.0, 0.5)


def fake_factory(scope):
    return FakeInputs(scope)


def touching_factory(scope):
    return FakeInputs(scope, touch=True)


class MiniDriverV2Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out_root = self.root / "mini_compat"
        self.out_root.mkdir()
        self.output = self.out_root / "attempt"
        db = self.root / (FIRST + "_00001_00100.db")
        db.write_bytes(b"synthetic")
        info = db.stat()
        self.db_row = {"path": str(db), "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
                       "parent_log": FIRST, "map_name": "us-nv-las-vegas-strip"}
        self.code = {name: sha((TOOLS / name).read_bytes()) for name in mini.REUSED_CODE}
        self.request = {"schema": "skillformer_mini_compat_request_v2", "namespace": "MINI_ENGINEERING",
                        "parent_log": FIRST, "parent_shard_count": 1, "db_files": [self.db_row],
                        "map_files": {"us-nv-las-vegas-strip": {}}, "map_metadata": {},
                        "map_version": "nuplan-maps-v1.0", "processor_sources": {}, "processor_config": {},
                        "sampling_rule": "nearest_grid_v3", "max_records": 3, "max_seconds": 120,
                        "output_dir": str(self.output), "code_sha256": dict(self.code)}
        self.exposure = {"schema": "skillformer_p0_history_exposure_v1",
                         "engineering_pilot_parents": [HISTORICAL, IN_ROLE, LATER, FIRST],
                         "engineering_pilot_parent_count": 4,
                         "historical_exclusion_source": {"excluded_parents": [HISTORICAL], "excluded_parent_count": 1}}
        self.parents = ("recording_id,role\n" + IN_ROLE + ",D0\n").encode()
        self.auth = {"authorized": True, "expires_at": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat(),
                     "code_sha256": dict(self.code), "output_dir": str(self.output), "parent_shard_count": 1}
        self.auth_override = {}

    def tearDown(self):
        self.tmp.cleanup()

    def entries(self):
        blobs = {"request": json.dumps(self.request).encode(), "exposure": json.dumps(self.exposure).encode(),
                 "parents": self.parents}
        auth = dict(self.auth, request_sha256=sha(blobs["request"]),
                    control_sha256={"exposure": sha(blobs["exposure"]), "parents": sha(blobs["parents"])})
        auth.update(self.auth_override)
        blobs["policy"] = json.dumps({"mini_compat_smoke": auth}).encode()
        result = {}
        for name, data in blobs.items():
            path = self.root / (name + ".ctl")
            path.write_bytes(data)
            result[name] = (str(path), sha(data))
        return result

    def refused(self, message):
        """The refusal must happen in the parent: the supervisor is never started, nothing is claimed."""
        output = Path(self.request["output_dir"])
        existed = output.exists()
        with mock.patch.object(mini, "bounded_call", side_effect=AssertionError("child was started")):
            with self.assertRaisesRegex((BoundaryError, KeyError, ValueError, TypeError), message):
                mini.run(self.entries(), fake_factory)
        self.assertEqual(output.exists(), existed)

    def test_end_to_end_three_records_summary_and_rename(self):
        report = mini.run(self.entries(), fake_factory)
        self.assertEqual(report["records"], 3)
        self.assertEqual(sorted(path.name for path in self.output.iterdir()), ["summary.json"])
        summary = json.loads((self.output / "summary.json").read_bytes())
        self.assertEqual(sha((self.output / "summary.json").read_bytes()), report["summary_sha256"])
        self.assertEqual(summary["label"], "EXPLORATORY_MINI_COMPATIBILITY")
        self.assertEqual([row["anchor_timestamp_us"] for row in summary["records"]], [T0 + 2 * S, T0 + 12 * S, T0 + 17 * S])
        self.assertEqual(summary["skipped_grid_points"], [{"grid_timestamp_us": T0 + 7 * S, "reason": "missing_history_grid"}])
        self.assertEqual([row["includes_warmup"] for row in summary["records"]], [True, False, False])
        self.assertEqual((summary["db_basenames"], summary["shard_count"]), ([Path(self.db_row["path"]).name], 1))
        self.assertEqual(summary["timeline_first_last_us"][0], T0)
        self.assertIn("numpy", summary["environment"]["packages"])
        for key in ("setup_seconds", "timeline_seconds", "child_elapsed_seconds"):
            self.assertGreaterEqual(summary[key], 0)
        row = summary["records"][0]
        self.assertEqual((row["agents_shape"], row["matrix_shape"], row["map_lanes"]), ([2, 20, 9], [3, 20, 32], 3))
        self.assertFalse(summary["future_pose_values_or_targets_read"] or summary["numeric_arrays_saved"])
        self.assertNotIn("matrix", row)

    def test_second_attempt_is_refused_before_spawn(self):
        mini.run(self.entries(), fake_factory)
        self.refused("approved new directory")

    def test_source_change_during_run_leaves_no_summary(self):
        with self.assertRaisesRegex(BoundaryError, "size/mtime changed"):
            mini.run(self.entries(), touching_factory)
        self.assertFalse((self.output / "summary.json").exists())

    def test_parent_rule(self):
        for parent in (HISTORICAL, IN_ROLE, LATER):
            self.request["parent_log"] = self.db_row["parent_log"] = parent
            self.refused("first eligible engineering-pilot parent")

    def test_ledger_and_csv_validation(self):
        cases = [("schema", "other", "ledger schema"), ("engineering_pilot_parent_count", 5, "pilot exposure ledger")]
        for key, value, message in cases:
            original = self.exposure[key]
            self.exposure[key] = value
            self.refused(message)
            self.exposure[key] = original
        self.exposure["historical_exclusion_source"]["excluded_parent_count"] = 2
        self.refused("historical exclusion list")
        self.exposure["historical_exclusion_source"]["excluded_parent_count"] = 1
        self.exposure["engineering_pilot_parents"][2] = "2021.01.04.00.00.00_veh-04_extra"
        self.refused("name format")
        self.exposure["engineering_pilot_parents"][2] = LATER
        for csv_bytes in (b"recording_id,role\n", ("recording_id,role\n" + IN_ROLE + ",C\n").encode()):
            self.parents = csv_bytes
            self.refused("parents CSV")

    def test_authorization_and_binding(self):
        now = datetime.now(timezone.utc)
        for override, message in (({"authorized": False}, "not authorized"),
                                  ({"expires_at": (now - timedelta(seconds=1)).isoformat()}, "expired"),
                                  ({"expires_at": (now + timedelta(hours=1)).replace(tzinfo=None).isoformat()}, "expired"),
                                  ({"request_sha256": "0" * 64}, "not authorized"),
                                  ({"control_sha256": {"exposure": "0" * 64, "parents": "0" * 64}}, "exposure/parent")):
            self.auth_override = override
            self.refused(message)
        self.auth_override = {}
        missing = {name: value for name, value in self.code.items() if name != "formal_time_grid_v3.py"}
        self.auth["code_sha256"] = self.request["code_sha256"] = missing
        self.refused("code binding")
        self.auth["code_sha256"] = dict(self.code, **{"formal_time_grid_v3.py": "0" * 64})
        self.request["code_sha256"] = dict(self.code)
        self.refused("code binding")
        self.auth["code_sha256"] = self.request["code_sha256"] = dict(self.code, **{"formal_time_grid_v3.py": "0" * 64})
        self.refused("SHA|sha|hash|digest")

    def test_request_shape_and_budgets(self):
        for key, value, message in (("role", "A", "missing or extra"), ("schema", "x", "nearest_grid_v3 request"),
                                    ("namespace", "D0", "nearest_grid_v3 request"),
                                    ("sampling_rule", "first_at_or_after_grid_v2", "nearest_grid_v3 request"),
                                    ("max_records", 0, "record budget"), ("max_records", True, "record budget"),
                                    ("max_records", 4, "record budget"), ("max_seconds", 0, "time budget"),
                                    ("max_seconds", float("nan"), "time budget"), ("max_seconds", 601, "time budget"),
                                    ("parent_shard_count", 2, "approved shard set")):
            original = self.request.get(key, None)
            self.request[key] = value
            self.refused(message)
            if original is None:
                del self.request[key]
            else:
                self.request[key] = original

    def test_db_validation(self):
        good = dict(self.db_row)
        for change, message in (({"path": FIRST + "_00001_00100.db"}, "regular file"),
                                ({"path": str(self.root / (LATER + "_00001_00100.db"))}, "regular file"),
                                ({"path": str(self.root / (FIRST + "_missing.db"))}, "regular file"),
                                ({"size_bytes": good["size_bytes"] + 1}, "differs from the request"),
                                ({"mtime_ns": good["mtime_ns"] + 1}, "differs from the request"),
                                ({"size_bytes": 0}, "size/mtime missing"),
                                ({"map_name": "sg-one-north"}, "map whitelist")):
            self.db_row.clear()
            self.db_row.update(dict(good, **change))
            self.refused(message)
        self.db_row.clear()
        self.db_row.update(good)
        link = self.root / (FIRST + "_00200_00300.db")
        try:
            link.symlink_to(Path(good["path"]))
        except OSError:
            return  # Symlink creation needs privileges on some Windows hosts.
        self.db_row["path"] = str(link)
        self.refused("regular file")

    def test_output_binding(self):
        self.request["output_dir"] = str(self.out_root / "other")
        self.refused("approved new directory")
        self.request["output_dir"] = self.auth["output_dir"] = str(self.root / "no_such_parent" / "attempt")
        self.refused("approved new directory")

    def test_matches_formal_input_path(self):
        """Differential check against formal extract for role A on the same synthetic timelines."""
        expires = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
        for variant in ("hole", "anchor_offset", "pose_gap", "no_origin"):
            formal_scope = Scope("A", (FIRST,), (self.db_row,), {"max_records": 1000, "max_seconds": 60,
                                 "sampling_rule": "nearest_grid_v3"}, {"freeze": "0" * 64}, expires)
            products, _, _ = extract(formal_scope, FakeInputs(formal_scope, variant, limit=None), None,
                                     deadline=time.monotonic() + 60)
            formal_anchors = sorted(row["anchor_timestamp_us"] for row in json.loads(products["inputs.json"])["records"])
            formal_excluded = [{"grid_timestamp_us": row["grid_timestamp_us"], "reason": row["reason"]}
                               for row in json.loads(products["exclusions.json"])["exclusions"]]
            mini_scope = Scope("MINI_ENGINEERING", (FIRST,), (self.db_row,), self.request, {}, expires)
            output = self.out_root / variant
            output.mkdir()
            mini._worker(mini_scope, output, time.monotonic() + 60, lambda scope, v=variant: FakeInputs(scope, v))
            summary = json.loads((output / "summary.json.partial").read_bytes())
            mini_anchors = [row["anchor_timestamp_us"] for row in summary["records"]]
            self.assertEqual(mini_anchors, formal_anchors[:3], variant)
            cutoff = mini_anchors[-1] if len(mini_anchors) == 3 else float("inf")
            self.assertEqual(summary["skipped_grid_points"],
                             [row for row in formal_excluded if row["grid_timestamp_us"] < cutoff], variant)

    def test_variants_exercise_each_exclusion(self):
        expires = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
        seen = set()
        for variant in ("hole", "anchor_offset", "pose_gap", "no_origin"):
            output = self.out_root / ("x_" + variant)
            output.mkdir()
            scope = Scope("MINI_ENGINEERING", (FIRST,), (self.db_row,), self.request, {}, expires)
            mini._worker(scope, output, time.monotonic() + 60, lambda s, v=variant: FakeInputs(s, v))
            seen.update(row["reason"] for row in json.loads((output / "summary.json.partial").read_bytes())["skipped_grid_points"])
        self.assertTrue({"missing_history_grid", "anchor_grid_offset", "history_pose_order_or_gap",
                         "missing_anchor_grid"} <= seen, seen)

    def test_imports_and_calls_have_no_target_or_future_path(self):
        tree = ast.parse((TOOLS / "mini_compat_driver_v2.py").read_text(encoding="utf-8"))
        imported = {(node.module, alias.name) for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
                    for alias in node.names}
        self.assertEqual({name for module, name in imported if module == "formal_data_extract_v3"}, {"anchors", "input_row"})
        self.assertEqual({name for module, name in imported if module == "formal_nuplan_source_v3"},
                         {"NuPlanInputs", "make_processor"})
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "validate_times":
                self.assertNotIn("future", {keyword.arg for keyword in node.keywords})
            self.assertFalse(isinstance(node, ast.Name) and node.id in {"NuPlanTargets", "extract"})


if __name__ == "__main__":
    unittest.main()
