"""Finalize the real K bracket bundle only after exact authorization and clock pins.

This is a local builder.  It never edits execution_policy.json or connects to
the server.  The output remains unapproved until a cross-family review and two
separate user approvals (upload, then read) are recorded by the gate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
STABLE = HERE / "STABLE_BUNDLE_V2"
FILES = STABLE / "files"
CHAIN_DIR = (HERE.parent / "POST_20261105_K_BRACKET_SENSITIVITY_V1")
CHAIN = (
    "k_select_common_v3.py", "k_select_gate_v3.py", "k_select_runner_v3.py",
    "k_select_remote_v3.py", "k_select_worker_v3.py",
    "formal_k_bracket_v1.py",
)
REPORT_CAP = 128 << 20
WIRE_CAP = 180 << 20
PACKAGE_CAP = 32 << 20


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(path, cap=256 << 20):
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "missing/non-absolute/symlink: " + str(path))
    require(path.stat().st_size <= cap, "file cap exceeded: " + str(path))
    data = path.read_bytes()
    require(len(data) <= cap, "read cap exceeded: " + str(path))
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    return digest(raw(Path(path).resolve()))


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


def remote_pin(remote_root, name, file_sha):
    return {"path": str(PurePosixPath(remote_root) / name), "sha256": file_sha}


def parse_time(value):
    instant = datetime.fromisoformat(value)
    require(instant.tzinfo is not None, "timestamp lacks timezone")
    return instant.astimezone(timezone.utc)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorized-policy", type=Path, required=True)
    parser.add_argument("--clock", type=Path, required=True)
    parser.add_argument("--output", type=Path,
                        default=HERE / "FINALIZED_REAL_BUNDLE_V1")
    args = parser.parse_args(argv)
    output = args.output.resolve()
    require(not output.exists(), "final output already exists")

    summary = json.loads(raw((STABLE / "SUMMARY.json").resolve()))
    inputs = json.loads(raw((STABLE / "FINALIZATION_INPUTS_V1.json").resolve()))
    template = json.loads(raw(
        (STABLE / "K_CONTROL_POLICY_AUTHORIZATION_TEMPLATE_V1.json").resolve()))
    require(summary["status"] == "PASS_LOCAL_STABLE_INPUTS_ONLY"
            and inputs["status"] ==
            "LOCAL_STABLE_INPUTS_READY_NOT_AUTHORIZED_NOT_EXECUTABLE",
            "stable preparation is not ready")

    policy_path = args.authorized_policy.resolve()
    policy = json.loads(raw(policy_path, 1 << 20))
    auth = policy.get("input_only_K")
    expected = template["input_only_K_template"]
    require(isinstance(auth, dict), "input_only_K authorization absent")
    require(auth.get("authorized") is True,
            "explicit input_only_K authorization is not true")
    for key, value in expected.items():
        if key not in {"authorized", "expires_at"}:
            require(auth.get(key) == value, "authorized K field differs: " + key)
    expiry = parse_time(auth.get("expires_at", ""))
    require((expiry - datetime.now(timezone.utc)).total_seconds() >= 7 * 3600,
            "K authorization has less than seven hours remaining")

    clock_path = args.clock.resolve()
    clock = json.loads(raw(clock_path, 1 << 20))
    require(clock.get("schema") == "skillformer_server_clock_offset_measurement_v1"
            and clock.get("contract_id") == "SF-OBS-BOUNDARY-20261026-v1"
            and type(clock.get("round_trip_seconds")) in {int, float}
            and 0 <= clock["round_trip_seconds"] <= 10
            and type(clock.get("server_clock_offset_seconds")) is int
            and abs(clock["server_clock_offset_seconds"]) <= 3600,
            "clock measurement differs")
    age = (datetime.now(timezone.utc) - parse_time(clock["local_before_utc"])).total_seconds()
    require(0 <= age <= 86400, "clock measurement is stale/future")

    stable_uploads = inputs["stable_upload_files"]
    for name, item in stable_uploads.items():
        require(Path(item["path"]).name == name
                and sha(Path(item["path"]).resolve()) == item["sha256"],
                "stable upload pin differs: " + name)

    remote_root = inputs["remote_root"]
    policy_name = "K_control_policy_authorized.json"
    uploads = {name: {"path": str(Path(item["path"]).resolve()),
                      "sha256": item["sha256"]}
               for name, item in stable_uploads.items()}
    uploads[policy_name] = pin(policy_path)
    controls = dict(inputs["controls_without_policy"])
    controls["policy"] = remote_pin(remote_root, policy_name,
                                    uploads[policy_name]["sha256"])
    spec = {
        "schema": "skillformer_k_select_action_v1",
        "job": "K_SELECT",
        "mode": "PRODUCTION",
        "read_roles": ["D0", "A"],
        "A_future_read": False,
        "B_access": False,
        "max_seconds": inputs["reader_seconds"],
        "max_records": inputs["max_records"],
        "max_output_bytes": inputs["report_cap_bytes"],
        "module_sha256": inputs["module_sha256"],
        "controls": controls,
        "a_timelines": inputs["a_timelines"],
        "matching_rule": inputs["matching_rule"],
        "output_dir": inputs["output_dir"],
    }
    output.mkdir(parents=True)
    write_new(output / "spec.json", canon(spec))
    uploads["spec.json"] = pin(output / "spec.json")
    lock = {name: item["sha256"] for name, item in uploads.items()
            if name != "spec.json"}
    write_new(output / "dependency_lock.json", canon(lock))
    chain_sha = {name: sha(CHAIN_DIR / name) for name in CHAIN}
    require(chain_sha["k_select_worker_v3.py"] ==
            uploads["k_select_worker_v3.py"]["sha256"]
            and chain_sha["formal_k_bracket_v1.py"] ==
            uploads["formal_k_bracket_v1.py"]["sha256"],
            "chain/upload worker or bracket differs")

    def plan(entry, action):
        value = {
            "schema": "skillformer_k_bracket_plan_v1",
            "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "entry": entry,
            "action": action,
            "remote_root": remote_root,
            "chain_sha256": chain_sha,
            "reader_seconds": inputs["reader_seconds"],
            "report_cap_bytes": REPORT_CAP,
            "wire_cap_bytes": WIRE_CAP,
            "reader_spec": uploads["spec.json"],
            "dependency_lock": pin(output / "dependency_lock.json"),
            "uploads": uploads,
        }
        if action == "read":
            value["upload_entry"] = inputs["upload_entry"]
        return value

    upload_plan = plan(inputs["upload_entry"], "upload")
    read_plan = plan(inputs["read_entry"], "read")
    write_new(output / "upload_plan.json", canon(upload_plan))
    write_new(output / "read_plan.json", canon(read_plan))
    total = sum(Path(item["path"]).stat().st_size for item in uploads.values())
    require(total <= PACKAGE_CAP, "final upload package exceeds 32 MiB")
    require(all(Path(item["path"]).stat().st_size <= 8 << 20
                for item in uploads.values()), "final upload item exceeds 8 MiB")

    approval_common = {
        "schema": "skillformer_k_bracket_approval_v1",
        "attempt_number": 1,
        "request_document_sha256": "BIND_AFTER_CROSS_FAMILY_REVIEW",
        "review_status": "PASS_REQUIRED",
        "review_response_sha256": "BIND_AFTER_CROSS_FAMILY_REVIEW",
        "clock_measurement": pin(clock_path),
        "expires_at": "BIND_AFTER_USER_ACTION_APPROVAL",
        "server_expires_at": "DERIVE_USING_PINNED_CLOCK_OFFSET",
        "other_mainline_server_action_running_user_confirmed":
            "BIND_AT_ACTION_APPROVAL",
        "occupancy_window_id": "BIND_AT_ACTION_APPROVAL",
        "user_approval_verbatim": "BIND_AT_ACTION_APPROVAL",
    }
    for action, plan_path in (("upload", output / "upload_plan.json"),
                              ("read", output / "read_plan.json")):
        value = dict(approval_common)
        value.update(action=action, plan_sha256=sha(plan_path))
        write_new(output / (action + "_approval_template.json"), canon(value))

    request = "# K bounded-bracket real execution request (UNAPPROVED)\n\n"
    request += "Status: LOCAL FINALIZED MATERIALS; CROSS-FAMILY REVIEW AND SEPARATE USER APPROVALS REQUIRED.\n\n"
    request += "- Contract: SF-OBS-BOUNDARY-20261026-v1\n"
    request += "- Roles: D0 and A inputs only; `A_future_read=false`; `B_access=false`; CPU only.\n"
    request += "- This computes the registered K candidate plus the approved bounded sensitivity diagnostic.\n"
    request += "- The result does not freeze K; an explicit later user decision is required.\n"
    request += "- Upload and read are two separate one-shot actions. The read gate requires the same-root upload PASS.\n"
    request += "- No retry, cleanup, automatic reconnect, GPU use, target read, DB read, or threshold relaxation.\n"
    request += "- Upload plan SHA-256: `" + sha(output / "upload_plan.json") + "`\n"
    request += "- Read plan SHA-256: `" + sha(output / "read_plan.json") + "`\n"
    request += "- Authorized K policy SHA-256: `" + uploads[policy_name]["sha256"] + "`\n"
    request += "- Clock SHA-256: `" + sha(clock_path) + "`\n"
    request += "- Stable input bundle summary SHA-256: `" + sha(STABLE / "SUMMARY.json") + "`\n"
    request += "\nExact commands and occupancy facts must be added only after cross-family PASS and user approval.\n"
    write_new(output / "K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V1.md",
              request.encode("utf-8"))
    result = {
        "schema": "skillformer_k_bracket_real_finalization_summary_v1",
        "status": "FINALIZED_LOCALLY_PENDING_CROSS_FAMILY_REVIEW_AND_USER_APPROVALS",
        "authorized_policy": pin(policy_path),
        "clock_measurement": pin(clock_path),
        "clock_age_seconds_at_finalization": age,
        "upload_plan": pin(output / "upload_plan.json"),
        "read_plan": pin(output / "read_plan.json"),
        "request_draft": pin(output / "K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V1.md"),
        "upload_file_count": len(uploads),
        "upload_bytes": total,
        "K_computed": False,
        "K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
    }
    write_new(output / "SUMMARY.json", canon(result))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
