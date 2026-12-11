"""Native-library compatibility with synthetic SQLite/GPKG only; no real data."""
from contextlib import ExitStack, closing
import importlib.util
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v3 as boundary
import formal_data_extract_v3 as extraction
import formal_nuplan_source_v3 as source
import formal_nuplan_sql_v3 as readonly_sql
from test_formal_data_v3 import FakeProcessor, Fixture, bomb, REAL_WORKER, synthetic_d0_worker

NATIVE_AVAILABLE = all(importlib.util.find_spec(name) is not None for name in ("nuplan", "pyogrio", "geopandas"))


def native_worker(scope, output, deadline):
    from nuplan.database.nuplan_db import nuplan_scenario_queries as queries
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    with ExitStack() as stack:
        for obj, name in ((queries, "get_future_waypoints_for_agents_from_db"),
                          (queries, "get_sampled_ego_states_from_db"),
                          (NuPlanScenario, "get_ego_future_trajectory"),
                          (NuPlanScenario, "get_future_tracked_objects"),
                          (source.NuPlanTargets, "read_targets")):
            stack.enter_context(patch.object(obj, name, bomb))
        processor = source.make_processor(scope.request) if "processor_sources" in scope.request else FakeProcessor
        return REAL_WORKER(scope, output, deadline,
                           input_factory=lambda item: source.NuPlanInputs(item, processor, lambda *_: NativeMap()),
                           target_factory=bomb)


class NativeMap:
    def get_proximal_map_objects(self, point, radius, layers):
        from types import SimpleNamespace
        path = lambda offset: SimpleNamespace(discrete_path=[SimpleNamespace(x=i, y=offset) for i in range(21)])
        lane = SimpleNamespace(id="1", baseline_path=path(0), left_boundary=path(1), right_boundary=path(-1))
        return {layers[0]: [lane], layers[1]: []}


class SamplingBoundaryTests(unittest.TestCase):
    def test_readonly_queries_use_uri_reject_writes_and_never_create_missing_DB(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(Path(directory))
            with patch.object(sqlite3, "connect", wraps=sqlite3.connect) as connect:
                row = readonly_sql.execute_one("SELECT COUNT(*) AS n FROM ego_pose", (), str(fixture.database))
                self.assertEqual(row["n"], 241)
                self.assertIn("mode=ro&immutable=1", connect.call_args.args[0])
                self.assertTrue(connect.call_args.kwargs["uri"])
            with self.assertRaises(sqlite3.DatabaseError):
                readonly_sql.execute_one("DELETE FROM ego_pose", (), str(fixture.database))
            missing = Path(directory) / "never-created.db"
            with self.assertRaises(boundary.BoundaryError):
                readonly_sql.execute_one("SELECT 1", (), str(missing))
            self.assertFalse(missing.exists())

    def test_actual_pose_overlap_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fixture = Fixture(root, "D0")
            with closing(sqlite3.connect(str(fixture.database))) as db:
                db.execute("DELETE FROM lidar_pc WHERE timestamp=8000000")
                db.execute("UPDATE ego_pose SET timestamp=5930000 WHERE timestamp=5900000")
                db.execute("UPDATE ego_pose SET timestamp=6070000 WHERE timestamp=6000000")
                db.execute("UPDATE ego_pose SET timestamp=6060000 WHERE timestamp=6050000")
                db.commit()
            fixture.request["db_files"][0]["mtime_ns"] = fixture.database.stat().st_mtime_ns
            with patch.object(extraction, "_run_worker", synthetic_d0_worker):
                extraction.run(fixture.write(), root / "out")
            reasons = json.loads((root / "out" / "exclusions.json").read_bytes())["exclusions"]
            self.assertIn("actual_pose_window_overlap", [row["reason"] for row in reasons])

    def test_incomplete_shard_count_fails_before_data_open(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = Fixture(Path(directory))
            fixture.raw["parents"] = fixture.raw["parents"].replace(b",1\n", b",2\n")
            fixture.frozen["source_files"][0]["sha256"] = boundary.digest(fixture.raw["parents"])
            with self.assertRaisesRegex(boundary.BoundaryError, "shard count"):
                extraction.run(fixture.write(), Path(directory) / "out")


@unittest.skipUnless(NATIVE_AVAILABLE, "existing nuplan/pyogrio/geopandas are unavailable; no installation allowed")
class NativeCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def native_fixture(self, role="A"):
        fixture = Fixture(self.root, role)
        with closing(sqlite3.connect(str(fixture.database))) as db:
            for name in ("x", "y", "qw", "qx", "qy", "qz", "vx", "vy", "acceleration_x", "acceleration_y"):
                db.execute("ALTER TABLE ego_pose ADD COLUMN " + name + " REAL DEFAULT 0")
            db.execute("UPDATE ego_pose SET qw=1, x=timestamp/1000000.0")
            db.execute("ALTER TABLE lidar_pc ADD COLUMN scene_token BLOB")
            db.execute("CREATE TABLE scene(token BLOB, roadblock_ids TEXT)")
            token = bytes.fromhex("ffffffffffffffff")
            db.execute("INSERT INTO scene VALUES (?, '')", (token,))
            db.execute("UPDATE lidar_pc SET scene_token=?", (token,))
            db.execute("CREATE TABLE lidar_box(token BLOB, lidar_pc_token BLOB, track_token BLOB, "
                       "x REAL, y REAL, z REAL, yaw REAL, width REAL, length REAL, height REAL, vx REAL, vy REAL)")
            db.execute("CREATE TABLE track(token BLOB, category_token BLOB)")
            db.execute("CREATE TABLE category(token BLOB, name TEXT)")
            db.execute("CREATE TABLE traffic_light_status(lidar_pc_token BLOB, status TEXT, lane_connector_id INTEGER)")
            db.commit()
        info = fixture.database.stat()
        fixture.request["db_files"][0].update(size_bytes=info.st_size, mtime_ns=info.st_mtime_ns)
        return fixture

    def future_bombs(self):
        from nuplan.database.nuplan_db import nuplan_scenario_queries as queries
        from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
        stack = ExitStack()
        for obj, name in ((queries, "get_future_waypoints_for_agents_from_db"),
                          (queries, "get_sampled_ego_states_from_db"),
                          (NuPlanScenario, "get_ego_future_trajectory"),
                          (NuPlanScenario, "get_future_tracked_objects"),
                          (source.NuPlanTargets, "read_targets")):
            stack.enter_context(patch.object(obj, name, bomb))
        return stack

    def test_native_queries_input_only_with_all_future_readers_disabled(self):
        fixture = self.native_fixture()
        with patch.object(extraction, "_run_worker", native_worker):
            report = extraction.run(fixture.write(), self.root / "native")
        self.assertEqual(report["records"], 3)
        self.assertFalse((self.root / "native" / "targets.json").exists())

    def test_corrected_processor_uses_actual_numeric_helpers_with_synthetic_inputs(self):
        fixture = self.native_fixture()
        code = Path(__file__).resolve().parents[1] / "audit" / "source-text"
        fixture.request["processor_sources"] = {key: {"path": str(code / name), "sha256": boundary.digest((code / name).read_bytes())}
                                                for key, name in (("wf_dataset", "current-wayformer-wf_dataset.py"),
                                                                  ("utils", "current-wayformer-utils.py"))}
        fixture.request["processor_config"] = {"PAST_TIME_HORIZON": 2.0, "NUM_PAST_POSES": 20,
            "FUTURE_TIME_HORIZON": 3.0, "NUM_FUTURE_POSES": 30, "NUM_AGENTS": 20, "LANE_NUM": 60,
            "ROUTE_LANES_NUM": 10, "CROSSWALKS_NUM": 5, "QUERY_RADIUS": 100, "GRAPH_HIDDEN_SIZE": 32,
            "DISCRETE_SIZE": 10, "USE_HISTORY": False, "LANE_POINTS_NUM": 41,
            "ROUTE_LANES_POINTS_NUM": 51, "CROSSWALKS_POINTS_NUM": 31}
        with patch.object(extraction, "_run_worker", native_worker):
            report = extraction.run(fixture.write(), self.root / "processor")
        self.assertEqual(report["records"], 3)
        records = json.loads((self.root / "processor" / "inputs.json").read_bytes())["records"]
        first = min(records, key=lambda row: row["anchor_timestamp_us"])
        self.assertEqual(np.asarray(first["agents"]).shape, (1, 20, 9))
        self.assertEqual(np.asarray(first["matrix"]).shape, (1, 20, 32))
        np.testing.assert_allclose(np.asarray(first["agents"])[0, :, 1], np.arange(-2.0, 0.0, 0.1), atol=1e-6)

    def test_actual_NuPlanTargets_rotates_future_xy_from_native_queries(self):
        fixture = self.native_fixture("D0")
        scope = boundary.load_scope(fixture.write())
        inputs = source.NuPlanInputs(scope, FakeProcessor, lambda *_: object())
        frames = inputs.timeline(scope.parents[0])
        anchor = next(row for row in frames if row["timestamp_us"] == 3000000)
        future = extraction.sample_grid(frames, range(3100000, 6000001, 100000))
        values = source.NuPlanTargets(scope).read_targets(anchor, future, [3.0, 0.0, 0.0])
        np.testing.assert_allclose(values[:, 0], np.zeros(30), atol=1e-6)
        np.testing.assert_allclose(values[:, 1], np.arange(0.1, 3.01, 0.1), atol=1e-6)
        # A ninety-degree heading must instead leave the forward global X displacement on X.
        rotated = source.NuPlanTargets(scope).read_targets(anchor, future, [3.0, 0.0, np.pi / 2])
        np.testing.assert_allclose(rotated[:, 0], np.arange(0.1, 3.01, 0.1), atol=1e-6)
        np.testing.assert_allclose(rotated[:, 1], np.zeros(30), atol=1e-6)

    def test_native_readonly_vector_map_has_no_download_or_disk_cache(self):
        import geopandas as gpd
        import pyogrio
        from shapely.geometry import Point, Polygon
        from nuplan.database.maps_db.gpkg_mapsdb import GPKGMapsDB
        from nuplan.database.common.blob_store.creator import BlobStoreCreator
        fixture = Fixture(self.root)
        gpkg = self.root / "synthetic.gpkg"
        meta = gpd.GeoDataFrame({"key": ["projectedCoordSystem"], "value": ["EPSG:32618"]},
                               geometry=[Point(0, 0)], crs="EPSG:32618")
        lane = gpd.GeoDataFrame({"name": ["synthetic"]}, geometry=[Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])], crs="EPSG:32618")
        pyogrio.write_dataframe(meta, gpkg, layer="meta", driver="GPKG")
        pyogrio.write_dataframe(lane, gpkg, layer="lanes_polygons", driver="GPKG")
        metadata = self.root / "map-version.json"
        metadata.write_bytes(boundary.canonical({"fake": {"version": "1"}}))
        info = gpkg.stat()
        fixture.request["map_metadata"] = {"path": str(metadata), "sha256": boundary.digest(metadata.read_bytes())}
        fixture.request["map_files"] = {"fake": {"path": str(gpkg), "size_bytes": info.st_size,
                                                 "mtime_ns": info.st_mtime_ns, "version": "1"}}
        scope = boundary.load_scope(fixture.write())
        before = {path.name: (path.stat().st_size, path.stat().st_mtime_ns) for path in self.root.iterdir()}
        with patch.object(GPKGMapsDB, "__init__", bomb), patch.object(BlobStoreCreator, "create_mapsdb", bomb):
            maps = source.ReadonlyVectorMaps(scope)
            api = source.readonly_map(scope, "fake", maps)
            values = api._load_vector_map_layer("lanes_polygons")
            self.assertEqual(len(values), 1)
            self.assertAlmostEqual(float(values.geometry.iloc[0].area), 1.0)
            with self.assertRaises(boundary.BoundaryError):
                maps.load_layer("fake", "drivable_area")
        after = {path.name: (path.stat().st_size, path.stat().st_mtime_ns) for path in self.root.iterdir()}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
