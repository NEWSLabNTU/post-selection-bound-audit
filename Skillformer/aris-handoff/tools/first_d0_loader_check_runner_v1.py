"""Fixed local runner for first-D0 loader-v6 upload and read-only numeric check.

Both actions are independently authorized.  The runner never invokes a Windows
shell: remote command records are streamed as exact bytes to OpenSSH stdin and
SCP receives a direct shell=False argv.  It writes evidence only to a new local
record directory.  The numeric action does not write on the server.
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
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_REVIEW_087_LOCAL_PREPARATION_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
POLICY_ENTRY = "first_D0_loader_roundtrip_preparation_20261031"
ACCEPTANCE_ENTRY = "first_D0_readonly_acceptance_preparation_20261031"
V3_RUNNER = TOOLS / "first_d0_server_request_runner_v3.py"
V3_RUNNER_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
LOADER = TOOLS / "formal_data_load_v6.py"
LOADER_SHA256 = "fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2"
REQUEST = PREP / "FIRST_D0_LOADER_CHECK_REQUEST_V1_20261031.json"
REQUEST_SHA256 = "d1ea06487e1fe718d2e08b1976e2e324745f8653dfe60c10dbbaebfad245f7ef"
CONTROL_POLICY = PREP / "FIRST_D0_LOADER_CHECK_CONTROL_POLICY_V1_20261031.json"
CONTROL_POLICY_SHA256 = "76d220eb4605de21354701a95dc2b1faa00bf14c56d4f3a7ffc0982aa5e8fd53"
UPLOAD_PREPARE = PREP / "first_d0_loader_v6_upload_prepare_v1.sh"
UPLOAD_PREPARE_SHA256 = "92446013b0796893f00958ac7b77a991099d6b64095962fef0c144146c36fd66"
UPLOAD_FINALIZE = PREP / "first_d0_loader_v6_upload_finalize_v1.sh"
UPLOAD_FINALIZE_SHA256 = "1d573449881deb6b7b8caf5378d6c9bd631d92ba1676a632341a7497ec83277c"
NUMERIC_CHECK = PREP / "first_d0_loader_numeric_check_v1.sh"
NUMERIC_CHECK_SHA256 = "81300972cee2dcd617f50a17e70ce25ea6d98e485087c84056bc47ab81212f1e"
EXECUTION_REQUEST_DOCUMENT = PREP / "FIRST_D0_LOADER_ROUNDTRIP_NUMERIC_CHECK_REQUEST_V1.md"
UPLOAD_RECORD = PREP / "FIRST_D0_LOADER_UPLOAD_V1_ATTEMPT1"
CHECK_RECORD = PREP / "FIRST_D0_LOADER_CHECK_V1_ATTEMPT1"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_LOADER_PARTIAL = WORK + "/code/aris-handoff/tools/formal_data_load_v6.py.partial"
SHA = re.compile(r"[0-9a-f]{64}")
MAX_PAYLOAD_BYTES = 512 * 1024
UPLOAD_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)
CHECK_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 660 /usr/bin/env -i "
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
    spec = importlib.util.spec_from_file_location("skillformer_first_d0_runner_v3_for_loader_check", V3_RUNNER)
    require(spec is not None and spec.loader is not None, "cannot load frozen v3 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        return json.load(handle)


def sha_field(entry, name):
    value = entry.get(name)
    require(isinstance(value, str) and SHA.fullmatch(value), "missing or invalid policy SHA: " + name)
    return value


def require_policy(action):
    policy = read_policy()
    entry = policy.get(POLICY_ENTRY, {})
    acceptance = policy.get(ACCEPTANCE_ENTRY, {})
    require(entry.get("claude_review_status") == "PASS", "exact request lacks Claude PASS")
    require(entry.get("review_087_loader_verdict") == "PASS"
            and entry.get("review_087_response_sha256") ==
            "2abe4d501d1da74cd1bfc507d08a6afd7d478b082f16cb127e3ecac36465f1b7",
            "loader-v6 review 087 PASS is not recorded")
    require(entry.get("runner_action_execution_authorized") is True, "runner action is not authorized")
    require(sha_field(entry, "approved_runner_sha256") == sha256_file(Path(__file__)),
            "current runner is not the approved runner bytes")
    require(sha_field(entry, "approved_loader_sha256") == LOADER_SHA256,
            "approved loader SHA-256 differs")
    require(sha_field(entry, "approved_request_json_sha256") == REQUEST_SHA256,
            "approved request JSON SHA-256 differs")
    require(sha_field(entry, "approved_control_policy_sha256") == CONTROL_POLICY_SHA256,
            "approved control policy SHA-256 differs")
    require(sha_field(entry, "approved_upload_prepare_sha256") == UPLOAD_PREPARE_SHA256,
            "approved upload-prepare SHA-256 differs")
    require(sha_field(entry, "approved_upload_finalize_sha256") == UPLOAD_FINALIZE_SHA256,
            "approved upload-finalize SHA-256 differs")
    require(sha_field(entry, "approved_numeric_check_sha256") == NUMERIC_CHECK_SHA256,
            "approved numeric-check SHA-256 differs")
    require(sha_field(entry, "approved_request_document_sha256") ==
            entry.get("reviewed_request_document_sha256") == sha256_file(EXECUTION_REQUEST_DOCUMENT),
            "approved/reviewed request document bytes differ")
    require(entry.get("server_connection_authorized") is True,
            "server connection is not authorized")
    require(entry.get("formal_extraction_authorized") is False
            and entry.get("db_read_authorized") is False
            and entry.get("map_read_authorized") is False
            and entry.get("mini_read_authorized") is False
            and entry.get("installation_authorized") is False
            and entry.get("gpu_authorized") is False
            and entry.get("model_execution_authorized") is False
            and entry.get("scientific_analysis_authorized") is False,
            "authorization is broader than the loader engineering check")
    if action == "loader-v6-upload":
        require(entry.get("loader_v6_upload_authorized") is True
                and entry.get("loader_numeric_check_authorized") is False,
                "loader upload is not independently authorized")
        require(entry.get("server_write_authorized") is True
                and entry.get("real_data_read_authorized") is False
                and entry.get("numeric_array_read_authorized") is False
                and entry.get("loader_execution_authorized") is False,
                "upload permissions are broader or incomplete")
    elif action == "loader-numeric-check":
        require(entry.get("loader_v6_upload_authorized") is False
                and entry.get("loader_numeric_check_authorized") is True,
                "loader numeric check is not independently authorized")
        require(entry.get("loader_v6_upload_status") == "PASS",
                "loader-v6 upload PASS is not recorded")
        require(acceptance.get("status") ==
                "FIRST_D0_ENGINEERING_EXTRACTION_COMPLETE_REVIEW_086_ALL_EXECUTION_LOCKED"
                and acceptance.get("first_D0_engineering_completion_recorded") is True
                and acceptance.get("first_D0_formal_completion_recorded") is False
                and acceptance.get("review_086", {}).get("response_sha256") ==
                "267045c8c4c6c364f08774c6967fd8339debadb366a4d79430d55cd0d4031b44",
                "review-086 engineering acceptance is not recorded exactly")
        require(entry.get("server_write_authorized") is False
                and entry.get("real_data_read_authorized") is True
                and entry.get("numeric_array_read_authorized") is True
                and entry.get("loader_execution_authorized") is True,
                "numeric read permissions are broader or incomplete")
    else:
        raise Refused("unknown loader-check action")
    return entry


def validate_inputs(v3):
    v3.validate_runtime()
    return {
        "frozen_v3_runner": v3.validate_plain_file(V3_RUNNER, V3_RUNNER_SHA256),
        "loader_v6": v3.validate_plain_file(LOADER, LOADER_SHA256, MAX_PAYLOAD_BYTES),
        "request": v3.validate_plain_file(REQUEST, REQUEST_SHA256, MAX_PAYLOAD_BYTES),
        "control_policy": v3.validate_plain_file(CONTROL_POLICY, CONTROL_POLICY_SHA256, MAX_PAYLOAD_BYTES),
        "upload_prepare": v3.validate_plain_file(UPLOAD_PREPARE, UPLOAD_PREPARE_SHA256, MAX_PAYLOAD_BYTES),
        "upload_finalize": v3.validate_plain_file(UPLOAD_FINALIZE, UPLOAD_FINALIZE_SHA256, MAX_PAYLOAD_BYTES),
        "numeric_check": v3.validate_plain_file(NUMERIC_CHECK, NUMERIC_CHECK_SHA256, MAX_PAYLOAD_BYTES),
        "request_document": v3.validate_plain_file(EXECUTION_REQUEST_DOCUMENT, max_bytes=MAX_PAYLOAD_BYTES),
    }


def step_ok(step):
    return (step["returncode"] == 0 and step["transport_error"] is None
            and step["stream_complete"] is True)


def loader_upload(v3):
    require_policy("loader-v6-upload")
    inputs = validate_inputs(v3)
    record = v3.make_record(UPLOAD_RECORD)
    steps = []
    status = "FAILED_BEFORE_REMOTE_PREPARE"
    try:
        prepare = v3.run_step(record, "001_loader_upload_prepare", v3.ssh_argv(UPLOAD_REMOTE_RUNNER), 240,
                              UPLOAD_PREPARE, UPLOAD_PREPARE_SHA256)
        steps.append(prepare)
        if not step_ok(prepare):
            status = "UPLOAD_PREPARE_FAILED_NO_RETRY"
            return 2
        scp = v3.run_step(record, "002_scp_loader_v6",
                          [v3.SCP] + v3.SCP_OPTIONS + [LOADER, v3.HOST + ":" + REMOTE_LOADER_PARTIAL], 180)
        steps.append(scp)
        if scp["returncode"] != 0 or scp["transport_error"] is not None:
            status = "LOADER_SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        finalize = v3.run_step(record, "003_loader_upload_finalize", v3.ssh_argv(UPLOAD_REMOTE_RUNNER), 240,
                               UPLOAD_FINALIZE, UPLOAD_FINALIZE_SHA256)
        steps.append(finalize)
        if not step_ok(finalize):
            status = "UPLOAD_FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "TRANSPORT_PASS_REQUIRES_REQUEST_SECTION_ACCEPTANCE"
        return 0
    finally:
        v3.write_json_new(record / "SUMMARY.json", {
            "schema": "skillformer_first_d0_loader_v6_upload_runner_summary_v1",
            "action": "loader-v6-upload",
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


def numeric_check(v3):
    require_policy("loader-numeric-check")
    inputs = validate_inputs(v3)
    record = v3.make_record(CHECK_RECORD)
    step = v3.run_step(record, "001_loader_numeric_check", v3.ssh_argv(CHECK_REMOTE_RUNNER), 720,
                       NUMERIC_CHECK, NUMERIC_CHECK_SHA256)
    report = None
    if step_ok(step):
        try:
            report = json.loads((record / "001_loader_numeric_check.stdout.bin").read_bytes())
            require(report.get("schema") == "skillformer_first_d0_loader_numeric_report_v1",
                    "remote report schema differs")
            require(report.get("records") == 239 and report.get("target_records") == 239,
                    "remote report record counts differ")
            require(report.get("time_validation_pass") is True
                    and report.get("loader_completion_gate_pass") is True
                    and report.get("loader_recheck_pass") is True,
                    "remote loader engineering gates did not pass")
            require(report.get("no_model_execution") is True
                    and report.get("no_error_metric") is True
                    and report.get("no_scientific_analysis") is True
                    and report.get("server_write") is False
                    and report.get("gpu_used") is False,
                    "remote report scope flags differ")
            status = "REMOTE_REPORT_SHAPE_PASS_PENDING_ENGINEERING_ACCEPTANCE"
        except (OSError, ValueError, KeyError, TypeError, Refused) as exc:
            status = "REMOTE_EXIT_ZERO_BUT_REPORT_INVALID_NO_RETRY"
            report = {"parse_error": "%s: %s" % (type(exc).__name__, exc)}
    elif step["transport_error"] is not None or step["returncode"] == 255:
        status = "SSH_OR_LOCAL_TRANSPORT_FAILED_REMOTE_STATE_INDETERMINATE_NO_RETRY"
    else:
        status = "REMOTE_COMMAND_FAILED_NO_RETRY"
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_first_d0_loader_numeric_check_runner_summary_v1",
        "action": "loader-numeric-check",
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
                 "streamed_sha256": step["streamed_sha256"]},
        "report": report,
        "shell": False,
        "server_write": False,
        "retry_performed": False,
        "automatic_cleanup_performed": False,
        "private_key_path_recorded": False,
        "recorded_at_utc": v3.utc_now(),
    })
    return 0 if status == "REMOTE_REPORT_SHAPE_PASS_PENDING_ENGINEERING_ACCEPTANCE" else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    v3 = None
    try:
        require(len(argv) == 1 and argv[0] in {"loader-v6-upload", "loader-numeric-check"},
                "usage: first_d0_loader_check_runner_v1.py loader-v6-upload|loader-numeric-check")
        v3 = load_frozen_v3()
        return {"loader-v6-upload": loader_upload,
                "loader-numeric-check": numeric_check}[argv[0]](v3)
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
