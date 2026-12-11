"""Repair the reviewed K execution package's operational approval evidence.

This local-only builder preserves the already reviewed spec, dependency lock,
upload plan and read plan byte-for-byte.  It emits validator-shaped approval
templates and reproduces the exact upload payload construction used by runner
v3, including both the remote encoded-package cap and the complete stdin
transport cap.  It never edits execution_policy.json or connects to a server.
"""
from __future__ import annotations

import base64
import gzip
import hashlib
import json
import shutil
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "FINALIZED_REAL_BUNDLE_V1"
OUTPUT = HERE / "FINALIZED_REAL_BUNDLE_V2"
CHAIN = HERE.parent / "POST_20261105_K_BRACKET_SENSITIVITY_V1"
CLOCK = (HERE.parent / "CLOCK_GENERIC_V1" /
         "scaleout_clock_remeasure_kbr1106a" / "CLOCK_MEASURE_ATTEMPT1" /
         "clock_measurement.json")
PROVENANCE = HERE / "ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md"
PRIOR_REVIEW = HERE / "CLAUDE_FINALIZED_PACKAGE_REVIEW_CALL_V1" / "REVIEW_RESPONSE.md"

SCRIPT_CAP = 2 << 20
ENCODED_PACKAGE_CAP = 2 << 20
PER_FILE_CAP = 4 << 20
REPORT_CAP = 128 << 20

IMMUTABLE = {
    "spec.json": "0ebffb6adae835d42f470d9587ccfd31f27e9383bacb49ae83f6c52ac534a89b",
    "dependency_lock.json": "85099d5dccca92945026e8c77f34b06aed762fec07e56f7e3d1914ed47ff7d09",
    "upload_plan.json": "1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce",
    "read_plan.json": "11a77f889c2df2593a29f4a7a7d6227cb889b90880d2c5afa48c3cc8d9ebb7ec",
}
PRIOR_REVIEW_SHA256 = "54d31722afdeb639b51c5c261230f8022ea9a531812b3673ba896d7010d41737"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(path, cap=256 << 20):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "missing/symlink: " + str(path))
    require(path.stat().st_size <= cap, "file cap exceeded: " + str(path))
    data = path.read_bytes()
    require(len(data) <= cap, "read cap exceeded: " + str(path))
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    return digest(raw(path))


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def write_new(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as stream:
        stream.write(data)


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path)}


def copy_immutable():
    for name, expected in IMMUTABLE.items():
        source = SOURCE / name
        require(sha(source) == expected, "reviewed immutable SHA differs: " + name)
        target = OUTPUT / name
        write_new(target, raw(source))
        require(sha(target) == expected, "immutable copy differs: " + name)


def template(action, plan_sha):
    # Every key read by k_select_common_v3.validate_approval and the pinned
    # generic coexistence validator is present.  Runtime facts remain explicit
    # placeholders and therefore cannot be mistaken for an approval.
    return {
        "schema": "skillformer_k_bracket_approval_v1",
        "action": action,
        "attempt_number": 1,
        "plan_sha256": plan_sha,
        "request_document_sha256": "BIND_TO_REVIEWED_REQUEST_AT_ACTION_APPROVAL",
        "review_status": "PASS_REQUIRED",
        "review_response_sha256": "BIND_TO_CROSS_FAMILY_RESPONSE_AT_ACTION_APPROVAL",
        "clock_measurement": pin(CLOCK),
        "expires_at": "BIND_AT_ACTION_APPROVAL",
        "server_expires_at": "DERIVE_USING_PINNED_CLOCK_OFFSET",
        "user_approval_verbatim": "BIND_AT_ACTION_APPROVAL",
        "occupancy_window_id": "BIND_AT_ACTION_APPROVAL",
        "occupancy_hold_user_guaranteed": "BIND_TRUE_AT_ACTION_APPROVAL",
        "occupancy_released_user_confirmed": "BIND_FALSE_AT_ACTION_APPROVAL",
        "vpn_connected_user_confirmed": "BIND_TRUE_AT_ACTION_APPROVAL",
        "local_awake_user_confirmed": "BIND_TRUE_AT_ACTION_APPROVAL",
        "K_mainline_mutex_released_user_confirmed": "BIND_TRUE_AT_ACTION_APPROVAL",
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed":
            "BIND_INTEGER_AT_LEAST_60_AT_ACTION_APPROVAL",
        "other_mainline_server_action_running_user_confirmed":
            "BIND_BOOLEAN_AT_ACTION_APPROVAL",
        "coexistence_decision_path": "BIND_ABSOLUTE_PATH_OR_NULL_AT_ACTION_APPROVAL",
        "coexistence_decision_sha256": "BIND_SHA256_OR_NULL_AT_ACTION_APPROVAL",
        "coexistence_other_mainline_job_name": "BIND_JOB_OR_NULL_AT_ACTION_APPROVAL",
        "coexistence_user_decision_verbatim": "BIND_VERBATIM_OR_NULL_AT_ACTION_APPROVAL",
        "coexistence_other_mainline_reply_sha256": "BIND_SHA256_OR_NULL_AT_ACTION_APPROVAL",
    }


def transport_report(upload_plan):
    uploads = upload_plan["uploads"]
    package = canon({
        name: base64.b64encode(raw(item["path"], PER_FILE_CAP)).decode("ascii")
        for name, item in uploads.items()
    })
    compressed = gzip.compress(package, mtime=0)
    package_b64 = base64.b64encode(compressed).decode("ascii")
    # ISO datetime.max with timezone has the longest representation that the
    # real runner can place in this field.  Thus this payload is conservative
    # for the eventual approval's concrete server cutoff string.
    config = {
        "action": "upload",
        "remote_root": upload_plan["remote_root"],
        "reader_seconds": 60,
        "report_cap_bytes": REPORT_CAP,
        "server_expires_at": "9999-12-31T23:59:59.999999+00:00",
        "files": {name: {"sha256": item["sha256"]}
                  for name, item in uploads.items()},
        "package_b64": package_b64,
    }
    remote = raw(CHAIN / "k_select_remote_v3.py", 1 << 20)
    payload = (("CONFIG=" + repr(config) + "\n").encode("ascii") + remote)
    report = {
        "schema": "skillformer_k_bracket_transport_cap_report_v1",
        "status": "PASS" if (len(package_b64) <= ENCODED_PACKAGE_CAP
                                and len(payload) <= SCRIPT_CAP) else "FAIL",
        "upload_plan": pin(OUTPUT / "upload_plan.json"),
        "upload_file_count": len(uploads),
        "unpacked_package_bytes": len(package),
        "compressed_package_bytes": len(compressed),
        "encoded_package_bytes": len(package_b64),
        "remote_encoded_cap_bytes": ENCODED_PACKAGE_CAP,
        "remote_encoded_margin_bytes": ENCODED_PACKAGE_CAP - len(package_b64),
        "transport_payload_bytes": len(payload),
        "transport_script_cap_bytes": SCRIPT_CAP,
        "transport_margin_bytes": SCRIPT_CAP - len(payload),
        "conservative_server_expires_at": config["server_expires_at"],
        "remote_module_sha256": digest(remote),
        "passes": len(package_b64) <= ENCODED_PACKAGE_CAP and len(payload) <= SCRIPT_CAP,
    }
    require(report["passes"], "exact upload payload exceeds a transport cap")
    return report


def main():
    require(not OUTPUT.exists(), "v2 output already exists")
    require(sha(PRIOR_REVIEW) == PRIOR_REVIEW_SHA256, "prior review SHA differs")
    OUTPUT.mkdir(parents=True)
    copy_immutable()
    write_new(OUTPUT / "ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md",
              raw(PROVENANCE, 1 << 20))

    upload_plan = json.loads(raw(OUTPUT / "upload_plan.json"))
    read_plan = json.loads(raw(OUTPUT / "read_plan.json"))
    write_new(OUTPUT / "upload_approval_template_v2.json",
              canon(template("upload", sha(OUTPUT / "upload_plan.json"))))
    write_new(OUTPUT / "read_approval_template_v2.json",
              canon(template("read", sha(OUTPUT / "read_plan.json"))))
    report = transport_report(upload_plan)
    write_new(OUTPUT / "transport_payload_cap_report_v1.json", canon(report))

    request = """# K bounded-bracket real execution request v2 (UNAPPROVED)

Status: LOCAL OPERATIONAL FIX COMPLETE; LIMITED CROSS-FAMILY REREVIEW AND
SEPARATE USER APPROVALS REQUIRED.

- Contract: SF-OBS-BOUNDARY-20261026-v1.
- The reviewed spec, dependency lock, upload plan and read plan are byte-identical
  to the package that received Claude Opus 5.5 PASS.
- Upload/read approval templates now contain every field consumed by the exact
  v3 approval validator and generic coexistence validator.  Runtime facts are
  still placeholders and cannot authorize an action.
- The exact 261-item upload payload was reconstructed with the runner v3 byte
  algorithm and passes both 2 MiB caps; see the pinned cap report below.
- The two historical anchor-difference labels are mapped to the same verbatim
  user decision in the provenance record; the executable request is unchanged.
- Roles remain D0 and A inputs only; A_future_read=false; B_access=false; CPU only.
- Upload and read remain separate one-shot actions.  The read requires the
  same-root upload PASS.  There is no retry, cleanup, automatic reconnect,
  threshold relaxation, DB/target/B read, GPU use or K freeze.
- A successful result still has actual_K_frozen=false and requires an explicit
  later user freeze decision.

Bindings:
"""
    bindings = {
        "prior_cross_family_review": pin(PRIOR_REVIEW),
        "spec": pin(OUTPUT / "spec.json"),
        "dependency_lock": pin(OUTPUT / "dependency_lock.json"),
        "upload_plan": pin(OUTPUT / "upload_plan.json"),
        "read_plan": pin(OUTPUT / "read_plan.json"),
        "upload_approval_template": pin(OUTPUT / "upload_approval_template_v2.json"),
        "read_approval_template": pin(OUTPUT / "read_approval_template_v2.json"),
        "transport_cap_report": pin(OUTPUT / "transport_payload_cap_report_v1.json"),
        "anchor_decision_provenance": pin(
            OUTPUT / "ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md"),
    }
    for name, item in bindings.items():
        request += "- %s: `%s` (SHA-256 `%s`)\n" % (name, item["path"], item["sha256"])
    request += "\nExact commands and live occupancy facts require later user approval.\n"
    write_new(OUTPUT / "K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V2.md",
              request.encode("utf-8"))
    summary = {
        "schema": "skillformer_k_bracket_operational_fix_summary_v2",
        "status": "LOCAL_FIX_PASS_PENDING_LIMITED_CROSS_FAMILY_REREVIEW",
        "immutable_reviewed_files": {name: pin(OUTPUT / name) for name in IMMUTABLE},
        "approval_templates": {
            "upload": pin(OUTPUT / "upload_approval_template_v2.json"),
            "read": pin(OUTPUT / "read_approval_template_v2.json"),
        },
        "transport_cap_report": pin(OUTPUT / "transport_payload_cap_report_v1.json"),
        "anchor_decision_provenance": pin(
            OUTPUT / "ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md"),
        "request_draft": pin(OUTPUT / "K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V2.md"),
        "upload_file_count": report["upload_file_count"],
        "K_computed": False,
        "K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
    }
    write_new(OUTPUT / "SUMMARY.json", canon(summary))
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)

