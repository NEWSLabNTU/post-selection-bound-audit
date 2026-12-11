"""Authenticate D0/V0 identity arrays and exclusions and emit FULL_TIME_RULE rows.

Version 2 accepts an A-containing D4 report while checking exactly its D2 scope.
All D1 authentication and extractor-grid coverage checks remain unchanged.
This bounded read-only adapter implements D1 against accepted per-parent
receipts.  It reads only ``record_id.npy``, ``anchor_timestamp_us.npy``, the
inputs manifest, the exclusion JSON, the receipt, and a D2 metadata report.  It
verifies receipt/manifest/file identities and exact accepted-or-excluded grid
coverage before emitting the normalized source consumed by assembler v2.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import stat
import sys
import time
from pathlib import Path

import numpy as np


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_d1_identity_exclusion_adapter_action_v1"
D2_SCHEMA = "skillformer_k_db_metadata_read_report_v1"
SOURCE_SCHEMA = "skillformer_anchor_inventory_normalized_source_v1"
SOURCE_MODE = "D1_AUTHENTICATED_D0_V0_ARRAY_AND_EXCLUSION_ADAPTER_V1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA = re.compile(r"[0-9a-f]{64}")
ROLES = {"D0", "V0"}
MAX_SPEC_BYTES = 2 << 20
INPUT_ARRAYS = {
    "record_id", "anchor_timestamp_us", "anchor_pose_timestamp_us",
    "history_lidar_timestamps_us", "history_pose_timestamps_us",
    "ego_global_pose", "agent_count", "lane_count", "agents",
    "agent_valid_mask", "matrix", "map_valid_mask",
}
MANIFEST_KEYS = {
    "schema", "kind", "role", "parents", "record_count", "freeze_sha256",
    "control_sha256", "sampling_rule", "code_sha256", "store",
    "future_validity", "numpy_version", "processor_mapping", "map_scope",
    "target_validity_source", "actual_pose_nonoverlap",
}
EXCLUSION_REASONS = {
    "missing_anchor_grid", "invalid_anchor_times", "anchor_grid_offset",
    "missing_history_grid", "history_invalid_times", "history_grid_offset",
    "history_pose_order_or_gap", "history_after_anchor_lidar",
    "history_lidar_not_before_anchor", "missing_future_grid",
    "future_invalid_times", "future_grid_offset", "future_pose_order_or_gap",
    "future_not_after_anchor_lidar", "future_lidar_not_after_anchor",
    "actual_pose_window_overlap",
}
COMPILED_LIMITS = {
    "max_seconds": 600, "max_parents": 512, "max_rows": 2_000_000,
    "max_json_bytes": 512 << 20, "max_array_bytes": 256 << 20,
    "max_output_bytes": 512 << 20,
}


class Refused(ValueError):
    """Fail-closed authentication, coverage, schema, or resource error."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def canonical_lf(value):
    return canonical(value) + b"\n"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    out = {}
    for name, ceiling in COMPILED_LIMITS.items():
        value = raw[name]
        require(type(value) is int and 1 <= value <= ceiling,
                name + " differs or exceeds compiled limit")
        out[name] = value
    return out


def plain_bytes(path, maximum, expected, label, deadline):
    require(isinstance(expected, str) and SHA.fullmatch(expected),
            label + " SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink(),
            label + " must be an absolute non-symlink file")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            label + " must be a single-link regular file")
    require(info.st_size <= maximum, label + " exceeds byte limit")
    require(time.monotonic() < deadline, "time limit exceeded before " + label)
    data = path.read_bytes()
    require(time.monotonic() < deadline, "time limit exceeded during " + label)
    require(digest(data) == expected, label + " SHA-256 mismatch")
    return data, info


def json_entry(entry, maximum, label, deadline, *, lf=False):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"},
            label + " entry fields differ")
    raw, info = plain_bytes(entry["path"], maximum, entry["sha256"], label, deadline)
    value = json.loads(raw)
    require((canonical_lf(value) if lf else canonical(value)) == raw,
            label + " is not canonical JSON" + (" with one LF" if lf else ""))
    return value, raw, info


def load_spec(path, expected):
    deadline = time.monotonic() + 60
    raw, _ = plain_bytes(path, MAX_SPEC_BYTES, expected, "spec", deadline)
    spec = json.loads(raw)
    require(canonical(spec) == raw, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "roles", "parents",
        "d2_report", "accepted_parent_receipts", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action ID is missing")
    require(isinstance(spec["roles"], list) and spec["roles"]
            and spec["roles"] == sorted(set(spec["roles"]))
            and set(spec["roles"]) <= ROLES, "roles differ or include A/B")
    return spec, limits(spec["limits"])


def parent_scope(spec, maximum):
    parents = spec["parents"]
    require(isinstance(parents, list) and parents
            and len(parents) <= maximum
            and parents == sorted(parents, key=lambda row: (row["role"], row["parent_log"])),
            "parent scope differs")
    keys = set()
    for row in parents:
        require(isinstance(row, dict) and set(row) == {"role", "parent_log"}
                and row["role"] in spec["roles"]
                and PARENT.fullmatch(row["parent_log"] or ""),
                "parent entry differs")
        key = (row["role"], row["parent_log"])
        require(key not in keys, "parent duplicated")
        keys.add(key)
    return keys


def d2_index(spec, bounds, deadline, keys):
    report, _, _ = json_entry(spec["d2_report"], bounds["max_json_bytes"],
                              "D2 report", deadline)
    require(isinstance(report, dict) and report.get("schema") == D2_SCHEMA
            and report.get("contract_id") == CONTRACT
            and report.get("status") == "READ_ONLY_METADATA_COMPLETE"
            and report.get("server_db_read") is True
            and report.get("array_read") is False
            and report.get("exclusion_file_read") is False
            and report.get("B_access") is False,
            "D2 report identity/provenance differs")
    all_parents = report.get("parents", [])
    require(isinstance(all_parents, list) and all(isinstance(row, dict)
            and set(row) == {"role", "parent_log"} and row["role"] in {"A", "D0", "V0"}
            for row in all_parents), "D2 original parent scope differs")
    require(len({(row["role"], row["parent_log"]) for row in all_parents}) == len(all_parents),
            "D2 original parents duplicated")
    report_keys = {(row["role"], row["parent_log"]) for row in all_parents
                   if row["role"] in report.get("d2_roles", [])}
    require(report_keys == keys and set(report.get("d2_roles", [])) == {key[0] for key in keys},
            "D2 report parent/role scope differs")
    result = {key: {} for key in keys}
    rows = report.get("d2_anchor_rows")
    require(isinstance(rows, list) and len(rows) <= bounds["max_rows"],
            "D2 rows differ or exceed limit")
    for row in rows:
        require(time.monotonic() < deadline, "time limit exceeded during D2 indexing")
        require(isinstance(row, dict) and set(row) == {
            "role", "parent_log", "grid_timestamp_us", "anchor_timestamp_us",
        }, "D2 row fields differ")
        key = (row["role"], row["parent_log"])
        require(key in result and type(row["grid_timestamp_us"]) is int
                and row["grid_timestamp_us"] > 0
                and (row["anchor_timestamp_us"] is None
                     or (type(row["anchor_timestamp_us"]) is int
                         and row["anchor_timestamp_us"] > 0)),
                "D2 row identity/timestamp differs")
        grid = row["grid_timestamp_us"]
        require(grid not in result[key], "D2 grid duplicated")
        result[key][grid] = row["anchor_timestamp_us"]
    require(all(result[key] for key in keys), "D2 has an empty declared parent")
    return result


def receipt_map(spec, keys):
    entries = spec["accepted_parent_receipts"]
    require(isinstance(entries, list) and len(entries) == len(keys),
            "accepted receipt count differs")
    out = {}
    for row in entries:
        require(isinstance(row, dict) and set(row) == {"role", "parent_log", "path", "sha256"},
                "accepted receipt entry fields differ")
        key = (row["role"], row["parent_log"])
        require(key in keys and key not in out, "accepted receipt scope differs")
        out[key] = {"path": row["path"], "sha256": row["sha256"]}
    return out


def artifact_by_path(receipt):
    artifacts = receipt.get("numeric_artifacts")
    require(isinstance(artifacts, list), "receipt numeric artifact evidence differs")
    result = {}
    for item in artifacts:
        require(isinstance(item, dict)
                and isinstance(item.get("path"), str)
                and isinstance(item.get("content_sha256_from_manifest"), str),
                "receipt numeric artifact entry differs")
        resolved = os.path.normcase(str(Path(item["path"]).resolve()))
        require(resolved not in result, "receipt numeric artifact path duplicated")
        result[resolved] = item
    return result


def read_identity_array(path, expected_sha, expected_receipt, maximum, deadline,
                        dtype, records, label):
    raw, info = plain_bytes(path, maximum, expected_sha, label, deadline)
    resolved = os.path.normcase(str(Path(path).resolve()))
    require(resolved in expected_receipt, label + " absent from accepted receipt")
    evidence = expected_receipt[resolved]
    require(evidence.get("content_sha256_from_manifest") == expected_sha
            and evidence.get("size_bytes") == info.st_size,
            label + " differs from accepted receipt evidence")
    array = np.load(io.BytesIO(raw), allow_pickle=False)
    require(array.dtype == np.dtype(dtype) and array.shape == (records,),
            label + " dtype/shape differs")
    return array


def process_parent(key, pin, grids, bounds, deadline):
    role, parent = key
    receipt, _, _ = json_entry(pin, bounds["max_json_bytes"],
                               "accepted parent receipt", deadline, lf=True)
    require(isinstance(receipt, dict)
            and receipt.get("schema") == "skillformer_parent_engineering_receipt_v2"
            and receipt.get("contract_id") == CONTRACT
            and receipt.get("status") == "ENGINEERING_ACCEPTED"
            and receipt.get("role") == role and receipt.get("parent_log") == parent
            and receipt.get("numeric_arrays_read_by_receipt") is False,
            "accepted parent receipt identity/status differs")
    records = receipt.get("records")
    exclusion_count = receipt.get("exclusion_count")
    require(type(records) is int and records >= 0
            and type(exclusion_count) is int and exclusion_count >= 0,
            "accepted receipt counts differ")
    manifest_pin = receipt.get("manifests", {}).get("inputs")
    manifest, _, _ = json_entry(manifest_pin, bounds["max_json_bytes"],
                                "inputs manifest", deadline, lf=True)
    require(isinstance(manifest, dict) and set(manifest) == MANIFEST_KEYS
            and manifest["schema"] == "skillformer_formal_manifest_v5"
            and manifest["kind"] == "inputs" and manifest["role"] == role
            and manifest["store"] == "per_parent_npy_v5"
            and manifest["sampling_rule"] == "nearest_grid_v3"
            and manifest["record_count"] == records,
            "inputs manifest identity/count/rule differs")
    entries = manifest["parents"]
    require(isinstance(entries, list) and len(entries) == 1,
            "per-parent accepted manifest must contain exactly one parent")
    entry = entries[0]
    require(isinstance(entry, dict) and set(entry) == {
        "parent_log", "records", "directory", "files", "exclusions",
    } and entry["parent_log"] == parent and entry["records"] == records
        and entry["directory"] == "inputs/" + parent
        and isinstance(entry["files"], dict) and set(entry["files"]) == INPUT_ARRAYS
        and all(isinstance(value, str) and SHA.fullmatch(value)
                for value in entry["files"].values()),
        "inputs manifest parent/files differ")
    role_dir = Path(receipt.get("role_output_dir", ""))
    require(role_dir.is_absolute() and role_dir.is_dir() and not role_dir.is_symlink()
            and role_dir.name == role, "accepted role output directory differs")
    require(Path(manifest_pin["path"]) == role_dir / "inputs_manifest.json",
            "accepted inputs manifest path differs from role output")
    group = role_dir / entry["directory"]
    require(group.is_dir() and not group.is_symlink(), "identity array group differs")
    artifacts = artifact_by_path(receipt)
    record_ids = read_identity_array(
        group / "record_id.npy", entry["files"]["record_id"], artifacts,
        bounds["max_array_bytes"], deadline, "<U64", records, "record_id.npy")
    anchors = read_identity_array(
        group / "anchor_timestamp_us.npy", entry["files"]["anchor_timestamp_us"],
        artifacts, bounds["max_array_bytes"], deadline, "<i8", records,
        "anchor_timestamp_us.npy")
    exclusion_pin = entry["exclusions"]
    require(isinstance(exclusion_pin, dict) and set(exclusion_pin) == {"path", "sha256"}
            and exclusion_pin["path"] == "exclusions/" + parent + ".json",
            "manifest exclusion pin differs")
    accepted_exclusion = receipt.get("exclusions")
    require(isinstance(accepted_exclusion, dict)
            and accepted_exclusion.get("path") == str(role_dir / exclusion_pin["path"])
            and accepted_exclusion.get("sha256") == exclusion_pin["sha256"]
            and accepted_exclusion.get("count") == exclusion_count,
            "receipt exclusion identity/count differs")
    exclusion, _, exclusion_info = json_entry(
        {"path": str(role_dir / exclusion_pin["path"]), "sha256": exclusion_pin["sha256"]},
        bounds["max_json_bytes"], "exclusion file", deadline, lf=True)
    require(accepted_exclusion.get("size_bytes") == exclusion_info.st_size,
            "exclusion size differs from accepted receipt")
    require(isinstance(exclusion, dict) and set(exclusion) == {
        "parent_log", "exclusions", "A_future_validity",
    } and exclusion["parent_log"] == parent
        and exclusion["A_future_validity"] == "NOT_APPLICABLE"
        and isinstance(exclusion["exclusions"], list)
        and len(exclusion["exclusions"]) == exclusion_count,
        "exclusion payload identity/count differs")
    by_anchor = {}
    for grid, anchor in grids.items():
        if anchor is not None:
            by_anchor.setdefault(anchor, []).append(grid)
    success = {}
    seen_records = set()
    for rid, anchor_value in zip(record_ids.tolist(), anchors.tolist()):
        require(time.monotonic() < deadline, "time limit exceeded during identity adaptation")
        anchor = int(anchor_value)
        require(isinstance(rid, str) and SHA.fullmatch(rid) and anchor > 0,
                "identity array value differs")
        expected_rid = digest(canonical_lf({"parent_log": parent,
                                            "anchor_timestamp_us": anchor}))
        require(rid == expected_rid and rid not in seen_records,
                "record_id is duplicated or does not bind parent/anchor")
        seen_records.add(rid)
        candidates = [grid for grid in by_anchor.get(anchor, []) if grid not in success]
        require(len(candidates) == 1,
                "successful anchor does not map to exactly one reconstructed grid")
        success[candidates[0]] = anchor
    excluded = {}
    for item in exclusion["exclusions"]:
        require(isinstance(item, dict) and set(item) == {
            "parent_log", "grid_timestamp_us", "reason",
        } and item["parent_log"] == parent
            and type(item["grid_timestamp_us"]) is int
            and item["grid_timestamp_us"] > 0
            and item["reason"] in EXCLUSION_REASONS,
            "exclusion row differs or has an unknown reason")
        grid = item["grid_timestamp_us"]
        require(grid in grids and grid not in excluded and grid not in success,
                "exclusion grid is outside D2, duplicated, or also accepted")
        excluded[grid] = item["reason"]
    require(set(success) | set(excluded) == set(grids)
            and not (set(success) & set(excluded))
            and len(success) == records and len(excluded) == exclusion_count,
            "accepted/excluded rows do not exactly cover the D2 grid")
    rows = []
    for grid in sorted(grids):
        is_success = grid in success
        rows.append({"role": role, "parent_log": parent,
                     "grid_timestamp_us": grid,
                     "anchor_timestamp_us": grids[grid],
                     "eligible": is_success,
                     "reason": None if is_success else excluded[grid]})
    return rows


def run(spec, bounds):
    deadline = time.monotonic() + bounds["max_seconds"]
    keys = parent_scope(spec, bounds["max_parents"])
    d2 = d2_index(spec, bounds, deadline, keys)
    receipts = receipt_map(spec, keys)
    rows = []
    for key in sorted(keys):
        rows.extend(process_parent(key, receipts[key], d2[key], bounds, deadline))
        require(len(rows) <= bounds["max_rows"], "normalized row limit exceeded")
    source = {
        "schema": SOURCE_SCHEMA, "contract_id": CONTRACT,
        "rule": "FULL_TIME_RULE", "roles": spec["roles"],
        "parents": spec["parents"], "rows": rows,
        "source_mode": SOURCE_MODE, "server_file_read": True,
        "array_read": True, "exclusion_file_read": True,
    }
    encoded = canonical(source)
    require(time.monotonic() < deadline, "time limit exceeded before output")
    require(len(encoded) <= bounds["max_output_bytes"], "output exceeds byte limit")
    return encoded


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--spec-sha256", required=True)
    try:
        args = parser.parse_args(argv)
        spec, bounds = load_spec(args.spec, args.spec_sha256)
        output = run(spec, bounds)
    except (Refused, OSError, KeyError, TypeError, ValueError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
