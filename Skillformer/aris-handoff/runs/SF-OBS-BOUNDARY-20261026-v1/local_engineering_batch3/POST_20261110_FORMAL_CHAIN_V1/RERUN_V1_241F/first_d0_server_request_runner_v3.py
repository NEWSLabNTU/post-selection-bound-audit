"""Fixed local runner for the first-D0 upload/stat approval requests (v3).

The runner never invokes a shell on Windows.  Script payloads are opened in
binary mode and streamed unchanged to a child process' stdin, matching the
transport pattern used by deploy_server_v2.py.  Server actions remain gated by
execution_policy.json and are never retried or cleaned up automatically.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


class Refused(Exception):
    pass


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
REQUEST_ROOT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "FIRST_D0_PREP_20261030" /
                "server_requests_20261030")
POLICY = HANDOFF / "config" / "execution_policy.json"
PYTHON = Path(r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe")
SSH = Path(r"C:\Windows\System32\OpenSSH\ssh.exe")
SCP = Path(r"C:\Windows\System32\OpenSSH\scp.exe")
WSL = Path(r"C:\Windows\System32\wsl.exe")
HOST = "thsxw@10.4.42.241"  # 241 site profile
WORK = "/home/thsxw/skillformer_obs_boundary_v1"  # 241 site profile

SSH_OPTIONS = [
    "-F", "none", "-T", "-x", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes",
    "-o", "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no", "-o", "ConnectTimeout=15",
    "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", "-o", "ForwardAgent=no",
    "-o", "ClearAllForwardings=yes",
]
SCP_OPTIONS = [
    "-F", "none", "-B", "-q", "-o", "IdentitiesOnly=yes", "-o", "StrictHostKeyChecking=yes",
    "-o", "UpdateHostKeys=no", "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15",
    "-o", "ServerAliveCountMax=2", "-o", "ForwardAgent=no", "-o", "ClearAllForwardings=yes",
]
UPLOAD_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 120 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)
STAT_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)

PAYLOADS = {
    "upload_prepare": (
        REQUEST_ROOT / "upload_preflight_prepare_v1.sh",
        "2aa62c0caa2fe69653b0c54e8d840d2acf5593b39b64d1beb133ddadcab959c0",
    ),
    "upload_finalize": (
        REQUEST_ROOT / "upload_finalize_readback_v1.sh",
        "32d4e59f982f3cd476fecded356c3ffe153bd5d7a2b9825e2370511990dcec0a",
    ),
    "stat": (
        REQUEST_ROOT / "stat_execute_v1.sh",
        "ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c",
    ),
}
UPLOAD_FILES = (
    (TOOLS / "stat_first_d0_shards_v1.py",
     "ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32",
     "stat_first_d0_shards_v1.py"),
    (TOOLS / "verify_server_parent_map_v2.py",
     "c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294",
     "verify_server_parent_map_v2.py"),
    (TOOLS / "proc_io_supervisor_v4.py",
     "cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f",
     "proc_io_supervisor_v4.py"),
)
PROBE = REQUEST_ROOT / "raw_transport_probe_v1.sh"
UPLOAD_RECORD = REQUEST_ROOT / "UPLOAD_V2_ATTEMPT1"
STAT_RECORD = REQUEST_ROOT / "STAT_V3_ATTEMPT1"
PROOF_RECORD = REQUEST_ROOT / "RAW_TRANSPORT_PROOF_V1_20261030"
MAX_PAYLOAD_BYTES = 256 * 1024


def require(condition, message):
    if not condition:
        raise Refused(message)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def validate_plain_file(path, expected_sha=None, max_bytes=None):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "missing, non-file or symlink: " + str(path))
    size = path.stat().st_size
    if max_bytes is not None:
        require(size <= max_bytes, "file exceeds byte limit: " + str(path))
    actual = sha256_file(path)
    if expected_sha is not None:
        require(actual == expected_sha, "SHA-256 mismatch: " + str(path))
    return {"path": str(path), "size_bytes": size, "sha256": actual}


def validate_runtime():
    require(Path(sys.executable).resolve() == PYTHON.resolve(), "unexpected Python interpreter")
    require(platform.python_implementation() == "CPython" and platform.python_version() == "3.9.13",
            "unexpected Python implementation/version")
    for path in (SSH, SCP, WSL):
        require(path.is_file(), "required executable missing: " + str(path))
    require(PROJECT.is_dir() and REQUEST_ROOT.is_dir(), "fixed project/request root missing")


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        return json.load(handle)


def require_policy(action):
    entry = read_policy().get("first_D0_transport_fix_v2_20261030", {})
    require(entry.get("server_connection_authorized") is False or action in {"upload", "stat"},
            "invalid policy server flag")
    if action == "proof":
        require(entry.get("local_raw_transport_proof_authorized") is True,
                "local raw transport proof is not authorized")
        require(entry.get("server_connection_authorized") is False
                and entry.get("server_write_authorized") is False,
                "server flags must remain false during local proof")
    elif action == "upload":
        require(entry.get("upload_authorized") is True, "upload is not authorized")
        require(entry.get("server_connection_authorized") is True
                and entry.get("server_write_authorized") is True,
                "upload server flags are not authorized")
        require(entry.get("stat_execution_authorized") is False
                and entry.get("map_execution_authorized") is False
                and entry.get("formal_extraction_authorized") is False,
                "upload authorization is broader than permitted")
    elif action == "stat":
        require(entry.get("stat_execution_authorized") is True, "stat is not authorized")
        require(entry.get("server_connection_authorized") is True
                and entry.get("server_write_authorized") is True,
                "stat server flags are not authorized")
        require(entry.get("upload_status") == "PASS", "upload PASS is not recorded")
        require(entry.get("map_execution_authorized") is False
                and entry.get("formal_extraction_authorized") is False,
                "stat authorization is broader than permitted")
    else:
        raise Refused("unknown policy action")
    return entry


def make_record(path):
    path = Path(path)
    require(path.parent.is_dir() and not path.parent.is_symlink(), "record parent is not a plain directory")
    require(not path.exists(), "record directory already exists: " + str(path))
    path.mkdir()
    return path


def write_json_new(path, value):
    with open(path, "x", encoding="utf-8") as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write("\n")


def run_step(record, name, argv, timeout_seconds, payload=None, payload_sha=None):
    record = Path(record)
    stdout_path = record / (name + ".stdout.bin")
    stderr_path = record / (name + ".stderr.bin")
    command_path = record / (name + ".command.json")
    receipt_path = record / (name + ".receipt.json")
    payload_info = None
    if payload is not None:
        payload_info = validate_plain_file(payload, payload_sha, MAX_PAYLOAD_BYTES)
    write_json_new(command_path, {"argv": [str(value) for value in argv],
                                  "payload": payload_info, "shell": False})
    started = time.monotonic()
    started_at = utc_now()
    process = None
    returncode = None
    transport_error = None
    streamed_hasher = hashlib.sha256()
    streamed_bytes = 0
    try:
        with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
            process = subprocess.Popen([str(value) for value in argv],
                                       stdin=subprocess.PIPE if payload is not None else subprocess.DEVNULL,
                                       stdout=stdout, stderr=stderr, shell=False)
            if payload is not None:
                try:
                    with open(payload, "rb") as source:
                        for chunk in iter(lambda: source.read(1 << 16), b""):
                            process.stdin.write(chunk)
                            streamed_hasher.update(chunk)
                            streamed_bytes += len(chunk)
                    process.stdin.close()
                except (BrokenPipeError, OSError) as exc:
                    transport_error = type(exc).__name__ + ": " + str(exc)
                    try:
                        process.stdin.close()
                    except (BrokenPipeError, OSError):
                        pass
            try:
                returncode = process.wait(timeout=timeout_seconds)
            except subprocess.TimeoutExpired:
                transport_error = transport_error or "TimeoutExpired"
                process.kill()
                returncode = process.wait(timeout=30)
    except OSError as exc:
        transport_error = type(exc).__name__ + ": " + str(exc)
    finally:
        if process is not None and process.poll() is None:
            process.kill()
            try:
                returncode = process.wait(timeout=30)
            except subprocess.TimeoutExpired:
                transport_error = (transport_error + "; " if transport_error else "") + "kill_wait_timeout"
    elapsed = round(time.monotonic() - started, 6)
    stream_complete = (payload_info is None
                       or (streamed_bytes == payload_info["size_bytes"]
                           and streamed_hasher.hexdigest() == payload_info["sha256"]))
    receipt = {
        "schema": "skillformer_raw_subprocess_step_v1",
        "name": name,
        "started_at_utc": started_at,
        "finished_at_utc": utc_now(),
        "elapsed_seconds": elapsed,
        "returncode": returncode,
        "transport_error": transport_error,
        "payload": payload_info,
        "streamed_bytes": streamed_bytes if payload_info is not None else None,
        "streamed_sha256": streamed_hasher.hexdigest() if payload_info is not None else None,
        "stream_complete": stream_complete,
        "stdout_path": str(stdout_path),
        "stderr_path": str(stderr_path),
        "shell": False,
        "retry_performed": False,
    }
    write_json_new(receipt_path, receipt)
    return receipt


def ssh_argv(remote_runner):
    return [SSH] + SSH_OPTIONS + [HOST, remote_runner]


def parse_receiver(stdout):
    result = {}
    for raw in stdout.decode("utf-8", errors="strict").splitlines():
        if "=" in raw:
            key, value = raw.split("=", 1)
            if key in {"RECEIVED_SHA256", "RECEIVED_BYTES", "INNER_RETURN_CODE", "TEE_RETURN_CODE"}:
                result[key] = value
    return result


RECEIVER = r'''set -u
tmp=$(mktemp) || exit 80
trap 'rm -f "$tmp"' EXIT
/usr/bin/tee "$tmp" | /bin/bash -s
statuses=("${PIPESTATUS[@]}")
tee_rc=${statuses[0]}
inner_rc=${statuses[1]}
received_sha=$(/usr/bin/sha256sum "$tmp" | /usr/bin/awk '{print $1}')
received_bytes=$(/usr/bin/wc -c < "$tmp" | /usr/bin/tr -d ' ')
printf 'RECEIVED_SHA256=%s\n' "$received_sha"
printf 'RECEIVED_BYTES=%s\n' "$received_bytes"
printf 'TEE_RETURN_CODE=%s\n' "$tee_rc"
printf 'INNER_RETURN_CODE=%s\n' "$inner_rc"
if test "$tee_rc" -ne 0; then exit 81; fi
exit "$inner_rc"'''


def local_proof():
    require_policy("proof")
    validate_runtime()
    probe = validate_plain_file(PROBE, max_bytes=MAX_PAYLOAD_BYTES)
    record = make_record(PROOF_RECORD)
    runs = []
    for expected_code, name in ((0, "exit0"), (7, "exit7")):
        argv = [WSL, "-e", "/usr/bin/env", "PROBE_EXIT_CODE=%d" % expected_code,
                "/bin/bash", "-c", RECEIVER]
        receipt = run_step(record, name, argv, 60, PROBE, probe["sha256"])
        received = parse_receiver(Path(receipt["stdout_path"]).read_bytes())
        require(receipt["returncode"] == expected_code, "child returncode was not propagated")
        require(receipt["transport_error"] is None, "transport error in local proof")
        require(receipt["stream_complete"] is True, "payload was not streamed completely")
        require(received.get("RECEIVED_SHA256") == probe["sha256"], "received SHA differs")
        require(int(received.get("RECEIVED_BYTES", "-1")) == probe["size_bytes"], "received byte count differs")
        require(int(received.get("INNER_RETURN_CODE", "-1")) == expected_code, "inner code differs")
        require(received.get("TEE_RETURN_CODE") == "0", "tee failed")
        runs.append({"name": name, "expected_returncode": expected_code,
                     "observed_returncode": receipt["returncode"], "received": received,
                     "receipt": str(record / (name + ".receipt.json"))})
    report = {
        "schema": "skillformer_raw_script_transport_local_proof_v1",
        "status": "PASS",
        "transport": "Python subprocess.Popen with PIPE; binary file chunks written unchanged to stdin; shell=False",
        "runner": validate_plain_file(Path(__file__)),
        "probe": probe,
        "runtime": {"executable": sys.executable, "implementation": platform.python_implementation(),
                    "version": platform.python_version()},
        "receiver": "local WSL tee-to-temp byte measurement followed by /bin/bash -s",
        "runs": runs,
        "server_contact": False,
        "real_or_mini_data_read": False,
        "installation": False,
        "gpu": False,
        "recorded_at_utc": utc_now(),
    }
    write_json_new(record / "REPORT.json", report)
    print(json.dumps(report, sort_keys=True))
    return 0


def upload():
    require_policy("upload")
    validate_runtime()
    inputs = [validate_plain_file(path, sha) for path, sha, _ in UPLOAD_FILES]
    payloads = {name: validate_plain_file(path, sha, MAX_PAYLOAD_BYTES)
                for name, (path, sha) in PAYLOADS.items()}
    record = make_record(UPLOAD_RECORD)
    steps = []
    status = "FAILED_BEFORE_REMOTE_PREPARE"
    try:
        first = run_step(record, "001_upload_prepare", ssh_argv(UPLOAD_REMOTE_RUNNER), 180,
                         PAYLOADS["upload_prepare"][0], PAYLOADS["upload_prepare"][1])
        steps.append(first)
        if first["returncode"] != 0 or first["transport_error"] is not None:
            status = "UPLOAD_PREPARE_FAILED_NO_RETRY"
            return 2
        for index, (local, _, remote_name) in enumerate(UPLOAD_FILES, start=2):
            target = HOST + ":" + WORK + "/tools/first_d0_gate_v1/" + remote_name + ".partial"
            step = run_step(record, "%03d_scp_%s" % (index, remote_name),
                            [SCP] + SCP_OPTIONS + [local, target], 180)
            steps.append(step)
            if step["returncode"] != 0 or step["transport_error"] is not None:
                status = "SCP_FAILED_PARTIALS_PRESERVED_NO_RETRY"
                return 2
        final = run_step(record, "005_upload_finalize", ssh_argv(UPLOAD_REMOTE_RUNNER), 180,
                         PAYLOADS["upload_finalize"][0], PAYLOADS["upload_finalize"][1])
        steps.append(final)
        if final["returncode"] != 0 or final["transport_error"] is not None:
            output = Path(final["stdout_path"]).read_bytes()
            preflight_only = b"PREFLIGHT " in output and b"schema=skillformer_first_d0_tool_upload_readback_v1" not in output
            status = ("FINALIZE_FAILED_AFTER_PREFLIGHT_OUTPUT_PARTIALS_PRESERVED_USER_DECISION_REQUIRED"
                      if preflight_only else "FINALIZE_FAILED_PARTIALS_PRESERVED_USER_DECISION_REQUIRED")
            return 2
        status = "PASS"
        return 0
    finally:
        write_json_new(record / "SUMMARY.json", {
            "schema": "skillformer_first_d0_upload_v2_summary",
            "status": status,
            "runtime": {"executable": sys.executable, "version": platform.python_version()},
            "inputs": inputs,
            "payloads": payloads,
            "steps": [{"name": row["name"], "returncode": row["returncode"],
                       "transport_error": row["transport_error"]} for row in steps],
            "retry_performed": False,
            "automatic_cleanup_performed": False,
            "private_key_path_recorded": False,
            "recorded_at_utc": utc_now(),
        })


def stat_action():
    require_policy("stat")
    validate_runtime()
    payloads = {name: validate_plain_file(path, sha, MAX_PAYLOAD_BYTES)
                for name, (path, sha) in PAYLOADS.items()}
    record = make_record(STAT_RECORD)
    step = run_step(record, "001_stat", ssh_argv(STAT_REMOTE_RUNNER), 240,
                    PAYLOADS["stat"][0], PAYLOADS["stat"][1])
    status = "PASS" if step["returncode"] == 0 and step["transport_error"] is None else "FAILED_NO_RETRY"
    write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_first_d0_stat_v3_summary",
        "status": status,
        "runtime": {"executable": sys.executable, "version": platform.python_version()},
        "payload": payloads["stat"],
        "returncode": step["returncode"],
        "transport_error": step["transport_error"],
        "retry_performed": False,
        "automatic_cleanup_performed": False,
        "private_key_path_recorded": False,
        "recorded_at_utc": utc_now(),
    })
    return 0 if status == "PASS" else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1 and argv[0] in {"local-proof", "upload", "stat"},
                "usage: first_d0_server_request_runner_v3.py local-proof|upload|stat")
        return {"local-proof": local_proof, "upload": upload, "stat": stat_action}[argv[0]]()
    except (Refused, OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
