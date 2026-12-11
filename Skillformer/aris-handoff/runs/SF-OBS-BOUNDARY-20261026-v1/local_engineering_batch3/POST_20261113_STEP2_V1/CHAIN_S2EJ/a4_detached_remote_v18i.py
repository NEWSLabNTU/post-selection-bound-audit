"""a4_detached_remote_v18i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen a4_detached_remote_v18f (85089acc...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

a4_detached_remote_v18f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen a4_detached_remote_v18 (a0f8f234..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: batch_controls exempts task_spec.json plus a new EXTRA_CONTROLS constant (gates.json, q_lock.json, joint_identity_decision.json, continuation.json; equal to common's; design V3 2.1); launch() raises PreWriteRefusal for any failure before base.write_files is entered (flag entered_write set immediately before the call; a failure after it keeps LAUNCH_UNKNOWN); run() maps a PreWriteRefusal and, for a launch, the transport-window check to LAUNCH_REFUSED (exit 2) with the existing preflight never-started proof (phase PIDFD_PREFLIGHT) when preflight_nonstart gives one (none when it fails or the root exists); readbacks unchanged; nothing else.
Predecessor text follows.

a4_detached_remote_v18 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen a4_detached_remote_v17 (c7718e98..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: supervisor v17 (import and the watchdog's bundle file); nothing else.
Predecessor text follows.

One SSH-side launch, or independent read-only collection of one task.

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
v15 (2026-11-08 diagnostic batch): supervisor v14 and artifacts v6; adds the stage `diag_batch`.
- Launch. The controls are task_spec.json plus one policy_<run>.json and one request_<run>.json per run (flat
  names, each within META_CAP). The acknowledgment is the batch's RUNNING state; per-run GPU observations belong
  to the runs and are read back later.
- Readback. Besides the task-level evidence, every run's allowlisted files are read through the no-follow FD
  chain, each under its own cap, gzip-compressed for transport, with the SHA of the original bytes:
  - completion.json, the rescale log, the prefix curve, the failure record;
  - a provenance summary in place of provenance.json: the record-ID lists are replaced by count and SHA per
    role, and the summary is bound to the full file's size and SHA;
  - diagnostics steps.jsonl, diagnostics.jsonl and TRUNCATED.json;
  - per-admission GPU observations and child logs (stdout/stderr, 1 MiB each).
  Checkpoints and snapshots are never returned. When the supervisor's terminal result exists, each returned
  file must equal its pinned size and SHA, and each pinned file must be returned.
raw/output_only behave exactly as in v14.
v16 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): serves only `diag_rerun`
with supervisor v15. Differences from v15:
- launch accepts only `diag_rerun`; its controls are task_spec.json, one policy and one request (the single run);
- the bundle is verified file by file (verify_files) before the task root is written, as before;
- the launch receipt carries `launch_clock_pair` = {monotonic, utc}, read back to back at launch; supervisor v15
  and accept v15 derive the UTC supervised deadline from it;
- the watchdog starts `<bundle>/a4_detached_supervisor_v15.py`;
- round 3: the readback retakes an uncertain marker census (unknown/unreadable rows) up to CENSUS_ROUNDS times,
  CENSUS_RETRY_SECONDS apart, and never within CENSUS_RESERVE_SECONDS of its deadline; the last census is returned;
- readback collects the same files as v15 (a lost acknowledgement is recovered from the returned receipt).
v17 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 2, 3.2, 3.3; design PASS CODEX_REVIEW_ATTEMPT14):
serves only `stage2_batch` with supervisor v16. Differences from v16:
- launch: controls are task_spec.json, optional continuation.json and one policy_<run>.json plus request_<run>.json
  per run (1 to 23 runs, names paired exactly); the watchdog starts `<bundle>/a4_detached_supervisor_v16.py`;
- task-readback (stage 1) returns, per run, only the completion receipt (when present), the per-admission GPU
  observations and child logs, each bound to the supervisor's pins; the other evidence files, the provenance, the
  checkpoint and the recorder snapshot stay on the server as pins (stage 1 never judges gates; design C7);
- new action task-evidence-readback (C7, read-only): for a terminal batch whose result SHA the plan names, returns
  exactly the requested run files, each a path in artifacts v8 RETURNED_PATHS and pinned by the supervisor (size and
  SHA equal), gzip+base64 under its own cap; checkpoints, prefix checkpoints, snapshots and completion.json are never
  returned (D7: snapshot reads need their own approval). It writes nothing, takes no census and changes no state.
Nothing of the diag_rerun roster, time cap or classification is inherited (V10.1 section 2 sharing boundary).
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
import a4_detached_supervisor_v17i as sup
from stabilization_artifacts_v8 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_PROVENANCE_CAP,
                                        FAILURE_RECORD_CAP, HEADS, LOG_PATH, PRODUCTS, PROVENANCE_PATH, RETURNED_PATHS,
                                        STEPS_PATH, DIAG_PATH, TRUNCATED_PATH)
from a4_action_wire_v3 import GPU_OBSERVATION_CAP, canonical, digest, instant, now, timeouts, validate_gpu_observation

WIRE_SCHEMA = "skillformer_a4_detached_transport_v3"
LAUNCH_SCHEMA = "skillformer_a4_detached_launch_v1"
NEVER_STARTED_SCHEMA = "skillformer_a4_detached_never_started_v1"
META_CAP = 64 << 10
CENSUS_ROUNDS = 240  # round 3: readback marker censuses at most (while uncertain; <= ~2 min). Measured on 241:
# 33 of 40 censuses were uncertain, all from processes (of any user) that exited between the /proc listing and
# the owner read; a clear census came in ~1 of 5 tries
CENSUS_RETRY_SECONDS = 0.5  # round 3: pause between readback censuses
CENSUS_RESERVE_SECONDS = 30.0  # round 3: no census retry once less than this (plus one pause) is left
LOG_CAP = 1 << 20
OBSERVATIONS = {"gpu_checks/startup.json": GPU_OBSERVATION_CAP, "gpu_checks/post_load.json": GPU_OBSERVATION_CAP}
CONTROLS = {name: META_CAP for name in ("task_spec.json", "task_policy.json", "training_request.json")}
FAILURE_FILES = {**CONTROLS, **OBSERVATIONS, "stdout.bin": LOG_CAP, "stderr.bin": LOG_CAP}
OLD_FAILURE = re.compile(rb"extraction child failed: [A-Za-z_][A-Za-z0-9_.]*: [^\r\n]+")
OPTIONAL_DROP_ORDER = (LOG_PATH, PROVENANCE_PATH, FAILURE_PATH, CURVE_PATH)  # largest and most redundant first
BATCH = "stage2_batch"
MAX_RUNS = 23
EXTRA_CONTROLS = frozenset({"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"})  # v18f: equal to common v26f EXTRA_CONTROLS (asserted by p2frem T1)
PROVENANCE_RAW_CAP = 64 << 20
RECORDER_CAP = 320 << 20  # the diagnostic recorder's own byte cap: anything it may write can be read back
PROVENANCE_SUMMARY = "training/provenance_summary.json"
BATCH_RUN_FILES = {"training/completion.json": META_CAP}  # v17 stage 1: only the receipt; the rest is C7's
EVIDENCE_CAPS = {CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP, LOG_PATH: 64 << 20,
                 PROVENANCE_PATH: PROVENANCE_RAW_CAP, STEPS_PATH: RECORDER_CAP, DIAG_PATH: RECORDER_CAP,
                 TRUNCATED_PATH: META_CAP}  # exactly artifacts v8 RETURNED_PATHS
EVIDENCE_SCHEMA = "skillformer_s2_evidence_readback_v1"
BATCH_LOG_CAP = 1 << 20
BATCH_STATE_CAP = 8 << 20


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


class PreWriteRefusal(ValueError):
    """v18f: a launch check failed before base.write_files was entered (nothing written, no process started)."""


def batch_controls(files):
    names = set(files) - ({"task_spec.json"} | EXTRA_CONTROLS)  # v18f: every batch-E extra control
    runs = {re.fullmatch(r"(policy|request)_([a-z0-9_]{1,40})\.json", n) for n in names}
    proc.require("task_spec.json" in files and None not in runs, "step-2 batch control names differ")
    ids = {m.group(2) for m in runs}
    proc.require(1 <= len(ids) <= MAX_RUNS and names == {"%s_%s.json" % (k, r) for r in ids for k in ("policy", "request")},
                 "step-2 batch controls are not one policy and one request per run")


def provenance_summary(raw):
    """The provenance with its D0/V0 record-ID lists replaced by count and SHA-256 per role, bound to the full
    file's size and SHA. The full lists (about 9 MB per run) stay on the server; their SHA is in the summary."""
    value = json.loads(raw)
    proc.require(isinstance(value, dict) and raw == canonical(value) and isinstance(value.get("record_ids"), dict),
                 "provenance is not canonical or lacks record IDs")
    # SHA of the compact JSON list without a trailing newline: the same bytes trainer v6 hashes for D0 at step 0
    ids = {role: {"count": len(items), "sha256": digest(json.dumps(items, separators=(",", ":")).encode("utf-8"))}
           for role, items in value["record_ids"].items()}
    body = {key: item for key, item in value.items() if key != "record_ids"}
    return canonical({"schema": "skillformer_a4_provenance_summary_v1", "full_provenance_sha256": digest(raw),
                      "full_provenance_bytes": len(raw), "record_ids": ids, "provenance_without_record_ids": body})


def gz_artifact(raw):
    """Transport form: gzip of the original bytes, with the original size and SHA."""
    import gzip
    packed = gzip.compress(raw, compresslevel=6, mtime=0)
    return {"size_bytes": len(raw), "sha256": digest(raw), "gzip_b64": base64.b64encode(packed).decode("ascii")}


def batch_evidence(root, spec, terminal, deadline):
    """Every run's allowlisted evidence; with a terminal result, bound to the supervisor's per-run pins."""
    runs = {}
    pinned = (terminal or {}).get("task", {}).get("details", {}).get("runs") if terminal else None
    for entry in spec["runs"]:
        run_id = entry["run_id"]
        run_root = root / "runs" / run_id
        rel = "runs/" + run_id + "/"
        files = {}
        if run_root.is_dir():
            for name, cap in BATCH_RUN_FILES.items():
                raw = snapshot(root, rel + name, cap, deadline)
                if raw is not None:
                    files[name] = gz_artifact(raw)
            for child in sorted(p.name for p in run_root.iterdir()):
                if re.fullmatch(r"gpu_checks_a[1-5]", child):
                    for phase in ("startup", "post_load"):
                        raw = snapshot(root, rel + child + "/" + phase + ".json", GPU_OBSERVATION_CAP, deadline)
                        if raw is not None:
                            files[child + "/" + phase + ".json"] = gz_artifact(raw)
                elif re.fullmatch(r"child_a[1-5]_std(out|err)\.bin", child):
                    raw = snapshot(root, rel + child, BATCH_LOG_CAP, deadline)
                    files[child] = gz_artifact(raw if raw is not None else b"")
        if pinned is not None:
            pins = pinned[run_id]
            expected = {**{k: v for k, v in pins["files"].items() if k in BATCH_RUN_FILES}, **pins["gpu_evidence"],
                        **pins["child_logs"]}
            returned = {name: {"size_bytes": item["size_bytes"], "sha256": item["sha256"]} for name, item in files.items()}
            proc.require(returned == expected, "run evidence differs from the supervisor's pins: " + run_id)
        runs[run_id] = files
    return runs


def launch(config, origin, deadline):
    """v18f: any failure before base.write_files is entered becomes a PreWriteRefusal; later failures propagate."""
    progress = {"entered_write": False}
    try:
        return _launch(config, origin, deadline, progress)
    except PreWriteRefusal:
        raise
    except (OSError, ValueError, KeyError, TypeError) as exc:
        if progress["entered_write"]:
            raise
        raise PreWriteRefusal(str(exc) or type(exc).__name__) from exc


def _launch(config, origin, deadline, progress):
    proc.require(config["stage"] == BATCH,
                 "detached launch is limited to the A4 reruns and the diagnostic batch")
    target = config["target"]
    root, bundle = base.own_root(target["remote_root"]), base.own_root(config["bundle_root"])
    proc.require(root != bundle and target["remote_root"].endswith("/" + target["entry"]), "launch root differs")
    budgets = proc.times(origin, timeouts(config["limits"]))
    proc.require((instant(config["cutoff"]) - now()).total_seconds() > budgets["hard"] - time.monotonic(),
                 "server cutoff cannot cover remote hard deadline")
    deadline = min(deadline, budgets["inner"])
    server_started_at = sup.stamp()
    clock_pair = {"monotonic": time.monotonic(), "utc": sup.stamp()}  # one paired sample, read back to back
    verified = base.verify_files(bundle, config["bundle_files"])
    files = base.package(config)
    if config["stage"] == BATCH:
        batch_controls(files)
        proc.require(all(len(data) <= META_CAP for data in files.values()), "detached batch control size differs")
    else:
        proc.require(set(files) == set(CONTROLS) and all(len(data) <= META_CAP for data in files.values()),
                     "detached task controls differ")
    for path in map(Path, config["role_roots"]):
        if str(path.parent.parent) == "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data":  # 241 evo copies (2026-11-12)
            proc.require((path.parent.name, path.name) in (("a4_roles_d0_20261106_v1", "D0"),
                                                           ("a4_roles_v0_20261106_v1", "V0"))
                         and path.resolve() == path, "evo role root or symlink differs")
        else:
            base.own_root(str(path.parent))
        proc.require(path.name in {"D0", "V0"}, "role root differs")
        for name in ("inputs", "targets", "exclusions"):
            base.plain_directory(path / name)
    for text in config["codec_roots"]:
        base.plain_directory(base.own_root(text))
    proc.before(deadline)
    progress["entered_write"] = True  # v18f: from here on a failure is LAUNCH_UNKNOWN
    base.write_files(root, files, config["files"])
    row = {"schema": LAUNCH_SCHEMA, **target, "origin": origin, "attempt": 1,
           "server_started_at": server_started_at, "launch_clock_pair": clock_pair,
           "timeouts": timeouts(config["limits"]),
           "limits": config["limits"], "bundle_root": str(bundle), "stage": config["stage"],
           "files": config["files"], "verified_files": verified, "gpu_memory_cap_mib": config["gpu_memory_cap_mib"]}
    proc.selector(row["marker"])
    raw = canonical(row)
    proc.require(len(raw) <= META_CAP, "launch metadata limit differs")
    proc.atomic_file(root / "launch.json", raw, deadline)
    proc.before(deadline)
    cmd = [base.REMOTE_PYTHON, "-I", "-B", str(bundle / "a4_detached_supervisor_v17i.py"),
           "watchdog", str(root), digest(raw)]
    env = base.child_environment(root)
    env[proc.MARKER] = row["marker"]
    with (root / "watchdog.stdout").open("xb") as out, (root / "watchdog.stderr").open("xb") as err:
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=out, stderr=err, env=env,
                         start_new_session=True, close_fds=True, shell=False)
    return launch_ack(root, target, config["gpu_memory_cap_mib"], deadline, digest(raw),
                      batch=config["stage"] == BATCH)


def launch_ack(root, target, gpu_cap, deadline, launch_sha, *, batch=False):
    while time.monotonic() < deadline:
        state, state_sha = document(root, "state.json", META_CAP, deadline)
        if state is not None and batch:
            bind(state, target)
            if state["status"] == "RUNNING" or state["status"] in sup.TERMINAL | {"CLEANUP_UNVERIFIED"}:
                proc.require(state["status"] != "RUNNING" or state["startup"] is None,
                             "batch RUNNING state carries a single-run startup observation")
                return {"outcome": "LAUNCHED" if state["status"] == "RUNNING" else "LAUNCH_TERMINAL",
                        "state": state, "state_sha256": state_sha, "launch_sha256": launch_sha, "evidence": {}}
        elif state is not None:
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
    batch = not legacy and launch_doc["stage"] == BATCH
    if batch:
        evidence = collect(root, {**{name: META_CAP for name in config["files"]}, "stdout.bin": LOG_CAP,
                                  "stderr.bin": LOG_CAP, "batch/batch_state.json": BATCH_STATE_CAP,
                                  "batch/batch_result.json": BATCH_STATE_CAP}, deadline)
    else:
        evidence = collect(root, FAILURE_FILES, deadline)
    for name, sha in config["files"].items():
        proc.require(name in evidence and evidence[name]["sha256"] == sha, "task control SHA differs: " + name)
    for name in set(OBSERVATIONS) & evidence.keys():
        observation(evidence, name, config["gpu_memory_cap_mib"])
    run_evidence = None
    if batch:
        spec = json.loads(base64.b64decode(evidence["task_spec.json"]["b64"], validate=True))
        bound = terminal if (terminal and state["status"] == "COMPLETE") else None
        if bound is not None:
            proc.require(terminal["task"]["status"] == "BATCH_TERMINAL"
                         and evidence.get("batch/batch_result.json", {}).get("sha256")
                         == terminal["task"]["details"]["batch_result_sha256"], "batch terminal result differs")
        run_evidence = batch_evidence(root, spec, bound, deadline)
    if terminal and state["status"] == "COMPLETE" and not batch:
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
    for _ in range(CENSUS_ROUNDS - 1):  # round 3: an uncertain census is retaken (both COMPLETE and
        # RUNNING_BY_READBACK need a census without unknown/unreadable rows)
        if (census["unknown"] == census["unreadable"] == 0
                or time.monotonic() + CENSUS_RETRY_SECONDS + CENSUS_RESERVE_SECONDS >= deadline):
            break  # certain, or too little time left: the readback never runs into its deadline
        time.sleep(CENSUS_RETRY_SECONDS)
        proc.before(deadline)
        census = proc.scan(selector, deadline, task_session=task_session)
    row = {"outcome": "UNRESOLVED", "census": census, "state": state, "state_sha256": state_sha,
           "watchdog": watchdog, "terminal": terminal, "terminal_sha256": terminal_sha, "evidence": evidence,
           "completion_absent": completion_absent, "launch": launch_doc, "launch_sha256": launch_sha}
    if batch:
        row["run_evidence"] = run_evidence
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


def evidence_readback(config, deadline):
    """C7 (v17): read-only return of requested, supervisor-pinned RETURNED_PATHS files of a terminal batch."""
    target = config["target"]
    root = base.own_root(target["remote_root"])
    base.plain_directory(root)
    launch_doc, launch_sha = document(root, "launch.json", META_CAP, deadline)
    proc.require(launch_doc is not None and launch_doc["stage"] == BATCH and launch_sha == config["launch_sha256"],
                 "evidence readback: launch identity differs")
    bind(launch_doc, target)
    state, _ = document(root, "state.json", META_CAP, deadline)
    proc.require(state is not None and state["status"] == "COMPLETE", "evidence readback needs a COMPLETE batch state")
    bind(state, target)
    terminal, terminal_sha = document(root, "result.json", config["task_return_bytes"], deadline)
    proc.require(terminal is not None and terminal_sha == state["result_sha256"] == config["terminal_sha256"]
                 and terminal["task"]["status"] == "BATCH_TERMINAL", "evidence readback: terminal result differs")
    pinned = terminal["task"]["details"]["runs"]
    request = config["evidence_files"]
    proc.require(isinstance(request, dict) and request and set(request) <= set(pinned), "evidence request rows differ")
    runs, total = {}, 0
    for run_id, names in sorted(request.items()):
        proc.require(isinstance(names, list) and names and len(set(names)) == len(names)
                     and set(names) <= set(RETURNED_PATHS), "evidence request names a path outside RETURNED_PATHS")
        files = {}
        for name in names:
            pin = pinned[run_id]["files"].get(name)
            proc.require(pin is not None and pin["size_bytes"] <= EVIDENCE_CAPS[name],
                         "requested evidence is not pinned or exceeds its cap: %s %s" % (run_id, name))
            raw = snapshot(root, "runs/" + run_id + "/" + name, EVIDENCE_CAPS[name], deadline)
            proc.require(raw is not None and len(raw) == pin["size_bytes"] and digest(raw) == pin["sha256"],
                         "evidence differs from its pin: %s %s" % (run_id, name))
            files[name] = gz_artifact(raw)
            total += len(files[name]["gzip_b64"])
            proc.require(total <= config["return_bytes"], "evidence exceeds the return cap")
        runs[run_id] = files
    return {"outcome": "EVIDENCE_RETURNED", "evidence_schema": EVIDENCE_SCHEMA, "terminal_sha256": terminal_sha,
            "launch_sha256": launch_sha, "run_evidence": runs}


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
    window_ok = remaining > config["transport_seconds"]
    if config["action"] != "task-launch":  # v18f: a launch refuses this inside the proven refusal path
        proc.require(window_ok, "transport authorization window insufficient")
    response = {"schema": WIRE_SCHEMA, "entry": config["entry"], "action": config["action"],
                "plan_sha256": config["plan_sha256"], "target": config["target"],
                "started_at_utc": sup.stamp()}
    exit_code = 0
    if config["action"] == "task-launch":
        try:
            proc.supported()
            proc.require(window_ok, "transport authorization window insufficient")  # v18f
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
            try:
                response.update(launch(config, origin, deadline))
            except PreWriteRefusal as exc:  # v18f: refused before any write; the proof as in the preflight branch
                response.update(outcome="LAUNCH_REFUSED", error=(str(exc) or type(exc).__name__)[:4096])
                exit_code = 2
                try:
                    proof = preflight_nonstart(config["target"], deadline)
                except (OSError, ValueError, KeyError, TypeError):
                    proof = None
                if proof is not None:
                    response["never_started"] = proof
        elif exit_code == 0 and config["action"] == "task-evidence-readback":
            response.update(evidence_readback(config, deadline))
        elif exit_code == 0:
            proc.require(config["action"] == "task-readback", "unsupported detached action")
            response.update(readback(config, deadline))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        response.update(outcome="LAUNCH_UNKNOWN" if config["action"] == "task-launch" else "UNRESOLVED",
                        error=(str(exc) or type(exc).__name__)[:4096])
    if config["action"] == "task-readback" and "run_evidence" not in response and response["outcome"] in {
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
