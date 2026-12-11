"""Synthetic four-shard coverage for the formal nuPlan v3 merge and v5 store/load path.

The SQLite timeline merge is the real ``NuPlanInputs.timeline`` implementation.
The fixtures intentionally contain only the log/ego_pose/lidar_pc tables needed
by that merge, so numeric input processing, map access, and future target values
use explicit deterministic synthetic adapters.  This test therefore does not
claim native nuPlan processor/map/target integration.
"""
from __future__ import annotations

import csv
import io
import json
import sqlite3
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v3 as boundary3
import formal_data_boundary_v5 as boundary5
import formal_data_extract_v5 as extract5
import formal_data_load_v5 as load5
import formal_nuplan_source_v3 as source
from formal_time_grid_v3 import sample_grid


TOOLS = Path(__file__).resolve().parent
POLICY = TOOLS.parent / "config" / "execution_policy.json"
PARENT = "2021.05.14.00.01.18_veh-30"
DUMMY_ROLES = {
    "V0": "2021.05.15.00.01.18_veh-31",
    "A": "2021.05.16.00.01.18_veh-32",
    "B": "2021.05.17.00.01.18_veh-33",
}
BASE_US = 1_000_000
FRAME_COUNT = 101
DUPLICATE_INDEX = 38
REAL_PARENT_WORKER = extract5._parent_worker


def _project_timeline(frames):
    """Compare scientific frame identity, not which equivalent duplicate DB won."""
    return [(row["timestamp_us"], row["pose_timestamp_us"], row["token"]) for row in frames]


def _write_db(path, parent, rows):
    with closing(sqlite3.connect(str(path))) as database:
        database.execute("CREATE TABLE log(logfile TEXT)")
        database.execute("INSERT INTO log VALUES (?)", (parent,))
        database.execute("CREATE TABLE ego_pose(token BLOB, timestamp INTEGER)")
        database.execute("CREATE TABLE lidar_pc(token BLOB, timestamp INTEGER, ego_pose_token BLOB)")
        # Reverse insertion proves the implementation relies on its explicit ORDER BY.
        for index, token_number, pose_timestamp in reversed(rows):
            token = int(token_number).to_bytes(8, "big")
            timestamp = BASE_US + index * 50_000
            database.execute("INSERT INTO ego_pose VALUES (?, ?)", (token, pose_timestamp))
            database.execute("INSERT INTO lidar_pc VALUES (?, ?, ?)", (token, timestamp, token))
        database.commit()


class SyntheticInputs(source.NuPlanInputs):
    """Keep the real timeline; replace only unavailable full-schema numeric reads."""

    def __init__(self, scope):
        super().__init__(scope, processor_class=None, map_factory=lambda *_: object())

    def read_inputs(self, anchor, history):
        agents = np.zeros((1, 20, 9), dtype=np.float32)
        agents[0, :, 0] = [(row["timestamp_us"] - anchor["timestamp_us"]) / 1_000_000 for row in history]
        agents[0, :, 1] = [(row["pose_timestamp_us"] - anchor["pose_timestamp_us"]) / 1_000_000
                           for row in history]
        matrix = np.zeros((1, 20, 32), dtype=np.float32)
        matrix[0, :, 0] = agents[0, :, 0]
        return (agents, matrix, np.ones((1, 20), dtype=bool), np.ones((1, 20), dtype=bool),
                [anchor["timestamp_us"] / 1_000_000, anchor["pose_timestamp_us"] / 1_000_000, 0.0])


class SyntheticTargets:
    """Deterministic target values derived only from the already selected future metadata."""

    def __init__(self, scope):
        boundary3.require(scope.role == "D0", "synthetic target adapter is D0-only")

    def read_targets(self, anchor, future, pose):
        del pose
        return np.asarray([[(row["timestamp_us"] - anchor["timestamp_us"]) / 1_000_000,
                            (row["pose_timestamp_us"] - anchor["pose_timestamp_us"]) / 1_000_000]
                           for row in future], dtype=np.float32)


def synthetic_parent_worker(scope, parent, role_dir, deadline, record_budget):
    """Top-level spawn target: real v5 worker/store around the real timeline merge."""
    return REAL_PARENT_WORKER(scope, parent, role_dir, deadline, record_budget,
                              input_factory=SyntheticInputs, target_factory=SyntheticTargets)


class FourShardWorld:
    def __init__(self, root, conflict=None):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=False)
        partitions = [list(range(0, 20)), list(range(20, 40)), list(range(40, 70)), list(range(70, 101))]
        self.db_files = []
        for shard, indices in enumerate(partitions):
            rows = [(index, index, BASE_US + index * 50_000 - 7_000) for index in indices]
            if shard == 2:
                token = DUPLICATE_INDEX if conflict != "token" else DUPLICATE_INDEX + 10_000
                pose = BASE_US + DUPLICATE_INDEX * 50_000 - 7_000
                if conflict == "pose":
                    pose += 1_000
                rows.append((DUPLICATE_INDEX, token, pose))
            path = self.root / (PARENT + "_part%d.db" % shard)
            _write_db(path, PARENT, rows)
            info = path.stat()
            self.db_files.append({"parent_log": PARENT, "path": str(path), "size_bytes": info.st_size,
                                  "mtime_ns": info.st_mtime_ns, "map_name": "synthetic-map",
                                  "shard_index": shard})
        self.raw = self._frozen_controls()

    def _frozen_controls(self):
        rows = io.StringIO()
        writer = csv.DictWriter(rows, ("recording_id", "role", "vehicle_day", "db_shards"), lineterminator="\n")
        writer.writeheader()
        writer.writerow({"recording_id": PARENT, "role": "D0", "vehicle_day": "synthetic-d0", "db_shards": 4})
        for role, parent in DUMMY_ROLES.items():
            writer.writerow({"recording_id": parent, "role": role,
                             "vehicle_day": "synthetic-" + role.lower(), "db_shards": 1})
        raw = {"parents": rows.getvalue().encode("utf-8"), "contract": b"synthetic contract\n"}
        frozen = {
            "protocol_id": boundary3.CONTRACT,
            "allocation_id": "run03",
            "status": "FROZEN_BY_EXPLICIT_USER_DECISION",
            "roles": {role: {"parent_logs": 1, "vehicle_days": 1} for role in ("D0", "V0", "A", "B")},
            "source_files": [{"path": "parents.csv", "sha256": boundary3.digest(raw["parents"])}],
            "scientific_contract": {"sha256": boundary3.digest(raw["contract"])},
        }
        raw["freeze"] = boundary3.canonical(frozen)
        return raw

    def _controls(self, tag, request, authorization_key, auth):
        raw = dict(self.raw, request=boundary3.canonical(request))
        hashes = {name: boundary3.digest(data) for name, data in raw.items()}
        policy = {"role_freeze": {"sha256": hashes["freeze"]}, authorization_key: dict(
            auth, request_sha256=hashes["request"],
            control_sha256={name: hashes[name] for name in ("freeze", "parents", "contract")})}
        raw["policy"] = boundary3.canonical(policy)
        directory = self.root / ("controls_" + tag)
        directory.mkdir()
        entries = {}
        for name, data in raw.items():
            path = directory / (name + ".ctl")
            path.write_bytes(data)
            entries[name] = (path, boundary3.digest(data))
        return entries

    @staticmethod
    def _code_hashes():
        return {name: boundary3.digest((TOOLS / name).read_bytes()) for name in boundary5.CODE_FILES}

    def extraction_entries(self, tag, order):
        code = self._code_hashes()
        request = {
            "contract_id": boundary3.CONTRACT,
            "allocation_id": "run03",
            "role": "D0",
            "parent_logs": [PARENT],
            "targets": True,
            "db_files": [self.db_files[index] for index in order],
            "all_registered_shards_included": True,
            "sampling_rule": "nearest_grid_v3",
            "max_records": 10,
            "max_seconds": 60,
            "per_parent_max_seconds": 30,
            "store": "per_parent_npy_v5",
            "code_sha256": code,
        }
        auth = {"authorized": True, "expires_at": "2050-01-01T00:00:00+00:00", "roles": ["D0"],
                "db_identity_mode": "approved_path_size_mtime_and_log_identity",
                "sampling_rule": "nearest_grid_v3", "tool_sha256": code}
        return self._controls(tag, request, "formal_data_extraction", auth)

    def scope(self, tag, order):
        return boundary5.load_scope(self.extraction_entries(tag, order))

    def run_v5(self, tag, order):
        output = self.root / ("output_" + tag)
        with patch.object(extract5, "_parent_worker", synthetic_parent_worker):
            report = extract5.run(self.extraction_entries("extract_" + tag, order), output)
        return output, report

    def loading_controls(self, tag, output):
        code = self._code_hashes()
        artifacts = {}
        for kind in ("inputs", "targets"):
            path = output / "D0" / (kind + "_manifest.json")
            artifacts[kind] = {"path": str(path), "sha256": boundary3.digest(path.read_bytes()),
                               "parent_logs": [PARENT]}
        request = {"contract_id": boundary3.CONTRACT, "allocation_id": "run03", "code_sha256": code,
                   "data_artifacts": {"D0": artifacts}}
        auth = {"authorized": True, "expires_at": "2050-01-01T00:00:00+00:00",
                "roles": ["D0"], "tool_sha256": code}
        return boundary3.load_controls(self._controls(tag, request, "formal_data_extraction", auth))

    def pipeline_snapshot(self, tag, order):
        output, report = self.run_v5(tag, order)
        control_data, control_hashes = self.loading_controls("load_" + tag, output)
        sequence = load5.InputSequence(control_data, control_hashes, role="D0",
                                       authorization_key="formal_data_extraction")
        try:
            rows = list(sequence)
            targets = load5.load_targets(control_data, control_hashes, role="D0",
                                         authorization_key="formal_data_extraction", inputs=sequence)
            timings = [sequence.timing(index) for index in range(len(sequence))]
        finally:
            sequence.close()
        input_manifest = json.loads((output / "D0" / "inputs_manifest.json").read_bytes())
        target_manifest = json.loads((output / "D0" / "targets_manifest.json").read_bytes())
        exclusions = json.loads((output / "D0" / "exclusions" / (PARENT + ".json")).read_bytes())
        return {"report": report, "rows": rows, "targets": targets, "timings": timings,
                "input_files": input_manifest["parents"][0]["files"],
                "target_files": target_manifest["parents"][0]["files"], "exclusions": exclusions}


class FourShardV5Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        policy = json.loads(POLICY.read_text(encoding="utf-8"))["four_shard_synthetic_v5_test_20261030"]
        cls.assertTrue(cls, policy.get("local_WSL_synthetic_test_authorized") is True)
        for key in ("server_connection_authorized", "server_write_authorized", "real_data_read_authorized",
                    "mini_read_authorized", "installation_authorized", "gpu_authorized", "upload_authorized",
                    "stat_execution_authorized", "map_execution_authorized", "formal_extraction_authorized"):
            cls.assertIs(cls, policy.get(key), False, key)
        print("SCOPE: real NuPlanInputs.timeline + real v5 extract/store/load; synthetic numeric/map/target adapters")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="skillformer_four_shard_")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_identical_duplicate_timestamp_token_and_pose_merges(self):
        world = FourShardWorld(self.root / "identical")
        frames = SyntheticInputs(world.scope("scope", (0, 1, 2, 3))).timeline(PARENT)
        self.assertEqual(len(frames), FRAME_COUNT)
        duplicate = frames[DUPLICATE_INDEX]
        self.assertEqual(duplicate["timestamp_us"], BASE_US + DUPLICATE_INDEX * 50_000)
        self.assertEqual(duplicate["pose_timestamp_us"], duplicate["timestamp_us"] - 7_000)
        self.assertEqual(duplicate["token"], DUPLICATE_INDEX.to_bytes(8, "big").hex())

    def test_cross_shard_window_reaches_real_v5_extract_and_load(self):
        world = FourShardWorld(self.root / "cross")
        frames = SyntheticInputs(world.scope("scope", (0, 1, 2, 3))).timeline(PARENT)
        anchor = next(row for row in frames if row["timestamp_us"] == BASE_US + 2_000_000)
        history = sample_grid(frames, range(anchor["timestamp_us"] - 2_000_000, anchor["timestamp_us"], 100_000))
        future = sample_grid(frames, range(anchor["timestamp_us"] + 100_000,
                                           anchor["timestamp_us"] + 3_000_001, 100_000))
        self.assertGreaterEqual(len({row["db"]["shard_index"] for row in history}), 2)
        self.assertGreaterEqual(len({row["db"]["shard_index"] for row in future}), 2)
        snapshot = world.pipeline_snapshot("ordered", (0, 1, 2, 3))
        self.assertEqual(snapshot["report"]["records"], 1)
        self.assertEqual(len(snapshot["rows"]), 1)
        self.assertEqual(snapshot["targets"].shape, (1, 30, 2))
        self.assertEqual(snapshot["timings"][0]["anchor_timestamp_us"], anchor["timestamp_us"])
        self.assertEqual(snapshot["exclusions"]["exclusions"], [])

    def test_duplicate_timestamp_token_or_pose_conflict_is_refused(self):
        for conflict in ("token", "pose"):
            with self.subTest(conflict=conflict):
                world = FourShardWorld(self.root / conflict, conflict=conflict)
                inputs = SyntheticInputs(world.scope("scope", (0, 1, 2, 3)))
                with self.assertRaisesRegex(boundary3.BoundaryError,
                                            "conflicting duplicate timestamp across shards"):
                    inputs.timeline(PARENT)

    def test_shuffled_shard_order_leaves_timeline_and_loaded_values_unchanged(self):
        world = FourShardWorld(self.root / "shuffle")
        ordered = SyntheticInputs(world.scope("scope_ordered", (0, 1, 2, 3))).timeline(PARENT)
        shuffled = SyntheticInputs(world.scope("scope_shuffled", (3, 1, 0, 2))).timeline(PARENT)
        self.assertEqual(_project_timeline(ordered), _project_timeline(shuffled))
        first = world.pipeline_snapshot("ordered", (0, 1, 2, 3))
        second = world.pipeline_snapshot("shuffled", (3, 1, 0, 2))
        self.assertEqual([row["record_id"] for row in first["rows"]],
                         [row["record_id"] for row in second["rows"]])
        self.assertEqual(first["timings"], second["timings"])
        self.assertEqual(first["input_files"], second["input_files"])
        self.assertEqual(first["target_files"], second["target_files"])
        self.assertEqual(first["exclusions"], second["exclusions"])
        np.testing.assert_array_equal(first["targets"], second["targets"])
        for left, right in zip(first["rows"], second["rows"]):
            self.assertEqual(set(left), set(right))
            for key in left:
                if isinstance(left[key], np.ndarray):
                    np.testing.assert_array_equal(left[key], right[key], err_msg=key)
                else:
                    self.assertEqual(left[key], right[key], key)


if __name__ == "__main__":
    unittest.main()
