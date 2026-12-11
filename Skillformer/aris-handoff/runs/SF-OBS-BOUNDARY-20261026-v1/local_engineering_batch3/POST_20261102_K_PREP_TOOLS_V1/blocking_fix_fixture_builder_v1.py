"""Create bounded synthetic fixtures for the Claude B1-B4 repair round."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT_D0 = "2021.01.01.00.00.00_veh-1"
PARENT_V0 = "2021.01.02.00.00.00_veh-2"
PARENT_A = "2021.01.03.00.00.00_veh-3"
PARENT_B = "2021.01.04.00.00.00_veh-4"
T0 = 1_700_000_000_000_000


def compact(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_compact(path, value):
    path.write_bytes(compact(value))
    return sha(path.read_bytes())


def boundary_canonical(repo, value):
    tools = repo / "aris-handoff" / "tools"
    sys.path.insert(0, str(tools))
    try:
        from formal_data_boundary_v3 import canonical
        data = canonical(value)
    finally:
        sys.path.pop(0)
    if data != compact(value) + b"\n":
        raise ValueError("formal_data_boundary_v3.canonical bytes differ")
    return data


def write_boundary(path, repo, value):
    path.write_bytes(boundary_canonical(repo, value))
    return sha(path.read_bytes())


def record_id(parent, anchor):
    return sha(compact({"parent_log": parent,
                        "anchor_timestamp_us": anchor}) + b"\n")


def anchor_row(role, parent, grid, anchor, eligible=True, reason=None):
    return {"role": role, "parent_log": parent,
            "grid_timestamp_us": grid, "anchor_timestamp_us": anchor,
            "eligible": eligible, "reason": reason}


def anchor_inventory(rule, rows):
    return {
        "schema": "skillformer_anchor_rule_inventory_v2",
        "contract_id": CONTRACT,
        "rule": rule,
        "roles": ["D0", "V0"],
        "parents": [
            {"role": "D0", "parent_log": PARENT_D0},
            {"role": "V0", "parent_log": PARENT_V0},
        ],
        "rows": rows,
    }


def comparison_spec(proxy, full, action_id):
    return {
        "schema": "skillformer_anchor_rule_comparison_action_v2",
        "contract_id": CONTRACT,
        "action_id": action_id,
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
    return {"parent_log": parent, "grid_timestamp_us": grid, "reason": reason}


def exclusion_spec(d0, v0):
    return {
        "schema": "skillformer_exclusion_reason_counts_action_v2",
        "contract_id": CONTRACT,
        "action_id": "blocking-fix-exclusion-counts",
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

    rows = [
        anchor_row("D0", PARENT_D0, T0, T0 + 10_000),
        anchor_row("V0", PARENT_V0, T0 + 5_000_000, T0 + 5_010_000),
    ]
    proxy = root / "proxy_inventory_v2.json"
    full_match = root / "full_match_inventory_v2.json"
    full_diff = root / "full_diff_inventory_v2.json"
    proxy_zero = root / "proxy_zero_inventory_v2.json"
    full_zero = root / "full_zero_inventory_v2.json"
    full_missing = root / "full_missing_parent_inventory_v2.json"
    write_compact(proxy, anchor_inventory("LIDAR_PROXY", rows))
    write_compact(full_match, anchor_inventory("FULL_TIME_RULE", rows))
    changed = [dict(row) for row in rows]
    changed[0] = dict(changed[0], eligible=False, reason="pose_gap")
    write_compact(full_diff, anchor_inventory("FULL_TIME_RULE", changed))
    write_compact(proxy_zero, anchor_inventory("LIDAR_PROXY", []))
    write_compact(full_zero, anchor_inventory("FULL_TIME_RULE", []))
    write_compact(full_missing,
                  anchor_inventory("FULL_TIME_RULE", [rows[0]]))
    write_compact(root / "anchor_match_spec_v2.json",
                  comparison_spec(proxy, full_match, "anchor-match-v2"))
    write_compact(root / "anchor_diff_spec_v2.json",
                  comparison_spec(proxy, full_diff, "anchor-diff-v2"))
    write_compact(root / "anchor_zero_spec_v2.json",
                  comparison_spec(proxy_zero, full_zero, "anchor-zero-v2"))
    write_compact(root / "anchor_missing_parent_spec_v2.json",
                  comparison_spec(proxy, full_missing, "anchor-missing-parent-v2"))

    d0 = root / "d0_exclusions_boundary_canonical.json"
    v0 = root / "v0_exclusions_boundary_canonical.json"
    write_boundary(d0, repo, exclusion(PARENT_D0, [
        exclusion_row(PARENT_D0, T0, "pose_gap"),
        exclusion_row(PARENT_D0, T0 + 5_000_000, "pose_gap"),
    ]))
    write_boundary(v0, repo, exclusion(PARENT_V0, [
        exclusion_row(PARENT_V0, T0, "missing_history"),
    ]))
    exclusion_action = exclusion_spec(d0, v0)
    write_compact(root / "exclusion_spec_v2.json", exclusion_action)
    exclusion_a = json.loads(compact(exclusion_action))
    exclusion_a["roles"][0]["role"] = "A"
    write_compact(root / "exclusion_A_fault_spec_v2.json", exclusion_a)

    timeline_path = root / "full_timeline_boundary_canonical.json"
    timeline_payload = {
        "schema": "skillformer_nuplan_timeline_probe_v2",
        "contract_id": CONTRACT,
        "recordings": [{"recording_id": PARENT_B, "poison": "skip-body"},
                       timeline_record(PARENT_A)],
    }
    write_boundary(timeline_path, repo, timeline_payload)
    timeline_no_lf = root / "full_timeline_no_lf.json"
    timeline_no_lf.write_bytes(compact(timeline_payload))

    filter_path = (repo / "aris-handoff" / "tools" /
                   "formal_a_lidar_filter_v4.py").resolve()
    rule_path = (repo / "aris-handoff" / "runs" /
                 "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
                 "POST_20261101_K_A4_LOCAL_PREP" /
                 "A_LIDAR_FILTER_MATCHING_RULE_V3.md").resolve()
    binding_path = root / "k_filter_binding_v4.json"
    binding = {
        "schema": "skillformer_k_a_lidar_filter_binding_v4",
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
    write_compact(binding_path, binding)
    faulty_binding = dict(binding)
    faulty_binding["timeline_payloads"] = [{
        "path": str(timeline_no_lf),
        "sha256": sha(timeline_no_lf.read_bytes()),
    }]
    faulty_binding_path = root / "k_filter_binding_no_lf_v4.json"
    write_compact(faulty_binding_path, faulty_binding)

    rows_a = [
        {"parent_log": PARENT_A, "anchor_timestamp_us": T0 + 2_000_000,
         "record_id": record_id(PARENT_A, T0 + 2_000_000)},
        {"parent_log": PARENT_A, "anchor_timestamp_us": T0 + 7_000_000,
         "record_id": record_id(PARENT_A, T0 + 7_000_000)},
    ]
    k_spec = {
        "schema": "skillformer_k_filter_synthetic_action_v2",
        "contract_id": CONTRACT,
        "a_manifest_sha256": "1" * 64,
        "a_parent_logs": [PARENT_A],
        "a_filter_binding": {"path": str(binding_path),
                             "sha256": sha(binding_path.read_bytes())},
        "parents": [{"parent_log": PARENT_A, "rows": rows_a}],
        "max_seconds": 30, "max_output_bytes": 1 << 20,
    }
    write_compact(root / "k_synthetic_spec_v2.json", k_spec)
    k_fault = dict(k_spec)
    k_fault["a_filter_binding"] = {
        "path": str(faulty_binding_path),
        "sha256": sha(faulty_binding_path.read_bytes()),
    }
    write_compact(root / "k_no_lf_fault_spec_v2.json", k_fault)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--root", type=Path, required=True)
    result.add_argument("--repo-root", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    create(args.root.resolve(), args.repo_root.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
