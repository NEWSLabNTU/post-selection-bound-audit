import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import verify_server_parent_map_v2 as target


try:
    import geopandas as gpd
    import pyogrio
    import pyproj
    from shapely.geometry import LineString, Point
except (ImportError, OSError):
    gpd = pyogrio = pyproj = LineString = Point = None


def identity(path):
    info = os.stat(path)
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns}


def make_db(path, offset, logfile=None, location=target.LOCATION, extra_log=False):
    connection = sqlite3.connect(path)
    try:
        connection.execute("CREATE TABLE log (logfile TEXT NOT NULL, map_version TEXT NOT NULL)")
        connection.execute("CREATE TABLE ego_pose (timestamp INTEGER NOT NULL, x REAL NOT NULL, y REAL NOT NULL)")
        connection.execute("INSERT INTO log VALUES (?, ?)",
                           (logfile or os.path.basename(path)[:-3], location))
        if extra_log:
            connection.execute("INSERT INTO log VALUES (?, ?)", ("unexpected", location))
        connection.executemany(
            "INSERT INTO ego_pose VALUES (?, ?, ?)",
            [(offset + index, float(offset + index) / 10.0, float(offset + index) / 10.0)
             for index in range(20)],
        )
        connection.commit()
    finally:
        connection.close()


@unittest.skipUnless(gpd is not None, "geopandas/pyogrio/pyproj/shapely required")
class MapAlignmentTests(unittest.TestCase):
    def prepare(self, root):
        data_root = os.path.realpath(os.path.join(root, "cache"))
        work_root = os.path.realpath(os.path.join(root, "work"))
        archive_root = os.path.join(data_root, target.ARCHIVE)
        os.makedirs(archive_root)
        os.makedirs(work_root)

        db_rows = []
        for index in range(4):
            path = os.path.join(archive_root, "%s_%05d_%05d.db" % (target.PARENT, index, index + 1))
            make_db(path, index * 20)
            db_rows.append({**identity(path), "parent_log": target.PARENT})

        gpkg = os.path.join(work_root, "synthetic_map.gpkg")
        meta_frame = gpd.GeoDataFrame(
            {"key": ["projectedCoordSystem"], "value": ["EPSG:32611"]},
            geometry=[Point(0.0, 0.0)], crs="EPSG:32611",
        )
        line_frame = gpd.GeoDataFrame(
            {"name": ["diagonal"]},
            geometry=[LineString([(-100.0, -100.0), (1000.0, 1000.0)])], crs="EPSG:32611",
        )
        meta_frame.to_file(gpkg, layer="meta", driver="GPKG", engine="pyogrio")
        line_frame.to_file(gpkg, layer="baseline_paths", driver="GPKG", mode="a", engine="pyogrio")

        metadata = os.path.join(work_root, "map_metadata.json")
        with open(metadata, "x", encoding="utf-8") as handle:
            json.dump({target.LOCATION: {"version": target.VERSION}}, handle)
        metadata_sha = hashlib.sha256(Path(metadata).read_bytes()).hexdigest()
        request = {
            "schema": "skillformer_server_parent_map_request_v2",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "role": "D0",
            "parent_log": target.PARENT,
            "archive": target.ARCHIVE,
            "expected_location": target.LOCATION,
            "all_registered_shards_included": True,
            "db_files": db_rows,
            "map_metadata": {"path": metadata, "sha256": metadata_sha},
            "map_file": {**identity(gpkg), "location": target.LOCATION, "version": target.VERSION,
                         "approved_sha256": target.APPROVED_MAP_SHA256},
            "samples": 50,
            "thresholds": target.THRESHOLDS,
        }
        request_path = os.path.join(work_root, "request.json")
        with open(request_path, "x", encoding="utf-8") as handle:
            json.dump(request, handle, sort_keys=True)
        request_sha = hashlib.sha256(Path(request_path).read_bytes()).hexdigest()
        return data_root, work_root, request_path, request_sha, db_rows, request

    def test_synthetic_alignment_and_shift_controls(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, request_path, request_sha, _, _ = self.prepare(root)
            output = os.path.join(work_root, "report.json")
            report = target.run(request_path, request_sha, output, data_root=data_root, work_root=work_root)
            self.assertTrue(report["aligned_by_precommitted_rule"])
            self.assertTrue(target.passes(report["actual"]))
            self.assertFalse(target.passes(report["controls_shifted"]["east_50m"]))
            self.assertFalse(target.passes(report["controls_shifted"]["north_50m"]))
            self.assertFalse(report["future_target_or_label_read"])
            self.assertTrue(report["whole_parent_ego_timeline_read"])
            self.assertFalse(report["metrics_rounded_before_decision"])
            self.assertEqual(report["projection_unit"], "metre")
            self.assertEqual(report["ego_poses"], 80)

    def test_identity_mismatch_refuses_before_sqlite_open(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, _, _, _, rows, _ = self.prepare(root)
            bad = dict(rows[0])
            bad["size_bytes"] += 1
            with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB was opened")):
                with self.assertRaisesRegex(target.Refused, "size/mtime differs"):
                    target.read_shard(bad, data_root, target.LOCATION)

    def test_bad_internal_log_is_rejected_before_ego_query(self):
        scenarios = ({"logfile": "wrong"}, {"location": "wrong-location"}, {"extra_log": True})
        for scenario in scenarios:
            with self.subTest(scenario=scenario), tempfile.TemporaryDirectory() as root:
                data_root = os.path.join(root, "cache")
                archive_root = os.path.join(data_root, target.ARCHIVE)
                os.makedirs(archive_root)
                path = os.path.join(archive_root, target.PARENT + "_00000_00001.db")
                make_db(path, 0, **scenario)
                row = {**identity(path), "parent_log": target.PARENT}
                real_connect = target.sqlite3.connect
                queries = []

                class Spy:
                    def __init__(self, connection):
                        self.connection = connection

                    def __getattr__(self, name):
                        return getattr(self.connection, name)

                    def execute(self, sql, *args):
                        queries.append(sql)
                        if "FROM ego_pose" in sql:
                            raise AssertionError("ego query occurred before log identity gate")
                        return self.connection.execute(sql, *args)

                with mock.patch.object(target.sqlite3, "connect",
                                       side_effect=lambda *a, **kw: Spy(real_connect(*a, **kw))):
                    with self.assertRaisesRegex(target.Refused, "DB log identity/location differs"):
                        target.read_shard(row, data_root, target.LOCATION)
                self.assertFalse(any("FROM ego_pose" in sql for sql in queries))

    def test_request_is_locked_to_exact_parent(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, _, request = self.prepare(root)
            request["parent_log"] = "2021.05.14.00.01.19_veh-30"
            with self.assertRaisesRegex(target.Refused, "exact first D0 parent"):
                target.validate_request(request, data_root, work_root)

    def test_thresholds_use_unrounded_values_and_crs_must_be_metres(self):
        self.assertFalse(target.passes({"median_m": 1.0004, "p95_m": 2.0,
                                        "fraction_within_5m": 1.0}))
        with self.assertRaisesRegex(target.Refused, "must be projected"):
            target.projected_metre_crs("EPSG:4326", pyproj)


if __name__ == "__main__":
    unittest.main()
