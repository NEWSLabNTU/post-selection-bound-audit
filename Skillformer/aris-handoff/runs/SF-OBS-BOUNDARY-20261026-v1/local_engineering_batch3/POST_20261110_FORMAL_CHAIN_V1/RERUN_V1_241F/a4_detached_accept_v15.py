# -*- coding: utf-8 -*-
"""Verify the diagnostic batch's detached receipts locally (accept v14, chain v23). Transport success is never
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
"""
from __future__ import annotations

import base64
import json
import math
import re
import zlib
from pathlib import Path

import a4_action_common_v24 as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v16 as remote
import a4_detached_supervisor_v15 as sup
from formal_s6_diag_record_v1 import diagnostic_gates
from stabilization_artifacts_v6 import (CURVE, HEADS, LOG, validate_curve, validate_log, validate_prefix_failure,
                                        validate_prefix_success)
from a4_action_wire_v3 import (GPU_OBSERVATION_CAP, GPU_PHASES, canonical, digest, instant, require, timeouts,
                               validate_gpu_observation)

SUMMARY_CAP = 32 << 20
RUN_CAPS = {**remote.BATCH_RUN_FILES, remote.PROVENANCE_SUMMARY: SUMMARY_CAP}
require(all(RUN_CAPS["training/diagnostics/" + name] >= c.DIAGNOSTIC_BLOCK["recorder_byte_cap"]
            for name in ("steps.jsonl", "diagnostics.jsonl")), "readback caps must cover the recorder cap")
SHORT = {"training/completion.json": "completion.json", "training/gradient_norm_rescaled.jsonl": LOG,
         "training/prefix/prefix_curve.json": "prefix_curve.json",
         "training/prefix/failure_record.json": "failure_record.json",
         "training/diagnostics/steps.jsonl": "steps.jsonl", "training/diagnostics/diagnostics.jsonl": "diagnostics.jsonl",
         "training/diagnostics/TRUNCATED.json": "TRUNCATED.json", remote.PROVENANCE_SUMMARY: "provenance_summary.json"}
BATCH_FILES = {"stdout.bin": remote.LOG_CAP, "stderr.bin": remote.LOG_CAP,
               "batch/batch_state.json": remote.BATCH_STATE_CAP, "batch/batch_result.json": remote.BATCH_STATE_CAP}
NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}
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
    """The returned files equal the supervisor's existing records (checkpoint and full provenance stay on the server;
    the provenance summary is bound to the pinned provenance by complete_run)."""
    expected = {**pins["files"], **pins["gpu_evidence"], **pins["child_logs"]}
    expected.pop("training/checkpoint.pt", None)
    provenance = expected.pop("training/provenance.json", None)
    returned = {name: {"size_bytes": len(raw), "sha256": digest(raw)} for name, raw in files.items()
                if name != remote.PROVENANCE_SUMMARY}
    require(returned == expected, "returned evidence differs from the supervisor's records: " + run_id)
    require((provenance is None) == (remote.PROVENANCE_SUMMARY not in files),
            "provenance summary present without a pinned provenance, or missing: " + run_id)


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


def complete_run(run_id, files, pins, request, spec, run_row):
    """A COMPLETE run, checked as deeply as a v13 success without its checkpoint bytes."""
    completion = json.loads(files["training/completion.json"])
    summary = json.loads(files[remote.PROVENANCE_SUMMARY])
    body = summary["provenance_without_record_ids"]
    checkpoint_sha = pins["files"]["training/checkpoint.pt"]["sha256"]
    require(files["training/completion.json"] == canonical(completion)
            and completion["schema"] == "skillformer_training_completion_v3" and completion["contract_id"] == c.CONTRACT
            and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR" and completion["parent_supervision"] == "SUCCESS"
            and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
            and completion["attempt_id"] == request["attempt_id"]
            and completion["request_sha256"] == run_row["request"]["sha256"]
            and completion["freeze_sha256"] == spec["shared"]["freeze"]["sha256"]
            and completion["checkpoint_sha256"] == checkpoint_sha
            and completion["provenance_sha256"] == pins["files"]["training/provenance.json"]["sha256"]
            == summary["full_provenance_sha256"], "completion does not bind the run's checkpoint and provenance")
    controls = dict({k: v["sha256"] for k, v in spec["shared"].items()},
                    policy=run_row["policy"]["sha256"], request=run_row["request"]["sha256"])
    require(summary["schema"] == "skillformer_a4_provenance_summary_v1"
            and summary["full_provenance_bytes"] == pins["files"]["training/provenance.json"]["size_bytes"]
            and set(summary["record_ids"]) == {"D0", "V0"}
            and body["schema"] == "skillformer_training_provenance_v3" and body["status"] == "PENDING_PARENT_ACCEPTANCE"
            and body["authorization_key"] == "calibration_pilot"
            and all(body[key] == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and body["input_control_sha256"] == controls and body["training_request"] == request["training"]
            and body["code_sha256"] == request["training_code_sha256"] and body["R03_code_sha256"] == request["code_sha256"]
            and body["model_sources"] == request["model_sources"]
            and body["data_sha256"] == {role: {kind: pin["sha256"] for kind, pin in group.items()}
                                        for role, group in request["data_artifacts"].items()},
            "run provenance/data/code binding differs: " + run_id)
    cap = request["limits"]["gpu_memory_cap_mib"]
    admissions, last = last_admission_gpu(files, cap)
    require(last is not None and set(admissions[last]) == set(GPU_PHASES)
            and all(obs["decision"] == "PASS" for obs in admissions[last].values())
            and body["gpu_checks"] == admissions[last] and body["gpu_memory_cap_mib"] == cap
            and type(body["peak_allocated_bytes"]) is int and type(body["peak_reserved_bytes"]) is int
            and 0 <= body["peak_allocated_bytes"] <= body["peak_reserved_bytes"] <= cap * (1 << 20)
            and body["shared_resource_timing"] is True, "run GPU evidence differs: " + run_id)
    stage = {head: name for name, head in HEADS.items()}[request["training"]["head"]]
    validate_log(body, files.get("training/gradient_norm_rescaled.jsonl"))
    validate_curve(body["result"], request["training"], stage)
    require(body["input_control_sha256"]["preregistration"] == c.PREREG_SHA, "run preregistration differs")
    validate_prefix_success(body, files.get("training/prefix/prefix_curve.json"), checkpoint_sha, c.PREREG_SHA)
    return body["result"], admissions


def diagnostics_check(run_id, files, result_like, summary_ids, *, complete=False, request=None):
    """The diagnostic files of a run: step rows, step-0 row with the D0 order SHA, validations.

    For a COMPLETE run the records are mandatory: no recorder truncation, exactly `actual_updates` step rows with a
    32-index batch each, and a step-0 row that matches the result (update 0, V0 ADE, variant, attention).
    """
    steps_raw = files.get("training/diagnostics/steps.jsonl", b"")
    diag_raw = files.get("training/diagnostics/diagnostics.jsonl", b"")
    steps = [json.loads(line) for line in steps_raw.splitlines() if line.strip()]
    diags = [json.loads(line) for line in diag_raw.splitlines() if line.strip()]
    require([row["update"] for row in steps] == list(range(1, len(steps) + 1)), "step rows are not consecutive: " + run_id)
    require(diags and diags[0]["kind"] == "step0_V0", "step-0 row missing: " + run_id)
    step0 = diags[0]
    if complete:
        variant = request["training"]["diagnostic_variant"]
        require("training/diagnostics/TRUNCATED.json" not in files, "recorder truncated a complete run: " + run_id)
        require(len(steps) == result_like["actual_updates"]
                and all(isinstance(row.get("batch"), list) and len(row["batch"]) == 32
                        and all(type(i) is int and i >= 0 for i in row["batch"]) for row in steps),
                "step rows do not cover every update with its batch: " + run_id)
        require(step0["update"] == 0 and step0["V0_ADE"] == result_like["step0_V0_ADE"]
                and step0["variant"] == result_like["diagnostic_variant"] == variant
                and step0["attention"] == result_like["attention"], "step-0 row differs from the result: " + run_id)
    if summary_ids is not None:
        require(step0["d0_record_ids"] == summary_ids["D0"], "D0 record order differs from the provenance: " + run_id)
    validations = [{"update": row["update"], "V0_ADE": row["V0_ADE"]} for row in diags if row["kind"] == "validation"]
    if result_like is not None:
        require(validations == result_like["validations"], "diagnostic validations differ from the result: " + run_id)
    return step0, validations, steps


def failure_evidence(files, request):
    names = ("training/prefix/prefix_curve.json", "training/prefix/failure_record.json",
             "training/gradient_norm_rescaled.jsonl")
    try:
        summary = validate_prefix_failure(files.get(names[0]), files.get(names[1]), files.get(names[2]),
                                          request["training"], request["preregistration_sha256"],
                                          request["attempt_id"], request.get("codec"), trainer6=True)
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, StopIteration) as exc:
        return {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": (str(exc) or type(exc).__name__)[:512],
                "sha256": {name: digest(files[name]) for name in names if name in files}}
    return dict(summary, status="FAILURE_PREFIX_EVIDENCE")


def accept_runs(value, plan, terminal):
    """Per-run classes, evidence checks, gates and the pre-registered selection."""
    spec, requests, _ = c.task_config(plan)
    pinned = terminal["task"]["details"]["runs"] if terminal is not None else None
    run_ids = {row["run_id"] for row in spec["runs"]}
    require(len(run_ids) == 1 and isinstance(value.get("run_evidence"), dict) and set(value["run_evidence"]) == run_ids,
            "batch run evidence differs")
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
            check_returned(run_id, files, pinned[run_id])
            present = pinned[run_id].get("gpu_checks_dir_present")
            require(type(pinned[run_id].get("training_dir_present")) is bool and isinstance(present, dict)
                    and all(type(v) is bool and k.isdigit() for k, v in present.items()),
                    "run directory attestations differ: " + run_id)
        cap = request["limits"]["gpu_memory_cap_mib"]
        if klass == "COMPLETE":
            result, _ = complete_run(run_id, files, pinned[run_id], request, spec, run_row)
            try:
                step0, validations, _ = diagnostics_check(
                    run_id, files, result, json.loads(files[remote.PROVENANCE_SUMMARY])["record_ids"],
                    complete=True, request=request)
            except (ValueError, KeyError, TypeError, IndexError) as exc:  # evidence failure: the run cannot pass
                row["evidence_failure"] = (str(exc) or type(exc).__name__)[:512]
            else:
                row["gate"] = diagnostic_gates(step0["V0_ADE"], validations, result["actual_updates"], c.UPDATES,
                                               result["gradient_norm_rescaled_count"], 0, True)
                row["validations"] = validations
        elif klass == "FAILED" or (klass is None and "training/prefix/failure_record.json" in files):
            row["prefix_evidence"] = failure_evidence(files, request)
            if "training/diagnostics/diagnostics.jsonl" in files:
                try:
                    step0, validations, steps = diagnostics_check(run_id, files, None, None)
                    row["gate"] = diagnostic_gates(step0["V0_ADE"], validations, len(steps), c.UPDATES, None, None,
                                                   False)
                except (ValueError, KeyError, TypeError, IndexError) as exc:
                    row["diagnostics_invalid"] = (str(exc) or type(exc).__name__)[:512]
        elif klass in NOT_STARTED:
            require(pinned[run_id]["training_dir_present"] is False,
                    "not-started run without the training/ absence attestation: " + run_id)
            admissions, _ = last_admission_gpu(files, cap)
            require(not any(name.startswith("training/") for name in files)
                    and all(admission_decision(obs) in {"INSUFFICIENT", "UNKNOWN"} for obs in admissions.values())
                    and (klass != "NOT_STARTED_GPU" or admissions), "not-started run evidence differs: " + run_id)
        rows[run_id] = row
    return rows, saved, None  # no §3.4 selection for diag_rerun: amended_state_v1 computes it


def selection(rows):
    """Amendment section 3.4: all six runs of a candidate must pass; L preferred; nothing chosen otherwise."""
    passed = {}
    for variant in ("L", "Q", "B"):
        ids = [r for r, (v, _, _) in c.RUN_GRID.items() if v == variant]
        passed[variant] = all(rows[r].get("gate", {}).get("pass") is True for r in ids)
    chosen = "L" if passed["L"] else ("Q" if passed["Q"] else None)
    a4 = None
    if chosen is not None:
        a4 = {head: next(r for r, (v, h, s) in c.RUN_GRID.items() if v == chosen and h == head and s == 1001)
              for head in ("raw_waypoint", "output_only_frozen_D")}
    return {"candidates_passed": passed, "selected": chosen, "a4_calibration_runs": a4,
            "rule": "all six runs of a candidate pass both gates; L preferred when both pass; none otherwise"}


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
                and set(details) == {"scheduler", "batch_result_sha256", "batch_state_sha256", "runs"}
                and details["scheduler"]["status"] == "BATCH_SCHEDULER_COMPLETE"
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
    result = {"outcome": outcome, "diagnostic_observation": True, "eligible_for_u": False,
              "runs": rows, "selection": None, "launch_sha256": value.get("launch_sha256")}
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
