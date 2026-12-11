"""Fixed local runner for first-D0 extraction controls and one hard-limited extraction (v5).

This runner never invokes a Windows shell.  It verifies the frozen v3 transport
implementation, streams every remote shell record as unmodified binary stdin to
OpenSSH, records binary stdout/stderr and the direct return code, and uses direct
shell=False SCP argv only for the two immutable control files.  Control upload
and extraction are independently gated, single-attempt actions.  A transport
exit of zero is evidence to inspect, not automatic scientific acceptance.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import re
import sys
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
POLICY_ENTRY = "first_D0_extraction_v1_local_preparation_20261031"
TRANSPORT_ENTRY = "first_D0_transport_fix_v2_20261030"
MAP_ENTRY = "first_D0_map_request_v4_local_preparation_20261031"
V3_RUNNER = TOOLS / "first_d0_server_request_runner_v3.py"
V3_RUNNER_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
V4_RUNNER = TOOLS / "first_d0_server_request_runner_v4.py"
V4_RUNNER_SHA256 = "bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54"
REQUEST = REQUEST_ROOT / "FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json"
REQUEST_SHA256 = "51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79"
CONTROL_POLICY = REQUEST_ROOT / "FIRST_D0_EXTRACTION_CONTROL_POLICY_V1_20261031.json"
CONTROL_POLICY_SHA256 = "f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223"
CONTROL_PREPARE_SCRIPT = REQUEST_ROOT / "first_d0_extraction_controls_prepare_v1.sh"
CONTROL_PREPARE_SCRIPT_SHA256 = "d2384360d230a1edcfd2e0a877afae268edfd395dbe75accf68d54bc2369a05a"
CONTROL_FINALIZE_SCRIPT = REQUEST_ROOT / "first_d0_extraction_controls_finalize_v1.sh"
CONTROL_FINALIZE_SCRIPT_SHA256 = "961a2d38cf1ad23d4a568bac2d79e65f5385503e706fcad364603f7bf8d91d0e"
EXTRACT_SCRIPT = REQUEST_ROOT / "first_d0_extract_execute_v1.sh"
EXTRACT_SCRIPT_SHA256 = "1f69128abdc2f22c50d24409791a51cd0f76e6dda1bae34ca4a4ce20369ff1a1"
EXECUTION_REQUEST_DOCUMENT = REQUEST_ROOT / "FIRST_D0_EXTRACTION_EXECUTION_REQUEST_V1.md"
CONTROL_UPLOAD_RECORD = REQUEST_ROOT / "FIRST_D0_CONTROL_UPLOAD_V5_ATTEMPT1"
EXTRACT_RECORD = REQUEST_ROOT / "FIRST_D0_EXTRACTION_V5_ATTEMPT1"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
SHA = re.compile(r"[0-9a-f]{64}")
MAX_PAYLOAD_BYTES = 256 * 1024

CONTROL_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)
EXTRACT_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 1020 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def load_frozen_v3():
    require(V3_RUNNER.is_file() and not V3_RUNNER.is_symlink(), "frozen v3 runner is not a plain file")
    require(sha256_file(V3_RUNNER) == V3_RUNNER_SHA256, "frozen v3 runner SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_first_d0_runner_v3_for_v5", V3_RUNNER)
    require(spec is not None and spec.loader is not None, "cannot load frozen v3 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        return json.load(handle)


def _sha_field(entry, name):
    value = entry.get(name)
    require(isinstance(value, str) and SHA.fullmatch(value), "missing or invalid policy SHA: " + name)
    return value


def require_policy(action):
    policy = read_policy()
    entry = policy.get(POLICY_ENTRY, {})
    transport = policy.get(TRANSPORT_ENTRY, {})
    map_entry = policy.get(MAP_ENTRY, {})
    require(transport.get("stat_v3_status") == "PASS"
            and transport.get("stat_v3_actual_S_bytes") == 765145088
            and transport.get("stat_v3_actual_M_bytes") == 523767808,
            "stat v3 PASS and exact S/M are not recorded")
    require(map_entry.get("claude_review_status") == "PASS_REVIEW_082_NOT_AN_EXECUTION_AUTHORIZATION",
            "map request v3 review 082 PASS is not recorded")
    require(entry.get("map_recheck_status") == "PASS", "map recheck PASS is required before approval")
    _sha_field(entry, "map_recheck_report_sha256")
    _sha_field(entry, "map_recheck_acceptance_record_sha256")
    require(entry.get("claude_review_status") == "PASS", "exact extraction request lacks Claude PASS")
    require(entry.get("runner_action_execution_authorized") is True,
            "v5 runner action execution is not authorized")
    require(_sha_field(entry, "approved_runner_sha256") == sha256_file(Path(__file__)),
            "current runner is not the approved runner bytes")
    require(_sha_field(entry, "approved_request_json_sha256") == REQUEST_SHA256,
            "approved request JSON SHA differs")
    require(_sha_field(entry, "approved_control_policy_sha256") == CONTROL_POLICY_SHA256,
            "approved control policy SHA differs")
    require(_sha_field(entry, "approved_execution_request_document_sha256") ==
            entry.get("reviewed_execution_request_document_sha256")
            and entry.get("approved_execution_request_document_sha256") ==
            sha256_file(EXECUTION_REQUEST_DOCUMENT),
            "user-approved and reviewed execution request document differ")
    require(entry.get("server_connection_authorized") is True
            and entry.get("server_write_authorized") is True,
            "server connection/write are not authorized")
    require(entry.get("upload_authorized") is False
            and entry.get("stat_execution_authorized") is False
            and entry.get("map_execution_authorized") is False
            and entry.get("mini_read_authorized") is False
            and entry.get("installation_authorized") is False
            and entry.get("gpu_authorized") is False,
            "authorization is broader than this first-D0 action")
    if action == "extraction-control-upload":
        require(entry.get("extraction_control_upload_authorized") is True
                and entry.get("first_D0_extraction_execution_authorized") is False,
                "control upload is not independently authorized")
        require(entry.get("real_data_read_authorized") is False
                and entry.get("formal_extraction_authorized") is False,
                "real-data extraction must remain disabled during control upload")
    elif action == "first-d0-extract":
        require(entry.get("extraction_control_upload_authorized") is False
                and entry.get("first_D0_extraction_execution_authorized") is True,
                "first-D0 extraction is not independently authorized")
        require(entry.get("extraction_control_upload_status") == "PASS",
                "control upload PASS is not recorded")
        require(entry.get("real_data_read_authorized") is True
                and entry.get("formal_extraction_authorized") is True,
                "real-data/formal extraction is not authorized")
    else:
        raise Refused("unknown v5 action")
    return entry


def validate_inputs(v3):
    v3.validate_runtime()
    return {
        "frozen_v3_runner": v3.validate_plain_file(V3_RUNNER, V3_RUNNER_SHA256),
        "preserved_v4_runner": v3.validate_plain_file(V4_RUNNER, V4_RUNNER_SHA256),
        "request": v3.validate_plain_file(REQUEST, REQUEST_SHA256, MAX_PAYLOAD_BYTES),
        "control_policy": v3.validate_plain_file(CONTROL_POLICY, CONTROL_POLICY_SHA256, MAX_PAYLOAD_BYTES),
        "control_prepare_script": v3.validate_plain_file(
            CONTROL_PREPARE_SCRIPT, CONTROL_PREPARE_SCRIPT_SHA256, MAX_PAYLOAD_BYTES),
        "control_finalize_script": v3.validate_plain_file(
            CONTROL_FINALIZE_SCRIPT, CONTROL_FINALIZE_SCRIPT_SHA256, MAX_PAYLOAD_BYTES),
        "extract_script": v3.validate_plain_file(EXTRACT_SCRIPT, EXTRACT_SCRIPT_SHA256, MAX_PAYLOAD_BYTES),
        "execution_request_document": v3.validate_plain_file(EXECUTION_REQUEST_DOCUMENT, max_bytes=MAX_PAYLOAD_BYTES),
    }


def _step_ok(step):
    return (step["returncode"] == 0 and step["transport_error"] is None
            and step["stream_complete"] is True)


def extraction_control_upload(v3):
    require_policy("extraction-control-upload")
    inputs = validate_inputs(v3)
    record = v3.make_record(CONTROL_UPLOAD_RECORD)
    steps = []
    status = "FAILED_BEFORE_REMOTE_PREPARE"
    try:
        prepare = v3.run_step(record, "001_control_prepare", v3.ssh_argv(CONTROL_REMOTE_RUNNER), 240,
                              CONTROL_PREPARE_SCRIPT, CONTROL_PREPARE_SCRIPT_SHA256)
        steps.append(prepare)
        if not _step_ok(prepare):
            status = "CONTROL_PREPARE_FAILED_NO_RETRY"
            return 2
        for index, (local, remote_name) in enumerate(((REQUEST, "request.json"),
                                                       (CONTROL_POLICY, "policy.json")), start=2):
            target = (v3.HOST + ":" + WORK + "/requests/first_d0_extract_v1.partial/" + remote_name)
            step = v3.run_step(record, "%03d_scp_%s" % (index, remote_name),
                               [v3.SCP] + v3.SCP_OPTIONS + [local, target], 180)
            steps.append(step)
            if step["returncode"] != 0 or step["transport_error"] is not None:
                status = "CONTROL_SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
                return 2
        finalize = v3.run_step(record, "004_control_finalize", v3.ssh_argv(CONTROL_REMOTE_RUNNER), 240,
                               CONTROL_FINALIZE_SCRIPT, CONTROL_FINALIZE_SCRIPT_SHA256)
        steps.append(finalize)
        if not _step_ok(finalize):
            status = "CONTROL_FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "TRANSPORT_PASS_REQUIRES_SECTION_VALIDATION"
        return 0
    finally:
        v3.write_json_new(record / "SUMMARY.json", {
            "schema": "skillformer_first_d0_extraction_control_upload_v5_summary",
            "action": "extraction-control-upload",
            "status": status,
            "runtime": {"executable": sys.executable,
                        "implementation": platform.python_implementation(),
                        "version": platform.python_version()},
            "runner": v3.validate_plain_file(Path(__file__)),
            "inputs": inputs,
            "steps": [{"name": row["name"], "returncode": row["returncode"],
                       "transport_error": row["transport_error"],
                       "stream_complete": row["stream_complete"]} for row in steps],
            "shell": False,
            "retry_performed": False,
            "automatic_cleanup_performed": False,
            "private_key_path_recorded": False,
            "recorded_at_utc": v3.utc_now(),
        })


def first_d0_extract(v3):
    require_policy("first-d0-extract")
    inputs = validate_inputs(v3)
    record = v3.make_record(EXTRACT_RECORD)
    step = v3.run_step(record, "001_first_d0_extract", v3.ssh_argv(EXTRACT_REMOTE_RUNNER), 1080,
                       EXTRACT_SCRIPT, EXTRACT_SCRIPT_SHA256)
    if _step_ok(step):
        status = "REMOTE_COMMAND_EXIT_ZERO_PENDING_RECEIPT_ACCEPTANCE"
    elif step["transport_error"] is not None or step["returncode"] == 255:
        status = "SSH_OR_LOCAL_TRANSPORT_FAILED_REMOTE_STATE_INDETERMINATE_NO_RETRY"
    else:
        status = "REMOTE_COMMAND_FAILED_NO_RETRY"
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_first_d0_extraction_v5_summary",
        "action": "first-d0-extract",
        "status": status,
        "runtime": {"executable": sys.executable,
                    "implementation": platform.python_implementation(),
                    "version": platform.python_version()},
        "runner": v3.validate_plain_file(Path(__file__)),
        "inputs": inputs,
        "step": {"returncode": step["returncode"],
                 "transport_error": step["transport_error"],
                 "stream_complete": step["stream_complete"],
                 "streamed_bytes": step["streamed_bytes"],
                 "streamed_sha256": step["streamed_sha256"],
                 "receipt": str(record / "001_first_d0_extract.receipt.json")},
        "acceptance_note": "exit zero is not acceptance; inspect the v4 receipt and server files",
        "ssh_disconnect_rule": "no retry; wait through the 1080-second local envelope plus 120 seconds before a new preflight",
        "shell": False,
        "stdout_stderr_binary": True,
        "direct_returncode": True,
        "retry_performed": False,
        "automatic_cleanup_performed": False,
        "private_key_path_recorded": False,
        "recorded_at_utc": v3.utc_now(),
    })
    return 0 if _step_ok(step) else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    v3 = None
    try:
        require(len(argv) == 1 and argv[0] in {"extraction-control-upload", "first-d0-extract"},
                "usage: first_d0_server_request_runner_v5.py extraction-control-upload|first-d0-extract")
        v3 = load_frozen_v3()
        return {"extraction-control-upload": extraction_control_upload,
                "first-d0-extract": first_d0_extract}[argv[0]](v3)
    except Exception as exc:
        expected = isinstance(exc, (Refused, OSError, ValueError, KeyError, json.JSONDecodeError,
                                    ImportError, AttributeError))
        if v3 is not None:
            expected = expected or isinstance(exc, v3.Refused)
        if not expected:
            raise
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

