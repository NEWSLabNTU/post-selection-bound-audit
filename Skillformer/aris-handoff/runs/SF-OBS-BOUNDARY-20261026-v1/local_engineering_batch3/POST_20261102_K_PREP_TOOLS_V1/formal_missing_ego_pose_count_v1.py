"""Bounded read-only count of lidar_pc rows without a matching ego_pose row.

The action consumes one canonical JSON specification whose SHA-256 is supplied
on the command line.  SQLite databases are opened with mode=ro, immutable=1,
and PRAGMA query_only.  The tool never writes a database or an output file; one
canonical JSON report is emitted on stdout.  A non-zero missing-row count is a
scientific/workflow stop (exit 3), not a silently accepted success.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
import time
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_missing_ego_pose_count_action_v1"
REPORT_SCHEMA = "skillformer_missing_ego_pose_count_report_v1"
ROLES = {"D0", "V0", "A"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_seconds": 3600,
    "max_shards": 4096,
    "max_rows": 2_000_000,
    "max_db_bytes": 64 << 30,
    "max_output_bytes": 256 << 20,
    "sqlite_progress_ops": 500_000_000,
}


class CountError(ValueError):
    """Fail-closed specification, resource, identity, or SQLite error."""


class DeadlineExceeded(CountError):
    """Raised from SQLite progress callbacks when the action is out of budget."""


def require(condition, message):
    if not condition:
        raise CountError(message)


def canonical(value):
    return json.dumps(
        value, ensure_ascii=True, sort_keys=True, allow_nan=False,
        separators=(",", ":"),
    ).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _plain_int(value, label, *, minimum=0, maximum=None):
    require(type(value) is int and value >= minimum, label + " differs")
    if maximum is not None:
        require(value <= maximum, label + " exceeds compiled limit")
    return value


def read_verified(path, expected, max_bytes, deadline):
    require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None,
            "input SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "input must be an absolute regular non-symlink file")
    stat = path.stat()
    require(stat.st_size <= max_bytes, "input exceeds byte limit")
    require(time.monotonic() < deadline, "time limit exceeded before input read")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "time limit exceeded during input read")
    require(digest(data) == expected, "input SHA-256 mismatch")
    return data


def validate_limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    limits = {}
    for key, ceiling in COMPILED_LIMITS.items():
        limits[key] = _plain_int(raw[key], key, minimum=1, maximum=ceiling)
    return limits


def load_spec(path, expected):
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "spec must be an absolute regular non-symlink file")
    require(path.stat().st_size <= MAX_SPEC_BYTES, "spec exceeds byte limit")
    data = path.read_bytes()
    require(digest(data) == expected, "spec SHA-256 mismatch")
    spec = json.loads(data)
    require(canonical(spec) == data, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "parents", "limits"
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    limits = validate_limits(spec["limits"])
    parents = spec["parents"]
    require(isinstance(parents, list) and parents, "parents missing")
    seen = set()
    shard_count = 0
    for item in parents:
        require(isinstance(item, dict) and set(item) == {"role", "parent_log", "shards"},
                "parent entry fields differ")
        role, parent = item["role"], item["parent_log"]
        require(role in ROLES, "only D0/V0/A parent roles are supported")
        require(isinstance(parent, str) and PARENT.fullmatch(parent) is not None,
                "parent identity differs")
        require((role, parent) not in seen, "parent entry duplicated")
        seen.add((role, parent))
        require(isinstance(item["shards"], list) and item["shards"],
                "parent shards missing")
        for shard in item["shards"]:
            require(isinstance(shard, dict) and set(shard) == {
                "path", "size_bytes", "mtime_ns"
            }, "shard identity fields differ")
            shard_path = Path(shard["path"])
            require(shard_path.is_absolute(), "shard path must be absolute")
            _plain_int(shard["size_bytes"], "shard size", minimum=1,
                       maximum=limits["max_db_bytes"])
            _plain_int(shard["mtime_ns"], "shard mtime", minimum=1)
            shard_count += 1
    require(shard_count <= limits["max_shards"], "shard count exceeds limit")
    return spec, limits


def _open_read_only(path):
    uri = path.resolve().as_uri() + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True, timeout=0)
    connection.execute("PRAGMA query_only=ON")
    return connection


def _check_db_identity(path, expected_size, expected_mtime):
    require(path.is_file() and not path.is_symlink(),
            "shard must remain a regular non-symlink file")
    stat = path.stat()
    require(stat.st_size == expected_size and stat.st_mtime_ns == expected_mtime,
            "shard size/mtime identity differs")
    return stat


def _validate_schema(connection):
    tables = {row[0] for row in connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('lidar_pc','ego_pose','log')"
    )}
    require(tables == {"lidar_pc", "ego_pose", "log"}, "required DB tables missing")
    lidar = {row[1] for row in connection.execute("PRAGMA table_info(lidar_pc)")}
    pose = {row[1] for row in connection.execute("PRAGMA table_info(ego_pose)")}
    log = {row[1] for row in connection.execute("PRAGMA table_info(log)")}
    require({"token", "timestamp", "ego_pose_token"} <= lidar,
            "lidar_pc columns differ")
    require("token" in pose and "logfile" in log, "ego_pose/log columns differ")


def _scan_shard(role, parent, shard_number, shard, limits, deadline, remaining_rows):
    path = Path(shard["path"])
    _check_db_identity(path, shard["size_bytes"], shard["mtime_ns"])
    connection = _open_read_only(path)
    progress_calls = [0]

    def progress():
        progress_calls[0] += 1
        if progress_calls[0] * 1000 > limits["sqlite_progress_ops"]:
            return 1
        return 0 if time.monotonic() < deadline else 1

    connection.set_progress_handler(progress, 1000)
    try:
        _validate_schema(connection)
        logs = connection.execute("SELECT logfile FROM log LIMIT 2").fetchall()
        require(len(logs) == 1 and isinstance(logs[0][0], str)
                and (logs[0][0] == parent or logs[0][0].startswith(parent + "_")),
                "DB log identity differs from declared parent")
        cursor = connection.execute(
            "SELECT lower(hex(lp.token)), lp.timestamp, "
            "CASE WHEN lp.ego_pose_token IS NULL THEN NULL "
            "ELSE lower(hex(lp.ego_pose_token)) END "
            "FROM lidar_pc lp LEFT JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
            "WHERE ep.token IS NULL ORDER BY lp.timestamp, lp.token"
        )
        items = []
        for token, timestamp, pose_token in cursor:
            require(time.monotonic() < deadline, "time limit exceeded during DB scan")
            require(len(items) < remaining_rows, "missing-row count exceeds row limit")
            require(isinstance(token, str) and token and type(timestamp) is int
                    and (pose_token is None
                         or (isinstance(pose_token, str) and pose_token)),
                    "missing-row identity differs")
            items.append({
                "role": role,
                "parent_log": parent,
                "shard_number": shard_number,
                "lidar_pc_token_hex": token,
                "lidar_timestamp_us": timestamp,
                "ego_pose_token_hex": pose_token,
                "ego_pose_token_is_null": pose_token is None,
            })
    except sqlite3.OperationalError as exc:
        if "interrupted" in str(exc).lower():
            raise DeadlineExceeded("SQLite operation/time limit exceeded") from exc
        raise
    finally:
        connection.close()
    _check_db_identity(path, shard["size_bytes"], shard["mtime_ns"])
    return items


def run(spec, limits, spec_sha256):
    deadline = time.monotonic() + limits["max_seconds"]
    items = []
    scanned = 0
    for parent in spec["parents"]:
        for number, shard in enumerate(parent["shards"]):
            require(time.monotonic() < deadline, "time limit exceeded before shard scan")
            found = _scan_shard(parent["role"], parent["parent_log"], number,
                                shard, limits, deadline,
                                limits["max_rows"] - len(items))
            items.extend(found)
            require(len(items) <= limits["max_rows"], "missing-row count exceeds row limit")
            scanned += 1
    items.sort(key=lambda row: (
        row["role"], row["parent_log"], row["shard_number"],
        row["lidar_timestamp_us"], row["lidar_pc_token_hex"],
    ))
    report = {
        "schema": REPORT_SCHEMA,
        "contract_id": CONTRACT_ID,
        "action_id": spec["action_id"],
        "spec_sha256": spec_sha256,
        "status": "CLEAR" if not items else "MISSING_EGO_POSE_ROWS_FOUND_STOP_FOR_USER",
        "parents_scanned": len(spec["parents"]),
        "shards_scanned": scanned,
        "scope": sorted([
            {"role": item["role"], "parent_log": item["parent_log"],
             "shard_count": len(item["shards"])}
            for item in spec["parents"]
        ], key=lambda row: (row["role"], row["parent_log"])),
        "missing_count": len(items),
        "missing_rows": items,
        "databases_opened_read_only": True,
        "automatic_continue_authorized": not items,
    }
    encoded = canonical(report)
    require(len(encoded) <= limits["max_output_bytes"], "report exceeds output byte limit")
    return encoded, 0 if not items else 3


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--spec", type=Path, required=True)
    result.add_argument("--spec-sha256", required=True)
    return result


def main(argv=None):
    try:
        args = parser().parse_args(argv)
        require(SHA256.fullmatch(args.spec_sha256 or "") is not None,
                "spec SHA-256 differs")
        spec, limits = load_spec(args.spec, args.spec_sha256)
        encoded, exit_code = run(spec, limits, args.spec_sha256)
    except (CountError, KeyError, TypeError, ValueError, OSError,
            sqlite3.DatabaseError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
