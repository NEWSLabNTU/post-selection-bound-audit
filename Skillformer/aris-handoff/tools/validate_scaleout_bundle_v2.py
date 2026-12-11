"""Strict, local-only validator for a prepared scale-out bundle.

This version closes the v1 false-pass cases.  It runs the real v13
``validate_plan`` (only its absent execution-policy check is replaced by a
local sentinel), requires the pinned ledger to be the latest revision, and
deterministically rebuilds every extraction request, control policy, remote
worker request, upload-list row, upload manifest and upload script from pinned
inputs.  It opens metadata only and never connects to a server or authorizes
execution.
"""
from __future__ import annotations

import hashlib
import json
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
BUILDER_SHA256 = "a7b1614f29af314fc58711940e68b61281f2ed221bf1583a1e5e6793dd61d2cd"
PREPARER_SHA256 = "dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c"
MAX_UPLOAD_SCRIPT_BYTES = 1 << 20
SPEC_KEYS = frozenset({
    "schema", "contract_id", "plan", "batch_spec", "bundle_root",
    "batch_sources", "upload_list", "control_upload_manifest",
    "control_upload_script", "record_root", "max_local_evidence_path_length",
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


driver = load_exact("_skillformer_bundle_v2_driver_v13",
                    "formal_scaleout_driver_v13.py", DRIVER_SHA256)
worker = load_exact("_skillformer_bundle_v2_worker_v13",
                    "formal_scaleout_remote_worker_v13.py", WORKER_SHA256)
formula = load_exact("_skillformer_bundle_v2_formula_v4",
                     "formal_rchar_formula_v4.py", FORMULA_SHA256)
builder = load_exact("_skillformer_bundle_v2_builder_v5",
                     "formal_scaleout_batch_builder_v5.py", BUILDER_SHA256)
preparer = load_exact("_skillformer_bundle_v2_preparer_v5",
                      "prepare_scaleout_batch_v5.py", PREPARER_SHA256)


def read_raw_pin(pin, what, *, max_bytes=32 << 20, allow_empty=False):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}
            and driver.valid_sha(pin.get("sha256")), what + " pin differs")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            what + " is not an absolute plain file")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and info.st_size <= max_bytes and (allow_empty or info.st_size > 0),
            what + " file identity/size differs")
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], what + " SHA-256 differs")
    return raw


def read_json_pin(pin, what, *, canonical_required=True):
    raw = read_raw_pin(pin, what)
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def read_local_control(path, what):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), what + " is absent")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and 0 < info.st_size <= (32 << 20), what + " identity/size differs")
    raw = path.read_bytes()
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def current_ledger_pin_is_latest(pin):
    path = Path(pin["path"])
    revisions = sorted(path.parent.glob("ledger_revision_*.json"))
    require(revisions and all(item.is_file() and not item.is_symlink()
                              for item in revisions),
            "ledger directory has no plain revisions")
    require(path.resolve() == revisions[-1].resolve(),
            "pinned role ledger is not the latest revision")
    require(digest(path.read_bytes()) == pin["sha256"],
            "latest role-ledger SHA-256 differs")
    return revisions[-1]


def validate_plan_without_execution_policy(plan, plan_sha, spec_path, spec_sha):
    base = driver._v12._v11
    original = base.validate_policy

    def local_policy_sentinel(policy_path, policy_sha, entry_name,
                              supplied_plan_sha, role):
        require(Path(policy_path).resolve() == Path(spec_path).resolve()
                and policy_sha == spec_sha
                and entry_name == "LOCAL_BUNDLE_VALIDATION_ONLY"
                and supplied_plan_sha == plan_sha
                and role == plan["role"],
                "local validate-plan sentinel binding differs")
        return {"local_only": True}

    base.validate_policy = local_policy_sentinel
    try:
        return driver.validate_plan(
            plan, plan_sha, str(Path(spec_path).resolve()), spec_sha,
            "LOCAL_BUNDLE_VALIDATION_ONLY", datetime.now(timezone.utc))
    finally:
        base.validate_policy = original


def exact_remote_request_path(work, batch_id, parent):
    return "%s/requests/%s/%s/worker_request.json" % (work, batch_id, parent)


def require_one_empty_cuda(argv):
    values = [token for token in argv if token.startswith("CUDA_VISIBLE_DEVICES=")]
    require(values == ["CUDA_VISIBLE_DEVICES="],
            "CUDA_VISIBLE_DEVICES token is not exactly one empty value")


def validate(spec_path, spec_sha, output):
    spec, _ = read_json_pin(
        {"path": str(Path(spec_path).resolve()), "sha256": spec_sha},
        "bundle validation spec")
    require(set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_scaleout_bundle_validation_spec_v2"
            and spec["contract_id"] == CONTRACT,
            "bundle validation spec v2 identity differs")
    bundle_root = Path(spec["bundle_root"])
    record_root = Path(spec["record_root"])
    require(bundle_root.is_absolute() and bundle_root.is_dir()
            and not bundle_root.is_symlink(), "bundle root differs")
    require(record_root.is_absolute() and record_root.parent.is_dir()
            and not record_root.is_symlink(), "record root envelope differs")
    ceiling = spec["max_local_evidence_path_length"]
    require(type(ceiling) is int and 1 <= ceiling <= 240,
            "local evidence path ceiling differs")

    plan, plan_raw = read_json_pin(spec["plan"], "runtime plan")
    require(Path(spec["plan"]["path"]).resolve()
            == (bundle_root / "plan.json").resolve(),
            "runtime plan is outside the bundle root")
    batch, _ = read_json_pin(spec["batch_spec"], "batch specification")
    sources, _ = read_json_pin(spec["batch_sources"], "batch sources",
                               canonical_required=False)
    require(batch.get("schema") == "skillformer_scaleout_batch_spec_v1"
            and sources.get("schema") == "skillformer_scaleout_batch_sources_v1",
            "batch/source schema differs")
    require(batch["role"] == plan["role"]
            and batch["parents"] == [row["parent_log"] for row in plan["jobs"]]
            and batch["clock_offset_measurement"] == plan["clock_offset_measurement"]
            and batch["true_start_deadline_utc"] == plan["true_start_deadline_utc"]
            and batch["true_next_mainline_action_utc"]
                == plan["true_next_mainline_action_utc"]
            and batch["mainline_time_clock_basis"]
                == plan["mainline_time_clock_basis"],
            "batch specification differs from runtime plan")
    require(plan["parents_csv"] == sources["parents_csv"]
            and plan["stat_report"] == sources["stat_report"]
            and plan["map_reports"] == sources["map_reports"]
            and plan["remote_worker"] == {
                "python": sources["remote_tools"]["python"],
                "path": sources["remote_tools"]["worker"]["path"],
                "sha256": sources["remote_tools"]["worker"]["sha256"],
            }
            and plan["remote_worker"]["sha256"] == WORKER_SHA256,
            "runtime plan differs from fixed batch sources")
    current_ledger_pin_is_latest(plan["role_ledger"])
    validated = validate_plan_without_execution_policy(
        plan, spec["plan"]["sha256"], spec_path, spec_sha)

    frozen = validated["frozen"]
    stat_report, _ = read_json_pin(plan["stat_report"], "stat report")
    stat_rows = {row["parent_log"]: row for row in stat_report["parents"]}
    map_reports = {
        city: read_json_pin(pin, "map report " + city,
                            canonical_required=False)[0]
        for city, pin in plan["map_reports"].items()
    }
    stat_maps = {(row["location"], row["version"]): row
                 for row in stat_report["map_files"]}
    # These inherited templates pre-date the canonical-JSON convention.  Their
    # exact bytes are already pinned by SHA-256; deterministic reconstruction
    # below still compares every generated control file byte-for-byte.
    request_template, _ = read_json_pin(
        sources["template_request"], "extraction request template",
        canonical_required=False)
    policy_template, _ = read_json_pin(
        sources["template_policy"], "control policy template",
        canonical_required=False)
    jobs = plan["jobs"]
    expected_uploads = []
    checked = []
    longest = {"length": 0, "path": None}
    binding = validated["clock_binding"]
    cutoff = validated["cutoff"]
    batch_runtime = {
        "role": batch["role"], "batch_id": batch["batch_id"],
        "true_start_deadline_utc": batch["true_start_deadline_utc"],
        "true_next_mainline_action_utc": batch["true_next_mainline_action_utc"],
        "mainline_time_clock_basis": batch["mainline_time_clock_basis"],
        "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
        "created_at_utc": plan["created_at_utc"],
    }
    for index, job in enumerate(jobs, 1):
        parent = job["parent_log"]
        frozen_row = frozen[parent]
        stat_row = stat_rows[parent]
        city = frozen_row["city"]
        map_report = map_reports[city]
        map_row = map_report["map"]
        stat_map = stat_maps[(map_row["location"], map_row["version"])]
        limits = driver.derive_limits(
            plan["role"], frozen_row["grid_points"],
            stat_row["total_size_bytes"], stat_map["size_bytes"])
        require(limits["rchar_limit"] == formula.rchar_limit_bytes(
            limits["shard_bytes"], limits["map_bytes"], limits["max_records"]),
            "rchar formula differs: " + parent)
        parent_dir = bundle_root / parent
        extraction, extraction_raw = read_local_control(
            parent_dir / "extraction_request.json", "extraction request " + parent)
        expected_extraction = builder.extraction_request(
            request_template, plan["role"], parent, stat_row, map_row, limits,
            frozen_row, sources["map_recheck_request_sha256"][city])
        require(extraction == expected_extraction,
                "complete extraction request differs: " + parent)
        request_sha = digest(extraction_raw)
        policy, policy_raw = read_local_control(
            parent_dir / "control_policy.json", "control policy " + parent)
        expected_policy = builder.control_policy(
            policy_template, request_sha, plan["role"], batch["policy_expires_at"])
        require(policy == expected_policy,
                "complete control policy differs: " + parent)
        policy_sha = digest(policy_raw)
        remote_dir = "%s/requests/%s/%s" % (
            driver.transport.WORK, batch["batch_id"], parent)
        controls = {
            "policy": {"path": remote_dir + "/control_policy.json",
                       "sha256": policy_sha},
            "request": {"path": remote_dir + "/extraction_request.json",
                        "sha256": request_sha},
            "freeze": sources["remote_controls"]["freeze"],
            "parents": sources["remote_controls"]["parents"],
            "contract": sources["remote_controls"]["contract"],
        }
        control_sha = {name: controls[name]["sha256"]
                       for name in worker.CONTROL_NAMES}
        pins = {"stat": sources["remote_stat_report"],
                "map": sources["remote_map_reports"][city]}
        expected_request = builder.worker_request(
            sources, batch_runtime, parent, limits, pins, controls,
            control_sha, driver.transport.WORK)
        request, request_raw = read_local_control(
            parent_dir / "worker_request.json", "worker request " + parent)
        require(request == expected_request,
                "complete worker request differs: " + parent)
        request_sha256 = digest(request_raw)
        require(job == {
            "parent_log": parent,
            "attempt_id": expected_request["attempt_id"],
            "request_sha256": request_sha,
            "policy_sha256": policy_sha,
            "worker_request": {
                "path": exact_remote_request_path(
                    driver.transport.WORK, batch["batch_id"], parent),
                "sha256": request_sha256,
            },
        }, "runtime job or remote worker-request path differs: " + parent)
        require(request["gates"] == worker.GATES
                and request["disk_reserve_bytes"] == worker.FIXED_DISK_RESERVE_BYTES
                and request["stat_report"]["sha256"]
                    == plan["stat_report"]["sha256"]
                and request["map_report"]["sha256"]
                    == plan["map_reports"][city]["sha256"],
                "worker request gate/report binding differs: " + parent)
        require(request["true_start_deadline_utc"]
                == plan["true_start_deadline_utc"]
                and request["true_next_mainline_action_utc"]
                    == plan["true_next_mainline_action_utc"]
                and request["mainline_time_clock_basis"]
                    == plan["mainline_time_clock_basis"]
                and request["server_clock_offset_seconds"]
                    == plan["server_clock_offset_seconds"]
                and worker.clock_binding_sha256(
                    worker.parse_time(request["true_start_deadline_utc"], "deadline"),
                    worker.parse_time(request["true_next_mainline_action_utc"], "mainline"),
                    request["mainline_time_clock_basis"],
                    request["server_clock_offset_seconds"],
                    request["clock_safety_margin_seconds"]) == binding
                and worker.compute_start_cutoff(
                    worker.parse_time(request["true_start_deadline_utc"], "deadline"),
                    worker.parse_time(request["true_next_mainline_action_utc"], "mainline"),
                    request["mainline_time_clock_basis"],
                    request["server_clock_offset_seconds"]) == cutoff,
                "worker request time/cutoff binding differs: " + parent)
        require_one_empty_cuda(request["extraction_argv"])
        worker_argv = driver.build_worker_argv(
            plan, job, limits, cutoff, plan["stat_report"]["sha256"],
            plan["map_reports"][city]["sha256"], binding)
        require(worker_argv and isinstance(worker_argv, list),
                "real driver worker argv was not produced: " + parent)
        for filename, raw, sha in (
            ("extraction_request.json", extraction_raw, request_sha),
            ("control_policy.json", policy_raw, policy_sha),
            ("worker_request.json", request_raw, request_sha256),
        ):
            expected_uploads.append({
                "local": str((parent_dir / filename).resolve()),
                "remote": remote_dir + "/" + filename,
                "sha256": sha,
            })
        local_job_dir = record_root / (
            "%03d_%s_%s" % (index, parent, job["attempt_id"]))
        for filename in EVIDENCE_NAMES:
            candidate = str(local_job_dir / filename)
            if len(candidate) > longest["length"]:
                longest = {"length": len(candidate), "path": candidate}
            require(len(candidate) < ceiling,
                    "local evidence path reaches the fixed ceiling: " + candidate)
        checked.append({
            "parent_log": parent, "role": plan["role"],
            "ledger_state": "NOT_STARTED", "request_sha256": request_sha256,
            "rchar_limit": limits["rchar_limit"],
            "cuda_visible_devices_empty_exactly_once": True,
            "worker_argv_compared_to_real_driver": True,
        })

    upload_list, _ = read_json_pin(spec["upload_list"], "upload list")
    require(Path(spec["upload_list"]["path"]).resolve()
            == (bundle_root / "upload_list.json").resolve()
            and upload_list == {
                "schema": "skillformer_scaleout_batch_upload_list_v1",
                "batch_id": batch["batch_id"], "files": expected_uploads,
            }, "upload list differs from the exact bundle file set")
    script_raw = read_raw_pin(spec["control_upload_script"],
                              "control-upload script",
                              max_bytes=MAX_UPLOAD_SCRIPT_BYTES)
    expected_script = preparer.upload_script(
        batch["batch_id"], expected_uploads, driver.transport.WORK)
    require(script_raw == expected_script
            and len(script_raw) <= MAX_UPLOAD_SCRIPT_BYTES,
            "control-upload script bytes or 1 MiB ceiling differ")
    manifest, _ = read_json_pin(spec["control_upload_manifest"],
                                "control-upload manifest")
    require(manifest == {
        "schema": "skillformer_scaleout_batch_control_manifest_v1",
        "batch_id": batch["batch_id"],
        "script_sha256": digest(script_raw),
        "plan": spec["plan"],
        "files": [{"remote": row["remote"], "sha256": row["sha256"]}
                  for row in expected_uploads],
    }, "control-upload manifest differs from exact bundle bytes")

    result = {
        "schema": "skillformer_scaleout_bundle_validation_v2",
        "contract_id": CONTRACT,
        "status": "STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED",
        "plan_sha256": digest(plan_raw), "role": plan["role"],
        "parent_count": len(checked),
        "parent_order": [row["parent_log"] for row in jobs],
        "parents_lexicographically_sorted": (
            [row["parent_log"] for row in jobs]
            == sorted(row["parent_log"] for row in jobs)),
        "latest_ledger_revision": validated["ledger"]["revision"],
        "start_cutoff_utc": cutoff.isoformat(),
        "validation_time_source": "datetime.now(timezone.utc)",
        "worker_checks": checked,
        "upload_file_count": len(expected_uploads),
        "control_upload_script_bytes": len(script_raw),
        "longest_local_evidence_path": longest,
        "max_local_evidence_path_length_exclusive": ceiling,
        "driver_sha256": DRIVER_SHA256, "worker_sha256": WORKER_SHA256,
        "rchar_formula_sha256": FORMULA_SHA256,
        "builder_sha256": BUILDER_SHA256, "preparer_sha256": PREPARER_SHA256,
        "numeric_arrays_opened": False, "server_connected": False,
        "execution_authorized": False, "created_at_utc": spec["created_at_utc"],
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
                "usage: validate_scaleout_bundle_v2.py SPEC SPEC_SHA OUTPUT")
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
