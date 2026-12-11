"""Failure-path table for execute_delegated_action_v3 (stubbed subprocesses, policy copies, no network).

The real chain is walked separately by dry_walk_executor_v3.py. Here a stub gate emulates the policy writes and
audits (before = the --before-sha256 it was given, after = the bytes it wrote), so every branch of the wrapper
can be forced. Each case states the expected wrapper exit, the subprocess steps that may run, and what must be
recorded. Real pieces kept: BINDINGS_V2 plans, the real clock record, the chain's conflict / dependency /
validate_approval rules.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v3 as ex  # noqa: E402
import probe_fixture_v3 as pf  # noqa: E402

c = ex.c
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "UPLOAD_REQUEST.md", "RAW_LAUNCH_REQUEST.md",
         "APPROVAL_TEXTS.json")
OK_STEPS = ["rasdial", "init", "open", "runner", "close", "record-result"]


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def stub(policy_path, entry, record, *, fail=None, final="PASS", bad_audit=(), bad_summary=False):
    """`fail` maps a step to an exit code, 'timeout', 'startup', 'disconnected' (rasdial) or 'nosummary' (runner)."""
    calls = []

    def process(argv, **kwargs):
        step = "rasdial" if argv == ["rasdial"] else ("runner" if argv[3] == str(ex.RUNNER) else argv[4])
        calls.append(step + (":" + argv[argv.index("--execution-started") + 1] if step == "close" else ""))
        behaviour = (fail or {}).get(step)
        if behaviour == "timeout":
            raise subprocess.TimeoutExpired(argv, 60, output=b"PARTIAL-" + step.encode(), stderr=b"late")
        if behaviour == "startup":
            raise OSError("cannot start " + step)
        if step == "rasdial":
            if behaviour == "disconnected":
                return Done(0, b"No connections\r\nCommand completed successfully.\r\n")
            return Done(behaviour or 0, b"Connected to\r\nNEWSLAB442\r\nCommand completed successfully.\r\n")
        if isinstance(behaviour, int):
            return Done(behaviour, b"", b"stub refusal")
        if step == "runner":
            if behaviour != "nosummary":
                record.mkdir(parents=True)
                (record / "SUMMARY.json").write_bytes(json.dumps({"status": final}).encode())
            return Done(0)
        before = policy_path.read_bytes()
        assert sha_bytes(before) == argv[argv.index("--before-sha256") + 1] or step in bad_audit, step
        policy = json.loads(before)
        row = policy.setdefault(entry, {})
        if step == "init":
            row.update(status="LOCKED_NOT_STARTED", execution_forbidden=True)
        elif step == "open":
            row.update(status="OPEN_ONCE", execution_forbidden=False)
        elif step == "close":
            row.update(status="CLOSED_PENDING_RESULT", execution_forbidden=True)
        else:
            summary = record / "SUMMARY.json"
            row.update(status=final if summary.is_file() else "UNKNOWN_NO_RETRY", hold_released_by_gate=False,
                       completed_action="x")
            if summary.is_file():
                row["result_summary_sha256"] = "0" * 64 if bad_summary else c.sha(summary)
                if entry == c.RAW_TASK and final == "LAUNCHED":
                    row["remote_occupancy"] = "LAUNCHED"
        after = json.dumps(policy).encode()
        policy_path.write_bytes(after)
        audit = Path(argv[argv.index("--audit") + 1])
        audit.write_text(json.dumps({"mode": step, "target_entry": entry,
                                     "policy_sha256_before": "f" * 64 if step in bad_audit else sha_bytes(before),
                                     "policy_sha256_after": sha_bytes(after)}), encoding="utf-8")
        return Done(0)
    return process, calls


class Fixture:
    def __init__(self, root, label, action, *, policy_edit=None):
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
        self.review = self.folder / "review.md"
        self.review.write_bytes(b"VERDICT: PASS\nSYNTHETIC TEST ONLY\n")
        self.probes = self.folder / "p"
        self.record = self.bind / "A4_ACTIONS" / self.entry / "ATTEMPT1"


def run(root, label, *, action="upload", probe=None, policy_edit=None, review=None, live=False, **stub_kw):
    fx = Fixture(root, label, action, policy_edit=policy_edit)
    expected = ex.ACTIONS[action][2]
    stub_kw.setdefault("final", expected)
    process, calls = stub(fx.policy, fx.entry, fx.record, **stub_kw)
    probe_label = (probe or (lambda r: pf.write(r, "q")))(fx.probes)
    if review is not None:
        fx.review.write_bytes(review)
    code = ex.main(action, str(fx.review), probe_label, policy_path=None if live else fx.policy, process=process,
                   out_root=fx.folder / "out", bindings=fx.bind, probe_root=fx.probes)
    out = fx.folder / "out" / fx.entry
    method = json.loads((out / "METHOD_RECORD_V1.json").read_bytes())
    steps = json.loads((out / "STEPS.json").read_bytes())
    assert calls.count("runner") <= 1, (label, calls)
    return code, calls, method, steps, fx


def stopped(code, calls, method, allowed, needle=""):
    assert code == 2 and method["status"] in {"STOPPED", "LOCAL_ERROR"} and not method["wrapper_success"], method
    assert calls == allowed, calls
    assert needle in method.get("stop", "") + json.dumps(method["steps"]), (needle, method)
    return method.get("stop", method["status"])[:140]


def main():
    root = HERE / "test-evidence" / ("Y%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    cases = {}
    pre = ["rasdial", "init", "open", "runner"]

    code, calls, method, steps, _ = run(root, "ok")
    assert code == 0 and calls == ["rasdial", "init", "open", "runner", "close:yes", "record-result"], calls
    cases["upload_all_succeed"] = method["status"]
    code, calls, method, steps, _ = run(root, "lok", action="raw_launch")
    assert code == 0 and method["status"] == "LAUNCHED" and method["wrapper_success"], method
    approval = json.loads((root / "lok" / "out" / c.RAW_TASK / "APPROVAL_V1.json").read_bytes())
    assert "R1 probe q:" in approval["user_approval_verbatim"] and c.SIGNAL_SCOPE in approval["user_approval_verbatim"]
    cases["launch_all_succeed"] = method["status"]

    # runner failures: close always attempted, record-result after a good close, wrapper fails
    code, calls, method, steps, _ = run(root, "rfail", fail={"runner": 2}, final="FAILED_NO_RETRY")
    assert code == 2 and calls == pre + ["close:no", "record-result"] and method["status"] == "UNKNOWN_NO_RETRY", calls
    cases["runner_exit2_close_and_result"] = method["status"]
    code, calls, method, steps, _ = run(root, "rtime", fail={"runner": "timeout"})
    row = [s for s in steps if s["step"] == "runner"][0]
    assert code == 2 and row["outcome"] == "TIMEOUT" and "PARTIAL-runner" in row["stdout"] and "close:no" in calls
    cases["runner_timeout_partial_kept_close_runs"] = row["outcome"]
    code, calls, method, steps, _ = run(root, "rstart", fail={"runner": "startup"})
    row = [s for s in steps if s["step"] == "runner"][0]
    assert code == 2 and row["outcome"] == "STARTUP_ERROR" and calls[-2:] == ["close:no", "record-result"]
    cases["runner_startup_error_close_runs"] = row["outcome"]
    code, calls, method, steps, _ = run(root, "rnosum", fail={"runner": "nosummary"})
    assert code == 2 and method["status"] == "UNKNOWN_NO_RETRY" and method["final_check"] == "FAIL"
    cases["runner_exit0_without_summary_fails"] = method["status"]

    # gate failures
    cases["init_fails_open_not_run"] = stopped(*run(root, "ifail", fail={"init": 2})[:3], ["rasdial", "init"], "init")
    cases["open_fails_runner_not_run"] = stopped(*run(root, "ofail", fail={"open": 2})[:3],
                                                 ["rasdial", "init", "open"], "open")
    code, calls, method, *_ = run(root, "oaudit", bad_audit=("open",))
    cases["open_audit_mismatch_relocks_no_runner"] = stopped(code, calls, method,
                                                             ["rasdial", "init", "open", "close:no"], "AUDIT_MISMATCH")
    cases["close_fails_no_record_result"] = stopped(*run(root, "cfail", fail={"close": 2})[:3],
                                                    pre + ["close:yes"], "close")
    cases["close_timeout_no_record_result"] = stopped(*run(root, "ctime", fail={"close": "timeout"})[:3],
                                                      pre + ["close:yes"], "close")
    cases["close_audit_mismatch_no_record_result"] = stopped(*run(root, "caudit", bad_audit=("close",))[:3],
                                                             pre + ["close:yes"], "close")
    cases["record_result_fails"] = stopped(*run(root, "rrfail", fail={"record-result": 2})[:3],
                                           pre + ["close:yes", "record-result"], "record-result")

    # final check
    code, calls, method, *_ = run(root, "wrong", action="raw_launch", final="LAUNCH_TERMINAL")
    assert code == 2 and all(row[2] == 0 for row in method["steps"][:-1]) and method["final_check"] == "FAIL"
    cases["all_exit0_unexpected_status_fails"] = method["status"]
    code, calls, method, *_ = run(root, "badsum", bad_summary=True)
    assert code == 2 and method["status"] == "PASS" and method["final_check"] == "FAIL", method
    cases["pass_but_summary_sha_differs_fails"] = method["final_check"]

    # VPN
    for label, behaviour, needle in (("vtime", "timeout", "TIMEOUT"), ("vstart", "startup", "STARTUP_ERROR"),
                                     ("vdown", "disconnected", "NEWSLAB442"), ("vexit", 1, "rasdial")):
        code, calls, method, steps, _ = run(root, label, fail={"rasdial": behaviour})
        cases["vpn_" + str(behaviour)] = stopped(code, calls, method, ["rasdial"], needle)
        if behaviour == "timeout":
            assert "PARTIAL-rasdial" in steps[-2]["stdout"], steps
        if behaviour == "disconnected":
            assert "No connections" in steps[-2]["stdout"], steps

    # policy prechecks: nothing runs
    def active(policy):
        policy["a4_dummy"] = {"remote_occupancy": "LAUNCHED", "execution_forbidden": True}

    def present(policy):
        policy[c.BUNDLE] = {"status": "LOCKED_NOT_STARTED", "execution_forbidden": True}

    def no_bundle(policy):
        policy.pop(c.BUNDLE)
    cases["active_occupancy_refused"] = stopped(*run(root, "pact", policy_edit=active)[:3], [], "occupancy")
    cases["entry_present_refused"] = stopped(*run(root, "ppre", policy_edit=present)[:3], [], "already present")
    cases["launch_without_bundle_pass_refused"] = stopped(
        *run(root, "pnob", action="raw_launch", policy_edit=no_bundle)[:3], [], "bundle upload PASS")

    # review
    cases["review_not_pass"] = stopped(*run(root, "rvb", review=b"VERDICT: BLOCK\n")[:3], [], "not PASS")
    cases["review_pass_inside_text_only"] = stopped(*run(root, "rvt", review=b"It would be VERDICT: PASS\n")[:3],
                                                    [], "not PASS")

    # approval precheck with a stale clock: the chain's own validate_approval refuses before any gate step
    stale = root / "stale_clock.json"
    clock = json.loads(Path(ex.CLOCK["path"]).read_bytes())
    clock["local_before_utc"] = "2026-11-06T00:00:00+00:00"
    stale.write_text(json.dumps(clock), encoding="utf-8")
    with patch.object(ex, "CLOCK", {"path": str(stale), "sha256": c.sha(stale)}):
        cases["stale_clock_refused_before_gate"] = stopped(*run(root, "clk")[:3], ["rasdial"], "clock")

    # probes: nothing runs
    probe_cases = {
        "reuse": None,
        "stale": lambda r: pf.write(r, "q", age=901),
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
    cases["probe_launch_gpu_below_rule"] = stopped(
        *run(root, "pr_gpu", action="raw_launch", probe=gpu_low)[:3], [], "start rule")
    code, calls, method, *_ = run(root, "pr_upgpu", probe=gpu_low)  # the GPU rule applies only to the launch
    assert code == 0, method
    cases["upload_ignores_gpu_rule"] = method["status"]
    code, calls, method, steps, fx = run(root, "used_once")
    assert (fx.probes / "q" / "USED_BY.json").is_file()
    cases["probe_claimed_on_use"] = True
    cases["live_policy_refuses_test_probe"] = stopped(*run(root, "live", live=True)[:3], [], "SERVER_PROBES")

    # second invocation for the same entry: stops before any process, first records untouched
    fx = Fixture(root, "again", "upload")
    process, calls = stub(fx.policy, fx.entry, fx.record)
    label = pf.write(fx.probes, "q")
    assert ex.main("upload", str(fx.review), label, policy_path=fx.policy, process=process,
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

    # parse_probe direct table on the real pre-upload probe bytes (v1 command): must refuse (not the v2 chain)
    real_v1 = (HERE / "SERVER_PROBES/pre_upload_20261108T0220/stdout.txt").read_text(encoding="utf-8")
    try:
        ex.parse_probe(real_v1)
        raise AssertionError("v1 probe output must not pass")
    except ValueError as exc:
        cases["real_v1_probe_output_refused"] = str(exc)[:100]
    v2_like = real_v1.replace("/bin/sh -c ", "/bin/sh -ec ")
    summary = ex.parse_probe(v2_like, gpu_needed_mib=9216)
    assert summary["gpu_free_mib"] == 15533 and len(summary["allowed_others"]) == 9, summary
    cases["real_output_with_v2_command_passes"] = summary["gpu_free_mib"]

    report = {"status": "PASS", "cases": len(cases), "results": cases, "root": str(root)}
    print(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
