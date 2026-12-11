"""Synthetic tests for the MINI_ENGINEERING compatibility driver; no real data."""
import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

import mini_compat_driver_v1 as mini
from formal_data_boundary_v3 import BoundaryError

TOOLS = Path(__file__).resolve().parent
HISTORICAL, IN_ROLE, FIRST, LATER = ("2021.01.01.00.00.00_veh-01", "2021.01.02.00.00.00_veh-02",
                                     "2021.01.03.00.00.00_veh-03", "2021.01.04.00.00.00_veh-04")
T0 = 1_600_000_000_000_000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def timeline(db):
    """20 Hz frames for 30 s; poses 10 ms before lidar; a 5.2-5.6 s hole breaks one anchor's history."""
    frames = []
    for step in range(600):
        lidar = T0 + step * 50000
        if T0 + 5200000 <= lidar <= T0 + 5600000:
            continue
        frames.append({"timestamp_us": lidar, "pose_timestamp_us": lidar - 10000, "token": "%032x" % step, "db": db})
    return frames


class FakeInputs:
    """Input capability stub; reading anything at or after the anchor is a failure (future bomb)."""

    def __init__(self, scope):
        self.db = scope.db_files[0]

    def timeline(self, parent):
        return timeline(self.db)

    def read_inputs(self, anchor, history):
        if any(frame["timestamp_us"] >= anchor["timestamp_us"] for frame in history):
            raise AssertionError("future frame requested by the input path")
        agents = np.zeros((2, 20, 9), dtype=np.float32)
        agents[0, :, 0] = np.arange(20)
        agent_mask = np.zeros((2, 20), dtype=bool)
        agent_mask[0] = True
        agent_mask[1, 10:] = True
        agents[1, 10:, 1] = 1.0
        matrix = np.ones((3, 20, 32), dtype=np.float32)
        return agents, matrix, agent_mask, np.ones((3, 20), dtype=bool), (1.0, 2.0, 0.5)


def fake_factory(scope):
    return FakeInputs(scope)


class MiniDriverTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.out_root = root / "mini_compat"
        self.out_root.mkdir()
        db = root / (FIRST + "_00001_00100.db")
        db.write_bytes(b"synthetic")
        info = db.stat()
        self.db_row = {"path": str(db), "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
                       "parent_log": FIRST, "map_name": "us-nv-las-vegas-strip"}
        code = {name: sha((TOOLS / name).read_bytes()) for name in mini.REUSED_CODE}
        self.request = {"schema": "skillformer_mini_compat_request_v1", "namespace": "MINI_ENGINEERING",
                        "parent_log": FIRST, "db_files": [self.db_row],
                        "map_files": {"us-nv-las-vegas-strip": {}}, "max_records": 3, "max_seconds": 120,
                        "code_sha256": code}
        self.exposure = {"engineering_pilot_parents": [HISTORICAL, IN_ROLE, LATER, FIRST],
                         "engineering_pilot_parent_count": 4,
                         "historical_exclusion_source": {"excluded_parents": [HISTORICAL]}}
        self.parents = ("recording_id,role\n" + IN_ROLE + ",D0\n").encode()
        expires = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
        self.auth = {"authorized": True, "expires_at": expires, "code_sha256": code,
                     "output_root": str(self.out_root)}

    def tearDown(self):
        self.tmp.cleanup()

    def entries(self):
        root = Path(self.tmp.name)
        blobs = {"request": json.dumps(self.request).encode(), "exposure": json.dumps(self.exposure).encode(),
                 "parents": self.parents}
        auth = dict(self.auth, request_sha256=sha(blobs["request"]),
                    control_sha256={"exposure": sha(blobs["exposure"]), "parents": sha(blobs["parents"])})
        auth.update(self.auth_override if hasattr(self, "auth_override") else {})
        blobs["policy"] = json.dumps({"mini_compat_smoke": auth}).encode()
        result = {}
        for name, data in blobs.items():
            path = root / (name + ".ctl")
            path.write_bytes(data)
            result[name] = (str(path), sha(data))
        return result

    def refused(self, message, output=None):
        with self.assertRaisesRegex(BoundaryError, message):
            mini.run(self.entries(), output or self.out_root / "attempt", fake_factory)
        self.assertFalse((self.out_root / "attempt").exists())

    def test_end_to_end_three_input_records_and_skip(self):
        report = mini.run(self.entries(), self.out_root / "attempt", fake_factory)
        self.assertEqual(report["records"], 3)
        summary = json.loads((self.out_root / "attempt" / "summary.json").read_bytes())
        self.assertEqual(summary["label"], "EXPLORATORY_MINI_COMPATIBILITY")
        self.assertEqual([row["anchor_timestamp_us"] for row in summary["records"]],
                         [T0 + 2000000, T0 + 12000000, T0 + 17000000])
        self.assertEqual(summary["skipped_grid_points"],
                         [{"grid_timestamp_us": T0 + 7000000, "reason": "missing_history_grid"}])
        self.assertFalse(summary["future_or_target_read"] or summary["numeric_arrays_saved"])
        for row in summary["records"]:
            self.assertEqual((row["agents_shape"], row["matrix_shape"]), ([2, 20, 9], [3, 20, 32]))
            self.assertTrue(row["all_finite"] and row["formal_json_bytes"] > 0)
        self.assertNotIn("matrix", summary["records"][0])
        self.assertEqual(sorted(path.name for path in (self.out_root / "attempt").iterdir()), ["summary.json"])

    def test_parent_rule_refuses_historical_in_role_and_later_parents(self):
        for parent in (HISTORICAL, IN_ROLE, LATER):
            self.request["parent_log"] = parent
            self.db_row["parent_log"] = parent
            self.refused("first eligible engineering-pilot parent")

    def test_authorization_and_binding_refusals(self):
        self.auth_override = {"authorized": False}
        self.refused("not authorized")
        self.auth_override = {"expires_at": (datetime.now(timezone.utc) - timedelta(seconds=1)).isoformat()}
        self.refused("expired")
        self.auth_override = {"request_sha256": "0" * 64}
        self.refused("not authorized")
        del self.auth_override
        wrong = dict(self.auth["code_sha256"], **{"formal_time_grid_v3.py": "0" * 64})
        self.auth["code_sha256"] = self.request["code_sha256"] = wrong
        self.refused("SHA|sha|hash")

    def test_budget_and_output_refusals(self):
        self.request["max_records"] = 4
        self.refused("record budget")
        self.request["max_records"], self.request["max_seconds"] = 3, 601
        self.refused("time budget")
        self.request["max_seconds"] = 120
        (self.out_root / "attempt").mkdir()
        with self.assertRaisesRegex(BoundaryError, "new directory"):
            mini.run(self.entries(), self.out_root / "attempt", fake_factory)
        (self.out_root / "attempt").rmdir()
        self.refused("new directory", output=Path(self.tmp.name) / "elsewhere")

    def test_db_outside_parent_is_refused(self):
        self.db_row["path"] = str(Path(self.tmp.name) / (LATER + "_00001_00100.db"))
        self.refused("explicit file of the mini parent")

    def test_driver_has_no_target_or_future_capability(self):
        source = (TOOLS / "mini_compat_driver_v1.py").read_text(encoding="utf-8")
        for forbidden in ("NuPlanTargets", "read_targets", "load_targets", "future=", "train"):
            self.assertNotIn(forbidden, source.split('"""', 2)[2])


if __name__ == "__main__":
    unittest.main()
