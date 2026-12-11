"""Validate a local full-batch schedule and reconcile immutable ledger heads.

This helper is deliberately non-executing.  It never starts a worker, connects to
a server, or mutates a role ledger.  A role has one authoritative ledger chain;
"merge" therefore means fast-forwarding to a validated descendant.  Divergent
heads are refused instead of being combined.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import stat
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SHA = re.compile(r"[0-9a-f]{64}")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
BATCH_ID = re.compile(r"[a-z0-9][a-z0-9._-]{0,79}")
MAX_BYTES = 8 << 20
PLAN_KEYS = frozenset({"schema", "contract_id", "role", "ledger_tool",
                       "authoritative_ledger", "batches", "deferred", "invariants",
                       "created_at_utc"})
BATCH_KEYS = frozenset({"batch_id", "parents", "estimated_physical_read_bytes",
                        "estimated_rchar_bytes", "estimated_output_bytes",
                        "estimated_peak_rss_kib", "estimated_wall_seconds", "estimate_basis"})
DEFERRED_KEYS = frozenset({"parent_log", "state", "reason", "decision_reference"})
PIN_KEYS = frozenset({"path", "sha256"})
RECONCILE_KEYS = frozenset({"schema", "contract_id", "ledger_tool", "left", "right",
                            "created_at_utc"})
INVARIANTS = {
    "approval_must_list_parent_count_estimated_read_and_wall": True,
    "any_parent_failure_stops_batch": True,
    "control_upload_and_extract_may_share_one_user_approval": True,
    "cross_model_evidence_spot_check_policy":
        "first_full_batch_anomaly_tool_change_and_about_every_50_parents",
    "failure_disconnect_or_unknown_stops_without_release": True,
    "ledger_update_mode": "sequential_sha_linked_transitions_only",
    "max_parallel_runs": 1,
    "no_automatic_retry": True,
    "one_authoritative_role_ledger": True,
    "overnight_occupancy_never_expires_by_time": True,
    "per_batch_user_approval_required": True,
    "upload_failure_stops_batch": True,
}


class Refused(ValueError):
    """The proposed local plan or ledger relationship is unsafe/incomplete."""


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


def read_regular(path, expected_sha, what, max_bytes=MAX_BYTES):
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


def read_canonical(path, expected_sha, what):
    raw = read_regular(path, expected_sha, what)
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def valid_pin(pin):
    return (isinstance(pin, dict) and set(pin) == PIN_KEYS
            and isinstance(pin.get("path"), str) and Path(pin["path"]).is_absolute()
            and valid_sha(pin.get("sha256")))


def load_ledger_tool(pin):
    require(valid_pin(pin), "ledger tool pin differs")
    path = Path(pin["path"])
    read_regular(path, pin["sha256"], "ledger tool", 2 << 20)
    parent = str(path.parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    module_name = "pinned_formal_extraction_ledger_v2_" + pin["sha256"][:12]
    spec = importlib.util.spec_from_file_location(module_name, path)
    require(spec is not None and spec.loader is not None, "ledger tool cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(hasattr(module, "validate_ledger_chain") and hasattr(module, "validate_ledger"),
            "ledger tool API differs")
    return module


def new_output(path):
    path = Path(path)
    require(path.is_absolute() and path.suffix == ".json" and path.parent.is_dir()
            and not os.path.lexists(path), "output must be a new absolute JSON path")
    return path


def write_output(path, value):
    path = new_output(path)
    with open(path, "xb") as handle:
        handle.write(canonical(value))


def validate_full_plan(spec, spec_sha):
    require(isinstance(spec, dict) and set(spec) == PLAN_KEYS
            and spec["schema"] == "skillformer_full_batch_ledger_plan_spec_v1"
            and spec["contract_id"] == CONTRACT and spec["role"] in {"D0", "V0", "A"},
            "full-batch plan identity differs")
    require(spec["invariants"] == INVARIANTS, "full-batch workflow invariants differ")
    require(isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "plan creation time is missing")
    require(valid_pin(spec["authoritative_ledger"]), "authoritative ledger pin differs")
    ledger_tool = load_ledger_tool(spec["ledger_tool"])
    ledger = ledger_tool.validate_ledger_chain(
        spec["authoritative_ledger"]["path"], spec["authoritative_ledger"]["sha256"])
    require(ledger["role"] == spec["role"], "plan role differs from the authoritative ledger")

    entries = {row["parent_log"]: row for row in ledger["entries"]}
    require(not any(row["state"] == "RUNNING" for row in entries.values()),
            "authoritative ledger has an unresolved RUNNING parent")
    batches = spec["batches"]
    require(isinstance(batches, list) and batches, "full-batch plan has no batches")
    batch_ids, scheduled = [], []
    read_total = 0
    rchar_total = 0
    output_total = 0
    peak_rss_max = 0
    wall_total = 0
    for row in batches:
        require(isinstance(row, dict) and set(row) == BATCH_KEYS
                and isinstance(row["batch_id"], str) and BATCH_ID.fullmatch(row["batch_id"]),
                "batch fields or batch ID differ")
        parents = row["parents"]
        require(isinstance(parents, list) and parents and parents == sorted(parents)
                and len(set(parents)) == len(parents)
                and all(PARENT.fullmatch(parent or "") for parent in parents),
                "batch parent list differs")
        require(all(type(row[key]) is int and row[key] > 0 for key in
                    ("estimated_physical_read_bytes", "estimated_rchar_bytes",
                     "estimated_output_bytes", "estimated_peak_rss_kib",
                     "estimated_wall_seconds"))
                and isinstance(row["estimate_basis"], str) and row["estimate_basis"],
                "batch estimates are missing")
        batch_ids.append(row["batch_id"])
        scheduled.extend(parents)
        read_total += row["estimated_physical_read_bytes"]
        rchar_total += row["estimated_rchar_bytes"]
        output_total += row["estimated_output_bytes"]
        peak_rss_max = max(peak_rss_max, row["estimated_peak_rss_kib"])
        wall_total += row["estimated_wall_seconds"]
    require(len(batch_ids) == len(set(batch_ids)), "batch IDs are duplicated")
    require(len(scheduled) == len(set(scheduled)), "a parent is scheduled in multiple batches")

    deferred = spec["deferred"]
    require(isinstance(deferred, list), "deferred parents differ")
    deferred_parents = []
    for row in deferred:
        require(isinstance(row, dict) and set(row) == DEFERRED_KEYS
                and PARENT.fullmatch(row["parent_log"] or "")
                and row["state"] in {"NOT_STARTED", "FAILED_PRESERVED"}
                and isinstance(row["reason"], str) and row["reason"]
                and isinstance(row["decision_reference"], str) and row["decision_reference"],
                "deferred parent record differs")
        deferred_parents.append(row["parent_log"])
        actual = entries.get(row["parent_log"])
        require(actual is not None and actual["state"] == row["state"],
                "deferred parent state differs from the authoritative ledger")
    require(len(deferred_parents) == len(set(deferred_parents)), "deferred parents are duplicated")
    require(not set(scheduled).intersection(deferred_parents),
            "a parent is both scheduled and deferred")

    for parent in scheduled:
        require(parent in entries and entries[parent]["state"] == "NOT_STARTED",
                "scheduled parent is absent or not NOT_STARTED")
    remaining = {parent for parent, row in entries.items()
                 if row["state"] != "ENGINEERING_ACCEPTED"}
    require(set(scheduled).union(deferred_parents) == remaining,
            "scheduled plus deferred parents do not exactly cover every non-accepted ledger entry")

    return {
        "schema": "skillformer_full_batch_ledger_plan_validation_v1",
        "contract_id": CONTRACT,
        "status": "PREPARED_LOCAL_ONLY_NOT_EXECUTABLE",
        "role": spec["role"],
        "plan_spec_sha256": spec_sha,
        "authoritative_ledger": spec["authoritative_ledger"],
        "ledger_revision": ledger["revision"],
        "ledger_state_counts": {state: sum(row["state"] == state for row in entries.values())
                                for state in ("NOT_STARTED", "RUNNING",
                                              "ENGINEERING_ACCEPTED", "FAILED_PRESERVED")},
        "batch_count": len(batches),
        "scheduled_parent_count": len(scheduled),
        "deferred_parent_count": len(deferred_parents),
        "estimated_physical_read_bytes_total": read_total,
        "estimated_rchar_bytes_total": rchar_total,
        "estimated_output_bytes_total": output_total,
        "estimated_peak_rss_kib_max": peak_rss_max,
        "estimated_wall_seconds_total": wall_total,
        "next_batch_id": batches[0]["batch_id"],
        "requires_new_plan_after_each_batch": True,
        "ledger_merge_rule": "only a fully validated descendant head may replace its ancestor",
        "server_action_authorized": False,
        "ledger_mutated": False,
        "created_at_utc": spec["created_at_utc"],
    }


def chain_index(module, pin, label):
    require(valid_pin(pin), label + " ledger pin differs")
    head = module.validate_ledger_chain(pin["path"], pin["sha256"])
    current = head
    current_path = Path(pin["path"])
    current_sha = pin["sha256"]
    result = {}
    while True:
        result[current_sha] = {"path": str(current_path), "revision": current["revision"]}
        if current["revision"] == 0:
            break
        current_path = Path(current["previous_ledger_path"])
        current_sha = current["previous_ledger_sha256"]
        current, _ = module.read_canonical(current_path, current_sha, label + " predecessor")
        module.validate_ledger(current)
    return head, result


def reconcile_heads(spec, spec_sha):
    require(isinstance(spec, dict) and set(spec) == RECONCILE_KEYS
            and spec["schema"] == "skillformer_ledger_head_reconcile_spec_v1"
            and spec["contract_id"] == CONTRACT
            and isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "ledger reconcile spec differs")
    module = load_ledger_tool(spec["ledger_tool"])
    left, left_chain = chain_index(module, spec["left"], "left")
    right, right_chain = chain_index(module, spec["right"], "right")
    invariant_keys = ("contract_id", "role", "freeze_sha256", "parents_sha256",
                      "plan_sha256", "created_at_utc")
    require(all(left[key] == right[key] for key in invariant_keys),
            "ledger heads do not share the same frozen-role invariants")
    left_sha = spec["left"]["sha256"]
    right_sha = spec["right"]["sha256"]
    if left_sha == right_sha:
        relationship, selected = "SAME_HEAD", spec["left"]
    elif left_sha in right_chain:
        relationship, selected = "RIGHT_DESCENDS_FROM_LEFT", spec["right"]
    elif right_sha in left_chain:
        relationship, selected = "LEFT_DESCENDS_FROM_RIGHT", spec["left"]
    else:
        raise Refused("ledger heads are divergent forks; automatic merge is forbidden")
    return {
        "schema": "skillformer_ledger_head_reconcile_result_v1",
        "contract_id": CONTRACT,
        "status": "FAST_FORWARD_SAFE_NO_LEDGER_WRITE",
        "spec_sha256": spec_sha,
        "role": left["role"],
        "relationship": relationship,
        "selected_authoritative_head": selected,
        "left_revision": left["revision"],
        "right_revision": right["revision"],
        "ledger_mutated": False,
        "created_at_utc": spec["created_at_utc"],
    }


def run(mode, spec_path, spec_sha, output):
    spec, _ = read_canonical(spec_path, spec_sha, "input spec")
    if mode == "plan":
        value = validate_full_plan(spec, spec_sha)
    elif mode == "reconcile":
        value = reconcile_heads(spec, spec_sha)
    else:
        raise Refused("mode must be plan or reconcile")
    write_output(output, value)
    return value


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 4,
                "usage: formal_full_batch_ledger_plan_v1.py plan|reconcile SPEC SHA OUTPUT")
        result = run(argv[0], argv[1], argv[2], argv[3])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "schema": result["schema"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
