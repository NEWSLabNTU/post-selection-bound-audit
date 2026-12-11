"""Synthetic metadata-only tests for the prepared K/A-filter adapter."""
from __future__ import annotations

import copy
import hashlib
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import formal_a_lidar_filter_v4 as lidar_filter
import formal_k_a_filter_integration_v1 as subject
from test_formal_a_lidar_filter_v3 import (
    PARENT,
    T0,
    payload,
    reference_identity_record_id,
    timeline,
)

RULE = (TOOLS.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_20261101_K_A4_LOCAL_PREP" /
        "A_LIDAR_FILTER_MATCHING_RULE_V3.md")


class GuardedRow(dict):
    def __getitem__(self, key):
        if key in {"agents", "matrix", "future", "future_pose", "target",
                   "targets", "Y", "xy"}:
            raise AssertionError("integration touched forbidden value: " + key)
        return super().__getitem__(key)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class KFilterIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.timeline_sha = "2" * 64
        self.manifest_sha = "1" * 64
        self.rule_sha = sha(RULE)
        self.spec = {
            "schema": subject.BINDING_SCHEMA,
            "contract_id": subject.CONTRACT_ID,
            "source_manifest_sha256": self.manifest_sha,
            "a_parent_logs": [PARENT],
            "filter_tool_sha256": sha(lidar_filter.__file__),
            "matching_rule_sha256": self.rule_sha,
            "timeline_payload_sha256": [self.timeline_sha],
            "formal_comparison_status": subject.FILTER_REPORT_COMPARISON,
        }
        self.entries = [{
            "payload": payload(timeline()),
            "sha256": self.timeline_sha,
        }]

    def prepare(self, spec=None, parents=None, entries=None):
        return subject.prepare_binding(
            self.spec if spec is None else spec,
            a_manifest_sha256=self.manifest_sha,
            frozen_a_parents=[PARENT] if parents is None else parents,
            timeline_entries=self.entries if entries is None else entries,
            matching_rule_sha256_actual=self.rule_sha,
        )

    def test_binding_pins_manifest_frozen_parents_tool_rule_and_timelines(self):
        timelines, provenance = self.prepare()
        self.assertEqual(set(timelines), {PARENT})
        self.assertEqual(provenance["a_parent_logs"], [PARENT])
        self.assertFalse(provenance["future_pose_or_target_read"])
        self.assertFalse(provenance["actual_K_computed"])
        self.assertFalse(provenance["actual_K_frozen"])

    def test_binding_rejects_manifest_tool_rule_and_timeline_sha_mismatches(self):
        for key in ("source_manifest_sha256", "filter_tool_sha256",
                    "matching_rule_sha256"):
            with self.subTest(key=key):
                changed = copy.deepcopy(self.spec)
                changed[key] = "0" * 64
                with self.assertRaises(subject.IntegrationError):
                    self.prepare(spec=changed)
        changed = copy.deepcopy(self.entries)
        changed[0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(subject.IntegrationError,
                                   "timeline hashes differ"):
            self.prepare(entries=changed)

    def test_binding_rejects_extra_or_missing_timeline_parent(self):
        other = "2021.05.24.17.57.11_veh-35"
        changed_payload = copy.deepcopy(self.entries[0]["payload"])
        changed_payload["recordings"][0]["recording_id"] = other
        changed_payload["recordings"][0]["shards"][0]["log"][
            "logfile"] = other
        changed_payload["recordings"][0]["metadata_check"][
            "logfiles"] = [other]
        with self.assertRaises(subject.IntegrationError):
            self.prepare(entries=[{
                "payload": changed_payload,
                "sha256": self.timeline_sha,
            }])

    def test_stream_keeps_original_rows_without_numeric_or_future_access(self):
        timelines, _ = self.prepare()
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
        result = list(subject.filtered_a_parent_stream(
            [(PARENT, [row])], timelines, [PARENT]))
        self.assertIs(result[0][1][0], row)

    def test_stream_rejects_non_a_duplicate_and_omitted_parent(self):
        timelines, _ = self.prepare()
        with self.assertRaisesRegex(subject.IntegrationError, "non-A"):
            list(subject.filtered_a_parent_stream(
                [("2021.05.24.17.57.11_veh-35", [])],
                timelines, [PARENT]))
        with self.assertRaisesRegex(subject.IntegrationError, "duplicated"):
            list(subject.filtered_a_parent_stream(
                [(PARENT, []), (PARENT, [])], timelines, [PARENT]))
        with self.assertRaisesRegex(subject.IntegrationError, "omits"):
            list(subject.filtered_a_parent_stream([], timelines, [PARENT]))

    def test_unfinished_formal_comparison_cannot_be_mislabeled(self):
        changed = copy.deepcopy(self.spec)
        changed["formal_comparison_status"] = "PASS"
        with self.assertRaisesRegex(subject.IntegrationError,
                                   "comparison status"):
            self.prepare(spec=changed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
