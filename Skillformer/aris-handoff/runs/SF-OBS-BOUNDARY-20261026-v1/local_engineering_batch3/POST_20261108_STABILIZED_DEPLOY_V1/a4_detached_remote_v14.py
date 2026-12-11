"""One SSH-side launch, or independent read-only collection of one task.

v10: supervisor v9; the success scope includes the prefix curve; a failed, hard-killed or
watchdog-killed task may return the rescale log, prefix curve and failure record as optional
evidence, each read independently under its own cap and dropped (log first) to fit the return cap.
v11 (deployment review 1): supervisor v10 and artifacts v2 only. An oversized optional file on the
server is skipped here (snapshot refuses it); an oversized artifact in a returned wire makes local
acceptance fail instead.
v12 (deployment re-review): a failed task may also return training/provenance.json (written last by
a finished worker), so any failure after the worker keeps the completed histories; dropped after
the log, whose events it repeats.
v13 (Codex review of fix2): artifacts v4; LOG_SCOPE now names training/provenance.json.
v14 (Codex review of fix3): artifacts v5 names only.
"""
from __future__ import annotations

import base64
import json
import math
import os
import re
import stat
import subprocess
import sys
import time
from pathlib import Path

import a4_action_remote_v7 as base
import a4_detached_process_v3 as proc
import a4_detached_supervisor_v13 as sup
from stabilization_artifacts_v5 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_PROVENANCE_CAP,
                                        FAILURE_RECORD_CAP, HEADS, LOG_PATH, PRODUCTS, PROVENANCE_PATH)
from a4_action_wire_v3 import GPU_OBSERVATION_CAP, canonical, digest, instant, now, timeouts, validate_gpu_observation

WIRE_SCHEMA = "skillformer_a4_detached_transport_v3"
LAUNCH_SCHEMA = "skillformer_a4_detached_launch_v1"
NEVER_STARTED_SCHEMA = "skillformer_a4_detached_never_started_v1"
META_CAP = 64 << 10
LOG_CAP = 1 << 20
OBSERVATIONS = {"gpu_checks/startup.json": GPU_OBSERVATION_CAP, "gpu_checks/post_load.json": GPU_OBSERVATION_CAP}
CONTROLS = {name: META_CAP for name in ("task_spec.json", "task_policy.json", "training_request.json")}
FAILURE_FILES = {**CONTROLS, **OBSERVATIONS, "stdout.bin": LOG_CAP, "stderr.bin": LOG_CAP}
OLD_FAILURE = re.compile(rb"extraction child failed: [A-Za-z_][A-Za-z0-9_.]*: [^\r\n]+")
OPTIONAL_DROP_ORDER = (LOG_PATH, PROVENANCE_PATH, FAILURE_PATH, CURVE_PATH)  # largest and most redundant first


def failure_evidence_caps(config):
    """Optional raw evidence of a failed task; the prefix checkpoint itself is never returned."""
    return ((LOG_PATH, min(FAILURE_LOG_CAP, config["output_bytes"])), (CURVE_PATH, CURVE_CAP),
            (FAILURE_PATH, FAILURE_RECORD_CAP),
            (PROVENANCE_PATH, min(FAILURE_PROVENANCE_CAP, config["output_bytes"])))


def snapshot(root, name, cap, deadline):
    """Read an allowlisted plain file through a chain of no-follow directory FDs."""
    proc.before(deadline)
    parts = name.split("/")
    proc.require(all(part not in {"", ".", ".."} for part in parts), "invalid evidence path")
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for part in parts[:-1]:
            new_fd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = new_fd
        file_fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(file_fd, "rb") as stream:
            before = os.fstat(stream.fileno())
            proc.require(stat.S_ISREG(before.st_mode) and before.st_size <= cap, "evidence file limit differs: " + name)
            raw = stream.read(cap + 1)
            after = os.fstat(stream.fileno())
        proc.before(deadline)
        proc.require(len(raw) == before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns,
                     "evidence changed during read: " + name)
        return raw
    except FileNotFoundError:
        return None
    finally:
        os.close(fd)


def document(root, name, cap, deadline):
    raw = snapshot(root, name, cap, deadline)
    if raw is None:
        return None, None
    obj = json.loads(raw)
    proc.require(isinstance(obj, dict) and raw == canonical(obj), "noncanonical evidence: " + name)
    return obj, digest(raw)


def bind(value, target):
    proc.require(value["entry"] == target["entry"] and value["plan_sha256"] == target["plan_sha256"]
                 and value["attempt"] == 1 and value["marker"] == target["marker"], "attempt evidence identity differs")


def collect(root, names, deadline):
    evidence = {}
    for name, cap in names.items():
        raw = snapshot(root, name, cap, deadline)
        if raw is not None:
            evidence[name] = base.encode_artifact(raw)
    return evidence


def observation(evidence, name, cap):
    raw = base64.b64decode(evidence[name]["b64"], validate=True)
    value = json.loads(raw)
    proc.require(raw == canonical(value), "noncanonical GPU observation")
    return validate_gpu_observation(value, Path(name).stem, cap)


def launch(config, origin, deadline):
    proc.require(config["stage"] in HEADS, "detached launch is limited to the A4 raw/output_only reruns")
    target = config["target"]
    root, bundle = base.own_root(target["remote_root"]), base.own_root(config["bundle_root"])
    proc.require(root != bundle and target["remote_root"].endswith("/" + target["entry"]), "launch root differs")
    budgets = proc.times(origin, timeouts(config["limits"]))
    proc.require((instant(config["cutoff"]) - now()).total_seconds() > budgets["hard"] - time.monotonic(),
                 "server cutoff cannot cover remote hard deadline")
    deadline = min(deadline, budgets["inner"])
    server_started_at = sup.stamp()
    verified = base.verify_files(bundle, config["bundle_files"])
    files = base.package(config)
    proc.require(set(files) == set(CONTROLS) and all(len(data) <= META_CAP for data in files.values()),
                 "detached task controls differ")
    for path in map(Path, config["role_roots"]):
        base.own_root(str(path.parent))
        proc.require(path.name in {"D0", "V0"}, "role root differs")
        for name in ("inputs", "targets", "exclusions"):
            base.plain_directory(path / name)
    for text in config["codec_roots"]:
        base.plain_directory(base.own_root(text))
    proc.before(deadline)
    base.write_files(root, files, config["files"])
    row = {"schema": LAUNCH_SCHEMA, **target, "origin": origin, "attempt": 1,
           "server_started_at": server_started_at, "timeouts": timeouts(config["limits"]),
           "limits": config["limits"], "bundle_root": str(bundle), "stage": config["stage"],
           "files": config["files"], "verified_files": verified, "gpu_memory_cap_mib": config["gpu_memory_cap_mib"]}
    proc.selector(row["marker"])
    raw = canonical(row)
    proc.require(len(raw) <= META_CAP, "launch metadata limit differs")
    proc.atomic_file(root / "launch.json", raw, deadline)
    proc.before(deadline)
    cmd = [base.REMOTE_PYTHON, "-I", "-B", str(bundle / "a4_detached_supervisor_v13.py"),
           "watchdog", str(root), digest(raw)]
    env = base.child_environment(root)
    env[proc.MARKER] = row["marker"]
    with (root / "watchdog.stdout").open("xb") as out, (root / "watchdog.stderr").open("xb") as err:
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=out, stderr=err, env=env,
                         start_new_session=True, close_fds=True, shell=False)
    return launch_ack(root, target, config["gpu_memory_cap_mib"], deadline, digest(raw))


def launch_ack(root, target, gpu_cap, deadline, launch_sha):
    while time.monotonic() < deadline:
        state, state_sha = document(root, "state.json", META_CAP, deadline)
        if state is not None:
            bind(state, target)
            if state["status"] == "RUNNING" or state["status"] in sup.TERMINAL | {"CLEANUP_UNVERIFIED"}:
                names = {"gpu_checks/startup.json": GPU_OBSERVATION_CAP} if state["status"] == "RUNNING" else OBSERVATIONS
                gpu = collect(root, names, deadline)
                if state["status"] == "RUNNING":
                    startup = observation(gpu, "gpu_checks/startup.json", gpu_cap)
                    proc.require(startup == state["startup"] and startup["decision"] == "PASS",
                                 "startup acknowledgement differs")
                return {"outcome": "LAUNCHED" if state["status"] == "RUNNING" else "LAUNCH_TERMINAL",
                        "state": state, "state_sha256": state_sha, "launch_sha256": launch_sha, "evidence": gpu}
        time.sleep(min(0.1, max(0.0, deadline - time.monotonic())))
    return {"outcome": "LAUNCH_UNKNOWN", "launch_sha256": launch_sha}


def compare_files(root, evidence, deadline):
    for name, item in evidence.items():
        raw = snapshot(root, name, item["size_bytes"], deadline)
        proc.require(raw is not None and base.encode_artifact(raw) == item, "persisted artifact differs: " + name)


def watchdog_signaled(watchdog):
    return any(row.get("status") == "SENT" for row in watchdog["signals"]) or any(
        row.get("status") == "SENT" for scan in watchdog["scans"] for row in scan.get("signals", []))


def stage_running(state, census):
    if not state or state.get("status") != "RUNNING" or census["unreadable"] or census["unknown"]:
        return False
    stage = state.get("stage")
    supervisor = state.get("supervisor")
    return bool(stage and supervisor and stage["session"] == supervisor["session"]
                and all(any(proc.same_instance(expected, row) for row in census["matches"])
                        for expected in (stage, supervisor)))


def watchdog_session(state, watchdog):
    sessions = set()
    for row in (state, watchdog):
        if row is not None:
            identity = row["watchdog"]
            sid = identity["session"]
            proc.require(type(sid) is int and sid > 0 and identity["pid"] == sid,
                         "task watchdog session identity differs")
            sessions.add(sid)
    proc.require(len(sessions) <= 1, "task watchdog session records disagree")
    return next(iter(sessions), None)


def readback(config, deadline):
    target = config["target"]
    root = base.own_root(target["remote_root"])
    if not root.exists():
        return {"outcome": "UNRESOLVED", "reason": "task_root_absent"}
    base.plain_directory(root)
    legacy = target["marker"] is None
    selector = proc.selector(legacy_root=str(root)) if legacy else proc.selector(target["marker"])
    state = state_sha = watchdog = terminal = terminal_sha = launch_doc = launch_sha = None
    if not legacy:
        launch_doc, launch_sha = document(root, "launch.json", META_CAP, deadline)
        if launch_doc is None:
            return {"outcome": "UNRESOLVED", "reason": "launch_identity_absent"}
        bind(launch_doc, target)
        proc.require(launch_doc["schema"] == LAUNCH_SCHEMA and launch_doc["remote_root"] == str(root)
                     and launch_doc["files"] == config["files"]
                     and launch_doc["limits"] == config["task_limits"]
                     and launch_doc["timeouts"] == timeouts(config["task_limits"])
                     and launch_doc["verified_files"] == config["bundle_files"]
                     and launch_doc["gpu_memory_cap_mib"] == config["gpu_memory_cap_mib"]
                     and config["launch_sha256"] in {None, launch_sha}, "launch provenance differs")
        state, state_sha = document(root, "state.json", META_CAP, deadline)
        watchdog, _ = document(root, "watchdog.json", META_CAP, deadline)
        for row in (state, watchdog):
            if row is not None:
                bind(row, target)
        if state and state["status"] in sup.TERMINAL:
            terminal, terminal_sha = document(root, "result.json", config["task_return_bytes"], deadline)
            proc.require(terminal_sha == state["result_sha256"] and terminal is not None, "terminal result SHA differs")
    evidence = collect(root, FAILURE_FILES, deadline)
    for name, sha in config["files"].items():
        proc.require(name in evidence and evidence[name]["sha256"] == sha, "task control SHA differs: " + name)
    for name in set(OBSERVATIONS) & evidence.keys():
        observation(evidence, name, config["gpu_memory_cap_mib"])
    if terminal and state["status"] == "COMPLETE":
        success = {"training/" + name: item for name, item in terminal["task"]["artifacts"].items()}
        products = {"training/" + name for name in PRODUCTS}
        proc.require(set(success) in (products | {CURVE_PATH}, products | {LOG_PATH, CURVE_PATH})
                     and success[CURVE_PATH]["size_bytes"] <= CURVE_CAP
                     and sum(item["size_bytes"] for name, item in success.items() if name != CURVE_PATH)
                     <= config["output_bytes"], "detached success artifact scope differs")
        compare_files(root, success, deadline)
        stderr = evidence.get("stderr.bin")
        proc.require((stderr if stderr and stderr["size_bytes"] else None) == terminal["task"]["task_stderr"],
                     "detached success stderr differs")
        proc.require(all(evidence.get(name, {}).get("sha256") ==
                         terminal["task"]["details"]["gpu_checks_sha256"][Path(name).stem]
                         for name in OBSERVATIONS), "detached success GPU evidence differs")
    completion_absent = snapshot(root, "training/completion.json", META_CAP, deadline) is None
    raw_stderr = base64.b64decode(evidence.get("stderr.bin", {"b64": ""})["b64"], validate=True)
    lines = raw_stderr.rstrip(b"\r\n").splitlines()
    task_session = watchdog_session(state, watchdog)
    census = proc.scan(selector, deadline, task_session=task_session)
    row = {"outcome": "UNRESOLVED", "census": census, "state": state, "state_sha256": state_sha,
           "watchdog": watchdog, "terminal": terminal, "terminal_sha256": terminal_sha, "evidence": evidence,
           "completion_absent": completion_absent, "launch": launch_doc, "launch_sha256": launch_sha}
    if not proc.clear(census):
        if not legacy and stage_running(state, census):
            row["outcome"] = "RUNNING_BY_READBACK"
        return row
    if legacy:
        if completion_absent and lines and OLD_FAILURE.fullmatch(lines[-1]):
            row.update(outcome="FAILED_CONFIRMED_BY_READBACK", failure_schema=sup.FAILURE_SCHEMA,
                       legacy_unknown={"child_exit": None, "server_started_at": None, "server_finished_at": None,
                                       "child_started_at": None, "child_finished_at": None, "verified_files": None})
    elif watchdog and watchdog["schema"] == sup.WATCHDOG_SCHEMA:
        if watchdog["status"] == "NOT_NEEDED" and terminal:
            row["outcome"] = state["status"]
        elif watchdog["status"] == "CLEARED" and not terminal and watchdog_signaled(watchdog):
            row.update(outcome="WATCHDOG_KILLED", failure_schema=sup.FAILURE_SCHEMA)
        elif watchdog["status"] == "CLEARED" and terminal:
            row["outcome"] = state["status"]
    return row


def preflight_nonstart(target, deadline):
    """Check absence without following the task root, before launch is entered."""
    proc.before(deadline)
    root = base.own_root(target["remote_root"])
    proc.require(root.name == target["entry"], "preflight task root differs")
    proc.selector(target["marker"])
    parent = os.open(root.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        try:
            os.stat(root.name, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            proc.before(deadline)
            return {"schema": NEVER_STARTED_SCHEMA, "phase": "PIDFD_PREFLIGHT",
                    "task_root_absent": True, "marker_child_spawned": False}
    finally:
        os.close(parent)
    return None


def run(config):
    origin = float(os.environ["SF_A4_MONOTONIC_ORIGIN"])
    proc.require(math.isfinite(origin) and origin <= time.monotonic(), "bootstrap clock differs")
    deadline = origin + config["transport_seconds"]
    remaining = (instant(config["cutoff"]) - now()).total_seconds()
    proc.require(remaining > config["transport_seconds"], "transport authorization window insufficient")
    response = {"schema": WIRE_SCHEMA, "entry": config["entry"], "action": config["action"],
                "plan_sha256": config["plan_sha256"], "target": config["target"],
                "started_at_utc": sup.stamp()}
    exit_code = 0
    if config["action"] == "task-launch":
        try:
            proc.supported()
        except (OSError, ValueError) as exc:
            response.update(outcome="LAUNCH_REFUSED", error=str(exc)[:4096])
            exit_code = 2
            # This branch never calls launch(), which is the only path that
            # writes the root or passes the marker to a new process.
            try:
                proof = preflight_nonstart(config["target"], deadline)
            except (OSError, ValueError, KeyError, TypeError):
                proof = None
            if proof is not None:
                response["never_started"] = proof
    try:
        if config["action"] == "task-launch" and exit_code == 0:
            response.update(launch(config, origin, deadline))
        elif exit_code == 0:
            proc.require(config["action"] == "task-readback", "unsupported detached action")
            response.update(readback(config, deadline))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        response.update(outcome="LAUNCH_UNKNOWN" if config["action"] == "task-launch" else "UNRESOLVED",
                        error=(str(exc) or type(exc).__name__)[:4096])
    if config["action"] == "task-readback" and response["outcome"] in {
            "FAILED", "CHILD_HARD_KILLED", "WATCHDOG_KILLED"}:
        root = base.own_root(config["target"]["remote_root"])
        for name, cap in failure_evidence_caps(config):
            try:
                response["evidence"].update(collect(root, {name: cap}, deadline - 1))
            except (OSError, ValueError):
                pass  # Optional failure evidence does not change the certified outcome.
    response["finished_at_utc"] = sup.stamp()
    raw = canonical(response)
    for name in OPTIONAL_DROP_ORDER:
        if len(raw) > config["return_bytes"] and name in response.get("evidence", {}):
            del response["evidence"][name]
            raw = canonical(response)
    proc.require(len(raw) <= config["return_bytes"], "detached return exceeds cap")
    sys.stdout.buffer.write(raw)
    return 3 if config["action"] == "task-launch" and (
        response.get("state") or {}).get("status") == "GPU_INSUFFICIENT" else exit_code
