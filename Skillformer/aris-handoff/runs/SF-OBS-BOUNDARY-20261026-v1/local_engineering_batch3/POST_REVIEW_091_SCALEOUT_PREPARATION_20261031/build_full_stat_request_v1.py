"""Build the fixed 3,295-shard metadata-only stat request from saved evidence.

This local preparation tool never touches a server or a nuPlan database.  It
accepts only the four SHA-pinned timeline captures, the frozen run03 parent
table, and the already-recorded four-map identity report.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import posixpath
import sys
from collections import Counter
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
ALLOWED_ROLES = {"D0", "V0", "A"}
EXPECTED_ROLE_COUNTS = {"D0": 174, "V0": 133, "A": 45}
EXPECTED_PARENT_COUNT = 352
EXPECTED_SHARD_COUNT = 3295
EXPECTED_CAPTURE_COUNT = 489
REQUEST_MAX_BYTES = 16 << 20
PARENTS_SHA256 = "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca"
MAP_VERIFY_SHA256 = "6d153b1032fd603884385a137c4e53f949f8818a7dfa617812ef5059f9efa30d"
CAPTURES = (
    ("preflight/timeline_full_run01_b1of4/stdout.json",
     "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67"),
    ("preflight/timeline_full_run01_b2of4/stdout.json",
     "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba"),
    ("preflight/timeline_full_run01_b3of4/stdout.json",
     "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da"),
    ("preflight/timeline_full_run01_b4of4/stdout.json",
     "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8"),
)
PARENTS_REL = "roles/role_allocation_run03/parents.csv"
MAP_VERIFY_REL = "mini_compat/MAP_VERIFY_20261029.json"
REMOTE_DATA_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"
REMOTE_WORK_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_PARENTS = (REMOTE_WORK_ROOT +
                  "/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
                  "roles/role_allocation_run03/parents.csv")
HEADER = ("role", "recording_id", "vehicle_day", "city", "pool", "archive",
          "db_shards", "frames", "grid_points", "valid_anchors_provisional",
          "metadata_verified")


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def read_pinned(path, expected_sha):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "missing or symlink source: " + str(path))
    raw = path.read_bytes()
    require(digest(raw) == expected_sha, "source SHA-256 differs: " + str(path))
    return raw


def load_parents(run_root):
    path = run_root / PARENTS_REL
    raw = read_pinned(path, PARENTS_SHA256)
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
    require(tuple(reader.fieldnames or ()) == HEADER, "parents.csv header differs")
    rows = {}
    for row in reader:
        require(set(row) == set(HEADER) and row["recording_id"] not in rows,
                "parents.csv row fields or uniqueness differ")
        require(row["metadata_verified"] == "True", "unverified frozen parent")
        for name in ("db_shards", "frames", "grid_points", "valid_anchors_provisional"):
            require(row[name].isdigit() and int(row[name]) > 0,
                    "parents.csv numeric field differs: " + name)
        rows[row["recording_id"]] = {**row, "db_shards": int(row["db_shards"]),
                                      "frames": int(row["frames"]),
                                      "grid_points": int(row["grid_points"]),
                                      "valid_anchors_provisional":
                                          int(row["valid_anchors_provisional"])}
    require(len(rows) == 443, "frozen parent count differs")
    require(Counter(row["role"] for row in rows.values()) ==
            Counter({"D0": 174, "V0": 133, "A": 45, "B": 91}),
            "frozen role counts differ")
    return rows, path


def load_captures(run_root):
    recordings = {}
    sources = []
    for relative, expected_sha in CAPTURES:
        path = run_root / relative
        raw = read_pinned(path, expected_sha)
        value = json.loads(raw)
        require(value.get("schema") == "skillformer_nuplan_timeline_probe_v2"
                and value.get("contract_id") == CONTRACT and value.get("stage") == "full",
                "capture schema/contract/stage differs")
        rows = value.get("recordings")
        require(isinstance(rows, list) and len(rows) == len(value.get("selected_recordings", [])),
                "capture recording list differs")
        for row in rows:
            parent = row.get("recording_id")
            require(isinstance(parent, str) and parent and parent not in recordings,
                    "capture parent is missing or duplicated")
            recordings[parent] = row
        sources.append({"path": str(path), "sha256": expected_sha,
                        "recordings": len(rows), "bytes": len(raw)})
    require(len(recordings) == EXPECTED_CAPTURE_COUNT, "combined capture count differs")
    return recordings, sources


def build_parent_rows(frozen, captures):
    rows, all_paths = [], set()
    role_counts, city_counts = Counter(), Counter()
    for parent in sorted(frozen):
        frozen_row = frozen[parent]
        if frozen_row["role"] not in ALLOWED_ROLES:
            continue
        source = captures.get(parent)
        require(isinstance(source, dict), "frozen D0/V0/A parent missing from captures")
        require(source.get("archive") == frozen_row["archive"]
                and source.get("city") == frozen_row["city"],
                "capture archive/city differs from frozen table")
        metadata = source.get("metadata_check", {})
        require(metadata.get("metadata_verified") is True,
                "capture metadata is not verified for frozen parent")
        shards = source.get("shards")
        require(isinstance(shards, list) and len(shards) == frozen_row["db_shards"],
                "capture shard count differs from frozen table")
        db_files = []
        for shard in shards:
            member = shard.get("member_path")
            size = shard.get("size_bytes")
            prefix = "data/cache/%s/%s_" % (frozen_row["archive"], parent)
            require(isinstance(member, str) and member.startswith(prefix) and member.endswith(".db")
                    and posixpath.normpath(member) == member and not member.startswith("/")
                    and type(size) is int and size > 0, "capture shard identity differs")
            remote_path = posixpath.join(REMOTE_DATA_ROOT, member)
            require(remote_path not in all_paths, "DB path is duplicated across captures")
            all_paths.add(remote_path)
            db_files.append({"path": remote_path, "expected_size_bytes": size})
        db_files.sort(key=lambda item: item["path"])
        rows.append({"role": frozen_row["role"], "parent_log": parent,
                     "archive": frozen_row["archive"], "city": frozen_row["city"],
                     "expected_shard_count": len(db_files),
                     "expected_total_size_bytes":
                         sum(item["expected_size_bytes"] for item in db_files),
                     "db_files": db_files})
        role_counts[frozen_row["role"]] += 1
        city_counts[frozen_row["city"]] += 1
    require(len(rows) == EXPECTED_PARENT_COUNT and len(all_paths) == EXPECTED_SHARD_COUNT,
            "selected parent or shard count differs")
    require(dict(role_counts) == EXPECTED_ROLE_COUNTS, "selected role counts differ")
    return rows, role_counts, city_counts


def build_map_rows(run_root):
    path = run_root / MAP_VERIFY_REL
    raw = read_pinned(path, MAP_VERIFY_SHA256)
    value = json.loads(raw)
    maps = value.get("maps", {}).get("maps", {})
    locations = {"sg-one-north", "us-ma-boston", "us-nv-las-vegas-strip",
                 "us-pa-pittsburgh-hazelwood"}
    require(set(maps) == locations, "map identity source locations differ")
    rows = []
    for location in sorted(locations):
        item = maps[location]
        version, size, sha = item.get("version"), item.get("size_bytes"), item.get("sha256")
        require(isinstance(version, str) and version and type(size) is int and size > 0
                and isinstance(sha, str) and len(sha) == 64,
                "map identity source fields differ")
        rows.append({"location": location, "version": version,
                     "path": "%s/maps/%s/%s/map.gpkg" %
                             (REMOTE_WORK_ROOT, location, version),
                     "expected_size_bytes": size, "approved_sha256": sha})
    return rows, {"path": str(path), "sha256": MAP_VERIFY_SHA256, "bytes": len(raw)}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    require(len(argv) == 3, "usage: build_full_stat_request_v1.py RUN_ROOT OUTPUT AUDIT")
    run_root, output, audit = Path(argv[0]).resolve(), Path(argv[1]), Path(argv[2])
    require(run_root.is_dir() and output.is_absolute() and audit.is_absolute(),
            "run root/output/audit paths differ")
    require(output.parent.is_dir() and audit.parent == output.parent
            and not os.path.lexists(output) and not os.path.lexists(audit),
            "outputs must be new files in one existing directory")
    frozen, parents_path = load_parents(run_root)
    captures, capture_sources = load_captures(run_root)
    parents, role_counts, city_counts = build_parent_rows(frozen, captures)
    maps, map_source = build_map_rows(run_root)
    request = {"schema": "skillformer_parent_shard_stat_request_v3",
               "contract_id": CONTRACT,
               "parents_csv": {"path": REMOTE_PARENTS, "sha256": PARENTS_SHA256},
               "parents": parents, "map_files": maps}
    request_raw = canonical(request)
    require(len(request_raw) <= REQUEST_MAX_BYTES, "request exceeds stat tool limit")
    with open(output, "xb") as handle:
        handle.write(request_raw)
    request_sha = digest(request_raw)
    audit_value = {
        "schema": "skillformer_full_stat_request_build_audit_v1",
        "contract_id": CONTRACT,
        "status": "PASS_LOCAL_BUILD_ONLY_NOT_EXECUTION_AUTHORIZATION",
        "builder_sha256": digest(Path(__file__).read_bytes()),
        "request": {"path": str(output), "sha256": request_sha,
                    "bytes": len(request_raw), "canonical": True},
        "sources": {"parents_csv": {"path": str(parents_path), "sha256": PARENTS_SHA256},
                    "captures": capture_sources, "map_verify": map_source},
        "counts": {"all_frozen_parents": len(frozen), "selected_parents": len(parents),
                   "selected_roles": dict(sorted(role_counts.items())),
                   "selected_cities": dict(sorted(city_counts.items())),
                   "db_files": sum(row["expected_shard_count"] for row in parents),
                   "map_files": len(maps),
                   "historical_db_bytes":
                       sum(row["expected_total_size_bytes"] for row in parents),
                   "historical_map_bytes": sum(row["expected_size_bytes"] for row in maps)},
        "B_included": False,
        "server_contact": False,
        "db_or_map_content_read": False,
    }
    with open(audit, "xb") as handle:
        handle.write(canonical(audit_value))
    print(json.dumps({"request_sha256": request_sha, **audit_value["counts"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        raise SystemExit(2)
