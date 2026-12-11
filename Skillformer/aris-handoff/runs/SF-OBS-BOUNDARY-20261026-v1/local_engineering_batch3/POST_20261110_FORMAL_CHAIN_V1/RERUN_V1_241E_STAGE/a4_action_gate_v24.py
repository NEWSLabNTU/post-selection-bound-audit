"""Local init/open/close/record-result gate for a single A4 action.
v23 (2026-11-08 diagnostic batch): common v23 and runner v23; gate logic unchanged.
v24 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): common v24, runner v24.
- init and open enforce the run-wide reservation rules (launch) or the readback sequence (readback), design §3.2/§5.2;
- open of a launch requires the ledger view without this entry to equal the manifest's pinned view SHA;
- record-result of a launch closed NOT_RUN_NO_RETRY without a runner record releases occupancy as RELEASED_NOT_RUN;
- reconcile writes a readback-recovered launch SHA to the target when the launch acknowledgement was lost.
"""
from __future__ import annotations

import argparse
import os
import secrets
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c
from a4_action_wire_v3 import require


def cli(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("init", "open", "close", "record-result", "reconcile"))
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--before-sha256", required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--audit", type=Path, required=True)
    for flag in ("request", "approval", "open-audit"):
        parser.add_argument("--" + flag, type=Path)
        parser.add_argument("--" + flag + "-sha256")
    parser.add_argument("--execution-started", choices=("yes", "no"))
    return parser.parse_args(argv)


def pin(path, sha):
    require(path is not None and c.valid_sha(sha), "missing exact document pin")
    return {"path": str(path.resolve()), "sha256": sha}


def run(args):
    policy_path = args.policy.resolve()
    plan_pin = pin(args.plan, args.plan_sha256)
    # Close depends on the bound plan identity and audited open, not on live
    # approval/clock or the continued availability of local upload inputs.
    plan = c.json_pin(plan_pin) if args.mode == "close" else c.load_plan(plan_pin)
    name = c.entry_name(plan["entry"])
    record = c.record_path(plan, plan_pin, policy_path)
    all_policy, current_sha = c.read_policy(policy_path)
    require(current_sha == args.before_sha256, "policy before SHA differs")
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_a4_policy_writer")
    writer.POLICY_ENTRY = plan["payload"]["target_entry"] if args.mode == "reconcile" else name
    writer.AUDIT_SCHEMA = c.AUDIT_SCHEMA
    writer.AUTHORIZATION_SWITCHES = (
        c.previous.ALL_AUTH if args.mode == "reconcile" and plan["payload"]["legacy"] else c.ALL_AUTH)
    context = {"record_directory": str(record), "action": plan["action"]}
    off = {key: False for key in c.ALL_AUTH}

    def build(before):
        if args.mode == "reconcile":
            require(plan["action"] == "task-readback", "reconciliation requires a readback plan")
            readback = all_policy.get(name, {})
            require(readback.get("plan") == plan_pin and readback.get("status") == "READBACK_PASS"
                    and readback.get("execution_forbidden") is True
                    and readback.get("completed_action") == "task-readback",
                    "readback must be closed and recorded before reconciliation")
            require(before.get("execution_forbidden") is True and before.get("terminal_by_readback") is None,
                    "target already reconciled or not locked")
            target, marker = c.readback_target(all_policy, plan)
            import a4_action_runner_v24 as runner
            summary_pin = pin(record / "SUMMARY.json", readback["result_summary_sha256"])
            verified = runner.record_result(record, plan, plan_pin, c.json_pin(summary_pin),
                                            target_plan=target, marker=marker,
                                            launch_sha=before.get("launch_result", {}).get("launch_sha256"))["readback_result"]
            require(verified == readback["readback_result"], "readback registration evidence changed")
            outcome = verified["outcome"]
            updated = dict(before)
            recovered = verified.get("launch_sha256")
            known = (before.get("launch_result") or {}).get("launch_sha256")
            if recovered and not known:  # lost acknowledgement: bind the readback-authenticated receipt (design §4.1)
                updated["launch_result"] = dict(before.get("launch_result") or {}, launch_sha256=recovered,
                                                launch_sha256_recovered_by=name)
            elif recovered:
                require(recovered == known, "recovered launch SHA differs from the acknowledged one")
            if outcome == "RUNNING_BY_READBACK":
                updated["remote_occupancy"] = "RUNNING_BY_READBACK"
            else:
                require(outcome in c.RELEASE_OUTCOMES, "readback does not establish a terminal result")
                updated.update(remote_occupancy="RELEASED", terminal_by_readback={
                    "readback_entry": name, "summary_sha256": summary_pin["sha256"], **verified,
                })
            return updated, dict(context, result_status=outcome, occupancy_released=outcome in c.RELEASE_OUTCOMES)
        if args.mode == "init":
            request = pin(args.request, args.request_sha256)
            c.read_pin(request)
            require(not os.path.lexists(record) and not any(
                key.startswith("a4_") and isinstance(value, dict) and value.get("remote_root") == plan["remote_root"]
                and value.get("planned_action") != "task-readback"
                for key, value in all_policy.items()) or (
                    plan["action"] == "task-readback" and not os.path.lexists(record)),
                "A4 attempt/root was already reserved")
            if plan["action"] == "task-readback":
                c.readback_target(all_policy, plan)
                c.check_readback_sequence(all_policy, plan, "init", record.parent.parent)
            elif plan["action"] == "task-launch":
                c.check_reservation(all_policy, plan, "init", record.parent.parent)
            return {
                "schema": c.ENTRY_SCHEMA, "entry": name, "plan": plan_pin, "request": request,
                "chain_sha256": plan["chain_sha256"], "status": "LOCKED_NOT_STARTED", "attempts_started": 0,
                "remote_root": plan["remote_root"], "execution_forbidden": True, "active_action": None,
                "active_approval": None, "planned_action": plan["action"], **off,
            }, context
        require(before["schema"] == c.ENTRY_SCHEMA and before["entry"] == name
                and before["plan"] == plan_pin and before["chain_sha256"] == plan["chain_sha256"],
                "policy entry/plan/chain binding differs")
        entry = dict(before)
        locked = before["execution_forbidden"] is True and not writer.true_switches(before)
        if args.mode == "open":
            require(locked and before["status"] == "LOCKED_NOT_STARTED" and before["attempts_started"] == 0
                    and not os.path.lexists(record), "one-shot action is not unused and locked")
            if plan["action"] == "task-launch":
                c.check_reservation(all_policy, plan, "open", record.parent.parent)
                manifest = c.json_pin(plan["payload"]["manifest"])
                require(c.ledger_view_sha(all_policy, without=name) == manifest["view_sha256"],
                        "the ledger view changed since the manifest was pinned")
            elif plan["action"] == "task-readback":
                c.check_readback_sequence(all_policy, plan, "open", record.parent.parent)
            c.read_pin(entry["request"])
            c.conflict(all_policy, plan)
            c.dependencies(all_policy, plan)
            approval_pin = pin(args.approval, args.approval_sha256)
            approval = c.json_pin(approval_pin)
            c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=True,
                                policy=all_policy, record_root=record.parent.parent)
            entry.update(status="OPEN_ONCE", attempts_started=1, execution_forbidden=False,
                         active_approval=approval_pin, active_action=plan["action"])
            entry.update({key: key in c.AUTH[plan["action"]] for key in c.ALL_AUTH})
            if plan["action"] == "task-launch":
                entry.update(task_marker=name + ":1:" + secrets.token_hex(16), remote_occupancy="LAUNCH_UNKNOWN")
            return entry, dict(context, approval_sha256=approval_pin["sha256"])
        if args.mode == "close":
            audit = c.json_pin(pin(args.open_audit, args.open_audit_sha256))
            require(not locked and before["status"] == "OPEN_ONCE"
                    and audit["schema"] == c.AUDIT_SCHEMA and audit["mode"] == "open"
                    and audit["target_entry"] == name and audit["policy_path"] == str(policy_path)
                    and audit["policy_sha256_after"] == current_sha
                    and audit["approval_sha256"] == before["active_approval"]["sha256"],
                    "close does not bind the audited open policy")
            require(args.execution_started in {"yes", "no"}
                    and record.is_dir() == (args.execution_started == "yes"), "runner start fact differs")
            entry.update(status="CLOSED_PENDING_RESULT" if record.is_dir() else "NOT_RUN_NO_RETRY",
                         execution_forbidden=True, active_action=None, active_approval=None)
            entry.update(off)
            return entry, context
        require(locked and before["status"] in {"CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY"}
                and "completed_action" not in before, "record-result requires close and a new result")
        status, evidence = before["status"], {}
        if status == "CLOSED_PENDING_RESULT":
            summary_path = record / "SUMMARY.json"
            if not summary_path.is_file():
                status = "UNKNOWN_NO_RETRY"
            else:
                summary_pin = pin(summary_path, c.sha(summary_path))
                summary = c.json_pin(summary_pin)
                import a4_action_runner_v24 as runner
                if plan["action"] == "task-readback":
                    target, marker = c.readback_target(all_policy, plan)
                else:
                    target, marker = plan, entry.get("task_marker")
                launch_sha = all_policy[target["entry"]].get("launch_result", {}).get("launch_sha256") if (
                    plan["action"] == "task-readback") else None
                evidence = runner.record_result(record, plan, plan_pin, summary, target_plan=target,
                                                marker=marker, launch_sha=launch_sha)
                status = summary["status"]
                if plan["action"] == "task-launch" and status == "LAUNCHED":
                    entry["remote_occupancy"] = "LAUNCHED"
                elif (plan["action"] == "task-launch" and status == "LAUNCH_REFUSED"
                      and evidence.get("launch_result", {}).get("never_started") is not None):
                    entry["remote_occupancy"] = "RELEASED_NEVER_STARTED"
                    context["occupancy_released"] = True
                entry["result_summary_sha256"] = summary_pin["sha256"]
        if plan["action"] == "task-launch" and status == "NOT_RUN_NO_RETRY" and not record.is_dir():
            entry["remote_occupancy"] = "RELEASED_NOT_RUN"  # proof A: the runner never created its record (no SSH)
            context["occupancy_released"] = True
        entry.update(status=status, completed_action=plan["action"], hold_released_by_gate=False, **evidence)
        return entry, dict(context, result_status=status)

    try:
        return writer.write_entry(policy_path, args.audit, current_sha, args.mode, build)
    except writer.Refused as exc:
        raise ValueError(str(exc)) from exc


def main(argv=None):
    try:
        run(cli(argv))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
