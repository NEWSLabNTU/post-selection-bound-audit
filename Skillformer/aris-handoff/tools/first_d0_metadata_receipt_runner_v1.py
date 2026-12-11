"""One-shot, metadata-only receipt wrapper for the historical first D0.

The runner binds one reviewed request, three fixed local inputs and one policy
entry.  It sends a deterministic bash program as raw stdin to ``ssh.exe``
with ``shell=False``.  The program checks four resource gates before its first
server write, installs the three exact files, runs ``formal_parent_receipt_v2``
once, and returns the receipt in a delimited base64 block.  Numeric arrays are
never opened by this wrapper or by the pinned receipt tool.
"""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
POLICY = HANDOFF / "config" / "execution_policy.json"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1")
SOURCE_PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                  "local_engineering_batch3" /
                  "POST_REVIEW_161_RCHARV4TOOLS02_AND_SUPPORT_REQUESTS_20261101")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V2.md"
GATE = TOOLS / "update_first_d0_metadata_receipt_gate_v1.py"
ENTRY = "first_d0_metadata_receipt_v1_20261102"
ENTRY_SCHEMA = "skillformer_first_d0_metadata_receipt_action_v1"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_ATTEMPT1"

TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
RECEIPT_TOOL = TOOLS / "formal_parent_receipt_v2.py"
RECEIPT_TOOL_SHA256 = "7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357"
RECEIPT_SPEC = SOURCE_PACKAGE / "first_d0_metadata_receipt_spec_v2.json"
RECEIPT_SPEC_SHA256 = "ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de"
ACCEPTANCE_DECISION = SOURCE_PACKAGE / "first_d0_metadata_receipt_acceptance_decision_v1.json"
ACCEPTANCE_DECISION_SHA256 = "37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7"

REMOTE_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_WORK = REMOTE_ROOT + "/runs/first_d0_ledger_import_v2_attempt1"
REMOTE_PYTHON = REMOTE_ROOT + "/env/sf_server_cu128/bin/python"
REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 660 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + REMOTE_ROOT + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + REMOTE_ROOT + "/tmp/t /bin/bash --noprofile --norc -s"
)
LOCAL_TIMEOUT_SECONDS = 720
KILL_WAIT_SECONDS = 10
MAX_REMOTE_SCRIPT_BYTES = 256 * 1024
MAX_RECEIPT_BYTES = 16 * 1024 * 1024
ALLOWED_TRUE = frozenset({
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "metadata_identity_read_authorized",
    "metadata_receipt_authorized",
})
RECEIPT_BEGIN = b"__SKILLFORMER_RECEIPT_BASE64_BEGIN__\n"
RECEIPT_END = b"__SKILLFORMER_RECEIPT_BASE64_END__\n"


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


def write_new(path, raw):
    with open(path, "xb") as handle:
        handle.write(raw)


def load_pinned(path, wanted_sha, module_name):
    require(sha256_file(path) == wanted_sha, module_name + " SHA-256 differs")
    spec = importlib.util.spec_from_file_location(module_name, path)
    require(spec is not None and spec.loader is not None,
            "cannot create import spec for " + module_name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_plain(path, wanted_sha, label):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), label + " is absent/non-plain")
    raw = path.read_bytes()
    require(digest(raw) == wanted_sha, label + " SHA-256 differs")
    return raw


def validate_policy():
    raw = POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "first-D0 metadata-receipt policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == set(ALLOWED_TRUE)
            and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "metadata-receipt"
            and entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "first-D0 metadata-receipt gate is not exactly open")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_receipt_tool_sha256") == RECEIPT_TOOL_SHA256
            and entry.get("approved_receipt_spec_sha256") == RECEIPT_SPEC_SHA256
            and entry.get("approved_acceptance_decision_sha256")
                == ACCEPTANCE_DECISION_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST),
            "first-D0 metadata-receipt approved bytes differ")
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
            and approval.get("vpn_connected_user_confirmed") is True
            and approval.get("local_awake_user_confirmed") is True
            and approval.get("review_status") == "PASS",
            "first-D0 metadata-receipt approval/hold facts differ")
    require(not os.path.lexists(RECORD), "first-D0 metadata-receipt record already exists")
    return entry, digest(raw)


def payload_block(tag, raw):
    encoded = base64.b64encode(raw).decode("ascii")
    lines = [encoded[index:index + 76] for index in range(0, len(encoded), 76)]
    return ("/usr/bin/base64 -d > \"$WORK/%s.partial\" <<'%s'\n%s\n%s\n" %
            (tag[0], tag[1], "\n".join(lines), tag[1]))


def build_remote_script():
    tool = validate_plain(RECEIPT_TOOL, RECEIPT_TOOL_SHA256, "receipt tool")
    spec = validate_plain(RECEIPT_SPEC, RECEIPT_SPEC_SHA256, "receipt spec")
    decision = validate_plain(ACCEPTANCE_DECISION, ACCEPTANCE_DECISION_SHA256,
                              "acceptance decision")
    head = r'''#!/bin/bash
set -euo pipefail
umask 077
WORK=''' + "'" + REMOTE_WORK + "'" + r'''
PY=''' + "'" + REMOTE_PYTHON + "'" + r'''
fail() { printf 'REFUSED: %s\n' "$1" >&2; exit 2; }
num='^[0-9]+([.][0-9]+)?$'
integer='^[0-9]+$'
load1="$(/usr/bin/awk '{print $1}' /proc/loadavg)" || fail load1_read
mem="$(/usr/bin/awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)" || fail mem_read
some="$(/usr/bin/awk '$1=="some" {for(i=1;i<=NF;i++) if($i ~ /^avg60=/){split($i,a,"="); print a[2]}}' /proc/pressure/io)" || fail psi_some_read
full="$(/usr/bin/awk '$1=="full" {for(i=1;i<=NF;i++) if($i ~ /^avg60=/){split($i,a,"="); print a[2]}}' /proc/pressure/io)" || fail psi_full_read
[[ -n "$load1" && "$load1" =~ $num ]] || fail load1_format
[[ -n "$mem" && "$mem" =~ $integer ]] || fail mem_format
[[ -n "$some" && "$some" =~ $num ]] || fail psi_some_format
[[ -n "$full" && "$full" =~ $num ]] || fail psi_full_format
/usr/bin/awk -v x="$load1" 'BEGIN{exit !(x<=24.0)}' || fail load1_limit
(( mem >= 8388608 )) || fail mem_limit
/usr/bin/awk -v x="$some" 'BEGIN{exit !(x<=10.0)}' || fail psi_some_limit
/usr/bin/awk -v x="$full" 'BEGIN{exit !(x<=5.0)}' || fail psi_full_limit
[[ ! -e "$WORK" && ! -L "$WORK" ]] || fail target_exists
/usr/bin/mkdir -m 700 -- "$WORK"
printf 'PREFLIGHT load1=%s mem_kib=%s io_some_avg60=%s io_full_avg60=%s\n' "$load1" "$mem" "$some" "$full"
'''
    blocks = [
        payload_block(("formal_parent_receipt_v2.py", "__PAYLOAD_TOOL_V1__"), tool),
        payload_block(("receipt_spec.json", "__PAYLOAD_SPEC_V1__"), spec),
        payload_block(("acceptance_decision.json", "__PAYLOAD_DECISION_V1__"), decision),
    ]
    tail = r'''
install_one() {
  name="$1"; wanted="$2"
  p="$WORK/$name.partial"; f="$WORK/$name"
  [[ -f "$p" && ! -L "$p" && ! -e "$f" ]] || fail "payload_identity_$name"
  [[ "$(/usr/bin/sha256sum -- "$p" | /usr/bin/awk '{print $1}')" == "$wanted" ]] || fail "payload_sha_$name"
  /usr/bin/chmod 400 -- "$p"
  /usr/bin/mv -- "$p" "$f"
  [[ "$(/usr/bin/stat -c %a -- "$f")" == 400 && "$(/usr/bin/stat -c %h -- "$f")" == 1 ]] || fail "payload_metadata_$name"
  printf 'CONTROL %s %s 400 1\n' "$name" "$wanted"
}
install_one formal_parent_receipt_v2.py ''' + RECEIPT_TOOL_SHA256 + r'''
install_one receipt_spec.json ''' + RECEIPT_SPEC_SHA256 + r'''
install_one acceptance_decision.json ''' + ACCEPTANCE_DECISION_SHA256 + r'''
set +e
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 600 /usr/bin/env -i \
  PATH=/usr/bin:/bin HOME=''' + REMOTE_ROOT + r'''/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  TMPDIR=''' + REMOTE_ROOT + r'''/tmp/t /usr/bin/choom -n 1000 -- \
  "$PY" -E -s -B "$WORK/formal_parent_receipt_v2.py" \
  "$WORK/receipt_spec.json" ''' + RECEIPT_SPEC_SHA256 + r''' \
  "$WORK/parent_receipt.json" >"$WORK/tool.stdout.bin" 2>"$WORK/tool.stderr.bin"
rc=$?
set -e
printf '%s\n' "$rc" >"$WORK/tool.exit_code.txt"
[[ "$rc" == 0 ]] || fail tool_exit
[[ ! -s "$WORK/tool.stderr.bin" ]] || fail tool_stderr_nonempty
[[ -f "$WORK/parent_receipt.json" && ! -L "$WORK/parent_receipt.json" ]] || fail receipt_identity
[[ "$(/usr/bin/stat -c %h -- "$WORK/parent_receipt.json")" == 1 ]] || fail receipt_hardlink
size="$(/usr/bin/stat -c %s -- "$WORK/parent_receipt.json")"
(( size > 0 && size <= 16777216 )) || fail receipt_size
"$PY" -E -s -B -c 'import json,sys; v=json.load(open(sys.argv[1],encoding="utf-8")); assert v.get("schema")=="skillformer_parent_engineering_receipt_v2" and v.get("status")=="ENGINEERING_ACCEPTED" and v.get("role")=="D0" and v.get("parent_log")=="2021.05.14.00.01.18_veh-30" and v.get("numeric_arrays_read_by_receipt") is False and v.get("scientific_conclusion") is False' "$WORK/parent_receipt.json" || fail receipt_schema
/usr/bin/chmod 400 -- "$WORK/parent_receipt.json" "$WORK/tool.stdout.bin" "$WORK/tool.stderr.bin" "$WORK/tool.exit_code.txt"
receipt_sha="$(/usr/bin/sha256sum -- "$WORK/parent_receipt.json" | /usr/bin/awk '{print $1}')"
printf 'TOOL_RETURN_CODE=0\nRECEIPT_SHA256=%s\nRECEIPT_BYTES=%s\n' "$receipt_sha" "$size"
printf '__SKILLFORMER_RECEIPT_BASE64_BEGIN__\n'
/usr/bin/base64 -w 76 -- "$WORK/parent_receipt.json"
printf '__SKILLFORMER_RECEIPT_BASE64_END__\nSTREAM_COMPLETE\n'
'''
    raw = (head + "".join(blocks) + tail).encode("utf-8")
    require(len(raw) <= MAX_REMOTE_SCRIPT_BYTES,
            "generated receipt script exceeds fixed transport limit")
    return raw


def extract_receipt(stdout):
    require(stdout.count(RECEIPT_BEGIN) == 1 and stdout.count(RECEIPT_END) == 1,
            "receipt framing markers differ")
    before, rest = stdout.split(RECEIPT_BEGIN, 1)
    encoded, after = rest.split(RECEIPT_END, 1)
    require(b"STREAM_COMPLETE\n" in after and b"RECEIPT_SHA256=" in before,
            "receipt stream is incomplete")
    require(len(re.findall(rb"^PREFLIGHT load1=", before, re.MULTILINE)) == 1,
            "preflight line is missing or duplicated")
    for name, wanted in (
            (b"formal_parent_receipt_v2.py", RECEIPT_TOOL_SHA256.encode("ascii")),
            (b"receipt_spec.json", RECEIPT_SPEC_SHA256.encode("ascii")),
            (b"acceptance_decision.json", ACCEPTANCE_DECISION_SHA256.encode("ascii"))):
        line = b"CONTROL " + name + b" " + wanted + b" 400 1"
        require(before.splitlines().count(line) == 1,
                "control-file verification line is missing or duplicated")
    require(before.splitlines().count(b"TOOL_RETURN_CODE=0") == 1,
            "tool success line is missing or duplicated")
    try:
        raw = base64.b64decode(b"".join(encoded.split()), validate=True)
    except (ValueError, TypeError) as exc:
        raise Refused("receipt base64 is invalid") from exc
    require(0 < len(raw) <= MAX_RECEIPT_BYTES, "receipt byte count differs")
    match = re.findall(rb"^RECEIPT_SHA256=([0-9a-f]{64})$", before, re.MULTILINE)
    require(len(match) == 1 and digest(raw).encode("ascii") == match[0],
            "returned receipt SHA-256 differs")
    value = json.loads(raw.decode("utf-8"))
    require(value.get("schema") == "skillformer_parent_engineering_receipt_v2"
            and value.get("status") == "ENGINEERING_ACCEPTED"
            and value.get("role") == "D0"
            and value.get("parent_log") == "2021.05.14.00.01.18_veh-30"
            and value.get("numeric_arrays_read_by_receipt") is False
            and value.get("scientific_conclusion") is False,
            "returned receipt engineering boundary differs")
    return raw, value


def run():
    entry, policy_sha = validate_policy()
    transport = load_pinned(TRANSPORT, TRANSPORT_SHA256,
                            "skillformer_first_d0_metadata_transport")
    transport.validate_runtime()
    script = build_remote_script()
    RECORD.mkdir(mode=0o700)
    command_path = RECORD / "001_metadata_receipt.command.json"
    script_path = RECORD / "001_metadata_receipt.script.bin"
    stdout_path = RECORD / "001_metadata_receipt.stdout.bin"
    stderr_path = RECORD / "001_metadata_receipt.stderr.bin"
    outcome_path = RECORD / "001_metadata_receipt.outcome.json"
    summary_path = RECORD / "SUMMARY.json"
    argv = [str(item) for item in transport.ssh_argv(REMOTE_RUNNER)]
    write_new(command_path, canonical({"argv": argv, "shell": False,
                                       "limit_seconds": LOCAL_TIMEOUT_SECONDS,
                                       "remote_runner": REMOTE_RUNNER}))
    write_new(script_path, script)
    step = {"name": "001_metadata_receipt", "returncode": None,
            "transport_error": None, "timed_out": False, "shell": False,
            "retry_performed": False, "stdin_sha256": digest(script),
            "stdin_bytes": len(script)}
    status = "METADATA_RECEIPT_FAILED_NO_RETRY"
    receipt = None
    receipt_raw = None
    started = time.monotonic()
    try:
        process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, shell=False)
        try:
            stdout, stderr = process.communicate(input=script,
                                                 timeout=LOCAL_TIMEOUT_SECONDS)
            step["returncode"] = process.returncode
        except subprocess.TimeoutExpired:
            step["timed_out"] = True
            process.kill()
            stdout, stderr = process.communicate(timeout=KILL_WAIT_SECONDS)
            step["returncode"] = 124
        write_new(stdout_path, stdout)
        write_new(stderr_path, stderr)
        require(step["returncode"] == 0, "metadata-receipt SSH returned nonzero")
        require(stderr == b"", "metadata-receipt SSH stderr is nonempty")
        receipt_raw, receipt = extract_receipt(stdout)
        write_new(RECORD / "parent_receipt.json", receipt_raw)
        status = "METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE"
    except (Refused, OSError, ValueError, KeyError, TypeError,
            subprocess.SubprocessError, json.JSONDecodeError) as exc:
        step["transport_error"] = "%s: %s" % (type(exc).__name__, exc)
    finally:
        step["elapsed_seconds"] = time.monotonic() - started
        step["stdout_bytes"] = stdout_path.stat().st_size if stdout_path.exists() else 0
        step["stderr_bytes"] = stderr_path.stat().st_size if stderr_path.exists() else 0
        write_new(outcome_path, canonical(step))
        summary = {
            "schema": "skillformer_first_d0_metadata_receipt_runner_summary_v1",
            "status": status, "action": "metadata-receipt",
            "runner_sha256": sha256_file(__file__),
            "request_document_sha256": sha256_file(REQUEST),
            "receipt_tool_sha256": RECEIPT_TOOL_SHA256,
            "receipt_spec_sha256": RECEIPT_SPEC_SHA256,
            "acceptance_decision_sha256": ACCEPTANCE_DECISION_SHA256,
            "policy_sha256": policy_sha,
            "occupancy_window_id": entry["active_approval"]["occupancy_window_id"],
            "step": step,
            "receipt_sha256": digest(receipt_raw) if receipt_raw is not None else None,
            "receipt_status": receipt.get("status") if receipt is not None else None,
            "numeric_arrays_read_by_receipt": (
                receipt.get("numeric_arrays_read_by_receipt") if receipt is not None else None),
            "scientific_conclusion": (
                receipt.get("scientific_conclusion") if receipt is not None else None),
            "runtime": {"implementation": platform.python_implementation(),
                        "version": platform.python_version()},
            "ssh_connections": 1 if step["returncode"] is not None else 0,
            "retry_performed": False, "cleanup_performed": False,
            "private_key_path_recorded": False,
        }
        write_new(summary_path, canonical(summary))
    return summary


def main():
    try:
        require(sys.argv[1:] == ["metadata-receipt"],
                "usage: first_d0_metadata_receipt_runner_v1.py metadata-receipt")
        summary = run()
    except (Refused, OSError, ValueError, KeyError, TypeError, ImportError,
            AttributeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": summary["status"]}, sort_keys=True))
    return 0 if summary["status"] == "METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
