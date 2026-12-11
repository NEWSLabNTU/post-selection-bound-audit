"""Full-chain, metadata-only validator for input-only A batches.

The validator reuses the reviewed generic ledger, control-upload, clock,
runtime, gate, handshake, resource and timeline checks, but deliberately does
not call the D0/V0-only plan tool.  It adds A-specific inputs-only checks and
binds the receipt tool and timeline payloads to explicit SHA allowlists.
Numeric arrays are never opened.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parent
FULL = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" /
        "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1")
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FULL_V1_SHA256 = "4cabf43f5fe75bc8773deb7222ae0f700371f7ae8ddee69a73be6d6254b4f310"
FULL_V2_SHA256 = "42ddca1df510bc544f7aabf24edeef4059157f613021ad79877575b877986c83"
EXTRACTOR_V5_SHA256 = "32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44"
RECEIPT_TOOL_SHA256 = frozenset({
    "8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab",
    "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863",
})
TIMELINE_SHA256 = frozenset({
    "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67",
    "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba",
    "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da",
    "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8",
})
SPEC_KEYS = frozenset({
    "schema", "contract_id", "role", "batch_id", "completion_mode",
    "ledger_tool", "receipt_tool", "pre_ledger", "post_ledger",
    "runtime_plan", "runtime_policy", "clock_measurement",
    "timeline_payloads", "batch_summary", "control_upload", "receipts",
    "created_at_utc",
})
ROW_KEYS = frozenset({
    "parent_log", "attempt_id", "request_sha256", "policy_sha256",
    "worker_request", "receipt", "worker_stdout", "worker_stderr",
    "handshake_timing", "limits", "extractor_grid",
})


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def load_exact_module(name, path, expected):
    raw = Path(path).read_bytes()
    require(digest(raw) == expected, "pinned A-validator dependency differs")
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


v1 = load_exact_module("validate_full_batch_acceptance_v1",
                       FULL / "validate_full_batch_acceptance_v1.py",
                       FULL_V1_SHA256)
v2 = load_exact_module("_skillformer_full_acceptance_v2_for_a",
                       FULL / "validate_full_batch_acceptance_v2.py",
                       FULL_V2_SHA256)


def valid_pin(pin):
    return v1.valid_pin(pin)


def read_json(pin, what, *, canonical_required=True):
    return v2.read_json(pin, what, canonical_required=canonical_required)


def validate_spec_shape(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_a_batch_acceptance_spec_v2"
            and spec["contract_id"] == CONTRACT and spec["role"] == "A"
            and spec["completion_mode"] == "COMPLETE"
            and isinstance(spec["batch_id"], str) and spec["batch_id"],
            "A acceptance spec v2 identity differs")
    for name in ("ledger_tool", "receipt_tool", "pre_ledger", "post_ledger",
                 "runtime_plan", "runtime_policy", "clock_measurement",
                 "batch_summary"):
        require(valid_pin(spec[name]), name + " pin differs")
    require(spec["receipt_tool"]["sha256"] in RECEIPT_TOOL_SHA256,
            "receipt tool SHA-256 is outside the approved v3/v4 allowlist")
    require(isinstance(spec["timeline_payloads"], list)
            and 1 <= len(spec["timeline_payloads"]) <= 4
            and all(valid_pin(pin) and pin["sha256"] in TIMELINE_SHA256
                    for pin in spec["timeline_payloads"])
            and len({pin["sha256"] for pin in spec["timeline_payloads"]})
                == len(spec["timeline_payloads"]),
            "timeline payload is not one of the four fixed SHA values")
    require(isinstance(spec["control_upload"], dict)
            and set(spec["control_upload"]) == v2.CONTROL_KEYS
            and all(valid_pin(pin) for pin in spec["control_upload"].values()),
            "control-upload evidence pins differ")
    require(isinstance(spec["receipts"], list) and spec["receipts"],
            "A receipt rows are missing")
    for row in spec["receipts"]:
        require(isinstance(row, dict) and set(row) == ROW_KEYS
                and v1.PARENT.fullmatch(row["parent_log"] or "")
                and isinstance(row["attempt_id"], str) and row["attempt_id"]
                and v1.valid_sha(row["request_sha256"])
                and v1.valid_sha(row["policy_sha256"])
                and all(valid_pin(row[name]) for name in (
                    "worker_request", "receipt", "worker_stdout",
                    "worker_stderr", "handshake_timing", "limits",
                    "extractor_grid")),
                "A runtime-evidence row differs")


def validate_a_receipt(receipt, parent, grid_count):
    require(receipt.get("status") == "ENGINEERING_ACCEPTED"
            and receipt.get("role") == "A"
            and receipt.get("parent_log") == parent,
            "A receipt identity/status differs")
    require(type(receipt.get("records")) is int and receipt["records"] >= 0
            and type(receipt.get("exclusion_count")) is int
            and receipt["exclusion_count"] >= 0
            and receipt["records"] + receipt["exclusion_count"] == grid_count,
            "A records plus exclusions do not equal the extractor grid")
    require(set(receipt.get("manifests", {})) == {"inputs"},
            "A receipt exposes a targets manifest or lacks inputs")
    require(receipt.get("code_sha256", {}).get("formal_data_extract_v5.py")
            == EXTRACTOR_V5_SHA256,
            "A receipt does not pin extractor v5")
    require(receipt.get("provenance", {}).get("target_validity_source")
            == "UNCHECKED_A_INPUT_ONLY",
            "A future-validity provenance differs")
    require(receipt.get("numeric_arrays_read_by_receipt") is False
            and receipt.get("arrays_checked") is False
            and receipt.get("scientific_conclusion") is False,
            "A receipt claims array access or a scientific conclusion")
    artifacts = receipt.get("numeric_artifacts")
    require(isinstance(artifacts, list)
            and all("/inputs/" in row.get("path", "").replace("\\", "/")
                    for row in artifacts),
            "A receipt contains a non-input numeric artifact")


def validate(spec_path, spec_sha, output):
    spec, _ = read_json({"path": str(Path(spec_path).resolve()),
                         "sha256": spec_sha}, "A acceptance spec")
    validate_spec_shape(spec)
    ledger_tool = v1.load_tool(spec["ledger_tool"], "pinned_a_ledger",
                               ("validate_ledger_chain", "validate_ledger"))
    receipt_tool = v1.load_tool(spec["receipt_tool"], "pinned_a_receipt",
                                ("load_receipt",))
    pre, post, segment = v1.chain_segment(
        ledger_tool, spec["pre_ledger"], spec["post_ledger"])
    rows = spec["receipts"]
    accepted = [row["parent_log"] for row in rows]
    require(pre["role"] == post["role"] == "A"
            and len(segment) == 1 + 2 * len(rows)
            and post["revision"] == pre["revision"] + 2 * len(rows),
            "A ledger segment lacks exactly two transitions per parent")
    for index, row in enumerate(rows):
        v1.validate_parent_pair(
            receipt_tool, row, segment[2 * index][2],
            segment[2 * index + 1][2], segment[2 * index + 2][2])

    summary, _ = read_json(spec["batch_summary"], "A batch summary")
    planned = summary.get("planned_parents")
    require(summary.get("schema") == "skillformer_scaleout_batch_driver_summary_v6"
            and summary.get("contract_id") == CONTRACT
            and summary.get("role") == "A"
            and summary.get("status")
                == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
            and summary.get("reason") is None
            and summary.get("accepted_parents") == accepted
            and planned == accepted
            and summary.get("retry_performed") is False
            and summary.get("automatic_cleanup_performed") is False
            and summary.get("single_parent_concurrency") == 1
            and summary.get("unclosed_running_parent") is None,
            "A batch summary identity/status differs")
    runtime_plan, _clock, cutoff = v2.validate_plan_clock(spec, summary)
    require([job.get("parent_log") for job in runtime_plan.get("jobs", [])]
            == planned, "A runtime plan jobs differ from accepted parents")
    control_result = v2.validate_control_upload(spec["control_upload"], runtime_plan)
    timeline_index = v2.timeline_grid_index(spec["timeline_payloads"], planned)
    events = summary.get("events")
    require(isinstance(events, list) and len(events) == len(rows),
            "A batch events differ")

    parent_results = []
    for row, event in zip(rows, events):
        parent = row["parent_log"]
        require(event.get("parent_log") == parent,
                "A batch event order differs")
        jobs = [job for job in runtime_plan["jobs"]
                if job["parent_log"] == parent]
        require(len(jobs) == 1, "A runtime job identity differs")
        worker_request, _ = read_json(row["worker_request"],
                                      "A worker request")
        bound_receipt_tool = worker_request.get("parent_receipt_tool")
        require(jobs[0]["worker_request"]["sha256"]
                == row["worker_request"]["sha256"]
                and worker_request.get("role") == "A"
                and worker_request.get("parent_log") == parent
                and isinstance(bound_receipt_tool, dict)
                and set(bound_receipt_tool) == {"path", "sha256"}
                and isinstance(bound_receipt_tool["path"], str)
                and bound_receipt_tool["path"].startswith("/")
                and bound_receipt_tool["sha256"]
                    == spec["receipt_tool"]["sha256"],
                "actual A worker request does not bind the approved receipt-tool SHA")
        generic_row = {key: value for key, value in row.items()
                       if key != "worker_request"}
        result = v2.validate_runtime_row(
            generic_row, receipt_tool, runtime_plan, summary, cutoff, event,
            timeline_index)
        receipt, _ = receipt_tool.load_receipt(
            row["receipt"]["path"], row["receipt"]["sha256"])
        validate_a_receipt(receipt, parent, result["extractor_grid_count"])
        result.update({
            "receipt_tool_sha256": spec["receipt_tool"]["sha256"],
            "worker_request_sha256": row["worker_request"]["sha256"],
            "inputs_only": True, "targets_absent": True,
        })
        parent_results.append(result)

    result = {
        "schema": "skillformer_a_batch_acceptance_validation_v2",
        "contract_id": CONTRACT,
        "status": "A_INPUT_ONLY_FULL_CHAIN_ENGINEERING_ACCEPTED_LOCAL_ONLY",
        "role": "A", "batch_id": spec["batch_id"],
        "accepted_parents": accepted,
        "acceptance_spec_sha256": spec_sha,
        "runtime_plan_sha256": spec["runtime_plan"]["sha256"],
        "runtime_policy_sha256": spec["runtime_policy"]["sha256"],
        "clock_measurement_sha256": spec["clock_measurement"]["sha256"],
        "timeline_payload_sha256": [pin["sha256"]
                                     for pin in spec["timeline_payloads"]],
        "receipt_tool_sha256": spec["receipt_tool"]["sha256"],
        "control_upload": control_result,
        "parent_evidence": parent_results,
        "pre_ledger_sha256": spec["pre_ledger"]["sha256"],
        "post_ledger_sha256": spec["post_ledger"]["sha256"],
        "post_ledger_revision": post["revision"],
        "A_future_read_field_meaning": (
            "enforced at receipt issuance by the pinned v3/v4 receipt tool: "
            "no future coordinates, headings, object data or targets; future "
            "lidar/ego-pose timestamp metadata remains disclosed as read"
        ),
        "future_timestamp_metadata_disclosure": {
            "read_by_timeline_and_anchor_construction": True,
            "cross_shard_conflict_may_abort_parent": True,
            "non_integer_timestamp_may_abort_parent": True,
            "missing_ego_pose_row_removes_frame_from_timeline": True,
        },
        "release_decision": {"decided_by_this_validator": False,
                             "status": "NOT_JUDGED_BY_THIS_VALIDATOR"},
        "numeric_arrays_opened": False, "loader_run": False,
        "scientific_analysis": False, "authorizes_loader": False,
        "authorizes_next_batch": False, "server_connected": False,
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
                "usage: validate_a_batch_acceptance_v2.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, v1.Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "parent_count": len(result["accepted_parents"])},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
