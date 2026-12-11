"""Fixed local runner for first-D0 map request upload and map recheck (v4).

The reviewed v3 runner remains frozen.  This v4 extension verifies and loads
that exact v3 source, reuses its fixed Windows OpenSSH argv, raw-stdin
transport, binary stdout/stderr receipts, direct return-code handling, and
fail-closed record creation.  The two new actions have independent policy
switches and independent record directories.  Neither action retries or
cleans up automatically.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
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
V3_RUNNER = TOOLS / "first_d0_server_request_runner_v3.py"
V3_RUNNER_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
MAP_REQUEST = REQUEST_ROOT / "FIRST_D0_MAP_RECHECK_REQUEST_V2_20261031.json"
MAP_REQUEST_SHA256 = "64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653"
MAP_TOOL = TOOLS / "verify_server_parent_map_v2.py"
MAP_TOOL_SHA256 = "c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294"
MAP_UPLOAD_SCRIPT = REQUEST_ROOT / "map_request_upload_v1.sh"
MAP_UPLOAD_SCRIPT_SHA256 = "1752c228bad90b2a67ceac730a60802590fe5ddc823a7ee1fed228658953c159"
MAP_EXECUTE_SCRIPT = REQUEST_ROOT / "map_recheck_execute_v1.sh"
MAP_EXECUTE_SCRIPT_SHA256 = "31e291bba35285daf563a70550ac48650a3b4fcf5a40e1f33c93953749b1f892"
MAP_UPLOAD_RECORD = REQUEST_ROOT / "MAP_REQUEST_UPLOAD_V4_ATTEMPT1"
MAP_EXECUTE_RECORD = REQUEST_ROOT / "MAP_RECHECK_V4_ATTEMPT1"
MAX_PAYLOAD_BYTES = 256 * 1024
POLICY_ENTRY = "first_D0_map_request_v4_local_preparation_20261031"
TRANSPORT_ENTRY = "first_D0_transport_fix_v2_20261030"

MAP_UPLOAD_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home "
    "LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t "
    "/bin/bash --noprofile --norc -s"
)
MAP_EXECUTE_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 1020 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home "
    "LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t "
    "/bin/bash --noprofile --norc -s"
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
    require(V3_RUNNER.is_file() and not V3_RUNNER.is_symlink(),
            "frozen v3 runner is missing, not a file, or a symlink")
    require(sha256_file(V3_RUNNER) == V3_RUNNER_SHA256,
            "frozen v3 runner SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_first_d0_runner_v3_frozen", V3_RUNNER)
    require(spec is not None and spec.loader is not None, "cannot load frozen v3 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        return json.load(handle)


def require_policy(action):
    policy = read_policy()
    entry = policy.get(POLICY_ENTRY, {})
    transport = policy.get(TRANSPORT_ENTRY, {})
    require(transport.get("stat_v3_status") == "PASS"
            and transport.get("stat_v3_actual_S_bytes") == 765145088
            and transport.get("stat_v3_actual_M_bytes") == 523767808,
            "stat v3 PASS and fixed S/M are not recorded")
    require(entry.get("runner_action_execution_authorized") is True,
            "v4 runner action execution is not authorized")
    require(entry.get("server_connection_authorized") is True
            and entry.get("server_write_authorized") is True,
            "server connection/write are not authorized")
    require(entry.get("upload_authorized") is False
            and entry.get("stat_execution_authorized") is False
            and entry.get("formal_extraction_authorized") is False
            and entry.get("mini_read_authorized") is False
            and entry.get("installation_authorized") is False
            and entry.get("gpu_authorized") is False,
            "authorization is broader than the map action")
    if action == "map-request-upload":
        require(entry.get("map_request_upload_authorized") is True
                and entry.get("map_recheck_execution_authorized") is False,
                "map request upload is not independently authorized")
        require(entry.get("map_execution_authorized") is False
                and entry.get("real_data_read_authorized") is False,
                "map/data read must remain disabled during request upload")
    elif action == "map-recheck":
        require(entry.get("map_request_upload_authorized") is False
                and entry.get("map_recheck_execution_authorized") is True,
                "map recheck is not independently authorized")
        require(entry.get("map_request_upload_status") == "PASS",
                "map request upload PASS is not recorded")
        require(entry.get("map_execution_authorized") is True
                and entry.get("real_data_read_authorized") is True,
                "map execution/data read are not authorized")
    else:
        raise Refused("unknown v4 action")
    return entry


def validate_inputs(v3):
    v3.validate_runtime()
    return {
        "frozen_v3_runner": v3.validate_plain_file(V3_RUNNER, V3_RUNNER_SHA256),
        "map_request": v3.validate_plain_file(MAP_REQUEST, MAP_REQUEST_SHA256, MAX_PAYLOAD_BYTES),
        "map_tool": v3.validate_plain_file(MAP_TOOL, MAP_TOOL_SHA256, MAX_PAYLOAD_BYTES),
        "map_upload_script": v3.validate_plain_file(
            MAP_UPLOAD_SCRIPT, MAP_UPLOAD_SCRIPT_SHA256, MAX_PAYLOAD_BYTES),
        "map_execute_script": v3.validate_plain_file(
            MAP_EXECUTE_SCRIPT, MAP_EXECUTE_SCRIPT_SHA256, MAX_PAYLOAD_BYTES),
    }


def run_action(action, script, script_sha, record, remote_runner, timeout_seconds, schema):
    require_policy(action)
    v3 = load_frozen_v3()
    inputs = validate_inputs(v3)
    record = v3.make_record(record)
    step = v3.run_step(record, "001_" + action.replace("-", "_"),
                       v3.ssh_argv(remote_runner), timeout_seconds,
                       script, script_sha)
    status = ("PASS" if step["returncode"] == 0 and step["transport_error"] is None
              and step["stream_complete"] is True else "FAILED_NO_RETRY")
    summary = {
        "schema": schema,
        "action": action,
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
                 "receipt": str(record / ("001_" + action.replace("-", "_") + ".receipt.json"))},
        "shell": False,
        "stdout_stderr_binary": True,
        "direct_returncode": True,
        "retry_performed": False,
        "automatic_cleanup_performed": False,
        "private_key_path_recorded": False,
        "recorded_at_utc": v3.utc_now(),
    }
    v3.write_json_new(record / "SUMMARY.json", summary)
    return 0 if status == "PASS" else 2


def map_request_upload():
    return run_action(
        "map-request-upload", MAP_UPLOAD_SCRIPT, MAP_UPLOAD_SCRIPT_SHA256,
        MAP_UPLOAD_RECORD, MAP_UPLOAD_REMOTE_RUNNER, 240,
        "skillformer_first_d0_map_request_upload_v4_summary")


def map_recheck():
    return run_action(
        "map-recheck", MAP_EXECUTE_SCRIPT, MAP_EXECUTE_SCRIPT_SHA256,
        MAP_EXECUTE_RECORD, MAP_EXECUTE_REMOTE_RUNNER, 1080,
        "skillformer_first_d0_map_recheck_v4_summary")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1 and argv[0] in {"map-request-upload", "map-recheck"},
                "usage: first_d0_server_request_runner_v4.py map-request-upload|map-recheck")
        return {"map-request-upload": map_request_upload,
                "map-recheck": map_recheck}[argv[0]]()
    except (Refused, OSError, ValueError, KeyError, json.JSONDecodeError,
            ImportError, AttributeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
