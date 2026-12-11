"""Create real-format synthetic fixtures for anchor inventory preparation."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT_D0 = "2021.01.01.00.00.00_veh-1"
PARENT_V0 = "2021.01.02.00.00.00_veh-2"
PARENT_MISSING = "2021.01.03.00.00.00_veh-3"
T0 = 1_700_000_000_000_000
STRIDE = 5_000_000


def compact(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_compact(path, value):
    data = compact(value)
    path.write_bytes(data)
    return digest(data)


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


def timeline_record(parent, role):
    vehicle = "1" if role == "D0" else "2"
    date = "2021.01.01" if role == "D0" else "2021.01.02"
    log = {"vehicle_name": vehicle, "date": date, "timestamp": "00.00.00",
           "logfile": parent, "location": "boston",
           "map_version": "us-ma-boston.gpkg"}
    checks = {
        "logfiles": [parent], "locations": ["boston"],
        "map_names": ["us-ma-boston"], "vehicle_names": [vehicle],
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
                     "stride_us": STRIDE, "max_gap_us": 150_000},
            "segment_bounds": [[T0, T0 + 13_000_000]],
            "segments": 1, "first_frame_us": T0,
            "last_frame_us": T0 + 13_000_000,
            "origin_us": T0 + 2_000_000,
            "valid_k_ranges": [[0, 1]], "grid_points": 2,
            "valid_anchors": 2, "invalid_anchors": 0,
        },
    }


def parent_scope(include_missing=False):
    rows = [
        {"role": "D0", "parent_log": PARENT_D0},
        {"role": "V0", "parent_log": PARENT_V0},
    ]
    if include_missing:
        rows.append({"role": "V0", "parent_log": PARENT_MISSING})
    return sorted(rows, key=lambda row: (row["role"], row["parent_log"]))


def certificate_spec(timeline, filter_path, include_missing=False):
    return {
        "schema": "skillformer_anchor_timeline_certificate_action_v1",
        "contract_id": CONTRACT,
        "action_id": "synthetic-anchor-timeline-certificate",
        "roles": ["D0", "V0"],
        "parents": parent_scope(include_missing),
        "timeline_payloads": [{"path": str(timeline),
                               "sha256": digest(timeline.read_bytes())}],
        "filter_tool": {"path": str(filter_path),
                        "sha256": digest(filter_path.read_bytes())},
        "limits": {"max_seconds": 30, "max_timeline_files": 4,
                   "max_timeline_file_bytes": 1 << 20,
                   "max_timeline_records": 16,
                   "max_segments_per_parent": 8, "max_parents": 8,
                   "max_grid_rows": 100, "max_output_bytes": 1 << 20},
    }


def source(rule, parents, *, wrong_proxy=False, missing_grid=False):
    rows = []
    for item in parents:
        for k in range(3):
            grid = T0 + 2_000_000 + k * STRIDE
            eligible = k < 2
            reason = None if eligible else "lidar_future_beyond_recording"
            if rule == "FULL_TIME_RULE" and item["role"] == "D0" and k == 1:
                eligible, reason = False, "future_pose_grid_offset"
            if wrong_proxy and item["role"] == "D0" and k == 0:
                eligible, reason = False, "synthetic_wrong_proxy_decision"
            rows.append({
                "role": item["role"], "parent_log": item["parent_log"],
                "grid_timestamp_us": grid,
                "anchor_timestamp_us": None if k == 2 else grid + (10_000 if k == 0 else -20_000),
                "eligible": eligible, "reason": reason,
            })
    if missing_grid:
        rows.pop()
    rows.sort(key=lambda row: (row["role"], row["parent_log"],
                               row["grid_timestamp_us"]))
    return {
        "schema": "skillformer_anchor_inventory_normalized_source_v1",
        "contract_id": CONTRACT,
        "rule": rule,
        "roles": ["D0", "V0"],
        "parents": parents,
        "rows": rows,
        "source_mode": "SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY",
        "server_file_read": False,
        "array_read": False,
        "exclusion_file_read": False,
    }


def assemble_spec(rule, source_path, certificate):
    return {
        "schema": "skillformer_anchor_inventory_assemble_action_v1",
        "contract_id": CONTRACT,
        "action_id": "synthetic-assemble-" + rule.lower(),
        "rule": rule,
        "roles": ["D0", "V0"],
        "normalized_source": {"path": str(source_path),
                              "sha256": digest(source_path.read_bytes())},
        "timeline_certificate": {"path": str(certificate),
                                 "sha256": digest(certificate.read_bytes())},
        "limits": {"max_seconds": 30, "max_input_bytes": 1 << 20,
                   "max_parents": 8, "max_rows": 100,
                   "max_output_bytes": 1 << 20},
    }


def create(root, repo):
    root.mkdir(parents=True, exist_ok=False)
    timeline = root / "timeline_boundary_canonical.json"
    timeline_payload = {
        "schema": "skillformer_nuplan_timeline_probe_v2",
        "contract_id": CONTRACT,
        "recordings": [timeline_record(PARENT_D0, "D0"),
                       timeline_record(PARENT_V0, "V0")],
    }
    timeline.write_bytes(boundary_canonical(repo, timeline_payload))
    no_lf = root / "timeline_no_lf.json"
    no_lf.write_bytes(compact(timeline_payload))
    filter_path = (repo / "aris-handoff" / "tools" /
                   "formal_a_lidar_filter_v4.py").resolve()
    write_compact(root / "certificate_spec.json",
                  certificate_spec(timeline.resolve(), filter_path))
    write_compact(root / "certificate_no_lf_spec.json",
                  certificate_spec(no_lf.resolve(), filter_path))
    write_compact(root / "certificate_missing_parent_spec.json",
                  certificate_spec(timeline.resolve(), filter_path,
                                   include_missing=True))
    cross_role_spec = certificate_spec(timeline.resolve(), filter_path)
    cross_role_spec["parents"].append(
        {"role": "V0", "parent_log": PARENT_D0})
    cross_role_spec["parents"].sort(
        key=lambda row: (row["role"], row["parent_log"]))
    write_compact(root / "certificate_cross_role_parent_spec.json",
                  cross_role_spec)
    oversized_payload = json.loads(json.dumps(timeline_payload))
    oversized_timeline = oversized_payload["recordings"][0]["timeline"]
    oversized_timeline["last_frame_us"] = T0 + 1_000 * STRIDE
    oversized_timeline["segment_bounds"][0][1] = T0 + 1_000 * STRIDE
    oversized = root / "timeline_oversized_grid.json"
    oversized.write_bytes(boundary_canonical(repo, oversized_payload))
    write_compact(root / "certificate_oversized_grid_spec.json",
                  certificate_spec(oversized.resolve(), filter_path))
    deadline_payload = json.loads(json.dumps(timeline_payload))
    deadline_timeline = deadline_payload["recordings"][0]["timeline"]
    deadline_count = 2_000_000
    deadline_last = deadline_timeline["origin_us"] + (deadline_count - 1) * STRIDE
    deadline_timeline["last_frame_us"] = deadline_last
    deadline_timeline["segment_bounds"][0][1] = deadline_last
    deadline_timeline["grid_points"] = deadline_count - 1
    deadline_timeline["valid_k_ranges"] = [[0, deadline_count - 2]]
    deadline_timeline["valid_anchors"] = deadline_count - 1
    deadline_timeline["invalid_anchors"] = 0
    deadline = root / "timeline_deadline.json"
    deadline.write_bytes(boundary_canonical(repo, deadline_payload))
    deadline_spec = certificate_spec(deadline.resolve(), filter_path)
    deadline_spec["roles"] = ["D0"]
    deadline_spec["parents"] = [
        {"role": "D0", "parent_log": PARENT_D0},
    ]
    deadline_spec["limits"]["max_seconds"] = 1
    deadline_spec["limits"]["max_grid_rows"] = 2_000_000
    write_compact(root / "certificate_deadline_spec.json", deadline_spec)

    parents = parent_scope()
    write_compact(root / "proxy_source.json", source("LIDAR_PROXY", parents))
    write_compact(root / "full_source.json", source("FULL_TIME_RULE", parents))
    write_compact(root / "proxy_missing_grid_source.json",
                  source("LIDAR_PROXY", parents, missing_grid=True))
    write_compact(root / "proxy_wrong_decision_source.json",
                  source("LIDAR_PROXY", parents, wrong_proxy=True))
    # Valid JSON bytes under an explicitly forbidden array filename.
    write_compact(root / "proxy_source.npy", source("LIDAR_PROXY", parents))


def finish(root, certificate):
    if not certificate.is_file():
        raise ValueError("certificate missing")
    pairs = {
        "proxy_assemble_spec.json": ("LIDAR_PROXY", "proxy_source.json"),
        "full_assemble_spec.json": ("FULL_TIME_RULE", "full_source.json"),
        "proxy_missing_grid_assemble_spec.json":
            ("LIDAR_PROXY", "proxy_missing_grid_source.json"),
        "proxy_wrong_decision_assemble_spec.json":
            ("LIDAR_PROXY", "proxy_wrong_decision_source.json"),
        "proxy_array_path_assemble_spec.json":
            ("LIDAR_PROXY", "proxy_source.npy"),
    }
    for output, (rule, source_name) in pairs.items():
        write_compact(root / output,
                      assemble_spec(rule, (root / source_name).resolve(),
                                    certificate.resolve()))
    oversized_certificate = json.loads(certificate.read_text(encoding="utf-8"))
    first = oversized_certificate["entries"][0]
    first["extractor_grid_count"] = 101
    first_grids = [first["origin_us"] + k * first["stride_us"]
                   for k in range(first["extractor_grid_count"])]
    first["grid_timestamp_sha256"] = digest(compact(first_grids))
    oversized_certificate["total_grid_count"] = 104
    oversized_certificate_path = root / "oversized_certificate.json"
    write_compact(oversized_certificate_path, oversized_certificate)
    write_compact(root / "proxy_oversized_certificate_assemble_spec.json",
                  assemble_spec("LIDAR_PROXY",
                                (root / "proxy_source.json").resolve(),
                                oversized_certificate_path.resolve()))


def comparison(root, proxy, full):
    spec = {
        "schema": "skillformer_anchor_rule_comparison_action_v2",
        "contract_id": CONTRACT,
        "action_id": "synthetic-generated-inventory-comparison",
        "roles": ["D0", "V0"],
        "proxy_inventory": {"path": str(proxy.resolve()),
                            "sha256": digest(proxy.read_bytes())},
        "full_inventory": {"path": str(full.resolve()),
                           "sha256": digest(full.read_bytes())},
        "limits": {"max_seconds": 30, "max_input_bytes": 1 << 20,
                   "max_rows": 100, "max_output_bytes": 1 << 20},
    }
    write_compact(root / "generated_inventory_compare_spec.json", spec)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    sub = result.add_subparsers(dest="command", required=True)
    create_p = sub.add_parser("create")
    create_p.add_argument("--root", type=Path, required=True)
    create_p.add_argument("--repo-root", type=Path, required=True)
    finish_p = sub.add_parser("finish")
    finish_p.add_argument("--root", type=Path, required=True)
    finish_p.add_argument("--certificate", type=Path, required=True)
    compare_p = sub.add_parser("compare")
    compare_p.add_argument("--root", type=Path, required=True)
    compare_p.add_argument("--proxy", type=Path, required=True)
    compare_p.add_argument("--full", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    if args.command == "create":
        create(args.root.resolve(), args.repo_root.resolve())
    elif args.command == "finish":
        finish(args.root.resolve(), args.certificate.resolve())
    else:
        comparison(args.root.resolve(), args.proxy.resolve(), args.full.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
