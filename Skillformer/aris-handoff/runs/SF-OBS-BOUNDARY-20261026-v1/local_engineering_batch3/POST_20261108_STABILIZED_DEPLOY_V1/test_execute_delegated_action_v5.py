"""Failure-path table for execute_delegated_action_v5 (stubbed subprocesses, policy copies, no network).

The real chain is walked separately by dry_walk_executor_v5.py. The stub gate follows the real v20 gate's state machine
and preconditions (init only on an absent entry; open only from LOCKED_NOT_STARTED; close only from OPEN_ONCE, binding
the open audit's after-SHA to the current policy and --execution-started to the record directory, giving
CLOSED_PENDING_RESULT or NOT_RUN_NO_RETRY; record-result only once from a closed state; any before-SHA mismatch is a
refusal) and its write order (audit, then policy).

Fault matrix, every gate step (init, open, close, record-result) times every fault: refused before writing, timeout
before writing, startup error, commit then exit 2, commit then timeout, commit with a non-chaining audit, interrupt
(KeyboardInterrupt) before writing, commit then interrupt. Also: runner outcomes (exit 2, timeout, startup error,
record directory without summary, interrupt before / after its record directory, SystemExit), rasdial interrupt,
local exception after open, STEPS.json write failure after the runner, a write failure only in finish()'s last
STEPS.json write, a METHOD_RECORD write failure, VPN, policy prechecks, review checks, stale clock, probe checks, probe
freshness at init / open / runner, a second invocation, and the real probe and review files.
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
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v5 as ex  # noqa: E402
import probe_fixture_v5 as pf  # noqa: E402

c = ex.c
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "UPLOAD_REQUEST.md", "RAW_LAUNCH_REQUEST.md",
         "APPROVAL_TEXTS.json")
PASS_REVIEW = b"VERDICT: PASS\n\nSYNTHETIC TEST ONLY\n"
CLOCK_SHIFT = {"seconds": 0}
PRE_WRITE = (2, "timeout", "startup", "interrupt")
POST_WRITE = ("commit_fail", "commit_timeout", "bad_audit", "commit_interrupt")
INTERRUPTS = ("interrupt", "commit_interrupt")


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def stub(fx, *, gate=None, runner=None, final="PASS", bad_summary=False, after=None):
    """gate: mode -> 2 | 'timeout' | 'startup' | 'interrupt' (before any write) | 'commit_fail' | 'commit_timeout' |
    'bad_audit' | 'commit_interrupt' (after the write). runner: None (record + SUMMARY) | int (no record) | 'timeout' |
    'startup' | 'nosummary' | 'interrupt' (no record) | 'interrupt_after_record' | 'system_exit_after_record'."""
    calls = []

    def refuse(reason):
        return Done(2, b"", ("REFUSED: " + reason).encode())

    def process(argv, **kwargs):
        if argv == ["rasdial"]:
            calls.append("rasdial")
            behaviour = fx.rasdial
            if behaviour == "timeout":
                raise subprocess.TimeoutExpired(argv, 60, output=b"PARTIAL-rasdial", stderr=b"late")
            if behaviour == "startup":
                raise OSError("cannot start rasdial")
            if behaviour == "interrupt":
                raise KeyboardInterrupt()
            if behaviour == "disconnected":
                return Done(0, b"No connections\r\nCommand completed successfully.\r\n")
            return Done(behaviour or 0, b"Connected to\r\nNEWSLAB442\r\nCommand completed successfully.\r\n")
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
        fault = (gate or {}).get(mode)
        if fault == "timeout":
            raise subprocess.TimeoutExpired(argv, 300, output=b"PARTIAL-" + mode.encode(), stderr=b"late")
        if fault == "startup":
            raise OSError("cannot start gate " + mode)
        if fault == "interrupt":
            raise KeyboardInterrupt()
        if isinstance(fault, int):
            return refuse("synthetic refusal before write")
        before = fx.policy.read_bytes()
        if sha_bytes(before) != argv[argv.index("--before-sha256") + 1]:
            return refuse("policy before SHA differs")
        policy = json.loads(before)
        row = policy.get(fx.entry)
        if mode == "init":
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
                else:
                    row["status"] = "UNKNOWN_NO_RETRY"
            row.update(completed_action="x", hold_released_by_gate=False)
        policy[fx.entry] = row
        after_raw = json.dumps(policy).encode()
        audit = Path(argv[argv.index("--audit") + 1])
        audit.write_text(json.dumps({"mode": mode, "target_entry": fx.entry,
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
    def __init__(self, root, label, action, *, policy_edit=None, review=PASS_REVIEW, manifest_edit=None):
        self.folder = root / label
        self.folder.mkdir()
        self.bind = self.folder / "b"
        self.bind.mkdir()
        for name in FILES:
            shutil.copyfile(ex.BINDINGS / name, self.bind / name)
        self.action = action
        plan = json.loads((self.bind / ex.ACTIONS[action][0]).read_bytes())
        self.entry = plan["entry"]
        policy = json.loads(c.LIVE_POLICY.read_bytes())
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
        request = (self.bind / ex.ACTIONS[action][1]).resolve()
        files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__), str(request): c.sha(request)}
        if manifest_edit:
            manifest_edit(files)
        (rv / "REQUEST_RECORD.json").write_text(json.dumps({"files": files}), encoding="utf-8")
        self.probes = self.folder / "p"
        self.record = self.bind / "A4_ACTIONS" / self.entry / "ATTEMPT1"
        self.rasdial = None


def run(root, label, *, action="upload", probe=None, policy_edit=None, review=PASS_REVIEW, manifest_edit=None,
        live=False, rasdial=None, expect_raise=None, **stub_kw):
    fx = Fixture(root, label, action, policy_edit=policy_edit, review=review, manifest_edit=manifest_edit)
    fx.rasdial = rasdial
    stub_kw.setdefault("final", ex.ACTIONS[action][2])
    process, calls = stub(fx, **stub_kw)
    probe_label = (probe or (lambda r: pf.write(r, "q")))(fx.probes)
    CLOCK_SHIFT["seconds"] = 0
    raised = None
    try:
        code = ex.main(action, str(fx.review), probe_label, policy_path=None if live else fx.policy,
                       process=process, out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes)
    except BaseException as exc:  # noqa: BLE001  (interrupts must be re-raised by the executor after cleanup)
        raised, code = exc, None
    assert (type(raised) if raised else None) is expect_raise, (label, raised, expect_raise)
    out = fx.folder / "out" / fx.entry
    method = json.loads((out / "METHOD_RECORD_V1.json").read_bytes())
    steps = json.loads((out / "STEPS.json").read_bytes())
    assert calls.count("runner") <= 1 and calls.count("open") <= 1, (label, calls)
    assert calls.count("runner") == method["runner_invocations"] == (1 if "runner" in calls else 0)
    assert method["wrapper_success"] is (code == 0), (label, code, method["wrapper_success"])
    return code, calls, method, steps, fx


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
    root = HERE / "test-evidence" / ("U%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    cases = {}
    real_utcnow = ex.utcnow
    with patch.object(ex, "utcnow", lambda: real_utcnow() + timedelta(seconds=CLOCK_SHIFT["seconds"])):
        run_all(root, cases)
    report = {"status": "PASS", "cases": len(cases), "results": cases, "root": str(root)}
    print(json.dumps(report, indent=1, ensure_ascii=False))


def gate_matrix(root, cases):
    pre = ["rasdial", "init", "open", "runner"]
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
                assert calls == ["rasdial", "init"], (label, calls)
                assert state == ({"status": "LOCKED_NOT_STARTED", "execution_forbidden": True, "attempts_started": 0,
                                  "remote_occupancy": None, "completed_action": None, "active_action": None}
                                 if committed else {"entry_present": False}), (label, state)
            elif mode == "open":
                if committed:
                    assert calls == ["rasdial", "init", "open", "close:no", "record-result"], (label, calls)
                    assert method["status"] == "NOT_RUN_NO_RETRY" and state["execution_forbidden"] is True, label
                else:
                    assert calls == ["rasdial", "init", "open"] and state["status"] == "LOCKED_NOT_STARTED", label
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
    pre = ["rasdial", "init", "open", "runner"]
    # success
    code, calls, method, steps, _ = run(root, "ok")
    assert code == 0 and calls == pre + ["close:yes", "record-result"], calls
    assert method["final_check"] == "PASS" and not method["record_write_errors"] and method["interrupted"] is False
    cases["upload_all_succeed"] = method["status"]
    code, calls, method, steps, _ = run(root, "lok", action="raw_launch")
    assert code == 0 and method["status"] == "LAUNCHED", method
    approval = json.loads((root / "lok" / "out" / c.RAW_TASK / "APPROVAL_V1.json").read_bytes())
    assert "R1 probe q:" in approval["user_approval_verbatim"] and c.SIGNAL_SCOPE in approval["user_approval_verbatim"]
    assert "execute_delegated_action_v5.py" in approval["user_approval_verbatim"]
    assert approval["server_expires_at"] == "2026-11-08T17:05:32+00:00", approval["server_expires_at"]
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
        row = [s for s in steps if s["step"] == "runner"][0]
        if behaviour == "timeout":
            assert row["outcome"] == "TIMEOUT" and "PARTIAL-runner" in row["stdout"]
        if behaviour == "startup":
            assert row["outcome"] == "STARTUP_ERROR"
        if raise_type:
            assert row["outcome"] == "INTERRUPTED" and method["interrupted"] is True
        cases["runner_%s_then_close_and_result" % behaviour] = status
    code, calls, method, steps, _ = run(root, "launch_ri", action="raw_launch", runner="interrupt_after_record",
                                        expect_raise=KeyboardInterrupt)
    assert calls == pre + ["close:yes", "record-result"] and method["status"] == "UNKNOWN_NO_RETRY"
    assert method["gate_state"]["remote_occupancy"] == "LAUNCH_UNKNOWN"
    cases["launch_runner_interrupt_occupancy_kept_unknown"] = method["gate_state"]["remote_occupancy"]

    # interrupt before open: no gate step, method record written, re-raised
    cases["rasdial_interrupt_no_gate"] = stopped(*run(root, "vi", rasdial="interrupt",
                                                      expect_raise=KeyboardInterrupt)[:3], ["rasdial"], "INTERRUPTED")

    # time: the probe's remaining life is rechecked before init, open and the runner
    cases["probe_too_old_before_init"] = stopped(*run(root, "t1", probe=lambda r: pf.write(r, "q", age=721))[:3],
                                                 [], "before_init")
    cases["probe_expires_before_open"] = stopped(*run(root, "t2", after={"init": shift(790)})[:3],
                                                 ["rasdial", "init"], "before_open")
    code, calls, method, *_ = run(root, "t3", after={"open": shift(900)})
    failed(code, method)
    assert calls == ["rasdial", "init", "open", "close:no", "record-result"] and "before_runner" in method["stop"]
    cases["probe_expires_after_open_relocked_no_runner"] = method["status"]

    # local exception after open: finalization still runs
    real_fresh = ex.fresh

    def broken(e, ctx, point):
        if point == "before_runner":
            raise RuntimeError("synthetic local error after open")
        return real_fresh(e, ctx, point)
    with patch.object(ex, "fresh", broken):
        code, calls, method, *_ = run(root, "e1")
    failed(code, method)
    assert calls == ["rasdial", "init", "open", "close:no", "record-result"] and "LOCAL_ERROR" in method["stop"]
    cases["local_exception_after_open_relocked"] = method["status"]

    # record write failures
    real_write = ex.Executor._write_steps
    state = {"failed": False}

    def flaky(self, raw):
        if self.log and self.log[-1]["step"] == "runner" and not state["failed"]:
            state["failed"] = True
            raise OSError("synthetic STEPS.json write failure")
        return real_write(self, raw)
    with patch.object(ex.Executor, "_write_steps", flaky):
        code, calls, method, *_ = run(root, "w1")
    failed(code, method)
    assert calls == pre + ["close:yes", "record-result"] and method["status"] == "PASS"
    assert method["record_write_errors"][0]["after_step"] == "runner"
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
    assert final_writes["count"] == 2 and code == 2 and method["wrapper_success"] is False, method
    assert method["status"] == "PASS" and method["final_check"] == "PASS" and len(method["record_write_errors"]) == 1
    cases["only_finish_last_steps_write_fails_exit2"] = method["record_write_errors"][0]["error"][:60]

    fx = Fixture(root, "w2", "upload")
    process, calls = stub(fx)
    printed = io.StringIO()

    def no_method(self, raw):
        raise OSError("synthetic method record failure")
    with patch.object(ex.Executor, "_write_method", no_method), contextlib.redirect_stdout(printed):
        code = ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), policy_path=fx.policy, process=process,
                       out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes)
    out_text = printed.getvalue()
    assert code == 2 and calls == pre + ["close:yes", "record-result"]
    assert '"wrapper_success": false' in out_text and '"wrapper_success": true' not in out_text
    assert "method_record_write_error" in out_text or len(out_text) >= 4000
    assert not (fx.folder / "out" / fx.entry / "METHOD_RECORD_V1.json").exists()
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

    # VPN
    for label, behaviour, needle in (("v1", "timeout", "TIMEOUT"), ("v2", "startup", "STARTUP_ERROR"),
                                     ("v3", "disconnected", "NEWSLAB442"), ("v4", 1, "rasdial")):
        code, calls, method, steps, _ = run(root, label, rasdial=behaviour)
        cases["vpn_%s" % behaviour] = stopped(code, calls, method, ["rasdial"], needle)
        rows = [s for s in steps if s["step"] == "rasdial"]
        if behaviour == "timeout":
            assert "PARTIAL-rasdial" in rows[0]["stdout"]
        if behaviour == "disconnected":
            assert "No connections" in rows[0]["stdout"]

    # policy prechecks
    def active(policy):
        policy["a4_dummy"] = {"remote_occupancy": "LAUNCHED", "execution_forbidden": True}

    def present(policy):
        policy[c.BUNDLE] = {"status": "LOCKED_NOT_STARTED", "execution_forbidden": True}

    def no_bundle(policy):
        policy.pop(c.BUNDLE)
    cases["active_occupancy_refused"] = stopped(*run(root, "p1", policy_edit=active)[:3], [], "occupancy")
    cases["entry_present_refused"] = stopped(*run(root, "p2", policy_edit=present)[:3], [], "already present")
    cases["launch_without_bundle_pass_refused"] = stopped(
        *run(root, "p3", action="raw_launch", policy_edit=no_bundle)[:3], [], "bundle upload PASS")

    # review: first line, single verdict, and the request record of these exact files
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
    exe = str(Path(ex.__file__).resolve())
    for index, (name, edit) in enumerate((
            ("record_without_executor", lambda files: files.pop(exe)),
            ("record_older_executor", lambda files: files.update({exe: "0" * 64})),
            ("record_without_request", lambda files: [files.pop(k) for k in list(files) if k.endswith(".md")]))):
        cases["review_refused_" + name] = stopped(*run(root, "rm%02d" % index, manifest_edit=edit)[:3], [],
                                                  "request record")
    for index, (name, raw) in enumerate((("bold_pass", b"**VERDICT: PASS**\n\nok\n"),
                                         ("blank_lines_first", b"\n\n  VERDICT: PASS  \n\nok\n"),
                                         ("verdict_heading_without_colon", b"VERDICT: PASS\n\n## Verdict rationale\nok\n"),
                                         ("inline_mention", b"VERDICT: PASS\n\nReview 4's VERDICT: BLOCK is resolved.\n"))):
        code, calls, method, *_ = run(root, "ra%02d" % index, review=raw)
        assert code == 0, (name, method)
        cases["review_accepted_" + name] = method["status"]

    # approval precheck with a stale clock: refused before any gate step
    stale = root / "stale_clock.json"
    clock = json.loads(Path(ex.CLOCK["path"]).read_bytes())
    clock["local_before_utc"] = "2026-11-06T00:00:00+00:00"
    stale.write_text(json.dumps(clock), encoding="utf-8")
    with patch.object(ex, "CLOCK", {"path": str(stale), "sha256": c.sha(stale)}):
        cases["stale_clock_refused_before_gate"] = stopped(*run(root, "k1")[:3], ["rasdial"], "clock")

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
    code, calls, method, steps, fx = run(root, "pu1")
    assert (fx.probes / "q" / "USED_BY.json").is_file()
    cases["probe_claimed_on_use"] = True
    cases["live_policy_refuses_test_probe"] = stopped(*run(root, "lv1", live=True)[:3], [], "SERVER_PROBES")

    # a second invocation for the same entry stops before any process; first records untouched
    fx = Fixture(root, "again", "upload")
    process, calls = stub(fx)
    assert ex.main("upload", str(fx.review), pf.write(fx.probes, "q"), policy_path=fx.policy, process=process,
                   out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes) == 0
    first = (fx.folder / "out" / fx.entry / "METHOD_RECORD_V1.json").read_bytes()
    calls.clear()
    try:
        ex.main("upload", str(fx.review), pf.write(fx.probes, "q2"), policy_path=fx.policy, process=process,
                out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes)
        raise AssertionError("second invocation must stop")
    except FileExistsError:
        pass
    assert calls == [] and (fx.folder / "out" / fx.entry / "METHOD_RECORD_V1.json").read_bytes() == first
    cases["second_invocation_stops_untouched"] = True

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

    # the real review responses (the executor's guarded() refuses ValueError and OSError alike)
    for name, path in (("api_binding_review_attempt3", HERE / "API_BINDING_REVIEW_ATTEMPT3/RESPONSE_TEXT.md"),
                       ("api_binding_review_attempt4", HERE / "API_BINDING_REVIEW_ATTEMPT4/RESPONSE_TEXT.md"),
                       ("codex_fix4_pass_without_request_record", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md")):
        try:
            ex.check_review(path, {})
            raise AssertionError(name + " must be refused")
        except (ValueError, OSError) as exc:
            cases["real_%s_refused" % name] = str(exc)[:60]


if __name__ == "__main__":
    main()
