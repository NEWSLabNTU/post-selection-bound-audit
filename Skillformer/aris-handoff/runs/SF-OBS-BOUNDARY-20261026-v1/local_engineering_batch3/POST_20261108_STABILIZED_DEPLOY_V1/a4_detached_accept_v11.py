"""Verify detached receipts locally without promoting transport success to task success.

v9: stabilized raw/output_only chain. Success returns the prefix curve (decoded under its own cap).
Failure may return the rescale log, prefix curve and failure record; they never establish a product.
Prefix failure evidence that does not validate is kept as raw bytes and marked invalid; it never
changes the certified terminal outcome.
v10 (deployment review 1): the returned rescale log joins the failure-evidence check (bound to the
failure record's log reference and to the progress actually reached).
v11 (deployment re-review): optional failure provenance (complete histories of a finished worker) is
checked separately and reported under prefix_evidence.failure_provenance.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

import a4_action_common_v18 as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v12 as remote
import a4_detached_supervisor_v11 as sup
from a4_detached_training_accept_v6 import returned_gpu_checks, validate_training
from stabilization_artifacts_v3 import (CURVE, CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH,
                                        FAILURE_PROVENANCE_CAP, FAILURE_RECORD_CAP, LOG, LOG_PATH, PROVENANCE_PATH,
                                        validate_failure_provenance, validate_prefix_failure)
from a4_action_wire_v3 import canonical, digest, instant, require, timeouts, validate_gpu_observation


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
                and (item["comm"] is None or isinstance(item["comm"], str)),
                "unknown process stat types differ")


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
    require(ssh_exit == (3 if state["status"] == "GPU_INSUFFICIENT" else 0), "launch exit differs")
    data = decode(value["evidence"], remote.OBSERVATIONS)
    cap = c.task_config(target_plan)[1]["limits"]["gpu_memory_cap_mib"]
    observations = {Path(name).stem: remote.observation(value["evidence"], name, cap)
                    for name in remote.OBSERVATIONS if name in data}
    if outcome == "LAUNCHED":
        require(set(observations) == {"startup"} and observations["startup"] == state["startup"]
                and observations["startup"]["decision"] == "PASS"
                and state["stage"]["session"] == state["supervisor"]["session"], "startup evidence differs")
    if state["status"] == "GPU_INSUFFICIENT":
        require("startup" in observations and list(observations.values())[-1]["decision"] in {"INSUFFICIENT", "UNKNOWN"},
                "GPU refusal observation missing")
    return {"outcome": outcome, "state": state["status"], "state_sha256": value["state_sha256"],
            "launch_sha256": value["launch_sha256"]}, data


def accept_readback(value, target, plan, ssh_exit):
    require(ssh_exit == 0, "readback transport failed")
    outcome = value["outcome"]
    if "census" in value:
        validate_census(value["census"])
    for scan in (value.get("watchdog") or {}).get("scans", []):
        validate_census(scan["census"])
    for scan in (value.get("state") or {}).get("cleanup", []):
        validate_cleanup_scan(scan)
    if outcome == "UNRESOLVED":
        data = decode(value.get("evidence", {}), remote.FAILURE_FILES)
        return {"outcome": outcome}, data
    require(outcome in c.RELEASE_OUTCOMES | {"RUNNING_BY_READBACK"}, "readback outcome differs")
    allowed = dict(remote.FAILURE_FILES)
    if outcome in {"FAILED", "CHILD_HARD_KILLED", "WATCHDOG_KILLED"}:
        allowed.update({LOG_PATH: min(FAILURE_LOG_CAP, plan["limits"]["output_bytes"]),
                        CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP,
                        PROVENANCE_PATH: min(FAILURE_PROVENANCE_CAP, plan["limits"]["output_bytes"])})
    data = decode(value["evidence"], allowed)
    require(all(name in data and digest(data[name]) == item["sha256"]
                for name, item in plan["payload"]["files"].items()), "readback task controls differ")
    request = json.loads(data["training_request.json"])
    cap = request["limits"]["gpu_memory_cap_mib"]
    for name in set(remote.OBSERVATIONS) & data.keys():
        obs = json.loads(data[name])
        require(data[name] == canonical(obs), "noncanonical GPU observation")
        validate_gpu_observation(obs, Path(name).stem, cap)
    empty = validate_census(value["census"])
    if outcome == "RUNNING_BY_READBACK":
        validate_state(value["state"], target)
        require(value["state_sha256"] == digest(canonical(value["state"]))
                and remote.stage_running(value["state"], value["census"]), "readback running claim is unproven")
    else:
        require(empty, "readback terminal process absence unproven")
    if outcome == "FAILED_CONFIRMED_BY_READBACK":
        legacy_failure(value, target, data)
    elif outcome != "RUNNING_BY_READBACK":
        terminal_files = detached_terminal(value, target, plan)
        if outcome == "COMPLETE":
            require(data.get("stderr.bin", b"") == terminal_files.get("stderr.bin", b""),
                    "task success stderr readback differs")
            checks = value["terminal"]["task"]["details"]["gpu_checks_sha256"]
            require(all(name in data and digest(data[name]) == checks[Path(name).stem]
                        for name in remote.OBSERVATIONS), "task success GPU evidence readback differs")
        data.update(terminal_files)
    result = {"outcome": outcome, "diagnostic_observation": request.get("diagnostic_observation", False) is True}
    require(result["diagnostic_observation"] is False, "A4 rerun cannot return diagnostic task evidence")
    if outcome == "FAILED_CONFIRMED_BY_READBACK":
        result["legacy_unknown"] = value["legacy_unknown"]
    if outcome == "COMPLETE":
        result["eligible_for_u"] = not result["diagnostic_observation"]
        result["stage"] = plan["payload"]["stage"]
        result["phase_plan_sha256"] = request["a4_plan_sha256"]
        result["training_evidence_sha256"] = {name: digest(data["training/" + name]) for name in c.TRAINING_FILES}
    if LOG_PATH in data:
        result["gradient_norm_rescaled_log_sha256"] = digest(data[LOG_PATH])
        result["gradient_norm_rescaled_log_status"] = (
            "VERIFIED_COMPLETE" if outcome == "COMPLETE" else "FAILURE_RAW_BYTES")
    if outcome == "COMPLETE":
        result["prefix_curve_sha256"] = digest(data[CURVE_PATH])
    elif CURVE_PATH in data or FAILURE_PATH in data or LOG_PATH in data or PROVENANCE_PATH in data:
        result["prefix_evidence"] = failure_prefix(data, request)
    return result, data


def failure_prefix(data, request):
    """Summarize optional prefix bytes of a failed task; invalid bytes stay raw and are never usable."""
    try:
        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), data.get(LOG_PATH),
                                          request["training"],
                                          request["preregistration_sha256"], request["attempt_id"],
                                          request.get("codec"))
        summary["status"] = "FAILURE_PREFIX_EVIDENCE"
    except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        summary = {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": (str(exc) or type(exc).__name__)[:512],
                   "sha256": {name: digest(data[name]) for name in (CURVE_PATH, FAILURE_PATH, LOG_PATH)
                              if name in data}}
    if PROVENANCE_PATH in data:
        try:
            summary["failure_provenance"] = dict(validate_failure_provenance(
                data[PROVENANCE_PATH], request["training"], request["preregistration_sha256"], request["attempt_id"]),
                status="FAILURE_PROVENANCE_EVIDENCE")
        except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
            summary["failure_provenance"] = {"status": "FAILURE_PROVENANCE_EVIDENCE_INVALID",
                                             "error": (str(exc) or type(exc).__name__)[:512],
                                             "sha256": digest(data[PROVENANCE_PATH])}
    return summary


def legacy_failure(value, target, data):
    require(target["marker"] is None and target["entry"] == c.LEGACY_RAW
            and value["failure_schema"] == sup.FAILURE_SCHEMA and value["terminal"] is None
            and value["state"] is None and value["watchdog"] is None
            and value["completion_absent"] is True, "legacy failure identity differs")
    lines = data.get("stderr.bin", b"").rstrip(b"\r\n").splitlines()
    require(lines and remote.OLD_FAILURE.fullmatch(lines[-1]), "legacy stderr lacks bounded-call failure")
    c.exact(value["legacy_unknown"], {"child_exit", "server_started_at", "server_finished_at",
                                     "child_started_at", "child_finished_at", "verified_files"}, "legacy unknowns")
    require(all(item is None for item in value["legacy_unknown"].values()), "legacy unknowns were fabricated")


def detached_terminal(value, target, plan):
    outcome, watchdog = value["outcome"], value["watchdog"]
    require(target["marker"] is not None and watchdog["schema"] == sup.WATCHDOG_SCHEMA,
            "detached terminal missing watchdog proof")
    remote.bind(watchdog, target)
    launch = value["launch"]
    remote.bind(launch, target)
    require(launch["schema"] == remote.LAUNCH_SCHEMA and launch["remote_root"] == target["remote_root"]
            and value["launch_sha256"] == digest(canonical(launch))
            and launch["stage"] == plan["payload"]["stage"]
            and launch["limits"] == plan["limits"] and launch["timeouts"] == timeouts(plan["limits"])
            and launch["files"] == c.file_shas(plan["payload"]["files"])
            and launch["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]),
            "detached launch receipt does not bind the task")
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
                and remote.watchdog_signaled(watchdog),
                "watchdog failure evidence differs")
        return {}
    state, body = value["state"], value["terminal"]
    validate_state(state, target)
    require(state["status"] == outcome and digest(canonical(state)) == value["state_sha256"]
            and digest(canonical(body)) == value["terminal_sha256"] == state["result_sha256"]
            and proc.same_instance(state["watchdog"], identity)
            and body["schema"] == sup.RESULT_SCHEMA, "detached terminal SHA or identity differs")
    require(body["cleanup"] == state["cleanup"] and body["cleanup"]
            and proc.clear(body["cleanup"][-1]["census"], (state["supervisor"], identity)),
            "supervisor did not prove clearance")
    task = body["task"]
    require(task["schema"] == sync_remote.RESULT_SCHEMA and task["entry"] == target["entry"]
            and task["plan_sha256"] == target["plan_sha256"] and task["remote_root"] == target["remote_root"]
            and task["action"] == "task", "original task envelope identity differs")
    sync_runner.validate_interval(task, plan)
    require(task["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]), "task bundle evidence differs")
    if outcome == "COMPLETE":
        return validate_success(task, plan)
    if outcome == "GPU_INSUFFICIENT":
        require(task["status"] == sync_remote.GPU_STATUS and task["child_exit"] == 3 and task["task_stderr"] is None,
                "GPU refusal status differs")
        observations, _ = returned_gpu_checks(task, plan)
        phase = list(observations)[-1]
        require(observations[phase]["decision"] in {"INSUFFICIENT", "UNKNOWN"}
                and task["details"] == {"status": sync_remote.GPU_STAGE_STATUS, "phase": phase, "retry": False,
                                        "observation": observations[phase]}, "GPU refusal evidence differs")
    else:
        require(body["failure_schema"] == sup.FAILURE_SCHEMA and task["status"] == sync_remote.FAILURE
                and task["task_stderr"] is None and isinstance(task["error"], str) and task["error"],
                "task failure evidence differs")
    return {}


def validate_success(task, plan):
    require(task["status"] == "TASK_COMPLETE" and task["child_exit"] == 0 and task["error"] is None
            and len(canonical(task)) <= plan["limits"]["return_bytes"], "task success envelope differs")
    names = set(c.TRAINING_FILES)
    if LOG in task["artifacts"]:
        names.add(LOG)
    require(isinstance(task["artifacts"], dict) and CURVE in task["artifacts"], "task success lacks the prefix curve")
    products = {name: item for name, item in task["artifacts"].items() if name != CURVE}
    artifacts = sync_runner.decode_artifacts(products, names, plan["limits"]["output_bytes"])
    artifacts[CURVE] = sync_runner.decode_artifacts({CURVE: task["artifacts"][CURVE]}, {CURVE}, CURVE_CAP)[CURVE]
    validate_training(task, plan, artifacts)
    returned = {"training/" + name: raw for name, raw in artifacts.items()}
    if task["task_stderr"] is not None:
        raw = decode({"stderr": task["task_stderr"]}, {"stderr": remote.LOG_CAP})["stderr"]
        require(sync_remote.allowed_task_stderr(raw), "task success stderr is not E2 allowlisted")
        returned["stderr.bin"] = raw
    return returned


def verify_wire(raw, plan, plan_sha, target, target_plan, ssh_exit, *, launch_sha=None):
    value = json.loads(raw)
    require(raw == canonical(value) and value["schema"] == remote.WIRE_SCHEMA
            and value["entry"] == plan["entry"] and value["action"] == plan["action"]
            and value["plan_sha256"] == plan_sha and value["target"] == target,
            "detached return identity differs")
    require(0 <= (instant(value["finished_at_utc"]) - instant(value["started_at_utc"])).total_seconds()
            <= c.transport_seconds(plan), "detached transport interval differs")
    require("diagnostic_evidence" not in value, "A4 rerun cannot return diagnostic evidence")
    if plan["action"] == "task-launch":
        return accept_launch(value, target, ssh_exit, target_plan)
    if launch_sha is not None and value.get("launch") is not None:
        require(value["launch_sha256"] == launch_sha, "readback differs from the original launch acknowledgement")
    return accept_readback(value, target, target_plan, ssh_exit)
