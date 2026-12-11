"""Bounded read-only exclusion counts for D0/V0, grouped by reason and parent.

No anchor identity, path, raw exclusion row, array, target, or A-role content is
emitted.  A-role specifications are deliberately unsupported pending a user
decision.  Inputs are per-parent exclusion JSON files written by formal_data_boundary_v3.canonical: compact canonical JSON with exactly one trailing LF.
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
SPEC_SCHEMA = "skillformer_exclusion_reason_counts_action_v2"
REPORT_SCHEMA = "skillformer_exclusion_reason_counts_report_v2"
ROLES = {"D0", "V0"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_seconds": 600,
    "max_files": 4096,
    "max_input_bytes": 64 << 20,
    "max_rows": 2_000_000,
    "max_output_bytes": 32 << 20,
}


class CountError(ValueError):
    """Fail-closed input, role, identity, or resource error."""


def require(condition, message):
    if not condition:
        raise CountError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate_limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    result = {}
    for key, ceiling in COMPILED_LIMITS.items():
        value = raw[key]
        require(type(value) is int and 1 <= value <= ceiling,
                key + " differs or exceeds compiled limit")
        result[key] = value
    return result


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
        "schema", "contract_id", "action_id", "roles", "limits"
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    bounds = validate_limits(spec["limits"])
    roles = spec["roles"]
    require(isinstance(roles, list) and roles, "roles missing")
    seen_roles, seen_parents, count = set(), set(), 0
    for role_entry in roles:
        require(isinstance(role_entry, dict)
                and set(role_entry) == {"role", "parents"},
                "role entry fields differ")
        role = role_entry["role"]
        require(role in ROLES, "only D0/V0 exclusions are supported; A is unsupported")
        require(role not in seen_roles, "role duplicated")
        seen_roles.add(role)
        require(isinstance(role_entry["parents"], list) and role_entry["parents"],
                "role parents missing")
        for parent in role_entry["parents"]:
            require(isinstance(parent, dict)
                    and set(parent) == {"parent_log", "path", "sha256"},
                    "parent entry fields differ")
            name = parent["parent_log"]
            require(isinstance(name, str) and PARENT.fullmatch(name) is not None,
                    "parent identity differs")
            require((role, name) not in seen_parents, "parent duplicated")
            seen_parents.add((role, name))
            require(Path(parent["path"]).is_absolute(), "exclusion path must be absolute")
            require(isinstance(parent["sha256"], str)
                    and SHA256.fullmatch(parent["sha256"]) is not None,
                    "exclusion SHA-256 differs")
            count += 1
    require(count <= bounds["max_files"], "exclusion file count exceeds limit")
    return spec, bounds


def read_parent(entry, role, bounds, deadline):
    path = Path(entry["path"])
    require(path.is_file() and not path.is_symlink(),
            "exclusion input must be a regular non-symlink file")
    require(path.stat().st_size <= bounds["max_input_bytes"],
            "exclusion input exceeds byte limit")
    require(time.monotonic() < deadline, "time limit exceeded before exclusion read")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "time limit exceeded during exclusion read")
    require(digest(data) == entry["sha256"], "exclusion SHA-256 mismatch")
    payload = json.loads(data)
    require(canonical(payload) + b"\n" == data,
            "exclusion input must use formal_data_boundary_v3 canonical bytes")
    require(isinstance(payload, dict) and set(payload) == {
        "parent_log", "exclusions", "A_future_validity"
    }, "exclusion payload fields differ")
    require(payload["parent_log"] == entry["parent_log"],
            "exclusion parent differs")
    require(payload["A_future_validity"] == "NOT_APPLICABLE",
            "D0/V0 exclusion provenance differs")
    require(isinstance(payload["exclusions"], list), "exclusion rows missing")
    counts = {}
    for row in payload["exclusions"]:
        require(time.monotonic() < deadline, "time limit exceeded during exclusion count")
        require(isinstance(row, dict) and set(row) == {
            "parent_log", "grid_timestamp_us", "reason"
        }, "exclusion row fields differ")
        require(row["parent_log"] == entry["parent_log"],
                "exclusion row parent differs")
        require(type(row["grid_timestamp_us"]) is int
                and row["grid_timestamp_us"] > 0,
                "exclusion grid timestamp differs")
        reason = row["reason"]
        require(isinstance(reason, str) and reason.strip(), "exclusion reason differs")
        counts[reason] = counts.get(reason, 0) + 1
    return counts, len(payload["exclusions"])


def run(spec, bounds):
    deadline = time.monotonic() + bounds["max_seconds"]
    total_rows = 0
    all_reasons = {}
    by_parent = []
    by_role = {}
    for role_entry in spec["roles"]:
        role = role_entry["role"]
        role_total = 0
        for parent in role_entry["parents"]:
            counts, count = read_parent(parent, role, bounds, deadline)
            total_rows += count
            require(total_rows <= bounds["max_rows"],
                    "exclusion row count exceeds limit")
            role_total += count
            for reason, amount in counts.items():
                all_reasons[reason] = all_reasons.get(reason, 0) + amount
            by_parent.append({
                "role": role,
                "parent_log": parent["parent_log"],
                "count": count,
                "by_reason": [{"reason": key, "count": counts[key]}
                              for key in sorted(counts)],
            })
        by_role[role] = role_total
    report = {
        "schema": REPORT_SCHEMA,
        "contract_id": CONTRACT_ID,
        "status": "COUNTED_D0_V0_ONLY",
        "roles": sorted(by_role),
        "total_count": total_rows,
        "by_role": {key: by_role[key] for key in sorted(by_role)},
        "by_reason": [{"reason": key, "count": all_reasons[key]}
                      for key in sorted(all_reasons)],
        "by_parent": sorted(by_parent, key=lambda row: (row["role"], row["parent_log"])),
        "A_exclusions_supported": False,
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
        encoded = run(spec, bounds)
    except (CountError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


