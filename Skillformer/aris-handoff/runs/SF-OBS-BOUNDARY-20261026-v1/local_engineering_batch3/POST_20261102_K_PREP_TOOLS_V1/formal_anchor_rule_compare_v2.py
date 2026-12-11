"""Bounded row-by-row comparison of lidar-proxy and full-time anchor inventories.

The tool supports D0/V0 only.  It reports every identity or decision difference
without deciding whether a difference is scientifically "material"; that
judgement remains with the user.  Inputs are normalized metadata inventories,
not DBs, maps, arrays, targets, or exclusion files.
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
SPEC_SCHEMA = "skillformer_anchor_rule_comparison_action_v2"
INVENTORY_SCHEMA = "skillformer_anchor_rule_inventory_v2"
REPORT_SCHEMA = "skillformer_anchor_rule_comparison_report_v2"
ROLES = {"D0", "V0"}
RULES = {"LIDAR_PROXY", "FULL_TIME_RULE"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_seconds": 600,
    "max_input_bytes": 256 << 20,
    "max_rows": 2_000_000,
    "max_output_bytes": 512 << 20,
}


class ComparisonError(ValueError):
    """Fail-closed input, identity, or resource error."""


def require(condition, message):
    if not condition:
        raise ComparisonError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _int(value, label, maximum):
    require(type(value) is int and 1 <= value <= maximum, label + " differs")
    return value


def limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    return {key: _int(raw[key], key, ceiling)
            for key, ceiling in COMPILED_LIMITS.items()}


def read_verified(entry, max_bytes, deadline, label):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"},
            label + " entry fields differ")
    require(isinstance(entry["sha256"], str)
            and SHA256.fullmatch(entry["sha256"]) is not None,
            label + " SHA-256 differs")
    path = Path(entry["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            label + " must be an absolute regular non-symlink file")
    require(path.stat().st_size <= max_bytes, label + " exceeds byte limit")
    require(time.monotonic() < deadline, "time limit exceeded before " + label)
    data = path.read_bytes()
    require(time.monotonic() < deadline, "time limit exceeded during " + label)
    require(digest(data) == entry["sha256"], label + " SHA-256 mismatch")
    payload = json.loads(data)
    require(canonical(payload) == data, label + " is not canonical JSON")
    return payload


def load_spec(path, expected):
    require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None,
            "spec SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "spec must be an absolute regular non-symlink file")
    require(path.stat().st_size <= MAX_SPEC_BYTES, "spec exceeds byte limit")
    data = path.read_bytes()
    require(digest(data) == expected, "spec SHA-256 mismatch")
    spec = json.loads(data)
    require(canonical(spec) == data, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "roles",
        "proxy_inventory", "full_inventory", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    require(isinstance(spec["roles"], list) and spec["roles"]
            and spec["roles"] == sorted(set(spec["roles"]))
            and set(spec["roles"]) <= ROLES,
            "roles must be a unique sorted D0/V0 subset")
    return spec, limits(spec["limits"])


def inventory_index(payload, expected_rule, expected_roles, max_rows, deadline):
    require(isinstance(payload, dict) and set(payload) == {
        "schema", "contract_id", "rule", "roles", "parents", "rows"
    }, "inventory fields differ")
    require(payload["schema"] == INVENTORY_SCHEMA
            and payload["contract_id"] == CONTRACT_ID
            and payload["rule"] == expected_rule,
            "inventory schema/contract/rule differs")
    require(payload["roles"] == expected_roles, "inventory roles differ")
    declared = payload["parents"]
    require(isinstance(declared, list) and declared
            and declared == sorted(declared, key=lambda row: (row["role"], row["parent_log"])),
            "inventory declared parents differ")
    declared_keys = set()
    for item in declared:
        require(isinstance(item, dict) and set(item) == {"role", "parent_log"},
                "inventory parent fields differ")
        require(item["role"] in expected_roles
                and isinstance(item["parent_log"], str)
                and PARENT.fullmatch(item["parent_log"]) is not None,
                "inventory parent scope differs")
        key = (item["role"], item["parent_log"])
        require(key not in declared_keys, "inventory parent duplicated")
        declared_keys.add(key)
    rows = payload["rows"]
    require(isinstance(rows, list) and len(rows) <= max_rows,
            "inventory rows exceed limit")
    result = {}
    for row in rows:
        require(time.monotonic() < deadline, "time limit exceeded during comparison")
        require(isinstance(row, dict) and set(row) == {
            "role", "parent_log", "grid_timestamp_us", "anchor_timestamp_us",
            "eligible", "reason",
        }, "anchor row fields differ")
        require(row["role"] in expected_roles, "anchor row role differs")
        require(isinstance(row["parent_log"], str)
                and PARENT.fullmatch(row["parent_log"]) is not None,
                "anchor parent identity differs")
        require(type(row["grid_timestamp_us"]) is int
                and row["grid_timestamp_us"] > 0,
                "grid timestamp differs")
        require(row["anchor_timestamp_us"] is None
                or (type(row["anchor_timestamp_us"]) is int
                    and row["anchor_timestamp_us"] > 0),
                "anchor timestamp differs")
        require(type(row["eligible"]) is bool, "eligible flag differs")
        require(row["reason"] is None
                or (isinstance(row["reason"], str) and row["reason"].strip()),
                "reason differs")
        require((row["reason"] is None) == row["eligible"],
                "eligible/reason consistency differs")
        key = (row["role"], row["parent_log"], row["grid_timestamp_us"])
        require((row["role"], row["parent_log"]) in declared_keys,
                "anchor row is outside declared parent scope")
        require(key not in result, "anchor grid identity duplicated")
        result[key] = row
    return result, declared_keys


def compare(proxy, full, roles, max_rows, deadline):
    proxy_index, proxy_parents = inventory_index(
        proxy, "LIDAR_PROXY", roles, max_rows, deadline)
    full_index, full_parents = inventory_index(
        full, "FULL_TIME_RULE", roles, max_rows, deadline)
    require(proxy_parents == full_parents,
            "proxy/full declared parent scopes differ")
    require(len(proxy_index) + len(full_index) <= 2 * max_rows,
            "combined inventory row limit exceeded")
    differences = []
    by_role = {role: {"proxy_rows": 0, "full_rows": 0, "difference_items": 0}
               for role in roles}
    proxy_parent_counts = {key: 0 for key in proxy_parents}
    full_parent_counts = {key: 0 for key in full_parents}
    for key in proxy_index:
        by_role[key[0]]["proxy_rows"] += 1
        proxy_parent_counts[(key[0], key[1])] += 1
    for key in full_index:
        by_role[key[0]]["full_rows"] += 1
        full_parent_counts[(key[0], key[1])] += 1
    parent_row_counts = []
    for role, parent in sorted(proxy_parents):
        left_count = proxy_parent_counts[(role, parent)]
        right_count = full_parent_counts[(role, parent)]
        require(left_count > 0 and right_count > 0,
                "declared parent has no comparison rows: role=%s parent=%s "
                "lidar_proxy_rows=%d full_time_rule_rows=%d"
                % (role, parent, left_count, right_count))
        parent_row_counts.append({
            "role": role, "parent_log": parent,
            "lidar_proxy_rows": left_count,
            "full_time_rule_rows": right_count,
        })
    for key in sorted(set(proxy_index) | set(full_index)):
        require(time.monotonic() < deadline, "time limit exceeded during comparison")
        left, right = proxy_index.get(key), full_index.get(key)
        changes = []
        if left is None:
            changes.append("MISSING_FROM_LIDAR_PROXY")
        elif right is None:
            changes.append("MISSING_FROM_FULL_TIME_RULE")
        else:
            if left["anchor_timestamp_us"] != right["anchor_timestamp_us"]:
                changes.append("ANCHOR_TIMESTAMP_DIFFERENT")
            if left["eligible"] != right["eligible"]:
                changes.append("ELIGIBILITY_DIFFERENT")
            if left["reason"] != right["reason"]:
                changes.append("REASON_DIFFERENT")
        if changes:
            differences.append({
                "role": key[0], "parent_log": key[1],
                "grid_timestamp_us": key[2], "changes": changes,
                "lidar_proxy": None if left is None else {
                    "anchor_timestamp_us": left["anchor_timestamp_us"],
                    "eligible": left["eligible"], "reason": left["reason"],
                },
                "full_time_rule": None if right is None else {
                    "anchor_timestamp_us": right["anchor_timestamp_us"],
                    "eligible": right["eligible"], "reason": right["reason"],
                },
            })
            by_role[key[0]]["difference_items"] += 1
    return (proxy_index, full_index, differences, by_role,
            proxy_parents, parent_row_counts)


def run(spec, bounds, spec_sha256):
    deadline = time.monotonic() + bounds["max_seconds"]
    proxy = read_verified(spec["proxy_inventory"], bounds["max_input_bytes"],
                          deadline, "proxy inventory")
    full = read_verified(spec["full_inventory"], bounds["max_input_bytes"],
                         deadline, "full inventory")
    left, right, differences, by_role, parents, parent_row_counts = compare(
        proxy, full, spec["roles"], bounds["max_rows"], deadline)
    parents_by_role = {
        role: sorted(parent for item_role, parent in parents if item_role == role)
        for role in spec["roles"]
    }
    report = {
        "schema": REPORT_SCHEMA,
        "contract_id": CONTRACT_ID,
        "action_id": spec["action_id"],
        "spec_sha256": spec_sha256,
        "status": ("MATCH" if not differences
                   else "DIFFERENCES_REPORTED_REQUIRES_USER_INTERPRETATION"),
        "comparison_complete": True,
        "roles": spec["roles"],
        "parents_by_role": parents_by_role,
        "parent_row_counts": parent_row_counts,
        "proxy_row_count": len(left),
        "full_row_count": len(right),
        "difference_count": len(differences),
        "by_role": by_role,
        "differences": differences,
        "materiality_decision_made": False,
    }
    encoded = canonical(report)
    require(len(encoded) <= bounds["max_output_bytes"],
            "report exceeds output byte limit")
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
        encoded = run(spec, bounds, args.spec_sha256)
    except (ComparisonError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


