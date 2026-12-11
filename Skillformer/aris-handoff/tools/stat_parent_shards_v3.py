"""Metadata-only stat for frozen nuPlan parents and request-pinned maps.

Version 3 adds a SHA-pinned frozen ``parents.csv`` gate.  Every requested
parent's role, archive, city and complete shard count are checked against that
table before any DB/map identity is touched.  The tool still performs only
``realpath``/``lstat`` and never opens DB or GPKG content.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

from formal_frozen_parents_v1 import load_frozen_parents

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
DATA_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"
WORK_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA = re.compile(r"[0-9a-f]{64}")
REQUEST_MAX_BYTES = 16 << 20
REQUEST_KEYS = frozenset({"schema", "contract_id", "parents_csv", "parents", "map_files"})
PARENT_KEYS = frozenset({"role", "parent_log", "archive", "city", "expected_shard_count",
                         "expected_total_size_bytes", "db_files"})
DB_KEYS = frozenset({"path", "expected_size_bytes"})
MAP_KEYS = frozenset({"location", "version", "path", "expected_size_bytes", "approved_sha256"})


class Refused(ValueError):
    """Fail closed without opening any DB or map content."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def canonical_under(path, root, what):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path,
            what + " must be absolute and normalized")
    root = os.path.abspath(root)
    require(os.path.commonpath((path, root)) == root, what + " is outside its approved root")
    require(os.path.realpath(path) == path, what + " path or an ancestor is a symlink")


def identity(path, root, what, expected_size):
    canonical_under(path, root, what)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode), what + " is not a regular file")
    require(info.st_nlink == 1, what + " must have exactly one hard link")
    require(info.st_size == expected_size, what + " size differs from the pinned historical size")
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
            "ctime_ns": info.st_ctime_ns, "device": info.st_dev, "inode": info.st_ino,
            "hard_links": info.st_nlink, "regular_file": True, "symlink": False}


def load_request(path, expected_sha, work_root):
    require(isinstance(expected_sha, str) and SHA.fullmatch(expected_sha), "invalid request SHA-256")
    canonical_under(path, work_root, "request")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            "request must be a single-link regular file")
    require(info.st_size <= REQUEST_MAX_BYTES, "request exceeds its size limit")
    raw = Path(path).read_bytes()
    require(digest(raw) == expected_sha, "request SHA-256 differs")
    request = json.loads(raw)
    require(canonical(request) == raw, "request is not canonical JSON")
    return request


def validate_request(data, data_root=DATA_ROOT, work_root=WORK_ROOT):
    require(isinstance(data, dict) and set(data) == REQUEST_KEYS, "request fields differ")
    require(data["schema"] == "skillformer_parent_shard_stat_request_v3"
            and data["contract_id"] == CONTRACT, "request schema/contract differs")
    frozen = load_frozen_parents(data["parents_csv"], work_root, require)
    parents = data["parents"]
    require(isinstance(parents, list) and parents, "at least one parent is required")
    require([row.get("parent_log") for row in parents]
            == sorted(row.get("parent_log") for row in parents), "parents must be sorted")
    require(len({row.get("parent_log") for row in parents}) == len(parents), "parents are duplicated")
    all_paths = []
    for row in parents:
        require(isinstance(row, dict) and set(row) == PARENT_KEYS, "parent fields differ")
        parent, archive = row["parent_log"], row["archive"]
        require(row["role"] in {"D0", "V0", "A"} and PARENT.fullmatch(parent or ""),
                "parent role/name is invalid or B")
        registered = frozen.get(parent)
        require(registered is not None, "parent is outside frozen parents.csv")
        require(registered["role"] == row["role"], "parent role differs from frozen parents.csv")
        require(registered["archive"] == archive, "parent archive differs from frozen parents.csv")
        require(registered["city"] == row["city"], "parent city differs from frozen parents.csv")
        require(isinstance(archive, str) and archive and "/" not in archive and "\\" not in archive,
                "archive is invalid")
        require(isinstance(row["city"], str) and row["city"], "city is missing")
        files = row["db_files"]
        require(type(row["expected_shard_count"]) is int and row["expected_shard_count"] > 0
                and isinstance(files, list) and len(files) == row["expected_shard_count"],
                "whole-parent shard count differs")
        require(row["expected_shard_count"] == registered["db_shards"],
                "parent shard count differs from frozen parents.csv")
        require([item.get("path") for item in files] == sorted(item.get("path") for item in files)
                and len({item.get("path") for item in files}) == len(files),
                "DB paths must be sorted and unique")
        expected_dir = os.path.join(data_root, "data", "cache", archive)
        for item in files:
            require(isinstance(item, dict) and set(item) == DB_KEYS
                    and type(item["expected_size_bytes"]) is int and item["expected_size_bytes"] > 0,
                    "DB row differs")
            path = item["path"]
            require(os.path.dirname(path) == expected_dir
                    and os.path.basename(path).startswith(parent + "_") and path.endswith(".db"),
                    "DB path differs from the exact parent/archive")
            all_paths.append(path)
        expected_total = sum(item["expected_size_bytes"] for item in files)
        require(type(row["expected_total_size_bytes"]) is int
                and row["expected_total_size_bytes"] == expected_total,
                "parent historical total differs from its pinned files")
    require(len(set(all_paths)) == len(all_paths), "a DB path appears in more than one parent")
    maps = data["map_files"]
    require(isinstance(maps, list) and maps
            and [row.get("location") for row in maps] == sorted(row.get("location") for row in maps)
            and len({row.get("location") for row in maps}) == len(maps),
            "map rows must be nonempty, sorted and unique")
    for row in maps:
        require(isinstance(row, dict) and set(row) == MAP_KEYS
                and isinstance(row["location"], str) and row["location"]
                and isinstance(row["version"], str) and row["version"]
                and type(row["expected_size_bytes"]) is int and row["expected_size_bytes"] > 0
                and isinstance(row["approved_sha256"], str) and SHA.fullmatch(row["approved_sha256"]),
                "map row differs")
        require(row["path"].endswith(".gpkg"), "map path must end in .gpkg")
        require(os.path.commonpath((row["path"], os.path.join(work_root, "maps")))
                == os.path.join(work_root, "maps"), "map path is outside the approved maps root")
    return data


def collect(request, data_root=DATA_ROOT, work_root=WORK_ROOT):
    request = validate_request(request, data_root, work_root)
    parents = []
    for row in request["parents"]:
        files = [identity(item["path"], data_root, "DB", item["expected_size_bytes"])
                 for item in row["db_files"]]
        parents.append({"role": row["role"], "parent_log": row["parent_log"],
                        "archive": row["archive"], "city": row["city"],
                        "shard_count": len(files),
                        "total_size_bytes": sum(item["size_bytes"] for item in files),
                        "db_files": files})
    maps = [{**identity(row["path"], work_root, "GPKG", row["expected_size_bytes"]),
             "location": row["location"], "version": row["version"],
             "approved_sha256": row["approved_sha256"],
             "sha256_recomputed_this_run": False}
            for row in request["map_files"]]
    return {"schema": "skillformer_parent_shard_stat_report_v3", "contract_id": CONTRACT,
            "parents_csv": request["parents_csv"], "parents": parents, "map_files": maps,
            "db_file_count": sum(row["shard_count"] for row in parents),
            "db_total_size_bytes": sum(row["total_size_bytes"] for row in parents),
            "data_opened": False, "map_content_opened": False, "directory_listed": False,
            "scope": "metadata-only os.lstat and os.path.realpath of request-pinned paths"}


def run(request_path, request_sha, data_root=DATA_ROOT, work_root=WORK_ROOT):
    request = load_request(str(request_path), request_sha, work_root)
    report = collect(request, data_root, work_root)
    report["request_sha256"] = request_sha
    report["script_sha256"] = digest(Path(__file__).read_bytes())
    return report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 2, "usage: stat_parent_shards_v3.py REQUEST REQUEST_SHA256")
        report = run(argv[0], argv[1])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
