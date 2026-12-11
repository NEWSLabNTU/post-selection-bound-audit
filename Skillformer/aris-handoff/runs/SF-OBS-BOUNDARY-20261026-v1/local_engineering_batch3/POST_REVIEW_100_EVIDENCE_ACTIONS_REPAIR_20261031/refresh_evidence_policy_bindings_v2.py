"""Key-update the still-locked evidence-action entry after review 100 fixes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


TARGET = "post_review_099_scaleout_evidence_actions_20261031"
EXPECTED_BEFORE = "e43d8ca08ff9a1cee0099f183b3abb8f98cde4fd63757130a74c9a52b8c84db7"
REVIEW_100 = "ac3dbf6d5424ac33ce2cb62814be5d340aa0009718f9a8466cc3a98aab2eb5f5"
NEW_SCHEMA = "skillformer_post_review_100_scaleout_evidence_actions_v2"
NEW_RUNNER = "9d5024494c4dee444940981ebb705902f1dc963da0f87e7a0e361a111b4f871f"
NEW_GATE = "d110eb0bba32c9f79f5cd071607ed303fc0f4c5258376766df38524792fc99d7"
NEW_DOCS = {
    "stat-report-upload": {
        "path": ("aris-handoff\\runs\\SF-OBS-BOUNDARY-20261026-v1\\local_engineering_batch3\\"
                 "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031\\"
                 "STAT_REPORT_UPLOAD_EXECUTION_REQUEST_V2.md"),
        "sha256": "80c0bf98f29b29e68015b5dbb818941eefdaae9222ace75b9181a0e4f62327ac",
    },
    "map-recheck": {
        "path": ("aris-handoff\\runs\\SF-OBS-BOUNDARY-20261026-v1\\local_engineering_batch3\\"
                 "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031\\"
                 "FOUR_CITY_MAP_RECHECK_EXECUTION_REQUEST_V2.md"),
        "sha256": "a133a662aa015cfa96951eebb287af563c44b42e1c423483b955c2a6e86cd3d9",
    },
    "map-reports-readback": {
        "path": ("aris-handoff\\runs\\SF-OBS-BOUNDARY-20261026-v1\\local_engineering_batch3\\"
                 "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031\\"
                 "MAP_REPORTS_READBACK_EXECUTION_REQUEST_V2.md"),
        "sha256": "5a792fb4fabd41facd0c1eabcc065dbdf7797b82387609cc22f0a886e9efc9a9",
    },
}
NEW_ARTIFACTS = {
    "runner_v2": NEW_RUNNER,
    "gate_v5": NEW_GATE,
    "stat_prepare_v2": "6b4277659226debe33c558ab0d95a762d1dd7f00b6122558730004fbdff85558",
    "stat_finalize_v2": "282c565a414fbb15828ae70219e2a9ccd2bab84473fea2bd7d3744194d8b2e90",
    "map_prepare_v1_unchanged": "ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b",
    "map_execute_v2": "b98a030ca4574c8838347b8970a25db913b753b4bdc778a754f1f9da02ec0b47",
    "map_readback_v1_unchanged": "95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c",
}


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def find_span(text):
    decoder, pos, found = json.JSONDecoder(), 0, None
    while text[pos].isspace():
        pos += 1
    require(text[pos] == "{", "policy root differs")
    pos += 1
    while True:
        while text[pos].isspace() or text[pos] == ",":
            pos += 1
        if text[pos] == "}":
            break
        key, end_key = decoder.raw_decode(text, pos)
        pos = end_key
        while text[pos].isspace():
            pos += 1
        require(text[pos] == ":", "policy key colon differs")
        pos += 1
        while text[pos].isspace():
            pos += 1
        start = pos
        _, end = decoder.raw_decode(text, start)
        if key == TARGET:
            require(found is None, "target occurs more than once")
            found = (start, end)
        pos = end
    require(found is not None, "target absent")
    return found


def run(policy, audit):
    require(policy.is_file() and not policy.is_symlink(), "policy is not a plain file")
    require(not audit.exists() and not audit.is_symlink(), "audit already exists")
    raw = policy.read_bytes()
    require(digest(raw) == EXPECTED_BEFORE, "policy before SHA differs")
    text = raw.decode("utf-8")
    before = json.loads(text)
    require(len(before) == 47 and isinstance(before.get(TARGET), dict), "policy shape differs")
    old = before[TARGET]
    require(old.get("schema") == "skillformer_post_review_099_scaleout_evidence_actions_v1",
            "old target schema differs")
    require(old.get("approved_runner_sha256") ==
            "298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0"
            and old.get("approved_gate_sha256") ==
            "a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015",
            "old runner/gate bindings differ")
    require(old.get("execution_forbidden") is True
            and not any(value for key, value in old.items() if key.endswith("_authorized")),
            "old target is not fully locked")
    for row in old["actions"].values():
        require(row["attempts_started"] == row["attempt_number"] == row["attempt_limit"] == 0
                and not row["attempt_history"] and not row["not_run_history"],
                "an evidence action was already attempted")

    target = json.loads(json.dumps(old))
    target["schema"] = NEW_SCHEMA
    target["status"] = ("REVIEW_100_BLOCK_REPAIRED_LOCAL_TESTS_COMPLETE_"
                        "ALL_OPERATIONAL_SWITCHES_LOCKED_PENDING_CROSS_FAMILY_REVIEW")
    target["review_100_response_sha256"] = REVIEW_100
    target["cross_family_review_status"] = "PENDING_POST_REVIEW_100_CROSS_FAMILY_REVIEW"
    target["approved_runner_path"] = "aris-handoff/tools/scaleout_evidence_runner_v2.py"
    target["approved_runner_sha256"] = NEW_RUNNER
    target["approved_gate_path"] = (
        "aris-handoff\\runs\\SF-OBS-BOUNDARY-20261026-v1\\local_engineering_batch3\\"
        "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031\\update_execution_policy_gate_v5.py")
    target["approved_gate_sha256"] = NEW_GATE
    target["minimum_quiet_window_minutes"] = {
        "stat-report-upload": 20, "map-recheck": 35, "map-reports-readback": 20}
    for action, binding in NEW_DOCS.items():
        row = target["actions"][action]
        row["request_document_path"] = binding["path"]
        row["request_document_sha256"] = binding["sha256"]
        row["result_history"] = []
    for row in target["map_recheck_cities"].values():
        row["retry_approval_history"] = []
    target["post_review_100_local_repair"] = {
        "status": "LOCAL_TESTS_COMPLETE_PENDING_CROSS_FAMILY_REVIEW",
        "review_100_response_sha256": REVIEW_100,
        "unit_state_machine_tests": "PASS",
        "wsl_wrapper_chain": "PASS_WITH_SCHEMA_COMPATIBLE_MAP_SUBSTITUTE",
        "real_map_v4_synthetic_sqlite_gpkg_tests": "5_OF_5_PASS",
        "accepted_e2e_evidence": "aris-handoff/test-evidence/POST_REVIEW_100_ATTEMPT7/MAP_E2E",
        "real_map_test_evidence": "aris-handoff/test-evidence/POST_REVIEW_100_ATTEMPT8_REAL_MAP_V4",
        "server_connection_performed": False,
        "real_or_mini_data_read": False,
        "self_review_performed": False,
    }
    target["prepared_artifact_sha256"] = NEW_ARTIFACTS
    require(target.get("execution_forbidden") is True
            and not any(value for key, value in target.items() if key.endswith("_authorized")),
            "new target is not fully locked")

    start, end = find_span(text)
    newline = "\r\n" if "\r\n" in text else "\n"
    replacement = json.dumps(target, ensure_ascii=False, indent=2).replace("\n", newline + "  ")
    replacement_raw = replacement.encode("utf-8")
    after_text = text[:start] + replacement + text[end:]
    after_raw = after_text.encode("utf-8")
    after = json.loads(after_text)
    require(list(before) == list(after), "top-level order changed")
    other = [key for key in before if key != TARGET]
    require(len(other) == 46 and all(before[key] == after[key] for key in other),
            "non-target entry changed")
    before_other = digest(canonical([[key, digest(canonical(before[key]))] for key in other]))
    after_other = digest(canonical([[key, digest(canonical(after[key]))] for key in other]))
    require(before_other == after_other, "non-target aggregate differs")
    prefix, suffix = text[:start].encode("utf-8"), text[end:].encode("utf-8")
    require(after_raw[:len(prefix)] == prefix
            and after_raw[len(prefix) + len(replacement_raw):] == suffix,
            "target-external raw bytes changed")
    pending = policy.with_name(policy.name + ".review100-binding-refresh.pending")
    require(not pending.exists() and not pending.is_symlink(), "pending path exists")
    pending.write_bytes(after_raw)
    os.replace(str(pending), str(policy))
    written = policy.read_bytes()
    require(written == after_raw, "policy writeback differs")
    result = {
        "schema": "skillformer_policy_binding_refresh_audit_v2",
        "target_entry": TARGET, "updater_sha256": digest(Path(__file__).read_bytes()),
        "review_100_response_sha256": REVIEW_100,
        "policy_sha256_before": EXPECTED_BEFORE,
        "policy_sha256_after": digest(written),
        "changed_target_only": True,
        "other_46_entries_equal": True,
        "non_target_aggregate_sha256_before": before_other,
        "non_target_aggregate_sha256_after": after_other,
        "raw_bytes_outside_target_unchanged": True,
        "approved_runner_sha256_after": NEW_RUNNER,
        "approved_gate_sha256_after": NEW_GATE,
        "request_document_sha256_after": {
            action: binding["sha256"] for action, binding in NEW_DOCS.items()},
        "true_authorization_switches_after": [],
        "execution_forbidden_after": True,
        "server_connection_performed": False,
        "process_started": False,
    }
    with open(audit, "xb") as handle:
        handle.write((json.dumps(result, sort_keys=True, indent=2) + "\n").encode("utf-8"))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        print(json.dumps(run(args.policy, args.audit), sort_keys=True))
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
