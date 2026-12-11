"""One separately approved second readback for the unresolved formal raw rerun."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v14 as c
import a4_action_runner_v14 as v14
from a4_action_wire_v3 import canonical, digest, new_file, now, read_file, require, transport_once

ENTRY = "a4_raw_readback_20261107_v1"
ACTION = "task-readback"
ATTEMPT = 2
DRIVER = Path(__file__).resolve()
FIRST_PLAN = {"path": str(HERE / "RAW_RERUN_READBACK_BINDING_V1/READBACK_FINAL_V1.json"),
              "sha256": "615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489"}
FIRST_ACCEPTANCE = {"path": str(HERE / "RAW_RERUN_READBACK_EXECUTION_V1/ACCEPTANCE_V1.json"),
                    "sha256": "8e9eab38a13db1c14feafc91eb63c2b5f4aca408a20032fcdbbbdc1bb35a294c"}
TARGET_MARKER = "a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b"
LAUNCH_SHA = "6c041a5c692f11eee81ba1439e816b1eddae50232852fe3948db34234f580f08"
AUDIT_SCHEMA = "skillformer_a4_readback_attempt2_gate_audit_v2"
POPEN = subprocess.Popen


def pin(path, sha):
    require(path is not None and c.valid_sha(sha), "missing exact document pin")
    return {"path": str(Path(path).resolve()), "sha256": sha}


def plan_for_attempt2():
    first = c.load_plan(FIRST_PLAN)
    require(first["entry"] == ENTRY and first["action"] == ACTION, "ATTEMPT1 plan identity differs")
    return dict(first, attempt_number=ATTEMPT, prior_attempt_acceptance=FIRST_ACCEPTANCE,
                chain_sha256={**first["chain_sha256"], DRIVER.name: c.sha(DRIVER)})


def load_plan(plan_pin, *, closing=False):
    plan = c.json_pin(plan_pin)
    if closing:
        # Close needs the audited plan identity, even if supporting files or
        # time-sensitive preflight evidence are no longer available.
        require(plan.get("entry") == ENTRY and plan.get("action") == ACTION
                and plan.get("attempt_number") == ATTEMPT and plan.get("prior_attempt_acceptance") == FIRST_ACCEPTANCE,
                "ATTEMPT2 close plan identity differs")
        return plan
    require(canonical(plan) == canonical(plan_for_attempt2()), "ATTEMPT2 plan exceeds the allowed changes")
    return plan


def record_path(plan_pin, policy_path):
    if policy_path == c.LIVE_POLICY.resolve():
        root = HERE
    else:
        root = Path(plan_pin["path"]).parent
        require(root.is_relative_to(HERE / "test-evidence"), "policy copies use only test-evidence")
    return root / "A4_ACTIONS" / ENTRY / "ATTEMPT2"


def locked(row):
    return row.get("execution_forbidden") is True and not any(
        value is True for key, value in row.items() if key.endswith("_authorized"))


def target_for(policy, plan):
    target, marker = c.readback_target(policy, plan)
    row = policy[target["entry"]]
    require(marker == TARGET_MARKER and row["remote_occupancy"] == "LAUNCHED"
            and row["launch_result"]["launch_sha256"] == LAUNCH_SHA, "registered launch binding differs")
    return target, marker


def check_attempt1(row, target, marker):
    accepted = c.json_pin(FIRST_ACCEPTANCE)
    require(accepted["entry"] == ENTRY and accepted["attempt_number"] == 1
            and accepted["plan_sha256"] == FIRST_PLAN["sha256"]
            and accepted["registered_status"] == "READBACK_PASS" and accepted["ssh_exit"] == 0
            and accepted["outcome"] == "UNRESOLVED" and accepted["authenticated_terminal"] is False
            and accepted["reconcile_performed"] is False and accepted["hold_released"] is False
            and accepted["hold_id"] == c.HOLD and accepted["marker"] == marker
            and accepted["remote_occupancy"] == "LAUNCHED", "prior unresolved acceptance differs")
    require(locked(row) and row.get("schema") == c.ENTRY_SCHEMA and row.get("entry") == ENTRY
            and row.get("plan") == FIRST_PLAN and row.get("attempts_started") == 1
            and row.get("status") == "READBACK_PASS" and row.get("completed_action") == ACTION
            and row.get("hold_released_by_gate") is False
            and row.get("result_summary_sha256") == accepted["runner_summary_sha256"],
            "ATTEMPT1 is not the registered locked unresolved readback")
    controls = Path(FIRST_ACCEPTANCE["path"]).parent
    for name, key in (("POLICY_CLOSE_AUDIT_V1.json", "close_audit_sha256"),
                      ("POLICY_RECORD_RESULT_AUDIT_V1.json", "record_result_audit_sha256")):
        c.read_pin(pin(controls / name, accepted[key]))
    first = c.load_plan(FIRST_PLAN)
    record = c.record_path(first, FIRST_PLAN, c.LIVE_POLICY.resolve())
    summary = c.json_pin(pin(record / "SUMMARY.json", accepted["runner_summary_sha256"]))
    require(summary["status"] == "READBACK_PASS" and summary["ssh_exit"] == 0
            and summary["stdout_sha256"] == accepted["receipt_sha256"]
            and (record / "stdout.bin").stat().st_size == accepted["return_bytes"],
            "prior readback receipt differs")
    result = v14.record_result(record, first, FIRST_PLAN, summary, target_plan=target,
                               marker=marker, launch_sha=LAUNCH_SHA)
    require(result["readback_result"] == row["readback_result"]
            and result["readback_result"]["outcome"] == "UNRESOLVED",
            "prior unresolved evidence differs")


def approval_cutoff(approval, plan, plan_pin, request_pin, *, at_open):
    verbatim = approval["user_approval_verbatim"]
    require(type(approval["attempt_number"]) is int and approval["attempt_number"] == ATTEMPT
            and f"`{ENTRY}` ATTEMPT2" in verbatim and plan_pin["sha256"] in verbatim
            and FIRST_ACCEPTANCE["sha256"] in verbatim and FIRST_PLAN["sha256"] in verbatim
            and TARGET_MARKER in verbatim, "ATTEMPT2 approval binding differs")
    # The attempt is checked above. Reuse the v14 scope and freshness checks on
    # an in-memory view using that validator's fixed attempt-number convention.
    return c.validate_approval(dict(approval, attempt_number=1), plan, plan_pin["sha256"],
                               request_pin["sha256"], at_open=at_open)


def verified_result(record, plan, plan_pin, target, marker, summary_pin):
    summary = c.json_pin(summary_pin)
    require(summary["schema"] == c.SUMMARY_SCHEMA and summary["entry"] == ENTRY
            and summary["attempt_number"] == ATTEMPT and summary["plan_sha256"] == plan_pin["sha256"]
            and summary["runner_sha256"] == c.sha(DRIVER) and summary["marker"] == marker
            and summary["hold_released"] is False, "ATTEMPT2 summary binding differs")
    if summary["stdout_sha256"] is None:
        require(summary["status"] == "READBACK_FAILED" and summary["verified"] == {},
                "missing wire cannot establish success")
        return summary["status"], {}
    raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
    require(digest(raw) == summary["stdout_sha256"] and (record / "stderr.bin").stat().st_size == 0,
            "saved SSH streams differ")
    status, outcome, files, _ = v14.validate(raw, plan, plan_pin["sha256"], target, marker,
                                             summary["ssh_exit"], launch_sha=LAUNCH_SHA)
    require(status == summary["status"] and outcome == summary["verified"], "saved validation differs")
    require(all((record / "RETURNED" / name).read_bytes() == raw for name, raw in files.items()),
            "saved detached evidence differs")
    return status, dict(outcome, evidence_sha256={name: digest(raw) for name, raw in files.items()})


def gate(args, policy_path, plan_pin, plan):
    policy, sha = c.read_policy(policy_path)
    require(sha == args.before_sha256, "policy before SHA differs")
    row = policy[ENTRY]
    mode = args.mode
    record = record_path(plan_pin, policy_path)
    target, marker = (None, None) if mode == "close" else target_for(policy, plan)
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_a4_attempt2_writer")
    writer.POLICY_ENTRY = target["entry"] if mode == "reconcile" else ENTRY
    writer.AUDIT_SCHEMA = AUDIT_SCHEMA
    writer.AUTHORIZATION_SWITCHES = c.ALL_AUTH
    context = {"attempt_number": ATTEMPT, "action": ACTION, "record_directory": str(record),
               "plan_sha256": plan_pin["sha256"]}
    off = {key: False for key in c.ALL_AUTH}

    def result_from_disk(bound_row):
        path = record / "SUMMARY.json"
        summary_pin = pin(path, bound_row.get("result_summary_sha256") or c.sha(path))
        status, result = verified_result(record, plan, plan_pin, target, marker, summary_pin)
        return status, result, summary_pin["sha256"]

    def build(before):
        if mode == "prepare":
            check_attempt1(before, target, marker)
            c.conflict(policy, plan)
            require(not os.path.lexists(record), "ATTEMPT2 record already exists")
            request = pin(args.request, args.request_sha256)
            c.read_pin(request)
            approval = pin(args.approval, args.approval_sha256)
            approval_cutoff(c.json_pin(approval), plan, plan_pin, request, at_open=True)
            return {"schema": c.ENTRY_SCHEMA, "entry": ENTRY, "plan": plan_pin, "request": request,
                    "chain_sha256": plan["chain_sha256"], "status": "LOCKED_NOT_STARTED",
                    "attempt_number": ATTEMPT, "attempts_started": 1, "execution_forbidden": True,
                    "remote_root": plan["remote_root"], "planned_action": ACTION,
                    "active_action": None, "active_approval": None, "prepared_approval": approval,
                    "prior_attempt": {"acceptance": FIRST_ACCEPTANCE, "entry": before}, **off}, context
        require(row.get("schema") == c.ENTRY_SCHEMA and row.get("entry") == ENTRY
                and row.get("plan") == plan_pin and row.get("attempt_number") == ATTEMPT
                and row.get("chain_sha256") == plan["chain_sha256"]
                and row.get("prior_attempt", {}).get("acceptance") == FIRST_ACCEPTANCE,
                "policy does not bind ATTEMPT2")
        if mode == "reconcile":
            require(locked(row) and row["status"] == "READBACK_PASS" and row["completed_action"] == ACTION
                    and locked(before) and before.get("terminal_by_readback") is None,
                    "readback is not ready for reconciliation")
            status, result, summary_sha = result_from_disk(row)
            require(status == row["status"] and result == row["readback_result"],
                    "readback registration evidence changed")
            outcome = result["outcome"]
            require(outcome in c.RELEASE_OUTCOMES, "readback does not establish a terminal result")
            terminal = {"readback_entry": ENTRY, "summary_sha256": summary_sha, **result}
            return dict(before, remote_occupancy="RELEASED", terminal_by_readback=terminal), dict(
                context, result_status=outcome, occupancy_released=True)
        if mode == "open":
            require(locked(before) and before["status"] == "LOCKED_NOT_STARTED"
                    and before["attempts_started"] == 1 and not os.path.lexists(record),
                    "ATTEMPT2 is not unused and locked")
            check_attempt1(before["prior_attempt"]["entry"], target, marker)
            c.conflict(policy, plan)
            c.read_pin(before["request"])
            approval = pin(args.approval, args.approval_sha256)
            require(approval == before["prepared_approval"], "prepared approval pin differs")
            approval_cutoff(c.json_pin(approval), plan, plan_pin, before["request"], at_open=True)
            switches = {key: key in c.AUTH[ACTION] for key in c.ALL_AUTH}
            return dict(before, status="OPEN_ONCE", attempts_started=ATTEMPT, execution_forbidden=False,
                        active_action=ACTION, active_approval=approval, **switches), dict(
                            context, approval_sha256=approval["sha256"])
        require(before["attempts_started"] == ATTEMPT, "ATTEMPT2 is not the started attempt")
        if mode == "close":
            audit = c.json_pin(pin(args.open_audit, args.open_audit_sha256))
            require(before["status"] == "OPEN_ONCE" and before["execution_forbidden"] is False
                    and audit["schema"] == AUDIT_SCHEMA and audit["mode"] == "open"
                    and audit["attempt_number"] == ATTEMPT and audit["target_entry"] == ENTRY
                    and audit["plan_sha256"] == plan_pin["sha256"] and audit["policy_path"] == str(policy_path)
                    and audit["policy_sha256_after"] == sha
                    and audit["approval_sha256"] == before["active_approval"]["sha256"],
                    "close does not bind the audited open")
            started = record.is_dir()
            require(args.execution_started in {"yes", "no"} and started == (args.execution_started == "yes"),
                    "runner start fact differs")
            status = "CLOSED_PENDING_RESULT" if started else "NOT_RUN_NO_RETRY"
            return dict(before, status=status, execution_forbidden=True, active_action=None,
                        active_approval=None, **off), context
        require(locked(before) and before["status"] in {"CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY"}
                and "completed_action" not in before, "record-result requires a closed unregistered result")
        status, evidence = before["status"], {}
        if status == "CLOSED_PENDING_RESULT":
            if (record / "SUMMARY.json").is_file():
                status, result, summary_sha = result_from_disk(before)
                evidence["result_summary_sha256"] = summary_sha
                if result:
                    evidence["readback_result"] = result
            else:
                status = "UNKNOWN_NO_RETRY"
        return dict(before, status=status, completed_action=ACTION, hold_released_by_gate=False,
                    **evidence), dict(context, result_status=status)

    writer.write_entry(policy_path, args.audit, sha, mode, build)
    return 0


def run(policy_path, plan_pin, plan, *, popen=None):
    live = policy_path == c.LIVE_POLICY.resolve()
    require((live and popen is None) or (not live and popen is not None and popen is not POPEN),
            "policy copy requires injected SSH Popen")
    policy, policy_sha = c.read_policy(policy_path)
    row = policy[ENTRY]
    require(row.get("schema") == c.ENTRY_SCHEMA and row.get("entry") == ENTRY
            and row.get("plan") == plan_pin and row.get("attempt_number") == row.get("attempts_started") == ATTEMPT
            and row.get("status") == "OPEN_ONCE" and row.get("execution_forbidden") is False
            and row.get("active_action") == ACTION and row.get("chain_sha256") == plan["chain_sha256"]
            and {key for key, value in row.items() if key.endswith("_authorized") and value is True} == c.AUTH[ACTION],
            "ATTEMPT2 gate is not exactly open")
    c.read_pin(row["request"])
    c.conflict(policy, plan)
    target, marker = target_for(policy, plan)
    require(row["prior_attempt"]["acceptance"] == FIRST_ACCEPTANCE, "prior attempt pin differs")
    check_attempt1(row["prior_attempt"]["entry"], target, marker)
    approval = c.json_pin(row["active_approval"])
    cutoff = approval_cutoff(approval, plan, plan_pin, row["request"], at_open=False)
    cfg = v14.config_for(plan, plan_pin["sha256"], cutoff, target, marker, launch_sha=LAUNCH_SHA)
    payload = v14.payload_for(plan, cfg)
    transport = c.load_exact(c.TOOLS / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA, "_a4_ssh_transport")
    transport.validate_runtime()
    argv = [str(value) for value in transport.ssh_argv(v14.command(plan))]
    record = record_path(plan_pin, policy_path)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.mkdir()
    started = now().isoformat()
    wall = c.transport_seconds(plan) + 45
    new_file(record / "METHOD.json", canonical({
        "entry": ENTRY, "attempt_number": ATTEMPT, "plan_sha256": plan_pin["sha256"],
        "prior_attempt_acceptance": FIRST_ACCEPTANCE, "marker": marker, "policy_sha256": policy_sha,
        "approval": row["active_approval"], "ssh_argv": argv, "ssh_launches_max": 1, "shell": False,
        "wall_seconds": wall, "payload_size": len(payload), "payload_sha256": digest(payload),
        "server_cutoff": cutoff.isoformat(), "retry": False, "cleanup": False, "reconnect": False,
    }))
    status, code, sha, verified, timestamps, error = "READBACK_FAILED", None, None, {}, (None, None), None
    try:
        require(c.read_policy(policy_path)[1] == policy_sha, "policy changed before SSH")
        approval_cutoff(approval, plan, plan_pin, row["request"], at_open=False)
        code, errors = transport_once(argv, payload=payload, timeout=wall, record=record,
                                      stdout_cap=plan["limits"]["return_bytes"], stderr_cap=v14.STDERR_CAP,
                                      popen=POPEN if live else popen)
        require(not errors and (record / "stderr.bin").stat().st_size == 0,
                "detached transport failed: " + "; ".join(errors))
        raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
        status, verified, files, timestamps = v14.validate(raw, plan, plan_pin["sha256"], target, marker,
                                                           code, launch_sha=LAUNCH_SHA)
        for name, data in files.items():
            destination = record / "RETURNED" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            new_file(destination, data)
            require(destination.read_bytes() == data, "evidence writeback differs")
        sha = digest(raw)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        error, status, verified = str(exc), "READBACK_FAILED", {}
    new_file(record / "SUMMARY.json", canonical({
        "schema": c.SUMMARY_SCHEMA, "entry": ENTRY, "attempt_number": ATTEMPT,
        "plan_sha256": plan_pin["sha256"], "runner_sha256": c.sha(DRIVER), "marker": marker,
        "status": status, "ssh_exit": code, "error": error, "verified": verified, "stdout_sha256": sha,
        "local_started_at": started, "local_finished_at": now().isoformat(),
        "server_started_at": timestamps[0], "server_finished_at": timestamps[1], "hold_released": False,
    }))
    return 0 if status == "READBACK_PASS" else 2


def main(argv=None, *, popen=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "open", "run", "close", "record-result", "reconcile"))
    for name in ("policy", "plan"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    for name in ("audit", "request", "approval", "open-audit"):
        parser.add_argument("--" + name, type=Path)
        if name != "audit":
            parser.add_argument("--" + name + "-sha256")
    parser.add_argument("--before-sha256")
    parser.add_argument("--execution-started", choices=("yes", "no"))
    args = parser.parse_args(argv)
    try:
        policy_path = args.policy.resolve()
        plan_pin = pin(args.plan, args.plan_sha256)
        plan = load_plan(plan_pin, closing=args.mode == "close")
        if args.mode == "run":
            return run(policy_path, plan_pin, plan, popen=popen)
        require(args.audit is not None and c.valid_sha(args.before_sha256), "missing local gate audit binding")
        return gate(args, policy_path, plan_pin, plan)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError, subprocess.SubprocessError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
