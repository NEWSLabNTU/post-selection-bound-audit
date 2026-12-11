#!/usr/bin/env python3
"""Local, read-only validator for lab_timeline_probe_v2 output.

Single mode parses the saved stdout of one approved probe batch, checks it
against a strict structure, recomputes the batch selection, the anchor grid
(from the reported segment bounds) and the metadata checks, and compares the
run with the approved stage, batch, read budget, timeout and throttle.
Coverage mode validates N batch outputs given in batch order and checks that
together they cover the full stage selection exactly once.  It never writes a file and never contacts
the server.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path, PurePosixPath
import sys
from typing import Any, Mapping, Sequence


_SPEC = importlib.util.spec_from_file_location("lab_timeline_probe_v2", Path(__file__).with_name("lab_timeline_probe_v2.py"))
assert _SPEC is not None and _SPEC.loader is not None
PROBE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(PROBE)

TOP_KEYS = {"schema", "contract_id", "stage", "batch", "limits", "constraints", "registration", "selected_recordings", "recordings", "io"}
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


def _exact_ints(mapping: Any, keys: Sequence[str]) -> bool:
    return isinstance(mapping, dict) and all(type(mapping.get(key)) is int for key in keys)


def validate(payload: Mapping[str, Any], **kwargs: Any) -> list[str]:
    """Strict single-batch validation; a malformed structure is reported, never raised."""
    try:
        return _validate(payload, **kwargs)
    except (AttributeError, IndexError, KeyError, TypeError, ValueError) as exc:
        return [f"payload structure is malformed: {type(exc).__name__}"]


def _validate(
    payload: Mapping[str, Any],
    *,
    expected_stage: str,
    expected_batch: tuple[int, int],
    approved_max_read_bytes: int,
    approved_limits: Mapping[str, int],
    expected_pools: Mapping[str, tuple[int, int]] = PROBE.EXPECTED_POOLS,
) -> list[str]:
    problems: list[str] = []
    _expect(set(payload) == TOP_KEYS, "top-level keys differ from the probe schema", problems)
    if set(payload) != TOP_KEYS:
        return problems
    _expect(payload["schema"] == PROBE.PROBE_ID and payload["contract_id"] == PROBE.CONTRACT_ID, "schema or contract id differs", problems)
    _expect(payload["stage"] == expected_stage, "stage differs from the approved stage", problems)
    _expect(payload["batch"] == {"index": expected_batch[0], "count": expected_batch[1], "rule": PROBE.BATCH_RULE}
            and _exact_ints(payload["batch"], ("index", "count")), "batch differs from the approved batch", problems)
    _expect(payload["limits"] == dict(approved_limits) and _exact_ints(payload["limits"], ("timeout_seconds", "throttle_ms")),
            "timeout or throttle differs from the approved values", problems)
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
    try:
        expected_selection = PROBE.select_recordings(pools, expected_stage, expected_batch)
    except (KeyError, PROBE.ProbeError):
        expected_selection = None
    _expect(expected_selection is not None and bool(expected_selection) and payload["selected_recordings"] == expected_selection,
            "selected recordings differ from the pinned selection rule", problems)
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
    _expect(type(io.get("write_bytes")) is int and io.get("write_bytes") == 0, "the probe caused storage writes", problems)
    counters = [key for key in IO_KEYS if key != "wall_seconds"]
    _expect(_exact_ints(io, counters) and all(io[key] >= 0 for key in counters), "io counters are missing, negative or not integers", problems)
    wall = io.get("wall_seconds")
    _expect(type(wall) in (int, float) and 0 <= wall <= approved_limits["timeout_seconds"], "wall time is missing or exceeds the approved timeout", problems)
    return problems


def validate_coverage(
    payloads: Sequence[Mapping[str, Any]],
    *,
    expected_count: int,
    expected_stage: str,
    approved_max_read_bytes: int,
    approved_limits: Mapping[str, int],
    expected_pools: Mapping[str, tuple[int, int]] = PROBE.EXPECTED_POOLS,
) -> list[str]:
    """Batch outputs in order 1..N: each valid, same registration, union equal to the stage selection exactly once."""
    problems: list[str] = []
    count = len(payloads)
    _expect(count == expected_count, "the number of batch outputs differs from the approved batch count", problems)
    _expect(1 <= count <= PROBE.STAGES.get(expected_stage, {}).get("max_batches", 0), "batch count is outside the stage bound", problems)
    if problems:
        return problems
    for index, payload in enumerate(payloads, start=1):
        for problem in validate(payload, expected_stage=expected_stage, expected_batch=(index, count),
                                approved_max_read_bytes=approved_max_read_bytes, approved_limits=approved_limits,
                                expected_pools=expected_pools):
            problems.append(f"batch {index}/{count}: {problem}")
    if problems:
        return problems
    # Every payload passed validate() above, so the structure below is known to be well formed.
    first = payloads[0]["registration"]
    _expect(all(payload["registration"] == first for payload in payloads[1:]), "batches report different registrations", problems)
    covered = [recording for payload in payloads for recording in payload["selected_recordings"]]
    full = PROBE.select_recordings(first["pool_rows"], expected_stage, (1, 1))
    _expect(len(covered) == len(set(covered)), "a recording appears in more than one batch", problems)
    _expect(sorted(covered) == full, "the batches do not cover the stage selection exactly", problems)
    return problems


def _parse_expected_batch(spec: str, stage: str) -> tuple[int, int]:
    try:
        return PROBE.parse_batch(spec, stage)
    except PROBE.ProbeError as exc:
        raise SystemExit(f"invalid --expected-batch: {exc}") from exc


def _load(path: Path) -> tuple[Any, str | None]:
    label = f"{path.parent.name}/{path.name}"
    try:
        text = path.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return None, f"{label}: stdout file is missing or unreadable"
    try:
        payload = json.loads(text)
    except ValueError:
        return None, f"{label}: stdout is not one complete JSON document"
    if not isinstance(payload, dict):
        return None, f"{label}: stdout is not a JSON object"
    return payload, None


def _summary(payloads: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    recordings = [item for payload in payloads for item in (payload.get("recordings") if isinstance(payload.get("recordings"), list) else [])
                  if isinstance(item, dict)]
    ios = [payload.get("io", {}) if isinstance(payload.get("io"), dict) else {} for payload in payloads]

    def total(key: str) -> Any:
        values = [io.get(key) for io in ios]
        if not values or not all(type(value) in (int, float) for value in values):
            return None
        return sum(values)

    def field(item: Mapping[str, Any], section: str, key: str) -> Any:
        value = item.get(section)
        return value.get(key) if isinstance(value, dict) else None

    verified = [field(item, "metadata_check", "metadata_verified") for item in recordings]
    anchors = [field(item, "timeline", "valid_anchors") for item in recordings]
    return {
        "file_stages": [payload.get("stage") for payload in payloads],
        "batches": [payload.get("batch") for payload in payloads],
        "recordings": len(recordings),
        "metadata_verified": sum(value is True for value in verified),
        "metadata_not_verified": [item.get("recording_id") for item, value in zip(recordings, verified) if value is not True],
        "valid_anchors_provisional": sum(value for value in anchors if isinstance(value, int)),
        "db_files_opened": total("db_files_opened"),
        "read_bytes": total("read_bytes"),
        "write_bytes": total("write_bytes"),
        "wall_seconds": total("wall_seconds"),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stdout_files", type=Path, nargs="+")
    parser.add_argument("--expected-stage", choices=sorted(PROBE.STAGES), required=True)
    parser.add_argument("--approved-max-read-mib", type=int, required=True)
    parser.add_argument("--approved-timeout-seconds", type=int, required=True)
    parser.add_argument("--approved-throttle-ms", type=int, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--expected-batch", help="K/N for one stdout file")
    mode.add_argument("--coverage", type=int, metavar="N", help="validate N stdout files given in batch order 1..N")
    args = parser.parse_args(argv)
    approved = args.approved_max_read_mib * 1024 * 1024
    approved_limits = {"timeout_seconds": args.approved_timeout_seconds, "throttle_ms": args.approved_throttle_ms}
    if args.expected_batch is not None and len(args.stdout_files) != 1:
        parser.error("--expected-batch takes exactly one stdout file")
    if args.coverage is not None and len(args.stdout_files) != args.coverage:
        parser.error("--coverage N takes exactly N stdout files in batch order")
    expected_batch = _parse_expected_batch(args.expected_batch, args.expected_stage) if args.expected_batch is not None else None
    payloads, problems = [], []
    for path in args.stdout_files:
        payload, problem = _load(path)
        if problem:
            problems.append(problem)
        else:
            payloads.append(payload)
    if not problems:
        if expected_batch is not None:
            problems = validate(payloads[0], expected_stage=args.expected_stage, expected_batch=expected_batch,
                                approved_max_read_bytes=approved, approved_limits=approved_limits)
        else:
            problems = validate_coverage(payloads, expected_count=args.coverage, expected_stage=args.expected_stage,
                                         approved_max_read_bytes=approved, approved_limits=approved_limits)
    summary = {"verdict": "VALID" if not problems else "INVALID", "problems": problems, "stage": args.expected_stage,
               "mode": "single" if expected_batch is not None else "coverage", **_summary(payloads)}
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if not problems else 3


if __name__ == "__main__":
    sys.exit(main())
