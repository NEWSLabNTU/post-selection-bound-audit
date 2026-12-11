"""Assemble one comparator inventory from normalized metadata plus a grid certificate.

This source-independent assembler cannot read numpy arrays, extraction exclusion
files, DBs, maps, or server output trees.  A future separately approved adapter
must create the normalized metadata source used for real D0/V0 inventories.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_anchor_inventory_assemble_action_v1"
SOURCE_SCHEMA = "skillformer_anchor_inventory_normalized_source_v1"
CERTIFICATE_SCHEMA = "skillformer_anchor_timeline_certificate_v1"
INVENTORY_SCHEMA = "skillformer_anchor_rule_inventory_v2"
ROLES = {"D0", "V0"}
RULES = {"LIDAR_PROXY", "FULL_TIME_RULE"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_seconds": 600,
    "max_input_bytes": 512 << 20,
    "max_parents": 512,
    "max_rows": 2_000_000,
    "max_output_bytes": 512 << 20,
}


class AssembleError(ValueError):
    """Fail-closed schema, completeness, source-boundary, or resource error."""


def require(condition, message):
    if not condition:
        raise AssembleError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _sha(value, label):
    require(isinstance(value, str) and SHA256.fullmatch(value) is not None,
            label + " SHA-256 differs")


def _limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    result = {}
    for key, ceiling in COMPILED_LIMITS.items():
        value = raw[key]
        require(type(value) is int and 1 <= value <= ceiling,
                key + " differs or exceeds compiled limit")
        result[key] = value
    return result


def _source_path_allowed(path):
    lowered = [part.lower() for part in path.parts]
    require(path.suffix.lower() == ".json",
            "normalized source must be JSON, not an array/store file")
    require("exclusions" not in lowered,
            "normalized source cannot be an extraction exclusion path")


def _read_entry(entry, max_bytes, deadline, label, *, normalized=False):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"},
            label + " entry fields differ")
    _sha(entry["sha256"], label)
    path = Path(entry["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            label + " must be an absolute regular non-symlink file")
    if normalized:
        _source_path_allowed(path)
    require(path.stat().st_size <= max_bytes, label + " exceeds byte limit")
    require(time.monotonic() < deadline, "assembler time limit exceeded")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "assembler time limit exceeded")
    require(digest(data) == entry["sha256"], label + " SHA-256 mismatch")
    payload = json.loads(data)
    require(canonical(payload) == data, label + " is not canonical JSON")
    return payload


def load_spec(path, expected):
    _sha(expected, "spec")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "spec must be an absolute regular non-symlink file")
    require(path.stat().st_size <= MAX_SPEC_BYTES, "spec exceeds byte limit")
    data = path.read_bytes()
    require(digest(data) == expected, "spec SHA-256 mismatch")
    spec = json.loads(data)
    require(canonical(spec) == data, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "rule", "roles",
        "normalized_source", "timeline_certificate", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    require(spec["rule"] in RULES, "inventory rule differs")
    require(isinstance(spec["roles"], list) and spec["roles"]
            and spec["roles"] == sorted(set(spec["roles"]))
            and set(spec["roles"]) <= ROLES,
            "roles must be a unique sorted D0/V0 subset")
    return spec, _limits(spec["limits"])


def _validate_parents(parents, roles, maximum, label):
    require(isinstance(parents, list) and parents
            and len(parents) <= maximum
            and parents == sorted(parents,
                                  key=lambda row: (row["role"], row["parent_log"])),
            label + " parent scope differs")
    seen = set()
    for item in parents:
        require(isinstance(item, dict) and set(item) == {"role", "parent_log"}
                and item["role"] in roles
                and isinstance(item["parent_log"], str)
                and PARENT.fullmatch(item["parent_log"]) is not None,
                label + " parent entry differs")
        key = (item["role"], item["parent_log"])
        require(key not in seen, label + " parent duplicated")
        seen.add(key)
    return seen


def _certificate_index(certificate, roles, bounds, deadline):
    require(isinstance(certificate, dict) and set(certificate) == {
        "schema", "contract_id", "status", "roles", "parents",
        "parent_count", "total_grid_count", "timeline_payload_sha256",
        "filter_tool_sha256", "entries", "server_file_read", "array_read",
        "exclusion_file_read",
    }, "certificate fields differ")
    require(certificate["schema"] == CERTIFICATE_SCHEMA
            and certificate["contract_id"] == CONTRACT_ID
            and certificate["status"] == "CERTIFIED_FIXED_TIMELINE_GRID"
            and certificate["roles"] == roles,
            "certificate schema/contract/status/roles differ")
    parent_keys = _validate_parents(
        certificate["parents"], roles, bounds["max_parents"], "certificate")
    require(certificate["parent_count"] == len(parent_keys)
            and certificate["server_file_read"] is False
            and certificate["array_read"] is False
            and certificate["exclusion_file_read"] is False,
            "certificate provenance differs")
    entries = certificate["entries"]
    require(isinstance(entries, list) and len(entries) == len(parent_keys)
            and entries == sorted(entries,
                                  key=lambda row: (row["role"], row["parent_log"])),
            "certificate entries differ")
    result = {}
    total = 0
    for item in entries:
        require(isinstance(item, dict) and set(item) == {
            "role", "parent_log", "origin_us", "stride_us",
            "extractor_grid_count", "grid_timestamp_sha256",
            "lidar_decision_sha256",
        }, "certificate entry fields differ")
        key = (item["role"], item["parent_log"])
        require(key in parent_keys and key not in result,
                "certificate entry parent differs")
        require(type(item["origin_us"]) is int and item["origin_us"] > 0
                and item["stride_us"] == 5_000_000
                and type(item["extractor_grid_count"]) is int
                and item["extractor_grid_count"] > 0,
                "certificate grid geometry differs")
        _sha(item["grid_timestamp_sha256"], "grid timestamp")
        _sha(item["lidar_decision_sha256"], "lidar decision")
        require(total + item["extractor_grid_count"] <= bounds["max_rows"],
                "certificate row count exceeds limit")
        grids = [item["origin_us"] + k * item["stride_us"]
                 for k in range(item["extractor_grid_count"])]
        require(time.monotonic() < deadline,
                "assembler time limit exceeded after grid construction")
        require(digest(canonical(grids)) == item["grid_timestamp_sha256"],
                "certificate grid timestamp hash differs")
        result[key] = (item, grids)
        total += len(grids)
    require(total == certificate["total_grid_count"],
            "certificate total grid count differs")
    return certificate["parents"], result, total


def _validate_source(source, rule, roles, parents, certificate_index,
                     expected_total, bounds, deadline):
    require(isinstance(source, dict) and set(source) == {
        "schema", "contract_id", "rule", "roles", "parents", "rows",
        "source_mode", "server_file_read", "array_read", "exclusion_file_read",
    }, "normalized source fields differ")
    require(source["schema"] == SOURCE_SCHEMA
            and source["contract_id"] == CONTRACT_ID
            and source["rule"] == rule and source["roles"] == roles
            and source["parents"] == parents,
            "normalized source schema/contract/rule/scope differs")
    require(source["source_mode"] == "SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY"
            and source["server_file_read"] is False
            and source["array_read"] is False
            and source["exclusion_file_read"] is False,
            "normalized source provenance is not permitted in v1")
    rows = source["rows"]
    require(isinstance(rows, list) and len(rows) == expected_total
            and len(rows) <= bounds["max_rows"],
            "normalized source row count differs")
    by_parent = {key: [] for key in certificate_index}
    seen = set()
    for row in rows:
        require(time.monotonic() < deadline, "assembler time limit exceeded")
        require(isinstance(row, dict) and set(row) == {
            "role", "parent_log", "grid_timestamp_us", "anchor_timestamp_us",
            "eligible", "reason",
        }, "normalized anchor row fields differ")
        key = (row["role"], row["parent_log"])
        require(key in certificate_index, "normalized row outside certificate scope")
        require(type(row["grid_timestamp_us"]) is int
                and row["grid_timestamp_us"] > 0,
                "normalized grid timestamp differs")
        require(row["anchor_timestamp_us"] is None
                or (type(row["anchor_timestamp_us"]) is int
                    and row["anchor_timestamp_us"] > 0),
                "normalized anchor timestamp differs")
        require(type(row["eligible"]) is bool
                and (row["reason"] is None
                     or (isinstance(row["reason"], str) and row["reason"].strip()))
                and ((row["reason"] is None) == row["eligible"]),
                "normalized eligibility/reason differs")
        identity = (row["role"], row["parent_log"], row["grid_timestamp_us"])
        require(identity not in seen, "normalized grid identity duplicated")
        seen.add(identity)
        by_parent[key].append(row)
    for key, parent_rows in by_parent.items():
        require(time.monotonic() < deadline, "assembler time limit exceeded")
        item, expected_grids = certificate_index[key]
        parent_rows.sort(key=lambda row: row["grid_timestamp_us"])
        observed = [row["grid_timestamp_us"] for row in parent_rows]
        require(observed == expected_grids,
                "normalized rows do not exactly cover the certified parent grid")
        if rule == "LIDAR_PROXY":
            decisions = [{"grid_timestamp_us": row["grid_timestamp_us"],
                          "eligible": row["eligible"], "reason": row["reason"]}
                         for row in parent_rows]
            require(digest(canonical(decisions)) == item["lidar_decision_sha256"],
                    "lidar-proxy decisions differ from fixed timeline certificate")
    rows.sort(key=lambda row: (row["role"], row["parent_log"],
                               row["grid_timestamp_us"]))
    require(time.monotonic() < deadline,
            "assembler time limit exceeded after row ordering")
    return rows


def run(spec, bounds):
    deadline = time.monotonic() + bounds["max_seconds"]
    certificate = _read_entry(spec["timeline_certificate"],
                              bounds["max_input_bytes"], deadline,
                              "timeline certificate")
    parents, certificate_index, total = _certificate_index(
        certificate, spec["roles"], bounds, deadline)
    source = _read_entry(spec["normalized_source"], bounds["max_input_bytes"],
                         deadline, "normalized source", normalized=True)
    rows = _validate_source(source, spec["rule"], spec["roles"], parents,
                            certificate_index, total, bounds, deadline)
    inventory = {
        "schema": INVENTORY_SCHEMA,
        "contract_id": CONTRACT_ID,
        "rule": spec["rule"],
        "roles": spec["roles"],
        "parents": parents,
        "rows": rows,
    }
    require(time.monotonic() < deadline,
            "assembler time limit exceeded before serialization")
    encoded = canonical(inventory)
    require(time.monotonic() < deadline,
            "assembler time limit exceeded during serialization")
    require(len(encoded) <= bounds["max_output_bytes"],
            "inventory exceeds output byte limit")
    return encoded


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--spec", type=Path, required=True)
    result.add_argument("--spec-sha256", required=True)
    return result


def main(argv=None):
    try:
        args = parser().parse_args(argv)
        spec, bounds = load_spec(args.spec, args.spec_sha256)
        encoded = run(spec, bounds)
    except (AssembleError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
