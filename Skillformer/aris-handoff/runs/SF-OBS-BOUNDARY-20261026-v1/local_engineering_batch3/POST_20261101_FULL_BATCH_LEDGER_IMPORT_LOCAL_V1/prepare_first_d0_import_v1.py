"""Prepare (but never execute) the legacy first-D0 ledger import.

The local positive path reads JSON evidence only.  It does not read stdout,
stderr, GNU time text, any DB/map, or any numeric array.  Those non-JSON pins are
carried forward for the separately approved server-side receipt-v2 action.
The output is a readiness/migration draft, not a receipt and not a ledger update.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import stat
import sys
from pathlib import Path, PurePosixPath


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FIRST_PARENT = "2021.05.14.00.01.18_veh-30"
FIRST_ATTEMPT = "first_d0_extract_v1_20261031_attempt1"
SHA = re.compile(r"[0-9a-f]{64}")
MAX_JSON = 8 << 20
PIN_KEYS = frozenset({"path", "sha256"})
SPEC_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "attempt_id",
                       "ledger_tool", "receipt_tool", "authoritative_ledger",
                       "original_request", "original_policy", "json_evidence",
                       "deferred_non_json_evidence", "expected", "remote_paths",
                       "created_at_utc"})
JSON_EVIDENCE_KEYS = frozenset({"summary", "inputs_manifest", "targets_manifest",
                                "exclusions", "supervisor_receipt", "stat_report",
                                "map_report", "review_meta"})
DEFERRED_KEYS = frozenset({"stdout", "stderr", "gnu_time", "exit_code",
                           "acceptance_report", "completion_record", "review_response"})
EXPECTED_KEYS = frozenset({"records", "exclusions", "shard_bytes", "map_bytes",
                           "read_bytes", "rchar", "output_bytes", "request_sha256",
                           "policy_sha256", "freeze_sha256", "parents_sha256",
                           "contract_sha256", "review_086_response_sha256"})
REMOTE_KEYS = frozenset({"attempt_root", "role_output_dir", "receipt_work_root",
                         "stat_report", "map_report"})
REMOTE_PREFIX = PurePosixPath("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")


class Refused(ValueError):
    """The JSON-only legacy import preparation is incomplete or inconsistent."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def valid_pin(pin):
    return (isinstance(pin, dict) and set(pin) == PIN_KEYS
            and isinstance(pin.get("path"), str) and Path(pin["path"]).is_absolute()
            and valid_sha(pin.get("sha256")))


def read_regular(path, expected_sha, what, max_bytes=MAX_JSON):
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink(), what + " path differs")
    try:
        info = os.lstat(path)
    except OSError as exc:
        raise Refused(what + " is unavailable: " + str(exc)) from exc
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= max_bytes,
            what + " must be a bounded single-link regular file")
    raw = path.read_bytes()
    require(valid_sha(expected_sha) and digest(raw) == expected_sha, what + " SHA-256 differs")
    return raw


def read_json_pin(pin, what, canonical_required=False):
    require(valid_pin(pin), what + " pin differs")
    require(Path(pin["path"]).suffix.lower() != ".npy", what + " must not be a numeric array")
    raw = read_regular(pin["path"], pin["sha256"], what)
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def check_deferred_pin(pin, what):
    """Check only file identity metadata; deliberately do not read non-JSON bytes."""
    require(valid_pin(pin), what + " deferred pin differs")
    path = Path(pin["path"])
    require(path.suffix.lower() != ".npy" and path.is_absolute() and not path.is_symlink(),
            what + " may not name an array or symlink")
    try:
        info = os.lstat(path)
    except OSError as exc:
        raise Refused(what + " deferred evidence is unavailable: " + str(exc)) from exc
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= MAX_JSON,
            what + " deferred evidence is not a bounded single-link regular file")
    return {"path": str(path), "sha256": pin["sha256"], "size_bytes": info.st_size,
            "content_rehashed_by_this_json_only_preparation": False}


def load_tool(pin, module_prefix, required_names):
    require(valid_pin(pin), module_prefix + " tool pin differs")
    path = Path(pin["path"])
    read_regular(path, pin["sha256"], module_prefix + " tool", 2 << 20)
    parent = str(path.parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    name = module_prefix + "_" + pin["sha256"][:12]
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, module_prefix + " tool cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(all(hasattr(module, item) for item in required_names), module_prefix + " tool API differs")
    return module


def posix_under_root(text, what):
    require(isinstance(text, str) and text.startswith("/"), what + " must be an absolute POSIX path")
    path = PurePosixPath(text)
    require(path == REMOTE_PREFIX or REMOTE_PREFIX in path.parents,
            what + " escapes the dedicated server work root")
    require(".." not in path.parts, what + " contains parent traversal")
    return path


def validate_spec(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_first_d0_import_preparation_spec_v1"
            and spec["contract_id"] == CONTRACT and spec["role"] == "D0"
            and spec["parent_log"] == FIRST_PARENT and spec["attempt_id"] == FIRST_ATTEMPT,
            "first-D0 import spec identity differs")
    require(valid_pin(spec["authoritative_ledger"]) and valid_pin(spec["ledger_tool"])
            and valid_pin(spec["receipt_tool"]) and valid_pin(spec["original_request"])
            and valid_pin(spec["original_policy"]), "first-D0 import control pin differs")
    require(isinstance(spec["json_evidence"], dict)
            and set(spec["json_evidence"]) == JSON_EVIDENCE_KEYS
            and all(valid_pin(pin) for pin in spec["json_evidence"].values()),
            "JSON evidence pins differ")
    require(isinstance(spec["deferred_non_json_evidence"], dict)
            and set(spec["deferred_non_json_evidence"]) == DEFERRED_KEYS
            and all(valid_pin(pin) for pin in spec["deferred_non_json_evidence"].values()),
            "deferred evidence pins differ")
    expected = spec["expected"]
    require(isinstance(expected, dict) and set(expected) == EXPECTED_KEYS
            and all(type(expected[key]) is int and expected[key] > 0
                    for key in ("records", "exclusions", "shard_bytes", "map_bytes",
                                "read_bytes", "rchar", "output_bytes"))
            and all(valid_sha(expected[key]) for key in
                    ("request_sha256", "policy_sha256", "freeze_sha256", "parents_sha256",
                     "contract_sha256", "review_086_response_sha256")),
            "expected first-D0 bindings differ")
    require(expected["read_bytes"] == expected["shard_bytes"] + expected["map_bytes"] + (2 << 30)
            and expected["rchar"] == 4 * (expected["shard_bytes"] + expected["map_bytes"]) + (512 << 20),
            "legacy hard-limit formula differs")
    remote = spec["remote_paths"]
    require(isinstance(remote, dict) and set(remote) == REMOTE_KEYS, "remote path fields differ")
    attempt = posix_under_root(remote["attempt_root"], "attempt root")
    role_dir = posix_under_root(remote["role_output_dir"], "role output directory")
    receipt_root = posix_under_root(remote["receipt_work_root"], "receipt work root")
    stat_path = posix_under_root(remote["stat_report"], "remote stat report")
    map_path = posix_under_root(remote["map_report"], "remote map report")
    require(role_dir == attempt / "formal_output" / "D0", "role output directory differs from attempt root")
    require(receipt_root != attempt and receipt_root.name, "receipt work root must be a new directory")
    require(stat_path.name == "stat_report.json" and map_path.name == "report.json",
            "remote engineering report filenames differ")
    require(isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "preparation creation time is missing")


def validate_json_evidence(spec, ledger_tool, receipt_tool):
    expected = spec["expected"]
    request, _ = read_json_pin(spec["original_request"], "original request")
    policy, _ = read_json_pin(spec["original_policy"], "original policy")
    require(spec["original_request"]["sha256"] == expected["request_sha256"]
            and spec["original_policy"]["sha256"] == expected["policy_sha256"],
            "original request/policy pins differ from expected values")
    require(request.get("schema") == "skillformer_formal_extraction_request_v5"
            and request.get("contract_id") == CONTRACT and request.get("role") == "D0"
            and request.get("parent_logs") == [FIRST_PARENT] and request.get("targets") is True,
            "original request identity/boundary differs")
    require(request.get("hard_limit_inputs") == {"map_bytes": expected["map_bytes"],
                                                  "shard_bytes": expected["shard_bytes"]},
            "original request hard-limit inputs differ")
    extraction_policy = policy.get("formal_data_extraction", {})
    require(policy.get("schema") == "skillformer_formal_data_extraction_control_policy_v1"
            and extraction_policy.get("authorized") is True
            and extraction_policy.get("request_sha256") == expected["request_sha256"]
            and extraction_policy.get("roles") == ["D0"], "original policy identity differs")

    evidence = spec["json_evidence"]
    summary, summary_raw = read_json_pin(evidence["summary"], "summary", True)
    inputs, inputs_raw = read_json_pin(evidence["inputs_manifest"], "inputs manifest", True)
    targets, targets_raw = read_json_pin(evidence["targets_manifest"], "targets manifest", True)
    exclusions, _ = read_json_pin(evidence["exclusions"], "exclusions", True)
    supervisor, _ = read_json_pin(evidence["supervisor_receipt"], "supervisor receipt")
    review_meta, _ = read_json_pin(evidence["review_meta"], "review 086 meta")
    stat_report, _ = read_json_pin(evidence["stat_report"], "stat report")
    map_report, _ = read_json_pin(evidence["map_report"], "map report")

    controls = {"contract": expected["contract_sha256"], "freeze": expected["freeze_sha256"],
                "parents": expected["parents_sha256"], "policy": expected["policy_sha256"],
                "request": expected["request_sha256"]}
    require(summary.get("schema") == "skillformer_formal_extract_summary_v5"
            and summary.get("role") == "D0" and summary.get("parents") == 1
            and summary.get("records") == expected["records"]
            and summary.get("exclusions") == expected["exclusions"]
            and summary.get("input_sha256") == controls
            and summary.get("A_future_read") is False and summary.get("B_access") is False,
            "summary identity/counts/boundary differs")
    require(digest(inputs_raw) == summary.get("inputs_manifest_sha256")
            and digest(targets_raw) == summary.get("targets_manifest_sha256"),
            "summary does not bind both manifests")
    for manifest, kind in ((inputs, "inputs"), (targets, "targets")):
        parents = manifest.get("parents")
        require(manifest.get("schema") == "skillformer_formal_manifest_v5"
                and manifest.get("kind") == kind and manifest.get("role") == "D0"
                and manifest.get("record_count") == expected["records"]
                and manifest.get("control_sha256") == controls
                and isinstance(parents, list) and len(parents) == 1
                and parents[0].get("parent_log") == FIRST_PARENT
                and parents[0].get("records") == expected["records"],
                kind + " manifest identity/counts differ")
        files = parents[0].get("files")
        require(isinstance(files, dict) and files
                and all(isinstance(name, str) and name and valid_sha(value)
                        for name, value in files.items()), kind + " manifest array hashes differ")
    exclusion_pin = inputs["parents"][0].get("exclusions")
    require(isinstance(exclusion_pin, dict)
            and exclusion_pin.get("path") == "exclusions/" + FIRST_PARENT + ".json"
            and exclusion_pin.get("sha256") == evidence["exclusions"]["sha256"]
            and exclusions.get("parent_log") == FIRST_PARENT
            and isinstance(exclusions.get("exclusions"), list)
            and len(exclusions["exclusions"]) == expected["exclusions"],
            "exclusion JSON differs from the manifest/summary")

    limits = {key: expected[key] for key in ("shard_bytes", "map_bytes", "read_bytes",
                                              "rchar", "output_bytes")}
    receipt_tool.validate_supervisor(supervisor, limits)
    engineering = receipt_tool.validate_engineering_reports({
        "parent_log": FIRST_PARENT,
        "role": "D0",
        "expected_limits": limits,
        "stat_report": spec["json_evidence"]["stat_report"],
        "map_report": spec["json_evidence"]["map_report"],
        "control_sha256": controls,
    })
    require(stat_report.get("schema") == "skillformer_parent_shard_stat_report_v3"
            and map_report.get("schema") == "skillformer_server_parent_map_report_v4",
            "engineering report schema differs")
    require(review_meta.get("call_number") == 86 and review_meta.get("verdict") == "PASS"
            and review_meta.get("review_positive") is True
            and review_meta.get("review_independence") == "cross-family"
            and review_meta.get("response_sha256") == expected["review_086_response_sha256"]
            and review_meta.get("real_data_read") is False and review_meta.get("gpu") is False,
            "review 086 meta differs")

    ledger = ledger_tool.validate_ledger_chain(spec["authoritative_ledger"]["path"],
                                               spec["authoritative_ledger"]["sha256"])
    found = [row for row in ledger["entries"] if row["parent_log"] == FIRST_PARENT]
    require(ledger["role"] == "D0" and len(found) == 1
            and found[0]["state"] == "NOT_STARTED"
            and found[0]["active_attempt"] is None and found[0]["attempt_history"] == [],
            "legacy first D0 is absent or no longer a clean NOT_STARTED ledger entry")
    require(ledger["freeze_sha256"] == expected["freeze_sha256"]
            and ledger["parents_sha256"] == expected["parents_sha256"],
            "ledger freeze/parents bindings differ")
    require(summary_raw == canonical(summary), "summary canonical check regressed")
    return ledger, summary, engineering


def prepare(spec_path, spec_sha, output):
    spec, raw = read_json_pin({"path": str(Path(spec_path)), "sha256": spec_sha},
                              "preparation spec", True)
    require(digest(raw) == spec_sha, "preparation spec SHA-256 differs")
    validate_spec(spec)
    ledger_tool = load_tool(spec["ledger_tool"], "pinned_ledger_v2",
                            ("validate_ledger_chain",))
    receipt_tool = load_tool(spec["receipt_tool"], "pinned_receipt_v2",
                             ("validate_supervisor", "validate_engineering_reports"))
    ledger, summary, engineering = validate_json_evidence(spec, ledger_tool, receipt_tool)
    deferred = {name: check_deferred_pin(pin, name)
                for name, pin in spec["deferred_non_json_evidence"].items()}
    expected = spec["expected"]
    controls = {"contract": expected["contract_sha256"], "freeze": expected["freeze_sha256"],
                "parents": expected["parents_sha256"], "policy": expected["policy_sha256"],
                "request": expected["request_sha256"]}
    result = {
        "schema": "skillformer_first_d0_import_preparation_v1",
        "contract_id": CONTRACT,
        "status": "PREPARED_JSON_ONLY_NOT_AUTHORIZED",
        "spec_sha256": spec_sha,
        "role": "D0",
        "parent_log": FIRST_PARENT,
        "attempt_id": FIRST_ATTEMPT,
        "authoritative_ledger": spec["authoritative_ledger"],
        "authoritative_ledger_revision": ledger["revision"],
        "current_parent_state": "NOT_STARTED",
        "control_sha256": controls,
        "records": summary["records"],
        "exclusions": summary["exclusions"],
        "engineering_evidence": engineering,
        "json_evidence_verified": {name: pin["sha256"]
                                   for name, pin in spec["json_evidence"].items()},
        "deferred_non_json_evidence": deferred,
        "numeric_arrays_opened": False,
        "numeric_array_metadata_checked": False,
        "formal_parent_receipt_generated": False,
        "ledger_mutated": False,
        "server_connected": False,
        "remote_paths_for_future_separately_approved_action": spec["remote_paths"],
        "receipt_v2_requirements": {
            "tool": spec["receipt_tool"],
            "supervisor_schema": "skillformer_proc_io_supervisor_receipt_v4",
            "must_stat_each_manifest_array_without_opening_content": True,
            "must_rehash_all_non_json_evidence": True,
            "must_write_receipt_to_new_receipt_work_root": True,
            "must_not_modify_original_attempt_directory": True,
        },
        "ledger_transition_templates": [
            {"schema": "skillformer_extraction_ledger_transition_v2",
             "contract_id": CONTRACT, "role": "D0", "parent_log": FIRST_PARENT,
             "from_state": "NOT_STARTED", "to_state": "RUNNING",
             "attempt_id": FIRST_ATTEMPT, "occurred_at_utc": "<AFTER_USER_APPROVAL>",
             "request_sha256": expected["request_sha256"],
             "policy_sha256": expected["policy_sha256"], "record": None,
             "retry_approval": None},
            {"schema": "skillformer_extraction_ledger_transition_v2",
             "contract_id": CONTRACT, "role": "D0", "parent_log": FIRST_PARENT,
             "from_state": "RUNNING", "to_state": "ENGINEERING_ACCEPTED",
             "attempt_id": FIRST_ATTEMPT, "occurred_at_utc": "<AFTER_RECEIPT_READBACK>",
             "request_sha256": expected["request_sha256"],
             "policy_sha256": expected["policy_sha256"],
             "record": {"path": "<LOCAL_READBACK_PARENT_RECEIPT_V2_PATH>",
                        "sha256": "<LOCAL_READBACK_PARENT_RECEIPT_V2_SHA256>"},
             "retry_approval": None},
        ],
        "blocking_steps_before_real_import": [
            "cross-model review of this preparation tool and its synthetic tests must PASS",
            "user must separately approve the metadata-only server receipt-v2 action",
            "server must verify/upload the exact receipt-v2 tool and create a new receipt work root",
            "receipt-v2 must rehash non-JSON evidence and stat (not open) every manifest array",
            "receipt-v2 and its acceptance decision must be read back and reviewed",
            "user must separately authorize the two local ledger transitions against the then-current head",
        ],
        "created_at_utc": spec["created_at_utc"],
    }
    output = Path(output)
    require(output.is_absolute() and output.suffix == ".json" and output.parent.is_dir()
            and not os.path.lexists(output), "output must be a new absolute JSON path")
    with open(output, "xb") as handle:
        handle.write(canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: prepare_first_d0_import_v1.py SPEC SHA OUTPUT")
        result = prepare(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "parent_log": result["parent_log"],
                      "records": result["records"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
