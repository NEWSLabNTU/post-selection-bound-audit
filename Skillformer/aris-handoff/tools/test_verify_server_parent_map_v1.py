import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import verify_server_parent_map_v1 as target


PARENT = "2021.05.14.00.01.18_veh-30"
ARCHIVE = "train_vegas_1"
LOCATION = "us-nv-las-vegas-strip"
VERSION = "9.15.1915"


try:
    import geopandas as gpd
    import pyogrio
    from shapely.geometry import LineString, Point
except (ImportError, OSError):
    gpd = pyogrio = LineString = Point = None


def identity(path):
    info = os.stat(path)
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns}


def make_db(path, offset):
    connection = sqlite3.connect(path)
    try:
        connection.execute("CREATE TABLE log (logfile TEXT NOT NULL, map_version TEXT NOT NULL)")
        connection.execute("CREATE TABLE ego_pose (timestamp INTEGER NOT NULL, x REAL NOT NULL, y REAL NOT NULL)")
        connection.execute("INSERT INTO log VALUES (?, ?)", (os.path.basename(path)[:-3], LOCATION))
        connection.executemany(
            "INSERT INTO ego_pose VALUES (?, ?, ?)",
            [(offset + index, float(offset + index) / 10.0, float(offset + index) / 10.0)
             for index in range(20)],
        )
        connection.commit()
    finally:
        connection.close()


@unittest.skipUnless(gpd is not None, "geopandas/pyogrio/shapely required")
class MapAlignmentTests(unittest.TestCase):
    def prepare(self, root):
        data_root = os.path.realpath(os.path.join(root, "cache"))
        work_root = os.path.realpath(os.path.join(root, "work"))
        archive_root = os.path.join(data_root, ARCHIVE)
        os.makedirs(archive_root)
        os.makedirs(work_root)

        db_rows = []
        for index in range(4):
            path = os.path.join(archive_root, "%s_%05d_%05d.db" % (PARENT, index, index + 1))
            make_db(path, index * 20)
            db_rows.append({**identity(path), "parent_log": PARENT})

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
            json.dump({LOCATION: {"version": VERSION}}, handle)
        metadata_sha = hashlib.sha256(Path(metadata).read_bytes()).hexdigest()
        request = {
            "schema": "skillformer_server_parent_map_request_v1",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "role": "D0",
            "parent_log": PARENT,
            "archive": ARCHIVE,
            "expected_location": LOCATION,
            "all_registered_shards_included": True,
            "db_files": db_rows,
            "map_metadata": {"path": metadata, "sha256": metadata_sha},
            "map_file": {**identity(gpkg), "location": LOCATION, "version": VERSION,
                         "approved_sha256": "a" * 64},
            "samples": 50,
            "thresholds": target.THRESHOLDS,
        }
        request_path = os.path.join(work_root, "request.json")
        with open(request_path, "x", encoding="utf-8") as handle:
            json.dump(request, handle, sort_keys=True)
        request_sha = hashlib.sha256(Path(request_path).read_bytes()).hexdigest()
        return data_root, work_root, request_path, request_sha, db_rows

    def test_synthetic_alignment_and_shift_controls(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, request_path, request_sha, _ = self.prepare(root)
            output = os.path.join(work_root, "report.json")
            report = target.run(request_path, request_sha, output, data_root=data_root, work_root=work_root)
            self.assertTrue(report["aligned_by_precommitted_rule"])
            self.assertTrue(target.passes(report["actual"]))
            self.assertFalse(target.passes(report["controls_shifted"]["east_50m"]))
            self.assertFalse(target.passes(report["controls_shifted"]["north_50m"]))
            self.assertFalse(report["future_or_label_read"])
            self.assertEqual(report["ego_poses"], 80)
            self.assertEqual(report["samples"], 50)

    def test_identity_mismatch_refuses_before_sqlite_open(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, _, _, _, rows = self.prepare(root)
            bad = dict(rows[0])
            bad["size_bytes"] += 1
            with mock.patch.object(target.sqlite3, "connect", side_effect=AssertionError("DB was opened")):
                with self.assertRaisesRegex(target.Refused, "size/mtime differs"):
                    target.read_shard(bad, data_root, PARENT, LOCATION)


if __name__ == "__main__":
    unittest.main()
