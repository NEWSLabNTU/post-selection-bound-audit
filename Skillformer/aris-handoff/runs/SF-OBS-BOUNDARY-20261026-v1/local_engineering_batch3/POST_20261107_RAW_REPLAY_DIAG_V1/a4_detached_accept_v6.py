"""Verify detached receipts locally without promoting transport success to task success."""
from __future__ import annotations

import base64
import json
from pathlib import Path

import a4_action_common_v13 as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v6 as remote
import a4_detached_supervisor_v5 as sup
from a4_detached_training_accept_v1 import returned_gpu_checks
from raw_replay_scope_v2 import CAP, FILES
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
        validate_census(scan["census"])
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
        validate_census(scan["census"])
    if outcome == "UNRESOLVED":
        data = decode(value.get("evidence", {}), remote.FAILURE_FILES)
        return {"outcome": outcome}, data
    require(outcome in c.RELEASE_OUTCOMES | {"RUNNING_BY_READBACK"}, "readback outcome differs")
    data = decode(value["evidence"], remote.FAILURE_FILES)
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
    if outcome == "FAILED_CONFIRMED_BY_READBACK":
        result["legacy_unknown"] = value["legacy_unknown"]
    if outcome == "COMPLETE":
        result["eligible_for_u"] = False
        result["replay_only"] = True
        result["stage"] = plan["payload"]["stage"]
        result["phase_plan_sha256"] = request["a4_plan_sha256"]
    return result, data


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
    require(task["status"] == "REPLAY_COMPLETE" and task["child_exit"] == 0 and task["error"] is None
            and task["artifacts"] == {}
            and len(canonical(task)) <= plan["limits"]["return_bytes"], "task success envelope differs")
    details = task["details"]
    c.exact(details, {"status", "gpu_checks_sha256", "replay_sha256"}, "replay completion details")
    require(details["status"] == "REPLAY_COMPLETE" and set(details["replay_sha256"]) == set(FILES)
            and all(c.valid_sha(sha) for sha in details["replay_sha256"].values())
            and set(details["gpu_checks_sha256"]) == {"startup", "post_load"},
            "replay completion pins differ")
    returned = {}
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
    if plan["action"] == "task-launch":
        require("diagnostic_evidence" not in value, "launch cannot return diagnostic evidence")
        return accept_launch(value, target, ssh_exit, target_plan)
    if launch_sha is not None and value.get("launch") is not None:
        require(value["launch_sha256"] == launch_sha, "readback differs from the original launch acknowledgement")
    result, artifacts = accept_readback(value, target, target_plan, ssh_exit)
    if "diagnostic_evidence" in value:
        require(target["marker"] is not None and c.diagnostic_task(target_plan),
                "diagnostic evidence is outside this task scope")
        diagnostic = decode(value["diagnostic_evidence"], FILES)
        require(sum(map(len, diagnostic.values())) <= CAP, "combined replay evidence exceeds cap")
        if result["outcome"] == "COMPLETE":
            pins = value["terminal"]["task"]["details"]["replay_sha256"]
            require(all(digest(raw) == pins[name] for name, raw in diagnostic.items()),
                    "readback differs from replay completion pins")
        if "replay/diag.json" in diagnostic:
            report = json.loads(diagnostic["replay/diag.json"])
            require(report["schema"] == "skillformer_raw_replay_diag_v2" and report["diagnostic_only"] is True
                    and report["eligible_for_u"] is False and report["unlocks_output_only"] is False
                    and report["retry"] is False and report["reproduction"] in {
                        "REPRODUCED", "PARTIAL", "NOT_REPRODUCED", "INCOMPLETE"}, "replay report isolation differs")
        artifacts.update(diagnostic)
    return result, artifacts
