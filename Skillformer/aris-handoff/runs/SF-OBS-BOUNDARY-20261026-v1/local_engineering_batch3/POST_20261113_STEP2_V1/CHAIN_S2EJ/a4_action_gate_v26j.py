"""a4_action_gate_v26j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen a4_action_gate_v26i (d8498e21...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_gate_v26i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen a4_action_gate_v26f (2fa9aa47...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_gate_v26f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen a4_action_gate_v26c (a2f63768..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: record-result of a task-launch with status LAUNCH_REFUSED, a validated never_started proof, ledger_launch_registered true and transport_started true also queues ("proven_withdraw", plan, summary_pin, proof); ledger_step hands it to common.proven_withdraw (occupancy release unchanged: the proof alone; design V3 2.2); chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

a4_action_gate_v26c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen a4_action_gate_v26 (934b606b..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

a4_action_gate_v26 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen a4_action_gate_v25 (1a872973..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: common v26, runner v26, accept v17 and accept_evidence_v2; launch rows from common v26 batch_row (the batch-E row of a run id) instead of calibration_row; nothing else.
Predecessor text follows.

Local init/open/close/record-result/reconcile gate for a single step-2 action (gate v25, chain s2; package 2a).
Derived from the reviewed 241 gate v24 (same policy writer, same modes, same entry and audit schemas); design
PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.1-3.4 and 3.7 (design PASS CODEX_REVIEW_ATTEMPT14). Differences from v24:
- common v25 / runner v25; actions upload (bundle or plan folder), task-launch, task-readback (stage 1, r1..r3) and
  task-evidence-readback (C7, e1..e4);
- init/open of a launch: common v25 check_ledger_admission (every run launchable, attempt id = next) instead of the
  rerun reservation table; no manifest view (the prepare config is pinned in the plan and re-run by task_config);
- init/open of a readback or evidence readback: common v25 check_readback_sequence;
- after each successful policy write, the attempt ledger (the single history producer) and the write-once step-2
  entries are advanced (design 3.7; a failure there raises: stop and report, the policy entry stays as written):
  - record-result of a launch whose runner summary shows no transport call: launch_withdrawn per run;
  - reconcile of a stage-1 readback: COMPLETE -> the stage-1 entry (step2_entries_v1 layout) and ledger stage1 per run;
    another terminal outcome (no per-run classes) -> stage1 UNKNOWN per run; RUNNING_BY_READBACK -> nothing;
  - record-result of a stage-1 readback READBACK_FAILED with a proven transport failure -> stage1_transport per run
    whose launch is pending (or already transport-failed);
  - record-result of an evidence readback: READBACK_PASS with EVIDENCE_RETURNED -> the evidence entry and ledger stage2 per run; a proven
    transport failure -> stage2_transport per targeted run.
"""
from __future__ import annotations

import argparse
import json
import os
import secrets
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v26j as c  # noqa: E402
from a4_action_wire_v3 import require  # noqa: E402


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
    parser.add_argument("--ledger-root", type=Path)  # policy copies (walk/tests) use their own ledger and entries
    parser.add_argument("--entries-root", type=Path)
    return parser.parse_args(argv)


def pin(path, sha):
    require(path is not None and c.valid_sha(sha), "missing exact document pin")
    return {"path": str(path.resolve()), "sha256": sha}


def roots(args, policy_path):
    if policy_path == c.LIVE_POLICY.resolve():
        require(args.ledger_root is None and args.entries_root is None, "the live policy uses the project ledger")
        return c.LEDGER_ROOT, c.ENTRIES_ROOT
    require(args.ledger_root is not None and args.entries_root is not None, "a policy copy needs its own ledger")
    return args.ledger_root.resolve(), args.entries_root.resolve()


def launch_rows(launch_plan, ledger_root):
    """(ledger, [(run_id, row, request, rulings)]): rulings are the frozen snapshot's (code review round 1 B4)."""
    spec, requests, _ = c.task_config(launch_plan)
    led = c.ledger_for(spec, requests, ledger_root)
    rulings = c.plan_rulings(launch_plan)
    return led, [(run["run_id"], c.batch_row(run["run_id"], requests), requests[run["run_id"]], rulings.get(run["run_id"]))
                 for run in spec["runs"]]


def run(args):
    policy_path = args.policy.resolve()
    plan_pin = pin(args.plan, args.plan_sha256)
    plan = c.json_pin(plan_pin) if args.mode == "close" else c.load_plan(plan_pin)
    name = c.entry_name(plan["entry"])
    record = c.record_path(plan, plan_pin, policy_path)
    ledger_root, entries_root = roots(args, policy_path)
    all_policy, current_sha = c.read_policy(policy_path)
    require(current_sha == args.before_sha256, "policy before SHA differs")
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_a4_policy_writer")
    writer.POLICY_ENTRY = plan["payload"]["target_entry"] if args.mode == "reconcile" else name
    writer.AUDIT_SCHEMA = c.AUDIT_SCHEMA
    writer.AUTHORIZATION_SWITCHES = c.ALL_AUTH
    context = {"record_directory": str(record), "action": plan["action"]}
    off = {key: False for key in c.ALL_AUTH}
    after = []  # ledger/entry steps run after the policy write succeeded

    def build(before):
        if args.mode == "reconcile":
            require(plan["action"] == "task-readback", "reconciliation requires a stage-1 readback plan")
            readback = all_policy.get(name, {})
            require(readback.get("plan") == plan_pin and readback.get("status") == "READBACK_PASS"
                    and readback.get("execution_forbidden") is True
                    and readback.get("completed_action") == "task-readback",
                    "readback must be closed and recorded before reconciliation")
            require(before.get("execution_forbidden") is True and before.get("terminal_by_readback") is None,
                    "target already reconciled or not locked")
            target, marker = c.readback_target(all_policy, plan)
            import a4_action_runner_v26j as runner
            summary_pin = pin(record / "SUMMARY.json", readback["result_summary_sha256"])
            verified = runner.record_result(record, plan, plan_pin, c.json_pin(summary_pin),
                                            target_plan=target, marker=marker,
                                            launch_sha=before.get("launch_result", {}).get("launch_sha256"))["readback_result"]
            require(verified == readback["readback_result"], "readback registration evidence changed")
            outcome = verified["outcome"]
            updated = dict(before)
            recovered = verified.get("launch_sha256")
            known = (before.get("launch_result") or {}).get("launch_sha256")
            if recovered and not known:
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
                after.append(("stage1", target, verified, record))
            return updated, dict(context, result_status=outcome, occupancy_released=outcome in c.RELEASE_OUTCOMES)
        if args.mode == "init":
            request = pin(args.request, args.request_sha256)
            c.read_pin(request)
            readback_kind = plan["action"] in ("task-readback", "task-evidence-readback")
            require(not os.path.lexists(record) and (readback_kind or not any(
                key.startswith("a4_") and isinstance(value, dict) and value.get("remote_root") == plan["remote_root"]
                and value.get("planned_action") not in ("task-readback", "task-evidence-readback")
                for key, value in all_policy.items())), "step-2 attempt/root was already reserved")
            if readback_kind:
                c.check_readback_sequence(all_policy, plan, "init", record.parent.parent)
                if plan["action"] == "task-evidence-readback":
                    c.check_evidence_admission(plan, ledger_root, entries_root)
            elif plan["action"] == "task-launch":
                c.check_ledger_admission(plan, ledger_root=ledger_root)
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
                c.check_ledger_admission(plan, ledger_root=ledger_root)
            elif plan["action"] in ("task-readback", "task-evidence-readback"):
                c.check_readback_sequence(all_policy, plan, "open", record.parent.parent)
                if plan["action"] == "task-evidence-readback":
                    c.check_evidence_admission(plan, ledger_root, entries_root)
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
                import a4_action_runner_v26j as runner
                target, marker = runner.target_and_marker(all_policy, plan)  # B2: one choice with run()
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
                if (plan["action"] == "task-launch" and status == "LAUNCH_REFUSED"
                        and evidence.get("launch_result", {}).get("never_started") is not None
                        and summary.get("ledger_launch_registered") is True
                        and summary.get("transport_started") is True):  # v26f: ledger withdrawal on the proof
                    after.append(("proven_withdraw", plan, summary_pin, evidence["launch_result"]["never_started"]))
                if plan["action"] == "task-launch" and summary.get("ledger_launch_registered") is True \
                        and summary.get("transport_started") is False:
                    after.append(("withdraw", plan, summary_pin, record))
                elif plan["action"] == "task-readback" and status == "READBACK_FAILED" \
                        and evidence.get("failure_phase") in ("transport_connect", "transport_timeout"):
                    after.append(("stage1_transport", target, summary_pin, record))
                elif plan["action"] == "task-evidence-readback":
                    after.append(("stage2", target, evidence, record, summary_pin, status))
        if plan["action"] == "task-launch" and status == "NOT_RUN_NO_RETRY" and not record.is_dir():
            entry["remote_occupancy"] = "RELEASED_NOT_RUN"  # proof A: the runner never created its record (no SSH)
            context["occupancy_released"] = True
        entry.update(status=status, completed_action=plan["action"], hold_released_by_gate=False, **evidence)
        return entry, dict(context, result_status=status)

    try:
        result = writer.write_entry(policy_path, args.audit, current_sha, args.mode, build)
    except writer.Refused as exc:
        raise ValueError(str(exc)) from exc
    for step in after:
        ledger_step(step, plan, plan_pin, name, ledger_root, entries_root)
    return result


def ledger_step(step, plan, plan_pin, name, ledger_root, entries_root):
    """Advance the attempt ledger and write the step-2 entries after the policy write (design 3.7)."""
    import step2_entries_v1 as E
    kind = step[0]
    if kind == "withdraw":
        _, launch_plan, summary_pin, _ = step
        led, rows = launch_rows(launch_plan, ledger_root)
        for rid, row, request, rulings in rows:
            history, pending, _ = led.state(row, rulings)
            if pending is not None and pending["attempt_id"] == request["attempt_id"]:
                led.launch_withdrawn(row, request["attempt_id"], name, summary_pin["sha256"], 0, rulings)
        return
    if kind == "proven_withdraw":  # v26f (design V3 2.2): a stop here is finished by finish_proven_withdraw_v1j
        _, launch_plan, summary_pin, proof = step
        c.proven_withdraw(launch_plan, name, summary_pin["sha256"], proof, ledger_root)
        return
    if kind == "stage1":
        _, target, verified, record = step
        import a4_detached_accept_v17j as accept
        led, rows = launch_rows(target, ledger_root)
        summary = accept.stage1_summary(verified, target, name)
        folder = Path(entries_root) / name
        s1_sha = E.write_new(folder / E.STAGE1_NAME, E.dumps(summary))
        for rid, raw in accept.stage1_completions(record, verified).items():
            E.write_new(E.completion_path(folder, rid), raw)
        for rid, row, request, rulings in rows:
            run1 = summary["runs"][rid]
            led.stage1(row, request["attempt_id"], {"status": run1["status"], "readback_entry": name,
                                                    "summary_sha256": s1_sha}, name, s1_sha, rulings)
        return
    if kind == "stage1_transport":
        _, target, summary_pin, _ = step
        led, rows = launch_rows(target, ledger_root)
        for rid, row, request, rulings in rows:
            history, pending, _ = led.state(row, rulings)
            last = history["attempts"][-1] if history["attempts"] else None
            if (pending is not None and pending["attempt_id"] == request["attempt_id"]) or (
                    last is not None and last["attempt_id"] == request["attempt_id"] and last["transport_failed"]
                    and last["stage1"] is None):
                led.stage1_transport(row, request["attempt_id"], name, summary_pin["sha256"], rulings)
        return
    _, target, evidence, record, summary_pin, status = step
    import accept_evidence_v2j as acceptor
    led, rows = launch_rows(target, ledger_root)
    wanted = plan["payload"]["evidence_files"]
    if status == "READBACK_PASS" and (evidence.get("evidence_result") or {}).get("outcome") == "EVIDENCE_RETURNED":
        reread = any((led.state(row, rulings)[0]["attempts"][-1].get("stage2") or None) is not None
                     for rid, row, request, rulings in rows if rid in wanted)  # informational: the ledger decides
        written = acceptor.write_entry(evidence["evidence_result"], plan, target, name, entries_root, record, reread)
        for rid, row, request, rulings in rows:
            if rid in wanted:
                item = written["runs"][rid]
                led.stage2(row, request["attempt_id"], item["status"], name, written["summary_sha256"],
                           summary_pin["sha256"], failure=item["failure"], gate_inputs=item["gate_inputs"],
                           rulings=rulings)
    elif evidence.get("failure_phase") in ("transport_connect", "transport_timeout"):
        for rid, row, request, rulings in rows:
            if rid in wanted:
                led.stage2_transport(row, request["attempt_id"], name, summary_pin["sha256"], rulings)


def main(argv=None):
    try:
        run(cli(argv))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
