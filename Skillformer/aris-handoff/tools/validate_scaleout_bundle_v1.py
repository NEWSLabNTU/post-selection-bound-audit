"""Fail-closed, local-only verifier for a prepared scale-out bundle.

The verifier opens JSON/control metadata only.  It never connects to a server,
opens DB/map/array content, mutates a ledger, or authorizes execution.  It
reconstructs the real v13 driver limits and v13 worker extraction argv, then
checks the bundle's embedded controls and local evidence path envelope.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import stat
import sys
import types
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
DRIVER_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
WORKER_SHA256 = "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"
FORMULA_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"
SPEC_KEYS = frozenset({
    "schema", "contract_id", "plan", "bundle_root", "batch_sources",
    "record_root", "max_local_evidence_path_length", "validation_time_utc",
    "created_at_utc",
})
EVIDENCE_NAMES = (
    "worker_argv.json", "worker.stdout.bin", "worker.stderr.bin",
    "handshake_timing.json", "parent_receipt.json", "limits.json",
    "worker_result.json",
)


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def load_exact(name, filename, expected):
    path = HERE / filename
    raw = path.read_bytes()
    require(digest(raw) == expected,
            "pinned bundle-verifier dependency differs: " + filename)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


driver = load_exact("_skillformer_bundle_driver_v13", "formal_scaleout_driver_v13.py",
                    DRIVER_SHA256)
worker = load_exact("_skillformer_bundle_worker_v13", "formal_scaleout_remote_worker_v13.py",
                    WORKER_SHA256)
formula = load_exact("_skillformer_bundle_rchar_formula_v4", "formal_rchar_formula_v4.py",
                     FORMULA_SHA256)


def read_plain_json(pin, what, canonical_required=True):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}
            and driver.valid_sha(pin.get("sha256")), what + " pin differs")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            what + " is not an absolute plain file")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= (32 << 20),
            what + " file identity/size differs")
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], what + " SHA-256 differs")
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value


def parse_time(value, what):
    require(isinstance(value, str) and value, what + " is missing")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(parsed.tzinfo is not None, what + " lacks a timezone")
    return parsed.astimezone(timezone.utc)


def local_control(bundle_root, parent, filename, expected_sha):
    path = bundle_root / parent / filename
    require(path.is_file() and not path.is_symlink(),
            "local embedded control is missing: " + filename)
    raw = path.read_bytes()
    require(digest(raw) == expected_sha,
            "local embedded control SHA differs: " + filename)
    return json.loads(raw), raw


def require_one_empty_cuda(argv):
    values = [token for token in argv if token.startswith("CUDA_VISIBLE_DEVICES=")]
    require(values == ["CUDA_VISIBLE_DEVICES="],
            "CUDA_VISIBLE_DEVICES token is not exactly one empty value")


def validate(spec_path, spec_sha, output):
    spec = read_plain_json({"path": str(Path(spec_path)), "sha256": spec_sha},
                           "bundle validation spec")
    require(set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_scaleout_bundle_validation_spec_v1"
            and spec["contract_id"] == CONTRACT,
            "bundle validation spec identity differs")
    bundle_root = Path(spec["bundle_root"])
    record_root = Path(spec["record_root"])
    require(bundle_root.is_absolute() and bundle_root.is_dir() and not bundle_root.is_symlink(),
            "bundle root differs")
    require(record_root.is_absolute() and record_root.parent.is_dir()
            and not record_root.is_symlink(), "record root envelope differs")
    max_length = spec["max_local_evidence_path_length"]
    require(type(max_length) is int and 1 <= max_length <= 240,
            "local evidence path ceiling differs")

    plan = read_plain_json(spec["plan"], "runtime plan")
    require(Path(spec["plan"]["path"]).resolve() == (bundle_root / "plan.json").resolve(),
            "runtime plan is outside the bundle root")
    require(set(plan) == driver.PLAN_KEYS
            and plan["schema"] == "skillformer_scaleout_batch_plan_v6"
            and plan["contract_id"] == CONTRACT,
            "runtime plan identity differs")
    sources = read_plain_json(spec["batch_sources"], "batch sources",
                              canonical_required=False)
    require(sources.get("schema") == "skillformer_scaleout_batch_sources_v1",
            "batch sources identity differs")
    require(plan["parents_csv"] == sources["parents_csv"]
            and plan["stat_report"] == sources["stat_report"]
            and plan["remote_worker"]["path"]
                == sources["remote_tools"]["worker"]["path"]
            and plan["remote_worker"]["sha256"]
                == sources["remote_tools"]["worker"]["sha256"]
            and plan["remote_worker"]["python"]
                == sources["remote_tools"]["python"],
            "plan differs from fixed batch sources")
    require(plan["remote_worker"]["sha256"] == WORKER_SHA256,
            "plan does not pin worker v13")

    now = parse_time(spec["validation_time_utc"], "validation time")
    driver.validate_clock_measurement(plan["clock_offset_measurement"],
                                      plan["server_clock_offset_seconds"], now)
    start = driver.parse_time(plan["true_start_deadline_utc"], "start deadline")
    mainline = driver.parse_time(plan["true_next_mainline_action_utc"], "mainline action")
    cutoff = driver.compute_start_cutoff(
        start, mainline, plan["mainline_time_clock_basis"],
        plan["server_clock_offset_seconds"])
    require(parse_time(plan["created_at_utc"], "plan creation time") < cutoff,
            "plan was created at or after its fixed start cutoff")
    binding = driver.clock_binding_sha256(
        start, mainline, plan["mainline_time_clock_basis"],
        plan["server_clock_offset_seconds"], plan["clock_safety_margin_seconds"])

    frozen = driver.load_frozen_parents(plan["parents_csv"], plan["work_root"], require)
    ledger = driver.ledger_v2.validate_ledger_chain(
        plan["role_ledger"]["path"], plan["role_ledger"]["sha256"])
    states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
    require(ledger["role"] == plan["role"]
            and ledger["parents_sha256"] == plan["parents_csv"]["sha256"]
            and ledger["freeze_sha256"] == plan["freeze_sha256"],
            "role ledger bindings differ")
    stat_report = read_plain_json(plan["stat_report"], "stat report")
    stat_rows = {row["parent_log"]: row for row in stat_report["parents"]}
    map_reports = {
        city: read_plain_json(pin, "map report " + city, canonical_required=False)
        for city, pin in plan["map_reports"].items()
    }
    stat_maps = {(row["location"], row["version"]): row
                 for row in stat_report["map_files"]}

    jobs = plan["jobs"]
    parents = [row.get("parent_log") for row in jobs]
    require(parents and len(parents) == len(set(parents)),
            "runtime parent list is empty or duplicated")
    checked = []
    longest = {"length": 0, "path": None}
    for index, job in enumerate(jobs, 1):
        require(set(job) == driver.JOB_KEYS, "runtime job fields differ")
        parent = job["parent_log"]
        frozen_row = frozen.get(parent)
        require(frozen_row is not None and frozen_row["role"] == plan["role"],
                "parent role differs from frozen table: " + parent)
        require(states.get(parent) == "NOT_STARTED",
                "parent is not NOT_STARTED in the pinned ledger: " + parent)
        stat_row = stat_rows.get(parent)
        require(isinstance(stat_row, dict)
                and stat_row["role"] == plan["role"]
                and stat_row["archive"] == frozen_row["archive"]
                and stat_row["city"] == frozen_row["city"],
                "parent stat/frozen identity differs: " + parent)
        map_report = map_reports[frozen_row["city"]]
        map_row = map_report["map"]
        stat_map = stat_maps[(map_row["location"], map_row["version"])]
        limits = driver.derive_limits(
            plan["role"], frozen_row["grid_points"], stat_row["total_size_bytes"],
            stat_map["size_bytes"])
        require(limits["rchar_limit"] == formula.rchar_limit_bytes(
            limits["shard_bytes"], limits["map_bytes"], limits["max_records"]),
            "rchar formula differs: " + parent)

        request_path = bundle_root / parent / "worker_request.json"
        require(request_path.is_file() and not request_path.is_symlink(),
                "local worker request is missing: " + parent)
        request_raw = request_path.read_bytes()
        require(digest(request_raw) == job["worker_request"]["sha256"],
                "worker request SHA differs: " + parent)
        request = json.loads(request_raw)
        require(request["parent_log"] == parent
                and request["role"] == plan["role"]
                and request["attempt_id"] == job["attempt_id"]
                and request["expected_limits"] == limits,
                "worker request identity/limits differ: " + parent)
        require(request["supervisor_tool"] == sources["remote_tools"]["supervisor"]
                and request["parent_receipt_tool"] == sources["remote_tools"]["receipt"]
                and request["extraction_tool"] == sources["remote_tools"]["extractor"],
                "worker tool SHA/path differs: " + parent)

        extraction, _ = local_control(
            bundle_root, parent, "extraction_request.json", job["request_sha256"])
        policy, _ = local_control(
            bundle_root, parent, "control_policy.json", job["policy_sha256"])
        require(request["extraction_controls"]["request"]["sha256"]
                == job["request_sha256"]
                and request["extraction_controls"]["policy"]["sha256"]
                == job["policy_sha256"]
                and request["control_sha256"]["request"] == job["request_sha256"]
                and request["control_sha256"]["policy"] == job["policy_sha256"],
                "embedded control binding differs: " + parent)
        require(extraction["role"] == plan["role"]
                and extraction["parent_logs"] == [parent]
                and extraction["max_records"] == limits["max_records"],
                "embedded extraction scope differs: " + parent)
        require(policy["formal_data_extraction"]["request_sha256"]
                == job["request_sha256"],
                "embedded policy/request binding differs: " + parent)

        attempt = PurePosixPath(request["attempt_root"])
        role_dir = PurePosixPath(request["role_output_dir"])
        evidence = request["evidence"]
        expected_argv = worker.expected_extraction_argv(
            request, limits, PurePosixPath(request["work_root"]), attempt, role_dir,
            evidence)
        require(request["extraction_argv"] == expected_argv,
                "expected_extraction_argv differs: " + parent)
        require_one_empty_cuda(request["extraction_argv"])
        driver.build_worker_argv(
            plan, job, limits, cutoff, plan["stat_report"]["sha256"],
            plan["map_reports"][frozen_row["city"]]["sha256"], binding)

        local_job_dir = record_root / (
            "%03d_%s_%s" % (index, parent, job["attempt_id"]))
        for filename in EVIDENCE_NAMES:
            candidate = str(local_job_dir / filename)
            if len(candidate) > longest["length"]:
                longest = {"length": len(candidate), "path": candidate}
            require(len(candidate) < max_length,
                    "local evidence path reaches the fixed ceiling: " + candidate)
        checked.append({
            "parent_log": parent,
            "role": plan["role"],
            "ledger_state": states[parent],
            "request_sha256": digest(request_raw),
            "rchar_limit": limits["rchar_limit"],
            "cuda_visible_devices_empty_exactly_once": True,
        })

    result = {
        "schema": "skillformer_scaleout_bundle_validation_v1",
        "contract_id": CONTRACT,
        "status": "BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED",
        "plan_sha256": spec["plan"]["sha256"],
        "role": plan["role"],
        "parent_count": len(checked),
        "parent_order": parents,
        "parents_lexicographically_sorted": parents == sorted(parents),
        "start_cutoff_utc": cutoff.isoformat(),
        "worker_checks": checked,
        "longest_local_evidence_path": longest,
        "max_local_evidence_path_length_exclusive": max_length,
        "driver_sha256": DRIVER_SHA256,
        "worker_sha256": WORKER_SHA256,
        "rchar_formula_sha256": FORMULA_SHA256,
        "numeric_arrays_opened": False,
        "server_connected": False,
        "execution_authorized": False,
        "created_at_utc": spec["created_at_utc"],
    }
    output = Path(output)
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
                "usage: validate_scaleout_bundle_v1.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "parent_count": result["parent_count"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
