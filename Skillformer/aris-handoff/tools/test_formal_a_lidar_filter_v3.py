import copy
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal_a_lidar_filter_v3 as subject
from formal_data_extract_v3 import anchors as extractor_anchors
from formal_data_load_v3 import validate_input_record
from formal_time_grid_v3 import sample_grid


T0 = 1_700_000_000_000_000
PARENT = "2021.05.24.16.02.47_veh-35"
CITY = "las_vegas"
MAP_NAME = "us-nv-las-vegas-strip"
IDENTITY_BYTES = (
    b'{"anchor_timestamp_us":1700000002000000,'
    b'"parent_log":"2021.05.24.16.02.47_veh-35"}\n'
)
IDENTITY_SHA256 = (
    "54898d356d1314b721cce65115f4542d7475451ad3613d6b953bf8f5574b91d1"
)


def reference_identity_record_id(parent, anchor):
    """Independent literal implementation of the extractor/loader identity."""
    raw = (json.dumps(
        {"parent_log": parent, "anchor_timestamp_us": anchor},
        ensure_ascii=True, sort_keys=True, allow_nan=False,
        separators=(",", ":")) + "\n").encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def synthetic_frames(ranges, *, step_us=50_000):
    rows = []
    for start, end in ranges:
        for timestamp in range(start, end + 1, step_us):
            rows.append({"timestamp_us": timestamp,
                         "pose_timestamp_us": timestamp})
    return rows


def valid_input_row(anchor):
    history = list(range(anchor - 2_000_000, anchor, 100_000))
    return {
        "record_id": reference_identity_record_id(PARENT, anchor),
        "parent_log": PARENT,
        "anchor_timestamp_us": anchor,
        "agents": [[[0.0] * 9 for _ in range(20)]],
        "matrix": [],
        "agent_valid_mask": [[True] * 20],
        "map_valid_mask": [],
        "history_pose_timestamps_us": history,
        "ego_global_pose": [0.0, 0.0, 0.0],
        "anchor_pose_timestamp_us": anchor,
        "history_lidar_timestamps_us": history,
    }


def reference_grid(segments, last):
    origin = next((start + 2_000_000 for start, end in segments
                   if end - start >= 2_000_000), None)
    valid = []
    grid_points = 0
    if origin is not None:
        k = 0
        while origin + k * 5_000_000 + 3_000_000 <= last:
            anchor = origin + k * 5_000_000
            complete = any(start <= anchor - 2_000_000
                           and anchor + 3_000_000 <= end
                           for start, end in segments)
            if complete:
                if valid and valid[-1][1] == k - 1:
                    valid[-1][1] = k
                else:
                    valid.append([k, k])
            grid_points += 1
            k += 1
    return origin, grid_points, valid


def timeline(end_offset=11_000_000, segments=None):
    nominal_origin = T0 + 2_000_000
    if segments is None:
        segments = [[T0, nominal_origin + end_offset]]
    last = segments[-1][1]
    origin, grid_points, valid = reference_grid(segments, last)
    count = sum(right - left + 1 for left, right in valid)
    return {
        "status": "ok",
        "rule": {
            "history_us": 2_000_000,
            "future_us": 3_000_000,
            "stride_us": 5_000_000,
            "max_gap_us": 150_000,
        },
        "frames": 100,
        "duplicate_frames_removed": 0,
        "first_frame_us": segments[0][0],
        "last_frame_us": last,
        "segments": len(segments),
        "segment_bounds": segments,
        "gaps_over_limit": len(segments) - 1,
        "max_gap_us": 1_000_000 if len(segments) > 1 else 50_000,
        "origin_us": origin,
        "grid_points": grid_points,
        "valid_anchors": count,
        "invalid_anchors": grid_points - count,
        "valid_k_ranges": valid,
    }


def shard(parent=PARENT, vehicle="veh-35"):
    return {
        "member_path": "train/sample.db",
        "size_bytes": 123,
        "frames": 100,
        "log_rows": 1,
        "log": {
            "vehicle_name": vehicle,
            "date": "2021-05-24",
            "timestamp": 1,
            "logfile": parent,
            "location": CITY,
            "map_version": MAP_NAME,
        },
    }


def reference_metadata(parent, city, shards):
    logs = [item["log"] for item in shards if item["log"] is not None]
    logfiles = sorted({str(log["logfile"]) for log in logs})
    locations = sorted({str(log["location"]) for log in logs})
    map_names = sorted(
        {str(log["map_version"]).replace(".gpkg", "") for log in logs})
    vehicles = sorted({str(log["vehicle_name"]) for log in logs})

    def vehicle_number(value):
        digits = "".join(character for character in str(value)
                         if character.isdigit())
        return int(digits) if digits else None

    expected_vehicle = vehicle_number(parent.rsplit("_", 1)[-1])
    city_maps = {CITY: (MAP_NAME,)}
    checks = {
        "every_shard_has_one_log_row":
            bool(shards) and all(item["log_rows"] == 1 for item in shards),
        "logfile_matches_recording":
            bool(logfiles) and all(
                value == parent or value.startswith(parent + "_")
                for value in logfiles),
        "location_matches_city":
            bool(locations) and all(
                value == city or value in city_maps[city]
                for value in locations),
        "map_matches_city":
            bool(map_names) and all(
                value in city_maps[city] for value in map_names),
        "vehicle_matches_recording":
            bool(vehicles) and expected_vehicle is not None
            and all(vehicle_number(value) == expected_vehicle
                    for value in vehicles),
    }
    return {
        "logfiles": logfiles,
        "locations": locations,
        "map_names": map_names,
        "vehicle_names": vehicles,
        **checks,
        "metadata_verified": all(checks.values()),
    }


def payload(value=None):
    shards = [shard()]
    return {
        "schema": subject.TIMELINE_SCHEMA,
        "contract_id": subject.CONTRACT_ID,
        "recordings": [{
            "recording_id": PARENT,
            "pool": "reservoir",
            "vehicle_day": "2021.05.24_veh-35",
            "city": CITY,
            "archive": "train_vegas_1",
            "shards": shards,
            "metadata_check": reference_metadata(PARENT, CITY, shards),
            "timeline": value or timeline(),
        }],
    }


def candidate(k, jitter=0, parent=PARENT):
    anchor = T0 + 2_000_000 + k * 5_000_000 + jitter
    return {
        "record_id": reference_identity_record_id(parent, anchor),
        "parent_log": parent,
        "anchor_timestamp_us": anchor,
    }


class LidarFilterV3Tests(unittest.TestCase):
    def test_record_id_uses_independent_newline_terminated_vector(self):
        self.assertEqual(hashlib.sha256(IDENTITY_BYTES).hexdigest(),
                         IDENTITY_SHA256)
        self.assertEqual(
            reference_identity_record_id(PARENT, T0 + 2_000_000),
            IDENTITY_SHA256)
        self.assertEqual(
            subject.identity_record_id(PARENT, T0 + 2_000_000),
            IDENTITY_SHA256)
        self.assertNotEqual(
            hashlib.sha256(IDENTITY_BYTES[:-1]).hexdigest(),
            IDENTITY_SHA256)

    def test_real_loader_identity_rule_accepts_then_filter_classifies(self):
        row = valid_input_row(T0 + 2_000_000)
        validated = validate_input_record(row, {PARENT})
        decision = subject.classify_candidate(
            {name: row[name] for name in (
                "record_id", "parent_log", "anchor_timestamp_us")},
            timeline())
        self.assertEqual(validated["record_id"], IDENTITY_SHA256)
        self.assertTrue(decision["eligible_for_K_occupancy"])

    def test_real_anchors_and_sample_grid_on_regular_frames(self):
        frames = synthetic_frames([(T0, T0 + 12_000_000)])
        selected = list(extractor_anchors(frames))
        self.assertEqual(
            [desired for desired, _ in selected],
            [T0 + 2_000_000, T0 + 7_000_000,
             T0 + 12_000_000])
        self.assertEqual(
            [frame["timestamp_us"] for _, frame in selected],
            [desired for desired, _ in selected])
        history = sample_grid(
            frames, range(T0, T0 + 2_000_000, 100_000))
        self.assertEqual(len(history), 20)
        self.assertEqual(history[0]["timestamp_us"], T0)
        self.assertEqual(history[-1]["timestamp_us"],
                         T0 + 1_900_000)

    def test_real_anchors_initial_history_failure_shifts_origin(self):
        frames = synthetic_frames([(T0, T0 + 12_000_000)])
        for frame in frames:
            if frame["timestamp_us"] < T0 + 500_000:
                frame["pose_timestamp_us"] += 200_000
        selected = list(extractor_anchors(frames))
        self.assertEqual(selected[0][0], T0 + 2_500_000)
        self.assertEqual(selected[0][1]["timestamp_us"],
                         T0 + 2_500_000)
        history = sample_grid(
            frames,
            range(T0 + 500_000, T0 + 2_500_000, 100_000))
        self.assertEqual(len(history), 20)
        with self.assertRaisesRegex(
                subject.FilterError, "strict lidar-grid tolerance"):
            subject.classify_candidate(
                {"record_id": reference_identity_record_id(
                    PARENT, T0 + 2_500_000),
                 "parent_log": PARENT,
                 "anchor_timestamp_us": T0 + 2_500_000},
                timeline())

    def test_real_anchors_with_short_first_segment(self):
        second_start = T0 + 1_300_000
        frames = synthetic_frames([
            (T0, T0 + 1_000_000),
            (second_start, T0 + 12_000_000),
        ])
        selected = list(extractor_anchors(frames))
        self.assertEqual(selected[0][0], second_start + 1_950_000)
        self.assertEqual(selected[0][1]["timestamp_us"],
                         second_start + 1_950_000)
        history = sample_grid(
            frames,
            range(selected[0][0] - 2_000_000,
                  selected[0][0], 100_000))
        self.assertEqual(len(history), 20)
        self.assertEqual(history[0]["timestamp_us"], second_start)

    def test_includes_complete_and_excludes_tail_without_future_pose(self):
        index = subject.timeline_index([payload()])
        rows = subject.filter_rows(
            [candidate(0, 40_000), candidate(1, -40_000),
             candidate(2, 50_000)], index)
        self.assertEqual(
            [row["eligible_for_K_occupancy"] for row in rows],
            [True, True, False])
        self.assertEqual(rows[-1]["reason"],
                         "lidar_future_beyond_recording")
        self.assertNotIn("pose", json.dumps(rows))

    def test_future_crossing_a_gap_is_excluded(self):
        origin = T0 + 2_000_000
        value = timeline(segments=[
            [T0, origin + 6_000_000],
            [origin + 9_000_001, origin + 16_000_000],
        ])
        rows = subject.filter_rows(
            [candidate(0), candidate(1), candidate(2)],
            subject.timeline_index([payload(value)]))
        self.assertTrue(rows[0]["eligible_for_K_occupancy"])
        self.assertEqual(rows[1]["reason"], "lidar_future_incomplete")
        self.assertEqual(rows[2]["reason"], "lidar_history_incomplete")

    def test_strict_grid_tolerance_both_signs_and_identity_binding(self):
        value = timeline()
        for jitter in (-149_999, 149_999):
            self.assertTrue(subject.classify_candidate(
                candidate(0, jitter), value)["eligible_for_K_occupancy"])
        for jitter in (-150_000, 150_000):
            with self.assertRaisesRegex(
                    subject.FilterError, "strict lidar-grid tolerance"):
                subject.classify_candidate(candidate(0, jitter), value)
        wrong = candidate(0)
        wrong["record_id"] = "0" * 64
        with self.assertRaisesRegex(subject.FilterError, "does not bind"):
            subject.classify_candidate(wrong, value)

    def test_duplicate_identity_missing_parent_and_same_grid_fail_closed(self):
        index = subject.timeline_index([payload()])
        row = candidate(0)
        with self.assertRaisesRegex(subject.FilterError, "duplicated"):
            subject.filter_rows([row, dict(row)], index)
        other = candidate(
            0, parent="2021.05.24.17.57.11_veh-35")
        with self.assertRaisesRegex(subject.FilterError, "absent"):
            subject.filter_rows([other], index)
        with self.assertRaisesRegex(subject.FilterError, "same parent grid"):
            subject.filter_rows(
                [candidate(0, -40_000), candidate(0, 40_000)], index)

    def test_same_grid_is_rejected_across_parent_stream_chunks(self):
        index = subject.timeline_index([payload()])
        chunks = [
            (PARENT, [dict(candidate(0, -40_000), agents="first")]),
            (PARENT, [dict(candidate(0, 40_000), agents="second")]),
        ]
        with self.assertRaisesRegex(subject.FilterError, "same parent grid"):
            list(subject.filter_parent_stream(chunks, index))

    def test_parent_stream_materializes_one_shot_rows_and_keeps_values(self):
        index = subject.timeline_index([payload()])
        rows = (row for row in [
            dict(candidate(2), agents="tail"),
            dict(candidate(0), agents="first"),
        ])
        filtered = list(
            subject.filter_parent_stream([(PARENT, rows)], index))
        self.assertEqual(filtered[0][0], PARENT)
        self.assertEqual(
            [row["agents"] for row in filtered[0][1]], ["first"])

    def test_saved_valid_ranges_are_recomputed_independently(self):
        value = timeline()
        value["valid_k_ranges"] = [[0, 0]]
        value["valid_anchors"] = 1
        value["invalid_anchors"] = value["grid_points"] - 1
        with self.assertRaisesRegex(
                subject.FilterError, "valid_k_ranges differs"):
            subject.validate_timeline(value)

    def test_probe_origin_is_recomputed_from_segment_bounds(self):
        value = timeline(segments=[[T0, T0 + 5_000_000]])
        value["origin_us"] = T0 + 2_100_000
        value["grid_points"] = 0
        value["valid_anchors"] = 0
        value["invalid_anchors"] = 0
        value["valid_k_ranges"] = []
        with self.assertRaisesRegex(subject.FilterError,
                                   "origin differs"):
            subject.timeline_index([payload(value)])

    def test_metadata_evidence_is_required_recomputed_and_verified(self):
        missing = payload()
        missing["recordings"][0].pop("metadata_check")
        with self.assertRaisesRegex(subject.FilterError,
                                   "metadata check fields"):
            subject.timeline_index([missing])

        failed = payload()
        failed["recordings"][0]["shards"][0]["log"][
            "vehicle_name"] = "veh-99"
        failed["recordings"][0]["metadata_check"] = reference_metadata(
            PARENT, CITY, failed["recordings"][0]["shards"])
        self.assertFalse(
            failed["recordings"][0]["metadata_check"]["metadata_verified"])
        with self.assertRaisesRegex(subject.FilterError,
                                   "identity is not verified"):
            subject.timeline_index([failed])

        inconsistent = payload()
        inconsistent["recordings"][0]["shards"][0]["log"][
            "vehicle_name"] = "veh-99"
        with self.assertRaisesRegex(subject.FilterError,
                                   "differs from its recomputation"):
            subject.timeline_index([inconsistent])

    def test_report_marks_formal_comparison_not_performed(self):
        source = {
            "schema": subject.CANDIDATE_SCHEMA,
            "contract_id": subject.CONTRACT_ID,
            "role": "A",
            "source_manifest_sha256": "1" * 64,
            "records": [candidate(0), candidate(2)],
        }
        report = subject.build_report(
            source, [payload()], candidate_sha256="2" * 64,
            timeline_sha256=["3" * 64])
        self.assertEqual(
            (report["included_count"], report["excluded_count"]), (1, 1))
        self.assertEqual(
            report["formal_lidar_vs_full_rule_comparison"],
            "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE")
        self.assertFalse(
            report["matching_rule"]["future_pose_or_target_read"])
        self.assertTrue(
            report["matching_rule"]["parent_metadata_verified"])

    def _cli_fixture(self, root):
        source = {
            "schema": subject.CANDIDATE_SCHEMA,
            "contract_id": subject.CONTRACT_ID,
            "role": "A",
            "source_manifest_sha256": "1" * 64,
            "records": [candidate(0), candidate(2)],
        }
        candidate_path = root / "candidates.json"
        timeline_path = root / "timeline.json"
        candidate_path.write_bytes(subject.canonical(source))
        timeline_path.write_bytes(subject.canonical(payload()))
        candidate_sha = hashlib.sha256(
            candidate_path.read_bytes()).hexdigest()
        timeline_sha = hashlib.sha256(
            timeline_path.read_bytes()).hexdigest()
        return candidate_path, timeline_path, candidate_sha, timeline_sha

    def _argv(self, candidate_path, timeline_path, candidate_sha,
              timeline_sha, output):
        return [
            "--candidates", str(candidate_path),
            "--candidates-sha256", candidate_sha,
            "--timeline", str(timeline_path),
            "--timeline-sha256", timeline_sha,
            "--output", str(output),
        ]

    def test_cli_canonical_output_and_bad_input_shas(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            fixture = self._cli_fixture(root)
            output = root / "report.json"
            argv = self._argv(*fixture, output)
            self.assertEqual(subject.main(argv), 0)
            raw_report = output.read_bytes()
            self.assertEqual(
                subject.canonical(json.loads(raw_report)), raw_report)
            self.assertEqual(
                json.loads(raw_report)["included_count"], 1)

            bad_candidate = root / "bad_candidate.json"
            bad_argv = self._argv(
                fixture[0], fixture[1], "0" * 64, fixture[3],
                bad_candidate)
            self.assertEqual(subject.main(bad_argv), 2)
            self.assertFalse(bad_candidate.exists())

            bad_timeline = root / "bad_timeline.json"
            bad_argv = self._argv(
                fixture[0], fixture[1], fixture[2], "0" * 64,
                bad_timeline)
            self.assertEqual(subject.main(bad_argv), 2)
            self.assertFalse(bad_timeline.exists())

    def test_cli_exclusive_output_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            fixture = self._cli_fixture(root)
            output = root / "already.json"
            output.write_bytes(b"preserve")
            self.assertEqual(
                subject.main(self._argv(*fixture, output)), 2)
            self.assertEqual(output.read_bytes(), b"preserve")

    def test_cli_rejects_dangling_output_symlink_when_supported(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            fixture = self._cli_fixture(root)
            output = root / "dangling.json"
            try:
                output.symlink_to(root / "missing-target.json")
            except (OSError, NotImplementedError):
                return
            self.assertTrue(output.is_symlink())
            self.assertEqual(
                subject.main(self._argv(*fixture, output)), 2)
            self.assertTrue(output.is_symlink())


if __name__ == "__main__":
    unittest.main(verbosity=2)

