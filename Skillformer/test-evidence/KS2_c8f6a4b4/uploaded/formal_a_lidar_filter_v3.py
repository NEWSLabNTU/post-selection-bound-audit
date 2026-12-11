"""Deterministic A-input lidar-window filter for pre-K occupancy.

Version 3 preserves the user-adopted input-only interpretation and hardens
three fail-closed boundaries found by review 140:

* recompute the probe grid origin from saved segment bounds;
* require unique (parent_log, grid_index) identities, including across stream
  chunks; and
* recompute and require the saved probe's parent metadata verification; and
* bind record identities with the newline-terminated canonical bytes used by the
  formal extractor and loader.

Only candidate identity metadata and already-saved
skillformer_nuplan_timeline_probe_v2 summaries are consumed.  Targets, future
poses, DBs, maps, feature-array values, and server paths are never read.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

from formal_data_boundary_v3 import canonical as record_identity_canonical


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
CANDIDATE_SCHEMA = "skillformer_a_input_candidate_index_v1"
TIMELINE_SCHEMA = "skillformer_nuplan_timeline_probe_v2"
REPORT_SCHEMA = "skillformer_a_lidar_filter_report_v3"
HISTORY_US = 2_000_000
FUTURE_US = 3_000_000
STRIDE_US = 5_000_000
TOLERANCE_US = 150_000
MAX_GAP_US = 150_000
MAX_INPUT_BYTES = 128 << 20
SHA256 = re.compile(r"[0-9a-f]{64}")
RECORD_ID = re.compile(r"[0-9a-f]{64}")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
LOG_COLUMNS = ("vehicle_name", "date", "timestamp", "logfile", "location", "map_version")
CITY_MAPS = {
    "boston": ("us-ma-boston",),
    "las_vegas": ("us-nv-las-vegas-strip",),
    "pittsburgh": ("us-pa-pittsburgh-hazelwood",),
    "singapore": ("sg-one-north",),
}
METADATA_KEYS = {
    "logfiles", "locations", "map_names", "vehicle_names",
    "every_shard_has_one_log_row", "logfile_matches_recording",
    "location_matches_city", "map_matches_city",
    "vehicle_matches_recording", "metadata_verified",
}


class FilterError(ValueError):
    """Fail-closed input, identity, or matching error."""


def require(condition, message):
    if not condition:
        raise FilterError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity_record_id(parent_log, anchor_timestamp_us):
    return digest(record_identity_canonical({"parent_log": parent_log, "anchor_timestamp_us": anchor_timestamp_us}))


def _plain_int(value, label):
    require(type(value) is int, label + " must be an integer")
    return value


def _segments(timeline):
    raw = timeline.get("segment_bounds")
    require(isinstance(raw, list) and raw, "timeline segment_bounds missing")
    segments = []
    previous_end = None
    for pair in raw:
        require(isinstance(pair, list) and len(pair) == 2, "timeline segment bound differs")
        start = _plain_int(pair[0], "segment start")
        end = _plain_int(pair[1], "segment end")
        require(0 < start <= end, "timeline segment is empty or nonpositive")
        if previous_end is not None:
            require(start > previous_end and start - previous_end > MAX_GAP_US,
                    "timeline segments overlap or are not separated by a registered gap")
        segments.append((start, end))
        previous_end = end
    require(timeline.get("segments") == len(segments), "timeline segment count differs")
    require(timeline.get("first_frame_us") == segments[0][0]
            and timeline.get("last_frame_us") == segments[-1][1],
            "timeline first/last frame differs from segment bounds")
    return segments


def _range_rows(valid_k):
    require(isinstance(valid_k, list), "valid_k_ranges missing")
    rows = []
    previous = -1
    for pair in valid_k:
        require(isinstance(pair, list) and len(pair) == 2, "valid_k range differs")
        left = _plain_int(pair[0], "valid_k left")
        right = _plain_int(pair[1], "valid_k right")
        require(0 <= left <= right and left > previous, "valid_k ranges overlap or are unordered")
        rows.append((left, right))
        previous = right
    return rows


def _window_segment(segments, desired):
    for number, (start, end) in enumerate(segments):
        if start <= desired <= end:
            return number, start, end
    return None


def _lidar_reason(segments, desired, last_frame):
    if desired + FUTURE_US > last_frame:
        return "lidar_future_beyond_recording"
    located = _window_segment(segments, desired)
    if located is None:
        return "lidar_anchor_in_gap"
    _, start, end = located
    if desired - HISTORY_US < start:
        return "lidar_history_incomplete"
    if desired + FUTURE_US > end:
        return "lidar_future_incomplete"
    return None


def _probe_origin(segments):
    return next((start + HISTORY_US for start, end in segments
                 if end - start >= HISTORY_US), None)


def validate_timeline(timeline):
    """Recompute one saved aggregate timeline from its segment bounds."""
    require(isinstance(timeline, dict) and timeline.get("status") == "ok",
            "timeline status is not ok")
    rule = timeline.get("rule")
    require(isinstance(rule, dict), "timeline rule missing")
    for key, expected in (("history_us", HISTORY_US), ("future_us", FUTURE_US),
                          ("stride_us", STRIDE_US), ("max_gap_us", MAX_GAP_US)):
        require(rule.get(key) == expected, "timeline rule differs: " + key)
    segments = _segments(timeline)
    last = _plain_int(timeline.get("last_frame_us"), "timeline last frame")
    origin = _probe_origin(segments)
    require(timeline.get("origin_us") == origin,
            "timeline origin differs from the recomputed probe grid")
    reported_ranges = _range_rows(timeline.get("valid_k_ranges"))
    grid_points = (0 if origin is None or origin + FUTURE_US > last
                   else (last - origin - FUTURE_US) // STRIDE_US + 1)
    require(timeline.get("grid_points") == grid_points, "timeline grid_points differs")
    expected_valid = []
    for k in range(grid_points):
        desired = origin + k * STRIDE_US
        if _lidar_reason(segments, desired, last) is None:
            if expected_valid and expected_valid[-1][1] == k - 1:
                expected_valid[-1] = (expected_valid[-1][0], k)
            else:
                expected_valid.append((k, k))
    require(reported_ranges == expected_valid,
            "timeline valid_k_ranges differs from segment bounds")
    valid_count = sum(right - left + 1 for left, right in expected_valid)
    require(timeline.get("valid_anchors") == valid_count
            and timeline.get("invalid_anchors") == grid_points - valid_count,
            "timeline valid/invalid anchor counts differ")
    extractor_grid_points = (0 if origin is None
                             else (last - origin) // STRIDE_US + 1)
    return {"origin_us": origin, "last_frame_us": last, "segments": segments,
            "valid_k_ranges": expected_valid, "grid_points": grid_points,
            "extractor_grid_points": extractor_grid_points}


def _vehicle_number(value):
    digits = re.sub(r"\D", "", str(value))
    return int(digits) if digits else None


def _recompute_metadata(recording, city, shards):
    require(city in CITY_MAPS, "timeline recording city differs")
    require(isinstance(shards, list) and shards, "timeline recording shards missing")
    logs = []
    for shard in shards:
        require(isinstance(shard, dict), "timeline shard differs")
        require(type(shard.get("log_rows")) is int and shard["log_rows"] >= 0,
                "timeline shard log row count differs")
        log = shard.get("log")
        require(log is None or (isinstance(log, dict)
                and set(log) == set(LOG_COLUMNS)), "timeline shard log metadata differs")
        require((log is not None) == (shard["log_rows"] == 1),
                "timeline shard log row count and metadata differ")
        if log is not None:
            logs.append(log)
    logfiles = sorted({str(log["logfile"]) for log in logs})
    locations = sorted({str(log["location"]) for log in logs})
    map_names = sorted({str(log["map_version"]).replace(".gpkg", "") for log in logs})
    vehicles = sorted({str(log["vehicle_name"]) for log in logs})
    expected_vehicle = _vehicle_number(recording.rsplit("_", 1)[-1])
    checks = {
        "every_shard_has_one_log_row": bool(shards)
            and all(shard["log_rows"] == 1 for shard in shards),
        "logfile_matches_recording": bool(logfiles)
            and all(value == recording or value.startswith(recording + "_")
                    for value in logfiles),
        "location_matches_city": bool(locations)
            and all(value == city or value in CITY_MAPS[city] for value in locations),
        "map_matches_city": bool(map_names)
            and all(value in CITY_MAPS[city] for value in map_names),
        "vehicle_matches_recording": bool(vehicles)
            and expected_vehicle is not None
            and all(_vehicle_number(value) == expected_vehicle for value in vehicles),
    }
    return {"logfiles": logfiles, "locations": locations,
            "map_names": map_names, "vehicle_names": vehicles,
            **checks, "metadata_verified": all(checks.values())}


def validate_recording_identity(item):
    require(isinstance(item, dict), "timeline recording differs")
    recording = item.get("recording_id")
    require(isinstance(recording, str) and PARENT.fullmatch(recording) is not None,
            "timeline recording identity differs")
    recomputed = _recompute_metadata(recording, item.get("city"), item.get("shards"))
    reported = item.get("metadata_check")
    require(isinstance(reported, dict) and set(reported) == METADATA_KEYS,
            "timeline metadata check fields differ")
    require(reported == recomputed, "timeline metadata check differs from its recomputation")
    require(recomputed["metadata_verified"] is True,
            "timeline parent metadata identity is not verified")
    return recording


def _nearest_grid(anchor, origin, count):
    require(type(anchor) is int and anchor > 0, "candidate anchor timestamp differs")
    require(type(origin) is int and count > 0,
            "candidate parent has no extractor grid")
    delta = anchor - origin
    quotient = delta // STRIDE_US
    candidates = {value for value in (quotient, quotient + 1) if 0 <= value < count}
    require(candidates, "candidate anchor is outside the extractor grid")
    k = min(candidates, key=lambda value: (
        abs(anchor - (origin + value * STRIDE_US)),
        origin + value * STRIDE_US))
    desired = origin + k * STRIDE_US
    require(abs(anchor - desired) < TOLERANCE_US,
            "candidate anchor is not within the strict lidar-grid tolerance")
    return k, desired


def classify_candidate(candidate, timeline):
    """Return a deterministic metadata-only inclusion decision for one A row."""
    require(isinstance(candidate, dict)
            and set(candidate) == {"record_id", "parent_log", "anchor_timestamp_us"},
            "candidate identity fields differ")
    parent = candidate["parent_log"]
    anchor = candidate["anchor_timestamp_us"]
    record_id = candidate["record_id"]
    require(isinstance(parent, str) and PARENT.fullmatch(parent) is not None,
            "candidate parent differs")
    require(isinstance(record_id, str) and RECORD_ID.fullmatch(record_id) is not None,
            "candidate record_id differs")
    require(record_id == identity_record_id(parent, anchor),
            "candidate record_id does not bind its identity")
    normalized = validate_timeline(timeline)
    k, desired = _nearest_grid(
        anchor, normalized["origin_us"], normalized["extractor_grid_points"])
    reason = _lidar_reason(
        normalized["segments"], desired, normalized["last_frame_us"])
    return {"record_id": record_id, "parent_log": parent,
            "anchor_timestamp_us": anchor, "grid_index": k,
            "grid_timestamp_us": desired,
            "anchor_grid_offset_us": anchor - desired,
            "eligible_for_K_occupancy": reason is None,
            "reason": reason}


def timeline_index(payloads):
    """Collect unique, metadata-verified recording timelines."""
    result = {}
    for payload in payloads:
        require(isinstance(payload, dict)
                and payload.get("schema") == TIMELINE_SCHEMA,
                "timeline payload schema differs")
        require(payload.get("contract_id") == CONTRACT_ID,
                "timeline payload contract differs")
        recordings = payload.get("recordings")
        require(isinstance(recordings, list), "timeline recordings missing")
        for item in recordings:
            parent = validate_recording_identity(item)
            require(parent not in result, "timeline recording is duplicated")
            validate_timeline(item.get("timeline"))
            result[parent] = item["timeline"]
    require(result, "timeline payloads contain no recordings")
    return result


def _register_unique(decision, seen_ids, seen_identity, seen_grid):
    identity = (decision["parent_log"], decision["anchor_timestamp_us"])
    grid = (decision["parent_log"], decision["grid_index"])
    require(decision["record_id"] not in seen_ids and identity not in seen_identity,
            "candidate identity is duplicated")
    require(grid not in seen_grid,
            "multiple candidate identities map to the same parent grid point")
    seen_ids.add(decision["record_id"])
    seen_identity.add(identity)
    seen_grid.add(grid)


def filter_rows(rows, timelines):
    """Filter metadata rows; malformed/unmatched rows block instead of becoming exclusions."""
    decisions = []
    seen_ids, seen_identity, seen_grid = set(), set(), set()
    for candidate in rows:
        require(isinstance(candidate, dict), "candidate row differs")
        parent = candidate.get("parent_log")
        require(parent in timelines,
                "candidate parent is absent from the saved timelines")
        decision = classify_candidate(candidate, timelines[parent])
        _register_unique(decision, seen_ids, seen_identity, seen_grid)
        decisions.append(decision)
    decisions.sort(key=lambda row: (
        row["parent_log"], row["anchor_timestamp_us"], row["record_id"]))
    return decisions


def filter_parent_stream(parents, timelines):
    """Yield K-compatible parent chunks with global identity/grid uniqueness."""
    seen_ids, seen_identity, seen_grid = set(), set(), set()
    for parent, raw_rows in parents:
        require(parent in timelines,
                "A parent is absent from the saved timelines")
        rows = list(raw_rows)
        decisions = []
        for row in rows:
            candidate = {"record_id": row["record_id"],
                         "parent_log": row["parent_log"],
                         "anchor_timestamp_us": row["anchor_timestamp_us"]}
            require(candidate["parent_log"] == parent,
                    "A stream row parent differs from its parent chunk")
            decision = classify_candidate(candidate, timelines[parent])
            _register_unique(decision, seen_ids, seen_identity, seen_grid)
            decisions.append(decision)
        keep = {row["record_id"] for row in decisions
                if row["eligible_for_K_occupancy"]}
        yield parent, [row for row in rows if row["record_id"] in keep]


def build_report(candidate_payload, timeline_payloads, *,
                 candidate_sha256, timeline_sha256):
    require(isinstance(candidate_payload, dict)
            and set(candidate_payload) == {
                "schema", "contract_id", "role",
                "source_manifest_sha256", "records"},
            "candidate index fields differ")
    require(candidate_payload["schema"] == CANDIDATE_SCHEMA
            and candidate_payload["contract_id"] == CONTRACT_ID
            and candidate_payload["role"] == "A",
            "candidate index schema/contract/role differs")
    require(isinstance(candidate_payload["source_manifest_sha256"], str)
            and SHA256.fullmatch(
                candidate_payload["source_manifest_sha256"]) is not None,
            "candidate source manifest SHA-256 differs")
    require(isinstance(candidate_payload["records"], list)
            and candidate_payload["records"], "candidate index is empty")
    timelines = timeline_index(timeline_payloads)
    decisions = filter_rows(candidate_payload["records"], timelines)
    included = [row for row in decisions
                if row["eligible_for_K_occupancy"]]
    excluded = [row for row in decisions
                if not row["eligible_for_K_occupancy"]]
    reasons = {}
    for row in excluded:
        reasons[row["reason"]] = reasons.get(row["reason"], 0) + 1
    return {
        "schema": REPORT_SCHEMA, "contract_id": CONTRACT_ID, "role": "A",
        "candidate_index_sha256": candidate_sha256,
        "source_manifest_sha256":
            candidate_payload["source_manifest_sha256"],
        "timeline_payload_sha256": list(timeline_sha256),
        "matching_rule": {
            "grid_origin":
                "recomputed first segment lasting >=2s, start+2s",
            "grid_stride_us": STRIDE_US,
            "actual_anchor_match":
                "nearest ideal grid; earlier on ties; absolute offset < 150000 us",
            "eligibility":
                "saved lidar ideal window [-2s,+3s] lies in one <=150000us-gap segment",
            "parent_metadata_verified": True,
            "unique_parent_grid_identity": True,
            "future_pose_or_target_read": False,
            "later_full_A_validity_required": True,
        },
        "candidate_count": len(decisions),
        "included_count": len(included),
        "excluded_count": len(excluded),
        "exclusion_reasons": reasons,
        "included": included,
        "excluded": excluded,
        "formal_lidar_vs_full_rule_comparison":
            "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE",
    }


def read_verified(path, expected):
    require(isinstance(expected, str)
            and SHA256.fullmatch(expected) is not None,
            "expected SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink() and path.is_file(),
            "input must be an absolute regular file")
    require(path.stat().st_size <= MAX_INPUT_BYTES,
            "input exceeds the local size bound")
    data = path.read_bytes()
    require(digest(data) == expected, "input SHA-256 mismatch")
    return data


def _write_exclusive(path, data):
    require(path.is_absolute() and path.parent.is_dir()
            and not path.parent.is_symlink(),
            "output must be a new absolute file under a regular directory")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_BINARY"):
        flags |= os.O_BINARY
    try:
        descriptor = os.open(str(path), flags, 0o600)
    except FileExistsError as exc:
        raise FilterError("output already exists or is a symbolic link") from exc
    with os.fdopen(descriptor, "wb") as stream:
        offset = 0
        while offset < len(data):
            written = stream.write(data[offset:])
            require(written is not None and written > 0,
                    "output write made no progress")
            offset += written
        stream.flush()
        os.fsync(stream.fileno())


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--candidates", type=Path, required=True)
    result.add_argument("--candidates-sha256", required=True)
    result.add_argument("--timeline", type=Path, action="append", required=True)
    result.add_argument(
        "--timeline-sha256", action="append", required=True)
    result.add_argument("--output", type=Path, required=True)
    return result


def run(args):
    require(len(args.timeline) == len(args.timeline_sha256),
            "timeline path/SHA count differs")
    candidate_data = read_verified(
        args.candidates, args.candidates_sha256)
    require(canonical(json.loads(candidate_data)) == candidate_data,
            "candidate index is not canonical JSON")
    timeline_data = [
        read_verified(path, sha)
        for path, sha in zip(args.timeline, args.timeline_sha256)
    ]
    timeline_payloads = [json.loads(data) for data in timeline_data]
    report = build_report(
        json.loads(candidate_data), timeline_payloads,
        candidate_sha256=args.candidates_sha256,
        timeline_sha256=args.timeline_sha256)
    report_data = canonical(report)
    _write_exclusive(args.output, report_data)
    return {"status": "PASS", "report_sha256": digest(report_data),
            "candidate_count": report["candidate_count"],
            "included_count": report["included_count"],
            "excluded_count": report["excluded_count"]}


def main(argv=None):
    try:
        result = run(parser().parse_args(argv))
    except (FilterError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

