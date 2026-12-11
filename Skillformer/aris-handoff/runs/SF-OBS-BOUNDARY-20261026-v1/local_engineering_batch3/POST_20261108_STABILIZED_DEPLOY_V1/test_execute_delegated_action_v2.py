"""Offline failure-path tests for execute_delegated_action_v2 (stubbed subprocesses, policy copies, no network).

Each case asserts the wrapper exit, which steps ran, that failure details were persisted, and that the runner
was invoked at most once.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v2 as ex  # noqa: E402

c = ex.c
REPORT = {}


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def stub(policy_path, entry, *, fail=None, final_status="PASS"):
    """Fake process: `fail` maps a step to an exit code, 'timeout' or 'startup'; record-result writes the entry."""
    calls = []

    def process(argv, **kwargs):
        step = "rasdial" if argv == ["rasdial"] else ("runner" if argv[3].endswith("runner_v20.py") else argv[4])
        calls.append(step)
        behaviour = (fail or {}).get(step)
        if behaviour == "timeout":
            raise subprocess.TimeoutExpired(argv, 60, output=b"PARTIAL-" + step.encode(), stderr=b"late")
        if behaviour == "startup":
            raise OSError("cannot start " + step)
        if step == "rasdial":
            return Done(0, b"Connected to\r\nNEWSLAB442\r\nCommand completed successfully.\r\n") \
                if behaviour is None else (Done(0, b"No connections\r\n") if behaviour == "disconnected"
                                           else Done(behaviour))
        if step not in ("runner",) and "--audit" in argv and behaviour is None:  # the real gate writes its audit
            Path(argv[argv.index("--audit") + 1]).write_text('{"stub": "%s"}' % step, encoding="utf-8")
        if step == "record-result" and behaviour is None:
            policy = json.loads(policy_path.read_bytes())
            policy[entry] = {"status": final_status}
            policy_path.write_text(json.dumps(policy), encoding="utf-8")
        return Done(0 if behaviour is None else behaviour, b"", b"stub stderr" if behaviour else b"")
    return process, calls


def setup(root, label, *, active=False):
    folder = root / label
    folder.mkdir()
    policy = json.loads(c.LIVE_POLICY.read_bytes())
    if active:
        policy["a4_dummy_active"] = {"remote_occupancy": "LAUNCHED", "execution_forbidden": True}
    policy_path = folder / "policy.json"
    policy_path.write_text(json.dumps(policy), encoding="utf-8")
    review = folder / "review.md"
    review.write_text("VERDICT: PASS\nSYNTHETIC TEST ONLY\n", encoding="utf-8")
    probe_label = "TEST_EXEC_%s_%x" % (label, time.time_ns() % 0xffffff)
    probe_dir = HERE / "SERVER_PROBES" / probe_label
    probe_dir.mkdir(parents=True)
    (probe_dir / "PROBE.json").write_text(json.dumps({"outcome": "COMPLETED", "exit_code": 0,
                                                      "finished_at_utc": datetime.now(timezone.utc).isoformat()}),
                                          encoding="utf-8")
    return folder, policy_path, review, probe_label


def run(root, label, *, action="upload", fail=None, final_status=None, active=False, reuse=None):
    folder, policy_path, review, probe_label = setup(root, label, active=active)
    probe_label = reuse or probe_label
    entry = c.BUNDLE if action == "upload" else c.RAW_TASK
    expected = "PASS" if action == "upload" else "LAUNCHED"
    process, calls = stub(policy_path, entry, fail=fail, final_status=final_status or expected)
    with patch.object(c, "record_path", lambda *a, **k: folder / "no_record"):
        code = ex.main(action, str(review), probe_label, policy_path=policy_path, process=process,
                       out_root=folder / "out")
    out = folder / "out" / entry
    method = json.loads((out / "METHOD_RECORD_V1.json").read_bytes())
    steps = json.loads((out / "STEPS.json").read_bytes())
    assert calls.count("runner") <= 1, (label, calls)
    return code, calls, method, steps, probe_label


def main():
    root = HERE / "test-evidence" / ("X%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    cases = {}

    code, calls, method, steps, used = run(root, "ok")
    assert code == 0 and calls == ["rasdial", "init", "open", "runner", "close", "record-result"], calls
    cases["all_steps_succeed"] = method["status"]
    code, calls, *_ = run(root, "launch_ok", action="raw_launch")
    assert code == 0, calls
    cases["raw_launch_all_succeed"] = "LAUNCHED"
    code, calls, method, steps, _ = run(root, "runner_fail", fail={"runner": 2}, final_status="FAILED_NO_RETRY")
    assert code == 2 and calls[-2:] == ["close", "record-result"] and steps[3]["exit"] == 2, calls
    cases["runner_fails_close_still_locks"] = method["steps"]
    code, calls, method, steps, _ = run(root, "runner_timeout", fail={"runner": "timeout"})
    assert code == 2 and steps[3]["outcome"] == "TIMEOUT" and "PARTIAL-runner" in steps[3]["stdout"] \
        and "close" in calls, steps[3]
    cases["runner_timeout_recorded_and_close_runs"] = True
    code, calls, method, _, _ = run(root, "close_fail", fail={"close": 2})
    assert code == 2 and "record-result" not in calls and method["status"] == "STOPPED", calls
    cases["close_fails_record_result_skipped"] = method["stop"]
    code, calls, method, _, _ = run(root, "record_fail", fail={"record-result": 2})
    assert code == 2 and method["status"] == "STOPPED", method
    cases["record_result_fails"] = method["stop"]
    code, calls, method, _, _ = run(root, "open_fail", fail={"open": 2})
    assert code == 2 and "runner" not in calls, calls
    cases["open_fails_runner_not_invoked"] = method["stop"]
    code, calls, method, steps, _ = run(root, "vpn_timeout", fail={"rasdial": "timeout"})
    assert code == 2 and calls == ["rasdial"] and steps[0]["outcome"] == "TIMEOUT" \
        and "PARTIAL-rasdial" in steps[0]["stdout"], steps
    cases["vpn_timeout_partial_output_kept"] = steps[0]["outcome"]
    code, calls, method, steps, _ = run(root, "vpn_startup", fail={"rasdial": "startup"})
    assert code == 2 and steps[0]["outcome"] == "STARTUP_ERROR", steps
    cases["vpn_startup_error_distinguished"] = steps[0]["outcome"]
    code, calls, method, steps, _ = run(root, "vpn_down", fail={"rasdial": "disconnected"})
    assert code == 2 and calls == ["rasdial"] and "No connections" in steps[0]["stdout"], steps
    cases["vpn_not_connected_stdout_kept"] = method["stop"]
    code, calls, method, steps, _ = run(root, "active", active=True)
    assert code == 2 and calls == [] and steps[-1]["step"] == "policy_precheck", steps
    cases["policy_precheck_refusal_recorded"] = method["stop"]
    code, calls, method, _, _ = run(root, "reuse", reuse=used)
    assert code == 2 and calls == [] and "already used" in method["stop"], method
    cases["probe_reuse_refused"] = method["stop"]
    code, calls, method, _, _ = run(root, "wrong_status", final_status="LAUNCH_TERMINAL", action="raw_launch")
    assert code == 2 and all(row[2] == 0 for row in method["steps"]), method
    cases["all_exit_zero_but_unexpected_status"] = method["status"]
    REPORT.update(status="PASS", cases=cases, root=str(root))
    print(json.dumps(REPORT, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
