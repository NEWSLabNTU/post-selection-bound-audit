"""A input-only future-metadata gate tests under the user's 2026-11-01 clarification.

Synthetic data only. Production implementation files are imported unchanged.
The suite is fail-fast because failure of test 01 or 02 is a hard stop.

Coverage boundaries are intentional and reported in AUDIT:

* tests 01/02 use the real v5 per-parent extractor, real NuPlanInputs.timeline,
  read_inputs and formal_nuplan_sql_v3 read-only executor;
* test 06 uses the real worker v11, supervisor v9/wrapper chain and receipt v3,
  but its extractor body is the existing synthetic stand-in;
* no single test joins the real Windows driver, SSH transport, real extractor
  and receipt in one process chain. Nothing here is represented as that.
"""
from __future__ import annotations

import json
import sqlite3
import sys
import tempfile
import time
import types
import unittest
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import formal_data_boundary_v5 as boundary5
import formal_nuplan_source_v3 as source
from formal_data_extract_v3 import anchors
from formal_time_grid_v3 import sample_grid, validate_times
from test_formal_data_v3 import FakeProcessor, bomb, fake_nuplan_modules
from test_formal_scaleup_v5 import NAMES, REAL_V4, World, inputs_factory


# formal_nuplan_sql_v3.readonly_queries() replaces these names in cloned
# query-function globals with the production read-only executors.
execute_one = None
execute_many = None

AUDIT = {
    "schema": "skillformer_first_real_a_chain_coverage_v2_audit",
    "synthetic_only": True,
    "production_implementation_modified": False,
    "A_future_read_field_meaning": (
        "false means no future coordinates, heading, object data, or targets; "
        "it does not mean no future timestamp metadata"
    ),
    "method_disclosure": (
        "A timeline reads future lidar_pc.timestamp and ego_pose.timestamp metadata. "
        "Future lidar timestamps are structural. Cross-shard timestamp conflicts and "
        "non-integer timestamps can fail closed. A missing ego_pose row is removed by "
        "the inner join and remains subject to a separate user decision."
    ),
    "full_chain_boundary": (
        "real extractor path and real worker/supervisor/receipt path are exercised, "
        "but not as one driver-to-receipt chain; worker test uses a synthetic extractor"
    ),
}


def _normalize(value):
    if isinstance(value, sqlite3.Row):
        return {key: _normalize(value[key]) for key in value.keys()}
    if isinstance(value, bytes):
        return {"hex": value.hex()}
    if isinstance(value, tuple):
        return [_normalize(item) for item in value]
    if isinstance(value, list):
        return [_normalize(item) for item in value]
    return value


class LoggedCursor:
    def __init__(self, cursor, query, parameters, log):
        self._cursor = cursor
        self._query = query
        self._parameters = parameters
        self._log = log

    def _record(self, operation, rows):
        self._log.append({
            "operation": operation,
            "sql": self._query,
            "parameters": _normalize(self._parameters),
            "rows": _normalize(rows),
        })

    def fetchall(self):
        rows = self._cursor.fetchall()
        self._record("fetchall", rows)
        return rows

    def fetchone(self):
        row = self._cursor.fetchone()
        self._record("fetchone", [] if row is None else [row])
        return row

    def __iter__(self):
        rows = list(self._cursor)
        self._record("iterate", rows)
        return iter(rows)

    def close(self):
        return self._cursor.close()


class LoggedConnection:
    def __init__(self, connection, log):
        self._connection = connection
        self._log = log

    @property
    def row_factory(self):
        return self._connection.row_factory

    @row_factory.setter
    def row_factory(self, value):
        self._connection.row_factory = value

    def set_authorizer(self, value):
        return self._connection.set_authorizer(value)

    def execute(self, query, parameters=()):
        cursor = self._connection.execute(query, parameters)
        return LoggedCursor(cursor, query, parameters, self._log)

    def close(self):
        return self._connection.close()


def probe_ego_state(db_file, token):
    row = execute_one(
        "SELECT ep.x AS x, ep.y AS y, ep.heading AS heading "
        "FROM lidar_pc lp JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
        "WHERE lower(hex(lp.token))=?",
        (token.lower(),), db_file)
    if row is None:
        raise AssertionError("synthetic ego row is absent")
    return SimpleNamespace(rear_axle=SimpleNamespace(
        x=float(row["x"]), y=float(row["y"]), heading=float(row["heading"])))


def probe_objects(db_file, token):
    rows = list(execute_many(
        "SELECT lb.track_token AS track_token, lb.x AS object_x, lb.y AS object_y "
        "FROM lidar_box lb JOIN lidar_pc lp ON lb.lidar_pc_token=lp.token "
        "WHERE lower(hex(lp.token))=? ORDER BY lb.track_token",
        (token.lower(),), db_file))
    return [SimpleNamespace(track_token=row["track_token"]) for row in rows]


def probe_traffic_lights(db_file, token):
    return list(execute_many(
        "SELECT tls.status AS status FROM traffic_light_status tls "
        "JOIN lidar_pc lp ON tls.lidar_pc_token=lp.token "
        "WHERE lower(hex(lp.token))=? ORDER BY tls.status",
        (token.lower(),), db_file))


def probe_nuplan_modules():
    modules = fake_nuplan_modules()
    query_module = modules["nuplan.database.nuplan_db.nuplan_scenario_queries"]
    query_module.get_ego_state_for_lidarpc_token_from_db = probe_ego_state
    query_module.get_tracked_objects_for_lidarpc_token_from_db = probe_objects
    query_module.get_traffic_light_status_for_lidarpc_token_from_db = probe_traffic_lights
    return modules


def make_role_dir(root, role="A"):
    role_dir = Path(root) / role
    role_dir.mkdir(parents=True)
    (role_dir / "inputs").mkdir()
    (role_dir / "exclusions").mkdir()
    return role_dir


def files_under(root):
    root = Path(root)
    return {str(path.relative_to(root)).replace("\\", "/"): path.read_bytes()
            for path in sorted(root.rglob("*")) if path.is_file()}


def accepted_windows(frames):
    result = []
    for desired, anchor in anchors(frames):
        if anchor is None:
            continue
        history = sample_grid(
            frames, range(anchor["timestamp_us"] - 2_000_000,
                          anchor["timestamp_us"], 100_000))
        if validate_times(anchor, history=history or []) is None:
            result.append((desired, anchor, history))
    return result


def refresh_db_identity(world, parent):
    path = Path(world.dbs[parent]["path"])
    info = path.stat()
    world.dbs[parent]["size_bytes"] = info.st_size
    world.dbs[parent]["mtime_ns"] = info.st_mtime_ns


def simple_db(path, parent, rows):
    with closing(sqlite3.connect(str(path))) as db:
        db.execute("CREATE TABLE log(logfile TEXT)")
        db.execute("INSERT INTO log VALUES (?)", (parent,))
        db.execute("CREATE TABLE ego_pose(token BLOB, timestamp)")
        db.execute("CREATE TABLE lidar_pc(token BLOB, timestamp, ego_pose_token BLOB)")
        for token, lidar_time, pose_time, include_pose in rows:
            if include_pose:
                db.execute("INSERT INTO ego_pose VALUES (?, ?)", (token, pose_time))
            db.execute("INSERT INTO lidar_pc VALUES (?, ?, ?)", (token, lidar_time, token))
        db.commit()


class SimpleScope:
    def __init__(self, parent, files):
        self.parents = [parent]
        self.db_files = [{"parent_log": parent, "path": str(Path(path).resolve()),
                          "map_name": "fake"} for path in files]

    def check_db(self, item):
        return Path(item["path"])


class FirstRealACoverageV2Tests(unittest.TestCase):
    @classmethod
    def tearDownClass(cls):
        print("A_COVERAGE_V2_AUDIT=" + json.dumps(
            AUDIT, sort_keys=True, ensure_ascii=True, separators=(",", ":")))

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def _scope(self, world, tag):
        return boundary5.load_scope(world.extraction(tag, "A", 4))

    def test_01_real_a_extractor_pose_timestamp_invariance_outside_history_windows(self):
        base_root, changed_root = self.root / "base", self.root / "changed"
        base_root.mkdir()
        changed_root.mkdir()
        baseline, changed = World(base_root), World(changed_root)
        parent = NAMES["A"][0]
        base_scope = self._scope(baseline, "baseline")
        frames = source.NuPlanInputs(
            base_scope, FakeProcessor, lambda *_: object()).timeline(parent)
        windows = accepted_windows(frames)
        self.assertGreaterEqual(len(windows), 2)
        _, anchor, _ = windows[0]
        _, next_anchor, _ = windows[1]
        mutation_start = anchor["timestamp_us"]
        next_history_start = next_anchor["timestamp_us"] - 2_000_000
        self.assertEqual(next_history_start - mutation_start, 3_000_000)
        selected = [frame for frame in frames
                    if mutation_start < frame["timestamp_us"] < next_history_start]
        self.assertGreater(len(selected), 0)

        used_tokens = set()
        for _, item_anchor, history in windows:
            used_tokens.add(item_anchor["token"])
            used_tokens.update(frame["token"] for frame in history)
        selected_tokens = {frame["token"] for frame in selected}
        self.assertTrue(selected_tokens.isdisjoint(used_tokens))

        changed_db = Path(changed.dbs[parent]["path"])
        with closing(sqlite3.connect(str(changed_db))) as db:
            for frame in selected:
                db.execute("UPDATE ego_pose SET timestamp=timestamp+17000 WHERE token=?",
                           (bytes.fromhex(frame["token"]),))
            db.commit()
        refresh_db_identity(changed, parent)
        changed_scope = self._scope(changed, "changed")

        left_dir = make_role_dir(self.root / "out_left")
        right_dir = make_role_dir(self.root / "out_right")
        with patch.dict(sys.modules, fake_nuplan_modules()):
            left_summary = REAL_V4(
                base_scope, parent, left_dir, time.monotonic() + 60, 100,
                input_factory=inputs_factory, target_factory=bomb)
        with patch.dict(sys.modules, fake_nuplan_modules()):
            right_summary = REAL_V4(
                changed_scope, parent, right_dir, time.monotonic() + 60, 100,
                input_factory=inputs_factory, target_factory=bomb)

        self.assertEqual(left_summary, right_summary)
        self.assertEqual(files_under(left_dir), files_under(right_dir))
        AUDIT["pose_timestamp_invariance"] = {
            "status": "PASS",
            "parent_log": parent,
            "compared_anchor_timestamps_us": [row[1]["timestamp_us"] for row in windows],
            "selected_anchor_timestamp_us": mutation_start,
            "next_anchor_timestamp_us": next_anchor["timestamp_us"],
            "excluded_next_history_boundary_us": next_history_start,
            "mutated_future_frame_count": len(selected),
            "mutation_delta_us": 17000,
            "selected_tokens_disjoint_from_all_accepted_anchor_and_history_tokens": True,
            "comparison": (
                "parent summary, accepted record files, exclusion file, record identities, "
                "accepted/excluded counts and every emitted per-parent byte"
            ),
        }

    def test_02_real_a_sql_and_rows_probe_excludes_future_values_and_targets(self):
        world_root = self.root / "probe_world"
        world_root.mkdir()
        world = World(world_root)
        parent = NAMES["A"][0]
        db_path = Path(world.dbs[parent]["path"])

        synthetic_frames = [{
            "timestamp_us": 1_000_000 + index * 50_000,
            "pose_timestamp_us": 1_000_000 + index * 50_000 - 7_000,
            "token": index.to_bytes(8, "big").hex(),
            "db": world.dbs[parent],
        } for index in range(361)]
        windows = accepted_windows(synthetic_frames)
        self.assertGreaterEqual(len(windows), 2)
        _, anchor, _ = windows[0]
        _, next_anchor, _ = windows[1]
        next_history_start = next_anchor["timestamp_us"] - 2_000_000
        future_only = [frame for frame in synthetic_frames
                       if anchor["timestamp_us"] < frame["timestamp_us"] < next_history_start]
        future_tokens = {frame["token"] for frame in future_only}
        self.assertTrue(future_tokens)

        with closing(sqlite3.connect(str(db_path))) as db:
            db.execute("ALTER TABLE ego_pose ADD COLUMN x REAL")
            db.execute("ALTER TABLE ego_pose ADD COLUMN y REAL")
            db.execute("ALTER TABLE ego_pose ADD COLUMN heading REAL")
            db.execute("CREATE TABLE lidar_box(lidar_pc_token BLOB, track_token TEXT, x REAL, y REAL)")
            db.execute("CREATE TABLE traffic_light_status(lidar_pc_token BLOB, status TEXT)")
            db.execute("CREATE TABLE future_target(lidar_pc_token BLOB, target_x REAL, target_y REAL)")
            for index, frame in enumerate(synthetic_frames):
                token = bytes.fromhex(frame["token"])
                is_future = frame["token"] in future_tokens
                coordinate = 9_000_000.0 + index if is_future else index / 10.0
                db.execute("UPDATE ego_pose SET x=?, y=?, heading=? WHERE token=?",
                           (coordinate, coordinate + 0.25, coordinate + 0.5, token))
                object_value = 8_000_000.0 + index if is_future else index / 20.0
                db.execute("INSERT INTO lidar_box VALUES (?, ?, ?, ?)",
                           (token, "track-a", object_value, object_value + 0.5))
                db.execute("INSERT INTO traffic_light_status VALUES (?, ?)", (token, "GREEN"))
                if is_future:
                    db.execute("INSERT INTO future_target VALUES (?, ?, ?)",
                               (token, 7_000_000.0 + index, 7_100_000.0 + index))
            db.commit()
        refresh_db_identity(world, parent)
        scope = self._scope(world, "probe")

        query_log = []
        original_connect = sqlite3.connect

        def logged_connect(*args, **kwargs):
            return LoggedConnection(original_connect(*args, **kwargs), query_log)

        role_dir = make_role_dir(self.root / "probe_output")
        modules = probe_nuplan_modules()
        with patch.dict(sys.modules, modules), patch.object(source.sqlite3, "connect", logged_connect), \
                patch.object(source.NuPlanTargets, "read_targets", bomb):
            summary = REAL_V4(
                scope, parent, role_dir, time.monotonic() + 60, 100,
                input_factory=lambda item: source.NuPlanInputs(
                    item, FakeProcessor, lambda *_: object()),
                target_factory=bomb)
        self.assertGreater(summary["records"], 0)

        timeline_entries = [row for row in query_log
                            if "FROM lidar_pc lp JOIN ego_pose ep" in row["sql"]
                            and "ORDER BY lp.timestamp" in row["sql"]]
        self.assertGreaterEqual(len(timeline_entries), 1)
        self.assertTrue(all("ep.x" not in row["sql"] and "ep.y" not in row["sql"]
                            and "ep.heading" not in row["sql"]
                            for row in timeline_entries))

        value_entries = [row for row in query_log
                         if "ep.x AS x" in row["sql"] or "FROM lidar_box" in row["sql"]]
        self.assertGreater(len(value_entries), 0)
        queried_tokens = {
            str(row["parameters"][0]).lower()
            for row in value_entries if row["parameters"]
        }
        self.assertTrue(queried_tokens.isdisjoint(future_tokens))
        self.assertTrue(all("future_target" not in row["sql"].lower() for row in query_log))

        serialized_rows = json.dumps(
            [row["rows"] for row in value_entries], sort_keys=True, separators=(",", ":"))
        for marker in ("7000000", "7100000", "8000000", "9000000"):
            self.assertNotIn(marker, serialized_rows)

        AUDIT["read_probe"] = {
            "status": "PASS",
            "parent_log": parent,
            "anchor_timestamp_us": anchor["timestamp_us"],
            "next_history_start_us": next_history_start,
            "future_only_token_count": len(future_tokens),
            "future_value_tokens_queried": sorted(queried_tokens.intersection(future_tokens)),
            "target_table_mentioned_by_any_sql": False,
            "actual_sql_and_rows": query_log,
        }

    def test_03_cross_shard_pose_timestamp_conflict_is_disclosed_fail_closed_exception(self):
        parent = "2021.01.01.00.00.00_veh-1"
        token = (1).to_bytes(8, "big")
        paths = [self.root / "conflict_a.db", self.root / "conflict_b.db"]
        simple_db(paths[0], parent, [(token, 1_000_000, 995_000, True)])
        simple_db(paths[1], parent, [(token, 1_000_000, 996_000, True)])
        inputs = source.NuPlanInputs(SimpleScope(parent, paths), FakeProcessor, lambda *_: object())
        with self.assertRaisesRegex(boundary5.BoundaryError, "conflicting duplicate timestamp"):
            inputs.timeline(parent)
        AUDIT["cross_shard_conflict_exception"] = {
            "status": "EXPECTED_FAIL_CLOSED_OBSERVED",
            "effect": "entire parent timeline aborted",
            "not_described_as_no_effect": True,
        }

    def test_04_non_integer_timestamp_is_disclosed_fail_closed_exception(self):
        parent = "2021.01.01.00.00.01_veh-1"
        token = (2).to_bytes(8, "big")
        path = self.root / "non_integer.db"
        simple_db(path, parent, [(token, 1_000_000, 995_000.5, True)])
        inputs = source.NuPlanInputs(SimpleScope(parent, [path]), FakeProcessor, lambda *_: object())
        with self.assertRaisesRegex(boundary5.BoundaryError, "invalid pose timestamps"):
            inputs.timeline(parent)
        AUDIT["non_integer_timestamp_exception"] = {
            "status": "EXPECTED_FAIL_CLOSED_OBSERVED",
            "effect": "entire parent timeline aborted",
            "not_described_as_no_effect": True,
        }

    def test_05_inner_join_missing_pose_drops_future_frame_pending_user_decision(self):
        parent = "2021.01.01.00.00.02_veh-1"
        rows = [
            ((1).to_bytes(8, "big"), 1_000_000, 995_000, True),
            ((2).to_bytes(8, "big"), 1_050_000, 1_045_000, False),
            ((3).to_bytes(8, "big"), 1_100_000, 1_095_000, True),
        ]
        path = self.root / "missing_pose.db"
        simple_db(path, parent, rows)
        timeline = source.NuPlanInputs(
            SimpleScope(parent, [path]), FakeProcessor, lambda *_: object()).timeline(parent)
        self.assertEqual([row["timestamp_us"] for row in timeline], [1_000_000, 1_100_000])
        self.assertNotIn((2).to_bytes(8, "big").hex(), {row["token"] for row in timeline})
        AUDIT["missing_pose_inner_join"] = {
            "status": "OBSERVED_REQUIRES_USER_DECISION_NOT_AUTOMATIC_PASS",
            "input_lidar_frames": 3,
            "timeline_frames": 2,
            "dropped_lidar_timestamp_us": 1_050_000,
            "mechanism": "inner join removes lidar_pc row whose ego_pose row is absent",
        }

    @unittest.skipUnless(sys.platform.startswith("linux"), "real wrapper chain requires Linux")
    def test_06_real_worker_supervisor_receipt_a_path_with_explicit_extractor_stub_boundary(self):
        from test_formal_scaleout_worker_v11_real_receipt import RealReceiptFixture
        with tempfile.TemporaryDirectory(dir=self.root) as root:
            fixture = RealReceiptFixture(root, role="A")
            result = fixture.run_real()
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            receipt = json.loads((fixture.attempt / "parent_receipt.json").read_bytes())
            self.assertEqual(receipt["role"], "A")
            self.assertEqual(set(receipt["manifests"]), {"inputs"})
            self.assertFalse((fixture.role_dir / "targets_manifest.json").exists())
            AUDIT["worker_receipt_chain"] = {
                "status": "PASS_WITH_DISCLOSED_STUB_BOUNDARY",
                "real_components": [
                    "formal_scaleout_remote_worker_v11",
                    "proc_io_supervisor_v9 and fixed wrappers",
                    "formal_parent_receipt_v3",
                ],
                "stub_component": "extractor body writes synthetic v5-shaped A artifacts",
                "driver_in_same_chain": False,
                "claim_of_complete_real_chain": False,
            }


if __name__ == "__main__":
    print("PYTHON_EXECUTABLE=" + sys.executable)
    print("PYTHON_VERSION=" + sys.version.replace("\n", " "))
    unittest.main(verbosity=2, failfast=True)
