"""Synthetic R03 boundary/extraction tests; every DB/control stays in tempfile."""
import csv
import io
import json
import sqlite3
import sys
import tempfile
import types
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v2 as boundary
import formal_data_extract_v2 as extraction
import formal_data_load_v2 as loading
import formal_nuplan_source_v2 as source


def bomb(*args, **kwargs):
    raise AssertionError("a future reader/capability was called")


class FakeProcessor:
    def __init__(self, scenario, iteration=0):
        self.scenario = scenario
        self.agent_tokens = ["ego", "track-a"]

    def collect_agents(self):
        times = list(self.scenario.get_past_timestamps(0, 2.0, 20))
        poses = list(self.scenario.get_ego_past_trajectory(0, 2.0, 20))
        tracks = list(self.scenario.get_past_tracked_objects(0, 2.0, 20))
        assert len(times) == len(poses) == len(tracks) == 20
        values = np.ones((2, 20, 9), dtype=np.float32)
        values[0, :, 0] = [item.rear_axle.x for item in poses]
        return values

    def get_map_features(self):
        self.scenario.get_route_roadblock_ids()
        self.scenario.get_traffic_light_status_at_iteration(0)
        return np.zeros((1, 20, 32), dtype=np.float32)

    collect_future = staticmethod(bomb)


class Fixture:
    def __init__(self, root, role="A"):
        self.root, self.role = root, role
        self.names = {key: "2021.01.01.00.00.00_veh-" + str(index)
                      for index, key in enumerate(("D0", "V0", "A", "B"), 1)}
        parent = self.names[role]
        self.database = root / (parent + "_00000_00012.db")
        with closing(sqlite3.connect(str(self.database))) as db:
            db.execute("CREATE TABLE log(logfile TEXT)")
            db.execute("INSERT INTO log VALUES (?)", (parent,))
            db.execute("CREATE TABLE ego_pose(token BLOB, timestamp INTEGER)")
            db.execute("CREATE TABLE lidar_pc(token BLOB, timestamp INTEGER, ego_pose_token BLOB)")
            for index in range(241):
                token = index.to_bytes(8, "big")
                timestamp = 1000000 + index * 50000
                db.execute("INSERT INTO ego_pose VALUES (?, ?)", (token, timestamp))
                db.execute("INSERT INTO lidar_pc VALUES (?, ?, ?)", (token, timestamp, token))
            db.commit()
        info = self.database.stat()
        self.request = {"contract_id": boundary.CONTRACT, "allocation_id": "run03", "role": role,
                        "parent_logs": [parent], "targets": role in {"D0", "V0"},
                        "db_files": [{"parent_log": parent, "path": str(self.database),
                                      "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns, "map_name": "fake"}],
                        "all_registered_shards_included": True, "sampling_rule": "first_at_or_after_grid_v2",
                        "max_records": 100, "max_seconds": 120,
                        "data_root": str(root), "map_root": str(root), "map_version": "synthetic"}
        parents = io.StringIO()
        writer = csv.DictWriter(parents, ("recording_id", "role", "vehicle_day", "db_shards"), lineterminator="\n")
        writer.writeheader()
        writer.writerows({"recording_id": name, "role": key, "vehicle_day": name[:10] + name[-6:], "db_shards": 1}
                         for key, name in self.names.items())
        self.raw = {"parents": parents.getvalue().encode(), "contract": b"synthetic contract\n"}
        self.frozen = {"protocol_id": boundary.CONTRACT, "allocation_id": "run03",
                       "status": "FROZEN_BY_EXPLICIT_USER_DECISION",
                       "roles": {key: {"parent_logs": 1, "vehicle_days": 1} for key in self.names},
                       "source_files": [{"path": "parents.csv", "sha256": boundary.digest(self.raw["parents"])}],
                       "scientific_contract": {"sha256": boundary.digest(self.raw["contract"])}}
        self.auth = {"authorized": True, "expires_at": "2050-01-01T00:00:00+00:00", "roles": [role],
                     "db_identity_mode": "approved_path_size_mtime_and_log_identity",
                     "sampling_rule": "first_at_or_after_grid_v2"}

    def write(self):
        self.request["code_sha256"] = {name: boundary.digest((Path(__file__).parent / name).read_bytes())
                                        for name in boundary.CODE_FILES}
        self.auth["tool_sha256"] = self.request["code_sha256"]
        self.raw["request"], self.raw["freeze"] = boundary.canonical(self.request), boundary.canonical(self.frozen)
        hashes = {key: boundary.digest(value) for key, value in self.raw.items()}
        self.auth.update(request_sha256=hashes["request"],
                         control_sha256={key: hashes[key] for key in ("freeze", "parents", "contract")})
        self.raw["policy"] = boundary.canonical({"formal_data_extraction": self.auth,
                                                  "role_freeze": {"sha256": hashes["freeze"]}})
        entries = {}
        for key, value in self.raw.items():
            path = self.root / (key + ".txt")
            path.write_bytes(value)
            entries[key] = (path, boundary.digest(value))
        return entries


def fake_nuplan_modules():
    modules = {}

    def module(name, **symbols):
        parts = name.split(".")
        for end in range(1, len(parts) + 1):
            key = ".".join(parts[:end])
            if key not in modules:
                modules[key] = types.ModuleType(key)
                modules[key].__path__ = []
        modules[name].__dict__.update(symbols)

    def ego(path, token):
        stamp = 1000000 + int(token, 16) * 50000
        return types.SimpleNamespace(rear_axle=types.SimpleNamespace(x=stamp / 1000000, y=0.0, heading=0.0))

    class Scenario:
        def __init__(self, **kwargs):
            self.map_api = object()
        def get_route_roadblock_ids(self):
            return []
        def get_traffic_light_status_at_iteration(self, iteration):
            return []
        get_ego_future_trajectory = staticmethod(bomb)
        get_future_tracked_objects = staticmethod(bomb)

    module("nuplan.common.actor_state.state_representation", TimePoint=lambda value: types.SimpleNamespace(time_us=value))
    module("nuplan.common.actor_state.vehicle_parameters", get_pacifica_parameters=lambda: object())
    module("nuplan.common.actor_state.tracked_objects", TrackedObjects=lambda value: types.SimpleNamespace(tracked_objects=value))
    module("nuplan.planning.simulation.observation.observation_type",
           DetectionsTracks=lambda value: types.SimpleNamespace(tracked_objects=value))
    module("nuplan.database.nuplan_db.nuplan_scenario_queries", get_ego_state_for_lidarpc_token_from_db=ego,
           get_tracked_objects_for_lidarpc_token_from_db=lambda path, token: [] if int(token, 16) == 16 else
           [types.SimpleNamespace(track_token="track-a")], get_future_waypoints_for_agents_from_db=bomb,
           get_sampled_ego_states_from_db=bomb, get_roadblock_ids_for_lidarpc_token_from_db=lambda path, token: [],
           get_traffic_light_status_for_lidarpc_token_from_db=lambda path, token: [])
    module("nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario", NuPlanScenario=Scenario)
    return modules


REAL_WORKER = extraction._run_worker


def synthetic_a_worker(scope, output, deadline):
    with patch.dict(sys.modules, fake_nuplan_modules()), patch.object(source.NuPlanTargets, "read_targets", bomb):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=bomb)


def synthetic_d0_worker(scope, output, deadline):
    class Targets:
        def read_targets(self, anchor, future, pose):
            return np.zeros((30, 2), dtype=np.float32)
    with patch.dict(sys.modules, fake_nuplan_modules()):
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, FakeProcessor, lambda *_: object()),
                           target_factory=lambda item: Targets())


def authorize_artifacts(fixture, folder, role):
    fixture.request["data_artifacts"] = {role: {kind: {"path": str(folder / (kind + ".json")),
        "sha256": boundary.digest((folder / (kind + ".json")).read_bytes()),
        "parent_logs": [fixture.names[role]]} for kind in ("inputs", "targets") if (folder / (kind + ".json")).exists()}}
    return boundary.load_controls(fixture.write())


class FormalDataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_a(self, fixture, output):
        with patch.object(extraction, "_run_worker", synthetic_a_worker):
            return extraction.run(fixture.write(), output)

    def test_a_full_pipeline_never_calls_any_future_reader(self):
        fixture = Fixture(self.root)
        report = self.run_a(fixture, self.root / "out")
        self.assertEqual(report["records"], 3)
        self.assertFalse((self.root / "out" / "targets.json").exists())
        data = (self.root / "out" / "inputs.json").read_bytes()
        bundle = json.loads(data)
        rows = loading.decode_inputs(data, role="A", allowed_parents={fixture.names["A"]},
                                     freeze_sha256=bundle["freeze_sha256"])
        first = min(rows, key=lambda row: row["anchor_timestamp_us"])
        np.testing.assert_allclose(first["agents"][0, :, 0], np.asarray(first["history_pose_timestamps_us"]) / 1000000)
        self.assertFalse(first["agent_valid_mask"][1, 8])
        self.assertTrue(np.all(first["agents"][1, 8] == 0))

    def test_B_and_unknown_parent_fail_before_backend(self):
        fixture = Fixture(self.root, "B")
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(fixture.write(), self.root / "b")
        fixture.request["role"], fixture.auth["roles"] = "A", ["A"]
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(fixture.write(), self.root / "outside")
        self.assertFalse((self.root / "b").exists())

    def test_no_permission_or_wrong_control_hash_means_zero_output(self):
        fixture = Fixture(self.root)
        fixture.auth["authorized"] = False
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(fixture.write(), self.root / "locked")
        fixture.auth["authorized"] = True
        entries = fixture.write()
        entries["parents"] = (entries["parents"][0], "0" * 64)
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(entries, self.root / "hash")
        self.assertFalse((self.root / "hash").exists())

    def test_existing_output_and_expired_authorization_rejected(self):
        fixture = Fixture(self.root)
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(fixture.write(), self.root)
        fixture.auth["expires_at"] = "2000-01-01T00:00:00+00:00"
        with self.assertRaises(boundary.BoundaryError):
            extraction.run(fixture.write(), self.root / "expired")

    def test_repeat_outputs_are_identical(self):
        fixture = Fixture(self.root)
        self.run_a(fixture, self.root / "first")
        self.run_a(fixture, self.root / "second")
        for path in (self.root / "first").iterdir():
            self.assertEqual(path.read_bytes(), (self.root / "second" / path.name).read_bytes())

    def test_input_loader_and_target_loader_deny_B_before_open(self):
        with patch.object(loading, "read_verified", bomb):
            with self.assertRaises(boundary.BoundaryError):
                loading.load_inputs({}, {}, role="B", authorization_key="formal_data_extraction")
            for role in ("A", "B"):
                with self.assertRaises(boundary.BoundaryError):
                    loading.load_targets({}, {}, role=role, input_records=[], authorization_key="formal_data_extraction")

    def test_D0_targets_and_anchor_mismatch(self):
        fixture = Fixture(self.root, "D0")
        with patch.object(extraction, "_run_worker", synthetic_d0_worker):
            extraction.run(fixture.write(), self.root / "d0")
        inputs_path, targets_path = self.root / "d0" / "inputs.json", self.root / "d0" / "targets.json"
        raw = inputs_path.read_bytes()
        data, hashes = authorize_artifacts(fixture, self.root / "d0", "D0")
        rows = loading.load_inputs(data, hashes, role="D0", authorization_key="formal_data_extraction")
        values = loading.load_targets(data, hashes, role="D0", input_records=rows, authorization_key="formal_data_extraction")
        self.assertEqual(len(values), 2)
        wrong = [dict(row, anchor_timestamp_us=row["anchor_timestamp_us"] + 5000000) for row in rows]
        with self.assertRaises(boundary.BoundaryError):
            loading.load_targets(data, hashes, role="D0", input_records=wrong, authorization_key="formal_data_extraction")

    def test_pose_gap_is_rejected_and_A_future_is_unchecked(self):
        fixture = Fixture(self.root)
        with closing(sqlite3.connect(str(fixture.database))) as db:
            db.execute("UPDATE ego_pose SET timestamp=timestamp+500000 WHERE timestamp=3100000")
            db.commit()
        fixture.request["db_files"][0]["mtime_ns"] = fixture.database.stat().st_mtime_ns
        report = self.run_a(fixture, self.root / "gapped")
        self.assertEqual(report["records"], 3)
        self.assertEqual(json.loads((self.root / "gapped" / "exclusions.json").read_bytes())["A_future_validity"], "UNCHECKED")

    def test_scope_denies_implicit_sampling_and_missing_shard_attestation(self):
        fixture = Fixture(self.root)
        fixture.request["sampling_rule"] = "nearest_unspecified"
        with self.assertRaises(boundary.BoundaryError):
            boundary.load_scope(fixture.write())
        fixture.request["sampling_rule"] = "first_at_or_after_grid_v2"
        fixture.request["all_registered_shards_included"] = False
        with self.assertRaises(boundary.BoundaryError):
            boundary.load_scope(fixture.write())

    def test_changed_db_metadata_and_record_budget_fail_without_outputs(self):
        fixture = Fixture(self.root)
        fixture.request["db_files"][0]["size_bytes"] += 1
        with self.assertRaises(boundary.BoundaryError):
            self.run_a(fixture, self.root / "changed")
        fixture.request["db_files"][0]["size_bytes"] -= 1
        fixture.request["max_records"] = 1
        with self.assertRaises(boundary.BoundaryError):
            self.run_a(fixture, self.root / "budget")
        self.assertFalse((self.root / "changed").exists())
        self.assertFalse((self.root / "budget").exists())

    def test_map_missing_or_changed_file_never_downloads(self):
        fixture = Fixture(self.root)
        metadata = self.root / "maps.json"
        metadata.write_bytes(boundary.canonical({"fake": {"version": "1"}}))
        fixture.request["map_metadata"] = {"path": str(metadata), "sha256": boundary.digest(metadata.read_bytes())}
        fixture.request["map_files"] = {"fake": {"path": str(self.root / "missing.gpkg"),
                                                 "size_bytes": 1, "mtime_ns": 0, "version": "1"}}
        maps = source.ReadonlyVectorMaps(boundary.load_scope(fixture.write()))
        with self.assertRaises(FileNotFoundError):
            maps._path("fake")
        with self.assertRaises(boundary.BoundaryError):
            maps._path("unapproved-location")
        self.assertFalse((self.root / "missing.gpkg").exists())

    def test_future_fields_and_invalid_mask_are_rejected(self):
        fixture = Fixture(self.root)
        self.run_a(fixture, self.root / "valid")
        bundle = json.loads((self.root / "valid" / "inputs.json").read_bytes())
        bundle["records"][0]["future"] = [1]
        with self.assertRaises(boundary.BoundaryError):
            loading.decode_inputs(boundary.canonical(bundle), role="A", allowed_parents={fixture.names["A"]},
                                  freeze_sha256=bundle["freeze_sha256"])
        del bundle["records"][0]["future"]
        bundle["records"][0]["agent_valid_mask"][0][0] = False
        with self.assertRaises(boundary.BoundaryError):
            loading.decode_inputs(boundary.canonical(bundle), role="A", allowed_parents={fixture.names["A"]},
                                  freeze_sha256=bundle["freeze_sha256"])


if __name__ == "__main__":
    unittest.main()
