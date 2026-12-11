# -*- coding: utf-8 -*-
"""a4_detached_accept_v17j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen a4_detached_accept_v17i (501d95ac...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

a4_detached_accept_v17i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen a4_detached_accept_v17f (78c881f7...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

a4_detached_accept_v17f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen a4_detached_accept_v17c (a6eeefca..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

a4_detached_accept_v17c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen a4_detached_accept_v17 (62e2b29c..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

a4_detached_accept_v17 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen a4_detached_accept_v16 (d0d6afa8..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: imports common v26, remote v18 and supervisor v17; nothing else.
Predecessor text follows.

Verify the diagnostic batch's detached receipts locally (accept v14, chain v23). Transport success is never
promoted to run success.

Derived from accept v13; the batch is one detached task whose terminal is the scheduler's.
- Launch: LAUNCHED means the batch state RUNNING, with no single-run startup observation (the runs make their own).
  The remaining launch outcomes are as in v13.
- Readback:
  - The census, watchdog and supervisor clearance, launch-receipt binding and terminal-result SHA are checked as
    in v13.
  - The terminal result must be the supervisor v14 batch envelope, holding the scheduler's status and one
    certified class per run with each file's size and SHA.
  - Per run, the returned gzip evidence is decoded under caps and must equal those pins.
  - A COMPLETE run is checked as deeply as a v13 success, using the provenance summary (record-ID lists replaced
    by count and SHA, bound to the full provenance's SHA) and the receipt's checkpoint SHA (the checkpoint stays
    on the server).
  - A FAILED run's evidence is checked by artifacts v6 (trainer6=True); evidence that does not validate is kept
    as raw bytes and marked invalid; it never changes the run's class.
  - Every run with a complete V0 grid is put through the amendment's per-run gates (section 3.4). The
    pre-registered selection is then computed mechanically:
    - a candidate (L or Q) passes only if all six of its runs pass;
    - L is preferred when both pass;
    - when neither passes, nothing is selected.
    The seed-1001 runs of the selected candidate are named as the A4 calibration runs (pre-registered reuse).
- Returned artifacts are saved under short flat names `<run_id>/<name>` (Windows path limit).

v15 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS), chain v24, remote v16,
supervisor v15. Differences from v14:
- the run set is the plan's own (one run of the `diag_rerun` profile), compared exactly across spec, scheduler
  result, terminal envelope and returned evidence; no §3.4 selection is computed (amended_state_v1 does that);
- the terminal interval is checked on monotonic timestamps (round-7/8 items): origin <= server_started_monotonic
  (= the receipt pair's monotonic) <= child_started_monotonic <= child_finished_monotonic
  <= terminal_finished_monotonic <= origin + remote_hard, child duration <= child_hard; UTC fields are reported only;
- the launch receipt must carry `launch_clock_pair`; a readback after a lost acknowledgement authenticates the
  returned receipt by the locked target, marker, plan, file pins, limits, timeouts and bundle pins, and the accepted
  result records its SHA (`launch_sha256`) for exact re-verification;
- run classes include NOT_STARTED_SPAWN_LATE and CLOCK_INCONSISTENT_NOT_SPAWNED; the v14 GPU-observation
  requirement applies to exit-3 admissions only (exit-5 admissions leave none); each run row must carry
  `training_dir_present` and `gpu_checks_dir_present`; the deeper linkage is classify_attempt_v1's (design §4.3).

v16 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 section 3.2, design PASS CODEX_REVIEW_ATTEMPT14): chain s2,
common v25, remote v17, supervisor v16. Stage 1 of the two-stage acceptance. Differences from v15:
- the run set is the approved spec's (1 to 23 runs, calibration serial), compared exactly across spec, scheduler
  result, terminal envelope and returned evidence; the terminal envelope carries batch_status (ALL_RUNS_ENDED or
  PAUSED_AFTER_FAILURE) and the pause record; COMPLETE means supervisory completion only, never run success;
- per run only the completion receipt, GPU observations and child logs are returned and must equal the supervisor's
  pins; a COMPLETE run's receipt must be canonical, schema v3, ACCEPTED_BY_PARENT_SUPERVISOR with exit 0, and bind the
  run's attempt id, request SHA, freeze, the observed checkpoint SHA and the pinned provenance SHA;
- run classes are stage v19's (never-started: NOT_STARTED_GPU/DEADLINE/PAUSED with the scheduler's cause, no training
  directory, refusal-only admissions); each run row carries the checkpoint observation, the prefix listing and the
  pins of every product and recorder file (pins only: stage 1 never judges gates or selection; design C7);
- stage1_summary / stage1_completions build the write-once stage-1 entry (step2_entries_v1) that the gate writes
  before advancing the attempt ledger; a terminal outcome without per-run classes gives UNKNOWN rows (no stage 2).
"""
from __future__ import annotations

import base64
import json
import math
import re
import zlib
from pathlib import Path

import a4_action_common_v26j as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v18i as remote
import a4_detached_supervisor_v17i as sup
from a4_action_wire_v3 import (GPU_OBSERVATION_CAP, GPU_PHASES, canonical, digest, instant, require, timeouts,
                               validate_gpu_observation)

RUN_CAPS = dict(remote.BATCH_RUN_FILES)  # v16 stage 1: only the completion receipt
SHORT = {"training/completion.json": "completion.json"}
BATCH_FILES = {"stdout.bin": remote.LOG_CAP, "stderr.bin": remote.LOG_CAP,
               "batch/batch_state.json": remote.BATCH_STATE_CAP, "batch/batch_result.json": remote.BATCH_STATE_CAP}
NOT_STARTED = set(sup.NOT_STARTED)  # stage v19 never-started statuses
RUN_CLASSES = {"COMPLETE", "FAILED", "UNKNOWN"} | NOT_STARTED


def decode(items, allowed):
    require(isinstance(items, dict) and set(items) <= allowed.keys(), "unapproved evidence file")
    raw = {}
    for name, item in items.items():
        c.exact(item, {"size_bytes", "sha256", "b64"}, "detached evidence pin")
        size = item["size_bytes"]
        require(type(size) is int and 0 <= size <= allowed[name]
                and len(item["b64"]) == 4 * ((size + 2) // 3), "detached evidence cap or encoding differs")
        data = base64.b64decode(item["b64"], validate=True)
        require(len(data) == size and digest(data) == item["sha256"], "detached evidence SHA differs: " + name)
        raw[name] = data
    return raw


def run_caps(name):
    if name in RUN_CAPS:
        return RUN_CAPS[name]
    if re.fullmatch(r"gpu_checks_a[1-5]/(startup|post_load)\.json", name):
        return GPU_OBSERVATION_CAP
    if re.fullmatch(r"child_a[1-5]_std(out|err)\.bin", name):
        return remote.BATCH_LOG_CAP
    return None


def decode_gz(items):
    """gzip evidence: size-limited decompression, original size and SHA."""
    require(isinstance(items, dict), "run evidence differs")
    raw = {}
    for name, item in items.items():
        cap = run_caps(name)
        require(cap is not None, "unapproved run evidence file: " + name)
        c.exact(item, {"size_bytes", "sha256", "gzip_b64"}, "run evidence pin")
        size = item["size_bytes"]
        require(type(size) is int and 0 <= size <= cap, "run evidence cap differs: " + name)
        inflater = zlib.decompressobj(16 + zlib.MAX_WBITS)
        data = inflater.decompress(base64.b64decode(item["gzip_b64"], validate=True), size + 1)
        require(inflater.eof and not inflater.unconsumed_tail and len(data) == size and digest(data) == item["sha256"],
                "run evidence SHA, size or stream differs: " + name)
        raw[name] = data
    return raw


def validate_state(state, target):
    remote.bind(state, target)
    require(state["schema"] == sup.STATE_SCHEMA and type(state["seq"]) is int and state["seq"] >= 1
            and state["watchdog"]["pid"] == state["watchdog"]["session"] == state["supervisor"]["session"],
            "detached state identity differs")
    instant(state["written_at_utc"])


def validate_census(census):
    c.exact(census, {"matches", "unreadable", "unknown", "excluded"}, "process census")
    require(all(type(census[key]) is int and census[key] >= 0 for key in ("unreadable", "unknown"))
            and isinstance(census["matches"], list) and isinstance(census["excluded"], list),
            "process census counters differ")
    for row in census["excluded"]:
        c.exact(row, proc.EXCLUDED_FIELDS, "excluded process stat fields")
        require(type(row["pid"]) is int and row["pid"] > 0 and type(row["ppid"]) is int and row["ppid"] >= 0
                and type(row["starttime"]) is int and row["starttime"] >= 0 and isinstance(row["comm"], str),
                "excluded process stat types differ")
    return proc.clear(census)


def validate_cleanup_scan(row):
    validate_census(row["census"])
    details = row["unknown_details"]
    require(isinstance(details, list) and len(details) <= 128
            and type(row["unknown_details_omitted"]) is int
            and row["unknown_details_omitted"] == row["census"]["unknown"] - len(details)
            and row["unknown_details_omitted"] >= 0, "unknown process count differs")
    for item in details:
        c.exact(item, proc.EXCLUDED_FIELDS, "unknown process stat fields")
        require(all(item[key] is None or type(item[key]) is int and item[key] >= 0
                    for key in ("pid", "ppid", "starttime"))
                and (item["comm"] is None or isinstance(item["comm"], str)), "unknown process stat types differ")


def accept_launch(value, target, ssh_exit, target_plan):
    outcome = value["outcome"]
    require(outcome in {"LAUNCHED", "LAUNCH_TERMINAL", "LAUNCH_UNKNOWN", "LAUNCH_REFUSED"}, "launch outcome differs")
    if outcome == "LAUNCH_REFUSED":
        require(ssh_exit == 2 and isinstance(value["error"], str) and value["error"],
                "refused launch transport code differs")
        result = {"outcome": outcome}
        if "never_started" in value:
            c.exact(value, {"schema", "entry", "action", "plan_sha256", "target", "started_at_utc",
                            "finished_at_utc", "outcome", "error", "never_started"}, "nonstart envelope")
            proof = value["never_started"]
            c.exact(proof, {"schema", "phase", "task_root_absent", "marker_child_spawned"}, "nonstart proof")
            require(proof["schema"] == remote.NEVER_STARTED_SCHEMA and proof["phase"] == "PIDFD_PREFLIGHT"
                    and proof["task_root_absent"] is True and proof["marker_child_spawned"] is False,
                    "preflight never-started evidence differs")
            result["never_started"] = proof
        return result, {}
    require("never_started" not in value, "nonstart proof requires preflight refusal")
    if outcome == "LAUNCH_UNKNOWN":
        require(ssh_exit == 0, "unknown launch transport code differs")
        sha = value.get("launch_sha256")
        require(sha is None or c.valid_sha(sha), "unknown launch SHA differs")
        return {"outcome": outcome, "launch_sha256": sha}, {}
    state = value["state"]
    validate_state(state, target)
    for scan in state.get("cleanup", []):
        validate_cleanup_scan(scan)
    require(value["state_sha256"] == digest(canonical(state)) and c.valid_sha(value["launch_sha256"]),
            "launch state SHA differs")
    require((outcome == "LAUNCHED" and state["status"] == "RUNNING") or (
        outcome == "LAUNCH_TERMINAL" and state["status"] in sup.TERMINAL | {"CLEANUP_UNVERIFIED"}),
        "launch state differs")
    require(ssh_exit == 0 and state["status"] != "GPU_INSUFFICIENT", "batch launch exit or state differs")
    require(value["evidence"] == {}, "batch launch returns no single-run GPU evidence")
    if outcome == "LAUNCHED":
        require(state["startup"] is None and state["stage"]["session"] == state["supervisor"]["session"],
                "batch running state differs")
    return {"outcome": outcome, "state": state["status"], "state_sha256": value["state_sha256"],
            "launch_sha256": value["launch_sha256"]}, {}


def admission_decision(observations):
    """The deciding observation of one admission, by phase (never by dictionary order): post_load when present (its
    startup must then have passed), otherwise startup."""
    if "post_load" in observations:
        require(set(observations) == set(GPU_PHASES) and observations["startup"]["decision"] == "PASS",
                "a post-load observation requires a passing startup observation")
        return observations["post_load"]["decision"]
    require(set(observations) == {"startup"}, "admission observations differ")
    return observations["startup"]["decision"]


def check_returned(run_id, files, pins):
    """The returned files equal the supervisor's records for exactly the stage-1 set (v16: the completion receipt, GPU
    observations and child logs); every other product and recorder file stays on the server as its pin."""
    expected = {**{k: v for k, v in pins["files"].items() if k in RUN_CAPS}, **pins["gpu_evidence"],
                **pins["child_logs"]}
    returned = {name: {"size_bytes": len(raw), "sha256": digest(raw)} for name, raw in files.items()}
    require(returned == expected, "returned evidence differs from the supervisor's records: " + run_id)


def last_admission_gpu(files, cap):
    """GPU observations of each admission; returns (observations by admission, the last admission number)."""
    admissions = {}
    for name, raw in files.items():
        match = re.fullmatch(r"gpu_checks_a([1-5])/(startup|post_load)\.json", name)
        if match:
            obs = json.loads(raw)
            require(raw == canonical(obs), "noncanonical GPU observation")
            admissions.setdefault(int(match.group(1)), {})[match.group(2)] = validate_gpu_observation(
                obs, match.group(2), cap)
    return admissions, (max(admissions) if admissions else None)


def check_observation(run_id, pins, klass):
    """v16: the checkpoint observation equals the run's own checkpoint pin (or its absence); never-started -> None."""
    ckpt, prefix = pins.get("checkpoint"), pins.get("prefix_names")
    if klass in NOT_STARTED:
        require(ckpt is None and prefix is None, "a never-started run carries an observation: " + run_id)
        return
    pin = pins["files"].get("training/checkpoint.pt")
    expected = ({"present": False, "bytes": None, "sha256": None} if pin is None
                else {"present": True, "bytes": pin["size_bytes"], "sha256": pin["sha256"]})
    require(ckpt == expected, "checkpoint observation differs from the run's own pin: " + run_id)
    require(prefix is None or (isinstance(prefix, list) and all(isinstance(n, str) for n in prefix)),
            "prefix listing malformed: " + run_id)


def complete_receipt(run_id, files, pins, request, spec, run_row):
    """A COMPLETE run's receipt binds the attempt, request, freeze, observed checkpoint and pinned provenance."""
    raw = files.get("training/completion.json")
    require(raw is not None, "a COMPLETE run returned no completion receipt: " + run_id)
    completion = json.loads(raw)
    require(raw == canonical(completion)
            and completion["schema"] == "skillformer_training_completion_v3" and completion["contract_id"] == c.CONTRACT
            and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR" and completion["parent_supervision"] == "SUCCESS"
            and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
            and completion["attempt_id"] == request["attempt_id"]
            and completion["request_sha256"] == run_row["request"]["sha256"]
            and completion["freeze_sha256"] == spec["shared"]["freeze"]["sha256"]
            and completion["checkpoint_sha256"] == pins["files"]["training/checkpoint.pt"]["sha256"]
            == pins["checkpoint"]["sha256"]
            and completion["provenance_sha256"] == pins["files"]["training/provenance.json"]["sha256"],
            "completion does not bind the run's attempt, request, checkpoint and provenance: " + run_id)
    return digest(raw)


def accept_runs(value, plan, terminal):
    """Per-run stage-1 classes and pins (no gates, no selection; design C7)."""
    spec, requests, _ = c.task_config(plan)
    pinned = terminal["task"]["details"]["runs"] if terminal is not None else None
    run_ids = {row["run_id"] for row in spec["runs"]}
    require(1 <= len(run_ids) <= sup.MAX_RUNS and isinstance(value.get("run_evidence"), dict)
            and set(value["run_evidence"]) == run_ids, "batch run evidence differs")
    rows, saved = {}, {}
    for run_row in spec["runs"]:
        run_id = run_row["run_id"]
        request = requests[run_id]
        files = decode_gz(value["run_evidence"][run_id])
        for name, raw in files.items():
            saved[run_id + "/" + SHORT.get(name, name.replace("/", "_"))] = raw
        klass = pinned[run_id]["status"] if pinned is not None else None
        require(klass is None or klass in RUN_CLASSES, "run class differs")
        row = {"class": klass, "evidence_sha256": {name: digest(raw) for name, raw in files.items()}}
        if pinned is not None:
            pins = pinned[run_id]
            check_returned(run_id, files, pins)
            present = pins.get("gpu_checks_dir_present")
            require(type(pins.get("training_dir_present")) is bool and isinstance(present, dict)
                    and all(type(v) is bool and k.isdigit() for k, v in present.items()),
                    "run directory attestations differ: " + run_id)
            check_observation(run_id, pins, klass)
            require((pins.get("not_started_cause") is not None) == (klass in NOT_STARTED),
                    "not_started_cause only for never-started runs: " + run_id)
            row.update(checkpoint=pins["checkpoint"], prefix_names=pins["prefix_names"],
                       not_started_cause=pins["not_started_cause"],
                       pins={name: {"bytes": p["size_bytes"], "sha256": p["sha256"], "truncated": False}
                             for name, p in pins["files"].items()},
                       completion_sha256=None)
        cap = request["limits"]["gpu_memory_cap_mib"]
        if klass == "COMPLETE":
            row["completion_sha256"] = complete_receipt(run_id, files, pinned[run_id], request, spec, run_row)
        elif klass in NOT_STARTED:
            require(pinned[run_id]["training_dir_present"] is False,
                    "not-started run without the training/ absence attestation: " + run_id)
            admissions, _ = last_admission_gpu(files, cap)
            require(not any(name.startswith("training/") for name in files)
                    and all(admission_decision(obs) in {"INSUFFICIENT", "UNKNOWN"} for obs in admissions.values())
                    and (klass != "NOT_STARTED_GPU" or admissions), "not-started run evidence differs: " + run_id)
        rows[run_id] = row
    return rows, saved, None


def stage1_summary(verified, target_plan, entry):
    """The write-once stage-1 summary (step2_entries_v1.SCHEMA_STAGE1) of a reconciled terminal readback."""
    import step2_entries_v1 as E
    spec, requests, _ = c.task_config(target_plan)
    files = target_plan["payload"]["files"]
    plan_sha = next(iter(requests.values()))["e_plan"]["sha256"]
    complete = verified["outcome"] == "COMPLETE"
    runs = {}
    for run_row in spec["runs"]:
        rid = run_row["run_id"]
        base = {"attempt_id": requests[rid]["attempt_id"], "request_sha256": files["request_%s.json" % rid]["sha256"]}
        if complete:
            row = verified["runs"][rid]
            runs[rid] = dict(base, status=row["class"], not_started_cause=row["not_started_cause"],
                             checkpoint=row["checkpoint"], prefix_names=row["prefix_names"],
                             completion_sha256=row["completion_sha256"], pins=row["pins"])
        else:  # a terminal batch without per-run classes: every run UNKNOWN (OPEN, blocks; reported)
            runs[rid] = dict(base, status="UNKNOWN", not_started_cause=None, checkpoint=None, prefix_names=None,
                             completion_sha256=None, pins={})
    summary = {"schema": E.SCHEMA_STAGE1, "entry": entry, "batch_entry": target_plan["entry"], "plan_sha256": plan_sha,
               "batch_status": verified.get("batch_status") or "ALL_RUNS_ENDED", "runs": runs}
    return E.check_stage1(summary)


def stage1_completions(record, verified):
    """{run_id: completion bytes} saved by the runner for COMPLETE runs (equal to the recorded SHA)."""
    out = {}
    if verified["outcome"] != "COMPLETE":
        return out
    for rid, row in verified["runs"].items():
        if row.get("completion_sha256") is not None:
            raw = (Path(record) / "RETURNED" / rid / "completion.json").read_bytes()
            require(digest(raw) == row["completion_sha256"], "saved completion receipt differs: " + rid)
            out[rid] = raw
    return out


def detached_terminal(value, target, plan):
    outcome, watchdog = value["outcome"], value["watchdog"]
    require(target["marker"] is not None and watchdog["schema"] == sup.WATCHDOG_SCHEMA,
            "detached terminal missing watchdog proof")
    remote.bind(watchdog, target)
    launch = value["launch"]
    remote.bind(launch, target)
    require(launch["schema"] == remote.LAUNCH_SCHEMA and launch["remote_root"] == target["remote_root"]
            and value["launch_sha256"] == digest(canonical(launch)) and launch["stage"] == c.STAGE
            and launch["limits"] == plan["limits"] and launch["timeouts"] == timeouts(plan["limits"])
            and launch["files"] == c.file_shas(plan["payload"]["files"])
            and launch["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]),
            "detached launch receipt does not bind the batch")
    pair = launch.get("launch_clock_pair")
    require(isinstance(pair, dict) and set(pair) == {"monotonic", "utc"} and isinstance(pair["monotonic"], float)
            and launch["origin"] <= pair["monotonic"], "launch clock pair differs")
    instant(pair["utc"])
    caps = {request["limits"]["gpu_memory_cap_mib"] for request in c.task_config(plan)[1].values()}
    require(len(caps) == 1 and launch.get("gpu_memory_cap_mib") == next(iter(caps))
            and type(launch.get("gpu_memory_cap_mib")) is int
            and launch.get("bundle_root") == plan["payload"]["bundle"]["root"],
            "detached launch receipt GPU cap or bundle root differs from the launch plan")
    deadlines = proc.times(launch["origin"], launch["timeouts"])
    require(launch["origin"] <= watchdog["written_monotonic"] < deadlines["hard"],
            "watchdog evidence is outside the original budget")
    status = watchdog["status"]
    require(status in {"CLEARED", "NOT_NEEDED"} and watchdog["scans"], "watchdog clear evidence differs")
    proof = watchdog["scans"][-1]["census"]
    validate_census(proof)
    identity = watchdog["watchdog"]
    require(proc.clear(proof, (identity,)) and identity["pid"] == identity["session"],
            "watchdog census did not prove clearance")
    if outcome == "WATCHDOG_KILLED":
        require(status == "CLEARED" and value["terminal"] is None and value["failure_schema"] == sup.FAILURE_SCHEMA
                and remote.watchdog_signaled(watchdog), "watchdog failure evidence differs")
        return None
    state, body = value["state"], value["terminal"]
    validate_state(state, target)
    require(state["status"] == outcome and digest(canonical(state)) == value["state_sha256"]
            and digest(canonical(body)) == value["terminal_sha256"] == state["result_sha256"]
            and proc.same_instance(state["watchdog"], identity) and body["schema"] == sup.RESULT_SCHEMA,
            "detached terminal SHA or identity differs")
    require(body["cleanup"] == state["cleanup"] and body["cleanup"]
            and proc.clear(body["cleanup"][-1]["census"], (state["supervisor"], identity)),
            "supervisor did not prove clearance")
    task = body["task"]
    require(task["schema"] == sync_remote.RESULT_SCHEMA and task["entry"] == target["entry"]
            and task["plan_sha256"] == target["plan_sha256"] and task["remote_root"] == target["remote_root"]
            and task["action"] == "task", "original task envelope identity differs")
    validate_interval_monotonic(task, launch, plan)
    require(task["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]), "task bundle evidence differs")
    if outcome == "COMPLETE":
        details = task["details"]
        require(task["status"] == "BATCH_TERMINAL" and task["child_exit"] == 0 and task["error"] is None
                and task["artifacts"] == {} and task["task_stderr"] is None
                and set(details) == {"scheduler", "batch_status", "pause", "batch_result_sha256", "batch_state_sha256",
                                     "runs"}
                and details["scheduler"]["status"] == "BATCH_SCHEDULER_COMPLETE"
                and details["batch_status"] in sup.BATCH_STATUSES
                and details["scheduler"]["batch_status"] == details["batch_status"]
                and set(details["runs"]) == {row["run_id"] for row in c.task_config(plan)[0]["runs"]}
                and all(row["status"] in RUN_CLASSES for row in details["runs"].values()),
                "batch terminal envelope differs")
        return body
    require(outcome != "GPU_INSUFFICIENT", "a batch never ends GPU_INSUFFICIENT as a whole")
    require(body["failure_schema"] == sup.FAILURE_SCHEMA and task["status"] == sync_remote.FAILURE
            and task["task_stderr"] is None and isinstance(task["error"], str) and task["error"],
            "batch failure evidence differs")
    return None


def validate_interval_monotonic(task, launch, plan):
    """v7's UTC interval bounds, in the monotonic domain (design v10.1 §7)."""
    budget = timeouts(plan["limits"])
    names = ("server_started_monotonic", "child_started_monotonic", "child_finished_monotonic",
             "terminal_finished_monotonic")
    values = [task.get(name) for name in names]
    require(all(type(v) is float and math.isfinite(v) for v in values), "monotonic timing fields differ")
    s0, c0, c1, t1 = values
    require(s0 == launch["launch_clock_pair"]["monotonic"]
            and launch["origin"] <= s0 <= c0 <= c1 <= t1 <= launch["origin"] + budget["remote_hard"]
            and c1 - c0 <= budget["child_hard"], "remote task monotonic interval differs")
    for name in ("server_started_at", "server_finished_at", "child_started_at", "child_finished_at"):
        if task.get(name) is not None:
            instant(task[name])  # reported only


def accept_readback(value, target, plan, ssh_exit):
    require(ssh_exit == 0, "readback transport failed")
    outcome = value["outcome"]
    if "census" in value:
        validate_census(value["census"])
    for scan in (value.get("watchdog") or {}).get("scans", []):
        validate_census(scan["census"])
    for scan in (value.get("state") or {}).get("cleanup", []):
        validate_cleanup_scan(scan)
    allowed = dict(BATCH_FILES, **{name: 64 << 10 for name in plan["payload"]["files"]})
    if outcome == "UNRESOLVED":
        return {"outcome": outcome}, decode(value.get("evidence", {}), allowed)
    require(outcome in c.RELEASE_OUTCOMES | {"RUNNING_BY_READBACK"}, "readback outcome differs")
    data = decode(value["evidence"], allowed)
    require(all(name in data and digest(data[name]) == item["sha256"]
                for name, item in plan["payload"]["files"].items()), "readback batch controls differ")
    empty = validate_census(value["census"])
    if outcome == "RUNNING_BY_READBACK":
        validate_state(value["state"], target)
        require(value["state_sha256"] == digest(canonical(value["state"]))
                and remote.stage_running(value["state"], value["census"]), "readback running claim is unproven")
        return {"outcome": outcome}, data
    require(empty, "readback terminal process absence unproven")
    require(outcome != "FAILED_CONFIRMED_BY_READBACK", "the batch has no legacy attempt")
    terminal = detached_terminal(value, target, plan)
    if terminal is not None:
        require(digest(data["batch/batch_result.json"]) == terminal["task"]["details"]["batch_result_sha256"]
                and digest(data["batch/batch_state.json"]) == terminal["task"]["details"]["batch_state_sha256"],
                "batch scheduler files differ from the terminal")
    rows, saved, chosen = accept_runs(value, plan, terminal)
    data.update(saved)
    result = {"outcome": outcome, "runs": rows, "launch_sha256": value.get("launch_sha256"),
              "terminal_sha256": value.get("terminal_sha256"),
              "batch_status": None if terminal is None else terminal["task"]["details"]["batch_status"]}
    return result, data


def verify_wire(raw, plan, plan_sha, target, target_plan, ssh_exit, *, launch_sha=None):
    value = json.loads(raw)
    require(raw == canonical(value) and value["schema"] == remote.WIRE_SCHEMA
            and value["entry"] == plan["entry"] and value["action"] == plan["action"]
            and value["plan_sha256"] == plan_sha and value["target"] == target, "detached return identity differs")
    require(0 <= (instant(value["finished_at_utc"]) - instant(value["started_at_utc"])).total_seconds()
            <= c.transport_seconds(plan), "detached transport interval differs")
    if plan["action"] == "task-launch":
        return accept_launch(value, target, ssh_exit, target_plan)
    if launch_sha is not None and value.get("launch") is not None:
        require(value["launch_sha256"] == launch_sha, "readback differs from the original launch acknowledgement")
    return accept_readback(value, target, target_plan, ssh_exit)
