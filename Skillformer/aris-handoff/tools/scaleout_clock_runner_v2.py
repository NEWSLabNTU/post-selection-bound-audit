"""Run one fixed, separately approved server-clock measurement.

Version 2 keeps the v1 transport, policy and one-shot behavior, but preserves
the clock tool's seven-field measurement record exactly.  The derived driver
formula is evidence in ``SUMMARY.json`` only, never part of
``clock_measurement.json``.

The runner is deliberately bound to one policy entry, one request document,
one clock tool, and one evidence root.  It performs exactly one ``ssh.exe``
launch with ``shell=False`` and no retry.  The server command is the read-only
``/usr/bin/date -u +%s.%N`` command pinned by
``server_clock_measure_v2``.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
POLICY = HANDOFF / "config" / "execution_policy.json"
ENTRY = "scaleout_clock_remeasure_v1_20261101"
ENTRY_SCHEMA = "skillformer_scaleout_clock_remeasure_action_v1"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_REVIEW_162_CLOCK_REMEASURE_LOCAL_PREP_20261101")
REQUEST = PACKAGE / "SERVER_CLOCK_REMEASURE_REQUEST_V3.md"
GATE = TOOLS / "update_scaleout_clock_gate_v1.py"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "CLOCK_MEASURE_ATTEMPT1"

TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
CLOCK_TOOL = TOOLS / "server_clock_measure_v2.py"
CLOCK_TOOL_SHA256 = "c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286"
DRIVER_FORMULA_SOURCE = TOOLS / "formal_scaleout_driver_v11.py"
DRIVER_FORMULA_SOURCE_SHA256 = "49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d"

ALLOWED_TRUE = {"runner_action_execution_authorized", "server_connection_authorized",
                "clock_measure_authorized"}
LOCAL_PROCESS_LIMIT_SECONDS = 40
KILL_WAIT_SECONDS = 10
CLOCK_ALLOWED_DRIFT_SECONDS = 30
CLOCK_SAFETY_MARGIN_SECONDS = 300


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


def validate_policy():
    raw = POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "clock policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == ALLOWED_TRUE and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "clock-measure",
            "clock policy gate is not exactly open")
    require(entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "clock attempt state differs")
    require(entry.get("approved_gate_sha256") == sha256_file(GATE)
            and entry.get("approved_runner_sha256") == sha256_file(__file__)
            and entry.get("approved_clock_tool_sha256") == CLOCK_TOOL_SHA256
            and entry.get("approved_driver_formula_source_sha256")
                == DRIVER_FORMULA_SOURCE_SHA256
            and entry.get("approved_request_document_sha256") == sha256_file(REQUEST),
            "clock approved bytes differ")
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
            "clock approval/active-hold facts differ")
    require(not os.path.lexists(RECORD), "clock attempt record already exists")
    return entry, digest(raw)


def formula_value(result):
    return (result["server_clock_offset_seconds"]
            - math.ceil(result["round_trip_seconds"])
            - CLOCK_ALLOWED_DRIFT_SECONDS)


def run():
    entry, policy_sha = validate_policy()
    require(sha256_file(DRIVER_FORMULA_SOURCE) == DRIVER_FORMULA_SOURCE_SHA256,
            "driver formula source SHA-256 differs")
    transport = load_pinned(TRANSPORT, TRANSPORT_SHA256,
                            "skillformer_clock_transport_v3")
    clock = load_pinned(CLOCK_TOOL, CLOCK_TOOL_SHA256,
                        "skillformer_server_clock_measure_v2")
    transport.validate_runtime()
    require(clock.REMOTE_COMMAND == "/usr/bin/date -u +%s.%N"
            and clock.SSH_TIMEOUT_SECONDS == 30
            and clock.MAX_ROUND_TRIP_SECONDS == 10,
            "clock tool constants differ")

    RECORD.mkdir(mode=0o700)
    stdout_path = RECORD / "001_date.stdout.bin"
    stderr_path = RECORD / "001_date.stderr.bin"
    command_path = RECORD / "001_date.command.json"
    outcome_path = RECORD / "001_date.outcome.json"
    summary_path = RECORD / "SUMMARY.json"
    argv = [str(item) for item in transport.ssh_argv(clock.REMOTE_COMMAND)]
    write_new(command_path, canonical({
        "argv": argv, "shell": False,
        "limit_seconds": LOCAL_PROCESS_LIMIT_SECONDS,
        "remote_command": clock.REMOTE_COMMAND,
    }))
    step = {
        "name": "001_date", "returncode": None, "transport_error": None,
        "timed_out": False, "shell": False, "retry_performed": False,
    }
    status = "CLOCK_MEASURE_FAILED_NO_RETRY"
    result = None
    driver_formula = None
    started = time.monotonic()

    def run_ssh():
        process = subprocess.Popen(
            argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, shell=False)
        try:
            stdout, stderr = process.communicate(timeout=LOCAL_PROCESS_LIMIT_SECONDS)
            returncode = process.returncode
        except subprocess.TimeoutExpired:
            step["timed_out"] = True
            process.kill()
            try:
                stdout, stderr = process.communicate(timeout=KILL_WAIT_SECONDS)
            except subprocess.TimeoutExpired as exc:
                step["transport_error"] = "TimeoutExpired; kill_wait_timeout"
                raise Refused("clock SSH did not exit after kill") from exc
            returncode = 124
        write_new(stdout_path, stdout)
        write_new(stderr_path, stderr)
        step["returncode"] = returncode
        return returncode, stdout, stderr

    try:
        result = clock.measure(run_ssh)
        gate_value = formula_value(result)
        driver_formula = {
            "expression": "offset - ceil(round_trip) - 30 >= -300",
            "left_hand_side_seconds": gate_value,
            "passes": gate_value >= -CLOCK_SAFETY_MARGIN_SECONDS,
            "source_path": str(DRIVER_FORMULA_SOURCE),
            "source_sha256": DRIVER_FORMULA_SOURCE_SHA256,
        }
        require(driver_formula["passes"],
                "driver clock formula fails: offset-ceil(round_trip)-30 < -300")
        # Keep the canonical measurement exactly equal to clock.measure's
        # seven-field result.  Derived evidence belongs only in SUMMARY.
        clock.write_record(RECORD / "clock_measurement.json", result)
        status = "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
    except (clock.Refused, Refused, OSError, ValueError, KeyError,
            TypeError, subprocess.SubprocessError) as exc:
        step["transport_error"] = step["transport_error"] or (
            "%s: %s" % (type(exc).__name__, exc))
    finally:
        step["elapsed_seconds"] = time.monotonic() - started
        step["stdout_bytes"] = stdout_path.stat().st_size if stdout_path.exists() else 0
        step["stderr_bytes"] = stderr_path.stat().st_size if stderr_path.exists() else 0
        write_new(outcome_path, canonical(step))
        summary = {
            "schema": "skillformer_scaleout_clock_runner_summary_v1",
            "status": status, "action": "clock-measure",
            "runner_sha256": sha256_file(__file__),
            "clock_tool_sha256": CLOCK_TOOL_SHA256,
            "driver_formula_source_sha256": DRIVER_FORMULA_SOURCE_SHA256,
            "request_document_sha256": sha256_file(REQUEST),
            "policy_sha256": policy_sha,
            "occupancy_window_id": entry["active_approval"]["occupancy_window_id"],
            "step": step, "result": result, "driver_formula": driver_formula,
            "runtime": {"implementation": platform.python_implementation(),
                        "version": platform.python_version()},
            "ssh_connections": 1 if step["returncode"] is not None else 0,
            "server_write_performed": False, "retry_performed": False,
            "cleanup_performed": False, "private_key_path_recorded": False,
        }
        write_new(summary_path, canonical(summary))
    return summary


def main():
    try:
        require(sys.argv[1:] == ["clock-measure"],
                "usage: scaleout_clock_runner_v2.py clock-measure")
        summary = run()
    except (Refused, OSError, ValueError, KeyError, TypeError, ImportError,
            AttributeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": summary["status"]}, sort_keys=True))
    return 0 if summary["status"] == "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
