"""Create or mutate bounded synthetic fixtures for the K pre-tool shell tests."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT_D0 = "2021.01.01.00.00.00_veh-1"
PARENT_V0 = "2021.01.02.00.00.00_veh-2"
PARENT_A = "2021.01.03.00.00.00_veh-3"
PARENT_B = "2021.01.04.00.00.00_veh-4"
T0 = 1_700_000_000_000_000


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_bytes(canonical(value))
    return sha(path.read_bytes())


def record_id(parent, anchor):
    return sha(canonical({"parent_log": parent,
                          "anchor_timestamp_us": anchor}) + b"\n")


def make_db(path, parent, missing):
    connection = sqlite3.connect(str(path))
    try:
        connection.executescript(
            "CREATE TABLE log(logfile TEXT);"
            "CREATE TABLE ego_pose(token BLOB PRIMARY KEY);"
            "CREATE TABLE lidar_pc(token BLOB PRIMARY KEY, timestamp INTEGER, ego_pose_token BLOB);"
        )
        connection.execute("INSERT INTO log(logfile) VALUES (?)", (parent,))
        connection.execute("INSERT INTO ego_pose(token) VALUES (?)", (bytes.fromhex("11" * 16),))
        connection.execute("INSERT INTO lidar_pc VALUES (?,?,?)",
                           (bytes.fromhex("22" * 16), T0, bytes.fromhex("11" * 16)))
        if missing:
            connection.execute("INSERT INTO lidar_pc VALUES (?,?,?)",
                               (bytes.fromhex("33" * 16), T0 + 50_000,
                                bytes.fromhex("44" * 16)))
            connection.execute("INSERT INTO lidar_pc VALUES (?,?,?)",
                               (bytes.fromhex("55" * 16), T0 + 100_000, None))
        connection.commit()
    finally:
        connection.close()


def db_spec(path, parent, action_id):
    stat = path.stat()
    return {
        "schema": "skillformer_missing_ego_pose_count_action_v1",
        "contract_id": CONTRACT,
        "action_id": action_id,
        "parents": [{
            "role": "A", "parent_log": parent,
            "shards": [{"path": str(path), "size_bytes": stat.st_size,
                        "mtime_ns": stat.st_mtime_ns}],
        }],
        "limits": {
            "max_seconds": 30, "max_shards": 4, "max_rows": 100,
            "max_db_bytes": 1 << 20, "max_output_bytes": 1 << 20,
            "sqlite_progress_ops": 10_000_000,
        },
    }


def anchor_inventory(rule, rows):
    return {"schema": "skillformer_anchor_rule_inventory_v1",
            "contract_id": CONTRACT, "rule": rule,
            "roles": ["D0", "V0"],
            "parents": [
                {"role": "D0", "parent_log": PARENT_D0},
                {"role": "V0", "parent_log": PARENT_V0},
            ],
            "rows": rows}


def anchor_row(role, parent, grid, anchor, eligible=True, reason=None):
    return {"role": role, "parent_log": parent,
            "grid_timestamp_us": grid, "anchor_timestamp_us": anchor,
            "eligible": eligible, "reason": reason}


def comparison_spec(proxy, full, action_id):
    return {
        "schema": "skillformer_anchor_rule_comparison_action_v1",
        "contract_id": CONTRACT, "action_id": action_id,
        "roles": ["D0", "V0"],
        "proxy_inventory": {"path": str(proxy), "sha256": sha(proxy.read_bytes())},
        "full_inventory": {"path": str(full), "sha256": sha(full.read_bytes())},
        "limits": {"max_seconds": 30, "max_input_bytes": 1 << 20,
                   "max_rows": 100, "max_output_bytes": 1 << 20},
    }


def exclusion(parent, rows):
    return {"parent_log": parent, "exclusions": rows,
            "A_future_validity": "NOT_APPLICABLE"}


def exclusion_row(parent, grid, reason):
    return {"parent_log": parent, "grid_timestamp_us": grid,
            "reason": reason}


def exclusion_spec(d0, v0):
    return {
        "schema": "skillformer_exclusion_reason_counts_action_v1",
        "contract_id": CONTRACT, "action_id": "synthetic-exclusion-counts",
        "roles": [
            {"role": "D0", "parents": [{"parent_log": PARENT_D0,
              "path": str(d0), "sha256": sha(d0.read_bytes())}]},
            {"role": "V0", "parents": [{"parent_log": PARENT_V0,
              "path": str(v0), "sha256": sha(v0.read_bytes())}]},
        ],
        "limits": {"max_seconds": 30, "max_files": 4,
                   "max_input_bytes": 1 << 20, "max_rows": 100,
                   "max_output_bytes": 1 << 20},
    }


def batch_guard_spec(source, *, parents=None,
                     expiry="2026-11-02T01:50:00+08:00"):
    return {
        "schema": "skillformer_batch_source_guard_action_v1",
        "contract_id": CONTRACT,
        "action_id": "synthetic-batch-source-guard",
        "batch_sources_path": str(source),
        "role": "D0",
        "parent_logs": sorted(parents or [PARENT_D0]),
        "cutoff": "2026-11-02T01:00:00+08:00",
        "policy_expires_at": expiry,
        "limits": {"max_seconds": 30, "max_batch_sources_bytes": 1 << 20,
                   "max_parents": 100, "max_output_bytes": 1 << 20},
    }


def timeline_record(parent):
    log = {"vehicle_name": "3", "date": "2021.01.03",
           "timestamp": "00.00.00", "logfile": parent,
           "location": "boston", "map_version": "us-ma-boston.gpkg"}
    checks = {
        "logfiles": [parent], "locations": ["boston"],
        "map_names": ["us-ma-boston"], "vehicle_names": ["3"],
        "every_shard_has_one_log_row": True,
        "logfile_matches_recording": True,
        "location_matches_city": True,
        "map_matches_city": True,
        "vehicle_matches_recording": True,
        "metadata_verified": True,
    }
    return {
        "recording_id": parent, "city": "boston",
        "shards": [{"log_rows": 1, "log": log}],
        "metadata_check": checks,
        "timeline": {
            "status": "ok",
            "rule": {"history_us": 2_000_000, "future_us": 3_000_000,
                     "stride_us": 5_000_000, "max_gap_us": 150_000},
            "segment_bounds": [[T0, T0 + 8_000_000]],
            "segments": 1, "first_frame_us": T0,
            "last_frame_us": T0 + 8_000_000,
            "origin_us": T0 + 2_000_000,
            "valid_k_ranges": [[0, 0]], "grid_points": 1,
            "valid_anchors": 1, "invalid_anchors": 0,
        },
    }


def create(root, repo):
    root.mkdir(parents=True, exist_ok=False)
    good_db, missing_db = root / "good.db", root / "missing.db"
    make_db(good_db, PARENT_A, False)
    make_db(missing_db, PARENT_A, True)
    write_json(root / "missing_clear_spec.json",
               db_spec(good_db, PARENT_A, "synthetic-missing-clear"))
    write_json(root / "missing_found_spec.json",
               db_spec(missing_db, PARENT_A, "synthetic-missing-found"))

    rows = [anchor_row("D0", PARENT_D0, T0, T0 + 10_000),
            anchor_row("V0", PARENT_V0, T0 + 5_000_000, T0 + 5_010_000)]
    proxy = root / "proxy_inventory.json"
    full_match = root / "full_match_inventory.json"
    full_diff = root / "full_diff_inventory.json"
    write_json(proxy, anchor_inventory("LIDAR_PROXY", rows))
    write_json(full_match, anchor_inventory("FULL_TIME_RULE", rows))
    changed = [dict(row) for row in rows]
    changed[0] = dict(changed[0], eligible=False, reason="pose_gap")
    write_json(full_diff, anchor_inventory("FULL_TIME_RULE", changed))
    write_json(root / "anchor_match_spec.json",
               comparison_spec(proxy, full_match, "synthetic-anchor-match"))
    write_json(root / "anchor_diff_spec.json",
               comparison_spec(proxy, full_diff, "synthetic-anchor-diff"))

    d0 = root / "d0_exclusions.json"
    v0 = root / "v0_exclusions.json"
    write_json(d0, exclusion(PARENT_D0, [
        exclusion_row(PARENT_D0, T0, "pose_gap"),
        exclusion_row(PARENT_D0, T0 + 5_000_000, "pose_gap"),
    ]))
    write_json(v0, exclusion(PARENT_V0, [
        exclusion_row(PARENT_V0, T0, "missing_history"),
    ]))
    write_json(root / "exclusion_spec.json", exclusion_spec(d0, v0))

    batch_source = root / "batch_sources.synthetic"
    batch_source.write_bytes(b"synthetic batch sources fixture\n")
    write_json(root / "batch_guard_spec.json", batch_guard_spec(batch_source))

    timeline_path = root / "full_timeline.json"
    timeline_payload = {
        "schema": "skillformer_nuplan_timeline_probe_v2",
        "contract_id": CONTRACT,
        "recordings": [{"recording_id": PARENT_B, "poison": "skip-body"},
                       timeline_record(PARENT_A)],
    }
    write_json(timeline_path, timeline_payload)
    filter_path = (repo / "aris-handoff" / "tools" /
                   "formal_a_lidar_filter_v4.py").resolve()
    rule_path = (repo / "aris-handoff" / "runs" /
                 "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
                 "POST_20261101_K_A4_LOCAL_PREP" /
                 "A_LIDAR_FILTER_MATCHING_RULE_V3.md").resolve()
    binding_path = root / "k_filter_binding.json"
    binding = {
        "schema": "skillformer_k_a_lidar_filter_binding_v3",
        "contract_id": CONTRACT,
        "source_manifest_sha256": "1" * 64,
        "a_parent_logs": [PARENT_A],
        "filter_tool": {"path": str(filter_path),
                        "sha256": sha(filter_path.read_bytes())},
        "matching_rule": {"path": str(rule_path),
                          "sha256": sha(rule_path.read_bytes())},
        "timeline_payloads": [{"path": str(timeline_path),
                               "sha256": sha(timeline_path.read_bytes())}],
        "limits": {"max_timeline_files": 4,
                   "max_timeline_file_bytes": 1 << 20,
                   "max_timeline_records": 100},
    }
    write_json(binding_path, binding)
    rows_a = [
        {"parent_log": PARENT_A, "anchor_timestamp_us": T0 + 2_000_000,
         "record_id": record_id(PARENT_A, T0 + 2_000_000)},
        {"parent_log": PARENT_A, "anchor_timestamp_us": T0 + 7_000_000,
         "record_id": record_id(PARENT_A, T0 + 7_000_000)},
    ]
    k_spec = {
        "schema": "skillformer_k_filter_synthetic_action_v1",
        "contract_id": CONTRACT,
        "a_manifest_sha256": "1" * 64,
        "a_parent_logs": [PARENT_A],
        "a_filter_binding": {"path": str(binding_path),
                             "sha256": sha(binding_path.read_bytes())},
        "parents": [{"parent_log": PARENT_A, "rows": rows_a}],
        "max_seconds": 30, "max_output_bytes": 1 << 20,
    }
    write_json(root / "k_synthetic_spec.json", k_spec)


def mutate(root, case):
    if case == "anchor_add_A_role":
        source = json.loads((root / "anchor_match_spec.json").read_bytes())
        source["roles"] = ["A", "D0", "V0"]
        write_json(root / "anchor_fault_spec.json", source)
    elif case == "exclusion_A_role":
        source = json.loads((root / "exclusion_spec.json").read_bytes())
        source["roles"][0]["role"] = "A"
        write_json(root / "exclusion_fault_spec.json", source)
    elif case == "k_duplicate_grid":
        source = json.loads((root / "k_synthetic_spec.json").read_bytes())
        row = source["parents"][0]["rows"][0]
        anchor = row["anchor_timestamp_us"] + 1
        source["parents"][0]["rows"].append({
            "parent_log": PARENT_A, "anchor_timestamp_us": anchor,
            "record_id": record_id(PARENT_A, anchor),
        })
        write_json(root / "k_fault_spec.json", source)
    elif case == "k_timeline_sha":
        binding = json.loads((root / "k_filter_binding.json").read_bytes())
        binding["timeline_payloads"][0]["sha256"] = "0" * 64
        faulty = root / "k_filter_binding_fault.json"
        write_json(faulty, binding)
        source = json.loads((root / "k_synthetic_spec.json").read_bytes())
        source["a_filter_binding"] = {"path": str(faulty),
                                      "sha256": sha(faulty.read_bytes())}
        write_json(root / "k_timeline_fault_spec.json", source)
    elif case == "batch_forbidden_parent":
        source_path = root / "batch_sources.synthetic"
        write_json(root / "batch_guard_parent_fault_spec.json", batch_guard_spec(
            source_path,
            parents=[PARENT_D0, "2021.05.14.00.01.18_veh-30"]))
    elif case == "batch_short_expiry":
        source_path = root / "batch_sources.synthetic"
        write_json(root / "batch_guard_expiry_fault_spec.json", batch_guard_spec(
            source_path, expiry="2026-11-02T01:49:59+08:00"))
    else:
        raise ValueError("unknown mutation: " + case)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    sub = result.add_subparsers(dest="command", required=True)
    create_parser = sub.add_parser("create")
    create_parser.add_argument("--root", type=Path, required=True)
    create_parser.add_argument("--repo-root", type=Path, required=True)
    mutate_parser = sub.add_parser("mutate")
    mutate_parser.add_argument("--root", type=Path, required=True)
    mutate_parser.add_argument("--case", required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    if args.command == "create":
        create(args.root.resolve(), args.repo_root.resolve())
    else:
        mutate(args.root.resolve(), args.case)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
