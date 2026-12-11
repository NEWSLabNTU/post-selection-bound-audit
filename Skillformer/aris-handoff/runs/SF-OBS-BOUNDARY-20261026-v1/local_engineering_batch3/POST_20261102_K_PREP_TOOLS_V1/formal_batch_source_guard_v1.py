"""Read-only batch-source guard for the a0b02/d0b05 preparation line.

Production mode hard-codes the user-supplied batch_sources SHA-256, rejects the
excluded D0 parent, and requires policy_expires_at >= cutoff + 3000 seconds.
The tool emits canonical JSON on stdout and never changes policy or inputs.

``synthetic-check`` exercises the same validator with an explicit synthetic
expected hash. It is not a production authorization path and marks its report.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_batch_source_guard_action_v1"
REPORT_SCHEMA = "skillformer_batch_source_guard_report_v1"
EXPECTED_BATCH_SOURCES_SHA256 = "e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd"
EXCLUDED_D0_PARENT = "2021.05.14.00.01.18_veh-30"
MIN_EXPIRY_MARGIN_SECONDS = 3000
ROLES = {"D0", "A"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {"max_seconds": 120, "max_batch_sources_bytes": 64 << 20,
                   "max_parents": 4096, "max_output_bytes": 1 << 20}


class GuardError(ValueError):
    """Fail-closed batch source, identity, time, or resource error."""


def require(condition, message):
    if not condition:
        raise GuardError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def parse_time(value, label):
    require(isinstance(value, str), label + " must be an ISO-8601 string")
    parsed = datetime.fromisoformat(value)
    require(parsed.tzinfo is not None and parsed.utcoffset() is not None,
            label + " must include a timezone")
    return parsed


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
        "schema", "contract_id", "action_id", "batch_sources_path", "role",
        "parent_logs", "cutoff", "policy_expires_at", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    require(Path(spec["batch_sources_path"]).is_absolute(),
            "batch_sources path must be absolute")
    require(spec["role"] in ROLES, "batch role must be D0 or A")
    parents = spec["parent_logs"]
    require(isinstance(parents, list) and parents
            and parents == sorted(set(parents))
            and all(isinstance(parent, str) and PARENT.fullmatch(parent)
                    for parent in parents),
            "parent_logs must be nonempty, sorted, unique formal identities")
    bounds = validate_limits(spec["limits"])
    require(len(parents) <= bounds["max_parents"], "parent count exceeds limit")
    return spec, bounds


def read_batch_sources(path, bounds, deadline):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(),
            "batch_sources must be a regular non-symlink file")
    before = path.stat()
    require(before.st_size <= bounds["max_batch_sources_bytes"],
            "batch_sources exceeds byte limit")
    require(time.monotonic() < deadline, "time limit exceeded before source read")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "time limit exceeded during source read")
    after = path.stat()
    require((before.st_size, before.st_mtime_ns) ==
            (after.st_size, after.st_mtime_ns),
            "batch_sources changed during read")
    return digest(data), len(data)


def run(spec, bounds, expected_source_sha256, *, synthetic_mode):
    require(isinstance(expected_source_sha256, str)
            and SHA256.fullmatch(expected_source_sha256) is not None,
            "expected batch_sources SHA-256 differs")
    deadline = time.monotonic() + bounds["max_seconds"]
    observed, size = read_batch_sources(spec["batch_sources_path"], bounds, deadline)
    require(observed == expected_source_sha256,
            "batch_sources SHA-256 is not the required value")
    if spec["role"] == "D0":
        require(EXCLUDED_D0_PARENT not in spec["parent_logs"],
                "excluded parent is present in the D0 batch")
    cutoff = parse_time(spec["cutoff"], "cutoff")
    expiry = parse_time(spec["policy_expires_at"], "policy_expires_at")
    required_expiry = cutoff + timedelta(seconds=MIN_EXPIRY_MARGIN_SECONDS)
    require(expiry >= required_expiry,
            "policy_expires_at is earlier than cutoff plus 3000 seconds")
    report = {
        "schema": REPORT_SCHEMA, "contract_id": CONTRACT_ID,
        "action_id": spec["action_id"], "status": "PASS",
        "mode": "SYNTHETIC" if synthetic_mode else "PRODUCTION",
        "batch_sources_sha256": observed, "batch_sources_bytes": size,
        "role": spec["role"], "parent_count": len(spec["parent_logs"]),
        "excluded_D0_parent_absent": (spec["role"] != "D0"
                                      or EXCLUDED_D0_PARENT not in spec["parent_logs"]),
        "minimum_expiry_margin_seconds": MIN_EXPIRY_MARGIN_SECONDS,
        "observed_expiry_margin_seconds": int((expiry - cutoff).total_seconds()),
        "policy_or_input_modified": False,
    }
    encoded = canonical(report)
    require(len(encoded) <= bounds["max_output_bytes"],
            "report exceeds output byte limit")
    return encoded


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    sub = result.add_subparsers(dest="mode", required=True)
    production = sub.add_parser("check")
    synthetic = sub.add_parser("synthetic-check")
    for target in (production, synthetic):
        target.add_argument("--spec", type=Path, required=True)
        target.add_argument("--spec-sha256", required=True)
    synthetic.add_argument("--synthetic-expected-batch-sources-sha256", required=True)
    return result


def main(argv=None):
    try:
        args = parser().parse_args(argv)
        spec, bounds = load_spec(args.spec, args.spec_sha256)
        synthetic = args.mode == "synthetic-check"
        expected = (args.synthetic_expected_batch_sources_sha256 if synthetic
                    else EXPECTED_BATCH_SOURCES_SHA256)
        encoded = run(spec, bounds, expected, synthetic_mode=synthetic)
    except (GuardError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
