"""Shell-free runner for the two server actions of one scale-out batch.

``control-upload`` installs the batch's control files over one SSH whose remote side has its own
time limit, in a new directory of this project's server tree; it opens no data.
``batch-extract`` hands the approved plan to the reviewed driver, which reads real data on the
server one parent at a time.  Both need their own gate-opened approval.  No retry, no cleanup.
"""
from __future__ import annotations

import hashlib
import json
import platform
import re
import subprocess
import sys
from pathlib import Path


class Refused(Exception):
    pass


TOOLS = Path(__file__).resolve().parent
HANDOFF = TOOLS.parent
POLICY = HANDOFF / "config" / "execution_policy.json"
BATCHES_ROOT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
                "SCALEOUT_BATCHES_20261031")
ENTRY_SCHEMA = "skillformer_scaleout_batch_actions_v1"
LIGHT_RUNNER_SHA256 = "fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf"
BATCH_ID = re.compile(r"[a-z0-9][a-z0-9_]{0,40}")
RECORD_PREFIX = {"control-upload": "CONTROL_UPLOAD_ATTEMPT", "batch-extract": "BATCH_EXTRACT_ATTEMPT"}
ACTION_TRUE_SWITCHES = {
    "control-upload": {"runner_action_execution_authorized", "server_connection_authorized",
                       "server_write_authorized", "control_upload_authorized"},
    "batch-extract": {"runner_action_execution_authorized", "server_connection_authorized",
                      "server_write_authorized", "batch_driver_execution_authorized",
                      "formal_extraction_authorized", "real_data_read_authorized"},
}
CONTROL_SSH_LIMIT_SECONDS = 120
REMOTE_SCRIPT_TIMEOUT_SECONDS = 60
MAX_SCRIPT_BYTES = 256 * 1024


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require_policy(batch_id, action):
    raw = POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get("scaleout_batch_" + batch_id)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA and entry.get("batch_id") == batch_id,
            "policy entry is absent")
    require(entry.get("active_action") == action and entry.get("execution_forbidden") is False, "action is not open")
    present = {key for key in entry if key.endswith("_authorized") and entry[key] is True}
    require(present == ACTION_TRUE_SWITCHES[action], "true authorization set differs for the action")
    require(entry.get("approved_runner_sha256") == sha256_file(__file__), "runner bytes are not approved")
    state = entry["actions"][action]
    require(isinstance(state.get("active_approval"), dict), "active approval is absent")
    return entry, state["attempts_started"], hashlib.sha256(raw).hexdigest()


def load_light():
    import scaleout_light_runner_v4 as light
    require(sha256_file(light.__file__) == LIGHT_RUNNER_SHA256, "light runner SHA-256 differs")
    return light


def write_summary(v3, record, status, steps, result):
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_scaleout_batch_control_summary_v1", "action": "control-upload", "status": status,
        "runner_sha256": sha256_file(__file__),
        "runtime": {"implementation": platform.python_implementation(), "version": platform.python_version()},
        "steps": [{"name": row["name"], "returncode": row["returncode"], "transport_error": row["transport_error"],
                   "stream_complete": row["stream_complete"], "elapsed_seconds": row["elapsed_seconds"],
                   "stderr_bytes": row["stderr_bytes"]} for row in steps],
        "result": result, "shell": False, "retry_performed": False, "automatic_cleanup_performed": False,
        "private_key_path_recorded": False, "recorded_at_utc": v3.utc_now()})


def control_upload(batch_id, light, v3):
    entry, attempt, _ = require_policy(batch_id, "control-upload")
    batch_dir = BATCHES_ROOT / batch_id
    manifest_path, script = batch_dir / "control_upload_manifest.json", batch_dir / "control_upload.sh"
    require(sha256_file(manifest_path) == entry["approved_upload_manifest_sha256"], "control manifest is not approved")
    manifest = json.loads(manifest_path.read_bytes())
    require(manifest["batch_id"] == batch_id and manifest["plan"]["sha256"] == entry["approved_plan_sha256"],
            "control manifest belongs to another plan")
    payload = script.read_bytes()
    require(len(payload) <= MAX_SCRIPT_BYTES and sha256_file(script) == manifest["script_sha256"],
            "control upload script differs from the manifest")
    record = v3.make_record(batch_dir / (RECORD_PREFIX["control-upload"] + str(attempt)))
    steps, status, result = [], "FAILED_BEFORE_SSH", None
    try:
        argv = [str(item) for item in v3.ssh_argv(light.remote_bash(REMOTE_SCRIPT_TIMEOUT_SECONDS))]
        step = light.run_step(v3, record, "001_control_upload", argv, CONTROL_SSH_LIMIT_SECONDS, payload)
        steps.append(step)
        if not light.step_ok(step):
            status = "CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        if step["stderr_bytes"] != 0:
            status = "CONTROL_UPLOAD_STDERR_NOT_EMPTY_NO_RETRY"
            return 2
        status = "CONTROL_UPLOAD_RETURNED_PENDING_LOCAL_VALIDATION"
        raw = Path(step["stdout_path"]).read_bytes()
        for row in manifest["files"]:
            require(("FINAL %s %s mode=400 nlink=1" % (row["remote"], row["sha256"])).encode("ascii") in raw,
                    "server readback does not prove " + row["remote"])
        result = {"files": manifest["files"]}
        status = "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE"
        return 0
    except (OSError, subprocess.SubprocessError) as exc:
        status = "CONTROL_UPLOAD_ERROR_NO_RETRY: %s: %s" % (type(exc).__name__, exc)
        return 2
    finally:
        light.write_outcomes(v3, record, steps)
        write_summary(v3, record, status, steps, result)


def batch_extract(batch_id):
    import formal_scaleout_driver_v11 as driver
    entry, attempt, policy_sha = require_policy(batch_id, "batch-extract")
    require(entry.get("approved_driver_sha256") == sha256_file(driver.__file__), "driver bytes are not approved")
    batch_dir = BATCHES_ROOT / batch_id
    plan = batch_dir / "bundle" / "plan.json"
    summary = driver.run_batch(str(plan), entry["approved_plan_sha256"], str(POLICY), policy_sha,
                               "scaleout_batch_" + batch_id,
                               str(batch_dir / (RECORD_PREFIX["batch-extract"] + str(attempt))))
    print(json.dumps({"status": summary["status"], "accepted": len(summary["accepted_parents"]),
                      "unclosed_running_parent": summary["unclosed_running_parent"], "reason": summary["reason"]},
                     sort_keys=True))
    return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 2 and BATCH_ID.fullmatch(argv[0]) is not None and argv[1] in ACTION_TRUE_SWITCHES,
                "usage: scaleout_batch_runner_v1.py BATCH_ID control-upload|batch-extract")
        if argv[1] == "control-upload":
            light = load_light()
            transport = light.load_transport()
            transport.validate_runtime()
            return control_upload(argv[0], light, transport)
        return batch_extract(argv[0])
    except (Refused, OSError, ValueError, KeyError, TypeError, ImportError, AttributeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.path.insert(0, str(TOOLS))
    raise SystemExit(main())
