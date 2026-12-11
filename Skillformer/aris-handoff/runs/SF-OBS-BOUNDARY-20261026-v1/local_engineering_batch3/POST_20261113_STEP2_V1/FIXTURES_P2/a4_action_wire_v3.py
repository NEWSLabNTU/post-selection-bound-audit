"""Bounded byte transport and shared serialization for the A4 action chain."""
from __future__ import annotations

import hashlib
import json
import os
import signal
import subprocess
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

WORK = "/home/thsxw/skillformer_obs_boundary_v1"  # 241 site profile
REMOTE_PYTHON = WORK + "/env/sf_server_cu128/bin/python"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FILE_CAP = 8 << 20
PACKAGE_CAP = 128 << 20
SCRIPT_CAP = 8 << 20
WIRE_CAP = 64 << 20
STDERR_CAP = 1 << 20
REAP_SECONDS = 5
INNER_CLEANUP_SECONDS = 5
CHILD_HARD_MARGIN_SECONDS = 25
WIRE_BYTES_PER_SECOND = 256 * 1024
SSH_CONNECT_AND_SETTLE_SECONDS = 30


def timeouts(limits):
    # return_bytes already caps the serialized envelope, including base64.
    wire_seconds = (limits["return_bytes"] + WIRE_BYTES_PER_SECOND - 1) // WIRE_BYTES_PER_SECOND
    inner = limits["action_seconds"]
    child_hard = inner + CHILD_HARD_MARGIN_SECONDS
    remote_hard = inner + limits["gate_overhead_seconds"] + wire_seconds
    local_hard = remote_hard + SSH_CONNECT_AND_SETTLE_SECONDS + wire_seconds + REAP_SECONDS
    require(inner + INNER_CLEANUP_SECONDS < child_hard - REAP_SECONDS
            < child_hard < remote_hard - REAP_SECONDS < remote_hard < local_hard - REAP_SECONDS,
            "A4 timeout order differs")
    return {"inner": inner, "child_term": child_hard - REAP_SECONDS, "child_hard": child_hard,
            "remote_term": remote_hard - REAP_SECONDS, "remote_hard": remote_hard,
            "local_term": local_hard - REAP_SECONDS, "local_hard": local_hard,
            "wire_seconds": wire_seconds}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc)


def instant(text):
    value = datetime.fromisoformat(text)
    require(value.tzinfo is not None, "timezone missing")
    return value


def read_file(path, cap=FILE_CAP):
    path = Path(path)
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "plain file required: " + path.name)
    require(0 < path.stat().st_size <= cap, "file exceeds byte limit: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(0 < len(raw) <= cap, "file exceeds byte limit: " + path.name)
    return raw


def new_file(path, raw):
    with Path(path).open("xb") as stream:
        stream.write(raw)


GPU_OBSERVATION_CAP = 16 << 10
GPU_PHASES = ("startup", "post_load")
GPU_STATUS = "GPU_INSUFFICIENT_DO_NOT_START"
GPU_STAGE_STATUS = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"
GPU_METRICS = ("gpu_count", "memory_used_mib", "memory_total_mib",
               "utilization_gpu_pct", "compute_process_count", "free_mib")
GPU_SUCCESS_FIELDS = {"status", "checkpoint_sha256", "provenance_sha256", "artifact_bytes",
                      "kind", "completion_sha256", "producer_attempt_id", "producer_request_sha256",
                      "gpu_checks_sha256"}


def validate_gpu_observation(obs, phase, cap):
    expected = {"schema", "phase", "checked_at_utc", "cap_mib", "required_free_mib",
                "decision", "reason", "unknown_fields", *GPU_METRICS}
    require(isinstance(obs, dict) and set(obs) == expected
            and obs["schema"] == "skillformer_gpu_capacity_observation_v1"
            and obs["phase"] == phase and phase in GPU_PHASES
            and type(obs["cap_mib"]) is int and obs["cap_mib"] == cap
            and type(obs["required_free_mib"]) is int and obs["required_free_mib"] == cap + 2048,
            "GPU observation identity or capacity rule differs")
    instant(obs["checked_at_utc"])
    unknown = sorted(key for key in GPU_METRICS if obs[key] is None)
    require(obs["unknown_fields"] == unknown and isinstance(obs["reason"], str)
            and 0 < len(obs["reason"]) <= 128, "GPU observation reason/unknown fields differ")
    require(all(type(obs[key]) is int and obs[key] >= 0 for key in GPU_METRICS if key not in unknown)
            and (obs["utilization_gpu_pct"] is None or obs["utilization_gpu_pct"] <= 100)
            and (obs["memory_total_mib"] is None or obs["memory_total_mib"] > 0),
            "GPU observation metric differs")
    used, total = obs["memory_used_mib"], obs["memory_total_mib"]
    free = total - used if used is not None and total is not None and total >= used else None
    require(obs["free_mib"] == free, "GPU observation free memory differs")
    if obs["gpu_count"] != 1:
        require(all(obs[key] is None for key in ("memory_used_mib", "memory_total_mib",
                    "utilization_gpu_pct", "free_mib")), "ambiguous GPU metrics must be unknown")
    decision = "UNKNOWN" if unknown or obs["gpu_count"] != 1 else (
        "PASS" if free >= obs["required_free_mib"] else "INSUFFICIENT")
    require(obs["decision"] == decision, "GPU observation decision differs")
    if decision == "UNKNOWN":
        valid_reasons = {"gpu_query_timeout", "gpu_query_failed", "gpu_count_not_one", "gpu_output_format",
                         "gpu_used_exceeds_total", "compute_query_timeout", "compute_query_failed",
                         "compute_output_format"}
        reasons = obs["reason"].split("+")
        require(len(set(reasons)) == len(reasons) and set(reasons) <= valid_reasons,
                "GPU unknown observation reason differs")
    else:
        require(obs["reason"] == ("capacity_sufficient" if decision == "PASS" else "insufficient_free_memory"),
                "GPU observation reason differs")
    return obs


def gpu_artifact_name(phase):
    return "gpu_checks/" + phase + ".json"


def validate_gpu_sequence(checks, first, last):
    require(list(checks) in ([], ["startup"], ["startup", "post_load"]), "GPU observation sequence differs")
    if checks:
        require(first is not None and last is not None, "GPU observations require task interval")
        stamps = [instant(first), *(instant(row["checked_at_utc"]) for row in checks.values()), instant(last)]
        require(stamps == sorted(stamps), "GPU observation timestamps differ")
    if "post_load" in checks:
        require(checks["startup"]["decision"] == "PASS", "post-load check needs passing startup")


def transport_once(argv, *, payload, timeout, record, stdout_cap, stderr_cap,
                   popen=subprocess.Popen, cwd=None, env=None, process_group=False):
    if not process_group:
        return _transport(argv, payload, timeout, record, stdout_cap, stderr_cap, popen, cwd, env)
    # The child has its own POSIX session. Forward the independent GNU
    # watchdog's SIGTERM even if it arrives while Popen is still returning.
    state = {"process": None, "interrupted": False}

    def on_term(signum, frame):
        state["interrupted"] = True
        if state["process"] is not None:
            kill_group(state["process"])

    previous = signal.signal(signal.SIGTERM, on_term)
    try:
        return _transport(argv, payload, timeout, record, stdout_cap, stderr_cap, popen, cwd, env, state)
    finally:
        signal.signal(signal.SIGTERM, previous)


def kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _transport(argv, payload, timeout, record, stdout_cap, stderr_cap, popen, cwd, env, group=None):
    """Spawn once, retain bounded streams, and terminate the owned child on failure."""
    deadline = time.monotonic() + timeout
    require(timeout > REAP_SECONDS, "transport deadline exhausted before spawn")
    process = popen(argv, stdin=subprocess.PIPE if payload is not None else subprocess.DEVNULL,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False, cwd=cwd, env=env,
                    **({"start_new_session": True} if group is not None else {}))
    errors = []
    if group is not None:
        group["process"] = process
        if group["interrupted"]:
            kill_group(process)

    def stop():
        try:
            if group is None:
                process.kill()
            else:
                kill_group(process)
        except OSError:
            pass  # The owned process may already have exited.

    def receive(source, output, cap):
        remaining = cap
        try:
            with output.open("xb") as stream:
                while True:
                    data = source.read(min(65536, remaining + 1))
                    if not data:
                        return
                    stream.write(data[:remaining])
                    remaining -= len(data)
                    if remaining < 0:
                        raise ValueError(output.name + " exceeds cap")
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            stop()
        finally:
            source.close()

    def send():
        try:
            with process.stdin as stream:
                stream.write(payload)
        except (OSError, ValueError) as exc:
            errors.append("stdin: " + str(exc))
            stop()

    threads = [
        threading.Thread(target=receive, daemon=True,
                         args=(process.stdout, record / "stdout.bin", stdout_cap)),
        threading.Thread(target=receive, daemon=True,
                         args=(process.stderr, record / "stderr.bin", stderr_cap)),
    ]
    if payload is not None:
        threads.append(threading.Thread(target=send, daemon=True))
    for thread in threads:
        thread.start()
    try:
        code = process.wait(timeout=max(0, deadline - time.monotonic() - REAP_SECONDS))
    except subprocess.TimeoutExpired:
        errors.append("process timeout; no retry")
        stop()
        code = process.wait(timeout=max(0, deadline - time.monotonic()))
    for thread in threads:
        thread.join(timeout=max(0, deadline - time.monotonic()))
    if any(thread.is_alive() for thread in threads):
        stop()
        raise ValueError("transport streams did not close")
    if group is not None and group["interrupted"]:
        errors.append("remote watchdog terminated process group; no retry")
    return code, errors
