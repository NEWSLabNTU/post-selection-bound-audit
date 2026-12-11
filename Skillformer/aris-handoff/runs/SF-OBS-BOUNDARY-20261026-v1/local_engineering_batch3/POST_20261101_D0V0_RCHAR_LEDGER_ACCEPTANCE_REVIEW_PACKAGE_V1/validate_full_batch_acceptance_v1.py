"""Fail-closed local validator for one completed full-extraction batch.

The validator does not connect to a server, open numeric arrays, run a loader,
or mutate a ledger.  It validates a pinned plan, an exact pre/post ledger-chain
segment, and one accepted receipt per planned parent.  Every refusal returns a
non-zero CLI exit status and writes no output report.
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
MAX_BYTES = 8 << 20
PIN_KEYS = frozenset({"path", "sha256"})
SPEC_KEYS = frozenset({
    "schema", "contract_id", "role", "batch_id", "plan_tool", "plan_spec",
    "ledger_tool", "receipt_tool", "pre_ledger", "post_ledger", "receipts",
    "created_at_utc",
})
RECEIPT_ROW_KEYS = frozenset({
    "parent_log", "attempt_id", "request_sha256", "policy_sha256", "receipt",
})


class Refused(ValueError):
    """A batch cannot be accepted from the supplied local evidence."""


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


def read_regular(path, expected_sha, what, max_bytes=MAX_BYTES):
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink(), what + " path differs")
    try:
        info = os.lstat(path)
    except OSError as exc:
        raise Refused(what + " is unavailable: " + str(exc)) from exc
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and 0 < info.st_size <= max_bytes,
            what + " must be a bounded single-link regular file")
    raw = path.read_bytes()
    require(valid_sha(expected_sha) and digest(raw) == expected_sha,
            what + " SHA-256 differs")
    return raw


def read_canonical(pin, what):
    require(valid_pin(pin), what + " pin differs")
    raw = read_regular(pin["path"], pin["sha256"], what)
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def load_tool(pin, prefix, required):
    require(valid_pin(pin), prefix + " tool pin differs")
    path = Path(pin["path"])
    read_regular(path, pin["sha256"], prefix + " tool", 2 << 20)
    parent = str(path.parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    name = prefix + "_" + pin["sha256"][:12]
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None,
            prefix + " tool cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(all(hasattr(module, item) for item in required),
            prefix + " tool API differs")
    return module


def new_output(path):
    path = Path(path)
    require(path.is_absolute() and path.suffix == ".json" and path.parent.is_dir()
            and not os.path.lexists(path),
            "output must be a new absolute JSON path")
    return path


def validate_spec_shape(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_full_batch_acceptance_spec_v1"
            and spec["contract_id"] == CONTRACT
            and spec["role"] in {"D0", "V0"}
            and isinstance(spec["batch_id"], str) and spec["batch_id"]
            and isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "acceptance spec identity differs")
    for name in ("plan_tool", "plan_spec", "ledger_tool", "receipt_tool",
                 "pre_ledger", "post_ledger"):
        require(valid_pin(spec[name]), name + " pin differs")
    rows = spec["receipts"]
    require(isinstance(rows, list) and rows, "receipt rows are missing")
    for row in rows:
        require(isinstance(row, dict) and set(row) == RECEIPT_ROW_KEYS
                and PARENT.fullmatch(row["parent_log"] or "")
                and isinstance(row["attempt_id"], str) and row["attempt_id"]
                and valid_sha(row["request_sha256"])
                and valid_sha(row["policy_sha256"])
                and valid_pin(row["receipt"]),
                "receipt row fields differ")


def chain_segment(ledger_tool, pre_pin, post_pin):
    pre = ledger_tool.validate_ledger_chain(pre_pin["path"], pre_pin["sha256"])
    post = ledger_tool.validate_ledger_chain(post_pin["path"], post_pin["sha256"])
    require(pre["role"] == post["role"], "pre/post ledger role differs")
    invariant = ("contract_id", "role", "freeze_sha256", "parents_sha256",
                 "plan_sha256", "created_at_utc")
    require(all(pre[key] == post[key] for key in invariant),
            "pre/post ledger frozen invariants differ")

    reverse = [(post_pin["sha256"], str(Path(post_pin["path"]).resolve()), post)]
    current = post
    current_sha = post_pin["sha256"]
    while current_sha != pre_pin["sha256"]:
        require(current["revision"] > 0,
                "post ledger does not descend from the pinned pre ledger")
        previous_pin = {"path": current["previous_ledger_path"],
                        "sha256": current["previous_ledger_sha256"]}
        previous, _ = read_canonical(previous_pin, "ledger segment predecessor")
        ledger_tool.validate_ledger(previous)
        current = previous
        current_sha = previous_pin["sha256"]
        reverse.append((current_sha, str(Path(previous_pin["path"]).resolve()), current))
    require(Path(reverse[-1][1]) == Path(pre_pin["path"]).resolve(),
            "pre ledger path differs at the matched SHA")
    reverse.reverse()
    return pre, post, reverse


def entries_by_parent(ledger):
    return {row["parent_log"]: row for row in ledger["entries"]}


def only_parent_changed(before, after, parent):
    left = entries_by_parent(before)
    right = entries_by_parent(after)
    require(set(left) == set(right), "ledger parent set changed within batch")
    require(all(left[name] == right[name] for name in left if name != parent),
            "a non-batch ledger entry changed")
    return left[parent], right[parent]


def validate_parent_pair(receipt_tool, row, before, running, accepted):
    parent = row["parent_log"]
    old, active = only_parent_changed(before, running, parent)
    active_again, final = only_parent_changed(running, accepted, parent)
    require(old["state"] == "NOT_STARTED" and old["active_attempt"] is None
            and old["attempt_history"] == [],
            "batch parent was not a clean NOT_STARTED entry")
    attempt = active["active_attempt"]
    require(active["state"] == "RUNNING" and active["attempt_history"] == []
            and isinstance(attempt, dict)
            and attempt["attempt_id"] == row["attempt_id"]
            and attempt["request_sha256"] == row["request_sha256"]
            and attempt["policy_sha256"] == row["policy_sha256"]
            and attempt["retry_approval"] is None
            and attempt["terminal_record"] is None,
            "NOT_STARTED to RUNNING transition differs")
    require(active_again == active, "RUNNING entry changed before terminal transition")
    require(final["state"] == "ENGINEERING_ACCEPTED"
            and final["active_attempt"] is None
            and len(final["attempt_history"]) == 1,
            "RUNNING to ENGINEERING_ACCEPTED transition differs")
    completed = final["attempt_history"][0]
    terminal = completed["terminal_record"]
    require(completed["attempt_id"] == row["attempt_id"]
            and completed["request_sha256"] == row["request_sha256"]
            and completed["policy_sha256"] == row["policy_sha256"]
            and completed["retry_approval"] is None
            and terminal["kind"] == "parent_receipt"
            and terminal["path"] == row["receipt"]["path"]
            and terminal["sha256"] == row["receipt"]["sha256"],
            "accepted attempt does not bind the pinned receipt")
    receipt, _ = receipt_tool.load_receipt(row["receipt"]["path"],
                                           row["receipt"]["sha256"])
    controls = receipt.get("control_sha256")
    require(receipt.get("role") == before["role"]
            and receipt.get("parent_log") == parent
            and receipt.get("attempt_id") == row["attempt_id"]
            and isinstance(controls, dict)
            and controls.get("request") == row["request_sha256"]
            and controls.get("policy") == row["policy_sha256"],
            "receipt identity/control binding differs")
    return row["receipt"]["sha256"]


def validate(spec_path, spec_sha, output):
    spec, _ = read_canonical({"path": str(Path(spec_path)), "sha256": spec_sha},
                             "acceptance spec")
    validate_spec_shape(spec)
    plan_tool = load_tool(spec["plan_tool"], "pinned_batch_plan",
                          ("validate_full_plan",))
    ledger_tool = load_tool(spec["ledger_tool"], "pinned_ledger",
                            ("validate_ledger_chain", "validate_ledger"))
    receipt_tool = load_tool(spec["receipt_tool"], "pinned_receipt",
                             ("load_receipt",))
    plan_spec, _ = read_canonical(spec["plan_spec"], "full-batch plan spec")
    require(plan_spec.get("ledger_tool") == spec["ledger_tool"],
            "plan and acceptance ledger-tool pins differ")
    require(plan_spec.get("authoritative_ledger") == spec["pre_ledger"],
            "plan does not bind the acceptance pre ledger")
    plan_result = plan_tool.validate_full_plan(plan_spec, spec["plan_spec"]["sha256"])
    require(plan_result["status"] == "PREPARED_LOCAL_ONLY_NOT_EXECUTABLE",
            "full-batch plan validation status differs")
    batches = plan_spec["batches"]
    require(batches[0]["batch_id"] == spec["batch_id"],
            "accepted batch is not the plan's next batch")
    batch = batches[0]
    rows = spec["receipts"]
    parents = [row["parent_log"] for row in rows]
    require(parents == batch["parents"] and parents == sorted(parents)
            and len(parents) == len(set(parents)),
            "receipt parents differ from the planned batch")

    pre, post, segment = chain_segment(ledger_tool, spec["pre_ledger"],
                                       spec["post_ledger"])
    require(pre["role"] == spec["role"] and post["role"] == spec["role"],
            "acceptance role differs from ledger role")
    require(len(segment) == 1 + 2 * len(rows)
            and post["revision"] == pre["revision"] + 2 * len(rows),
            "ledger segment does not contain exactly two transitions per parent")
    receipt_hashes = []
    for index, row in enumerate(rows):
        before = segment[2 * index][2]
        running = segment[2 * index + 1][2]
        accepted = segment[2 * index + 2][2]
        require(running["revision"] == before["revision"] + 1
                and accepted["revision"] == running["revision"] + 1,
                "ledger revisions are not contiguous within parent pair")
        receipt_hashes.append(validate_parent_pair(
            receipt_tool, row, before, running, accepted))

    result = {
        "schema": "skillformer_full_batch_acceptance_validation_v1",
        "contract_id": CONTRACT,
        "status": "BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY",
        "role": spec["role"],
        "batch_id": spec["batch_id"],
        "acceptance_spec_sha256": spec_sha,
        "parent_count": len(rows),
        "parents": parents,
        "plan_spec_sha256": spec["plan_spec"]["sha256"],
        "pre_ledger_sha256": spec["pre_ledger"]["sha256"],
        "pre_ledger_revision": pre["revision"],
        "post_ledger_sha256": spec["post_ledger"]["sha256"],
        "post_ledger_revision": post["revision"],
        "receipt_sha256": receipt_hashes,
        "receipt_bindings": rows,
        "ledger_changes": "exactly_NOT_STARTED_to_RUNNING_to_ENGINEERING_ACCEPTED_per_parent",
        "non_batch_entries_unchanged": True,
        "numeric_arrays_opened": False,
        "loader_run": False,
        "scientific_analysis": False,
        "authorizes_loader": False,
        "authorizes_next_batch": False,
        "server_connected": False,
        "created_at_utc": spec["created_at_utc"],
    }
    output = new_output(output)
    with open(output, "xb") as handle:
        handle.write(canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_full_batch_acceptance_v1.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "batch_id": result["batch_id"],
                      "parent_count": result["parent_count"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
