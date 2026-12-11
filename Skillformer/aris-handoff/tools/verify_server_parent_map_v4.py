"""Read-only map alignment recheck for one frozen D0 parent.

Version 4 binds the request to a SHA-pinned frozen ``parents.csv``.  Before any
SQLite connection is made, the parent must exist there as D0 and its archive,
city and whole-parent shard count must match.  Thresholds and the content-read
whitelist are unchanged from v3.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import stat
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path

from formal_frozen_parents_v1 import load_frozen_parents

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
DATA_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache"
WORK_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA = re.compile(r"[0-9a-f]{64}")
SIDECARS = ("-journal", "-wal", "-shm")
THRESHOLDS = {"median_m_max": 1.0, "p95_m_max": 3.0, "fraction_within_5m_min": 0.95}
SHIFTS_M = (5.0, 50.0)
SAMPLES = 50
REQUEST_MAX_BYTES = 2 << 20
CITY_TO_LOCATION = {"boston": "us-ma-boston", "las_vegas": "us-nv-las-vegas-strip",
                    "pittsburgh": "us-pa-pittsburgh-hazelwood", "singapore": "sg-one-north"}
REQUEST_KEYS = frozenset({"schema", "contract_id", "parents_csv", "role", "parent_log",
                          "archive", "expected_location", "expected_shard_count",
                          "all_registered_shards_included", "db_files", "map_metadata",
                          "map_file", "samples", "thresholds"})
DB_KEYS = frozenset({"path", "size_bytes", "mtime_ns", "parent_log"})
MAP_KEYS = frozenset({"path", "size_bytes", "mtime_ns", "location", "version", "approved_sha256"})
META_KEYS = frozenset({"path", "sha256"})


class Refused(ValueError):
    """Fail closed without widening the approved read scope."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def canonical_under(path, root, what, exists=True):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path,
            what + " must be absolute and normalized")
    root = os.path.abspath(root)
    require(os.path.commonpath((path, root)) == root, what + " is outside its approved root")
    target = path if exists else os.path.dirname(path)
    require(os.path.realpath(target) == target, what + " path or an ancestor is a symlink")


def identity(path, root, what, expected=None):
    canonical_under(path, root, what)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            what + " must be a regular file with one hard link")
    result = {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
              "ctime_ns": info.st_ctime_ns, "device": info.st_dev, "inode": info.st_ino}
    if expected is not None:
        require(info.st_size == expected["size_bytes"] and info.st_mtime_ns == expected["mtime_ns"],
                what + " size/mtime differs from the approved request")
    return result


def no_sidecars(path):
    found = [suffix for suffix in SIDECARS if os.path.lexists(path + suffix)]
    require(not found, "SQLite sidecar present next to %s: %s" % (path, found))


def validate_log_rows(logs, row, expected_location):
    require(len(logs) == 1 and logs[0][0] == os.path.basename(row["path"])[:-3]
            and logs[0][1] == expected_location, "DB log identity/location differs")
    return logs[0]


def read_shard(row, data_root, expected_location):
    before = identity(row["path"], data_root, "DB", row)
    no_sidecars(row["path"])
    allowed = {("log", "logfile"), ("log", "map_version"), ("ego_pose", "timestamp"),
               ("ego_pose", "x"), ("ego_pose", "y")}

    def authorizer(action, arg1, arg2, dbname, source):
        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ and (arg1, arg2) in allowed and dbname == "main" and source is None:
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY

    connection = sqlite3.connect(Path(row["path"]).as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        connection.execute("PRAGMA temp_store=MEMORY")
        connection.set_authorizer(authorizer)
        logs = connection.execute("SELECT logfile, map_version FROM log LIMIT 2").fetchall()
        log = validate_log_rows(logs, row, expected_location)
        poses = connection.execute("SELECT timestamp, x, y FROM ego_pose").fetchall()
    finally:
        connection.close()
        no_sidecars(row["path"])
        require(identity(row["path"], data_root, "DB", row) == before, "DB changed while it was read")
    require(poses and all(type(t) is int and isinstance(x, (int, float)) and isinstance(y, (int, float))
                          for t, x, y in poses), "ego_pose values are missing or malformed")
    return poses, log


def distance_metrics(tree, points, np, shapely):
    _, values = tree.query_nearest(shapely.points(points), return_distance=True, all_matches=False)
    values = np.asarray(values, dtype=float)
    require(len(values) == len(points) and np.isfinite(values).all(), "distance computation failed")
    return {"median_m": float(np.median(values)), "p95_m": float(np.percentile(values, 95)),
            "max_m": float(values.max()), "fraction_within_5m": float(np.mean(values <= 5.0))}


def passes(values):
    return (values["median_m"] <= THRESHOLDS["median_m_max"]
            and values["p95_m"] <= THRESHOLDS["p95_m_max"]
            and values["fraction_within_5m"] >= THRESHOLDS["fraction_within_5m_min"])


def projected_metre_crs(value, pyproj):
    crs = pyproj.CRS.from_user_input(value)
    require(crs.is_projected and crs.axis_info, "map target CRS must be projected")
    require(all(axis.unit_conversion_factor is not None
                and abs(float(axis.unit_conversion_factor) - 1.0) <= 1e-12
                and str(axis.unit_name).lower() in {"metre", "meter"}
                for axis in crs.axis_info[:2]), "map target CRS axes must use metres")
    return crs


def map_geometry(row, work_root, libs):
    np, pyogrio, pyproj, shapely = libs
    before = identity(row["path"], work_root, "GPKG", row)
    no_sidecars(row["path"])
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        meta = pyogrio.read_dataframe(row["path"], layer="meta", IMMUTABLE="YES")
        projections = meta[meta["key"] == "projectedCoordSystem"]["value"].tolist()
        require(len(projections) == 1, "map meta must contain exactly one projectedCoordSystem")
        target_crs = projected_metre_crs(projections[0], pyproj)
        lines = pyogrio.read_dataframe(row["path"], layer="baseline_paths", columns=[], IMMUTABLE="YES")
    no_sidecars(row["path"])
    require(identity(row["path"], work_root, "GPKG", row) == before, "GPKG changed while it was read")
    source_crs = str(lines.crs)
    lines = lines.to_crs(target_crs)
    require(len(lines) > 0, "baseline_paths is empty")
    return shapely.STRtree(lines.geometry.values), target_crs.to_string(), source_crs, len(lines), np, shapely


def validate_request(data, data_root=DATA_ROOT, work_root=WORK_ROOT):
    require(isinstance(data, dict) and set(data) == REQUEST_KEYS, "request fields differ")
    require(data["schema"] == "skillformer_server_parent_map_request_v4"
            and data["contract_id"] == CONTRACT and data["role"] == "D0",
            "request contract/role differs")
    parent, archive = data["parent_log"], data["archive"]
    require(PARENT.fullmatch(parent or "") and isinstance(archive, str) and archive
            and "/" not in archive and "\\" not in archive, "parent/archive differs")
    frozen = load_frozen_parents(data["parents_csv"], work_root, require)
    registered = frozen.get(parent)
    require(registered is not None, "parent is outside frozen parents.csv")
    require(registered["role"] == "D0", "frozen parent role is not D0")
    require(registered["archive"] == archive, "parent archive differs from frozen parents.csv")
    require(isinstance(data["expected_location"], str) and data["expected_location"]
            and data["all_registered_shards_included"] is True, "location/whole-parent attestation differs")
    require(CITY_TO_LOCATION.get(registered["city"]) == data["expected_location"],
            "parent city/location differs from frozen parents.csv")
    require(data["samples"] == SAMPLES and data["thresholds"] == THRESHOLDS,
            "sample count or thresholds differ")
    rows = data["db_files"]
    require(type(data["expected_shard_count"]) is int and data["expected_shard_count"] > 0
            and isinstance(rows, list) and len(rows) == data["expected_shard_count"],
            "whole-parent shard count differs")
    require(data["expected_shard_count"] == registered["db_shards"],
            "parent shard count differs from frozen parents.csv")
    require([row.get("path") for row in rows] == sorted(row.get("path") for row in rows)
            and len({row.get("path") for row in rows}) == len(rows), "DB rows must be sorted and unique")
    expected_dir = os.path.join(data_root, archive)
    for row in rows:
        require(isinstance(row, dict) and set(row) == DB_KEYS and row["parent_log"] == parent
                and type(row["size_bytes"]) is int and row["size_bytes"] > 0
                and type(row["mtime_ns"]) is int, "DB row differs")
        canonical_under(row["path"], data_root, "DB")
        require(os.path.dirname(row["path"]) == expected_dir
                and os.path.basename(row["path"]).startswith(parent + "_") and row["path"].endswith(".db"),
                "DB path differs from the exact parent/archive")
    map_row, meta = data["map_file"], data["map_metadata"]
    require(isinstance(map_row, dict) and set(map_row) == MAP_KEYS
            and map_row["location"] == data["expected_location"]
            and isinstance(map_row["version"], str) and map_row["version"]
            and valid_sha(map_row["approved_sha256"])
            and type(map_row["size_bytes"]) is int and map_row["size_bytes"] > 0
            and type(map_row["mtime_ns"]) is int, "map row differs")
    require(isinstance(meta, dict) and set(meta) == META_KEYS and valid_sha(meta["sha256"]),
            "map metadata row differs")
    canonical_under(map_row["path"], work_root, "GPKG")
    canonical_under(meta["path"], work_root, "map metadata")
    return data, registered


def run(request_path, request_sha, output, data_root=DATA_ROOT, work_root=WORK_ROOT):
    canonical_under(str(request_path), work_root, "request")
    canonical_under(str(output), work_root, "output", exists=False)
    require(not os.path.lexists(output) and str(output).endswith(".json"), "output must be a new JSON file")
    request_info = os.lstat(request_path)
    require(stat.S_ISREG(request_info.st_mode) and request_info.st_nlink == 1
            and request_info.st_size <= REQUEST_MAX_BYTES, "request identity/size differs")
    raw = Path(request_path).read_bytes()
    require(valid_sha(request_sha) and digest(raw) == request_sha, "request SHA-256 differs")
    request = json.loads(raw)
    require(canonical(request) == raw, "request is not canonical JSON")
    request, registered = validate_request(request, data_root, work_root)
    meta_raw = Path(request["map_metadata"]["path"]).read_bytes()
    require(digest(meta_raw) == request["map_metadata"]["sha256"], "map metadata SHA-256 differs")
    metadata = json.loads(meta_raw)
    map_row, location = request["map_file"], request["expected_location"]
    require(metadata.get(location, {}).get("version") == map_row["version"], "map metadata version differs")
    import numpy as np
    import pyogrio
    import pyproj
    import shapely
    require(pyogrio.__gdal_version__ >= (3, 5, 3), "GDAL >= 3.5.3 is required")
    all_poses, logs, db_identities = [], [], []
    for row in request["db_files"]:
        poses, log = read_shard(row, data_root, location)
        all_poses.extend(poses)
        logs.append({"db": os.path.basename(row["path"]), "logfile": log[0], "map_version": log[1],
                     "ego_poses": len(poses)})
        db_identities.append(identity(row["path"], data_root, "DB", row))
    all_poses.sort(key=lambda row: row[0])
    require(len(all_poses) >= SAMPLES, "too few parent ego poses")
    picks = [all_poses[int(index)] for index in np.linspace(0, len(all_poses) - 1, SAMPLES)]
    tree, projection, source_crs, line_count, np, shapely = map_geometry(
        map_row, work_root, (np, pyogrio, pyproj, shapely))
    xy = np.asarray([(x, y) for _, x, y in picks], dtype=float)
    actual = distance_metrics(tree, xy, np, shapely)
    controls = {"%s_%gm" % (name, shift): distance_metrics(tree, xy + vector * shift, np, shapely)
                for name, vector in (("east", np.array([1.0, 0.0])), ("north", np.array([0.0, 1.0])))
                for shift in SHIFTS_M}
    aligned = passes(actual) and not passes(controls["east_50m"]) and not passes(controls["north_50m"])
    report = {"schema": "skillformer_server_parent_map_report_v4", "contract_id": CONTRACT,
              "role": "D0", "parent_log": request["parent_log"], "archive": request["archive"],
              "city": registered["city"], "parents_csv": request["parents_csv"],
              "request_sha256": request_sha, "db_files": db_identities, "logs": logs,
              "ego_poses": len(all_poses), "samples": SAMPLES,
              "map": {**identity(map_row["path"], work_root, "GPKG", map_row),
                      "location": location, "version": map_row["version"],
                      "approved_sha256": map_row["approved_sha256"],
                      "sha256_recomputed_this_run": False,
                      "sha256_basis": "approved deployment provenance; no extra full-file hash pass"},
              "projection": projection, "projection_unit": "metre", "layer_source_crs": source_crs,
              "baseline_paths": line_count, "thresholds": THRESHOLDS, "actual": actual,
              "controls_shifted": controls, "metrics_rounded_before_decision": False,
              "aligned_by_precommitted_rule": aligned,
              "reads": ["log.logfile/log.map_version (identity gate first)", "ego_pose.timestamp/x/y",
                        "map metadata JSON", "GPKG meta and baseline_paths"],
              "future_target_or_label_read": False, "whole_parent_ego_timeline_read": True,
              "directory_listing": False, "script_sha256": digest(Path(__file__).read_bytes()),
              "environment": {"python": sys.version.split()[0], "sqlite": sqlite3.sqlite_version,
                              "numpy": np.__version__, "pyogrio": pyogrio.__version__,
                              "gdal": pyogrio.__gdal_version_string__, "pyproj": pyproj.__version__,
                              "shapely": shapely.__version__},
              "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
              "use": "engineering map alignment recheck only; not a scientific result or extraction authorization"}
    with open(output, "xb") as handle:
        handle.write(json.dumps(report, sort_keys=True, indent=2, ensure_ascii=True,
                                allow_nan=False).encode("utf-8") + b"\n")
    return report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3, "usage: verify_server_parent_map_v4.py REQUEST REQUEST_SHA256 OUTPUT")
        report = run(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            sqlite3.Error, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"parent_log": report["parent_log"],
                      "aligned_by_precommitted_rule": report["aligned_by_precommitted_rule"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
