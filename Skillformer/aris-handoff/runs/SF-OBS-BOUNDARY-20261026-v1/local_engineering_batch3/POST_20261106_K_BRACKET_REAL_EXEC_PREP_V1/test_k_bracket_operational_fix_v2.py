"""Deterministic local checks for FINALIZED_REAL_BUNDLE_V2."""
from __future__ import annotations

import base64
import copy
import gzip
import hashlib
import importlib.util
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "FINALIZED_REAL_BUNDLE_V2"
EVIDENCE = HERE / "test-evidence" / "K_REAL_OPERATIONAL_FIX_V2"
COMMON_PATH = (HERE.parent / "POST_20261105_K_BRACKET_SENSITIVITY_V1" /
               "k_select_common_v3.py")
REMOTE_PATH = COMMON_PATH.with_name("k_select_remote_v3.py")
REVIEW_SHA = "54d31722afdeb639b51c5c261230f8022ea9a531812b3673ba896d7010d41737"


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_common():
    spec = importlib.util.spec_from_file_location("k_fix_common", COMMON_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def instantiate(template, request_sha, clock):
    value = copy.deepcopy(template)
    now = datetime.now(timezone.utc)
    expiry = now + timedelta(hours=8)
    server_expiry = expiry + timedelta(
        seconds=clock["server_clock_offset_seconds"])
    value.update({
        "request_document_sha256": request_sha,
        "review_status": "PASS",
        "review_response_sha256": REVIEW_SHA,
        "expires_at": expiry.isoformat(),
        "server_expires_at": server_expiry.isoformat(),
        "user_approval_verbatim": "synthetic local field-shape test only",
        "occupancy_window_id": "k-bracket-local-test-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True,
        "K_mainline_mutex_released_user_confirmed": True,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 400,
        "other_mainline_server_action_running_user_confirmed": False,
        "coexistence_decision_path": None,
        "coexistence_decision_sha256": None,
        "coexistence_other_mainline_job_name": None,
        "coexistence_user_decision_verbatim": None,
        "coexistence_other_mainline_reply_sha256": None,
    })
    return value


def expect_rejected(common, value, plan_sha, request_sha, label):
    try:
        common.validate_approval(value, plan_sha, request_sha)
    except (KeyError, TypeError, ValueError):
        return
    raise AssertionError(label + " was accepted")


def main():
    require(not EVIDENCE.exists(), "test evidence already exists")
    common = load_common()
    request_sha = sha(OUT / "K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V2.md")
    clock = json.loads(Path(json.loads(
        (OUT / "upload_approval_template_v2.json").read_text("utf-8"))[
            "clock_measurement"]["path"]).read_bytes())
    approvals = {}
    for action in ("upload", "read"):
        template_path = OUT / (action + "_approval_template_v2.json")
        template = json.loads(template_path.read_bytes())
        plan_sha = sha(OUT / (action + "_plan.json"))
        value = instantiate(template, request_sha, clock)
        common.validate_approval(value, plan_sha, request_sha)
        missing = copy.deepcopy(value)
        del missing["occupancy_hold_user_guaranteed"]
        expect_rejected(common, missing, plan_sha, request_sha,
                        action + " missing validator field")
        short = copy.deepcopy(value)
        short["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] = 59
        expect_rejected(common, short, plan_sha, request_sha,
                        action + " short quiet window")
        false_with_coexistence = copy.deepcopy(value)
        false_with_coexistence["coexistence_other_mainline_job_name"] = "BAD"
        expect_rejected(common, false_with_coexistence, plan_sha, request_sha,
                        action + " false-running coexistence field")
        approvals[action] = {
            "template_sha256": sha(template_path),
            "positive_validator_pass": True,
            "missing_field_rejected": True,
            "short_quiet_window_rejected": True,
            "false_running_coexistence_rejected": True,
        }

    plan = json.loads((OUT / "upload_plan.json").read_bytes())
    package = common.canon({
        name: base64.b64encode(common.read_pin(item, 4 << 20)).decode("ascii")
        for name, item in plan["uploads"].items()
    })
    compressed = gzip.compress(package, mtime=0)
    package_b64 = base64.b64encode(compressed).decode("ascii")
    config = {
        "action": "upload",
        "remote_root": plan["remote_root"],
        "reader_seconds": 60,
        "report_cap_bytes": common.REPORT_CAP,
        "server_expires_at": "9999-12-31T23:59:59.999999+00:00",
        "files": {name: {"sha256": item["sha256"]}
                  for name, item in plan["uploads"].items()},
        "package_b64": package_b64,
    }
    payload = (("CONFIG=" + repr(config) + "\n").encode("ascii")
               + REMOTE_PATH.read_bytes())
    recorded = json.loads((OUT / "transport_payload_cap_report_v1.json").read_bytes())
    require(recorded["unpacked_package_bytes"] == len(package),
            "unpacked byte count differs")
    require(recorded["compressed_package_bytes"] == len(compressed),
            "compressed byte count differs")
    require(recorded["encoded_package_bytes"] == len(package_b64),
            "encoded byte count differs")
    require(recorded["transport_payload_bytes"] == len(payload),
            "transport byte count differs")
    require(len(package_b64) <= 2 << 20 and len(payload) <= common.SCRIPT_CAP,
            "transport cap exceeded")

    result = {
        "schema": "skillformer_k_bracket_operational_fix_test_v2",
        "status": "PASS",
        "approvals": approvals,
        "upload_file_count": len(plan["uploads"]),
        "encoded_package_bytes": len(package_b64),
        "encoded_margin_bytes": (2 << 20) - len(package_b64),
        "transport_payload_bytes": len(payload),
        "transport_margin_bytes": common.SCRIPT_CAP - len(payload),
        "immutable_plan_sha256": {
            "upload": sha(OUT / "upload_plan.json"),
            "read": sha(OUT / "read_plan.json"),
        },
        "server_connected": False,
        "real_policy_modified": False,
        "K_frozen": False,
    }
    EVIDENCE.mkdir(parents=True)
    (EVIDENCE / "TEST_RESULT.json").write_bytes(common.canon(result))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("FAIL: " + str(exc), file=sys.stderr)
        raise SystemExit(2)

