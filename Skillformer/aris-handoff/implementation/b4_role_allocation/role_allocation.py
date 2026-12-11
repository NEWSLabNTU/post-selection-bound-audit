"""Local B4 role allocation and record-level manifests from the stage B timeline evidence.

Applies the registered rule (preregistration ``unresolved.D0_V0_A_B_parent_log_manifests``):
within each city the reservoir's vehicle-days are sorted by
SHA256('SF-OBS-BOUNDARY-20261026-v1|role-split-v1|' + canonical_vehicle_day);
day targets are the largest-remainder rounding of 50/20/30 percent of the
city's vehicle-day count (ties in role order D0, A, B); the first n_D0 days go
to D0, the next n_A to A and the rest to B.  V0 is the development pool.

The allocation uses only registered identity fields (vehicle-day, city, pool).
Window counts are attached afterwards and never influence it.  Inputs are the
four validated stage B probe outputs; nothing is read from the server and no
outcome, future or label value exists in these inputs.  Output is a proposal:
it is not frozen and it does not unlock B.
"""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timedelta, timezone
from fractions import Fraction
import hashlib
import io
import json
import math
from pathlib import Path
import platform
import re
import sys
import types
from typing import Any, Mapping, Sequence


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
KEY_PREFIX = f"{CONTRACT_ID}|role-split-v1|"
RESERVOIR_ROLES = ("D0", "A", "B")
ROLE_SHARES = {"D0": Fraction(50, 100), "A": Fraction(20, 100), "B": Fraction(30, 100)}
ALL_ROLES = ("D0", "V0", "A", "B")
MIN_B_PARENTS = 80
# preregistration B4 expected_counts ("about"; exact counts depend on vehicle-day sizes)
REGISTERED_EXPECTED_PARENTS = {"D0": 178, "A": 71, "B": 107}
STRIDE_US = 5_000_000
HISTORY_US = 2_000_000
FUTURE_US = 3_000_000
VEHICLE_DAY = re.compile(r"(?P<date>[0-9]{4}\.[0-9]{2}\.[0-9]{2})_(?P<vehicle>veh-[0-9]{2})")
RECORDING = re.compile(r"(?P<date>[0-9]{4}\.[0-9]{2}\.[0-9]{2})\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_(?P<vehicle>veh-[0-9]{2})")
STATUS = "PROPOSED_NOT_FROZEN"
RULE_TEXT = (
    "within each city: sort the reservoir's vehicle-days by SHA256('" + KEY_PREFIX + "' + canonical_vehicle_day) ascending; "
    "day targets are the largest-remainder rounding of 50/20/30 percent of the city's vehicle-day count "
    "(remainder ties broken in role order D0, A, B); first n_D0 days to D0, next n_A to A, the rest to B; "
    "V0 is the development pool"
)
CANONICAL_RULE = (
    "canonical_vehicle_day is the registered vehicle_day field, required to equal "
    "'<YYYY.MM.DD>_<veh-NN>' derived from every recording ID of that day; the user-approved "
    "G1_DECISION_PROPOSAL (2026-10-27, before stage B) writes the key as '...|role-split-v1|' + vehicle_day, "
    "and ROLE_CAPACITY_PROPOSAL (2026-10-26) names vehicle_day as a registered field"
)


class AllocationError(ValueError):
    """Fail-closed integrity error; no allocation is produced."""


def allocation_key(vehicle_day: str) -> str:
    return hashlib.sha256((KEY_PREFIX + vehicle_day).encode("utf-8")).hexdigest()


def day_targets(count: int) -> dict[str, int]:
    """Largest-remainder rounding of 50/20/30 percent of ``count`` days; ties in role order D0, A, B."""
    if count < 0:
        raise AllocationError("day count must be non-negative")
    quotas = {role: ROLE_SHARES[role] * count for role in RESERVOIR_ROLES}
    targets = {role: math.floor(quota) for role, quota in quotas.items()}
    remaining = count - sum(targets.values())
    order = sorted(RESERVOIR_ROLES, key=lambda role: (-(quotas[role] - targets[role]), RESERVOIR_ROLES.index(role)))
    for role in order[:remaining]:
        targets[role] += 1
    assert sum(targets.values()) == count
    return targets


def canonical_vehicle_day(row: Mapping[str, str]) -> str:
    """The registered vehicle_day, checked against the recording ID."""
    day = VEHICLE_DAY.fullmatch(str(row.get("vehicle_day", "")))
    recording = RECORDING.fullmatch(str(row.get("recording_id", "")))
    if not day or not recording:
        raise AllocationError(f"malformed vehicle_day or recording_id: {row.get('recording_id')!r}")
    if (day.group("date"), day.group("vehicle")) != (recording.group("date"), recording.group("vehicle")):
        raise AllocationError(f"vehicle_day does not match recording {row['recording_id']}")
    return day.group(0)


def allocate(pool_rows: Mapping[str, Sequence[Mapping[str, str]]]) -> dict[str, Any]:
    """Recording-to-role map and per-day assignments from registered identity fields only."""
    if set(pool_rows) != {"reservoir", "v0"}:
        raise AllocationError("pool rows must contain exactly the reservoir and v0 pools")
    day_city: dict[str, str] = {}
    day_pool: dict[str, str] = {}
    recordings: dict[str, dict[str, str]] = {}
    for pool, rows in pool_rows.items():
        for row in rows:
            day = canonical_vehicle_day(row)
            recording = row["recording_id"]
            if recording in recordings:
                raise AllocationError(f"recording appears twice: {recording}")
            if day_city.setdefault(day, row["city"]) != row["city"]:
                raise AllocationError(f"vehicle-day spans cities: {day}")
            if day_pool.setdefault(day, pool) != pool:
                raise AllocationError(f"vehicle-day spans pools: {day}")
            recordings[recording] = {"vehicle_day": day, "city": row["city"], "pool": pool}

    days_by_city: dict[str, list[str]] = {}
    for day, pool in day_pool.items():
        if pool == "reservoir":
            days_by_city.setdefault(day_city[day], []).append(day)
    day_role: dict[str, str] = {}
    city_plan = {}
    for city in sorted(days_by_city):
        ordered = sorted(days_by_city[city], key=lambda day: (allocation_key(day), day))
        targets = day_targets(len(ordered))
        cursor = 0
        for role in RESERVOIR_ROLES:
            for day in ordered[cursor:cursor + targets[role]]:
                day_role[day] = role
            cursor += targets[role]
        city_plan[city] = {"vehicle_days": len(ordered), "day_targets": targets}
    for day, pool in day_pool.items():
        if pool == "v0":
            day_role[day] = "V0"
    assignments = [
        {"vehicle_day": day, "city": day_city[day], "pool": day_pool[day], "allocation_key": allocation_key(day) if day_pool[day] == "reservoir" else None,
         "role": day_role[day]}
        for day in sorted(day_role, key=lambda d: (day_city[d], day_pool[d], allocation_key(d), d))
    ]
    roles = {recording: day_role[info["vehicle_day"]] for recording, info in recordings.items()}
    return {"recordings": recordings, "roles": roles, "day_assignments": assignments, "city_plan": city_plan}


def anchor_timestamps(timeline: Mapping[str, Any]) -> list[int]:
    """Valid anchor timestamps from the reported origin and valid k ranges; checked against the count."""
    if timeline.get("status") != "ok" or timeline.get("origin_us") is None:
        anchors: list[int] = []
    else:
        anchors = [timeline["origin_us"] + k * STRIDE_US for first, last in timeline["valid_k_ranges"] for k in range(first, last + 1)]
    if len(anchors) != timeline.get("valid_anchors", 0) or len(set(anchors)) != len(anchors):
        raise AllocationError("valid k ranges disagree with the valid anchor count")
    return anchors


def build_manifests(payloads: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Parent and record manifests for already validated batch outputs."""
    registration = payloads[0]["registration"]
    if any(payload["registration"] != registration for payload in payloads[1:]):
        raise AllocationError("batch outputs report different registrations")
    allocation = allocate(registration["pool_rows"])
    items = [item for payload in payloads for item in payload["recordings"]]
    results = {item["recording_id"]: item for item in items}
    if len(results) != len(items):
        raise AllocationError("a recording appears in more than one timeline result")
    if set(results) != set(allocation["recordings"]):
        raise AllocationError("timeline results do not cover the registered pools exactly")
    for recording, item in results.items():
        info = allocation["recordings"][recording]
        if (item.get("pool"), item.get("vehicle_day"), item.get("city")) != (info["pool"], info["vehicle_day"], info["city"]):
            raise AllocationError(f"timeline result identity differs from the registration: {recording}")
    unverified = sorted(recording for recording, item in results.items() if item["metadata_check"]["metadata_verified"] is not True)
    if unverified:
        raise AllocationError(f"parents without metadata verification: {unverified[:3]}")

    parents, records = [], []
    for recording in sorted(results):
        item, info, role = results[recording], allocation["recordings"][recording], allocation["roles"][recording]
        anchors = anchor_timestamps(item["timeline"])
        parents.append({
            "role": role, "recording_id": recording, "vehicle_day": info["vehicle_day"], "city": info["city"], "pool": info["pool"],
            "archive": item["archive"], "db_shards": len(item["shards"]), "frames": item["timeline"]["frames"],
            "grid_points": item["timeline"]["grid_points"], "valid_anchors_provisional": len(anchors),
            "metadata_verified": item["metadata_check"]["metadata_verified"],
        })
        for anchor in anchors:
            records.append({
                "role": role, "recording_id": recording, "anchor_timestamp_us": anchor,
                "window_start_us": anchor - HISTORY_US, "window_end_us": anchor + FUTURE_US,
            })
    order = {role: index for index, role in enumerate(ALL_ROLES)}
    parents.sort(key=lambda row: (order[row["role"]], row["recording_id"]))
    records.sort(key=lambda row: (order[row["role"]], row["recording_id"], row["anchor_timestamp_us"]))
    return {"allocation": allocation, "parents": parents, "records": records}


def summarize(built: Mapping[str, Any]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    for role in ALL_ROLES:
        rows = [row for row in built["parents"] if row["role"] == role]
        by_city: dict[str, dict[str, int]] = {}
        for row in rows:
            cell = by_city.setdefault(row["city"], {"parents": 0, "vehicle_days": 0, "records_provisional": 0})
            cell["parents"] += 1
            cell["records_provisional"] += row["valid_anchors_provisional"]
        for city, cell in by_city.items():
            cell["vehicle_days"] = len({row["vehicle_day"] for row in rows if row["city"] == city})
        anchors = sorted(row["valid_anchors_provisional"] for row in rows)
        summary[role] = {
            "parents": len(rows),
            "vehicle_days": len({row["vehicle_day"] for row in rows}),
            "db_shards": sum(row["db_shards"] for row in rows),
            "records_provisional": sum(anchors),
            "parents_without_valid_records": sum(value == 0 for value in anchors),
            "min_records_per_parent": anchors[0] if anchors else None,
            "median_records_per_parent": (anchors[(len(anchors) - 1) // 2] + anchors[len(anchors) // 2]) / 2 if anchors else None,
            "by_city": dict(sorted(by_city.items())),
        }
    return summary


def _csv_bytes(rows: Sequence[Mapping[str, Any]], fields: Sequence[str]) -> bytes:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(fields), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def _load_validator(tools: Path, expected_sha256: Mapping[str, str]):
    """Execute the validator from the very bytes that were hash-checked (it loads the probe by path itself)."""
    sources = {}
    for name, digest in expected_sha256.items():
        data = (tools / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise AllocationError(f"{name} does not match the reviewed hash")
        sources[name] = data
    path = tools / "validate_timeline_probe_v2.py"
    module = types.ModuleType("validate_timeline_probe_v2")
    module.__file__ = str(path)
    exec(compile(sources["validate_timeline_probe_v2.py"], str(path), "exec"), module.__dict__)
    return module


def history_overlap(parents: Sequence[Mapping[str, Any]], history: Mapping[str, Any]) -> dict[str, Any]:
    """Allocated parents that the history ledger names as local nuPlan-mini parents (disclosure only)."""
    mini = set(history["historical_exclusion_source"]["known_mini_parents"])
    excluded = set(history["formal_role_exclusions"]["B_union"]["parents"])
    hits = [row for row in parents if row["recording_id"] in mini]
    if any(row["recording_id"] in excluded for row in parents):
        raise AllocationError("an allocated parent is one of the 117 registered B exclusions")
    by_role = {role: sorted(row["recording_id"] for row in hits if row["role"] == role) for role in ALL_ROLES}
    days = {role: sorted({row["vehicle_day"] for row in hits if row["role"] == role}) for role in ALL_ROLES}
    return {
        "known_mini_parents": len(mini),
        "known_mini_parents_outside_117_exclusions": len(mini - excluded),
        "allocated_by_role": {role: len(names) for role, names in by_role.items()},
        "allocated_recordings": by_role,
        "affected_vehicle_days": days,
        "parents_on_affected_days": {role: sum(1 for row in parents if row["role"] == role and row["vehicle_day"] in set(days[role])) for role in ALL_ROLES},
        "ledger_status": history.get("status"),
        "note": "filename-derived mini parent names are inventory candidates; the registered reservoir rule does not exclude them; "
                "the ledger requires a full-dataset history audit before role manifests are frozen",
    }


def run(
    stdout_paths: Sequence[Path],
    out_dir: Path,
    *,
    policy_path: Path,
    tools: Path,
    summary_path: Path,
    history_path: Path,
    validator_loader=_load_validator,
) -> dict[str, Any]:
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    entry = policy["timeline_full_preflight"]
    if entry.get("status") != "EXECUTED_ALL_4_BATCHES_VALID_COVERAGE_VALID" or entry.get("remote_execution_authorized") is not False:
        raise AllocationError("stage B is not recorded as complete and relocked in the execution policy")
    validator = validator_loader(tools, {"validate_timeline_probe_v2.py": entry["validator_sha256"], "lab_timeline_probe_v2.py": entry["probe_sha256"]})
    raw = [path.read_bytes() for path in stdout_paths]
    pinned = json.loads(summary_path.read_text(encoding="utf-8"))["coverage_check"]["stdout_sha256"]
    observed = {f"{index}/4": hashlib.sha256(data).hexdigest() for index, data in enumerate(raw, start=1)}
    if observed != pinned:
        raise AllocationError("stage B stdout files differ from the hashes pinned in the stage B summary")
    payloads = [json.loads(data.decode("utf-8")) for data in raw]
    problems = validator.validate_coverage(payloads, expected_count=4, expected_stage="full", approved_max_read_bytes=4096 * 1024 * 1024,
                                           approved_limits={"timeout_seconds": 600, "throttle_ms": 50})
    if problems:
        raise AllocationError(f"stage B evidence does not validate: {problems[:3]}")
    built = build_manifests(payloads)
    summary = summarize(built)
    history_bytes = history_path.read_bytes()
    overlap = history_overlap(built["parents"], json.loads(history_bytes.decode("utf-8")))
    b_parents = summary["B"]["parents"]
    day_roles: dict[str, set[str]] = {}
    for row in built["parents"]:
        day_roles.setdefault(row["vehicle_day"], set()).add(row["role"])
    if not all(len(roles) == 1 for roles in day_roles.values()) or len({row["recording_id"] for row in built["parents"]}) != len(built["parents"]):
        raise AllocationError("allocation split a vehicle-day or repeated a recording")

    try:
        out_dir.mkdir(parents=True, exist_ok=False)
    except FileExistsError as exc:
        raise AllocationError(f"output directory already exists: {out_dir}") from exc
    files: dict[str, bytes] = {
        "parents.csv": _csv_bytes(built["parents"], ("role", "recording_id", "vehicle_day", "city", "pool", "archive", "db_shards", "frames",
                                                     "grid_points", "valid_anchors_provisional", "metadata_verified")),
        "vehicle_days.csv": _csv_bytes(built["allocation"]["day_assignments"], ("vehicle_day", "city", "pool", "allocation_key", "role")),
    }
    for role in ALL_ROLES:
        files[f"records_{role}.csv"] = _csv_bytes([row for row in built["records"] if row["role"] == role],
                                                  ("role", "recording_id", "anchor_timestamp_us", "window_start_us", "window_end_us"))
    for name, data in files.items():
        (out_dir / name).write_bytes(data)
    reservoir_parents = sum(summary[role]["parents"] for role in RESERVOIR_ROLES)
    reservoir_days = sum(summary[role]["vehicle_days"] for role in RESERVOIR_ROLES)
    reservoir_records = sum(summary[role]["records_provisional"] for role in RESERVOIR_ROLES)
    code_dir = Path(__file__).resolve().parent
    report = {
        "schema": "skillformer_b4_role_allocation_v1",
        "protocol_id": CONTRACT_ID,
        "status": STATUS,
        "frozen": False,
        "B_unlocked": False,
        "created_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "rule": RULE_TEXT,
        "canonical_vehicle_day": CANONICAL_RULE,
        "generator": {
            "code_sha256": {name: hashlib.sha256((code_dir / name).read_bytes()).hexdigest() for name in ("role_allocation.py", "__init__.py")},
            "probe_sha256": entry["probe_sha256"],
            "validator_sha256": entry["validator_sha256"],
            "python": platform.python_version(),
        },
        "inputs": {
            "stage_b_stdout_sha256": observed,
            "stage_b_summary_sha256": hashlib.sha256(summary_path.read_bytes()).hexdigest(),
            "execution_policy_sha256": hashlib.sha256(policy_path.read_bytes()).hexdigest(),
            "history_exposure_sha256": hashlib.sha256(history_bytes).hexdigest(),
            "coverage_check": "VALID (validate_coverage returned no problems)",
        },
        "city_plan": built["allocation"]["city_plan"],
        "roles": summary,
        "registered_expected_vs_actual": {
            "registered_expected_parents": REGISTERED_EXPECTED_PARENTS,
            "actual_parents": {role: summary[role]["parents"] for role in RESERVOIR_ROLES},
            "shares_of_reservoir": {
                "vehicle_days": {role: round(summary[role]["vehicle_days"] / reservoir_days, 3) for role in RESERVOIR_ROLES},
                "parents": {role: round(summary[role]["parents"] / reservoir_parents, 3) for role in RESERVOIR_ROLES},
                "records_provisional": {role: round(summary[role]["records_provisional"] / reservoir_records, 3) for role in RESERVOIR_ROLES},
            },
            "note": "the 50/20/30 split applies to vehicle-days per city; parent and record shares follow from day sizes",
        },
        "checks": {
            "B_parents": b_parents,
            "B_minimum_parents": MIN_B_PARENTS,
            "B_minimum_met": b_parents >= MIN_B_PARENTS,
            "test_namespace_release_needed": b_parents < MIN_B_PARENTS,
            "all_parents_metadata_verified": all(row["metadata_verified"] is True for row in built["parents"]),
            "records_unique": len({(row["recording_id"], row["anchor_timestamp_us"]) for row in built["records"]}) == len(built["records"]),
        },
        "guards": [
            "whole vehicle-days and one role per recording are enforced by allocate() and re-checked before writing (fail-closed)",
            "every parent is metadata-verified or build_manifests() aborts",
            "stdout hashes equal the stage B summary and validate_coverage() returned no problems, or run() aborts",
        ],
        "history_caveat": overlap,
        "record_definition": "one record per provisional valid anchor (recording, anchor_timestamp_us); window [anchor - 2 s, anchor + 3 s]; lidar timestamps stand in for pose gaps until formal extraction",
        "freeze_scope_note": "a role freeze would cover parent and vehicle-day roles; record manifests are regenerated under B5/B6 with real poses at formal extraction",
        "files_sha256": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
    }
    report_bytes = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (out_dir / "allocation.json").write_bytes(report_bytes)
    report["allocation_json_sha256"] = hashlib.sha256(report_bytes).hexdigest()
    return report


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stdout", type=Path, nargs=4, required=True, help="stage B stdout files in batch order 1..4")
    parser.add_argument("--out", type=Path, required=True, help="new, unique output directory")
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True, help="stage B summary pinning the stdout hashes")
    parser.add_argument("--history", type=Path, required=True, help="history exposure ledger")
    args = parser.parse_args(argv)
    try:
        report = run(args.stdout, args.out, policy_path=args.policy, tools=args.tools, summary_path=args.summary, history_path=args.history)
    except AllocationError as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}))
        return 3
    print(json.dumps({key: report[key] for key in ("status", "checks", "allocation_json_sha256")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
