"""Shell-free runner for three light scale-out server actions.

``tool-upload`` puts the pinned tools in a new directory of this project's server tree, over
one SSH whose remote side has its own time limit.  ``clock-measure`` runs ``date`` once.
``handshake-probe`` crosses READY and GO once over real ssh.exe, sshd and the remote shell.
None reads data or names the other mainline's directory, and there is no retry or cleanup
path.  Each needs its own gate-opened approval.

A remote command can begin as late as the moment ssh.exe is killed, and its own time limit
then runs from there.  ``test_every_action_ends_inside_the_quiet_window`` holds that sum,
with the time the request allows between confirmation and start, below the quiet window.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import subprocess
import sys
import threading
import time
from pathlib import Path


class Refused(Exception):
    pass


TOOLS = Path(__file__).resolve().parent
HANDOFF = TOOLS.parent
POLICY = HANDOFF / "config" / "execution_policy.json"
POLICY_ENTRY = "scaleout_light_actions_v2_20261031"
ENTRY_SCHEMA = "skillformer_scaleout_light_actions_v1"
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
        "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031")
FROZEN_TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
FROZEN_TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_TOOLS = WORK + "/tools/scaleout_v2"
UPLOAD_MANIFEST = PREP / "tool_upload_manifest_v4.json"
UPLOAD_SCRIPT = PREP / "tool_upload_v4.sh"
RECORD_PREFIX = {"tool-upload": "SCALEOUT_LIGHT_TOOL_UPLOAD_ATTEMPT",
                 "clock-measure": "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT",
                 "handshake-probe": "SCALEOUT_LIGHT_HANDSHAKE_PROBE_ATTEMPT"}
ACTION_TRUE_SWITCHES = {
    "tool-upload": {"runner_action_execution_authorized", "server_connection_authorized",
                    "server_write_authorized", "tool_upload_authorized"},
    "clock-measure": {"runner_action_execution_authorized", "server_connection_authorized",
                      "clock_measure_authorized"},
    "handshake-probe": {"runner_action_execution_authorized", "server_connection_authorized",
                        "handshake_probe_authorized"},
}
PROBE_TIMEOUT_SECONDS = 120
UPLOAD_SSH_LIMIT_SECONDS = 120
REMOTE_SCRIPT_TIMEOUT_SECONDS = 60
REMOTE_KILL_AFTER_SECONDS = 5
KILL_WAIT_SECONDS = 10
WRITER_JOIN_SECONDS = 5
MAX_UPLOAD_SCRIPT_BYTES = 256 * 1024
MAX_READY_TO_GO_SECONDS = 10.0


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require_policy(action):
    entry = json.loads(POLICY.read_text(encoding="utf-8")).get(POLICY_ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA, "policy entry is absent")
    require(entry.get("active_action") == action and entry.get("execution_forbidden") is False,
            "action is not open")
    present = {key for key in entry if key.endswith("_authorized") and entry[key] is True}
    require(present == ACTION_TRUE_SWITCHES[action], "true authorization set differs for the action")
    require(entry.get("approved_runner_sha256") == sha256_file(__file__), "runner bytes are not approved")
    state = entry["actions"][action]
    require(isinstance(state.get("active_approval"), dict), "active approval is absent")
    return state["attempts_started"]


def load_transport():
    require(sha256_file(FROZEN_TRANSPORT) == FROZEN_TRANSPORT_SHA256, "frozen transport SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_light_transport_v3", FROZEN_TRANSPORT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def remote_bash(timeout_seconds):
    return ("/usr/bin/nice -n 19 /usr/bin/timeout -k %d %d /usr/bin/env -i PATH=/usr/bin:/bin "
            "HOME=%s/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=%s/tmp/t /bin/bash --noprofile --norc -s"
            % (REMOTE_KILL_AFTER_SECONDS, timeout_seconds, WORK, WORK))


def probe_command():
    return ("/usr/bin/nice -n 19 /usr/bin/timeout -k %d %d /usr/bin/env -i PATH=/usr/bin:/bin "
            "HOME=%s/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=%s/tmp/t %s/env/sf_server_cu128/bin/python "
            "-E -s -B %s/scaleout_handshake_probe_v2.py"
            % (REMOTE_KILL_AFTER_SECONDS, PROBE_TIMEOUT_SECONDS, WORK, WORK, WORK, REMOTE_TOOLS))


def step_ok(step):
    return step["returncode"] == 0 and step["transport_error"] is None and step["stream_complete"] is True


def run_step(v3, record, name, argv, limit_seconds, payload=None):
    """One process with a hard limit.  stdin is written on its own thread, so a stalled
    connection cannot hold up the limit.  ssh.exe has no child process to outlive it."""
    stdout_path, stderr_path = record / (name + ".stdout.bin"), record / (name + ".stderr.bin")
    v3.write_json_new(record / (name + ".command.json"), {
        "argv": argv, "payload_bytes": None if payload is None else len(payload), "shell": False,
        "limit_seconds": limit_seconds})
    started_at, started = v3.utc_now(), time.monotonic()
    returncode, transport_error, stream_errors, sent, writer = None, None, [], [], None
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        try:
            process = subprocess.Popen(argv, stdin=subprocess.DEVNULL if payload is None else subprocess.PIPE,
                                       stdout=stdout, stderr=stderr, shell=False)
        except OSError as exc:
            process, transport_error = None, "%s: %s" % (type(exc).__name__, exc)
        if process is not None and payload is not None:
            def send():
                try:
                    try:
                        process.stdin.write(payload)
                    finally:
                        process.stdin.close()
                    sent.append(True)
                except OSError as exc:
                    stream_errors.append("%s: %s" % (type(exc).__name__, exc))
            writer = threading.Thread(target=send, daemon=True)
            writer.start()
        if process is not None:
            try:
                returncode = process.wait(timeout=limit_seconds)
            except subprocess.TimeoutExpired:
                transport_error = "TimeoutExpired"
                process.kill()
                try:
                    returncode = process.wait(timeout=KILL_WAIT_SECONDS)
                except subprocess.TimeoutExpired:
                    returncode, transport_error = None, "TimeoutExpired; kill_wait_timeout"
        if writer is not None:
            writer.join(WRITER_JOIN_SECONDS)
    return {"name": name, "started_at_utc": started_at, "finished_at_utc": v3.utc_now(),
            "elapsed_seconds": time.monotonic() - started, "returncode": returncode,
            "transport_error": transport_error, "stream_complete": payload is None or bool(sent),
            "stream_errors": stream_errors, "stdout_path": str(stdout_path), "stderr_path": str(stderr_path),
            "stdout_bytes": stdout_path.stat().st_size, "stderr_bytes": stderr_path.stat().st_size,
            "shell": False, "retry_performed": False}


def write_outcomes(v3, record, steps):
    for step in steps:
        v3.write_json_new(record / (step["name"] + ".outcome.json"), step)


def write_summary(v3, record, action, status, steps, result):
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_scaleout_light_runner_summary_v1", "action": action, "status": status,
        "runner_sha256": sha256_file(__file__),
        "runtime": {"implementation": platform.python_implementation(), "version": platform.python_version()},
        "steps": [{"name": row["name"], "returncode": row["returncode"], "transport_error": row["transport_error"],
                   "stream_complete": row["stream_complete"], "elapsed_seconds": row["elapsed_seconds"],
                   "stderr_bytes": row["stderr_bytes"]} for row in steps],
        "result": result, "shell": False, "retry_performed": False, "automatic_cleanup_performed": False,
        "private_key_path_recorded": False, "recorded_at_utc": v3.utc_now()})


def load_manifest():
    manifest = json.loads(UPLOAD_MANIFEST.read_text(encoding="utf-8"))
    for row in manifest["files"]:
        require(sha256_file(TOOLS / row["name"]) == row["sha256"], "upload file SHA differs: " + row["name"])
    return manifest


def tool_upload(v3):
    attempt = require_policy("tool-upload")
    manifest = load_manifest()
    payload = UPLOAD_SCRIPT.read_bytes()
    require(len(payload) <= MAX_UPLOAD_SCRIPT_BYTES and sha256_file(UPLOAD_SCRIPT) == manifest["script_sha256"],
            "upload script differs from the manifest")
    record = v3.make_record(PREP / (RECORD_PREFIX["tool-upload"] + str(attempt)))
    steps, status, result = [], "FAILED_BEFORE_SSH", None
    try:
        argv = [str(item) for item in v3.ssh_argv(remote_bash(REMOTE_SCRIPT_TIMEOUT_SECONDS))]
        step = run_step(v3, record, "001_upload", argv, UPLOAD_SSH_LIMIT_SECONDS, payload)
        steps.append(step)
        if not step_ok(step):
            status = "UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "UPLOAD_RETURNED_PENDING_LOCAL_VALIDATION"
        raw = Path(step["stdout_path"]).read_bytes()
        for row in manifest["files"]:
            require(("FINAL %s %s mode=400 nlink=1" % (row["name"], row["sha256"])).encode("ascii") in raw,
                    "server readback does not prove " + row["name"])
        result = {"remote_directory": REMOTE_TOOLS, "files": manifest["files"]}
        status = "TOOL_UPLOAD_PASS_PENDING_ACCEPTANCE"
        return 0
    finally:
        write_outcomes(v3, record, steps)
        write_summary(v3, record, "tool-upload", status, steps, result)


def clock_measure(v3):
    import server_clock_measure_v2 as clock
    attempt = require_policy("clock-measure")
    record = v3.make_record(PREP / (RECORD_PREFIX["clock-measure"] + str(attempt)))
    steps, status, result = [], "FAILED_BEFORE_SSH", None

    def run_ssh():
        argv = [str(item) for item in v3.ssh_argv(clock.REMOTE_COMMAND)]
        step = run_step(v3, record, "001_date", argv, clock.SSH_TIMEOUT_SECONDS)
        steps.append(step)
        clock.require(step["transport_error"] is None, "ssh transport error: %s" % step["transport_error"])
        return step["returncode"], Path(step["stdout_path"]).read_bytes(), Path(step["stderr_path"]).read_bytes()

    try:
        result = clock.measure(run_ssh)
        clock.write_record(record / "clock_measurement.json", result)
        status = "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
        return 0
    except (clock.Refused, OSError) as exc:
        status = "CLOCK_MEASURE_FAILED_NO_RETRY: %s: %s" % (type(exc).__name__, exc)
        return 2
    finally:
        write_outcomes(v3, record, steps)
        write_summary(v3, record, "clock-measure", status, steps, result)


def handshake_probe(v3):
    import formal_scaleout_driver_v11 as driver
    attempt = require_policy("handshake-probe")
    manifest = load_manifest()
    worker_sha = next(row["sha256"] for row in manifest["files"]
                      if row["name"] == "formal_scaleout_remote_worker_v11.py")
    ready = driver.READY_PREFIX + worker_sha.encode("ascii") + b"\n"
    record = v3.make_record(PREP / (RECORD_PREFIX["handshake-probe"] + str(attempt)))
    stdout, stderr = record / "001_probe.stdout.bin", record / "001_probe.stderr.bin"
    status, result, started_at, started = "FAILED_BEFORE_SSH", None, v3.utc_now(), time.monotonic()
    step = {"name": "001_probe", "returncode": None, "transport_error": None, "stream_complete": True,
            "timed_out": None, "stdout_path": str(stdout), "stderr_path": str(stderr), "shell": False,
            "retry_performed": False, "started_at_utc": started_at}
    try:
        argv = [str(item) for item in v3.ssh_argv(probe_command())]
        v3.write_json_new(record / "001_probe.command.json", {"argv": argv, "shell": False,
                                                              "limit_seconds": PROBE_TIMEOUT_SECONDS + 30})
        code, timed_out, error = driver.run_worker(argv, stdout, stderr, PROBE_TIMEOUT_SECONDS + 30, None, ready)
        step.update(returncode=code, timed_out=timed_out, transport_error=error)
        status = "PROBE_RETURNED_PENDING_LOCAL_VALIDATION"
        require(code == 0 and not timed_out and error is None,
                "probe did not finish cleanly: code=%s timed_out=%s error=%s" % (code, timed_out, error))
        require(stderr.read_bytes() == b"", "probe stderr is not empty")
        raw = stdout.read_bytes()
        require(raw.startswith(ready), "probe stdout does not start with the pinned READY line")
        value = json.loads(raw[len(ready):])
        require(value.get("schema") == "skillformer_handshake_probe_result_v1" and value.get("go_accepted") is True
                and value.get("data_opened") is False and value.get("files_written") is False,
                "probe result differs")
        require(value["seconds_from_ready_to_go"] < MAX_READY_TO_GO_SECONDS, "GO took too long")
        result = value
        status = "HANDSHAKE_PROBE_PASS_PENDING_ACCEPTANCE"
        return 0
    except (Refused, driver.Refused, OSError, ValueError, KeyError) as exc:
        step["transport_error"] = step["transport_error"] or "%s: %s" % (type(exc).__name__, exc)
        status = "HANDSHAKE_PROBE_FAILED_NO_RETRY: %s: %s" % (type(exc).__name__, exc)
        return 2
    finally:
        step.update(finished_at_utc=v3.utc_now(), elapsed_seconds=time.monotonic() - started,
                    stdout_bytes=stdout.stat().st_size if stdout.exists() else 0,
                    stderr_bytes=stderr.stat().st_size if stderr.exists() else 0)
        write_outcomes(v3, record, [step])
        write_summary(v3, record, "handshake-probe", status, [step], result)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1 and argv[0] in ACTION_TRUE_SWITCHES,
                "usage: scaleout_light_runner_v4.py tool-upload|clock-measure|handshake-probe")
        transport = load_transport()
        transport.validate_runtime()
        return {"tool-upload": tool_upload, "clock-measure": clock_measure,
                "handshake-probe": handshake_probe}[argv[0]](transport)
    except (Refused, OSError, ValueError, KeyError, TypeError, ImportError, AttributeError,
            subprocess.SubprocessError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.path.insert(0, str(TOOLS))
    raise SystemExit(main())
