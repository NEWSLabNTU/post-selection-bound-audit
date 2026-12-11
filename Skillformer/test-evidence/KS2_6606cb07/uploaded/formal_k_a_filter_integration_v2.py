"""Metadata-only K adapter that selects frozen A from full timeline files.

The fixed-SHA timeline payloads may contain D0, V0, A, B, excluded, or other
records.  Only records whose ``recording_id`` is in the frozen A manifest are
passed to the reviewed timeline validator.  Every other record is skipped
without schema validation and is not retained in the returned index or
provenance.  Missing or duplicate frozen-A records fail closed.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import formal_a_lidar_filter_v4 as lidar_filter


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
BINDING_SCHEMA = "skillformer_k_a_lidar_filter_binding_v2"
FILTER_REPORT_COMPARISON = "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE"
SHA256 = re.compile(r"[0-9a-f]{64}")


class IntegrationError(ValueError):
    """Fail-closed K/filter binding error."""


def require(condition, message):
    if not condition:
        raise IntegrationError(message)


def _sha(value, label):
    require(isinstance(value, str) and SHA256.fullmatch(value) is not None,
            label + " SHA-256 differs")
    return value


def _file_sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _select_frozen_a_payload(timeline_entries, expected_parents):
    """Select by recording_id before validating any recording body."""
    expected = set(expected_parents)
    selected = []
    skipped = 0
    source_counts = []
    seen = set()
    for entry in timeline_entries:
        payload = entry["payload"]
        require(isinstance(payload, dict)
                and payload.get("schema") == lidar_filter.TIMELINE_SCHEMA
                and payload.get("contract_id") == CONTRACT_ID
                and isinstance(payload.get("recordings"), list),
                "full timeline payload envelope differs")
        source_selected = 0
        for raw_record in payload["recordings"]:
            # An unidentifiable row cannot satisfy a frozen-A requirement and
            # is therefore ignored like any other non-A row.  The final exact
            # A-set check still detects an omitted frozen record.
            if not isinstance(raw_record, dict):
                skipped += 1
                continue
            parent = raw_record.get("recording_id")
            if parent not in expected:
                skipped += 1
                continue
            require(parent not in seen,
                    "a frozen A timeline record is duplicated across full files")
            seen.add(parent)
            selected.append(raw_record)
            source_selected += 1
        source_counts.append(source_selected)
    missing = sorted(expected - seen)
    require(not missing, "a frozen A timeline record is missing from the full files")
    require(len(selected) == len(expected),
            "selected frozen A timeline count differs")
    return ({"schema": lidar_filter.TIMELINE_SCHEMA,
             "contract_id": CONTRACT_ID,
             "recordings": selected}, skipped, source_counts)


def prepare_binding(spec, *, a_manifest_sha256, frozen_a_parents,
                    timeline_entries, matching_rule_sha256_actual):
    """Bind fixed full files, select frozen A, then validate only selected A."""
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "source_manifest_sha256",
        "a_parent_logs", "filter_tool_sha256", "matching_rule_sha256",
        "timeline_payload_sha256", "formal_comparison_status",
    }, "K A-filter binding fields differ")
    require(spec["schema"] == BINDING_SCHEMA
            and spec["contract_id"] == CONTRACT_ID,
            "K A-filter binding schema/contract differs")
    expected_parents = sorted(set(frozen_a_parents))
    require(expected_parents and len(expected_parents) == len(frozen_a_parents),
            "frozen A parent list is empty or duplicated")
    require(spec["a_parent_logs"] == expected_parents,
            "K A-filter parents differ from the frozen A role")
    require(_sha(spec["source_manifest_sha256"], "source manifest")
            == _sha(a_manifest_sha256, "observed A manifest"),
            "K A-filter source manifest is not the authorized A manifest")
    require(_sha(spec["filter_tool_sha256"], "filter tool")
            == _file_sha256(lidar_filter.__file__),
            "K A-filter tool bytes differ")
    require(_sha(spec["matching_rule_sha256"], "matching rule")
            == _sha(matching_rule_sha256_actual, "observed matching rule"),
            "K A-filter matching-rule bytes differ")
    require(spec["formal_comparison_status"] == FILTER_REPORT_COMPARISON,
            "formal lidar-vs-full comparison status differs")
    require(isinstance(timeline_entries, list) and timeline_entries,
            "K A-filter timeline entries missing")
    require(all(isinstance(entry, dict)
                and set(entry) == {"payload", "sha256"}
                for entry in timeline_entries),
            "K A-filter timeline entry fields differ")
    actual_timeline_shas = [
        _sha(entry["sha256"], "observed timeline")
        for entry in timeline_entries
    ]
    require(spec["timeline_payload_sha256"] == actual_timeline_shas,
            "K A-filter timeline hashes differ")

    selected_payload, skipped, source_counts = _select_frozen_a_payload(
        timeline_entries, expected_parents)
    try:
        timelines = lidar_filter.timeline_index([selected_payload])
    except lidar_filter.FilterError as exc:
        raise IntegrationError(
            "K A-filter selected-A timeline validation failed: " + str(exc)) from exc
    require(sorted(timelines) == expected_parents,
            "validated timelines are not exactly the frozen A parents")
    provenance = {
        "schema": BINDING_SCHEMA,
        "contract_id": CONTRACT_ID,
        "source_manifest_sha256": a_manifest_sha256,
        "a_parent_logs": expected_parents,
        "filter_tool_sha256": spec["filter_tool_sha256"],
        "matching_rule_sha256": spec["matching_rule_sha256"],
        "timeline_payload_sha256": actual_timeline_shas,
        "timeline_source_file_count": len(timeline_entries),
        "selected_frozen_a_record_count": len(timelines),
        "selected_frozen_a_per_source": source_counts,
        "non_a_records_skipped_without_validation": skipped,
        "non_a_records_retained": 0,
        "formal_comparison_status": FILTER_REPORT_COMPARISON,
        "future_pose_or_target_read": False,
        "actual_K_computed": False,
        "actual_K_frozen": False,
    }
    return timelines, provenance


def filtered_a_parent_stream(parents, timelines, frozen_a_parents):
    """Filter an A stream while enforcing one complete frozen-role traversal."""
    expected = set(frozen_a_parents)
    require(expected and len(expected) == len(frozen_a_parents),
            "frozen A parent list is empty or duplicated")

    def checked_stream():
        seen = set()
        for parent, rows in parents:
            require(parent in expected, "K A stream contains a non-A parent")
            require(parent not in seen, "K A stream parent is duplicated")
            seen.add(parent)
            yield parent, rows
        require(seen == expected, "K A stream omits a frozen A parent")

    yield from lidar_filter.filter_parent_stream(checked_stream(), timelines)
