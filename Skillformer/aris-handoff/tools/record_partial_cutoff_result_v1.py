"""Record a validated cutoff-partial scale-out batch without calling it failed.

This is a local-only policy registrar.  It never connects to a server and does
not read numeric arrays.  The existing v10 gate remains byte-pinned; this tool
only closes the missing result-registration case after the reviewed validator
v4 has accepted a strict planned prefix and the original gate is fully locked.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import types
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V10_SHA256 = "be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b"
VALIDATION_SCHEMA = "skillformer_full_batch_acceptance_validation_v4"
VALIDATION_STATUS = "PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY"
SUMMARY_STATUS = "STOPPED_AT_START_CUTOFF"
AUDIT_SCHEMA = "skillformer_partial_cutoff_result_audit_v1"
MAX_BYTES = 32 << 20


class Refused(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def valid_sha(value):
    return isinstance(value, str) and len(value) == 64 and all(
        char in "0123456789abcdef" for char in value)


def read_plain(path, label):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), label + " is not a plain file")
    raw = path.read_bytes()
    require(0 < len(raw) <= MAX_BYTES, label + " byte count is outside the limit")
    return raw


def read_json(path, label):
    raw = read_plain(path, label)
    value = json.loads(raw.decode("utf-8"))
    require(isinstance(value, dict), label + " root is not an object")
    return value, raw


def load_gate_v10():
    path = HERE / "update_execution_policy_gate_v10.py"
    raw = read_plain(path, "gate v10")
    require(digest(raw) == GATE_V10_SHA256, "gate v10 SHA-256 differs")
    module = types.ModuleType("_skillformer_gate_v10_for_partial_result")
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        sys.modules.pop(module.__name__, None)
        raise
    return module


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def validate_partial_result(result, entry, summary_sha):
    require(result.get("schema") == VALIDATION_SCHEMA, "validation schema differs")
    require(result.get("status") == VALIDATION_STATUS, "validation status differs")
    require(result.get("completion_mode") == "PARTIAL_CUTOFF", "completion mode differs")
    require(result.get("contract_id") == "SF-OBS-BOUNDARY-20261026-v1",
            "contract differs")
    require(result.get("batch_id") == entry.get("batch_id"), "batch id differs")
    require(result.get("role") == entry.get("approved_role"), "role differs")
    require(result.get("runtime_plan_sha256") == entry.get("approved_plan_sha256"),
            "runtime plan differs")
    require(result.get("batch_summary_sha256") == summary_sha,
            "validation result is bound to another summary")
    require(result.get("authorizes_loader") is False
            and result.get("authorizes_next_batch") is False
            and result.get("numeric_arrays_opened") is False
            and result.get("server_connected") is False,
            "validation safety boundary differs")
    release = result.get("release_decision")
    require(isinstance(release, dict)
            and release.get("status") == "NOT_JUDGED_BY_THIS_VALIDATOR",
            "validator unexpectedly decided release")
    planned = result.get("planned_parents")
    accepted = result.get("accepted_parents")
    remaining = result.get("remaining_not_started_parents")
    require(all(isinstance(rows, list) for rows in (planned, accepted, remaining)),
            "parent lists differ")
    require(0 < len(accepted) < len(planned), "accepted parents are not a proper prefix")
    require(accepted == planned[:len(accepted)], "accepted order is not the planned prefix")
    require(remaining == planned[len(accepted):], "remaining parents are not the planned suffix")
    require(len(set(planned)) == len(planned), "planned parents contain duplicates")
    evidence = result.get("parent_evidence")
    require(isinstance(evidence, list)
            and [row.get("parent_log") for row in evidence] == accepted,
            "parent evidence does not cover the accepted prefix")
    require(all(isinstance(row.get("records"), int)
                and isinstance(row.get("exclusions"), int)
                and isinstance(row.get("extractor_grid_count"), int)
                and row["records"] + row["exclusions"] == row["extractor_grid_count"]
                for row in evidence), "record/exclusion/grid identity differs")


def build_partial_entry(base, before, args):
    actions = base.validate_entry(before)
    base.require_locked(before)
    require(args.attempt_number > 0, "attempt number differs")
    state = actions["batch-extract"]
    require(state["attempts_started"] == args.attempt_number
            and state["result_status"] == "PENDING_EVIDENCE_INTERPRETATION",
            "attempt is not awaiting a result")
    current = base.record_directory(base.RECORD_ROOT, "batch-extract", args.attempt_number)
    summary, summary_raw = base.read_json(current / "batch_summary.json", "runner SUMMARY")
    summary_sha = digest(summary_raw)
    require(summary.get("schema") == base.SUMMARY_SCHEMA["batch-extract"],
            "runner SUMMARY schema differs")
    require(summary.get("status") == SUMMARY_STATUS, "runner SUMMARY is not a cutoff stop")
    require(summary.get("unclosed_running_parent") is None, "a running parent remains open")
    require(summary.get("plan_sha256") == before["approved_plan_sha256"]
            and summary.get("role") == before["approved_role"],
            "runner SUMMARY belongs to another plan")

    result, result_raw = read_json(args.validation_result, "partial validation result")
    require(digest(result_raw) == args.validation_result_sha256,
            "partial validation result SHA-256 differs")
    validate_partial_result(result, before, summary_sha)
    report_raw = read_plain(args.acceptance_report, "acceptance report")
    review_raw = read_plain(args.review_response, "review response")
    require(digest(review_raw) == args.review_response_sha256,
            "review response SHA-256 differs")

    entry = json.loads(json.dumps(before))
    row = entry["actions"]["batch-extract"]
    row["result_status"] = "PARTIAL_PASS"
    row["status"] = "RESULT_PARTIAL_PASS_RECORDED"
    record = {
        "attempt_number": args.attempt_number,
        "result_status": "PARTIAL_PASS",
        "summary_status": SUMMARY_STATUS,
        "summary_sha256": summary_sha,
        "partial_validation_result_sha256": args.validation_result_sha256,
        "acceptance_report_sha256": digest(report_raw),
        "review_response_sha256": args.review_response_sha256,
        "accepted_parent_count": len(result["accepted_parents"]),
        "remaining_not_started_count": len(result["remaining_not_started_parents"]),
        "recorded_at_utc": utc_now(),
    }
    row["result_history"].append(record)
    base.require_locked(entry)
    return entry, record


def write_policy(base, args):
    policy = Path(args.policy)
    audit = Path(args.audit)
    require(not os.path.lexists(audit), "audit path already exists")
    require(valid_sha(args.expected_before_sha256), "expected before SHA-256 is invalid")
    require(valid_sha(args.validation_result_sha256)
            and valid_sha(args.review_response_sha256), "an input SHA-256 is invalid")
    raw_before = read_plain(policy, "policy")
    require(digest(raw_before) == args.expected_before_sha256, "policy before SHA-256 differs")
    text = raw_before.decode("utf-8")
    before_policy = json.loads(text)
    require(args.entry in before_policy, "policy entry is absent")
    base.configure(args.entry)
    before_entry = before_policy[args.entry]
    after_entry, record = build_partial_entry(base, before_entry, args)
    span, _ = base.find_value_span(text, args.entry)
    require(span is not None, "target entry span is absent")
    newline = "\r\n" if "\r\n" in text else "\n"
    text_after = text[:span[0]] + base.render(after_entry, newline) + text[span[1]:]
    raw_after = text_after.encode("utf-8")
    after_policy = json.loads(text_after)
    require(set(before_policy) == set(after_policy), "top-level policy keys differ")
    require(all(before_policy[key] == after_policy[key]
                for key in before_policy if key != args.entry),
            "a non-target policy entry changed")
    require(after_policy[args.entry] == after_entry, "rendered target entry differs")

    with open(policy, "wb") as handle:
        handle.write(raw_after)
        handle.flush()
        os.fsync(handle.fileno())
    audit_value = {
        "schema": AUDIT_SCHEMA,
        "mode": "record-partial-cutoff-result",
        "target_entry": args.entry,
        "attempt_number": args.attempt_number,
        "policy_sha256_before": digest(raw_before),
        "policy_sha256_after": digest(raw_after),
        "approved_gate_v10_sha256": GATE_V10_SHA256,
        "registrar_sha256": digest(Path(__file__).read_bytes()),
        "validation_result_sha256": args.validation_result_sha256,
        "review_response_sha256": args.review_response_sha256,
        "result_record": record,
        "non_target_entries_equal": True,
        "authorization_switches_true_after": sorted(base.true_switches(after_entry)),
        "execution_forbidden_after": after_entry.get("execution_forbidden"),
        "recorded_at_utc": utc_now(),
        "server_connection_performed": False,
    }
    raw_audit = base.canonical(audit_value)
    with open(audit, "xb") as handle:
        handle.write(raw_audit)
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({
        "status": "PARTIAL_PASS_RECORDED",
        "accepted_parent_count": record["accepted_parent_count"],
        "remaining_not_started_count": record["remaining_not_started_count"],
        "policy_sha256_after": digest(raw_after),
    }, sort_keys=True))


def parse_args(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", required=True)
    parser.add_argument("--audit", required=True)
    parser.add_argument("--expected-before-sha256", required=True)
    parser.add_argument("--entry", required=True)
    parser.add_argument("--attempt-number", type=int, required=True)
    parser.add_argument("--validation-result", required=True)
    parser.add_argument("--validation-result-sha256", required=True)
    parser.add_argument("--acceptance-report", required=True)
    parser.add_argument("--review-response", required=True)
    parser.add_argument("--review-response-sha256", required=True)
    return parser.parse_args(argv)


def main(argv=None):
    try:
        args = parse_args(argv)
        gate = load_gate_v10()
        write_policy(gate._base, args)
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
