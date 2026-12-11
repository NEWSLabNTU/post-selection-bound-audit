#!/usr/bin/env python3
"""Local, read-only validator for lab_timeline_probe_v1 output.

Parses the saved stdout of one approved probe run, checks it against a strict
structure, recomputes the pilot selection, the anchor grid (from the reported
segment bounds) and the metadata checks, and compares the run with the approved
stage and read budget.  It never writes a file and never contacts the server.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path, PurePosixPath
import sys
from typing import Any, Mapping


_SPEC = importlib.util.spec_from_file_location("lab_timeline_probe_v1", Path(__file__).with_name("lab_timeline_probe_v1.py"))
assert _SPEC is not None and _SPEC.loader is not None
PROBE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(PROBE)

TOP_KEYS = {"schema", "contract_id", "stage", "constraints", "registration", "selected_recordings", "recordings", "io"}
REGISTRATION_KEYS = {"hashes_verified", "excluded_vehicle_days", "pool_counts", "pool_rows"}
POOL_NAMES = {"reservoir", "v0"}
RECORDING_KEYS = {"recording_id", "pool", "vehicle_day", "city", "archive", "shards", "metadata_check", "timeline"}
SHARD_KEYS = {"member_path", "size_bytes", "frames", "log_rows", "log"}
METADATA_KEYS = {
    "logfiles", "locations", "map_names", "vehicle_names", "every_shard_has_one_log_row", "logfile_matches_recording",
    "location_matches_city", "map_matches_city", "vehicle_matches_recording", "metadata_verified",
}
TIMELINE_OK_KEYS = {
    "status", "rule", "frames", "duplicate_frames_removed", "first_frame_us", "last_frame_us", "segments", "segment_bounds",
    "gaps_over_limit", "max_gap_us", "origin_us", "grid_points", "valid_anchors", "invalid_anchors", "valid_k_ranges",
}
TIMELINE_EMPTY_KEYS = {"status", "frames", "rule", "grid_points", "valid_anchors", "valid_k_ranges"}
IO_KEYS = {"db_files_opened", "read_bytes", "rchar", "write_bytes", "wchar", "max_read_bytes", "wall_seconds", "atime_changed_files"}
CONSTRAINTS = {
    "sqlite_uri": "mode=ro&immutable=1",
    "query_only": True,
    "temp_store": "MEMORY",
    "authorized_reads": sorted(f"{table}.{column}" for table, column in PROBE.AUTHORIZED_READS),
    "positions_poses_boxes_tokens_futures_labels_read": False,
    "directory_listing": False,
    "remote_output_files": False,
    "project_or_nuplan_imports": False,
}


def _expect(condition: bool, message: str, problems: list[str]) -> None:
    if not condition:
        problems.append(message)


def _check_timeline(name: str, timeline: Mapping[str, Any], shard_frames: int, problems: list[str]) -> None:
    status = timeline.get("status")
    _expect(timeline.get("rule") == PROBE.TIMELINE_RULE, f"{name}: timeline rule differs from the registered rule", problems)
    if status == "no_frames":
        _expect(set(timeline) == TIMELINE_EMPTY_KEYS, f"{name}: unexpected empty-timeline keys", problems)
        _expect(shard_frames == 0 and timeline.get("grid_points") == 0 and timeline.get("valid_anchors") == 0
                and timeline.get("valid_k_ranges") == [], f"{name}: empty timeline is inconsistent", problems)
        return
    _expect(status == "ok", f"{name}: unknown timeline status", problems)
    _expect(set(timeline) == TIMELINE_OK_KEYS, f"{name}: unexpected timeline keys", problems)
    if status != "ok" or set(timeline) != TIMELINE_OK_KEYS:
        return
    _expect(shard_frames == timeline["frames"] + timeline["duplicate_frames_removed"], f"{name}: shard frame totals disagree with the timeline", problems)
    bounds = timeline["segment_bounds"]
    _expect(len(bounds) == timeline["segments"] == timeline["gaps_over_limit"] + 1, f"{name}: segment counts are inconsistent", problems)
    ordered = all(start <= end for start, end in bounds) and all(
        later[0] - earlier[1] > PROBE.MAX_GAP_US for earlier, later in zip(bounds, bounds[1:])
    )
    _expect(ordered and bool(bounds), f"{name}: segment bounds are unsorted or not separated by over-limit gaps", problems)
    if bounds:
        _expect(bounds[0][0] == timeline["first_frame_us"] and bounds[-1][1] == timeline["last_frame_us"], f"{name}: segment bounds do not span the frames", problems)
    grid = PROBE.anchor_grid(bounds, timeline["last_frame_us"])
    for key in ("origin_us", "grid_points", "valid_anchors", "valid_k_ranges"):
        _expect(timeline[key] == grid[key], f"{name}: {key} differs from the recomputed anchor grid", problems)
    _expect(timeline["invalid_anchors"] == timeline["grid_points"] - timeline["valid_anchors"], f"{name}: invalid count mismatch", problems)


def validate(
    payload: Mapping[str, Any],
    *,
    expected_stage: str,
    approved_max_read_bytes: int,
    expected_pools: Mapping[str, tuple[int, int]] = PROBE.EXPECTED_POOLS,
) -> list[str]:
    problems: list[str] = []
    _expect(set(payload) == TOP_KEYS, "top-level keys differ from the probe schema", problems)
    if set(payload) != TOP_KEYS:
        return problems
    _expect(payload["schema"] == PROBE.PROBE_ID and payload["contract_id"] == PROBE.CONTRACT_ID, "schema or contract id differs", problems)
    _expect(payload["stage"] == expected_stage, "stage differs from the approved stage", problems)
    _expect(payload["constraints"] == CONSTRAINTS, "constraints differ from the approved probe", problems)
    registration = payload["registration"]
    _expect(set(registration) == REGISTRATION_KEYS, "registration keys differ from the probe schema", problems)
    if set(registration) != REGISTRATION_KEYS:
        return problems
    _expect(sorted(registration["hashes_verified"]) == sorted(PROBE.REGISTRATION_SHA256), "registration hash list differs", problems)
    pools = registration["pool_rows"]
    _expect(set(pools) == POOL_NAMES and set(registration["pool_counts"]) == POOL_NAMES, "pool names differ", problems)
    if set(pools) != POOL_NAMES:
        return problems
    for name, (recordings, days) in expected_pools.items():
        rows = pools[name]
        observed = {"recordings": len(rows), "vehicle_days": len({row["vehicle_day"] for row in rows})}
        _expect(observed == {"recordings": recordings, "vehicle_days": days}, f"{name} pool differs from the registered capacity", problems)
        _expect(registration["pool_counts"].get(name) == observed, f"{name} pool counts disagree with its rows", problems)
        _expect(all(set(row) == set(PROBE.ROLE_FIELDS) for row in rows), f"{name} pool rows carry unexpected fields", problems)
        _expect(all(row["city"] in PROBE.CITIES and row["archive"] != PROBE.QUARANTINED_ARCHIVE for row in rows), f"{name} pool rows violate the city or namespace rule", problems)
    reservoir_days = {row["vehicle_day"] for row in pools["reservoir"]}
    excluded = registration["excluded_vehicle_days"]
    _expect(bool(excluded) and not reservoir_days & set(excluded), "excluded vehicle-days are missing or overlap the reservoir", problems)
    if expected_stage in PROBE.STAGES:
        _expect(payload["selected_recordings"] == PROBE.select_recordings(pools, expected_stage), "selected recordings differ from the pinned selection rule", problems)
    recordings = payload["recordings"]
    _expect([item.get("recording_id") for item in recordings] == payload["selected_recordings"], "recording results do not match the selection", problems)
    rows_by_id = {row["recording_id"]: (name, row) for name, rows in pools.items() for row in rows}
    shard_total = 0
    for item in recordings:
        name = item.get("recording_id", "?")
        _expect(set(item) == RECORDING_KEYS, f"{name}: unexpected recording keys", problems)
        if set(item) != RECORDING_KEYS or name not in rows_by_id:
            _expect(name in rows_by_id, f"{name}: not a registered pool recording", problems)
            continue
        pool, row = rows_by_id[name]
        _expect(item["pool"] == pool and all(item[key] == row[key] for key in ("vehicle_day", "city", "archive")),
                f"{name}: identity fields differ from the registered pool row", problems)
        _expect(bool(item["shards"]), f"{name}: no shards", problems)
        frames = 0
        for shard in item["shards"]:
            _expect(set(shard) == SHARD_KEYS, f"{name}: unexpected shard keys", problems)
            if set(shard) != SHARD_KEYS:
                continue
            _expect(shard["log"] is None or set(shard["log"]) == set(PROBE.LOG_COLUMNS), f"{name}: log metadata carries unexpected columns", problems)
            _expect((shard["log"] is not None) == (shard["log_rows"] == 1), f"{name}: log row count and log payload disagree", problems)
            match = PROBE.DB_NAME.match(PurePosixPath(str(shard["member_path"])).name)
            _expect(bool(match) and match.group("recording") == name, f"{name}: shard file does not belong to the recording", problems)
            _expect(isinstance(shard["frames"], int) and shard["frames"] >= 0 and isinstance(shard["size_bytes"], int) and shard["size_bytes"] > 0,
                    f"{name}: shard counters are invalid", problems)
            frames += shard["frames"] if isinstance(shard["frames"], int) else 0
            shard_total += 1
        _expect(set(item["metadata_check"]) == METADATA_KEYS, f"{name}: unexpected metadata keys", problems)
        if all(set(shard) == SHARD_KEYS for shard in item["shards"]):
            _expect(item["metadata_check"] == PROBE.metadata_check(name, row["city"], item["shards"]), f"{name}: metadata checks differ from their recomputation", problems)
        _check_timeline(name, item["timeline"], frames, problems)
    io = payload["io"]
    _expect(set(io) == IO_KEYS, "io keys differ from the probe schema", problems)
    _expect(io.get("db_files_opened") == shard_total, "opened DB count differs from the reported shards", problems)
    _expect(io.get("max_read_bytes") == approved_max_read_bytes, "read budget differs from the approved budget", problems)
    _expect(0 <= io.get("read_bytes", -1) <= approved_max_read_bytes, "disk read budget exceeded or missing", problems)
    _expect(io.get("write_bytes") == 0, "the probe caused storage writes", problems)
    _expect(all(isinstance(io.get(key), (int, float)) and io.get(key) >= 0 for key in IO_KEYS), "io counters are missing or negative", problems)
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stdout_file", type=Path)
    parser.add_argument("--expected-stage", choices=sorted(PROBE.STAGES), required=True)
    parser.add_argument("--approved-max-read-mib", type=int, required=True)
    args = parser.parse_args(argv)
    text = args.stdout_file.read_text(encoding="utf-8").strip()
    try:
        payload = json.loads(text)
    except ValueError:
        print(json.dumps({"verdict": "INVALID", "problems": ["stdout is not one complete JSON document"]}))
        return 3
    if not isinstance(payload, dict):
        print(json.dumps({"verdict": "INVALID", "problems": ["stdout is not a JSON object"]}))
        return 3
    problems = validate(payload, expected_stage=args.expected_stage, approved_max_read_bytes=args.approved_max_read_mib * 1024 * 1024)
    recordings = payload.get("recordings", []) if isinstance(payload.get("recordings"), list) else []
    summary = {
        "verdict": "VALID" if not problems else "INVALID",
        "problems": problems,
        "stage": payload.get("stage"),
        "recordings": len(recordings),
        "metadata_verified": {item.get("recording_id"): item.get("metadata_check", {}).get("metadata_verified") for item in recordings if isinstance(item, dict)},
        "db_files_opened": payload.get("io", {}).get("db_files_opened"),
        "read_bytes": payload.get("io", {}).get("read_bytes"),
        "write_bytes": payload.get("io", {}).get("write_bytes"),
        "wall_seconds": payload.get("io", {}).get("wall_seconds"),
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if not problems else 3


if __name__ == "__main__":
    sys.exit(main())
