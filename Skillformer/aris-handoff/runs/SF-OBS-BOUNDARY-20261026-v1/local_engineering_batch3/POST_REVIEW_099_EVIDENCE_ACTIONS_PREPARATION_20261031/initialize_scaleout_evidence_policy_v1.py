"""Add the fully locked post-review-099 evidence-action policy entry once."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


TARGET = "post_review_099_scaleout_evidence_actions_20261031"
EXPECTED_BEFORE = "20ad7badc2d281672041316d3fdad3fa56a78ac48d8d26efd2247f22d89ab82b"
REVIEW_099 = "12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98"
RUNNER_SHA = "298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0"
GATE_SHA = "1bb3cb6ac9becabbc8a4ccf4b70a6d511fdb713c9deaee7ec4ac53301710bb35"
AUTH = (
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "metadata_identity_read_authorized",
    "real_data_content_read_authorized", "map_content_read_authorized",
    "stat_report_upload_authorized", "map_recheck_authorized",
    "map_reports_readback_authorized", "real_data_read_authorized",
    "mini_read_authorized", "installation_authorized", "gpu_authorized",
    "formal_extraction_authorized", "loader_execution_authorized",
    "numeric_array_read_authorized", "model_execution_authorized",
    "scientific_analysis_authorized", "self_review_authorized",
    "automatic_retry_authorized", "automatic_cleanup_authorized",
)
DOCS = {
    "stat-report-upload": ("STAT_REPORT_UPLOAD_EXECUTION_REQUEST_V1.md",
                           "bdbff04c986ef9e1034f472d401f43175d13d55d7c2ea5ad777d6d698614d52b"),
    "map-recheck": ("FOUR_CITY_MAP_RECHECK_EXECUTION_REQUEST_V1.md",
                    "10c26d314933c852f3354953d1175fdf05fcb490021f8e5c836b171522fab414"),
    "map-reports-readback": ("MAP_REPORTS_READBACK_EXECUTION_REQUEST_V1.md",
                             "96115d54c95ff10fa735ff2d7055df98d762cb706780fbba887498786c55b7b0"),
}
CITIES = (
    ("singapore", "2021.09.10.07.07.06_veh-49", "train_singapore",
     "cd37b326815c15f718da7e8cdafc19a666d1cacb3fc4dc7abe577fc350b9ee10",
     2544, 154406912, 317575168),
    ("boston", "2021.09.07.15.28.24_veh-40", "train_boston",
     "fb59b8be03cd5dc6bdf144f94b0bf0c3d9db454aef0f45028e9e17a75e5ad6e7",
     2524, 278966272, 254087168),
    ("pittsburgh", "2021.09.03.17.40.20_veh-42", "train_pittsburgh",
     "0995da0c228571bc06c3ecc53980080232d28d9dfbdad92757f985533c9bf318",
     1863, 313593856, 186761216),
    ("las_vegas", "2021.05.14.18.15.19_veh-35", "train_vegas_1",
     "8ccef3a52e3ff8c072adfede4132c9e5a059582036aa48197a419c0fa5c5068f",
     7630, 2883121152, 523767808),
)


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def aggregate(value):
    return digest(canonical([[key, digest(canonical(item))] for key, item in value.items()]))


def build_entry(prep):
    actions = {}
    for action, (name, expected) in DOCS.items():
        path = prep / name
        require(path.is_file() and not path.is_symlink() and digest(path.read_bytes()) == expected,
                "request document identity differs: " + name)
        actions[action] = {
            "status": "NOT_STARTED", "attempt_limit": 0, "attempts_started": 0,
            "attempt_number": 0, "active_approval": None,
            "attempt_history": [], "not_run_history": [], "result_status": "NOT_STARTED",
            "request_document_path": str(path), "request_document_sha256": expected,
            "review_response_sha256": None,
        }
    cities = {}
    for city, parent, archive, request_sha, request_bytes, shard_bytes, map_bytes in CITIES:
        request = prep / ("MAP_RECHECK_REQUEST_V4_%s_20261031.json" % city.upper())
        require(request.is_file() and not request.is_symlink()
                and request.stat().st_size == request_bytes
                and digest(request.read_bytes()) == request_sha,
                "map request identity differs: " + city)
        cities[city] = {
            "status": "NOT_STARTED", "role": "D0", "parent_log": parent,
            "archive": archive, "request_path": str(request),
            "request_sha256": request_sha, "request_bytes": request_bytes,
            "shard_bytes": shard_bytes, "map_bytes": map_bytes,
            "physical_read_limit": shard_bytes + map_bytes + 2147483648,
            "logical_rchar_limit": 4 * (shard_bytes + map_bytes) + 536870912,
            "map_attempt_number": None, "report_remote_path": None,
            "report_sha256": None, "receipt_sha256": None,
        }
    entry = {
        "schema": "skillformer_post_review_099_scaleout_evidence_actions_v1",
        "status": "LOCAL_PREPARATION_ONLY_ALL_OPERATIONAL_SWITCHES_LOCKED_PENDING_CROSS_FAMILY_REVIEW",
        "review_099_response_sha256": REVIEW_099,
        "cross_family_review_status": "PENDING_CROSS_FAMILY_REVIEW",
        "approved_runner_path": "aris-handoff/tools/scaleout_evidence_runner_v1.py",
        "approved_runner_sha256": RUNNER_SHA,
        "approved_gate_path": str(prep / "update_execution_policy_gate_v4.py"),
        "approved_gate_sha256": GATE_SHA,
        "fixed_action_order": list(DOCS), "active_action": None, "active_city": None,
        "actions": actions, "map_recheck_cities": cities,
        "accepted_full_stat_report": {
            "path": ("aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
                     "local_engineering_batch3/POST_REVIEW_091_SCALEOUT_PREPARATION_20261031/"
                     "FULL_STAT_EXECUTE_V2_ATTEMPT3/001_full_stat.stdout.bin"),
            "sha256": "b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6",
            "bytes": 1093148,
        },
        "map_tool_v4_sha256": "3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368",
        "server_action_execution_rule": (
            "each action requires separate user approval and sandbox_permissions=require_escalated "
            "only for the exact runner command; gate open/close are local and unprivileged"),
        "retry_performed": False, "automatic_cleanup_performed": False,
        "execution_forbidden": True,
    }
    entry.update({key: False for key in AUTH})
    return entry


def run(policy, prep, audit):
    require(policy.is_file() and not policy.is_symlink(), "policy is not a plain file")
    require(not audit.exists() and not audit.is_symlink(), "audit already exists")
    raw_before = policy.read_bytes()
    require(digest(raw_before) == EXPECTED_BEFORE, "policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    require(isinstance(before, dict) and len(before) == 46 and TARGET not in before,
            "policy before-image shape differs")
    entry = build_entry(prep)
    closing = text_before.rfind("}")
    require(closing >= 0 and not text_before[closing + 1:].strip(), "policy closing brace differs")
    newline = "\r\n" if "\r\n" in text_before else "\n"
    rendered = json.dumps(entry, ensure_ascii=False, allow_nan=False, indent=2)
    rendered = rendered.replace("\n", newline + "  ")
    insertion = "," + newline + "  " + json.dumps(TARGET) + ": " + rendered + newline
    text_after = text_before[:closing] + insertion + text_before[closing:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)
    require(list(after) == list(before) + [TARGET], "new entry was not appended exactly once")
    require(all(before[key] == after[key] for key in before), "an existing entry changed")
    require(raw_after[:closing] == raw_before[:closing], "raw existing policy prefix changed")
    require(all(value is False for key, value in entry.items() if key.endswith("_authorized"))
            and entry["execution_forbidden"] is True,
            "new entry is not fully locked")
    pending = policy.with_name(policy.name + ".review099-entry.pending")
    require(not pending.exists() and not pending.is_symlink(), "pending path exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy))
    written = policy.read_bytes()
    require(written == raw_after, "policy writeback differs")
    result = {
        "schema": "skillformer_policy_entry_initialization_audit_v1",
        "target_entry": TARGET, "initializer_sha256": digest(Path(__file__).read_bytes()),
        "policy_sha256_before": EXPECTED_BEFORE, "policy_sha256_after": digest(written),
        "existing_entry_count": 46, "existing_46_entries_equal": True,
        "existing_entries_aggregate_sha256_before": aggregate(before),
        "existing_entries_aggregate_sha256_after": aggregate(
            {key: after[key] for key in before}),
        "raw_existing_policy_prefix_unchanged": True,
        "new_entry_appended": True, "authorization_switch_count": len(AUTH),
        "true_authorization_switches_after": [], "execution_forbidden_after": True,
        "server_connection_performed": False, "process_started": False,
        "self_review_performed": False,
    }
    with open(audit, "xb") as handle:
        handle.write((json.dumps(result, ensure_ascii=False, sort_keys=True,
                                 indent=2) + "\n").encode("utf-8"))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--prep", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        print(json.dumps(run(args.policy, args.prep, args.audit), sort_keys=True))
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
