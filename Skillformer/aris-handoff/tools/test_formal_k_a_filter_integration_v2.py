"""Synthetic tests for frozen-A selection from full mixed-role timelines."""
from __future__ import annotations

import copy
import hashlib
import sys
import unittest
from pathlib import Path


TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import formal_a_lidar_filter_v4 as lidar_filter
import formal_k_a_filter_integration_v2 as subject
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
B_PARENT = "2021.06.01.00.00.00_veh-99"
D0_PARENT = "2021.07.01.00.00.00_veh-98"


class PoisonNonA(dict):
    """Only recording_id may be inspected; every body read is a test failure."""

    def get(self, key, default=None):
        if key == "recording_id":
            return dict.get(self, key, default)
        raise AssertionError("adapter validated a non-A record field: " + key)

    def __getitem__(self, key):
        if key == "recording_id":
            return dict.__getitem__(self, key)
        raise AssertionError("adapter retained/read a non-A record field: " + str(key))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class KFilterIntegrationV2Tests(unittest.TestCase):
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
        mixed = payload(timeline())
        mixed["recordings"] = [
            PoisonNonA(recording_id=B_PARENT, forbidden_future="poison"),
            mixed["recordings"][0],
            PoisonNonA(recording_id=D0_PARENT, malformed=True),
            "unidentifiable-non-a-record",
        ]
        self.entries = [{"payload": mixed, "sha256": self.timeline_sha}]

    def prepare(self, spec=None, parents=None, entries=None):
        return subject.prepare_binding(
            self.spec if spec is None else spec,
            a_manifest_sha256=self.manifest_sha,
            frozen_a_parents=[PARENT] if parents is None else parents,
            timeline_entries=self.entries if entries is None else entries,
            matching_rule_sha256_actual=self.rule_sha,
        )

    def test_full_mixed_role_files_select_only_frozen_a_before_validation(self):
        timelines, provenance = self.prepare()
        self.assertEqual(set(timelines), {PARENT})
        self.assertEqual(provenance["selected_frozen_a_record_count"], 1)
        self.assertEqual(provenance["non_a_records_skipped_without_validation"], 3)
        self.assertEqual(provenance["non_a_records_retained"], 0)
        self.assertNotIn(B_PARENT, timelines)
        self.assertNotIn(D0_PARENT, timelines)

    def test_duplicate_frozen_a_across_fixed_files_is_refused(self):
        second_sha = "3" * 64
        changed_spec = copy.deepcopy(self.spec)
        changed_spec["timeline_payload_sha256"] = [self.timeline_sha, second_sha]
        second = payload(timeline())
        entries = self.entries + [{"payload": second, "sha256": second_sha}]
        with self.assertRaisesRegex(subject.IntegrationError, "duplicated"):
            self.prepare(spec=changed_spec, entries=entries)

    def test_missing_frozen_a_is_refused_after_skipping_other_roles(self):
        only_other = {
            "schema": lidar_filter.TIMELINE_SCHEMA,
            "contract_id": subject.CONTRACT_ID,
            "recordings": [PoisonNonA(recording_id=B_PARENT)],
        }
        with self.assertRaisesRegex(subject.IntegrationError, "missing"):
            self.prepare(entries=[{"payload": only_other,
                                   "sha256": self.timeline_sha}])

    def test_malformed_selected_a_is_validated_and_refused(self):
        broken = copy.deepcopy(payload(timeline()))
        broken["recordings"][0].pop("timeline")
        with self.assertRaisesRegex(subject.IntegrationError,
                                   "selected-A timeline validation"):
            self.prepare(entries=[{"payload": broken,
                                   "sha256": self.timeline_sha}])

    def test_stream_keeps_only_original_a_values_without_future_access(self):
        timelines, _ = self.prepare()
        anchor = T0 + 2_000_000
        row = {
            "record_id": reference_identity_record_id(PARENT, anchor),
            "parent_log": PARENT,
            "anchor_timestamp_us": anchor,
            "agents": object(),
            "matrix": object(),
            "future_pose": object(),
            "targets": object(),
        }
        result = list(subject.filtered_a_parent_stream(
            [(PARENT, [row])], timelines, [PARENT]))
        self.assertIs(result[0][1][0], row)

    def test_sha_binding_still_applies_to_complete_source_files(self):
        changed = copy.deepcopy(self.entries)
        changed[0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(subject.IntegrationError, "hashes differ"):
            self.prepare(entries=changed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
