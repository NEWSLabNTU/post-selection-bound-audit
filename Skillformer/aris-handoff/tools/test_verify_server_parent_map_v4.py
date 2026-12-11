import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import verify_server_parent_map_v4 as target

try:
    import geopandas as gpd
    import pyogrio
    import pyproj
    from shapely.geometry import LineString, Point
except (ImportError, OSError):
    gpd = pyogrio = pyproj = LineString = Point = None


PARENT = "2021.09.07.15.28.24_veh-40"
ARCHIVE = "train_boston"
CITY = "boston"
LOCATION = "us-ma-boston"
VERSION = "9.12.1817"
HEADER = "role,recording_id,vehicle_day,city,pool,archive,db_shards,frames,grid_points,valid_anchors_provisional,metadata_verified\n"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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
class GenericMapAlignmentV4Tests(unittest.TestCase):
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
        parents_csv = os.path.join(work_root, "controls", "parents.csv")
        Path(parents_csv).parent.mkdir(parents=True)
        Path(parents_csv).write_bytes((
            HEADER + "D0,%s,2021.09.07_veh-40,%s,reservoir,%s,3,1000,50,40,True\n"
            % (PARENT, CITY, ARCHIVE)).encode("utf-8"))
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
        request = {"schema": "skillformer_server_parent_map_request_v4",
                   "contract_id": target.CONTRACT,
                   "parents_csv": {"path": parents_csv, "sha256": sha(parents_csv)},
                   "role": "D0", "parent_log": PARENT, "archive": ARCHIVE,
                   "expected_location": LOCATION, "expected_shard_count": 3,
                   "all_registered_shards_included": True, "db_files": db_rows,
                   "map_metadata": {"path": metadata, "sha256": sha(metadata)},
                   "map_file": {**identity(gpkg), "location": LOCATION, "version": VERSION,
                                "approved_sha256": "a" * 64},
                   "samples": target.SAMPLES, "thresholds": target.THRESHOLDS}
        request_path = os.path.join(work_root, "request.json")
        Path(request_path).write_bytes(target.canonical(request))
        return data_root, work_root, request_path, sha(request_path), request

    def set_frozen_row(self, request, role="D0", city=CITY, archive=ARCHIVE, shards=3):
        path = request["parents_csv"]["path"]
        Path(path).write_bytes((
            HEADER + "%s,%s,2021.09.07_veh-40,%s,reservoir,%s,%d,1000,50,40,True\n"
            % (role, PARENT, city, archive, shards)).encode("utf-8"))
        request["parents_csv"]["sha256"] = sha(path)

    def test_frozen_d0_alignment_keeps_thresholds_and_whitelist(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, request_sha, request = self.prepare(root)
            output = os.path.join(work_root, "report.json")
            report = target.run(path, request_sha, output, data_root, work_root)
            self.assertEqual((report["parent_log"], report["city"]), (PARENT, CITY))
            self.assertEqual(report["parents_csv"], request["parents_csv"])
            self.assertTrue(report["aligned_by_precommitted_rule"])
            self.assertEqual(report["samples"], 50)
            self.assertFalse(report["future_target_or_label_read"])
            self.assertFalse(report["directory_listing"])
            self.assertTrue(report["whole_parent_ego_timeline_read"])
            self.assertFalse(target.passes(report["controls_shifted"]["east_50m"]))
            self.assertFalse(target.passes(report["controls_shifted"]["north_50m"]))

    def test_frozen_a_b_and_outside_refuse_before_db_open(self):
        for role in ("A", "B"):
            with self.subTest(role=role), tempfile.TemporaryDirectory() as root:
                data_root, work_root, _, _, request = self.prepare(root)
                self.set_frozen_row(request, role=role)
                with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                    with self.assertRaisesRegex(target.Refused, "not D0"):
                        target.validate_request(request, data_root, work_root)
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, request = self.prepare(root)
            request["parent_log"] = "2021.09.08.00.00.00_veh-40"
            with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                with self.assertRaisesRegex(target.Refused, "outside frozen"):
                    target.validate_request(request, data_root, work_root)

    def test_archive_city_and_shard_mismatch_refuse_before_db_open(self):
        cases = (({"archive": "wrong"}, {}, "archive differs"),
                 ({}, {"city": "singapore"}, "city/location"),
                 ({}, {"shards": 4}, "shard count"))
        for request_changes, frozen_changes, pattern in cases:
            with self.subTest(pattern=pattern), tempfile.TemporaryDirectory() as root:
                data_root, work_root, _, _, request = self.prepare(root)
                request.update(request_changes)
                self.set_frozen_row(request, **frozen_changes)
                with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                    with self.assertRaisesRegex(target.Refused, pattern):
                        target.validate_request(request, data_root, work_root)

    def test_identity_mismatch_refuses_before_sqlite_open(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, _, request = self.prepare(root)
            request["db_files"][0]["size_bytes"] += 1
            Path(path).write_bytes(target.canonical(request))
            request_sha = sha(path)
            with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB opened")):
                with self.assertRaisesRegex(target.Refused, "size/mtime"):
                    target.run(path, request_sha, os.path.join(work_root, "report.json"), data_root, work_root)

    def test_log_identity_gate_precedes_ego_read(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, _, request = self.prepare(root)
            bad_db = request["db_files"][0]["path"]
            os.remove(bad_db)
            make_db(bad_db, 0, logfile="wrong")
            request["db_files"][0].update(identity(bad_db))
            Path(path).write_bytes(target.canonical(request))
            with self.assertRaisesRegex(target.Refused, "log identity"):
                target.run(path, sha(path), os.path.join(work_root, "report.json"), data_root, work_root)


if __name__ == "__main__":
    unittest.main()
