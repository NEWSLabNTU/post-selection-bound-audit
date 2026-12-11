"""Fail-closed static checks shared by prepared scale-out batches.

This validator authorizes nothing and performs no network or data access.  It
pins the reviewed batch-sources identity, applies the real driver-v13 cutoff
formula, rejects the historically deferred first D0 parent, and requires every
per-parent control policy to remain valid for at least one complete 3,000 s
worker window after the computed start cutoff.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from datetime import timedelta
from pathlib import Path


HERE = Path(__file__).resolve().parent
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
BATCH_SOURCES_V3_SHA256 = "e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd"
DEFERRED_FIRST_D0 = "2021.05.14.00.01.18_veh-30"
MIN_EXPIRY_AFTER_CUTOFF_SECONDS = 3000


class Refused(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def load_driver():
    path = HERE / "formal_scaleout_driver_v13.py"
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DRIVER_V13_SHA256,
            "driver v13 SHA-256 differs")
    module = types.ModuleType("_skillformer_static_batch_check_driver_v13")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


driver = load_driver()


def read_pinned(pin, label):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"},
            label + " pin fields differ")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            label + " path is not an absolute regular non-symlink file")
    require(isinstance(pin["sha256"], str) and len(pin["sha256"]) == 64,
            label + " SHA-256 is malformed")
    require(digest(path) == pin["sha256"], label + " SHA-256 differs")
    return json.loads(path.read_bytes()), path


def validate(spec_path, expected_spec_sha256, output_path):
    spec_path = Path(spec_path)
    require(spec_path.is_absolute() and spec_path.is_file()
            and not spec_path.is_symlink(), "spec path differs")
    require(digest(spec_path) == expected_spec_sha256, "spec SHA-256 differs")
    spec = json.loads(spec_path.read_bytes())
    require(spec.get("schema") == "skillformer_scaleout_bundle_validation_spec_v2",
            "spec schema differs")

    sources_pin = spec.get("batch_sources")
    require(isinstance(sources_pin, dict)
            and sources_pin.get("sha256") == BATCH_SOURCES_V3_SHA256,
            "batch_sources SHA-256 is not the fixed reviewed v3 identity")
    _, sources_path = read_pinned(sources_pin, "batch_sources")

    batch_spec, batch_spec_path = read_pinned(spec.get("batch_spec"), "batch spec")
    plan, plan_path = read_pinned(spec.get("plan"), "plan")
    require(batch_spec.get("schema") == "skillformer_scaleout_batch_spec_v1",
            "batch spec schema differs")
    require(plan.get("schema") == "skillformer_scaleout_batch_plan_v6",
            "plan schema differs")

    role = batch_spec.get("role")
    parents = batch_spec.get("parents")
    require(role in {"D0", "V0", "A"} and plan.get("role") == role,
            "role differs")
    require(isinstance(parents, list) and parents
            and all(isinstance(value, str) and value for value in parents),
            "parent list differs")
    require(parents == sorted(parents) and len(parents) == len(set(parents)),
            "parent list is not unique lexicographic order")
    require([job.get("parent_log") for job in plan.get("jobs", [])] == parents,
            "plan jobs do not exactly match the parent list")
    if role == "D0":
        require(DEFERRED_FIRST_D0 not in parents,
                "historically deferred first D0 is present")

    for field in ("true_start_deadline_utc", "true_next_mainline_action_utc",
                  "mainline_time_clock_basis", "server_clock_offset_seconds"):
        require(batch_spec.get(field) == plan.get(field), field + " differs")
    require(plan.get("clock_safety_margin_seconds") == 300,
            "clock safety margin differs")
    start = driver.parse_time(plan["true_start_deadline_utc"],
                              "true start deadline")
    mainline = driver.parse_time(plan["true_next_mainline_action_utc"],
                                 "true next mainline action")
    cutoff = driver.compute_start_cutoff(
        start, mainline, plan["mainline_time_clock_basis"],
        plan["server_clock_offset_seconds"])
    expiry = driver.parse_time(batch_spec.get("policy_expires_at"),
                               "policy expiry")
    required_expiry = cutoff + timedelta(seconds=MIN_EXPIRY_AFTER_CUTOFF_SECONDS)
    require(expiry >= required_expiry,
            "policy_expires_at is earlier than cutoff plus 3000 seconds")

    bundle_root = Path(spec.get("bundle_root", ""))
    require(bundle_root.is_absolute() and bundle_root.is_dir()
            and not bundle_root.is_symlink(), "bundle root differs")
    policy_rows = []
    for parent in parents:
        policy_path = bundle_root / parent / "control_policy.json"
        require(policy_path.is_file() and not policy_path.is_symlink(),
                "control policy is missing: " + parent)
        job = next(job for job in plan["jobs"] if job["parent_log"] == parent)
        require(digest(policy_path) == job.get("policy_sha256"),
                "control policy SHA-256 differs: " + parent)
        value = json.loads(policy_path.read_bytes())
        control_expiry = value.get("formal_data_extraction", {}).get("expires_at")
        require(control_expiry == batch_spec["policy_expires_at"],
                "control policy expiry differs: " + parent)
        policy_rows.append({"parent_log": parent,
                            "policy_sha256": job["policy_sha256"]})

    result = {
        "schema": "skillformer_scaleout_batch_static_validation_v1",
        "status": "PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED",
        "batch_id": batch_spec.get("batch_id"),
        "role": role,
        "parent_count": len(parents),
        "batch_sources_path": str(sources_path),
        "batch_sources_sha256": BATCH_SOURCES_V3_SHA256,
        "batch_spec_path": str(batch_spec_path),
        "plan_path": str(plan_path),
        "start_cutoff_utc": cutoff.isoformat(),
        "policy_expires_at_utc": expiry.isoformat(),
        "minimum_required_expiry_utc": required_expiry.isoformat(),
        "expiry_margin_after_cutoff_seconds": int((expiry - cutoff).total_seconds()),
        "deferred_first_d0_absent": role != "D0" or DEFERRED_FIRST_D0 not in parents,
        "control_policies_checked": policy_rows,
        "server_connected": False,
        "execution_authorized": False,
    }
    output = Path(output_path)
    require(output.is_absolute() and output.suffix == ".json"
            and output.parent.is_dir() and not os.path.lexists(output),
            "output must be a new absolute JSON file")
    with open(output, "xb") as handle:
        handle.write(canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_scaleout_batch_static_v1.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError, StopIteration) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "batch_id": result["batch_id"],
                      "parent_count": result["parent_count"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
