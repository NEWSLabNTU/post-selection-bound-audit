"""Shell-free runner for three light scale-out server actions.

``tool-upload`` puts the pinned tools in a new directory of this project's server tree.
``clock-measure`` runs ``date`` once.  ``handshake-probe`` crosses READY and GO once over
real ssh.exe, sshd and the remote shell.  None reads data or names the other mainline's
directory, and there is no retry or cleanup path.  Each needs its own gate-opened approval.

The upload shares one monotonic budget, so it can end inside the quiet window that its
approval confirmed even when no single step times out.  Worst case from the runner's start:
the budget, two kill waits, or a remote script started just inside the budget running to its
own limit.  ``test_upload_worst_case_fits_the_quiet_window`` holds that sum below the window.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import subprocess
import sys
import time
from pathlib import Path


class Refused(Exception):
    pass


class BudgetExhausted(Exception):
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
UPLOAD_MANIFEST = PREP / "tool_upload_manifest.json"
PREPARE_SCRIPT = PREP / "tool_upload_prepare_v2.sh"
FINALIZE_SCRIPT = PREP / "tool_upload_finalize_v2.sh"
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
UPLOAD_BUDGET_SECONDS = 780
MIN_STEP_SECONDS = 30
REMOTE_SCRIPT_TIMEOUT_SECONDS = 180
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
    return ("/usr/bin/nice -n 19 /usr/bin/timeout -k 5 %d /usr/bin/env -i PATH=/usr/bin:/bin "
            "HOME=%s/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=%s/tmp/t /bin/bash --noprofile --norc -s"
            % (timeout_seconds, WORK, WORK))


def probe_command():
    return ("/usr/bin/nice -n 19 /usr/bin/timeout -k 5 %d /usr/bin/env -i PATH=/usr/bin:/bin "
            "HOME=%s/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=%s/tmp/t %s/env/sf_server_cu128/bin/python "
            "-E -s -B %s/scaleout_handshake_probe_v2.py" % (PROBE_TIMEOUT_SECONDS, WORK, WORK, WORK, REMOTE_TOOLS))


def step_ok(step):
    return step["returncode"] == 0 and step["transport_error"] is None and step["stream_complete"] is True


def write_summary(v3, record, action, status, steps, result):
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_scaleout_light_runner_summary_v1", "action": action, "status": status,
        "runner_sha256": sha256_file(__file__),
        "runtime": {"implementation": platform.python_implementation(), "version": platform.python_version()},
        "steps": [{"name": row["name"], "returncode": row["returncode"], "transport_error": row["transport_error"],
                   "stream_complete": row["stream_complete"]} for row in steps],
        "result": result, "shell": False, "retry_performed": False, "automatic_cleanup_performed": False,
        "private_key_path_recorded": False, "recorded_at_utc": v3.utc_now()})


def load_manifest():
    manifest = json.loads(UPLOAD_MANIFEST.read_text(encoding="utf-8"))
    for row in manifest["files"]:
        require(sha256_file(TOOLS / row["name"]) == row["sha256"], "upload file SHA differs: " + row["name"])
    return manifest


def tool_upload(v3, mono_fn=time.monotonic):
    attempt = require_policy("tool-upload")
    manifest = load_manifest()
    record = v3.make_record(PREP / (RECORD_PREFIX["tool-upload"] + str(attempt)))
    steps, status, result = [], "FAILED_BEFORE_PREPARE", None
    deadline = mono_fn() + UPLOAD_BUDGET_SECONDS

    def step_timeout(limit):
        remaining = deadline - mono_fn()
        if remaining < MIN_STEP_SECONDS:
            raise BudgetExhausted()
        return min(limit, remaining)

    try:
        step = v3.run_step(record, "001_prepare", v3.ssh_argv(remote_bash(REMOTE_SCRIPT_TIMEOUT_SECONDS)), step_timeout(240),
                           PREPARE_SCRIPT, manifest["prepare_sha256"])
        steps.append(step)
        if not step_ok(step):
            status = "PREPARE_FAILED_NO_RETRY_NO_CLEANUP"
            return 2
        for index, row in enumerate(manifest["files"], 2):
            remote = v3.HOST + ":" + REMOTE_TOOLS + "/" + row["name"] + ".partial"
            step = v3.run_step(record, "%03d_scp_%s" % (index, row["name"]),
                               [v3.SCP] + v3.SCP_OPTIONS + [TOOLS / row["name"], remote], step_timeout(300))
            steps.append(step)
            if step["returncode"] != 0 or step["transport_error"] is not None:
                status = "SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
                return 2
        step = v3.run_step(record, "%03d_finalize" % (len(manifest["files"]) + 2),
                           v3.ssh_argv(remote_bash(REMOTE_SCRIPT_TIMEOUT_SECONDS)), step_timeout(240),
                           FINALIZE_SCRIPT, manifest["finalize_sha256"])
        steps.append(step)
        if not step_ok(step):
            status = "FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "FINALIZE_RETURNED_PENDING_LOCAL_VALIDATION"
        raw = Path(step["stdout_path"]).read_bytes()
        for row in manifest["files"]:
            require(("FINAL %s %s mode=400 nlink=1" % (row["name"], row["sha256"])).encode("ascii") in raw,
                    "finalize readback does not prove " + row["name"])
        result = {"remote_directory": REMOTE_TOOLS, "files": manifest["files"]}
        status = "TOOL_UPLOAD_PASS_PENDING_ACCEPTANCE"
        return 0
    except BudgetExhausted:
        status = "UPLOAD_BUDGET_EXHAUSTED_PARTIAL_PRESERVED_NO_RETRY"
        return 2
    except subprocess.TimeoutExpired:
        # The transport's kill wait itself expired, so that step left no receipt.
        status = "TRANSPORT_KILL_WAIT_EXPIRED_PARTIAL_PRESERVED_NO_RETRY"
        return 2
    finally:
        write_summary(v3, record, "tool-upload", status, steps, result)


def write_clock_raw(v3, record, raw):
    (record / "ssh.stdout.bin").write_bytes(raw["stdout"])
    (record / "ssh.stderr.bin").write_bytes(raw["stderr"])
    v3.write_json_new(record / "ssh_outcome.json", {
        "returncode": raw["returncode"], "timed_out": raw["timed_out"], "elapsed_seconds": raw["elapsed_seconds"]})


def clock_measure(v3):
    import server_clock_measure_v2 as clock
    attempt = require_policy("clock-measure")
    record = v3.make_record(PREP / (RECORD_PREFIX["clock-measure"] + str(attempt)))
    status, result, raw = "FAILED_BEFORE_SSH", None, {}

    def run_ssh():
        # Written after the measurement, so that the files do not count in its round trip.
        started = time.monotonic()
        try:
            done = subprocess.run([str(item) for item in v3.ssh_argv(clock.REMOTE_COMMAND)],
                                  stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  shell=False, timeout=clock.SSH_TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired as exc:
            raw.update(returncode=None, timed_out=True, stdout=exc.stdout or b"", stderr=exc.stderr or b"",
                       elapsed_seconds=time.monotonic() - started)
            raise
        raw.update(returncode=done.returncode, timed_out=False, stdout=done.stdout, stderr=done.stderr,
                   elapsed_seconds=time.monotonic() - started)
        return done.returncode, done.stdout, done.stderr

    try:
        result = clock.measure(run_ssh)
        clock.write_record(record / "clock_measurement.json", result)
        status = "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
        return 0
    except (clock.Refused, OSError, subprocess.TimeoutExpired) as exc:
        status = "CLOCK_MEASURE_FAILED_NO_RETRY: %s: %s" % (type(exc).__name__, exc)
        return 2
    finally:
        write_summary(v3, record, "clock-measure", status, [], result)
        if raw:
            write_clock_raw(v3, record, raw)


def handshake_probe(v3):
    import formal_scaleout_driver_v11 as driver
    attempt = require_policy("handshake-probe")
    manifest = load_manifest()
    worker_sha = next(row["sha256"] for row in manifest["files"]
                      if row["name"] == "formal_scaleout_remote_worker_v11.py")
    ready = driver.READY_PREFIX + worker_sha.encode("ascii") + b"\n"
    record = v3.make_record(PREP / (RECORD_PREFIX["handshake-probe"] + str(attempt)))
    stdout, stderr = record / "probe.stdout.bin", record / "probe.stderr.bin"
    status, result = "FAILED_BEFORE_SSH", None
    try:
        argv = [str(item) for item in v3.ssh_argv(probe_command())]
        code, timed_out, error = driver.run_worker(argv, stdout, stderr, PROBE_TIMEOUT_SECONDS + 30, None, ready)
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
        status = "HANDSHAKE_PROBE_FAILED_NO_RETRY: %s: %s" % (type(exc).__name__, exc)
        return 2
    finally:
        write_summary(v3, record, "handshake-probe", status, [], result)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1 and argv[0] in ACTION_TRUE_SWITCHES,
                "usage: scaleout_light_runner_v2.py tool-upload|clock-measure|handshake-probe")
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
