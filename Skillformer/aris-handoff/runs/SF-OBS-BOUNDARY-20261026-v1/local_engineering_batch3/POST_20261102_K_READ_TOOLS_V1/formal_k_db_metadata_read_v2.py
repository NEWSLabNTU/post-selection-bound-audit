"""Bounded read-only D2 anchor reconstruction plus D4 missing-pose census.

The action reads only SQLite metadata.  D2 calls the pinned production
``NuPlanInputs.timeline`` and extractor ``anchors`` implementations.  D4 uses a
LEFT JOIN only to report counts and lidar timestamps; for A it never reads a
pose timestamp.  No map, numeric extraction array, exclusion file, or B role is
available to this program.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import sqlite3
import stat
import sys
import time
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_k_db_metadata_read_action_v2"
REPORT_SCHEMA = "skillformer_k_db_metadata_read_report_v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA = re.compile(r"[0-9a-f]{64}")
ROLES = {"D0", "V0", "A"}
D2_ROLES = {"D0", "V0"}
PRODUCTION_FILES = {
    "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
    "formal_data_load_v3.py", "formal_data_supervisor_v3.py",
    "formal_nuplan_processor_v3.py", "formal_nuplan_source_v3.py",
    "formal_nuplan_sql_v3.py", "formal_time_grid_v3.py",
}
PINNED_PRODUCTION_SHA256 = {
    "formal_data_boundary_v3.py": "4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b",
    "formal_data_extract_v3.py": "7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161",
    "formal_data_load_v3.py": "a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6",
    "formal_data_supervisor_v3.py": "f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02",
    "formal_nuplan_processor_v3.py": "45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c",
    "formal_nuplan_source_v3.py": "8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c",
    "formal_nuplan_sql_v3.py": "bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03",
    "formal_time_grid_v3.py": "78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538",
}
MAX_SPEC_BYTES = 2 << 20
COMPILED_LIMITS = {
    "max_seconds": 21_600, "max_db_files": 4096, "max_parents": 512,
    "max_db_file_bytes": 64 << 30, "max_total_db_bytes": 2 << 40,
    "max_timeline_rows": 20_000_000, "max_missing_rows": 5_000_000,
    "max_output_bytes": 512 << 20,
}


class Refused(ValueError):
    """Fail-closed scope, identity, data, or resource error."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path, deadline):
    h = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            require(time.monotonic() < deadline, "time limit exceeded while hashing")
            h.update(block)
    return h.hexdigest()


def checked_limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    out = {}
    for name, ceiling in COMPILED_LIMITS.items():
        value = raw[name]
        require(type(value) is int and 1 <= value <= ceiling,
                name + " differs or exceeds compiled limit")
        out[name] = value
    return out


def read_spec(path, expected):
    require(isinstance(expected, str) and SHA.fullmatch(expected),
            "spec SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "spec must be an absolute regular non-symlink file")
    require(path.stat().st_size <= MAX_SPEC_BYTES, "spec exceeds byte limit")
    raw = path.read_bytes()
    require(digest(raw) == expected, "spec SHA-256 mismatch")
    value = json.loads(raw)
    require(canonical(value) == raw, "spec is not canonical JSON")
    require(isinstance(value, dict) and set(value) == {
        "schema", "contract_id", "action_id", "roles", "d2_roles",
        "parents", "db_files", "production_tools_dir",
        "production_tool_sha256", "limits",
    }, "spec fields differ")
    require(value["schema"] == SPEC_SCHEMA and value["contract_id"] == CONTRACT,
            "spec schema/contract differs")
    require(isinstance(value["action_id"], str) and value["action_id"].strip(),
            "action ID is missing")
    roles = value["roles"]
    d2_roles = value["d2_roles"]
    require(isinstance(roles, list) and roles == sorted(set(roles))
            and set(roles) <= ROLES and roles, "roles differ or include B")
    require(isinstance(d2_roles, list) and d2_roles == sorted(set(d2_roles))
            and set(d2_roles) <= D2_ROLES and set(d2_roles) <= set(roles),
            "D2 roles must be a sorted D0/V0 subset")
    return value, checked_limits(value["limits"])


def validate_scope(spec, bounds, deadline):
    parents = spec["parents"]
    require(isinstance(parents, list) and parents
            and len(parents) <= bounds["max_parents"]
            and parents == sorted(parents, key=lambda row: (row["role"], row["parent_log"])),
            "parent scope differs")
    parent_keys = set()
    parent_names = set()
    for row in parents:
        require(isinstance(row, dict) and set(row) == {"role", "parent_log"}
                and row["role"] in spec["roles"]
                and PARENT.fullmatch(row["parent_log"] or ""),
                "parent entry differs")
        key = (row["role"], row["parent_log"])
        require(key not in parent_keys, "parent duplicated")
        require(row["parent_log"] not in parent_names,
                "one parent log cannot be assigned to multiple roles")
        parent_keys.add(key)
        parent_names.add(row["parent_log"])
    files = spec["db_files"]
    require(isinstance(files, list) and files
            and len(files) <= bounds["max_db_files"], "DB file scope differs")
    by_parent = {key: [] for key in parent_keys}
    seen_paths = set()
    normalized = []
    total_db_bytes = 0
    for row in files:
        require(isinstance(row, dict) and set(row) == {
            "role", "parent_log", "path", "size_bytes", "mtime_ns",
        }, "DB entry fields differ")
        key = (row["role"], row["parent_log"])
        require(key in by_parent, "DB entry is outside parent scope")
        path = Path(row["path"])
        require(path.is_absolute() and not path.is_symlink(),
                "DB path must be absolute and non-symlink")
        info = os.lstat(path)
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "DB must be a single-link regular file")
        require(info.st_size <= bounds["max_db_file_bytes"],
                "DB exceeds per-file byte limit")
        total_db_bytes += info.st_size
        require(total_db_bytes <= bounds["max_total_db_bytes"],
                "DB scope exceeds total byte limit")
        require(info.st_size == row["size_bytes"] and info.st_mtime_ns == row["mtime_ns"],
                "DB size/mtime identity differs")
        resolved = os.path.normcase(str(path.resolve()))
        require(resolved not in seen_paths, "DB path duplicated")
        seen_paths.add(resolved)
        item = {"parent_log": row["parent_log"], "path": str(path),
                "size_bytes": row["size_bytes"], "mtime_ns": row["mtime_ns"]}
        normalized.append(item)
        by_parent[key].append(item)
    require(all(by_parent.values()), "every parent must have at least one DB shard")
    require(time.monotonic() < deadline, "time limit exceeded during scope validation")
    return parent_keys, by_parent, tuple(normalized)


def load_production(spec, deadline):
    root = Path(spec["production_tools_dir"])
    require(root.is_absolute() and root.is_dir() and not root.is_symlink(),
            "production tools directory differs")
    pins = spec["production_tool_sha256"]
    require(isinstance(pins, dict) and pins == PINNED_PRODUCTION_SHA256,
            "production tool pin set differs")
    for name in sorted(PRODUCTION_FILES):
        path = root / name
        require(path.is_file() and not path.is_symlink(),
                "production tool is missing or linked: " + name)
        require(sha_file(path, deadline) == pins[name],
                "production tool SHA-256 differs: " + name)
    sys.path.insert(0, str(root))
    try:
        for name in ("formal_data_extract_v3", "formal_nuplan_source_v3"):
            sys.modules.pop(name, None)
        source = importlib.import_module("formal_nuplan_source_v3")
        extractor = importlib.import_module("formal_data_extract_v3")
    finally:
        sys.path.pop(0)
    require(Path(source.__file__).resolve() == (root / "formal_nuplan_source_v3.py").resolve()
            and Path(extractor.__file__).resolve() == (root / "formal_data_extract_v3.py").resolve(),
            "production module resolved outside the pinned directory")
    return source, extractor


class ReadScope:
    def __init__(self, parents, db_files):
        self.parents = tuple(parents)
        self.db_files = db_files

    def check_db(self, item):
        require(item in self.db_files, "production timeline requested an unapproved DB")
        path = Path(item["path"])
        info = os.lstat(path)
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                and not path.is_symlink()
                and info.st_size == item["size_bytes"]
                and info.st_mtime_ns == item["mtime_ns"],
                "DB identity changed during production timeline read")
        return path


def d4_parent(key, shards, deadline, maximum):
    role, parent = key
    timestamps = []
    for item in shards:
        require(time.monotonic() < deadline, "time limit exceeded before D4 query")
        path = Path(item["path"])
        connection = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
        try:
            connection.execute("PRAGMA query_only=ON")
            logs = connection.execute("SELECT logfile FROM log LIMIT 2").fetchall()
            require(len(logs) == 1 and (logs[0][0] == parent or logs[0][0].startswith(parent + "_")),
                    "D4 DB log identity differs")
            cursor = connection.execute(
                "SELECT lp.timestamp FROM lidar_pc lp "
                "LEFT JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
                "WHERE ep.token IS NULL ORDER BY lp.timestamp, lp.token")
            for (timestamp,) in cursor:
                require(type(timestamp) is int and timestamp > 0,
                        "D4 missing-pose lidar timestamp differs")
                timestamps.append(timestamp)
                require(len(timestamps) <= maximum, "missing-pose row limit exceeded")
                require(time.monotonic() < deadline, "time limit exceeded during D4 query")
        finally:
            connection.close()
        info = os.lstat(path)
        require(info.st_size == item["size_bytes"] and info.st_mtime_ns == item["mtime_ns"],
                "DB identity changed during D4 query")
    timestamps.sort()
    return {"role": role, "parent_log": parent, "missing_count": len(timestamps),
            "lidar_timestamps_us": timestamps}


def run(spec, bounds, spec_sha):
    deadline = time.monotonic() + bounds["max_seconds"]
    parent_keys, by_parent, db_files = validate_scope(spec, bounds, deadline)
    source, extractor = load_production(spec, deadline)
    scope = ReadScope([parent for _, parent in sorted(parent_keys)], db_files)
    timeline_reader = source.NuPlanInputs.__new__(source.NuPlanInputs)
    timeline_reader.scope = scope
    d2_rows, timeline_counts = [], []
    timeline_total = 0
    for role, parent in sorted(parent_keys):
        if role not in spec["d2_roles"]:
            continue
        frames = timeline_reader.timeline(parent)
        timeline_total += len(frames)
        require(timeline_total <= bounds["max_timeline_rows"], "timeline row limit exceeded")
        timeline_counts.append({"role": role, "parent_log": parent,
                                "timeline_row_count": len(frames)})
        for grid, anchor in extractor.anchors(frames):
            require(time.monotonic() < deadline, "time limit exceeded during D2 reconstruction")
            d2_rows.append({"role": role, "parent_log": parent,
                            "grid_timestamp_us": grid,
                            "anchor_timestamp_us": None if anchor is None else anchor["timestamp_us"]})
            require(len(d2_rows) <= bounds["max_timeline_rows"], "D2 row limit exceeded")
    missing = [d4_parent(key, by_parent[key], deadline, bounds["max_missing_rows"])
               for key in sorted(parent_keys)]
    require(sum(row["missing_count"] for row in missing) <= bounds["max_missing_rows"],
            "missing-pose row limit exceeded")
    report = {
        "schema": REPORT_SCHEMA, "contract_id": CONTRACT,
        "action_id": spec["action_id"], "spec_sha256": spec_sha,
        "status": "READ_ONLY_METADATA_COMPLETE",
        "roles": spec["roles"], "d2_roles": spec["d2_roles"],
        "parents": spec["parents"], "timeline_counts": timeline_counts,
        "d2_anchor_rows": d2_rows, "d4_missing_ego_pose": missing,
        "d2_anchor_source": "PINNED_PRODUCTION_TIMELINE_AND_NEAREST_GRID_V3_RECONSTRUCTION",
        "d4_A_pose_timestamp_read": False,
        "server_db_read": True, "map_read": False, "array_read": False,
        "exclusion_file_read": False, "B_access": False,
        "production_tool_sha256": spec["production_tool_sha256"],
    }
    encoded = canonical(report)
    require(time.monotonic() < deadline, "time limit exceeded before output")
    require(len(encoded) <= bounds["max_output_bytes"], "report exceeds output limit")
    return encoded


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--spec-sha256", required=True)
    try:
        args = parser.parse_args(argv)
        spec, bounds = read_spec(args.spec, args.spec_sha256)
        output = run(spec, bounds, args.spec_sha256)
    except (Refused, OSError, sqlite3.Error, ImportError, KeyError, TypeError,
            ValueError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    # Findings are preserved in full, but a caller cannot mistake a non-zero
    # missing-pose census for an ordinary clean completion.
    report = json.loads(output)
    return 3 if any(row["missing_count"] for row in report["d4_missing_ego_pose"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
