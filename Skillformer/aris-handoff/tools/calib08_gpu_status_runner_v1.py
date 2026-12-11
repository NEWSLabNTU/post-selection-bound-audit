"""Run the separately approved calib08 aggregate GPU-status read once.

The script bytes are streamed as stdin to one fixed Windows OpenSSH process;
``shell=False`` is always used.  Server stdout/stderr and return code land in a
new local evidence directory.  No server file is written and no process-detail
GPU query is permitted by the pinned script.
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
ENTRY = "calib08_gpu_status"
CALIB08 = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" / "calib08")
SCRIPT = CALIB08 / "gpu_status_readonly_v1.sh"
SCRIPT_SHA256 = "f98701025dc22b2cc0c04c68ea14f776e35ec6f38b7aec9e36aee3610894ab1d"
REQUEST = CALIB08 / "CALIB08_GPU_STATUS_EXECUTION_REQUEST_V1.md"
GATE = TOOLS / "update_calib08_gpu_status_gate_v1.py"
RECORD = CALIB08 / "GPU_STATUS_ATTEMPT1"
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
    policy = json.loads(POLICY.read_bytes())
    entry = policy.get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == "skillformer_gpu_status_action_v1",
            "GPU-status policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == ALLOWED_TRUE and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "gpu-status",
            "GPU-status policy gate is not exactly open")
    require(entry.get("attempts_started") == 1 and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "GPU-status attempt state differs")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_script_sha256") == SCRIPT_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST),
            "GPU-status approved bytes differ")
    approval = entry.get("active_approval")
    require(isinstance(approval, dict)
            and isinstance(approval.get("user_approval_verbatim"), str)
            and approval["user_approval_verbatim"].strip()
            and approval.get("other_mainline_server_action_running_user_confirmed") is False
            and type(approval.get("other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and approval["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and approval.get("review_status") == "PASS",
            "GPU-status approval facts/review differ")
    require(not os.path.lexists(RECORD), "GPU-status attempt record already exists")
    return entry, digest(POLICY.read_bytes())


def run():
    entry, policy_sha = validate_policy()
    script_raw = SCRIPT.read_bytes()
    require(digest(script_raw) == SCRIPT_SHA256 and len(script_raw) <= 64 * 1024,
            "GPU-status script bytes differ")
    RECORD.mkdir(mode=0o700)
    stdout_path, stderr_path = RECORD / "stdout.bin", RECORD / "stderr.bin"
    argv = [str(item) for item in transport.ssh_argv(REMOTE)]
    with open(SCRIPT, "rb") as source, open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        process = subprocess.Popen(argv, stdin=source, stdout=stdout, stderr=stderr, shell=False)
        try:
            returncode = process.wait(timeout=90)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
            returncode = 124
    (RECORD / "exit_code.txt").write_bytes((str(returncode) + "\n").encode("ascii"))
    stdout_raw, stderr_raw = stdout_path.read_bytes(), stderr_path.read_bytes()
    summary = {
        "schema": "skillformer_calib08_gpu_status_summary_v1",
        "status": "GPU_STATUS_READ_PASS" if returncode == 0 and not stderr_raw else "GPU_STATUS_READ_FAILED",
        "returncode": returncode,
        "stdout_sha256": digest(stdout_raw), "stdout_bytes": len(stdout_raw),
        "stderr_sha256": digest(stderr_raw), "stderr_bytes": len(stderr_raw),
        "script_sha256": SCRIPT_SHA256, "runner_sha256": sha256_file(__file__),
        "request_document_sha256": sha256_file(REQUEST), "policy_sha256": policy_sha,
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
