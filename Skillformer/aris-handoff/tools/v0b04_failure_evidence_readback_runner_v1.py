"""Read back one fixed v0b04 failure-evidence whitelist without server writes."""
from __future__ import annotations

import base64
import binascii
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
if hashlib.sha256(TRANSPORT.read_bytes()).hexdigest() != TRANSPORT_SHA256:
    raise RuntimeError("transport bytes differ")
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
import first_d0_server_request_runner_v3 as transport


POLICY = HANDOFF / "config" / "execution_policy.json"
ENTRY = "v0b04_failure_evidence_readback_v1"
ENTRY_SCHEMA = "skillformer_v0b04_failure_evidence_readback_action_v1"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261103_V0B04_FAILURE_EVIDENCE_READBACK_V1")
SCRIPT = PACKAGE / "v0b04_failure_evidence_readback_v1.sh"
SCRIPT_SHA256 = "8cd52e121322f346a23f643d8fb6f75f0b78fc173fb91e6c5ef638e5205795e4"
REQUEST = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_EXECUTION_REQUEST_V1.md"
GATE = TOOLS / "update_v0b04_failure_evidence_readback_gate_v1.py"
RECORD = PACKAGE / "READBACK_ATTEMPT1"
ALLOWED_TRUE = {"runner_action_execution_authorized", "server_connection_authorized",
                "failure_evidence_read_authorized"}
REMOTE = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 120 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + transport.WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + transport.WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)
EXPECTED = (
    ("stderr.bin", 1048576),
    ("stdout.bin", 1048576),
    ("supervisor_receipt.json", 8388608),
    ("gnu_time.txt", 65536),
    ("supervisor_exit_code.txt", 64),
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
            "failure-evidence policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == ALLOWED_TRUE and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "failure-evidence-readback",
            "failure-evidence policy gate is not exactly open")
    require(entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "failure-evidence attempt state differs")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_script_sha256") == SCRIPT_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST),
            "failure-evidence approved bytes differ")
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
            "failure-evidence approval/active-hold facts differ")
    require(not os.path.lexists(RECORD), "failure-evidence attempt record already exists")
    return entry, digest(raw)


def parse_payload(raw):
    lines = raw.splitlines()
    require(lines and len(lines[0].split(b"\t")) == 5
            and lines[0].startswith(b"PREFLIGHT\t"),
            "preflight line differs")
    preflight = lines[0].decode("ascii").split("\t")[1:]
    cursor, files = 1, []
    for expected_name, cap in EXPECTED:
        require(cursor + 2 < len(lines), "readback payload ended early")
        header = lines[cursor].decode("ascii").split("\t")
        require(len(header) == 4 and header[0] == "FILE"
                and header[1] == expected_name, "file header differs")
        size, remote_sha = int(header[2]), header[3]
        require(0 <= size <= cap and len(remote_sha) == 64,
                "file size or SHA header differs")
        try:
            content = base64.b64decode(lines[cursor + 1], validate=True)
        except Exception as exc:
            raise Refused("file base64 differs: %s" % expected_name) from exc
        end = lines[cursor + 2].decode("ascii").split("\t")
        require(end == ["END", expected_name]
                and len(content) == size and digest(content) == remote_sha,
                "file content binding differs: %s" % expected_name)
        files.append((expected_name, content, remote_sha))
        cursor += 3
    require(cursor + 1 == len(lines)
            and lines[cursor] == b"READBACK_COMPLETE\t5",
            "readback completion marker differs")
    return preflight, files


def run():
    entry, policy_sha = validate_policy()
    script_raw = SCRIPT.read_bytes()
    require(digest(script_raw) == SCRIPT_SHA256 and len(script_raw) <= 64 * 1024,
            "failure-evidence script bytes differ")
    RECORD.mkdir(mode=0o700)
    stdout_path, stderr_path = RECORD / "stdout.bin", RECORD / "stderr.bin"
    argv = [str(item) for item in transport.ssh_argv(REMOTE)]
    with open(SCRIPT, "rb") as source, open(stdout_path, "xb") as stdout, \
            open(stderr_path, "xb") as stderr:
        process = subprocess.Popen(
            argv, stdin=source, stdout=stdout, stderr=stderr, shell=False)
        try:
            returncode = process.wait(timeout=150)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
            returncode = 124
    stdout_raw, stderr_raw = stdout_path.read_bytes(), stderr_path.read_bytes()
    status, preflight, file_rows = "FAILURE_EVIDENCE_READ_FAILED", None, []
    if returncode == 0 and not stderr_raw:
        try:
            preflight, parsed = parse_payload(stdout_raw)
            readback = RECORD / "readback"
            readback.mkdir(mode=0o700)
            for name, content, remote_sha in parsed:
                path = readback / name
                path.write_bytes(content)
                file_rows.append({"name": name, "bytes": len(content),
                                  "sha256": digest(content),
                                  "remote_sha256": remote_sha})
            status = "FAILURE_EVIDENCE_READ_PASS"
        except (Refused, ValueError, UnicodeError, binascii.Error):
            status = "FAILURE_EVIDENCE_READ_FAILED"
    summary = {
        "schema": "skillformer_v0b04_failure_evidence_readback_summary_v1",
        "status": status, "returncode": returncode,
        "stdout_sha256": digest(stdout_raw), "stdout_bytes": len(stdout_raw),
        "stderr_sha256": digest(stderr_raw), "stderr_bytes": len(stderr_raw),
        "preflight": preflight, "files": file_rows,
        "script_sha256": SCRIPT_SHA256, "runner_sha256": sha256_file(__file__),
        "request_document_sha256": sha256_file(REQUEST), "policy_sha256": policy_sha,
        "occupancy_window_id": entry["active_approval"]["occupancy_window_id"],
        "ssh_connections": 1, "server_write_performed": False,
        "db_or_map_read_performed": False, "numeric_array_read_performed": False,
        "directory_listing_performed": False, "retry_performed": False,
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
    return 0 if summary["status"] == "FAILURE_EVIDENCE_READ_PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
