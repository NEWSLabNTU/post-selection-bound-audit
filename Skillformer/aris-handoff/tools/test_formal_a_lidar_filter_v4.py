"""R1--R3 regressions for the isolated A lidar-filter entry.

All fixtures are synthetic metadata.  No DB, map, manifest, numeric feature
array, future pose, or target is opened.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import formal_a_lidar_filter_v4 as subject
from formal_data_extract_v3 import anchors as extractor_anchors
from formal_time_grid_v3 import sample_grid
from test_formal_a_lidar_filter_v3 import (
    CITY,
    IDENTITY_BYTES,
    IDENTITY_SHA256,
    PARENT,
    T0,
    candidate,
    payload,
    reference_identity_record_id,
    synthetic_frames,
    timeline,
)


class GuardedRow(dict):
    """Fail if a filtering path asks for future/target or numeric values."""

    FORBIDDEN = {
        "agents", "matrix", "agent_valid_mask", "map_valid_mask",
        "future", "future_pose", "targets", "target", "Y", "xy",
    }

    def __getitem__(self, key):
        if key in self.FORBIDDEN:
            raise AssertionError("filter touched forbidden value: " + key)
        return super().__getitem__(key)


def candidate_rows_from_real_grid(frames):
    """Run the real anchors/sample_grid functions and retain input-valid rows."""
    rows = []
    for _, anchor in extractor_anchors(frames):
        if anchor is None:
            continue
        history = sample_grid(
            frames,
            range(anchor["timestamp_us"] - 2_000_000,
                  anchor["timestamp_us"], 100_000),
        )
        if history is None or len(history) != 20:
            continue
        rows.append({
            "record_id": reference_identity_record_id(
                PARENT, anchor["timestamp_us"]),
            "parent_log": PARENT,
            "anchor_timestamp_us": anchor["timestamp_us"],
        })
    return rows


class LidarFilterV4Tests(unittest.TestCase):
    def test_r3_identity_bytes_include_exactly_one_terminal_newline(self):
        self.assertTrue(IDENTITY_BYTES.endswith(b"\n"))
        self.assertFalse(IDENTITY_BYTES.endswith(b"\n\n"))
        self.assertEqual(hashlib.sha256(IDENTITY_BYTES).hexdigest(),
                         IDENTITY_SHA256)
        self.assertEqual(
            subject.identity_record_id(PARENT, T0 + 2_000_000),
            IDENTITY_SHA256,
        )

    def test_r2_regular_real_grid_flows_through_filter(self):
        frames = synthetic_frames([(T0, T0 + 12_000_000)])
        rows = candidate_rows_from_real_grid(frames)
        decisions = subject.filter_rows(
            rows, subject.timeline_index([payload(timeline())]))
        self.assertGreaterEqual(len(decisions), 2)
        self.assertTrue(decisions[0]["eligible_for_K_occupancy"])
        self.assertTrue(decisions[1]["eligible_for_K_occupancy"])

    def test_r2_shifted_real_grid_fails_closed_at_filter_tolerance(self):
        frames = synthetic_frames([(T0, T0 + 12_000_000)])
        for frame in frames:
            if frame["timestamp_us"] < T0 + 500_000:
                frame["pose_timestamp_us"] += 200_000
        rows = candidate_rows_from_real_grid(frames)
        self.assertEqual(rows[0]["anchor_timestamp_us"], T0 + 2_500_000)
        with self.assertRaisesRegex(
                subject.FilterError, "strict lidar-grid tolerance"):
            subject.filter_rows(
                [rows[0]], subject.timeline_index([payload(timeline())]))

    def test_r2_short_first_segment_real_grid_flows_through_filter(self):
        second = T0 + 1_300_000
        frames = synthetic_frames([
            (T0, T0 + 1_000_000),
            (second, T0 + 12_000_000),
        ])
        rows = candidate_rows_from_real_grid(frames)
        self.assertEqual(rows[0]["anchor_timestamp_us"], second + 1_950_000)
        value = timeline(segments=[
            [T0, T0 + 1_000_000],
            [second, T0 + 12_000_000],
        ])
        decision = subject.filter_rows(
            [rows[0]], subject.timeline_index([payload(value)]))[0]
        self.assertTrue(decision["eligible_for_K_occupancy"])
        self.assertEqual(decision["anchor_grid_offset_us"], -50_000)

    def test_r2_real_grid_anchor_whose_ideal_point_is_in_gap_is_excluded(self):
        frames = synthetic_frames([
            (T0, T0 + 6_900_000),
            (T0 + 7_100_000, T0 + 12_000_000),
        ])
        rows = candidate_rows_from_real_grid(frames)
        gap_row = next(row for row in rows
                       if row["anchor_timestamp_us"] == T0 + 6_900_000)
        value = timeline(segments=[
            [T0, T0 + 6_900_000],
            [T0 + 7_100_000, T0 + 12_000_000],
        ])
        decision = subject.filter_rows(
            [gap_row], subject.timeline_index([payload(value)]))[0]
        self.assertFalse(decision["eligible_for_K_occupancy"])
        self.assertEqual(decision["reason"], "lidar_anchor_in_gap")

    def test_filter_parent_stream_does_not_touch_numeric_or_future_fields(self):
        anchor = T0 + 2_000_000
        row = GuardedRow({
            "record_id": reference_identity_record_id(PARENT, anchor),
            "parent_log": PARENT,
            "anchor_timestamp_us": anchor,
            "agents": object(),
            "matrix": object(),
            "future_pose": object(),
            "targets": object(),
        })
        filtered = list(subject.filter_parent_stream(
            [(PARENT, [row])],
            subject.timeline_index([payload(timeline())]),
        ))
        self.assertIs(filtered[0][1][0], row)

    def test_r1_full_cli_starts_under_isolated_mode(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            candidate_payload = {
                "schema": subject.CANDIDATE_SCHEMA,
                "contract_id": subject.CONTRACT_ID,
                "role": "A",
                "source_manifest_sha256": "1" * 64,
                "records": [candidate(0), candidate(2)],
            }
            candidate_path = root / "candidates.json"
            timeline_path = root / "timeline.json"
            output = root / "report.json"
            candidate_path.write_bytes(subject.canonical(candidate_payload))
            timeline_path.write_bytes(subject.canonical(payload()))
            command = [
                sys.executable, "-I", "-B", str(subject.__file__),
                "--candidates", str(candidate_path),
                "--candidates-sha256",
                hashlib.sha256(candidate_path.read_bytes()).hexdigest(),
                "--timeline", str(timeline_path),
                "--timeline-sha256",
                hashlib.sha256(timeline_path.read_bytes()).hexdigest(),
                "--output", str(output),
            ]
            completed = subprocess.run(
                command, shell=False, capture_output=True, timeout=30)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(completed.stderr, b"")
            report = json.loads(output.read_bytes())
            self.assertEqual(report["schema"], subject.REPORT_SCHEMA_V4)
            self.assertEqual(report["included_count"], 1)
            self.assertEqual(report["excluded_count"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
