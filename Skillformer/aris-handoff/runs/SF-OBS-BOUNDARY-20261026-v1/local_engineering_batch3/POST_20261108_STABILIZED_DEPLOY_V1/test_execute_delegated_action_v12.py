"""Failure-path table for execute_delegated_action_v12 and vpn_record_v2 (stubbed subprocesses, policy copies, no
network). v8 added the raw readback (with the gate's reconcile in the stub) and the clock input; v9 adds per-run
record directories (a refusal before any gate step never blocks a later run) and reconcile_state / target_state
read from the policy; v10 added the per-entry INIT_CLAIM (interleaved runs, a failed init, the exclusive create);
v11 adds the v21 readback coexistence with CL107 (probe allow-list, approval fields, review binding of the v21
and coexistence files) and a unit table for a4_action_coexist_v21.validate_approval; v12 derives the quiet-window
field from the bound user confirmation QUIET_CONFIRMATION.json (quiet_cases: derived value and text, missing, unbound,
drifted, malformed, too short, expired, future start, and running out before open or before the runner).

The real chain is walked separately by dry_walk_executor_v12.py. The stub gate follows the real v20 gate's state machine
and preconditions (init only on an absent entry; open only from LOCKED_NOT_STARTED; close only from OPEN_ONCE, binding
the open audit's after-SHA to the current policy and --execution-started to the record directory, giving
CLOSED_PENDING_RESULT or NOT_RUN_NO_RETRY; record-result only once from a closed state; any before-SHA mismatch is a
refusal) and its write order (audit, then policy). VPN inputs are produced by the real vpn_record_v2 recorder (begin, a
transcribed stdout file standing for the escalated bare rasdial, finish).

Every case name below is a key in the printed result.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v12 as ex  # noqa: E402
import probe_fixture_v11 as pf  # noqa: E402
import test_launch_plan_v1 as tlp  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402

c = ex.c
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "RAW_READBACK_FINAL.json", "UPLOAD_REQUEST.md",
         "RAW_LAUNCH_REQUEST.md", "RAW_READBACK_REQUEST.md", "APPROVAL_TEXTS.json", "COEXISTENCE_DECISION_V1.json",
         "OTHER_MAINLINE_REPLY_V1.md", "COEXISTENCE_PROCESSES.json", "QUIET_CONFIRMATION.json")
CL107 = json.loads((ex.BINDINGS / "COEXISTENCE_PROCESSES.json").read_bytes())["processes"]
CL107_PIDS = {"job_formal.py": [3510470], "train_entry.py": [3510478], "pt_data_worker": [3614543, 3614544, 3614545,
                                                                                         3614546]}


def cl107_rows(*, workers=4, edit=None):
    """CL107 ps rows exactly as in the bound allow-list (the 17:29 probe), with the worker count chosen."""
    rows = []
    for entry in CL107:
        pids = CL107_PIDS[entry["role"]] if entry["role"] != "pt_data_worker" else list(range(3614543, 3614543 + workers))
        for pid in pids:
            args = edit(entry["args"]) if edit else entry["args"]
            rows.append("%d 1 %d Sl 03:32:22 %s %s" % (pid, pid, entry["comm"], args))
    return rows


def cl107_probe(r, label="q", *, workers=4, edit=None, gpu_pid=3510478):
    apps = ("3142432, 17042", "%d, 10228" % gpu_pid)
    return pf.write(r, label, raw=pf.stdout(extra=cl107_rows(workers=workers, edit=edit), gpu="27270, 32607, 40",
                                            apps=apps))
PASS_REVIEW = b"VERDICT: PASS\n\nSYNTHETIC TEST ONLY\n"
CLAUDE_CALL = "claude_code_powershell_tool_call_dangerouslyDisableSandbox_true"
CONNECTED = "已连接\nNEWSLAB442\n命令已完成。\n"  # this host's real connected output, as transcribed
DISCONNECTED = "没有连接\n命令已完成。\n"
CLOCK_SHIFT = {"seconds": 0}
PRE_WRITE = (2, "timeout", "startup", "interrupt")
POST_WRITE = ("commit_fail", "commit_timeout", "bad_audit", "commit_interrupt")
INTERRUPTS = ("interrupt", "commit_interrupt")


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def make_vpn(root, label="v", *, stdout=CONNECTED, code=0, escalated=CLAUDE_CALL, finish_delay=0):
    """The real recorder: begin, the transcribed output of the escalated bare rasdial, finish."""
    with contextlib.redirect_stdout(io.StringIO()):
        vpn_tool.begin(label, root=root)
        transcript = root / (label + ".transcript.txt")
        transcript.write_bytes(stdout.encode("utf-8"))
        real_now = vpn_tool.now
        with patch.object(vpn_tool, "now", lambda: real_now() + timedelta(seconds=finish_delay)):
            result = vpn_tool.finish(label, escalated, code, transcript, root=root)
    return label, result


def rewrite(path, edit):
    value = json.loads(path.read_bytes())
    edit(value)
    path.write_bytes(c.canonical(value))


def make_clock(root, policy, label="clk", *, local_before=None, edit_row=None, edit_files=None):
    """A clock entry shaped like the existing clock tool's: policy row -> SUMMARY.json -> clock_measurement.json."""
    folder = (root / label).resolve()
    attempt = folder / "CLOCK_MEASURE_ATTEMPT1"
    attempt.mkdir(parents=True)
    before = local_before or (datetime.now(timezone.utc) - timedelta(seconds=60)).isoformat()
    result = {"contract_id": c.CONTRACT, "local_before_utc": before, "measured_at_utc": before,
              "round_trip_seconds": 1.407, "schema": "skillformer_server_clock_offset_measurement_v1",
              "server_clock_offset_seconds": -160, "server_output": "SYNTHETIC"}
    summary = c.canonical({"status": "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE", "result": result, "synthetic": True})
    (attempt / "SUMMARY.json").write_bytes(summary)
    (attempt / "clock_measurement.json").write_bytes(c.canonical(result))
    policy[label] = {"schema": "skillformer_reusable_clock_measurement_action_v1", "bound_entry_name": label,
                     "bound_record_root": str(folder), "status": "RESULT_PASS_RECORDED", "result_status": "PASS",
                     "execution_forbidden": True, "attempts_started": 1,
                     "result_history": [{"attempt_number": 1, "result_status": "PASS",
                                         "summary_sha256": c.digest(summary)}]}
    if edit_row:
        edit_row(policy[label])
    if edit_files:
        edit_files(attempt)
    return label


def stub(fx, *, gate=None, runner=None, final="PASS", bad_summary=False, after=None, outcome="COMPLETE",
         on_init=None):
    """gate: mode -> 2 | 'timeout' | 'startup' | 'interrupt' (before any write) | 'commit_fail' | 'commit_timeout' |
    'bad_audit' | 'commit_interrupt' (after the write) | 'unreadable' (close only: corrupts the policy copy, exit 2).
    runner: None (record + SUMMARY) | int (no record) | 'timeout' | 'startup' | 'nosummary' | 'interrupt' (no record) |
    'interrupt_after_record' | 'system_exit_after_record'."""
    calls = []

    def refuse(reason):
        return Done(2, b"", ("REFUSED: " + reason).encode())

    def process(argv, **kwargs):
        assert argv != ["rasdial"], "executor v6 must not run rasdial itself"
        if argv[3] == str(ex.RUNNER):
            calls.append("runner")
            if runner == "timeout":
                raise subprocess.TimeoutExpired(argv, 60, output=b"PARTIAL-runner", stderr=b"late")
            if runner == "startup":
                raise OSError("cannot start runner")
            if runner == "interrupt":
                raise KeyboardInterrupt()
            if isinstance(runner, int):
                return Done(runner, b"", b"REFUSED: synthetic runner refusal before SSH")
            fx.record.mkdir(parents=True)
            if runner == "interrupt_after_record":
                raise KeyboardInterrupt()
            if runner == "system_exit_after_record":
                raise SystemExit(9)
            if runner == "nosummary":
                return Done(2)
            (fx.record / "SUMMARY.json").write_bytes(json.dumps({"status": final}).encode())
            return Done(0)
        mode = argv[4]
        started = argv[argv.index("--execution-started") + 1] if mode == "close" else None
        calls.append(mode + (":" + started if started else ""))
        if mode == "init" and on_init:
            on_init()  # runs before this init writes anything (an interleaving run)
        fault = (gate or {}).get(mode)
        if fault == "timeout":
            raise subprocess.TimeoutExpired(argv, 300, output=b"PARTIAL-" + mode.encode(), stderr=b"late")
        if fault == "startup":
            raise OSError("cannot start gate " + mode)
        if fault == "interrupt":
            raise KeyboardInterrupt()
        if fault == "unreadable":
            fx.policy.write_bytes(b"{not json")
            return refuse("synthetic: policy became unreadable")
        if isinstance(fault, int):
            return refuse("synthetic refusal before write")
        before = fx.policy.read_bytes()
        if sha_bytes(before) != argv[argv.index("--before-sha256") + 1]:
            return refuse("policy before SHA differs")
        policy = json.loads(before)
        row = policy.get(fx.entry)
        written = fx.entry
        if mode == "reconcile":
            target = policy.get(c.RAW_TASK)
            if not row or row.get("status") != "READBACK_PASS" or row.get("completed_action") != "task-readback" \
                    or not target or target.get("remote_occupancy") not in c.ACTIVE or target.get("terminal_by_readback"):
                return refuse("readback must be closed and recorded before reconciliation")
            if row["readback_result"]["outcome"] == "RUNNING_BY_READBACK":
                target["remote_occupancy"] = "RUNNING_BY_READBACK"
            else:
                target.update(remote_occupancy="RELEASED", terminal_by_readback={
                    "readback_entry": fx.entry, "summary_sha256": row["result_summary_sha256"], **row["readback_result"]})
            row, written = target, c.RAW_TASK
        elif mode == "init":
            if row is not None:
                return refuse("A4 attempt/root was already reserved")
            row = {"status": "LOCKED_NOT_STARTED", "execution_forbidden": True, "attempts_started": 0}
        elif mode == "open":
            if not row or row["status"] != "LOCKED_NOT_STARTED":
                return refuse("one-shot action is not unused and locked")
            row.update(status="OPEN_ONCE", execution_forbidden=False, attempts_started=1, active_action="x")
            if fx.entry == c.RAW_TASK:
                row["remote_occupancy"] = "LAUNCH_UNKNOWN"
        elif mode == "close":
            opened = Path(argv[argv.index("--open-audit") + 1])
            if not row or row["status"] != "OPEN_ONCE" or json.loads(opened.read_bytes())[
                    "policy_sha256_after"] != sha_bytes(before):
                return refuse("close does not bind the audited open policy")
            if fx.record.is_dir() != (started == "yes"):
                return refuse("runner start fact differs")
            row.update(status="CLOSED_PENDING_RESULT" if fx.record.is_dir() else "NOT_RUN_NO_RETRY",
                       execution_forbidden=True, active_action=None)
        else:
            if not row or row["status"] not in {"CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY"} \
                    or "completed_action" in row:
                return refuse("record-result requires close and a new result")
            if row["status"] == "CLOSED_PENDING_RESULT":
                summary = fx.record / "SUMMARY.json"
                if summary.is_file():
                    row["status"] = json.loads(summary.read_bytes())["status"]
                    row["result_summary_sha256"] = "0" * 64 if bad_summary else c.sha(summary)
                    if fx.entry == c.RAW_TASK and row["status"] == "LAUNCHED":
                        row["remote_occupancy"] = "LAUNCHED"
                    if row["status"] == "READBACK_PASS":
                        row["readback_result"] = {"outcome": outcome}
                else:
                    row["status"] = "UNKNOWN_NO_RETRY"
            row.update(completed_action="task-readback" if fx.entry == c.RAW_READBACK else "x",
                       hold_released_by_gate=False)
        policy[written] = row
        after_raw = json.dumps(policy).encode()
        audit = Path(argv[argv.index("--audit") + 1])
        audit.write_text(json.dumps({"mode": mode, "target_entry": written,
                                     "policy_sha256_before": "f" * 64 if fault == "bad_audit" else sha_bytes(before),
                                     "policy_sha256_after": sha_bytes(after_raw)}), encoding="utf-8")
        fx.policy.write_bytes(after_raw)  # the real writer: audit first, then the policy
        if fault == "commit_fail":
            return refuse("synthetic failure after commit")
        if fault == "commit_timeout":
            raise subprocess.TimeoutExpired(argv, 300, output=b"", stderr=b"")
        if fault == "commit_interrupt":
            raise KeyboardInterrupt()
        if after and mode in after:
            after[mode]()
        return Done(0)
    return process, calls


class Fixture:
    def __init__(self, root, label, action, *, policy_edit=None, review=PASS_REVIEW, manifest_edit=None,
                 after_manifest=None, clock_kw=None, quiet_edit=None):
        self.folder = root / label
        self.folder.mkdir()
        self.bind = self.folder / "b"
        self.bind.mkdir()
        for name in FILES:
            shutil.copyfile(ex.BINDINGS / name, self.bind / name)
        if quiet_edit:  # edited before the manifest is written, so the edited bytes are the reviewed ones
            quiet = json.loads((self.bind / "QUIET_CONFIRMATION.json").read_bytes())
            quiet_edit(quiet)
            (self.bind / "QUIET_CONFIRMATION.json").write_bytes(json.dumps(quiet, ensure_ascii=False).encode("utf-8"))
        self.action = action
        plan_path = self.bind / ex.ACTIONS[action][0]
        self.launch_expires = None
        if action == "raw_launch":  # the executed launch's authorization is too close now: a test-only plan
            raw, self.launch_expires = tlp.make(self.bind / "launch_controls")
            plan_path.write_bytes(raw)
        plan = json.loads(plan_path.read_bytes())
        self.entry = plan["entry"]
        policy = json.loads(c.LIVE_POLICY.read_bytes())
        if action in ("upload", "raw_launch"):  # the live policy now holds both; tests start from before them
            policy.pop(c.BUNDLE, None)
            policy.pop(c.RAW_TASK, None)
        self.clocks = self.folder / "k"
        self.clock = make_clock(self.clocks, policy, **(clock_kw or {}))
        if action == "raw_launch":  # the launch depends on the exact bundle upload PASS
            bundle = plan["payload"]["bundle"]
            policy[bundle["entry"]] = {"status": "PASS", "completed_action": "upload", "remote_root": bundle["root"],
                                       "file_sha256": c.file_shas(bundle["files"]), "execution_forbidden": True}
        if policy_edit:
            policy_edit(policy)
        self.policy = self.folder / "policy.json"
        self.policy.write_text(json.dumps(policy), encoding="utf-8")
        rv = self.folder / "rv"
        rv.mkdir()
        self.review = rv / "RESPONSE_TEXT.md"
        self.review.write_bytes(review)
        files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__),
                 **{str(p.resolve()): c.sha(p) for p in (ex.GATE, ex.RUNNER, ex.COEXIST)}}
        for name in FILES:
            files[str((self.bind / name).resolve())] = c.sha(self.bind / name)
        if manifest_edit:
            manifest_edit(files)
        (rv / "REQUEST_RECORD.json").write_text(json.dumps({"files": files}), encoding="utf-8")
        if after_manifest:
            after_manifest(self)
        self.probes, self.vpns = self.folder / "p", self.folder / "v"
        self.record = self.bind / "A4_ACTIONS" / self.entry / "ATTEMPT1"


def run(root, label, *, action="upload", probe=None, vpn=None, policy_edit=None, review=PASS_REVIEW,
        manifest_edit=None, after_manifest=None, live=False, expect_raise=None, start_shift=0, clock_kw=None,
        clock_label=None, quiet_edit=None, **stub_kw):
    fx = Fixture(root, label, action, policy_edit=policy_edit, review=review, manifest_edit=manifest_edit,
                 after_manifest=after_manifest, clock_kw=clock_kw, quiet_edit=quiet_edit)
    stub_kw.setdefault("final", ex.ACTIONS[action][2])
    process, calls = stub(fx, **stub_kw)
    probe_label = (probe or (lambda r: pf.write(r, "q")))(fx.probes)
    vpn_label = (vpn or (lambda r: make_vpn(r)[0]))(fx.vpns)
    CLOCK_SHIFT["seconds"] = start_shift
    raised = None
    try:
        code = ex.main(action, str(fx.review), probe_label, vpn_label, clock_label or fx.clock,
                       policy_path=None if live else fx.policy, process=process, out_root=fx.folder / "out",
                       bindings=fx.bind, probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
    except BaseException as exc:  # noqa: BLE001  (interrupts must be re-raised by the executor after cleanup)
        raised, code = exc, None
    assert (type(raised) if raised else None) is expect_raise, (label, raised, expect_raise)
    assert len(runs_of(fx.folder / "out" / fx.entry)) == 1, label
    out = last_run(fx.folder / "out" / fx.entry)
    method = json.loads((out / "METHOD_RECORD_V1.json").read_bytes())
    steps = json.loads((out / "STEPS.json").read_bytes())
    assert calls.count("runner") <= 1 and calls.count("open") <= 1, (label, calls)
    assert sum(1 for call in calls if call.startswith("close")) == method["close_invocations"] <= 1, (label, calls)
    assert calls.count("runner") == method["runner_invocations"] == (1 if "runner" in calls else 0)
    assert method["wrapper_success"] is (code == 0), (label, code, method["wrapper_success"])
    return code, calls, method, steps, fx


def fx_launch_expires(folder):
    policy = json.loads((folder / "b" / "launch_controls" / "test_raw_task_policy.json").read_bytes())
    return policy["calibration_pilot"]["expires_at"]


def runs_of(base):
    """The run directories of one entry, oldest first (names start with the UTC time)."""
    return sorted(path for path in base.iterdir() if path.is_dir() and path.name.startswith("R2"))


def last_run(base):
    return runs_of(base)[-1]


def failed(code, method):
    assert code in (2, None) and not method["wrapper_success"], method


def stopped(code, calls, method, allowed, needle=""):
    failed(code, method)
    assert calls == allowed, calls
    blob = json.dumps(method, ensure_ascii=False, default=str)
    assert needle in blob, (needle, blob[:2000])
    return (method.get("finalization_stop") or method.get("stop") or method["status"])[:150]


def shift(seconds):
    def apply():
        CLOCK_SHIFT["seconds"] = seconds
    return apply


def main():
    root = HERE / "test-evidence" / ("G%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    cases = {}
    vpn_tool_cases(root, cases)
    real_utcnow = ex.utcnow
    with patch.object(ex, "utcnow", lambda: real_utcnow() + timedelta(seconds=CLOCK_SHIFT["seconds"])):
        run_all(root, cases)
    report = {"status": "PASS", "cases": len(cases), "results": cases, "root": str(root)}
    print(json.dumps(report, indent=1, ensure_ascii=False))


def vpn_tool_cases(root, cases):
    vroot = root / "vpn_tool"
    label, code = make_vpn(vroot, "ok")
    evidence = (vroot / label / "VPN_EVIDENCE_V1.json").read_bytes()
    value = json.loads(evidence)
    record = json.loads((vroot / label / "METHOD_RECORD.json").read_bytes())
    start = json.loads((vroot / label / "BEGIN.json").read_bytes())
    assert code == 0 and c.canonical(value) == evidence and value["require_escalated"] is True
    assert value["argv"] == ["rasdial"] and value["method_sha256"] == c.VPN_METHOD_SHA
    assert value["observed_at_utc"] == record["observed_at_utc"] == vpn_tool.observed_from(start["begin_at_utc"])
    assert value["stdout"] == record["stdout"] == CONNECTED and record["stdout_source"].startswith("transcribed")
    cases["vpn_tool_connected_writes_canonical_evidence_at_begin_time"] = value["observed_at_utc"][-14:]
    for name, kw, needle in (("disconnected", {"stdout": DISCONNECTED}, "没有连接"),
                             ("nonzero_exit", {"code": 1}, '"exit_code": 1'),
                             ("undeclared_escalation", {"escalated": "plain_subprocess"}, "plain_subprocess"),
                             ("finish_after_span", {"finish_delay": vpn_tool.MAX_SPAN + 1}, '"span_seconds": 12')):
        label, code = make_vpn(vroot, name, **kw)
        record = json.loads((vroot / label / "METHOD_RECORD.json").read_bytes())
        assert code == 2 and not (vroot / label / "VPN_EVIDENCE_V1.json").exists() and not record["vpn_check_pass"]
        assert needle in json.dumps(record, ensure_ascii=False), (name, record)
        cases["vpn_tool_%s_no_evidence" % name] = record["vpn_check_pass"]
    for name, call in (("finish_without_begin", lambda: vpn_tool.finish("nobegin", CLAUDE_CALL, 0, vroot / "ok.transcript.txt",
                                                                          root=vroot)),
                       ("finish_twice", lambda: vpn_tool.finish("ok", CLAUDE_CALL, 0, vroot / "ok.transcript.txt",
                                                                root=vroot)),
                       ("begin_twice", lambda: vpn_tool.begin("ok", root=vroot))):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                call()
            raise AssertionError(name + " must fail")
        except (FileExistsError, FileNotFoundError) as exc:
            cases["vpn_tool_%s_refused" % name] = type(exc).__name__
    outside = root / "outside_vpn_root"
    for name, label in (("absolute_path", str(outside)), ("parent_segment", "..\\x"), ("subpath", "a/b"),
                        ("empty", ""), ("dot", ".")):
        try:
            vpn_tool.begin(label, root=vroot)
            raise AssertionError(name + " must be refused")
        except ValueError as exc:
            assert "plain name" in str(exc), exc
        cases["vpn_tool_label_%s_refused" % name] = True
    assert not outside.exists() and not (root / "x").exists()


def gate_matrix(root, cases):
    pre = ["init", "open", "runner"]
    for m_index, mode in enumerate(("init", "open", "close", "record-result")):
        for f_index, fault in enumerate(PRE_WRITE + POST_WRITE):
            label = "g%d%d" % (m_index, f_index)
            raise_type = KeyboardInterrupt if fault in INTERRUPTS else None
            code, calls, method, steps, _ = run(root, label, gate={mode: fault}, expect_raise=raise_type)
            failed(code, method)
            committed = fault in POST_WRITE
            state = method["gate_state"]
            assert method["gate_left_open"] is (mode == "close" and not committed), (label, method["gate_left_open"])
            if mode == "init":
                assert calls == ["init"], (label, calls)
                assert (state.get("status") == "LOCKED_NOT_STARTED") if committed else state == {"entry_present": False}
            elif mode == "open":
                if committed:
                    assert calls == ["init", "open", "close:no", "record-result"], (label, calls)
                    assert method["status"] == "NOT_RUN_NO_RETRY" and state["execution_forbidden"] is True, label
                else:
                    assert calls == ["init", "open"] and state["status"] == "LOCKED_NOT_STARTED", label
                    assert method["close_state"] == "NOT_NEEDED_NO_OPEN_AUDIT", method["close_state"]
            elif mode == "close":
                assert calls == pre + ["close:yes"], (label, calls)
                assert state["status"] == ("CLOSED_PENDING_RESULT" if committed else "OPEN_ONCE"), (label, state)
            else:
                assert calls == pre + ["close:yes", "record-result"], (label, calls)
                assert state["status"] == ("PASS" if committed else "CLOSED_PENDING_RESULT"), (label, state)
                assert state["execution_forbidden"] is True
            if raise_type:
                assert method["interrupted"] is True and any(r["outcome"] == "INTERRUPTED" for r in steps), label
            cases["gate_%s_%s" % (mode, fault)] = state.get("status", "absent")


def run_all(root, cases):
    pre = ["init", "open", "runner"]
    # success
    code, calls, method, steps, _ = run(root, "ok")
    assert code == 0 and calls == pre + ["close:yes", "record-result"], calls
    assert method["final_check"] == "PASS" and not method["record_write_errors"] and method["interrupted"] is False
    assert method["close_invocations"] == 1 and method["gate_left_open"] is False
    cases["upload_all_succeed"] = method["status"]
    code, calls, method, steps, _ = run(root, "lok", action="raw_launch")
    assert code == 0 and method["status"] == "LAUNCHED", method
    approval = json.loads((last_run(root / "lok" / "out" / c.RAW_TASK) / "APPROVAL_V1.json").read_bytes())
    text = approval["user_approval_verbatim"]
    assert "R1 probe q:" in text and "VPN v:" in text and CLAUDE_CALL in text and c.SIGNAL_SCOPE in text
    expected_expiry = (datetime.fromisoformat(fx_launch_expires(root / "lok")) + timedelta(seconds=332)).isoformat()
    assert "execute_delegated_action_v12.py" in text and approval["server_expires_at"] == expected_expiry, (
        approval["server_expires_at"], expected_expiry)
    assert approval["vpn_evidence"]["path"].endswith("VPN_EVIDENCE_V1.json")
    cases["launch_all_succeed"] = method["status"]

    gate_matrix(root, cases)

    # runner outcomes: finalization always runs; the start fact follows the record directory
    for label, behaviour, close, status, raise_type in (
            ("r2", 2, "close:no", "NOT_RUN_NO_RETRY", None),
            ("rt", "timeout", "close:no", "NOT_RUN_NO_RETRY", None),
            ("rs", "startup", "close:no", "NOT_RUN_NO_RETRY", None),
            ("rn", "nosummary", "close:yes", "UNKNOWN_NO_RETRY", None),
            ("ri", "interrupt", "close:no", "NOT_RUN_NO_RETRY", KeyboardInterrupt),
            ("ra", "interrupt_after_record", "close:yes", "UNKNOWN_NO_RETRY", KeyboardInterrupt),
            ("rx", "system_exit_after_record", "close:yes", "UNKNOWN_NO_RETRY", SystemExit)):
        code, calls, method, steps, _ = run(root, label, runner=behaviour, expect_raise=raise_type)
        failed(code, method)
        assert calls == pre + [close, "record-result"] and method["status"] == status, (label, calls, method["status"])
        assert method["gate_state"]["execution_forbidden"] is True
        cases["runner_%s_then_close_and_result" % behaviour] = status
    code, calls, method, steps, _ = run(root, "launch_ri", action="raw_launch", runner="interrupt_after_record",
                                        expect_raise=KeyboardInterrupt)
    assert calls == pre + ["close:yes", "record-result"] and method["status"] == "UNKNOWN_NO_RETRY"
    assert method["gate_state"]["remote_occupancy"] == "LAUNCH_UNKNOWN"
    cases["launch_runner_interrupt_occupancy_kept_unknown"] = method["gate_state"]["remote_occupancy"]

    # B1 (review 5): interrupts before the first close subprocess cannot skip it
    real_sha = ex.c.sha
    hits = {"n": 0}

    def sha_interrupt_once(path, *a, **k):
        if Path(path).name == "POLICY_OPEN_AUDIT_V1.json" and hits["n"] == 0:
            hits["n"] += 1
            raise KeyboardInterrupt()
        return real_sha(path, *a, **k)
    with patch.object(ex.c, "sha", sha_interrupt_once):
        code, calls, method, *_ = run(root, "b1a", expect_raise=KeyboardInterrupt)
    assert hits["n"] == 1 and calls == pre + ["close:yes", "record-result"] and method["status"] == "PASS"
    assert method["final_check"] == "FAIL" and method["deferred_during_close_preparation"], method
    assert method["interrupted"] is True  # review 6 non-blocking: a deferred interrupt sets the top-level flag
    cases["interrupt_while_preparing_close_deferred_close_once"] = method["deferred_during_close_preparation"][0][:40]

    real_write = ex.Executor._write_steps

    def interrupt_recording_of_interrupt(self, raw):
        if self.log and self.log[-1]["step"] == "interrupted" and not getattr(self, "_hit", False):
            self._hit = True
            raise KeyboardInterrupt("second, while recording the first")
        return real_write(self, raw)
    with patch.object(ex.Executor, "_write_steps", interrupt_recording_of_interrupt):
        code, calls, method, *_ = run(root, "b1b", runner="interrupt_after_record", expect_raise=KeyboardInterrupt)
    assert calls == pre + ["close:yes", "record-result"] and method["interrupted"] is True, (calls, method["interrupted"])
    assert method["status"] == "UNKNOWN_NO_RETRY" and method["gate_left_open"] is False
    cases["interrupt_while_recording_interrupt_still_closes"] = method["status"]

    def interrupt_recording_of_error(self, raw):
        if self.log and self.log[-1]["step"] == "unexpected" and not getattr(self, "_hit", False):
            self._hit = True
            raise KeyboardInterrupt("while recording a local error")
        return real_write(self, raw)
    real_fresh = ex.fresh

    def broken(e, ctx, point):
        if point == "before_runner":
            raise RuntimeError("synthetic local error after open")
        return real_fresh(e, ctx, point)
    with patch.object(ex, "fresh", broken), patch.object(ex.Executor, "_write_steps", interrupt_recording_of_error):
        code, calls, method, *_ = run(root, "b1c", expect_raise=KeyboardInterrupt)
    assert calls == ["init", "open", "close:no", "record-result"] and method["interrupted"] is True
    cases["interrupt_while_recording_error_still_closes"] = method["status"]

    def sha_always_interrupt(path, *a, **k):
        if Path(path).name == "POLICY_OPEN_AUDIT_V1.json":
            raise KeyboardInterrupt()
        return real_sha(path, *a, **k)
    with patch.object(ex.c, "sha", sha_always_interrupt):
        code, calls, method, *_ = run(root, "b1d", runner=2, expect_raise=KeyboardInterrupt)
    assert calls == pre and method["close_state"] == "NOT_INVOKED_LOCAL_READS_FAILED" and method["close_invocations"] == 0
    assert method["gate_left_open"] is True and len(method["deferred_during_close_preparation"]) == ex.LOCAL_READ_TRIES
    cases["repeated_interrupts_in_close_preparation_recorded_open"] = method["close_state"]

    code, calls, method, *_ = run(root, "b1e", gate={"close": "unreadable"})
    assert calls == pre + ["close:yes"] and method["gate_left_open"] == "UNKNOWN", method["gate_left_open"]
    cases["policy_unreadable_after_close_gate_state_unknown"] = method["gate_left_open"]

    # interrupt before open: no gate step, method record written, re-raised
    real_check_vpn = ex.check_vpn

    def vpn_interrupt(*a, **k):
        raise KeyboardInterrupt()
    with patch.object(ex, "check_vpn", vpn_interrupt):
        code, calls, method, *_ = run(root, "pi", expect_raise=KeyboardInterrupt)
    stopped(code, calls, method, [], "INTERRUPTED")
    assert method["open_attempted"] is False and method["close_invocations"] == 0
    cases["interrupt_before_open_no_gate"] = method["status"]
    assert ex.check_vpn is real_check_vpn

    # time: probe and VPN evidence rechecked before init, open and the runner
    cases["probe_too_old_before_init"] = stopped(*run(root, "t1", probe=lambda r: pf.write(r, "q", age=721))[:3],
                                                 [], "probe age")
    cases["probe_expires_before_open"] = stopped(*run(root, "t2", after={"init": shift(790)})[:3], ["init"],
                                                 "before_open")
    code, calls, method, *_ = run(root, "t3", after={"open": shift(900)})
    failed(code, method)
    assert calls == ["init", "open", "close:no", "record-result"] and "before_runner" in method["stop"]
    cases["probe_expires_after_open_relocked_no_runner"] = method["status"]
    cases["vpn_too_old_before_init"] = stopped(*run(root, "t4", start_shift=181)[:3], [], "VPN evidence age")
    cases["vpn_too_old_before_open"] = stopped(*run(root, "t5", after={"init": shift(241)})[:3], ["init"],
                                               "VPN evidence age")

    # local exception after open: finalization still runs
    with patch.object(ex, "fresh", broken):
        code, calls, method, *_ = run(root, "e1")
    failed(code, method)
    assert calls == ["init", "open", "close:no", "record-result"] and "LOCAL_ERROR" in method["stop"]
    cases["local_exception_after_open_relocked"] = method["status"]

    # record write failures
    state = {"failed": False}

    def flaky(self, raw):
        if self.log and self.log[-1]["step"] == "runner" and not state["failed"]:
            state["failed"] = True
            raise OSError("synthetic STEPS.json write failure")
        return real_write(self, raw)
    with patch.object(ex.Executor, "_write_steps", flaky):
        code, calls, method, *_ = run(root, "w1")
    failed(code, method)
    assert calls == pre + ["close:yes", "record-result"] and method["record_write_errors"][0]["after_step"] == "runner"
    cases["steps_write_failure_after_runner_still_closes"] = method["record_write_errors"][0]["error"][:60]
    final_writes = {"count": 0}

    def last_write_fails(self, raw):
        if self.log and self.log[-1]["step"] == "final_check":
            final_writes["count"] += 1
            if final_writes["count"] == 2:  # the 1st is note("final_check"); the 2nd is finish()'s own write
                raise OSError("synthetic failure of finish()'s last STEPS.json write")
        return real_write(self, raw)
    with patch.object(ex.Executor, "_write_steps", last_write_fails):
        code, calls, method, *_ = run(root, "w3")
    assert final_writes["count"] == 2 and code == 2 and method["final_check"] == "PASS"
    cases["only_finish_last_steps_write_fails_exit2"] = method["record_write_errors"][0]["error"][:60]
    fx = Fixture(root, "w2", "upload")
    process, calls = stub(fx)
    printed = io.StringIO()

    def no_method(self, raw):
        raise OSError("synthetic method record failure")
    with patch.object(ex.Executor, "_write_method", no_method), contextlib.redirect_stdout(printed):
        code = ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), make_vpn(fx.vpns)[0], fx.clock,
                       policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                       probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
    out_text = printed.getvalue()
    assert code == 2 and calls == pre + ["close:yes", "record-result"]
    assert '"wrapper_success": false' in out_text and '"wrapper_success": true' not in out_text
    assert not (last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").exists()
    cases["method_record_write_failure_printed_false_exit2"] = True

    # final check
    code, calls, method, *_ = run(root, "f1", action="raw_launch", final="LAUNCH_TERMINAL")
    failed(code, method)
    assert method["final_check"] == "FAIL" and method["status"] == "LAUNCH_TERMINAL"
    cases["all_exit0_unexpected_status_fails"] = method["status"]
    code, calls, method, *_ = run(root, "f2", bad_summary=True)
    failed(code, method)
    assert method["status"] == "PASS" and method["final_check"] == "FAIL"
    cases["pass_but_summary_sha_differs_fails"] = method["final_check"]

    # VPN (review 5 B3, review 6 B1/B2): the literal method's one call, bound across its four files
    def tampered(edit_files):
        def maker(r):
            label, _ = make_vpn(r)
            edit_files(r / label)
            return label
        return maker

    def later_evidence_time(folder):  # review 6: a stale record with a newer evidence time
        rewrite(folder / "VPN_EVIDENCE_V1.json",
                lambda v: v.update(observed_at_utc=(datetime.fromisoformat(v["observed_at_utc"])
                                                    + timedelta(minutes=20)).isoformat()))

    def raw_says_disconnected(folder):  # review 6: raw bytes say no connection, the texts say connected
        raw = "No connections\nCommand completed successfully.\n".encode("utf-8")
        (folder / "stdout.txt").write_bytes(raw)
        rewrite(folder / "METHOD_RECORD.json", lambda v: v.update(stdout_sha256=c.digest(raw)))

    def record_time_moved(folder):
        rewrite(folder / "METHOD_RECORD.json", lambda v: v.update(begin_at_utc="2026-11-08T00:00:00+00:00"))

    def finish_far_from_begin(folder):
        rewrite(folder / "METHOD_RECORD.json", lambda v: v.update(
            finish_at_utc=(datetime.fromisoformat(v["begin_at_utc"]) + timedelta(seconds=500)).isoformat()))

    def both_times_moved(folder):  # evidence and record moved together, BEGIN unchanged
        later = lambda v: v.update(observed_at_utc=(datetime.fromisoformat(v["observed_at_utc"])
                                                    + timedelta(minutes=20)).isoformat())
        rewrite(folder / "VPN_EVIDENCE_V1.json", later)
        rewrite(folder / "METHOD_RECORD.json", later)

    def no_begin(folder):
        (folder / "BEGIN.json").unlink()

    def require_escalated_false(folder):
        rewrite(folder / "VPN_EVIDENCE_V1.json", lambda v: v.update(require_escalated=False))

    def escalation_changed(folder):
        rewrite(folder / "METHOD_RECORD.json", lambda v: v.update(escalated_call="plain_subprocess"))

    def noncanonical(folder):
        path = folder / "VPN_EVIDENCE_V1.json"
        path.write_bytes(json.dumps(json.loads(path.read_bytes()), indent=2).encode())

    def reused(folder):
        (folder / "USED_BY.json").write_text("{}", encoding="utf-8")
    for index, (name, maker, needle) in enumerate((
            ("disconnected", lambda r: make_vpn(r, stdout=DISCONNECTED)[0], "VPN_EVIDENCE_V1.json"),
            ("undeclared_escalation", lambda r: make_vpn(r, escalated="plain_subprocess")[0], "VPN_EVIDENCE_V1.json"),
            ("finish_after_span", lambda r: make_vpn(r, finish_delay=vpn_tool.MAX_SPAN + 1)[0], "VPN_EVIDENCE_V1.json"),
            ("evidence_time_later_than_record", tampered(later_evidence_time), "same call"),
            ("raw_stdout_disconnected_texts_connected", tampered(raw_says_disconnected), "bound to its start and stdout"),
            ("record_begin_time_moved", tampered(record_time_moved), "bound to its start and stdout"),
            ("record_finish_outside_span", tampered(finish_far_from_begin), "bound to its start and stdout"),
            ("evidence_and_record_time_moved_together", tampered(both_times_moved), "bound to its start and stdout"),
            ("begin_missing", tampered(no_begin), "BEGIN.json"),
            ("evidence_require_escalated_false", tampered(require_escalated_false), "same call"),
            ("record_escalation_changed", tampered(escalation_changed), "bound to its start and stdout"),
            ("evidence_not_canonical", tampered(noncanonical), "canonical"),
            ("reused", tampered(reused), "already used"),
            ("absent", lambda r: "missing", "BEGIN.json"))):
        cases["vpn_refused_" + name] = stopped(*run(root, "vp%02d" % index, vpn=maker)[:3], [], needle)
    outside = root / "outside_label_target"
    for index, (name, kw) in enumerate((
            ("vpn_label_absolute_path", {"vpn": lambda r: str(outside)}),
            ("vpn_label_parent_segment", {"vpn": lambda r: "..\\v"}),
            ("vpn_label_subpath", {"vpn": lambda r: "v/w"}),
            ("probe_label_absolute_path", {"probe": lambda r: str(outside)}),
            ("probe_label_parent_segment", {"probe": lambda r: "..\\q"}))):
        cases["refused_" + name] = stopped(*run(root, "lb%02d" % index, **kw)[:3], [], "plain name")
    assert not outside.exists()
    code, calls, method, steps, fx = run(root, "vu1")
    assert (fx.vpns / "v" / "USED_BY.json").is_file() and (fx.probes / "q" / "USED_BY.json").is_file()
    cases["probe_and_vpn_claimed_on_use"] = True
    cases["live_policy_refuses_test_inputs"] = stopped(*run(root, "lv1", live=True)[:3], [], "VPN_CHECKS")

    # B2 (review 5): the review must cover the plan and the approval texts actually used
    def drift_plan(fx):
        path = fx.bind / "UPLOAD_FINAL.json"
        plan = json.loads(path.read_bytes())
        plan["limits"]["action_seconds"] = 240
        path.write_bytes(c.canonical(plan))
        c.validate_plan(plan)  # a valid variant, as in the review's example

    def drift_texts(fx):
        path = fx.bind / "APPROVAL_TEXTS.json"
        texts = json.loads(path.read_bytes())
        texts["upload"] = texts["upload"] + " (edited)"
        assert texts["upload"].endswith(" (edited)")
        path.write_bytes(json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    exe = str(Path(ex.__file__).resolve())
    for index, (name, kw) in enumerate((
            ("plan_drift_valid_limit_variant", {"after_manifest": drift_plan}),
            ("approval_texts_drift", {"after_manifest": drift_texts}),
            ("record_without_plan", {"manifest_edit": lambda f: [f.pop(k) for k in list(f) if k.endswith("FINAL.json")]}),
            ("record_without_texts", {"manifest_edit": lambda f: [f.pop(k) for k in list(f) if k.endswith("TEXTS.json")]}),
            ("record_without_executor", {"manifest_edit": lambda f: f.pop(exe)}),
            ("record_older_executor", {"manifest_edit": lambda f: f.update({exe: "0" * 64})}),
            ("record_without_request", {"manifest_edit": lambda f: [f.pop(k) for k in list(f) if k.endswith(".md")]}))):
        cases["review_refused_" + name] = stopped(*run(root, "rb%02d" % index, **kw)[:3], [], "request record")

    # review verdict line
    review_refusals = {
        "block": b"VERDICT: BLOCK\n",
        "block_then_quoted_pass": b"VERDICT: BLOCK\n\nPrevious review:\n    VERDICT: PASS\n",
        "fenced_pass_after_block": b"VERDICT: BLOCK\n```\nVERDICT: PASS\n```\n",
        "pass_or_block": b"VERDICT: PASS/BLOCK\n",
        "conditional_pass": b"VERDICT: PASS (conditional)\n",
        "pass_then_second_verdict": b"VERDICT: PASS\n\n- Verdict: BLOCK for B1\n",
        "lowercase": b"verdict: pass\n",
        "pass_not_first": b"Summary first.\nVERDICT: PASS\n",
        "chinese_suffix": "VERDICT: PASS。0 项阻断\n".encode("utf-8"),
    }
    for index, (name, raw) in enumerate(review_refusals.items()):
        cases["review_refused_" + name] = stopped(*run(root, "rv%02d" % index, review=raw)[:3], [], "review")
    for index, (name, raw) in enumerate((("bold_pass", b"**VERDICT: PASS**\n\nok\n"),
                                         ("blank_lines_first", b"\n\n  VERDICT: PASS  \n\nok\n"),
                                         ("verdict_heading_without_colon", b"VERDICT: PASS\n\n## Verdict rationale\nok\n"),
                                         ("inline_mention", b"VERDICT: PASS\n\nReview 5's VERDICT: BLOCK is resolved.\n"))):
        code, calls, method, *_ = run(root, "ra%02d" % index, review=raw)
        assert code == 0, (name, method)
        cases["review_accepted_" + name] = method["status"]

    # policy prechecks
    def active(policy):
        policy["a4_dummy"] = {"remote_occupancy": "LAUNCHED", "execution_forbidden": True}

    def present(policy):
        policy[c.BUNDLE] = {"status": "LOCKED_NOT_STARTED", "execution_forbidden": True}

    def no_bundle(policy):
        policy.pop(c.BUNDLE)
    cases["active_occupancy_refused"] = stopped(*run(root, "p1", policy_edit=active)[:3], [], "active occupancies")
    cases["entry_present_refused"] = stopped(*run(root, "p2", policy_edit=present)[:3], [], "already present")
    cases["launch_without_bundle_pass_refused"] = stopped(
        *run(root, "p3", action="raw_launch", policy_edit=no_bundle)[:3], [], "bundle upload PASS")

    # approval precheck with a stale clock: refused before any gate step
    cases["stale_clock_refused_before_gate"] = stopped(
        *run(root, "k1", clock_kw={"local_before": "2026-11-06T00:00:00+00:00"})[:3], [], "clock is stale")

    # clock input (v8): bound policy entry -> SUMMARY.json -> clock_measurement.json
    def other_result(attempt):
        rewrite(attempt / "clock_measurement.json", lambda v: v.update(server_clock_offset_seconds=-100))
    for index, (name, kw, needle) in enumerate((
            ("clock_label_path", {"clock_label": "..\\clk"}, "plain name"),
            ("clock_entry_absent", {"clock_label": "nosuchclock"}, "recorded PASS"),
            ("clock_entry_not_pass", {"clock_kw": {"edit_row": lambda r: r.update(result_status="FAIL")}}, "recorded PASS"),
            ("clock_root_mismatch", {"clock_kw": {"edit_row": lambda r: r.update(bound_record_root="D:\\elsewhere")}},
             "recorded PASS"),
            ("clock_summary_sha_mismatch", {"clock_kw": {"edit_row": lambda r: r["result_history"][0].update(
                summary_sha256="0" * 64)}}, "recorded summary"),
            ("clock_measurement_not_summary_result", {"clock_kw": {"edit_files": other_result}}, "recorded summary"))):
        cases["refused_" + name] = stopped(*run(root, "ck%02d" % index, **kw)[:3], [], needle)
    cases["live_policy_refuses_test_clock_root"] = stopped(*run(root, "lv2", live=True)[:3], [], "CLOCK_GENERIC_V1")

    # raw readback (v8): reconcile after READBACK_PASS; exactly its own target may be active
    rb = ["init", "open", "runner", "close:yes", "record-result"]
    code, calls, method, steps, fx = run(root, "rb1", action="raw_readback")
    target = json.loads(fx.policy.read_bytes())[c.RAW_TASK]
    assert code == 0 and calls == rb + ["reconcile"] and method["status"] == "READBACK_PASS", (calls, method["status"])
    assert target["remote_occupancy"] == "RELEASED" and target["terminal_by_readback"]["outcome"] == "COMPLETE"
    assert method["readback_outcome"] == "COMPLETE" and method["target_state"]["remote_occupancy"] == "RELEASED"
    approval = json.loads((last_run(fx.folder / "out" / c.RAW_READBACK) / "APPROVAL_V1.json").read_bytes())
    assert all(scope in approval["user_approval_verbatim"] for scope in (c.PROC_SCOPE, c.UNKNOWN_SCOPE,
                                                                          ex.c.LOG_SCOPE))
    cases["readback_complete_reconciled_released"] = target["terminal_by_readback"]["outcome"]
    code, calls, method, steps, fx = run(root, "rb2", action="raw_readback", outcome="FAILED")
    assert code == 0 and calls == rb + ["reconcile"] and method["readback_outcome"] == "FAILED"
    cases["readback_failed_outcome_is_terminal_and_released"] = method["target_state"]["remote_occupancy"]
    code, calls, method, steps, fx = run(root, "rb3", action="raw_readback", outcome="RUNNING_BY_READBACK")
    failed(code, method)
    assert calls == rb + ["reconcile"] and method["final_check"] == "FAIL"
    assert method["target_state"]["remote_occupancy"] == "RUNNING_BY_READBACK"
    cases["readback_still_running_not_success"] = method["target_state"]["remote_occupancy"]
    code, calls, method, steps, fx = run(root, "rb4", action="raw_readback", final="READBACK_FAILED")
    failed(code, method)
    assert calls == rb and method["status"] == "READBACK_FAILED"
    assert json.loads(fx.policy.read_bytes())[c.RAW_TASK]["remote_occupancy"] == "LAUNCHED"
    cases["readback_failed_no_reconcile_occupancy_kept"] = method["status"]
    # review 8 B2: what reconcile did is read from its audit and the policy, never from its exit status
    for index, (fault, outcome, state) in enumerate((
            (2, "COMPLETE", "NOT_COMMITTED"), ("timeout", "COMPLETE", "NOT_COMMITTED"),
            ("startup", "COMPLETE", "NOT_COMMITTED"), ("interrupt", "COMPLETE", "NOT_COMMITTED"),
            ("unreadable", "COMPLETE", "UNVERIFIABLE"),
            ("commit_fail", "COMPLETE", "COMMITTED_RELEASED"), ("commit_timeout", "COMPLETE", "COMMITTED_RELEASED"),
            ("bad_audit", "COMPLETE", "COMMITTED_RELEASED"), ("commit_interrupt", "COMPLETE", "COMMITTED_RELEASED"),
            ("commit_fail", "RUNNING_BY_READBACK", "COMMITTED_RUNNING_BY_READBACK"))):
        raise_type = KeyboardInterrupt if fault in INTERRUPTS else None
        code, calls, method, steps, fx = run(root, "rr%02d" % index, action="raw_readback", gate={"reconcile": fault},
                                             outcome=outcome, expect_raise=raise_type)
        failed(code, method)
        assert calls == rb + ["reconcile"] and method["reconcile_invoked"] is True, (fault, calls)
        assert method["reconcile_state"] == state, (fault, method["reconcile_state"])
        target = method["target_state"]
        if state == "UNVERIFIABLE":
            assert "unreadable" in target, target
        else:
            policy_target = json.loads(fx.policy.read_bytes())[c.RAW_TASK]
            assert target["remote_occupancy"] == policy_target["remote_occupancy"], (target, policy_target)
            assert target["terminal_by_readback"] == policy_target.get("terminal_by_readback")
        if state == "COMMITTED_RELEASED":
            assert target["remote_occupancy"] == "RELEASED" and target["terminal_by_readback"]["outcome"] == "COMPLETE"
        cases["readback_reconcile_%s_%s" % (fault, outcome.lower())] = state

    def target_not_active(policy):
        policy[c.RAW_TASK]["remote_occupancy"] = "RELEASED"

    def extra_active(policy):
        policy["a4_dummy"] = {"remote_occupancy": "LAUNCHED", "execution_forbidden": True}
    cases["readback_without_active_target_refused"] = stopped(
        *run(root, "ra1", action="raw_readback", policy_edit=target_not_active)[:3], [], "active occupancies")
    cases["readback_with_other_active_occupancy_refused"] = stopped(
        *run(root, "ra2", action="raw_readback", policy_edit=extra_active)[:3], [], "active occupancies")
    cases["readback_entry_present_refused"] = stopped(*run(root, "ra3", action="raw_readback", policy_edit=lambda p: p.update(
        {c.RAW_READBACK: {"status": "LOCKED_NOT_STARTED", "execution_forbidden": True}}))[:3], [], "already present")

    # probes
    probe_cases = {
        "reuse": None,
        "future": lambda r: pf.write(r, "q", age=-120),
        "failed": lambda r: pf.write(r, "q", outcome="NONZERO_EXIT"),
        "argv": lambda r: pf.write(r, "q", argv=["ssh", "host", "true"]),
        "no_inspection": lambda r: pf.write(r, "q", inspect=False),
        "inspection_blocked": lambda r: pf.write(r, "q", verdict="STOP"),
        "inspection_other_bytes": lambda r: pf.write(r, "q", inspected_sha="0" * 64),
        "unknown_process": lambda r: pf.write(r, "q", raw=pf.stdout(extra=[
            "3150000 1 3150000 S 00:10 python3 /usr/bin/python3 occupied_wait.py"])),
        "cl106_not_allowlisted": lambda r: pf.write(r, "q", raw=pf.stdout(extra=[
            "3150001 1 3150001 S 00:10 python3 /usr/bin/python3 job_repack.py"])),
        "second_sshd": lambda r: pf.write(r, "q", raw=pf.stdout(sshd=2)),
        "chain_break": lambda r: pf.write(r, "q", raw=pf.stdout(chain_break=True)),
        "same_account_gpu": lambda r: pf.write(r, "q", raw=pf.stdout(apps=("3142432, 17042", "2830719, 900"))),
        "no_gpu_section": lambda r: pf.write(r, "q", raw=pf.stdout().replace(b"===APPS\n", b"")),
        "two_gpu_lines": lambda r: pf.write(r, "q", raw=pf.stdout(gpu="1, 2, 3\n4, 5, 6")),
        "duplicate_session_row": lambda r: pf.write(r, "q", raw=pf.stdout(extra=[
            "2930000 1 2930000 Ss 00:10 pipewire /usr/bin/pipewire"])),
    }
    for index, (name, maker) in enumerate(probe_cases.items()):
        if name == "reuse":
            def maker(r):
                label = pf.write(r, "q")
                (r / label / "USED_BY.json").write_text("{}", encoding="utf-8")
                return label
        cases["probe_" + name] = stopped(*run(root, "pr%02d" % index, probe=maker)[:3], [], "probe")

    def gpu_low(r):
        return pf.write(r, "q", raw=pf.stdout(gpu="24000, 32607, 50"))
    cases["probe_launch_gpu_below_rule"] = stopped(*run(root, "pg1", action="raw_launch", probe=gpu_low)[:3], [],
                                                   "start rule")
    code, calls, method, *_ = run(root, "pg2", probe=gpu_low)
    assert code == 0, method
    cases["upload_not_bound_by_gpu_rule"] = method["status"]

    # a second invocation after a completed first: a new run directory, refused before any process (INIT_CLAIM exists; the
    # policy); the first run's records untouched
    fx = Fixture(root, "again", "upload")
    process, calls = stub(fx)
    assert ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), make_vpn(fx.vpns)[0], fx.clock,
                   policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                   probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks) == 0
    first_dir = last_run(fx.folder / "out" / fx.entry)
    first = {p.name: p.read_bytes() for p in first_dir.iterdir()}
    calls.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        code = ex.main("upload", str(fx.review), pf.write(fx.probes, "q2"), make_vpn(fx.vpns, "v2")[0], fx.clock,
                       policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                       probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
    second = json.loads((last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").read_bytes())
    assert code == 2 and calls == [] and "already claimed" in second["stop"], second
    assert len(runs_of(fx.folder / "out" / fx.entry)) == 2
    assert {p.name: p.read_bytes() for p in first_dir.iterdir()} == first
    cases["second_invocation_refused_by_init_claim_first_untouched"] = second["stop"][:60]

    # review 8 B1: a refusal before any gate step (task still visible) never blocks a later run with new inputs
    watchdog_row = ("3300000 1 3300000 S 02:00 python3 /mnt/disk1/thsxw/skillformer_obs_boundary_v1/venv/bin/python3 -I "
                    "-B a4_detached_supervisor_v13.py watchdog a4_raw_task_20261108_v1")
    for action, pre_calls in (("raw_readback", ["init", "open", "runner", "close:yes", "record-result", "reconcile"]),
                              ("upload", ["init", "open", "runner", "close:yes", "record-result"])):
        fx = Fixture(root, "b" + action[4:6], action)
        process, calls = stub(fx, final=ex.ACTIONS[action][2])
        with contextlib.redirect_stdout(io.StringIO()):
            code = ex.main(action, str(fx.review), pf.write(fx.probes, "busy", raw=pf.stdout(extra=[watchdog_row])),
                           make_vpn(fx.vpns, "v1")[0], fx.clock, policy_path=fx.policy, process=process,
                           out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes, vpn_root=fx.vpns,
                           clock_root=fx.clocks)
        busy = json.loads((last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").read_bytes())
        assert code == 2 and calls == [] and "unrecognized same-account process" in busy["stop"], busy["stop"]
        before = fx.policy.read_bytes()
        assert json.loads(before).get(fx.entry) is None
        assert not (fx.record.parent / ex.INIT_CLAIM).exists()  # a refusal before the claim leaves nothing behind
        with contextlib.redirect_stdout(io.StringIO()):
            code = ex.main(action, str(fx.review), pf.write(fx.probes, "clear"), make_vpn(fx.vpns, "v2")[0], fx.clock,
                           policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                           probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
        done = json.loads((last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").read_bytes())
        assert code == 0 and calls == pre_calls and done["wrapper_success"], (calls, done.get("stop"))
        assert len(runs_of(fx.folder / "out" / fx.entry)) == 2
        cases["busy_then_clear_%s_one_gate_chain" % action] = done["status"]

    # review 9 B1: one init per entry, ever (INIT_CLAIM before the first init, kept whatever init does)
    def second_run(fx, label, **patches):
        process_b, calls_b = stub(fx, final=ex.ACTIONS[fx.action][2])
        with contextlib.redirect_stdout(io.StringIO()):
            code_b = ex.main(fx.action, str(fx.review), pf.write(fx.probes, label), make_vpn(fx.vpns, "v" + label)[0],
                             fx.clock, policy_path=fx.policy, process=process_b, out_root=fx.folder / "out",
                             bindings=fx.bind, probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
        method_b = json.loads((last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").read_bytes())
        return code_b, calls_b, method_b

    for action, chain in (("raw_readback", ["init", "open", "runner", "close:yes", "record-result", "reconcile"]),
                          ("upload", ["init", "open", "runner", "close:yes", "record-result"])):
        fx = Fixture(root, "i" + action[4:6], action)
        seen = {}

        def interleave():
            seen["b"] = second_run(fx, "b")
        process, calls = stub(fx, final=ex.ACTIONS[action][2], on_init=interleave)
        with contextlib.redirect_stdout(io.StringIO()):
            code = ex.main(action, str(fx.review), pf.write(fx.probes, "a"), make_vpn(fx.vpns, "va")[0], fx.clock,
                           policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                           probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
        code_b, calls_b, method_b = seen["b"]
        method_a = json.loads((runs_of(fx.folder / "out" / fx.entry)[0] / "METHOD_RECORD_V1.json").read_bytes())
        policy = json.loads(fx.policy.read_bytes())
        assert code == 0 and calls == chain and method_a["wrapper_success"], (calls, method_a.get("stop"))
        assert code_b == 2 and calls_b == [] and "already claimed" in method_b["stop"], (calls_b, method_b["stop"])
        assert policy[fx.entry]["status"] == ex.ACTIONS[action][2]
        if action == "raw_readback":
            assert policy[c.RAW_TASK]["remote_occupancy"] == "RELEASED"
        cases["interleaved_second_run_never_reaches_gate_%s" % action] = method_b["stop"][:50]

    fx = Fixture(root, "iex", "upload")
    process, calls = stub(fx)
    real_lexists = ex.os.path.lexists
    (fx.record.parent).mkdir(parents=True, exist_ok=True)
    (fx.record.parent / ex.INIT_CLAIM).write_text("{}", encoding="utf-8")  # another run's claim, made after our check
    with patch.object(ex.os.path, "lexists", lambda p: False if Path(p).name == ex.INIT_CLAIM else real_lexists(p)):
        with contextlib.redirect_stdout(io.StringIO()):
            code = ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), make_vpn(fx.vpns)[0], fx.clock,
                           policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                           probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
    method = json.loads((last_run(fx.folder / "out" / fx.entry) / "METHOD_RECORD_V1.json").read_bytes())
    assert code == 2 and calls == [] and method["stop"].startswith("init_claim: FileExistsError"), method["stop"]
    cases["exclusive_claim_create_refuses_concurrent_run"] = method["stop"][:50]

    for index, fault in enumerate((2, "timeout", "interrupt", "commit_fail")):
        fx = Fixture(root, "if%d" % index, "upload")
        process, calls = stub(fx, gate={"init": fault})
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), make_vpn(fx.vpns)[0], fx.clock,
                        policy_path=fx.policy, process=process, out_root=fx.folder / "out", bindings=fx.bind,
                        probe_root=fx.probes, vpn_root=fx.vpns, clock_root=fx.clocks)
        except KeyboardInterrupt:
            assert fault == "interrupt"
        assert calls == ["init"] and (fx.record.parent / ex.INIT_CLAIM).is_file()
        code_b, calls_b, method_b = second_run(fx, "r")
        assert code_b == 2 and calls_b == [] and "already claimed" in method_b["stop"], method_b["stop"]
        cases["failed_init_%s_no_second_init" % fault] = method_b["stop"][:50]

    # parse_probe on the real 02:18 probe bytes
    real_v1 = (HERE / "SERVER_PROBES/pre_upload_20261108T0220/stdout.txt").read_text(encoding="utf-8")
    try:
        ex.parse_probe(real_v1)
        raise AssertionError("v1 probe output must not pass")
    except ValueError as exc:
        cases["real_v1_probe_output_refused"] = str(exc)[:100]
    summary = ex.parse_probe(real_v1.replace("/bin/sh -c ", "/bin/sh -ec "), gpu_needed_mib=9216)
    assert summary["gpu_free_mib"] == 15533 and len(summary["allowed_others"]) == 9, summary
    cases["real_output_with_v2_command_passes"] = summary["gpu_free_mib"]

    coexistence_cases(root, cases)
    quiet_cases(root, cases)

    # the real review responses (the executor's guarded() refuses ValueError and OSError alike)
    for name, path in (("api_binding_review_attempt4", HERE / "API_BINDING_REVIEW_ATTEMPT4/RESPONSE_TEXT.md"),
                       ("codex_binding_review_attempt5", HERE / "CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md"),
                       ("codex_binding_review_attempt6", HERE / "CODEX_BINDING_REVIEW_ATTEMPT6/RESPONSE_TEXT.md"),
                       ("codex_fix4_pass_without_request_record", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md")):
        try:
            ex.check_review(path, {})
            raise AssertionError(name + " must be refused")
        except (ValueError, OSError) as exc:
            cases["real_%s_refused" % name] = str(exc)[:60]


def coexistence_cases(root, cases):
    """v11: the readback alongside CL107 (probe allow-list, approval fields, review binding) and the v21 check."""
    rb = ["init", "open", "runner", "close:yes", "record-result", "reconcile"]
    code, calls, method, steps, fx = run(root, "cx1", action="raw_readback", probe=cl107_probe)
    approval = json.loads((last_run(fx.folder / "out" / c.RAW_READBACK) / "APPROVAL_V1.json").read_bytes())
    assert code == 0 and calls == rb and method["wrapper_success"], (calls, method.get("stop"))
    assert approval[c.RUNNING] is True and approval[c.GPU_QUIET] is True, approval
    assert approval["coexistence_decision_path"] == str((fx.bind / "COEXISTENCE_DECISION_V1.json").resolve())
    assert approval["coexistence_other_mainline_job_name"] == "CL107 (unitraj_av2_v1 task_CL107_formal_v3)"
    assert "6 CL107 processes seen" in approval["user_approval_verbatim"], approval["user_approval_verbatim"][-400:]
    cases["readback_alongside_cl107_running_and_gpu_true_bound"] = approval["coexistence_decision_sha256"][:12]

    code, calls, method, steps, fx = run(root, "cx2", action="raw_readback")
    approval = json.loads((last_run(fx.folder / "out" / c.RAW_READBACK) / "APPROVAL_V1.json").read_bytes())
    assert code == 0 and approval[c.RUNNING] is False and approval[c.GPU_QUIET] is False
    assert all(approval[field] is None for field in c.COEXISTENCE)
    cases["readback_without_cl107_takes_the_v20_path"] = True

    cases["upload_with_cl107_refused"] = stopped(*run(root, "cx3", probe=cl107_probe)[:3], [], "unrecognized")
    for index, (name, kw, needle) in enumerate((
            ("cl107_args_changed", {"edit": lambda a: a.replace("formal-s20261006-v3", "formal-s20261006-v4")},
             "unrecognized"),
            ("cl107_too_many_workers", {"workers": 9}, "more coexisting processes"),
            ("other_same_account_gpu_process", {"gpu_pid": 2830719}, "same-account process on the GPU"))):
        cases["readback_refused_" + name] = stopped(
            *run(root, "cy%d" % index, action="raw_readback", probe=lambda r, kw=kw: cl107_probe(r, **kw))[:3], [],
            needle)
    for index, (name, edit) in enumerate((
            ("record_without_gate_v21", lambda f: f.pop(str(ex.GATE.resolve()))),
            ("record_without_runner_v21", lambda f: f.pop(str(ex.RUNNER.resolve()))),
            ("record_without_coexist_v21", lambda f: f.pop(str(ex.COEXIST.resolve()))),
            ("record_without_decision", lambda f: [f.pop(k) for k in list(f) if k.endswith("DECISION_V1.json")]),
            ("record_without_processes", lambda f: [f.pop(k) for k in list(f) if k.endswith("PROCESSES.json")]))):
        cases["review_refused_" + name] = stopped(*run(root, "cz%d" % index, action="raw_readback",
                                                       manifest_edit=edit)[:3], [], "request record")

    def reply_drift(fx):
        (fx.bind / "OTHER_MAINLINE_REPLY_V1.md").write_bytes(b"edited reply\n")
    cases["review_refused_reply_drift"] = stopped(*run(root, "cz9", action="raw_readback",
                                                       after_manifest=reply_drift)[:3], [], "request record")

    # unit table for the v21 check itself (the v20 function is replaced by a recorder)
    k = ex.coexist
    seen = []

    def recorder(approval, plan, plan_sha, request_sha, *, at_open):
        seen.append(dict(approval))
        return "V20_RESULT"
    good_dir = root / "unit"
    good_dir.mkdir()
    (good_dir / "COEXISTENCE_DECISION_V1.json").write_bytes((ex.BINDINGS / "COEXISTENCE_DECISION_V1.json").read_bytes())
    (good_dir / "OTHER_MAINLINE_REPLY_V1.md").write_bytes((ex.BINDINGS / "OTHER_MAINLINE_REPLY_V1.md").read_bytes())
    decision = json.loads((good_dir / "COEXISTENCE_DECISION_V1.json").read_bytes())
    base = {c.RUNNING: True, c.GPU_QUIET: True, "marker": "kept",
            "coexistence_decision_path": str((good_dir / "COEXISTENCE_DECISION_V1.json").resolve()),
            "coexistence_decision_sha256": c.sha(good_dir / "COEXISTENCE_DECISION_V1.json"),
            "coexistence_other_mainline_job_name": decision["other_mainline_job_name"],
            "coexistence_user_decision_verbatim": decision["user_coexistence_decision_verbatim"],
            "coexistence_other_mainline_reply_sha256": decision["other_mainline_reply_sha256"]}
    readback, launch = {"action": "task-readback"}, {"action": "task-launch"}
    with patch.object(k, "_V20_VALIDATE", recorder):
        assert k.validate_approval(dict(base), readback, "p", "r", at_open=True) == "V20_RESULT"
        assert seen[-1][c.GPU_QUIET] is False and seen[-1]["marker"] == "kept" and seen[-1][c.RUNNING] is True
        cases["v21_readback_with_bound_job_runs_v20_on_gpu_false_view"] = True
        quiet = dict(base, **{c.GPU_QUIET: False})
        assert k.validate_approval(quiet, launch, "p", "r", at_open=True) == "V20_RESULT" and seen[-1] == quiet
        cases["v21_gpu_false_passes_through_unchanged"] = True
        refusals = {
            "launch_with_gpu_job": (dict(base), launch),
            "upload_with_gpu_job": (dict(base), {"action": "upload"}),
            "running_false": (dict(base, **{c.RUNNING: False}), readback),
            "decision_sha_differs": (dict(base, coexistence_decision_sha256="0" * 64), readback),
            "job_name_differs": (dict(base, coexistence_other_mainline_job_name="WK"), readback),
        }
        for name, (approval, plan) in refusals.items():
            count = len(seen)
            try:
                k.validate_approval(approval, plan, "p", "r", at_open=True)
                raise AssertionError(name + " must be refused")
            except ValueError as exc:
                assert len(seen) == count, name  # the v20 function was never reached
                cases["v21_refused_" + name] = str(exc)[:60]
        (good_dir / "OTHER_MAINLINE_REPLY_V1.md").write_bytes(b"other bytes\n")
        try:
            k.validate_approval(dict(base), readback, "p", "r", at_open=True)
            raise AssertionError("reply drift must be refused")
        except ValueError as exc:
            cases["v21_refused_reply_sha_differs"] = str(exc)[:60]
        (good_dir / "OTHER_MAINLINE_REPLY_V1.md").unlink()
        try:
            k.validate_approval(dict(base), readback, "p", "r", at_open=True)
            raise AssertionError("missing reply must be refused")
        except ValueError as exc:
            cases["v21_refused_reply_missing"] = str(exc)[:60]
    with patch.dict(k.PINS, {"a4_action_gate_v20.py": "0" * 64}):
        try:
            k.require_pinned("a4_action_gate_v20.py")
            raise AssertionError("a changed v20 file must be refused")
        except RuntimeError as exc:
            cases["v21_refuses_changed_v20_file"] = str(exc)[:60]
    assert ex.c.validate_approval is k.validate_approval


def quiet_at(minutes_ago, minutes=None):
    """A quiet_edit that moves the window start `minutes_ago` minutes before now (and optionally its length)."""
    def edit(quiet):
        CLOCK_SHIFT["seconds"] = 0  # run() resets the shift to 0 after the fixture; a leftover shift must not leak in
        quiet["window_start_utc"] = (ex.utcnow() - timedelta(minutes=minutes_ago)).isoformat()
        if minutes is not None:
            quiet["minutes"] = minutes
    return edit


def quiet_cases(root, cases):
    """v12: the quiet-window field comes only from the bound user confirmation (Codex review 11)."""
    rb = ["init", "open", "runner", "close:yes", "record-result", "reconcile"]
    bound = json.loads((ex.BINDINGS / "QUIET_CONFIRMATION.json").read_bytes())
    assert bound["user_answer_verbatim"] == "至少4天" and bound["minutes"] == 5760
    CLOCK_SHIFT["seconds"] = 0
    before = ex.utcnow()
    code, calls, method, steps, fx = run(root, "qw1", action="raw_readback", probe=cl107_probe, quiet_edit=quiet_at(100))
    after = ex.utcnow()
    assert code == 0 and calls == rb, (calls, method.get("stop"))
    approval = json.loads((last_run(fx.folder / "out" / c.RAW_READBACK) / "APPROVAL_V1.json").read_bytes())
    start = before - timedelta(minutes=100)  # the edit ran between `before` and the run
    low = int((5760 * 60 - (after - start).total_seconds()) // 60)
    high = int((5760 * 60 - (before - start).total_seconds()) // 60)
    assert low <= approval[c.QUIET] <= high and approval[c.QUIET] in (5659, 5660), (approval[c.QUIET], low, high)
    note = [row for row in steps if row["step"] == "quiet_window"]
    assert len(note) == 1 and note[0]["remaining_minutes"] == approval[c.QUIET], note
    needed = note[0]["needed_minutes"]
    text = approval["user_approval_verbatim"]
    quiet_sha = c.sha(fx.bind / "QUIET_CONFIRMATION.json")
    assert ("answer verbatim \"至少4天\", covers 5760 minutes" in text and quiet_sha in text
            and "%d minutes remain at approval, at least the %d this action needs" % (approval[c.QUIET], needed) in text
            and text.count("至少4天") >= 2 and "the only basis of the quiet-window field for this action (the standing "
            "R1 guarantee covered our training and is not used for it)" in text), text[-600:]
    fresh_rows = [row for row in steps if row["step"].startswith("fresh_")]
    assert [row["quiet_left_seconds"] is not None for row in fresh_rows] == [False, True, True, True], fresh_rows
    cases["readback_quiet_field_is_floor_of_remaining_window"] = approval[c.QUIET]
    cases["readback_approval_text_carries_answer_and_window"] = quiet_sha[:12]
    cases["quiet_window_rechecked_at_init_open_runner"] = len(fresh_rows)

    code, calls, method, steps, fx = run(root, "qw2")
    approval = json.loads((last_run(fx.folder / "out" / fx.entry) / "APPROVAL_V1.json").read_bytes())
    real_left = int((5760 * 60 - (ex.utcnow() - datetime.fromisoformat(bound["window_start_utc"])).total_seconds()) // 60)
    assert code == 0 and real_left <= approval[c.QUIET] <= real_left + 1, (approval[c.QUIET], real_left)
    cases["upload_quiet_field_from_bound_record_not_constant"] = approval[c.QUIET]

    def drop(fx):
        (fx.bind / "QUIET_CONFIRMATION.json").unlink()
    cases["cl107_decision_alone_without_quiet_confirmation_no_init"] = stopped(
        *run(root, "qw3", action="raw_readback", probe=cl107_probe, after_manifest=drop)[:3], [], "QUIET_CONFIRMATION")
    cases["quiet_confirmation_not_in_review_record_refused"] = stopped(*run(
        root, "qw4", action="raw_readback", probe=cl107_probe,
        manifest_edit=lambda f: [f.pop(k) for k in list(f) if k.endswith("QUIET_CONFIRMATION.json")])[:3], [],
        "request record")

    def drift(fx):
        quiet = json.loads((fx.bind / "QUIET_CONFIRMATION.json").read_bytes())
        quiet["minutes"] = 99999
        (fx.bind / "QUIET_CONFIRMATION.json").write_bytes(json.dumps(quiet).encode("utf-8"))
    cases["quiet_confirmation_drift_after_review_refused"] = stopped(
        *run(root, "qw5", action="raw_readback", probe=cl107_probe, after_manifest=drift)[:3], [], "request record")
    for index, (name, edit) in enumerate((
            ("minutes_bool", lambda q: q.update(minutes=True)),
            ("minutes_string", lambda q: q.update(minutes="5760")),
            ("minutes_zero", lambda q: q.update(minutes=0)),
            ("answer_blank", lambda q: q.update(user_answer_verbatim=" ")),
            ("question_missing", lambda q: q.pop("question_verbatim")),
            ("schema_differs", lambda q: q.update(schema="other")),
            ("start_without_timezone", lambda q: q.update(window_start_utc="2026-11-08T10:15:00")))):
        needle = "timezone" if name == "start_without_timezone" else "quiet confirmation fields differ"
        cases["quiet_confirmation_refused_" + name] = stopped(
            *run(root, "qm%d" % index, action="raw_readback", probe=cl107_probe, quiet_edit=edit)[:3], [], needle)
    cases["quiet_window_too_short_no_init"] = stopped(
        *run(root, "qs1", action="raw_readback", probe=cl107_probe, quiet_edit=quiet_at(10, minutes=60))[:3], [],
        "quiet confirmation leaves")
    cases["quiet_window_expired_no_init"] = stopped(
        *run(root, "qs2", action="raw_readback", probe=cl107_probe, quiet_edit=quiet_at(5761))[:3], [],
        "quiet confirmation leaves")
    cases["quiet_window_future_start_no_init"] = stopped(
        *run(root, "qs3", action="raw_readback", probe=cl107_probe, quiet_edit=quiet_at(-10))[:3], [],
        "quiet confirmation leaves")
    # a window of exactly needed + 1 minutes passes at approval and runs out 61 s later
    cases["quiet_window_runs_out_before_open"] = stopped(*run(
        root, "qs4", action="raw_readback", probe=cl107_probe, quiet_edit=quiet_at(0, minutes=needed + 1),
        after={"init": shift(61)})[:3], ["init"], "quiet window leaves")
    code, calls, method, *_ = run(root, "qs5", action="raw_readback", probe=cl107_probe,
                                  quiet_edit=quiet_at(0, minutes=needed + 1), after={"open": shift(61)})
    failed(code, method)
    assert calls == ["init", "open", "close:no", "record-result"] and "before_runner" in method["stop"], calls
    assert "quiet window leaves" in method["stop"], method["stop"]
    cases["quiet_window_runs_out_after_open_relocked_no_runner"] = method["status"]


if __name__ == "__main__":
    main()
