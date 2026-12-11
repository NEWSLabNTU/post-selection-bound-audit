import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import verify_server_parent_map_v3 as target

try:
    import geopandas as gpd
    import pyogrio
    import pyproj
    from shapely.geometry import LineString, Point
except (ImportError, OSError):
    gpd = pyogrio = pyproj = LineString = Point = None


PARENT = "2021.09.07.15.28.24_veh-40"
ARCHIVE = "train_boston"
LOCATION = "us-ma-boston"
VERSION = "9.12.1817"


def identity(path):
    info = os.stat(path)
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns}


def make_db(path, offset, logfile=None, location=LOCATION):
    connection = sqlite3.connect(path)
    try:
        connection.execute("CREATE TABLE log (logfile TEXT NOT NULL, map_version TEXT NOT NULL)")
        connection.execute("CREATE TABLE ego_pose (timestamp INTEGER NOT NULL, x REAL NOT NULL, y REAL NOT NULL)")
        connection.execute("CREATE TABLE future_secret (label REAL, token BLOB)")
        connection.execute("INSERT INTO log VALUES (?, ?)", (logfile or os.path.basename(path)[:-3], location))
        connection.executemany("INSERT INTO ego_pose VALUES (?, ?, ?)",
                               [(offset + index, float(offset + index) / 10.0,
                                 float(offset + index) / 10.0) for index in range(30)])
        connection.execute("INSERT INTO future_secret VALUES (99.0, X'01')")
        connection.commit()
    finally:
        connection.close()


@unittest.skipUnless(gpd is not None, "geopandas/pyogrio/pyproj/shapely required")
class GenericMapAlignmentTests(unittest.TestCase):
    def prepare(self, root):
        data_root = os.path.realpath(os.path.join(root, "cache"))
        work_root = os.path.realpath(os.path.join(root, "work"))
        archive_root = os.path.join(data_root, ARCHIVE)
        os.makedirs(archive_root)
        os.makedirs(work_root)
        db_rows = []
        for index in range(3):
            path = os.path.join(archive_root, "%s_%05d_%05d.db" % (PARENT, index, index + 1))
            make_db(path, index * 30)
            db_rows.append({**identity(path), "parent_log": PARENT})
        gpkg = os.path.join(work_root, "maps", LOCATION, VERSION, "map.gpkg")
        os.makedirs(os.path.dirname(gpkg))
        meta_frame = gpd.GeoDataFrame({"key": ["projectedCoordSystem"], "value": ["EPSG:32619"]},
                                      geometry=[Point(0.0, 0.0)], crs="EPSG:32619")
        line_frame = gpd.GeoDataFrame({"name": ["diagonal"]},
                                      geometry=[LineString([(-100.0, -100.0), (1000.0, 1000.0)])],
                                      crs="EPSG:32619")
        meta_frame.to_file(gpkg, layer="meta", driver="GPKG", engine="pyogrio")
        line_frame.to_file(gpkg, layer="baseline_paths", driver="GPKG", mode="a", engine="pyogrio")
        metadata = os.path.join(work_root, "map_metadata.json")
        Path(metadata).write_text(json.dumps({LOCATION: {"version": VERSION}}, sort_keys=True), encoding="utf-8")
        request = {"schema": "skillformer_server_parent_map_request_v3",
                   "contract_id": target.CONTRACT, "role": "D0", "parent_log": PARENT,
                   "archive": ARCHIVE, "expected_location": LOCATION, "expected_shard_count": 3,
                   "all_registered_shards_included": True, "db_files": db_rows,
                   "map_metadata": {"path": metadata,
                                    "sha256": hashlib.sha256(Path(metadata).read_bytes()).hexdigest()},
                   "map_file": {**identity(gpkg), "location": LOCATION, "version": VERSION,
                                "approved_sha256": "a" * 64},
                   "samples": target.SAMPLES, "thresholds": target.THRESHOLDS}
        request_path = os.path.join(work_root, "request.json")
        Path(request_path).write_bytes(target.canonical(request))
        request_sha = hashlib.sha256(Path(request_path).read_bytes()).hexdigest()
        return data_root, work_root, request_path, request_sha, request

    def test_generic_d0_alignment_keeps_v2_thresholds_and_whitelist(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, sha, _ = self.prepare(root)
            output = os.path.join(work_root, "report.json")
            report = target.run(path, sha, output, data_root, work_root)
            self.assertEqual(report["parent_log"], PARENT)
            self.assertTrue(report["aligned_by_precommitted_rule"])
            self.assertEqual(report["thresholds"], {"median_m_max": 1.0, "p95_m_max": 3.0,
                                                     "fraction_within_5m_min": 0.95})
            self.assertEqual(report["samples"], 50)
            self.assertFalse(report["future_target_or_label_read"])
            self.assertFalse(report["directory_listing"])
            self.assertTrue(report["whole_parent_ego_timeline_read"])
            self.assertFalse(target.passes(report["controls_shifted"]["east_50m"]))
            self.assertFalse(target.passes(report["controls_shifted"]["north_50m"]))
            self.assertEqual(report["reads"], ["log.logfile/log.map_version (identity gate first)",
                                                "ego_pose.timestamp/x/y", "map metadata JSON",
                                                "GPKG meta and baseline_paths"])

    def test_non_d0_threshold_change_and_wrong_count_refuse_before_db(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, request = self.prepare(root)
            for mutate, pattern in (
                    (lambda value: value.__setitem__("role", "V0"), "contract/role"),
                    (lambda value: value["thresholds"].__setitem__("median_m_max", 2.0), "thresholds"),
                    (lambda value: value.__setitem__("expected_shard_count", 4), "shard count")):
                bad = json.loads(json.dumps(request))
                mutate(bad)
                with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                    with self.assertRaisesRegex(target.Refused, pattern):
                        target.validate_request(bad, data_root, work_root)

    def test_identity_mismatch_refuses_before_sqlite_open(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, _, request = self.prepare(root)
            request["db_files"][0]["size_bytes"] += 1
            Path(path).write_bytes(target.canonical(request))
            sha = hashlib.sha256(Path(path).read_bytes()).hexdigest()
            with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                with self.assertRaisesRegex(target.Refused, "size/mtime"):
                    target.run(path, sha, os.path.join(work_root, "report.json"), data_root, work_root)

    def test_log_identity_gate_precedes_ego_read(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, _, request = self.prepare(root)
            bad_db = request["db_files"][0]["path"]
            os.remove(bad_db)
            make_db(bad_db, 0, logfile="wrong")
            request["db_files"][0].update(identity(bad_db))
            Path(path).write_bytes(target.canonical(request))
            sha = hashlib.sha256(Path(path).read_bytes()).hexdigest()
            with self.assertRaisesRegex(target.Refused, "log identity"):
                target.run(path, sha, os.path.join(work_root, "report.json"), data_root, work_root)


if __name__ == "__main__":
    unittest.main()
