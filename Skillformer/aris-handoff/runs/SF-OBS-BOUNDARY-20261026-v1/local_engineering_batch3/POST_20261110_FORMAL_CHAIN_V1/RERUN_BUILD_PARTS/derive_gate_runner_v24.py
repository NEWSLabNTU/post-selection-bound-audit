"""Derive a4_action_gate_v24.py and a4_action_runner_v24.py from v23 by exact, asserted replacements
(design v10.1 §3.1, §3.2, §4.1, §5.2, §8)."""
import sys
from pathlib import Path

diag, out = Path(sys.argv[1]), Path(sys.argv[2])


def derive(name_in, name_out, swaps):
    t = (diag / name_in).read_text(encoding="utf-8")
    for old, new in swaps:
        assert t.count(old) == 1, (name_in, t.count(old), old[:90])
        t = t.replace(old, new)
    (out / name_out).write_bytes(t.encode("utf-8"))
    print(name_out, len(t))


derive("a4_action_gate_v23.py", "a4_action_gate_v24.py", [
    ('''v23 (2026-11-08 diagnostic batch): common v23 and runner v23; gate logic unchanged.
"""''', '''v23 (2026-11-08 diagnostic batch): common v23 and runner v23; gate logic unchanged.
v24 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): common v24, runner v24.
- init and open enforce the run-wide reservation rules (launch) or the readback sequence (readback), design §3.2/§5.2;
- open of a launch requires the ledger view without this entry to equal the manifest's pinned view SHA;
- record-result of a launch closed NOT_RUN_NO_RETRY without a runner record releases occupancy as RELEASED_NOT_RUN;
- reconcile writes a readback-recovered launch SHA to the target when the launch acknowledgement was lost.
"""'''),
    ('import a4_action_common_v23 as c\n', 'import a4_action_common_v24 as c\n'),
    ('''            import a4_action_runner_v23 as runner
            summary_pin = pin(record / "SUMMARY.json", readback["result_summary_sha256"])''',
     '''            import a4_action_runner_v24 as runner
            summary_pin = pin(record / "SUMMARY.json", readback["result_summary_sha256"])'''),
    ('''            updated = dict(before)
            if outcome == "RUNNING_BY_READBACK":''',
     '''            updated = dict(before)
            recovered = verified.get("launch_sha256")
            known = (before.get("launch_result") or {}).get("launch_sha256")
            if recovered and not known:  # lost acknowledgement: bind the readback-authenticated receipt (design §4.1)
                updated["launch_result"] = dict(before.get("launch_result") or {}, launch_sha256=recovered,
                                                launch_sha256_recovered_by=name)
            elif recovered:
                require(recovered == known, "recovered launch SHA differs from the acknowledged one")
            if outcome == "RUNNING_BY_READBACK":'''),
    ('''            if plan["action"] == "task-readback":
                c.readback_target(all_policy, plan)
            return {''',
     '''            if plan["action"] == "task-readback":
                c.readback_target(all_policy, plan)
                c.check_readback_sequence(all_policy, plan, "init", record.parent.parent)
            elif plan["action"] == "task-launch":
                c.check_reservation(all_policy, plan, "init", record.parent.parent)
            return {'''),
    ('''                    and not os.path.lexists(record), "one-shot action is not unused and locked")''',
     '''                    and not os.path.lexists(record), "one-shot action is not unused and locked")
            if plan["action"] == "task-launch":
                c.check_reservation(all_policy, plan, "open", record.parent.parent)
                manifest = c.json_pin(plan["payload"]["manifest"])
                require(c.ledger_view_sha(all_policy, without=name) == manifest["view_sha256"],
                        "the ledger view changed since the manifest was pinned")
            elif plan["action"] == "task-readback":
                c.check_readback_sequence(all_policy, plan, "open", record.parent.parent)'''),
    ('''                import a4_action_runner_v23 as runner
                if plan["action"] == "task-readback":''',
     '''                import a4_action_runner_v24 as runner
                if plan["action"] == "task-readback":'''),
    ('''            c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=True)''',
     '''            c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=True,
                                policy=all_policy, record_root=record.parent.parent)'''),
    ('''        entry.update(status=status, completed_action=plan["action"], hold_released_by_gate=False, **evidence)''',
     '''        if plan["action"] == "task-launch" and status == "NOT_RUN_NO_RETRY" and not record.is_dir():
            entry["remote_occupancy"] = "RELEASED_NOT_RUN"  # proof A: the runner never created its record (no SSH)
            context["occupancy_released"] = True
        entry.update(status=status, completed_action=plan["action"], hold_released_by_gate=False, **evidence)'''),
])

derive("a4_action_runner_v23.py", "a4_action_runner_v24.py", [
    ('''"""One detached launch, readback, or static upload under an exact local gate.''',
     '''"""One detached launch, readback, or static upload under an exact local gate.
v24 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md): common v24, accept v15, remote v16 / supervisor v15
sources; immediately before SSH the run-wide reservation rules (launch, with the ledger view) or the readback
sequence (readback) are checked on the post-open state; the summary records the transport helper's raw error list
(`transport_errors`) so the gate can re-derive a predecessor's failure phase.'''),
    ('import a4_action_common_v23 as c\n', 'import a4_action_common_v24 as c\n'),
    ('import a4_detached_accept_v14 as accept\n', 'import a4_detached_accept_v15 as accept\n'),
    ('''    "a4_detached_supervisor_v14": HERE / "a4_detached_supervisor_v14.py",
    "a4_detached_remote_v15": HERE / "a4_detached_remote_v15.py",''',
     '''    "a4_detached_supervisor_v15": HERE / "a4_detached_supervisor_v15.py",
    "a4_detached_remote_v16": HERE / "a4_detached_remote_v16.py",'''),
    ('''    "stabilization_artifacts_v6": HERE / "stabilization_artifacts_v6.py",''',
     '''    "stabilization_artifacts_v6": c.DIAG / "stabilization_artifacts_v6.py",'''),
    ('''    approval = c.json_pin(entry["active_approval"])
    cutoff = c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False)''',
     '''    record_root = c.record_path(plan, plan_pin, policy_path).parent.parent
    if action == "task-launch":
        c.check_reservation(policy, plan, "runner", record_root)
        manifest = c.json_pin(plan["payload"]["manifest"])
        require(c.ledger_view_sha(policy, without=plan["entry"]) == manifest["view_sha256"],
                "the ledger view changed since the manifest was pinned")
    elif action == "task-readback":
        c.check_readback_sequence(policy, plan, "runner", record_root)
    approval = c.json_pin(entry["active_approval"])
    cutoff = c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False,
                                 policy=policy, record_root=record_root)'''),
    ('''        c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False)''',
     '''        c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False,
                            policy=c.read_policy(policy_path)[0], record_root=record_root)'''),
    ('''    status, code, sha, verified, timestamps, error = failure, None, None, {}, (None, None), None''',
     '''    status, code, sha, verified, timestamps, error = failure, None, None, {}, (None, None), None
    errors = None'''),
    ('''        "local_finished_at": now().isoformat(), "server_started_at": timestamps[0], "server_finished_at": timestamps[1],''',
     '''        "local_finished_at": now().isoformat(), "server_started_at": timestamps[0], "server_finished_at": timestamps[1],
        "transport_errors": errors, "streams": stream_pins(record),'''),
    ('''def record_result(record, plan, plan_pin, summary, *, target_plan, marker, launch_sha=None):''',
     '''def stream_pins(record):
    """Size and SHA of both SSH streams as captured (code review round 1, item 4): an absent capture is recorded as
    not captured, never as empty, so a stream changed after registration can no longer pass."""
    pins = {}
    for name in ("stdout", "stderr"):
        path = record / (name + ".bin")
        if path.is_file():
            raw = path.read_bytes()
            pins[name] = {"captured": True, "bytes": len(raw), "sha256": digest(raw)}
        else:
            pins[name] = {"captured": False, "bytes": None, "sha256": None}
    return pins


def record_result(record, plan, plan_pin, summary, *, target_plan, marker, launch_sha=None):'''),
])
