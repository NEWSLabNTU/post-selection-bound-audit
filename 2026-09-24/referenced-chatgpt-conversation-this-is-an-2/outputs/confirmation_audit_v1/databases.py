"""SQLite schema and recording inspection. Always mode=ro; no SDK imports."""
from collections import defaultdict
from contextlib import closing
from pathlib import Path
import os
import sqlite3

from .common import recording, token


def discover(roots, max_depth=7):
    paths, reports = set(), []
    for root in roots:
        p = Path(root).expanduser().resolve()
        report = {"root": str(p), "exists": p.exists(), "database_files": 0,
                  "walk_errors": [], "depth_limit": max_depth,
                  "depth_pruned_directories": []}
        if p.is_file() and p.suffix == ".db":
            found = {p}
        elif p.is_dir():
            found = set()
            def error(exc):
                report["walk_errors"].append(str(exc))
            for folder, dirs, files in os.walk(str(p), followlinks=False, onerror=error):
                depth = len(Path(folder).relative_to(p).parts)
                dirs[:] = sorted(d for d in dirs if d not in {
                    ".git", "envs", "miniconda3", "conda-pkgs", "sensor_blobs",
                    "maps", "node_modules", "__pycache__"})
                if depth >= max_depth and dirs:
                    report["depth_pruned_directories"].extend(str(Path(folder) / d) for d in dirs)
                    dirs[:] = []
                found.update((Path(folder) / f).resolve() for f in files if f.endswith(".db"))
        else:
            found = set()
        report["database_files"] = len(found)
        paths.update(found)
        reports.append(report)
    return sorted(paths), reports


def connect(path):
    db = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    db.execute("PRAGMA query_only=ON")
    return db


def columns(db, table):
    # table names are internal literals, never supplied by the user.
    if table not in {"log", "lidar_pc", "scenario_tag", "scene"}:
        raise ValueError("Unexpected table")
    return {r[1] for r in db.execute('PRAGMA table_info("' + table + '")')}


def inspect(path, wanted_tokens, scenario_types):
    p = Path(path)
    before = (p.stat().st_size, p.stat().st_mtime_ns)
    result = {"path": str(p), "bytes": before[0], "mtime_ns": before[1],
              "database_content_hash": None, "status": "read"}
    matches = {}
    try:
        with closing(connect(p)) as db:
            lc = columns(db, "log")
            if not {"logfile", "token"}.issubset(lc):
                raise ValueError("Missing nuPlan log schema")
            fields = [x for x in ("token", "logfile", "location", "map_version") if x in lc]
            rows = db.execute("SELECT " + ",".join(fields) + " FROM log").fetchall()
            if len(rows) != 1:
                raise ValueError("Expected one log row; found " + str(len(rows)))
            log = dict(zip(fields, rows[0]))
            result.update(recording=recording(log["logfile"]), logfile=str(log["logfile"]),
                          log_token=token(log["token"]), location=log.get("location"),
                          map_version=log.get("map_version"))
            pc = columns(db, "lidar_pc")
            if not {"token", "timestamp"}.issubset(pc):
                raise ValueError("Missing nuPlan lidar_pc token/timestamp schema")
            result["timestamp_range_us"] = list(db.execute(
                "SELECT MIN(timestamp), MAX(timestamp) FROM lidar_pc").fetchone())
            # Map existing cache tokens, not future trajectories. Scenario seed
            # timestamp and saved extraction anchor may differ by ~3 seconds.
            wanted = sorted(wanted_tokens)
            for start in range(0, len(wanted), 400):
                batch = wanted[start:start + 400]
                marks = ",".join("?" for _ in batch)
                for key, stamp in db.execute(
                        "SELECT token,timestamp FROM lidar_pc WHERE token IN (" + marks + ")",
                        [bytes.fromhex(x) for x in batch]):
                    matches[token(key)] = {"recording": result["recording"],
                                           "seed_timestamp_us": int(stamp)}
            tc = columns(db, "scenario_tag")
            result["scenario_tag_counts"] = {}
            result["original_type_distinct_tokens"] = None
            if {"type", "lidar_pc_token"}.issubset(tc):
                result["scenario_tag_counts"] = dict(db.execute(
                    "SELECT type,COUNT(DISTINCT lidar_pc_token) FROM scenario_tag GROUP BY type"))
                marks = ",".join("?" for _ in scenario_types)
                result["original_type_distinct_tokens"] = db.execute(
                    "SELECT COUNT(DISTINCT lidar_pc_token) FROM scenario_tag WHERE type IN (" +
                    marks + ")", scenario_types).fetchone()[0] if scenario_types else 0
            sc = columns(db, "scene")
            result["mission_goal_null_counts"] = None
            if "goal_ego_pose_token" in sc:
                result["mission_goal_null_counts"] = dict(zip(
                    ("scene_rows", "null_goal_rows"), db.execute(
                        "SELECT COUNT(*),SUM(goal_ego_pose_token IS NULL) FROM scene").fetchone()))
            result["eligibility_status"] = "metadata_only_not_builder_or_history_verified"
    except Exception as exc:
        result.update(status="unreadable_or_not_nuplan", error=type(exc).__name__ + ": " + str(exc))
        matches = {}
    after = (p.stat().st_size, p.stat().st_mtime_ns)
    result["input_size_mtime_unchanged"] = before == after
    if before != after:
        raise ValueError("DB changed during read-only audit: " + str(p))
    return result, matches


def merge_token_map(mapping, found):
    for key, row in found.items():
        if key in mapping and mapping[key]["recording"] != row["recording"]:
            raise ValueError("Scenario token maps to multiple recordings: " + key)
        mapping[key] = row


def classify(inventory, old_groups, observed_groups, mini_groups, history_complete=False):
    grouped = defaultdict(list)
    for item in inventory:
        if item["status"] == "read":
            grouped[item["recording"]].append(item)
    result = []
    for group, items in sorted(grouped.items()):
        reasons = []
        if group in old_groups:
            reasons.append("old_diagnostic_recording")
        if group in observed_groups:
            reasons.append("current_or_prior_observed_cache")
        if group in mini_groups:
            reasons.append("known_mini_recording_excluded_conservatively")
        result.append({"recording": group, "paths": [x["path"] for x in items],
                       "database_files": len(items),
                       "log_tokens": sorted({x["log_token"] for x in items}),
                       "locations": sorted({str(x["location"]) for x in items}),
                       "original_type_tags_per_file": [x["original_type_distinct_tokens"] for x in items],
                       "independent_of_old_diagnostics": group not in old_groups,
                       "independent_of_inspected_mini": group not in mini_groups,
                       "candidate": not reasons, "exclusion_reasons": reasons,
                       "historical_training_exposure": "unknown" if not history_complete else "requires_manifest_comparison",
                       "eligible_scenes_verified": False})
    return result
