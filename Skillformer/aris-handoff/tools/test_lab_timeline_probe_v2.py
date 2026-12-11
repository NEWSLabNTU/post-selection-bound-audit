#!/usr/bin/env python3
"""Local-only tests for lab_timeline_probe_v2 and its validator; no SSH or nuPlan data."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import sys
import time
import types
import unittest
from unittest import mock


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


PROBE = _load("lab_timeline_probe_v2")
VALIDATOR = _load("validate_timeline_probe_v2")
SENTINEL_X = 987654.321
SENTINEL_FILENAME = "must_not_emit_filename"
FRAME_US = 50_000  # 20 Hz
LIMITS = {"timeout_seconds": 60, "throttle_ms": 0}


def make_db(path: Path, recording: str, timestamps: list[int], location: str = "boston", log_rows: int = 1, map_version: str = "us-ma-boston") -> None:
    connection = sqlite3.connect(path)
    try:
        connection.executescript(
            """
            CREATE TABLE log (token BLOB PRIMARY KEY, vehicle_name TEXT, date TEXT, timestamp INTEGER, logfile TEXT, location TEXT, map_version TEXT);
            CREATE TABLE ego_pose (token BLOB PRIMARY KEY, timestamp INTEGER, x REAL, y REAL);
            CREATE TABLE lidar_pc (token BLOB PRIMARY KEY, next_token BLOB, prev_token BLOB, ego_pose_token BLOB, lidar_token BLOB, scene_token BLOB, filename TEXT, timestamp INTEGER);
            CREATE TABLE lidar_box (token BLOB PRIMARY KEY, lidar_pc_token BLOB, x REAL, y REAL);
            """
        )
        connection.executemany(
            "INSERT INTO log VALUES (?, ?, ?, ?, ?, ?, ?)",
            [(bytes([index]), "".join(ch for ch in recording.split("_")[-1] if ch.isdigit()), "2021-05-12", 1, recording, location, map_version) for index in range(log_rows)],
        )
        tokens = [index.to_bytes(8, "big") for index in range(len(timestamps))]
        connection.executemany("INSERT INTO ego_pose VALUES (?, ?, ?, ?)", [(t, v, SENTINEL_X, SENTINEL_X) for t, v in zip(tokens, timestamps)])
        connection.executemany(
            "INSERT INTO lidar_pc VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [(t, None, None, t, b"l", b"s", SENTINEL_FILENAME, v) for t, v in zip(tokens, timestamps)],
        )
        connection.executemany("INSERT INTO lidar_box VALUES (?, ?, ?, ?)", [(t, t, SENTINEL_X, SENTINEL_X) for t in tokens])
        connection.commit()
    finally:
        connection.close()


def frames(start_s: float, end_s: float) -> list[int]:
    count = int(round((end_s - start_s) * 1_000_000 / FRAME_US)) + 1
    return [int(start_s * 1_000_000) + index * FRAME_US for index in range(count)]


class Fixture:
    """Synthetic extraction root, registration CSVs and DB shards."""

    def __init__(self, base: Path):
        self.root = base / "extracted"
        self.splits = base / "splits"
        self.root.mkdir()
        self.splits.mkdir()
        # (recording, vehicle_day, city, archive, pool)
        self.train = [
            ("2021.05.01.10.00.00_veh-01", "veh-01_2021.05.01", "boston", "train_boston"),
            ("2021.05.01.12.00.00_veh-01", "veh-01_2021.05.01", "boston", "train_boston"),  # same day as an exclusion
            ("2021.05.02.10.00.00_veh-02", "veh-02_2021.05.02", "las_vegas", "train_vegas_1"),
            ("2021.05.03.10.00.00_veh-03", "veh-03_2021.05.03", "pittsburgh", "train_pittsburgh"),
            ("2021.05.04.10.00.00_veh-04", "veh-04_2021.05.04", "singapore", "train_singapore"),
            ("2021.05.05.10.00.00_veh-05", "veh-05_2021.05.05", "unverified", "test"),
            ("2021.05.06.10.00.00_veh-06", "veh-06_2021.05.06", "boston", "train_boston"),
        ]
        self.development = [
            ("2021.06.01.10.00.00_veh-07", "veh-07_2021.06.01", "las_vegas", "val"),
            ("2021.06.02.10.00.00_veh-08", "veh-08_2021.06.02", "singapore", "val"),
            ("2021.06.03.10.00.00_veh-10", "veh-10_2021.06.03", "unverified", "test"),
        ]
        self.exclusions = ("2021.05.01.10.00.00_veh-01",)
        self.expected_pools = {"reservoir": (4, 4), "v0": (2, 2)}
        allow = []
        for recording, _day, city, _archive in self.train + self.development:
            directory = self.root / "data" / "cache" / city
            directory.mkdir(parents=True, exist_ok=True)
            # Two shards per recording with one duplicated boundary frame and a mid-recording gap.
            parts = [frames(0.0, 20.0), frames(20.0, 31.0) + frames(31.5, 60.0)]
            for index, stamps in enumerate(parts):
                name = f"{recording}_{index * 100:05d}_{index * 100 + 99:05d}.db"
                path = directory / name
                # As observed in the stage A pilot: some cities store the map name in log.location.
                location = PROBE.CITY_MAPS[city][0] if city in ("pittsburgh", "singapore") else city
                make_db(path, recording, stamps, location=location, map_version=PROBE.CITY_MAPS.get(city, ('unknown',))[0] + '.gpkg')
                allow.append({
                    "member_path": f"data/cache/{city}/{name}",
                    "recording_id": recording,
                    "uncompressed_db_bytes": str(path.stat().st_size),
                })
        self.hashes = {}
        self._csv("train_development_full_db_extraction_allowlist.csv", ["member_path", "recording_id", "uncompressed_db_bytes"], allow)
        self._csv("train_pool_v2_recordings.csv", list(PROBE.ROLE_FIELDS), [self._role("train", row) for row in self.train])
        self._csv("development_v2_full_recordings.csv", list(PROBE.ROLE_FIELDS), [self._role("development", row) for row in self.development])
        self._csv("confirmation_recordings.csv", list(PROBE.ROLE_FIELDS), [self._role("confirmation", ("2021.07.01.10.00.00_veh-09", "veh-09_2021.07.01", "boston", "val"))])
        self._csv("sealed20_recordings.csv", list(PROBE.ROLE_FIELDS), [])

    @staticmethod
    def _role(split, row):
        recording, day, city, archive = row
        return {"split": split, "vehicle_day": day, "recording_id": recording, "archive": archive, "city": city}

    def _csv(self, name, fields, rows):
        path = self.splits / name
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        self.hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()

    def run(self, stage="pilot", **overrides):
        counter = {"read_bytes": 0, "rchar": 0}

        def io_reader():
            counter["read_bytes"] += 1000
            counter["rchar"] += 1000
            return dict(counter)

        kwargs = dict(
            stage=stage, root=self.root, splits=self.splits, registration_sha256=self.hashes,
            exclusions=self.exclusions, expected_pools=self.expected_pools, max_read_bytes=10**9,
            deadline=time.monotonic() + 60, timeout_seconds=60, throttle_ms=0, io_reader=io_reader,
        )
        kwargs.update(overrides)
        return PROBE.run(**kwargs)


class TimelineRuleTests(unittest.TestCase):
    def test_continuous_timeline_grid(self):
        result = PROBE.timeline_windows(frames(0.0, 30.0))
        # anchors at 2, 7, 12, 17, 22, 27 s; the last window ends at 30 s.
        self.assertEqual(result["grid_points"], 6)
        self.assertEqual(result["valid_anchors"], 6)
        self.assertEqual(result["valid_k_ranges"], [[0, 5]])

    def test_gap_invalidates_only_overlapping_windows(self):
        result = PROBE.timeline_windows(frames(0.0, 31.0) + frames(31.5, 60.0))
        self.assertEqual(result["segments"], 2)
        self.assertEqual(result["gaps_over_limit"], 1)
        # anchor 32 s spans [30, 35] across the 31.0-31.5 s gap; 27 s ends at 30 s and stays valid.
        self.assertEqual(result["grid_points"], 12)
        self.assertEqual(result["valid_k_ranges"], [[0, 5], [7, 11]])
        self.assertEqual(result["invalid_anchors"], 1)

    def test_gap_at_limit_is_allowed_and_duplicates_removed(self):
        stamps = [0, 150_000] + frames(0.2, 10.0) + [150_000]
        result = PROBE.timeline_windows(stamps)
        self.assertEqual(result["segments"], 1)
        self.assertEqual(result["duplicate_frames_removed"], 1)

    def test_empty_timeline(self):
        self.assertEqual(PROBE.timeline_windows([])["status"], "no_frames")

    def test_origin_is_first_time_with_complete_history(self):
        result = PROBE.timeline_windows(frames(0.0, 0.5) + frames(1.0, 40.0))
        # The first 0.5 s segment cannot hold 2 s of history; the origin is 1.0 s + 2 s.
        self.assertEqual(result["origin_us"], 3_000_000)
        self.assertEqual(result["grid_points"], 7)
        self.assertEqual(result["valid_k_ranges"], [[0, 6]])
        self.assertEqual(result["segment_bounds"], [[0, 500_000], [1_000_000, 40_000_000]])

    def test_no_segment_long_enough_has_no_grid(self):
        result = PROBE.timeline_windows(frames(0.0, 1.0) + frames(1.5, 3.0))
        self.assertIsNone(result["origin_us"])
        self.assertEqual(result["grid_points"], 0)


class DatabaseReadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "shard.db"
        make_db(self.path, "2021.05.01.10.00.00_veh-01", frames(0.0, 5.0))

    def tearDown(self):
        self.tmp.cleanup()

    def test_only_timestamps_and_log_metadata_are_read(self):
        result = PROBE.read_db(self.path, time.monotonic() + 30)
        self.assertEqual(len(result["timestamps"]), 101)
        self.assertEqual(set(result["log_rows"][0]), set(PROBE.LOG_COLUMNS))
        text = json.dumps(result)
        self.assertNotIn(str(SENTINEL_X), text)
        self.assertNotIn(SENTINEL_FILENAME, text)

    def test_authorizer_denies_every_other_column_and_table(self):
        connection = sqlite3.connect(f"file:{self.path.as_posix()}?mode=ro&immutable=1", uri=True)
        try:
            connection.set_authorizer(PROBE._authorizer)
            for query in (
                "SELECT x FROM ego_pose", "SELECT filename FROM lidar_pc", "SELECT ego_pose_token FROM lidar_pc",
                "SELECT x FROM lidar_box", "SELECT token FROM log", "SELECT * FROM lidar_pc",
                "SELECT count(*) FROM lidar_box", "SELECT max(timestamp) FROM lidar_pc", "PRAGMA table_info(lidar_pc)",
            ):
                with self.assertRaises(sqlite3.DatabaseError, msg=query):
                    connection.execute(query).fetchall()
            self.assertEqual(len(connection.execute("SELECT timestamp FROM lidar_pc").fetchall()), 101)
        finally:
            connection.close()

    def test_sidecar_rejected_and_file_unchanged(self):
        before = self.path.read_bytes()
        PROBE.read_db(self.path, time.monotonic() + 30)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertFalse(Path(str(self.path) + "-journal").exists())
        Path(str(self.path) + "-wal").write_bytes(b"")
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(self.path, time.monotonic() + 30)

    def _replace_table(self, statements):
        connection = sqlite3.connect(self.path)
        try:
            connection.executescript(statements)
            connection.commit()
        finally:
            connection.close()

    def test_view_or_missing_table_is_rejected_before_reads(self):
        self._replace_table("ALTER TABLE lidar_pc RENAME TO lidar_raw; CREATE VIEW lidar_pc AS SELECT x AS timestamp FROM ego_pose;")
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(self.path, time.monotonic() + 30)

    def test_missing_log_table_is_rejected(self):
        self._replace_table("DROP TABLE log;")
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(self.path, time.monotonic() + 30)

    def test_virtual_table_is_rejected(self):
        try:
            self._replace_table("DROP TABLE log; CREATE VIRTUAL TABLE log USING fts5(vehicle_name, date, timestamp, logfile, location, map_version);")
        except sqlite3.OperationalError:
            self.skipTest("fts5 unavailable in this SQLite build")
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(self.path, time.monotonic() + 30)

    def test_identity_change_during_read_aborts(self):
        real_stat = os.stat
        calls = {"n": 0}

        def fake_stat(path, *args, **kwargs):
            result = real_stat(path, *args, **kwargs)
            if str(path) != str(self.path):
                return result
            calls["n"] += 1
            if calls["n"] == 1:
                return result
            fields = {name: getattr(result, name) for name in ("st_dev", "st_ino", "st_size", "st_ctime_ns", "st_atime_ns", "st_mode")}
            return types.SimpleNamespace(st_mtime_ns=result.st_mtime_ns + 1, **fields)

        with mock.patch.object(PROBE.os, "stat", fake_stat):
            with self.assertRaises(PROBE.ProbeError):
                PROBE.read_db(self.path, time.monotonic() + 30)

    def test_frame_and_log_row_bounds(self):
        with mock.patch.object(PROBE, "MAX_FRAMES_PER_DB", 10), mock.patch.object(PROBE, "FETCH_CHUNK", 5):
            with self.assertRaises(PROBE.ProbeError):
                PROBE.read_db(self.path, time.monotonic() + 30)
        crowded = Path(self.tmp.name) / "crowded.db"
        make_db(crowded, "2021.05.01.10.00.00_veh-01", frames(0.0, 1.0), log_rows=PROBE.MAX_LOG_ROWS + 1)
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(crowded, time.monotonic() + 30)

    def test_deadline_is_enforced(self):
        with self.assertRaises(PROBE.ProbeError):
            PROBE.read_db(self.path, time.monotonic() - 1)


class RegistrationAndSelectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fixture = Fixture(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def test_pools_exclude_whole_days_and_test_namespace(self):
        payload = self.fixture.run(stage="full")
        reservoir = {row["recording_id"] for row in payload["registration"]["pool_rows"]["reservoir"]}
        self.assertNotIn("2021.05.01.12.00.00_veh-01", reservoir)  # same vehicle-day as an exclusion
        self.assertNotIn("2021.05.05.10.00.00_veh-05", reservoir)  # test namespace
        self.assertEqual(payload["registration"]["excluded_vehicle_days"], ["veh-01_2021.05.01"])
        v0 = {row["recording_id"] for row in payload["registration"]["pool_rows"]["v0"]}
        self.assertNotIn("2021.06.03.10.00.00_veh-10", v0)  # test namespace leaves V0 too
        self.assertEqual(len(payload["recordings"]), 6)

    def test_capacity_mismatch_fails_closed(self):
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(expected_pools={"reservoir": (5, 5), "v0": (2, 2)})

    def test_exclusion_outside_train_pool_fails_closed(self):
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(exclusions=("2021.12.31.10.00.00_veh-99",))

    def test_registration_hash_is_checked_before_parsing(self):
        hashes = dict(self.fixture.hashes, **{"train_pool_v2_recordings.csv": "0" * 64})
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(registration_sha256=hashes)

    def test_pilot_selects_one_recording_per_city_deterministically(self):
        payload = self.fixture.run(stage="pilot")
        cities = [item["city"] for item in payload["recordings"]]
        self.assertEqual(sorted(cities), sorted(set(cities)))
        self.assertEqual(payload["selected_recordings"], PROBE.select_recordings(payload["registration"]["pool_rows"], "pilot"))
        self.assertEqual(payload["batch"], {"index": 1, "count": 1, "rule": PROBE.BATCH_RULE})
        self.assertEqual(payload, self.fixture.run(stage="pilot") | {"io": payload["io"]})

    def test_merged_timeline_and_metadata(self):
        payload = self.fixture.run(stage="full")
        item = payload["recordings"][0]
        self.assertEqual(item["timeline"]["duplicate_frames_removed"], 1)
        self.assertEqual(item["timeline"]["segments"], 2)
        self.assertTrue(item["metadata_check"]["metadata_verified"], item["metadata_check"])
        for other in payload["recordings"]:
            self.assertTrue(other["metadata_check"]["metadata_verified"], other["metadata_check"])
        locations = {other["city"]: other["metadata_check"]["locations"] for other in payload["recordings"]}
        self.assertEqual(locations["singapore"], ["sg-one-north"])
        self.assertEqual(locations["las_vegas"], ["las_vegas"])
        self.assertEqual(payload["limits"], LIMITS)
        self.assertEqual(item["timeline"]["segment_bounds"][0][0], item["timeline"]["first_frame_us"])
        text = json.dumps(payload)
        self.assertNotIn(str(SENTINEL_X), text)
        self.assertNotIn(SENTINEL_FILENAME, text)

    def test_size_mismatch_and_unclean_paths_fail_closed(self):
        with self.assertRaises(PROBE.ProbeError):
            PROBE.validate_db_path(self.fixture.root, "../escape.db", 1)
        with self.assertRaises(PROBE.ProbeError):
            PROBE.validate_db_path(self.fixture.root, "/abs.db", 1)
        some = next(self.fixture.root.rglob("*.db"))
        relative = some.relative_to(self.fixture.root).as_posix()
        with self.assertRaises(PROBE.ProbeError):
            PROBE.validate_db_path(self.fixture.root, relative, some.stat().st_size + 1)

    def test_symlinked_db_is_rejected(self):
        some = next(self.fixture.root.rglob("*.db"))
        link = some.with_name("2021.05.01.10.00.00_veh-01_00900_00999.db")
        try:
            os.symlink(some, link)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable on this host")
        relative = link.relative_to(self.fixture.root).as_posix()
        with self.assertRaises(PROBE.ProbeError):
            PROBE.validate_db_path(self.fixture.root, relative, some.stat().st_size)

    def test_shard_name_must_match_recording(self):
        rows = [{"member_path": "data/cache/x/other_00000_00099.db", "recording_id": "rec", "uncompressed_db_bytes": "10"}]
        with self.assertRaises(PROBE.ProbeError):
            PROBE.map_shards(rows, ["rec"])
        with self.assertRaises(PROBE.ProbeError):
            PROBE.map_shards([], ["rec"])
        # A mislabelled row of an unselected recording also aborts: it could hide a selected shard.
        good = {"member_path": "data/cache/x/rec_00000_00099.db", "recording_id": "rec", "uncompressed_db_bytes": "10"}
        hidden = {"member_path": "data/cache/x/rec_00100_00199.db", "recording_id": "other", "uncompressed_db_bytes": "10"}
        with self.assertRaises(PROBE.ProbeError):
            PROBE.map_shards([good, hidden], ["rec"])

    def test_metadata_check_rules(self):
        recording = "2021.05.01.10.00.00_veh-08"
        log = {"logfile": recording + "_00005_00645", "location": "boston", "map_version": "us-ma-boston", "vehicle_name": "veh-08"}
        accepted = [
            log,
            dict(log, location="us-ma-boston"),  # map name stored in location (approved 2026-10-28)
            dict(log, map_version="us-ma-boston.gpkg"),
            dict(log, vehicle_name="8"),  # '8' equals 'veh-08' as an integer
        ]
        for case in accepted:
            result = PROBE.metadata_check(recording, "boston", [{"log_rows": 1, "log": case}])
            self.assertTrue(result["metadata_verified"], case)
        mixed = [{"log_rows": 1, "log": log}, {"log_rows": 1, "log": dict(log, location="us-ma-boston")}]
        self.assertTrue(PROBE.metadata_check(recording, "boston", mixed)["metadata_verified"])
        wrong = [
            dict(log, location="sg-one-north"),  # another city's map name
            dict(log, location="singapore"),  # another city's label
            dict(log, location="us-ma-boston.gpkg"),  # the suffix is accepted only on map_version
            dict(log, location="Boston"),
            dict(log, map_version="sg-one-north"),
            dict(log, map_version="boston"),
            dict(log, vehicle_name="35"),
            dict(log, logfile="2021.05.01.10.00.00_veh-081"),
        ]
        for case in wrong:
            result = PROBE.metadata_check(recording, "boston", [{"log_rows": 1, "log": case}])
            self.assertFalse(result["metadata_verified"], case)
        self.assertFalse(PROBE.metadata_check(recording, "boston", [{"log_rows": 2, "log": None}])["metadata_verified"])
        for city, maps in PROBE.CITY_MAPS.items():
            base = dict(log, map_version=maps[0])
            for other_city, other_maps in PROBE.CITY_MAPS.items():
                for location in (other_city, other_maps[0]):
                    result = PROBE.metadata_check(recording, city, [{"log_rows": 1, "log": dict(base, location=location)}])
                    self.assertEqual(result["location_matches_city"], other_city == city, (city, location))
            for location in ("", city.upper(), city + " ", maps[0] + ".gpkg"):
                result = PROBE.metadata_check(recording, city, [{"log_rows": 1, "log": dict(base, location=location)}])
                self.assertFalse(result["location_matches_city"], (city, location))
        unverified = dict(log, location="unverified")
        self.assertFalse(PROBE.metadata_check(recording, "unverified", [{"log_rows": 1, "log": unverified}])["metadata_verified"])

    def test_read_budget_aborts(self):
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(max_read_bytes=1500)

    def test_output_bound_and_exclusion_constant(self):
        with self.assertRaises(PROBE.ProbeError):
            PROBE.serialize({"x": "y" * 100}, 10)
        PROBE.check_exclusion_constant()
        with self.assertRaises(PROBE.ProbeError):
            PROBE.check_exclusion_constant(PROBE.KNOWN_B_EXCLUSIONS[:-1])

    def test_main_rejects_stage_and_batch_bounds(self):
        base = ["--timeout-seconds", "10", "--max-read-mib", "10", "--throttle-ms", "0"]
        for argv in (
            ["--stage", "pilot", "--batch", "1/1", "--timeout-seconds", "301", "--max-read-mib", "10", "--throttle-ms", "0"],
            ["--stage", "pilot", "--batch", "1/1", "--timeout-seconds", "10", "--max-read-mib", "4096", "--throttle-ms", "0"],
            ["--stage", "pilot", "--batch", "1/1", "--timeout-seconds", "10", "--max-read-mib", "10", "--throttle-ms", "5000"],
            ["--stage", "full", "--batch", "1/4", "--timeout-seconds", "1801", "--max-read-mib", "10", "--throttle-ms", "0"],
            ["--stage", "full", "--batch", "1/4", "--timeout-seconds", "10", "--max-read-mib", "16385", "--throttle-ms", "0"],
            ["--stage", "pilot", "--batch", "1/2", *base],
            ["--stage", "full", "--batch", "5/4", *base],
            ["--stage", "full", "--batch", "0/4", *base],
            ["--stage", "full", "--batch", "1/17", *base],
            ["--stage", "full", "--batch", "01/4", *base],
            ["--stage", "full", "--batch", "1/4/2", *base],
            ["--stage", "full", "--batch", " 1/4", *base],
            ["--stage", "full", "--batch", "1/4\n", *base],
            ["--stage", "full", "--batch", "1\u0663/16", *base],  # non-ASCII digit
            ["--stage", "full", "--batch", "+1/4", *base],
        ):
            # check_arguments tests the bounds on every host; main must call it before the platform check.
            with self.assertRaises(PROBE.ProbeError, msg=argv):
                PROBE.check_arguments(PROBE.build_parser().parse_args(argv))
            with mock.patch.object(PROBE.Path, "exists", side_effect=AssertionError("bounds not checked first")):
                with self.assertRaises(PROBE.ProbeError, msg=argv):
                    PROBE.main(argv)

    def test_arguments_at_the_caps_are_accepted(self):
        parser = PROBE.build_parser()
        for argv, batch in (
            (["--stage", "full", "--batch", "16/16", "--timeout-seconds", "1800", "--max-read-mib", "16384", "--throttle-ms", "1000"], (16, 16)),
            (["--stage", "full", "--batch", "1/4", "--timeout-seconds", "600", "--max-read-mib", "4096", "--throttle-ms", "50"], (1, 4)),
            (["--stage", "pilot", "--batch", "1/1", "--timeout-seconds", "300", "--max-read-mib", "2048", "--throttle-ms", "0"], (1, 1)),
        ):
            self.assertEqual(PROBE.check_arguments(parser.parse_args(argv)), batch)

    def test_batches_partition_the_full_selection(self):
        full = self.fixture.run(stage="full")
        everything = full["selected_recordings"]
        self.assertEqual(len(everything), 6)
        for count in (1, 2, 3, 4, 6):
            parts = [self.fixture.run(stage="full", batch=(index, count)) for index in range(1, count + 1)]
            selected = [recording for part in parts for recording in part["selected_recordings"]]
            self.assertEqual(sorted(selected), everything)
            self.assertEqual(len(selected), len(set(selected)))
            for index, part in enumerate(parts, start=1):
                self.assertEqual(part["selected_recordings"], everything[index - 1::count])
                self.assertEqual(part["batch"], {"index": index, "count": count, "rule": PROBE.BATCH_RULE})
                self.assertEqual(part["io"]["db_files_opened"], 2 * len(part["selected_recordings"]))
        # More batches than recordings leaves an empty batch, which fails closed.
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(stage="full", batch=(7, 7))
        with self.assertRaises(PROBE.ProbeError):
            self.fixture.run(stage="pilot", batch=(1, 2))


class HostTests(unittest.TestCase):
    def test_io_counters_on_linux(self):
        if not Path("/proc/self/io").exists():
            self.skipTest("/proc/self/io is Linux-only")
        counters = PROBE.read_io_counters()
        self.assertIn("read_bytes", counters)
        self.assertIn("write_bytes", counters)

    def test_alarm_aborts_without_stdout(self):
        if not hasattr(PROBE.signal, "SIGALRM") or not Path("/proc/self/io").exists():
            self.skipTest("SIGALRM and /proc/self/io are Linux-only")

        def slow_run(**_kwargs):
            time.sleep(5)
            return {}

        written = []
        with mock.patch.object(PROBE, "run", slow_run), mock.patch.object(PROBE, "serialize", lambda *a: written.append(a) or b""):
            with self.assertRaises(TimeoutError):
                PROBE.main(["--stage", "pilot", "--batch", "1/1", "--timeout-seconds", "1", "--max-read-mib", "10", "--throttle-ms", "0"])
        self.assertEqual(written, [])


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fixture = Fixture(Path(self.tmp.name))
        self.payload = json.loads(json.dumps(self.fixture.run(stage="pilot")))

    def tearDown(self):
        self.tmp.cleanup()

    def validate(self, payload):
        return VALIDATOR.validate(payload, expected_stage="pilot", expected_batch=(1, 1), approved_max_read_bytes=10**9,
                                  approved_limits=LIMITS, expected_pools=self.fixture.expected_pools)

    def test_valid_payload_passes(self):
        self.assertEqual(self.validate(self.payload), [])

    def test_tampering_is_detected(self):
        cases = []
        extra = json.loads(json.dumps(self.payload))
        extra["recordings"][0]["shards"][0]["x"] = 1.0
        cases.append(extra)
        anchors = json.loads(json.dumps(self.payload))
        anchors["recordings"][0]["timeline"]["valid_anchors"] += 1
        cases.append(anchors)
        selection = json.loads(json.dumps(self.payload))
        selection["selected_recordings"] = selection["selected_recordings"][:-1]
        cases.append(selection)
        constraint = json.loads(json.dumps(self.payload))
        constraint["constraints"]["authorized_reads"].append("ego_pose.x")
        cases.append(constraint)
        budget = json.loads(json.dumps(self.payload))
        budget["io"]["read_bytes"] = budget["io"]["max_read_bytes"] + 1
        cases.append(budget)

        def mutate(change):
            copy = json.loads(json.dumps(self.payload))
            change(copy)
            cases.append(copy)

        mutate(lambda p: p["registration"].__setitem__("ego_pose_x", [1.0]))
        mutate(lambda p: p["registration"]["pool_rows"].__setitem__("extra", []))
        mutate(lambda p: p["io"].__setitem__("extra", 1))
        mutate(lambda p: p["recordings"][0]["metadata_check"].__setitem__("extra", 1))
        mutate(lambda p: p["recordings"][0]["timeline"]["rule"].__setitem__("history_us", 1))
        mutate(lambda p: p["recordings"][0]["timeline"].__setitem__("status", "bogus"))
        mutate(lambda p: p["recordings"][0].__setitem__("city", "boston" if p["recordings"][0]["city"] != "boston" else "singapore"))
        mutate(lambda p: p["registration"].__setitem__("excluded_vehicle_days", []))
        mutate(lambda p: p["io"].__setitem__("max_read_bytes", 2**40))
        mutate(lambda p: p["io"].__setitem__("write_bytes", 4096))
        mutate(lambda p: p["recordings"][0]["metadata_check"].__setitem__("metadata_verified", False))
        mutate(lambda p: p["recordings"][0]["shards"][0]["log"].__setitem__("logfile", "someone_else"))
        mutate(lambda p: p["recordings"][0]["timeline"].__setitem__("valid_k_ranges", [[0, 1]]))
        mutate(lambda p: p.__setitem__("stage", "full"))
        mutate(lambda p: p["batch"].__setitem__("count", 2))
        mutate(lambda p: p["batch"].__setitem__("index", True))
        mutate(lambda p: p["limits"].__setitem__("timeout_seconds", 61))
        mutate(lambda p: p["limits"].__setitem__("throttle_ms", 1))
        mutate(lambda p: p["limits"].__setitem__("throttle_ms", False))
        mutate(lambda p: p.__delitem__("limits"))
        mutate(lambda p: p["io"].__setitem__("wall_seconds", 61.0))
        mutate(lambda p: p["io"].__setitem__("write_bytes", False))
        mutate(lambda p: p["io"].__setitem__("read_bytes", True))
        mutate(lambda p: p["io"].__setitem__("wall_seconds", True))
        mutate(lambda p: p.__setitem__("io", []))
        mutate(lambda p: p.__setitem__("recordings", [None]))
        mutate(lambda p: p["registration"].__setitem__("pool_rows", {"reservoir": [], "v0": None}))
        mutate(lambda p: p.__setitem__("schema", "skillformer_nuplan_timeline_probe_v1"))
        for index, case in enumerate(cases):
            self.assertTrue(self.validate(case), f"tamper case {index} passed")

    def test_cli_requires_approved_budget_and_rejects_truncation(self):
        path = Path(self.tmp.name) / "stdout.json"
        path.write_text(json.dumps(self.payload)[:-10], encoding="utf-8")
        with mock.patch.object(sys, "stdout", new=__import__("io").StringIO()):
            self.assertEqual(VALIDATOR.main([str(path), "--expected-stage", "pilot", "--expected-batch", "1/1", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"]), 3)
        for argv in (
            [str(path)],
            [str(path), "--expected-stage", "pilot", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"],
            [str(path), "--expected-stage", "pilot", "--expected-batch", "1/1", "--approved-max-read-mib", "2048"],
            [str(path), "--expected-stage", "pilot", "--expected-batch", "1/1\n", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"],
            [str(path), "--expected-stage", "pilot", "--expected-batch", "2/2", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"],
        ):
            with mock.patch.object(sys, "stderr", new=__import__("io").StringIO()), self.assertRaises(SystemExit):
                VALIDATOR.main(argv)


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fixture = Fixture(Path(self.tmp.name))
        self.parts = [json.loads(json.dumps(self.fixture.run(stage="full", batch=(index, 3)))) for index in (1, 2, 3)]

    def tearDown(self):
        self.tmp.cleanup()

    def coverage(self, parts):
        return VALIDATOR.validate_coverage(parts, expected_count=3, expected_stage="full", approved_max_read_bytes=10**9,
                                           approved_limits=LIMITS, expected_pools=self.fixture.expected_pools)

    def test_complete_set_passes_and_each_batch_validates(self):
        self.assertEqual(self.coverage(self.parts), [])
        for index, part in enumerate(self.parts, start=1):
            self.assertEqual(VALIDATOR.validate(part, expected_stage="full", expected_batch=(index, 3), approved_max_read_bytes=10**9,
                                                approved_limits=LIMITS, expected_pools=self.fixture.expected_pools), [])
            wrong = (index % 3 + 1, 3)
            self.assertTrue(VALIDATOR.validate(part, expected_stage="full", expected_batch=wrong, approved_max_read_bytes=10**9,
                                               approved_limits=LIMITS, expected_pools=self.fixture.expected_pools))

    def test_incomplete_reordered_or_inconsistent_sets_fail(self):
        a, b, c = self.parts
        self.assertTrue(self.coverage([a, b]))
        self.assertTrue(self.coverage([b, a, c]))
        self.assertTrue(self.coverage([a, a, c]))
        self.assertTrue(self.coverage([]))
        altered = json.loads(json.dumps(c))
        altered["registration"]["excluded_vehicle_days"] = altered["registration"]["excluded_vehicle_days"] + ["veh-99_2021.01.01"]
        self.assertTrue(self.coverage([a, b, altered]))
        dropped = json.loads(json.dumps(c))
        dropped["selected_recordings"] = dropped["selected_recordings"][:-1]
        dropped["recordings"] = dropped["recordings"][:-1]
        self.assertTrue(self.coverage([a, b, dropped]))
        budget = json.loads(json.dumps(self.fixture.run(stage="full", batch=(3, 3), max_read_bytes=10**9 + 1)))
        self.assertTrue(self.coverage([a, b, budget]))
        slow = json.loads(json.dumps(self.fixture.run(stage="full", batch=(3, 3), throttle_ms=1)))
        self.assertTrue(self.coverage([a, b, slow]))
        pilot = json.loads(json.dumps(self.fixture.run(stage="pilot")))
        self.assertTrue(self.coverage([a, b, pilot]))
        self.assertTrue(VALIDATOR.validate_coverage([a, b], expected_count=2, expected_stage="full", approved_max_read_bytes=10**9,
                                                    approved_limits=LIMITS, expected_pools=self.fixture.expected_pools))

    def test_cli_coverage_mode(self):
        paths = []
        for index in (1, 2, 3):
            path = Path(self.tmp.name) / f"b{index}.json"
            path.write_text(json.dumps(self.fixture.run(stage="full", batch=(index, 3), max_read_bytes=2048 * 1024 * 1024)), encoding="utf-8")
            paths.append(str(path))
        argv = ["--expected-stage", "full", "--coverage", "3", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"]
        real = VALIDATOR.validate_coverage
        pools = self.fixture.expected_pools

        def run_cli(files):
            output = __import__("io").StringIO()
            with mock.patch.object(VALIDATOR, "validate_coverage", lambda parts, **kw: real(parts, **dict(kw, expected_pools=pools))), \
                    mock.patch.object(sys, "stdout", new=output):
                code = VALIDATOR.main([*files, *argv])
            return code, json.loads(output.getvalue())

        code, summary = run_cli(paths)
        self.assertEqual((code, summary["verdict"], summary["mode"], summary["recordings"]), (0, "VALID", "coverage", 6), summary)
        code, summary = run_cli([paths[1], paths[0], paths[2]])
        self.assertEqual((code, summary["verdict"]), (3, "INVALID"))
        code, summary = run_cli([paths[0], paths[1], str(Path(self.tmp.name) / "missing.json")])
        self.assertEqual((code, summary["verdict"]), (3, "INVALID"))
        self.assertIn(f"{Path(self.tmp.name).name}/missing.json", summary["problems"][0])
        # With no loadable payload the summary reports unknown totals, not measured-looking zeros.
        missing = [str(Path(self.tmp.name) / f"missing{index}.json") for index in (1, 2, 3)]
        code, summary = run_cli(missing)
        self.assertEqual((code, summary["write_bytes"], summary["read_bytes"], summary["wall_seconds"]), (3, None, None, None))
        with mock.patch.object(sys, "stderr", new=__import__("io").StringIO()), self.assertRaises(SystemExit):
            VALIDATOR.main([*paths, "--expected-stage", "full", "--expected-batch", "1/3", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"])
        with mock.patch.object(sys, "stderr", new=__import__("io").StringIO()), self.assertRaises(SystemExit):
            VALIDATOR.main([*paths, "--expected-stage", "full", "--coverage", "4", "--approved-max-read-mib", "2048", "--approved-timeout-seconds", "60", "--approved-throttle-ms", "0"])


if __name__ == "__main__":
    unittest.main()
