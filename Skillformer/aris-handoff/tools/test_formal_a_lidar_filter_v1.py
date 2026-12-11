import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal_a_lidar_filter_v1 as subject


T0 = 1_700_000_000_000_000
PARENT = "2021.05.24.16.02.47_veh-35"


def timeline(end_offset=11_000_000, segments=None):
    origin = T0 + 2_000_000
    if segments is None:
        segments = [[T0, origin + end_offset]]
    last = segments[-1][1]
    grid_points = 0 if origin + subject.FUTURE_US > last else (
        last - origin - subject.FUTURE_US) // subject.STRIDE_US + 1
    valid = []
    for k in range(grid_points):
        desired = origin + k * subject.STRIDE_US
        if subject._lidar_reason([tuple(row) for row in segments], desired, last) is None:
            if valid and valid[-1][1] == k - 1:
                valid[-1][1] = k
            else:
                valid.append([k, k])
    count = sum(right - left + 1 for left, right in valid)
    return {"status": "ok", "rule": {"history_us": subject.HISTORY_US,
            "future_us": subject.FUTURE_US, "stride_us": subject.STRIDE_US,
            "max_gap_us": subject.MAX_GAP_US}, "frames": 100,
            "duplicate_frames_removed": 0, "first_frame_us": segments[0][0],
            "last_frame_us": last, "segments": len(segments), "segment_bounds": segments,
            "gaps_over_limit": len(segments) - 1, "max_gap_us": 1_000_000 if len(segments) > 1 else 50_000,
            "origin_us": origin, "grid_points": grid_points, "valid_anchors": count,
            "invalid_anchors": grid_points - count, "valid_k_ranges": valid}


def payload(value=None):
    return {"schema": subject.TIMELINE_SCHEMA, "contract_id": subject.CONTRACT_ID,
            "recordings": [{"recording_id": PARENT, "timeline": value or timeline()}]}


def candidate(k, jitter=0, parent=PARENT):
    anchor = T0 + 2_000_000 + k * subject.STRIDE_US + jitter
    return {"record_id": subject.identity_record_id(parent, anchor),
            "parent_log": parent, "anchor_timestamp_us": anchor}


class LidarFilterTests(unittest.TestCase):
    def test_includes_complete_and_excludes_tail_without_future_pose(self):
        index = subject.timeline_index([payload()])
        rows = subject.filter_rows([candidate(0, 40_000), candidate(1, -40_000), candidate(2, 50_000)], index)
        self.assertEqual([row["eligible_for_K_occupancy"] for row in rows], [True, True, False])
        self.assertEqual(rows[-1]["reason"], "lidar_future_beyond_recording")
        self.assertNotIn("pose", json.dumps(rows))

    def test_future_crossing_a_gap_is_excluded(self):
        origin = T0 + 2_000_000
        value = timeline(segments=[[T0, origin + 6_000_000],
                                   [origin + 9_000_001, origin + 16_000_000]])
        index = subject.timeline_index([payload(value)])
        rows = subject.filter_rows([candidate(0), candidate(1), candidate(2)], index)
        self.assertTrue(rows[0]["eligible_for_K_occupancy"])
        self.assertEqual(rows[1]["reason"], "lidar_future_incomplete")
        self.assertEqual(rows[2]["reason"], "lidar_history_incomplete")

    def test_strict_grid_tolerance_and_identity_binding_fail_closed(self):
        value = timeline()
        with self.assertRaisesRegex(subject.FilterError, "strict lidar-grid tolerance"):
            subject.classify_candidate(candidate(0, subject.TOLERANCE_US), value)
        wrong = candidate(0)
        wrong["record_id"] = "0" * 64
        with self.assertRaisesRegex(subject.FilterError, "does not bind"):
            subject.classify_candidate(wrong, value)

    def test_duplicate_candidate_and_missing_parent_fail_closed(self):
        index = subject.timeline_index([payload()])
        row = candidate(0)
        with self.assertRaisesRegex(subject.FilterError, "duplicated"):
            subject.filter_rows([row, dict(row)], index)
        other = candidate(0, parent="2021.05.24.17.57.11_veh-35")
        with self.assertRaisesRegex(subject.FilterError, "absent"):
            subject.filter_rows([other], index)

    def test_saved_valid_ranges_are_recomputed_not_trusted(self):
        value = timeline()
        value["valid_k_ranges"] = [[0, 0]]
        value["valid_anchors"] = 1
        value["invalid_anchors"] = value["grid_points"] - 1
        with self.assertRaisesRegex(subject.FilterError, "valid_k_ranges differs"):
            subject.validate_timeline(value)

    def test_parent_stream_keeps_original_rows_but_only_eligible_ids(self):
        rows = [dict(candidate(2), agents="tail"), dict(candidate(0), agents="first")]
        filtered = list(subject.filter_parent_stream([(PARENT, rows)], subject.timeline_index([payload()])))
        self.assertEqual(filtered[0][0], PARENT)
        self.assertEqual([row["agents"] for row in filtered[0][1]], ["first"])

    def test_report_marks_formal_comparison_not_performed(self):
        source = {"schema": subject.CANDIDATE_SCHEMA, "contract_id": subject.CONTRACT_ID,
                  "role": "A", "source_manifest_sha256": "1" * 64,
                  "records": [candidate(0), candidate(2)]}
        report = subject.build_report(source, [payload()], candidate_sha256="2" * 64,
                                      timeline_sha256=["3" * 64])
        self.assertEqual((report["included_count"], report["excluded_count"]), (1, 1))
        self.assertEqual(report["formal_lidar_vs_full_rule_comparison"],
                         "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE")
        self.assertFalse(report["matching_rule"]["future_pose_or_target_read"])

    def test_cli_canonical_output_and_bad_sha_nonzero(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            source = {"schema": subject.CANDIDATE_SCHEMA, "contract_id": subject.CONTRACT_ID,
                      "role": "A", "source_manifest_sha256": "1" * 64,
                      "records": [candidate(0), candidate(2)]}
            candidate_path, timeline_path = root / "candidates.json", root / "timeline.json"
            candidate_path.write_bytes(subject.canonical(source))
            timeline_path.write_bytes(subject.canonical(payload()))
            candidate_sha = hashlib.sha256(candidate_path.read_bytes()).hexdigest()
            timeline_sha = hashlib.sha256(timeline_path.read_bytes()).hexdigest()
            output = root / "report.json"
            argv = ["--candidates", str(candidate_path), "--candidates-sha256", candidate_sha,
                    "--timeline", str(timeline_path), "--timeline-sha256", timeline_sha,
                    "--output", str(output)]
            self.assertEqual(subject.main(argv), 0)
            raw_report = output.read_bytes()
            self.assertEqual(subject.canonical(json.loads(raw_report)), raw_report)
            self.assertEqual(json.loads(raw_report)["included_count"], 1)
            bad = root / "bad.json"
            bad_argv = argv[:-1] + [str(bad)]
            bad_argv[bad_argv.index(candidate_sha)] = "0" * 64
            self.assertEqual(subject.main(bad_argv), 2)
            self.assertFalse(bad.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
