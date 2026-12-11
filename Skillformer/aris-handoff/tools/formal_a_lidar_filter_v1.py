"""Deterministic A-input lidar-window filter for pre-K occupancy.

This module implements the user-adopted, input-only interpretation recorded on
2026-11-01.  It consumes only candidate identity metadata and already-saved
``skillformer_nuplan_timeline_probe_v2`` summaries.  It never reads targets,
future poses, DBs, maps, numeric feature arrays, or server paths.

The filter is not a substitute for the later full A validity check.  It binds a
candidate's actual lidar anchor to the nearest registered five-second ideal grid
point (strictly within 0.15 s) and keeps it only when the saved lidar timeline
says the whole [-2 s, +3 s] ideal window lies in one continuous segment.  The
later Y_A step rechecks lidar and pose times and actual-window non-overlap.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
CANDIDATE_SCHEMA = "skillformer_a_input_candidate_index_v1"
TIMELINE_SCHEMA = "skillformer_nuplan_timeline_probe_v2"
REPORT_SCHEMA = "skillformer_a_lidar_filter_report_v1"
HISTORY_US = 2_000_000
FUTURE_US = 3_000_000
STRIDE_US = 5_000_000
TOLERANCE_US = 150_000
MAX_GAP_US = 150_000
MAX_INPUT_BYTES = 128 << 20
SHA256 = re.compile(r"[0-9a-f]{64}")
RECORD_ID = re.compile(r"[0-9a-f]{64}")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")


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
    return digest(canonical({"parent_log": parent_log, "anchor_timestamp_us": anchor_timestamp_us}))


def _plain_int(value, label):
    require(type(value) is int, label + " must be an integer")
    return value


def _segments(timeline):
    raw = timeline.get("segment_bounds")
    require(isinstance(raw, list) and raw, "timeline segment_bounds missing")
    segments = []
    previous_end = None
    for number, pair in enumerate(raw):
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


def validate_timeline(timeline):
    """Validate one saved aggregate timeline and return its normalized rule."""
    require(isinstance(timeline, dict) and timeline.get("status") == "ok", "timeline status is not ok")
    rule = timeline.get("rule")
    require(isinstance(rule, dict), "timeline rule missing")
    for key, expected in (("history_us", HISTORY_US), ("future_us", FUTURE_US),
                          ("stride_us", STRIDE_US), ("max_gap_us", MAX_GAP_US)):
        require(rule.get(key) == expected, "timeline rule differs: " + key)
    segments = _segments(timeline)
    origin = _plain_int(timeline.get("origin_us"), "timeline origin")
    last = _plain_int(timeline.get("last_frame_us"), "timeline last frame")
    require(0 < origin <= last, "timeline origin outside the recording")
    reported_ranges = _range_rows(timeline.get("valid_k_ranges"))
    grid_points = 0 if origin + FUTURE_US > last else (last - origin - FUTURE_US) // STRIDE_US + 1
    require(timeline.get("grid_points") == grid_points, "timeline grid_points differs")
    expected_valid = []
    for k in range(grid_points):
        desired = origin + k * STRIDE_US
        if _lidar_reason(segments, desired, last) is None:
            if expected_valid and expected_valid[-1][1] == k - 1:
                expected_valid[-1] = (expected_valid[-1][0], k)
            else:
                expected_valid.append((k, k))
    require(reported_ranges == expected_valid, "timeline valid_k_ranges differs from segment bounds")
    valid_count = sum(right - left + 1 for left, right in expected_valid)
    require(timeline.get("valid_anchors") == valid_count
            and timeline.get("invalid_anchors") == grid_points - valid_count,
            "timeline valid/invalid anchor counts differ")
    extractor_grid_points = (last - origin) // STRIDE_US + 1
    return {"origin_us": origin, "last_frame_us": last, "segments": segments,
            "valid_k_ranges": expected_valid, "grid_points": grid_points,
            "extractor_grid_points": extractor_grid_points}


def _nearest_grid(anchor, origin, count):
    require(type(anchor) is int and anchor > 0, "candidate anchor timestamp differs")
    delta = anchor - origin
    quotient = delta // STRIDE_US
    candidates = {value for value in (quotient, quotient + 1) if 0 <= value < count}
    require(candidates, "candidate anchor is outside the extractor grid")
    k = min(candidates, key=lambda value: (abs(anchor - (origin + value * STRIDE_US)),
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
    require(isinstance(parent, str) and PARENT.fullmatch(parent) is not None, "candidate parent differs")
    require(isinstance(record_id, str) and RECORD_ID.fullmatch(record_id) is not None,
            "candidate record_id differs")
    require(record_id == identity_record_id(parent, anchor), "candidate record_id does not bind its identity")
    normalized = validate_timeline(timeline)
    k, desired = _nearest_grid(anchor, normalized["origin_us"], normalized["extractor_grid_points"])
    reason = _lidar_reason(normalized["segments"], desired, normalized["last_frame_us"])
    return {"record_id": record_id, "parent_log": parent, "anchor_timestamp_us": anchor,
            "grid_index": k, "grid_timestamp_us": desired,
            "anchor_grid_offset_us": anchor - desired,
            "eligible_for_K_occupancy": reason is None,
            "reason": reason}


def timeline_index(payloads):
    """Collect unique recording timelines from fixed saved probe payloads."""
    result = {}
    for payload in payloads:
        require(isinstance(payload, dict) and payload.get("schema") == TIMELINE_SCHEMA,
                "timeline payload schema differs")
        require(payload.get("contract_id") == CONTRACT_ID, "timeline payload contract differs")
        recordings = payload.get("recordings")
        require(isinstance(recordings, list), "timeline recordings missing")
        for item in recordings:
            require(isinstance(item, dict) and isinstance(item.get("recording_id"), str),
                    "timeline recording identity differs")
            parent = item["recording_id"]
            require(PARENT.fullmatch(parent) is not None and parent not in result,
                    "timeline recording is invalid or duplicated")
            validate_timeline(item.get("timeline"))
            result[parent] = item["timeline"]
    require(result, "timeline payloads contain no recordings")
    return result


def filter_rows(rows, timelines):
    """Filter metadata rows; malformed/unmatched rows block instead of becoming exclusions."""
    decisions = []
    seen_ids = set()
    seen_identity = set()
    for candidate in rows:
        require(isinstance(candidate, dict), "candidate row differs")
        parent = candidate.get("parent_log")
        require(parent in timelines, "candidate parent is absent from the saved timelines")
        decision = classify_candidate(candidate, timelines[parent])
        identity = (decision["parent_log"], decision["anchor_timestamp_us"])
        require(decision["record_id"] not in seen_ids and identity not in seen_identity,
                "candidate identity is duplicated")
        seen_ids.add(decision["record_id"])
        seen_identity.add(identity)
        decisions.append(decision)
    decisions.sort(key=lambda row: (row["parent_log"], row["anchor_timestamp_us"], row["record_id"]))
    return decisions


def filter_parent_stream(parents, timelines):
    """Yield K-compatible parent chunks with only lidar-eligible A rows."""
    for parent, rows in parents:
        require(parent in timelines, "A parent is absent from the saved timelines")
        metadata = [{"record_id": row["record_id"], "parent_log": row["parent_log"],
                     "anchor_timestamp_us": row["anchor_timestamp_us"]} for row in rows]
        decisions = filter_rows(metadata, {parent: timelines[parent]})
        keep = {row["record_id"] for row in decisions if row["eligible_for_K_occupancy"]}
        yield parent, [row for row in rows if row["record_id"] in keep]


def build_report(candidate_payload, timeline_payloads, *, candidate_sha256, timeline_sha256):
    require(isinstance(candidate_payload, dict)
            and set(candidate_payload) == {"schema", "contract_id", "role", "source_manifest_sha256", "records"},
            "candidate index fields differ")
    require(candidate_payload["schema"] == CANDIDATE_SCHEMA
            and candidate_payload["contract_id"] == CONTRACT_ID
            and candidate_payload["role"] == "A", "candidate index schema/contract/role differs")
    require(isinstance(candidate_payload["source_manifest_sha256"], str)
            and SHA256.fullmatch(candidate_payload["source_manifest_sha256"]) is not None,
            "candidate source manifest SHA-256 differs")
    require(isinstance(candidate_payload["records"], list) and candidate_payload["records"],
            "candidate index is empty")
    timelines = timeline_index(timeline_payloads)
    decisions = filter_rows(candidate_payload["records"], timelines)
    included = [row for row in decisions if row["eligible_for_K_occupancy"]]
    excluded = [row for row in decisions if not row["eligible_for_K_occupancy"]]
    reasons = {}
    for row in excluded:
        reasons[row["reason"]] = reasons.get(row["reason"], 0) + 1
    return {"schema": REPORT_SCHEMA, "contract_id": CONTRACT_ID, "role": "A",
            "candidate_index_sha256": candidate_sha256,
            "source_manifest_sha256": candidate_payload["source_manifest_sha256"],
            "timeline_payload_sha256": list(timeline_sha256),
            "matching_rule": {"grid_origin": "saved timeline origin_us",
                              "grid_stride_us": STRIDE_US,
                              "actual_anchor_match": "nearest ideal grid; earlier on ties; absolute offset < 150000 us",
                              "eligibility": "saved lidar ideal window [-2s,+3s] lies in one <=150000us-gap segment",
                              "future_pose_or_target_read": False,
                              "later_full_A_validity_required": True},
            "candidate_count": len(decisions), "included_count": len(included),
            "excluded_count": len(excluded), "exclusion_reasons": reasons,
            "included": included, "excluded": excluded,
            "formal_lidar_vs_full_rule_comparison": "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE"}


def read_verified(path, expected):
    require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None, "expected SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink() and path.is_file(), "input must be an absolute regular file")
    require(path.stat().st_size <= MAX_INPUT_BYTES, "input exceeds the local size bound")
    data = path.read_bytes()
    require(digest(data) == expected, "input SHA-256 mismatch")
    return data


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--candidates", type=Path, required=True)
    result.add_argument("--candidates-sha256", required=True)
    result.add_argument("--timeline", type=Path, action="append", required=True)
    result.add_argument("--timeline-sha256", action="append", required=True)
    result.add_argument("--output", type=Path, required=True)
    return result


def run(args):
    require(len(args.timeline) == len(args.timeline_sha256), "timeline path/SHA count differs")
    candidate_data = read_verified(args.candidates, args.candidates_sha256)
    require(canonical(json.loads(candidate_data)) == candidate_data, "candidate index is not canonical JSON")
    timeline_data = [read_verified(path, sha) for path, sha in zip(args.timeline, args.timeline_sha256)]
    timeline_payloads = [json.loads(data) for data in timeline_data]
    report = build_report(json.loads(candidate_data), timeline_payloads,
                          candidate_sha256=args.candidates_sha256,
                          timeline_sha256=args.timeline_sha256)
    output = args.output
    require(output.is_absolute() and not output.exists() and output.parent.is_dir(),
            "output must be a new absolute file under an existing directory")
    output.write_bytes(canonical(report))
    return {"status": "PASS", "report_sha256": digest(canonical(report)),
            "candidate_count": report["candidate_count"], "included_count": report["included_count"],
            "excluded_count": report["excluded_count"]}


def main(argv=None):
    try:
        result = run(parser().parse_args(argv))
    except (FilterError, KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
