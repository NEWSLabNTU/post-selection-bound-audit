"""Run one separately approved aggregate GPU-status read in an active hold window.

This version is deliberately not bound to calib08.  Its policy approval must
name a user-guaranteed occupancy window that is still active and not released.
The pinned script is streamed to one Windows OpenSSH process with ``shell=False``;
no server file is written and no process-detail query is permitted.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
import first_d0_server_request_runner_v3 as transport


POLICY = HANDOFF / "config" / "execution_policy.json"
ENTRY = "readonly_gpu_status_v2"
ENTRY_SCHEMA = "skillformer_readonly_gpu_status_action_v2"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261101_READONLY_GPU_STATUS_V2")
SCRIPT = PACKAGE / "gpu_status_readonly_v2.sh"
SCRIPT_SHA256 = "61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c"
REQUEST = PACKAGE / "READONLY_GPU_STATUS_EXECUTION_REQUEST_V1.md"
GATE = TOOLS / "update_readonly_gpu_status_gate_v2.py"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "GPU_STATUS_ATTEMPT1"
ALLOWED_TRUE = {"runner_action_execution_authorized", "server_connection_authorized",
                "gpu_status_read_authorized"}
REMOTE = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 60 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + transport.WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + transport.WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path):
    return digest(Path(path).read_bytes())


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def validate_policy():
    raw = POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "read-only GPU-status policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == ALLOWED_TRUE and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "gpu-status",
            "read-only GPU-status policy gate is not exactly open")
    require(entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "read-only GPU-status attempt state differs")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_script_sha256") == SCRIPT_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST),
            "read-only GPU-status approved bytes differ")
    approval = entry.get("active_approval")
    require(isinstance(approval, dict)
            and isinstance(approval.get("user_approval_verbatim"), str)
            and approval["user_approval_verbatim"].strip()
            and isinstance(approval.get("occupancy_window_id"), str)
            and approval["occupancy_window_id"].strip()
            and approval.get("occupancy_hold_user_guaranteed") is True
            and approval.get("occupancy_released_user_confirmed") is False
            and approval.get("other_mainline_server_action_running_user_confirmed") is False
            and type(approval.get(
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and approval.get("review_status") == "PASS",
            "read-only GPU-status approval/active-hold facts differ")
    require(not os.path.lexists(RECORD), "read-only GPU-status attempt record already exists")
    return entry, digest(raw)


def run():
    entry, policy_sha = validate_policy()
    script_raw = SCRIPT.read_bytes()
    require(digest(script_raw) == SCRIPT_SHA256 and len(script_raw) <= 64 * 1024,
            "read-only GPU-status script bytes differ")
    RECORD.mkdir(mode=0o700)
    stdout_path, stderr_path = RECORD / "stdout.bin", RECORD / "stderr.bin"
    argv = [str(item) for item in transport.ssh_argv(REMOTE)]
    with open(SCRIPT, "rb") as source, open(stdout_path, "xb") as stdout, \
            open(stderr_path, "xb") as stderr:
        process = subprocess.Popen(
            argv, stdin=source, stdout=stdout, stderr=stderr, shell=False)
        try:
            returncode = process.wait(timeout=90)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
            returncode = 124
    (RECORD / "exit_code.txt").write_bytes((str(returncode) + "\n").encode("ascii"))
    stdout_raw, stderr_raw = stdout_path.read_bytes(), stderr_path.read_bytes()
    approval = entry["active_approval"]
    summary = {
        "schema": "skillformer_readonly_gpu_status_summary_v2",
        "status": "GPU_STATUS_READ_PASS" if returncode == 0 and not stderr_raw
                  else "GPU_STATUS_READ_FAILED",
        "returncode": returncode,
        "stdout_sha256": digest(stdout_raw), "stdout_bytes": len(stdout_raw),
        "stderr_sha256": digest(stderr_raw), "stderr_bytes": len(stderr_raw),
        "script_sha256": SCRIPT_SHA256, "runner_sha256": sha256_file(__file__),
        "request_document_sha256": sha256_file(REQUEST), "policy_sha256": policy_sha,
        "occupancy_window_id": approval["occupancy_window_id"],
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "ssh_connections": 1, "server_write_performed": False,
        "process_detail_query_performed": False, "retry_performed": False,
        "cleanup_performed": False,
    }
    (RECORD / "SUMMARY.json").write_bytes(canonical(summary))
    return summary


def main():
    try:
        summary = run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": summary["status"],
                      "returncode": summary["returncode"]}, sort_keys=True))
    return 0 if summary["status"] == "GPU_STATUS_READ_PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
