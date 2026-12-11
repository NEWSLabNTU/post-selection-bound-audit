"""Read back the fixed K reader stderr without changing server state."""
from __future__ import annotations

import base64
import binascii
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1" /
           "K_BRACKET_READER_FAILURE_READBACK_V1")
POLICY = HANDOFF / "config" / "execution_policy.json"
ENTRY = "k_bracket_reader_failure_readback_v1"
ENTRY_SCHEMA = "skillformer_k_bracket_reader_failure_readback_action_v1"
SOURCE_ENTRY = "k_bracket_real_v1_read_reapply1"
SOURCE_STATUS = "FAILED_NO_RETRY"
SOURCE_SUMMARY_SHA256 = "2740e0d37613ec74c589116f2aa3cfa27163e9d5bf2a13582d4fc199fd914ba0"
SOURCE_STDOUT_SHA256 = "c624c2b758e163581487143695f33eb7c946299cb1760b6b4512bc7a01a94b33"
REMOTE_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106"
SCRIPT = PACKAGE / "k_bracket_reader_failure_readback_v1.sh"
SCRIPT_SHA256 = "367e1d4c6699f287803ba24f7438520b792b0bd2a37f9cd62d1ea9c67ad98390"
REQUEST = PACKAGE / "K_BRACKET_READER_FAILURE_READBACK_EXECUTION_REQUEST_V1.md"
GATE = TOOLS / "update_k_bracket_reader_failure_readback_gate_v1.py"
RECORD = PACKAGE / "READBACK_ATTEMPT1"
TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
EVIDENCE = TOOLS / "generic_coexistence_evidence_v1.py"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
REPLY_BASENAME = "OTHER_MAINLINE_REPLY_V1.md"
ALLOWED_TRUE = {
    "runner_action_execution_authorized",
    "server_connection_authorized",
    "failure_evidence_read_authorized",
}
REMOTE_COMMAND = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 120 /usr/bin/env -i "
    "PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home "
    "TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t "
    "/bin/bash --noprofile --norc -s"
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
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def load_exact(path, wanted_sha, name):
    import types
    raw = Path(path).read_bytes()
    require(digest(raw) == wanted_sha, "pinned dependency SHA differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


transport = load_exact(TRANSPORT, TRANSPORT_SHA256, "k_reader_readback_transport_v1")
evidence = load_exact(EVIDENCE, EVIDENCE_SHA256, "k_reader_readback_coexistence_v1")


def validate_coexistence(approval):
    try:
        decision = evidence.validate_approval_fields(approval)
        if decision is not None:
            reply = Path(approval["coexistence_decision_path"]).with_name(REPLY_BASENAME)
            require(reply.is_file() and not reply.is_symlink()
                    and 0 < reply.stat().st_size <= 1 << 20,
                    "coexistence reply file missing/non-plain/over cap")
            require(sha256_file(reply) == decision["other_mainline_reply_sha256"],
                    "actual coexistence reply SHA differs")
        return decision
    except evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


def validate_policy():
    raw = POLICY.read_bytes()
    policy = json.loads(raw.decode("utf-8"))
    source = policy.get(SOURCE_ENTRY)
    require(isinstance(source, dict) and source.get("status") == SOURCE_STATUS,
            "source K read failure status differs")
    entry = policy.get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "reader failure readback policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == ALLOWED_TRUE
            and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "reader-failure-readback"
            and entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "reader failure readback policy gate is not exactly open")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_script_sha256") == SCRIPT_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST)
            and entry.get("source_entry") == SOURCE_ENTRY
            and entry.get("source_summary_sha256") == SOURCE_SUMMARY_SHA256
            and entry.get("source_stdout_sha256") == SOURCE_STDOUT_SHA256
            and entry.get("remote_root") == REMOTE_ROOT,
            "reader failure readback approved/source bytes differ")
    approval = entry.get("active_approval")
    require(isinstance(approval, dict)
            and isinstance(approval.get("user_approval_verbatim"), str)
            and approval["user_approval_verbatim"].strip()
            and approval.get("occupancy_hold_user_guaranteed") is True
            and approval.get("occupancy_released_user_confirmed") is False
            and approval.get("vpn_connected_user_confirmed") is True
            and approval.get("local_machine_awake_user_confirmed") is True
            and approval.get("k_mainline_mutex_released_user_confirmed") is True
            and type(approval.get(
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and approval.get("review_status") == "PASS",
            "reader failure readback approval/hold facts differ")
    validate_coexistence(approval)
    require(not os.path.lexists(RECORD), "reader failure readback record already exists")
    return entry, digest(raw)


def parse_payload(raw):
    lines = raw.splitlines()
    require(len(lines) == 8, "readback line count differs")
    started = lines[0].decode("ascii").split("\t")
    preflight = lines[1].decode("ascii").split("\t")
    header = lines[2].decode("ascii").split("\t")
    end = lines[4].decode("ascii").split("\t")
    report = lines[5].decode("ascii").split("\t")
    finished = lines[6].decode("ascii").split("\t")
    require(len(started) == 2 and started[0] == "SERVER_STARTED_AT",
            "server start line differs")
    require(len(preflight) == 5 and preflight[0] == "PREFLIGHT",
            "preflight line differs")
    require(len(header) == 4 and header[0:2] == ["FILE", "reader.stderr"],
            "reader stderr header differs")
    size, remote_sha = int(header[2]), header[3]
    require(0 <= size <= 1048576 and len(remote_sha) == 64,
            "reader stderr size/SHA differs")
    try:
        content = base64.b64decode(lines[3], validate=True)
    except (ValueError, binascii.Error) as exc:
        raise Refused("reader stderr base64 differs") from exc
    require(end == ["END", "reader.stderr"]
            and len(content) == size and digest(content) == remote_sha,
            "reader stderr content binding differs")
    require(len(report) == 4 and report[0:2] == ["REPORT_META", "report.json"]
            and report[3] == "CONTENT_NOT_READ"
            and 0 <= int(report[2]) <= 134217728,
            "report metadata differs")
    require(len(finished) == 2 and finished[0] == "SERVER_FINISHED_AT"
            and lines[7] == b"READBACK_COMPLETE\t1",
            "readback completion differs")
    return {
        "server_started_at": started[1],
        "preflight": preflight[1:],
        "reader_stderr": content,
        "reader_stderr_sha256": remote_sha,
        "report_size": int(report[2]),
        "server_finished_at": finished[1],
    }


def run():
    entry, policy_sha = validate_policy()
    script_raw = SCRIPT.read_bytes()
    require(digest(script_raw) == SCRIPT_SHA256 and len(script_raw) <= 64 * 1024,
            "reader failure readback script bytes differ")
    RECORD.mkdir(mode=0o700)
    stdout_path = RECORD / "stdout.bin"
    stderr_path = RECORD / "stderr.bin"
    argv = [str(item) for item in transport.ssh_argv(REMOTE_COMMAND)]
    method = {
        "schema": "skillformer_k_reader_failure_readback_method_v1",
        "shell": False,
        "ssh_argv": argv,
        "script_sha256": SCRIPT_SHA256,
        "retry": False,
        "cleanup": False,
        "server_write_performed": False,
    }
    (RECORD / "METHOD.json").write_bytes(canonical(method))
    local_started_at = datetime.now(timezone.utc).astimezone().isoformat()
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
    local_finished_at = datetime.now(timezone.utc).astimezone().isoformat()
    stdout_raw = stdout_path.read_bytes()
    stderr_raw = stderr_path.read_bytes()
    status = "FAILED_NO_RETRY"
    parsed = None
    if returncode == 0 and not stderr_raw:
        try:
            parsed = parse_payload(stdout_raw)
            (RECORD / "reader.stderr").write_bytes(parsed["reader_stderr"])
            status = "FAILURE_EVIDENCE_READ_PASS"
        except (Refused, ValueError, UnicodeError, binascii.Error):
            status = "FAILED_NO_RETRY"
    summary = {
        "schema": "skillformer_k_reader_failure_readback_summary_v1",
        "entry": ENTRY,
        "status": status,
        "returncode": returncode,
        "local_started_at": local_started_at,
        "local_finished_at": local_finished_at,
        "stdout_sha256": digest(stdout_raw),
        "stdout_bytes": len(stdout_raw),
        "stderr_sha256": digest(stderr_raw),
        "stderr_bytes": len(stderr_raw),
        "reader_stderr_sha256": (parsed["reader_stderr_sha256"] if parsed else None),
        "reader_stderr_bytes": (len(parsed["reader_stderr"]) if parsed else None),
        "report_size": (parsed["report_size"] if parsed else None),
        "preflight": (parsed["preflight"] if parsed else None),
        "server_started_at": (parsed["server_started_at"] if parsed else None),
        "server_finished_at": (parsed["server_finished_at"] if parsed else None),
        "source_entry": SOURCE_ENTRY,
        "source_summary_sha256": SOURCE_SUMMARY_SHA256,
        "source_stdout_sha256": SOURCE_STDOUT_SHA256,
        "remote_root": REMOTE_ROOT,
        "script_sha256": SCRIPT_SHA256,
        "runner_sha256": sha256_file(__file__),
        "request_document_sha256": sha256_file(REQUEST),
        "policy_sha256": policy_sha,
        "occupancy_window_id": entry["active_approval"]["occupancy_window_id"],
        "ssh_connections": 1,
        "server_write_performed": False,
        "numeric_array_content_read_performed": False,
        "report_content_read_performed": False,
        "directory_listing_performed": False,
        "retry_performed": False,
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
