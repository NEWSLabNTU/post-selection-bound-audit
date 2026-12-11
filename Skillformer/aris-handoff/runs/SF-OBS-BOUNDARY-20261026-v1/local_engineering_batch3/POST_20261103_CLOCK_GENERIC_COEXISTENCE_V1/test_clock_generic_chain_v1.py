"""Real local CLIs and copied policies; only the final SSH Popen is mocked.

Each invocation preserves a unique test-evidence directory. No real policy
write, production record-root write, network connection, cleanup or retry.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[5]
TOOLS = ROOT / "aris-handoff" / "tools"
REAL_POLICY = ROOT / "aris-handoff" / "config" / "execution_policy.json"
PREPARER = TOOLS / "prepare_reusable_clock_instance_v5.py"
GATE = TOOLS / "update_scaleout_clock_gate_v7.py"
RUNNER = TOOLS / "scaleout_clock_runner_v8.py"
PRODUCTION_BASE = (ROOT / "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
                   "local_engineering_batch3/CLOCK_GENERIC_V1")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def write(path, value):
    with Path(path).open("xb") as handle:
        handle.write(canonical(value))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestRun:
    def __init__(self):
        unique = "CG1_" + uuid.uuid4().hex[:10]
        candidate = ROOT / "test-evidence" / unique / "CLOCK_GENERIC_V1"
        unique += "_" + "x" * max(0, len(str(PRODUCTION_BASE)) - len(str(candidate)))
        self.base = ROOT / "test-evidence" / unique / "CLOCK_GENERIC_V1"
        self.base.mkdir(parents=True)
        assert len(str(self.base)) >= len(str(PRODUCTION_BASE))
        self.archive = self.base.parent
        # One local read makes a snapshot; all subsequent policy operations
        # use copies. A concurrent legitimate mainline update is not a failure.
        self.policy_snapshot = self.archive / "policy_source_snapshot.json"
        shutil.copyfile(REAL_POLICY, self.policy_snapshot)
        self.results = []
        self.commands = []

    def cli(self, script, args, prefix, expected=0):
        command = [sys.executable, "-I", "-B", str(script), *map(str, args)]
        done = subprocess.run(command, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              shell=False, timeout=30)
        prefix.with_suffix(".stdout.bin").write_bytes(done.stdout)
        prefix.with_suffix(".stderr.bin").write_bytes(done.stderr)
        self.commands.append({"argv": command, "returncode": done.returncode})
        assert done.returncode == expected, (command, done.returncode, done.stderr)
        return done

    def gate(self, case, mode, extras, label=None, expected=0):
        label = label or mode
        return self.cli(GATE, ["--mode", mode, "--entry", case["entry"],
            "--record-root", case["root"], "--policy", case["policy"],
            "--audit", case["root"] / (label + "_audit.json"),
            "--expected-before-sha256", sha(case["policy"]),
            "--test-records-base", self.base, *extras],
            case["root"] / label, expected)

    def prepare(self, index, running):
        entry = "scaleout_clock_remeasure_cg%02d" % index
        args = [entry, "--test-records-base", self.base]
        if running:
            fixture = self.archive / ("fixture%02d" % index)
            fixture.mkdir()
            reply = fixture / "OTHER_MAINLINE_REPLY_V1.md"
            reply.write_bytes(b"SYNTHETIC local test reply; no operational permission.\n")
            decision = fixture / "COEXISTENCE_DECISION_V1.json"
            write(decision, {"schema": "skillformer_cross_mainline_coexistence_decision_v1",
                "other_mainline_job_name": "SYNTHETIC_JOB_%02d" % index,
                "user_coexistence_decision_verbatim": "Synthetic coexistence text for local test only.",
                "other_mainline_reply_sha256": sha(reply)})
            args += ["--coexistence-decision-json", decision,
                     "--coexistence-decision-sha256", sha(decision),
                     "--coexistence-reply-file", reply]
        done = self.cli(PREPARER, args, self.archive / ("prepare%02d" % index))
        prepared = json.loads(done.stdout)
        root = Path(prepared["record_root"])
        assert root == self.base / entry and prepared["policy_modified"] is False
        policy = root / "policy_copy.json"
        shutil.copyfile(self.policy_snapshot, policy)
        case = dict(entry=entry, root=root, policy=policy, prepared=prepared)
        self.gate(case, "init", ["--init-json", prepared["init_json"]])
        value = json.loads(Path(prepared["approval_template"]).read_bytes())
        assert value["review_status"] == "NOT_REVIEWED"
        assert value["occupancy_hold_user_guaranteed"] is False
        value.update(user_approval_verbatim="SYNTHETIC local test approval only",
            occupancy_window_id="synthetic-clock-test-hold",
            occupancy_hold_user_guaranteed=True, occupancy_released_user_confirmed=False,
            other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=20,
            vpn_connected_user_confirmed=True, local_awake_user_confirmed=True,
            review_status="PASS", review_response_sha256="b" * 64)
        case["approval"] = value
        return case

    def open(self, case):
        approval = case["root"] / "approval.json"
        write(approval, case["approval"])
        self.gate(case, "open", ["--approval-json", approval])

    def runner(self, case, policy=None, timeout=False, expected=0):
        runner = load("generic_runner_test_" + uuid.uuid4().hex, RUNNER)
        calls = []
        class FakeSSH:
            returncode = 0
            killed = False
            def __init__(self, argv, **kwargs):
                assert Path(argv[0]).name.lower() == "ssh.exe"
                assert argv[-1] == "/usr/bin/date -u +%s.%N"
                assert kwargs == dict(stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                      stderr=subprocess.PIPE, shell=False)
                calls.append({"argv": argv, "shell": False, "communicate_timeouts": []})
            def communicate(self, timeout=None):
                calls[-1]["communicate_timeouts"].append(timeout)
                if timeout == 40 and timeout_mode:
                    raise subprocess.TimeoutExpired("synthetic SSH", timeout)
                if self.killed:
                    self.returncode = -9
                    return b"", b""
                time.sleep(0.03)
                stamp = time.time_ns() - 242_000_000_000
                return ("%d.%09d\n" % divmod(stamp, 1_000_000_000)).encode("ascii"), b""
            def kill(self):
                self.killed = True
        timeout_mode = timeout
        stdout, stderr = io.StringIO(), io.StringIO()
        args = [case["entry"], str(case["root"]), "clock-measure",
                "--policy", str(policy or case["policy"]), "--test-records-base", str(self.base)]
        with mock.patch.object(runner._base._v2.subprocess, "Popen", FakeSSH), \
                contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = runner.main(args)
        label = "runner" if policy is None else "runner_forged"
        (case["root"] / (label + ".stdout.txt")).write_text(stdout.getvalue(), encoding="utf-8")
        (case["root"] / (label + ".stderr.txt")).write_text(stderr.getvalue(), encoding="utf-8")
        write(case["root"] / (label + "_calls.json"), calls)
        assert code == expected, (code, stdout.getvalue(), stderr.getvalue())
        assert len(calls) == (1 if policy is None else 0), calls
        if calls:
            assert calls[0]["communicate_timeouts"] == ([40, 10] if timeout else [40])
        return code

    def close(self, case, started):
        self.gate(case, "close", ["--open-audit", case["root"] / "open_audit.json",
                                  "--execution-started", "yes" if started else "no"])
        entry = json.loads(case["policy"].read_bytes())[case["entry"]]
        assert entry["execution_forbidden"] is True
        assert not any(v is True for k, v in entry.items() if k.endswith("_authorized"))

    def positive(self, index, running, timeout=False):
        case = self.prepare(index, running)
        self.open(case)
        self.runner(case, timeout=timeout, expected=2 if timeout else 0)
        self.close(case, True)  # Close before reading evidence.
        record = case["root"] / "CLOCK_MEASURE_ATTEMPT1"
        summary = json.loads((record / "SUMMARY.json").read_bytes())
        expected_status = "CLOCK_MEASURE_FAILED_NO_RETRY" if timeout else "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
        assert summary["status"] == expected_status
        assert summary["retry_performed"] is False and summary["cleanup_performed"] is False
        assert summary["step"]["timed_out"] is timeout
        if not timeout:
            measurement = json.loads((record / "clock_measurement.json").read_bytes())
            assert len(measurement) == 7 and measurement == summary["result"]
        acceptance = case["root"] / "synthetic_acceptance.md"
        review = case["root"] / "synthetic_review.md"
        acceptance.write_bytes(b"SYNTHETIC test acceptance; no real server action.\n")
        review.write_bytes(b"SYNTHETIC test review; not Claude or independent review.\n")
        self.gate(case, "record-result", ["--result", "FAILED" if timeout else "PASS",
            "--summary-status", expected_status, "--summary-sha256", sha(record / "SUMMARY.json"),
            "--acceptance-report", acceptance, "--review-response", review,
            "--review-response-sha256", sha(review)])
        self.gate(case, "open", ["--approval-json", case["root"] / "approval.json"],
                  label="reopen_rejected", expected=2)
        self.results.append(dict(case="timeout" if timeout else "positive",
            running=running, entry=case["entry"], popen_calls=1, status=expected_status,
            record_result="FAILED" if timeout else "PASS", reopen_exit=2))

    def negative(self, index, name, change, running=True, reply_tamper=False):
        case = self.prepare(index, running)
        bad = json.loads(json.dumps(case["approval"]))
        change(bad)
        if reply_tamper:
            reply = case["root"] / "OTHER_MAINLINE_REPLY_V1.md"
            original = reply.read_bytes()
            reply.write_bytes(b"tampered synthetic reply\n")
        badpath = case["root"] / "bad_approval.json"
        write(badpath, bad)
        before = sha(case["policy"])
        self.gate(case, "open", ["--approval-json", badpath], label="bad_open", expected=2)
        assert sha(case["policy"]) == before
        assert not (case["root"] / "CLOCK_MEASURE_ATTEMPT1").exists()
        if reply_tamper:
            reply.write_bytes(original)
        self.open(case)
        forged = case["root"] / "forged_policy_copy.json"
        value = json.loads(case["policy"].read_bytes())
        value[case["entry"]]["active_approval"] = bad
        write(forged, value)
        if reply_tamper:
            reply.write_bytes(b"tampered synthetic reply\n")
        self.runner(case, policy=forged, expected=2)
        assert not (case["root"] / "CLOCK_MEASURE_ATTEMPT1").exists()
        self.close(case, False)
        self.results.append(dict(case=name, entry=case["entry"], gate_exit=2,
                                 runner_exit=2, popen_calls=0))

    def run(self):
        self.positive(1, False)
        self.positive(2, True)
        self.positive(3, True)  # Different arbitrary job name, same real entry.
        self.negative(4, "false_with_field", lambda v: v.update(coexistence_other_mainline_job_name="BAD"), False)
        self.negative(5, "true_all_null", lambda v: v.update({k: None for k in v if k.startswith("coexistence_")}))
        self.negative(6, "decision_sha_wrong", lambda v: v.update(coexistence_decision_sha256="0" * 64))
        self.negative(7, "job_mismatch", lambda v: v.update(coexistence_other_mainline_job_name="DIFFERENT_JOB"))
        self.negative(8, "actual_reply_sha_wrong", lambda v: None, reply_tamper=True)
        self.positive(9, False, timeout=True)
        longest = max(len(str(p)) for p in self.base.rglob("*"))
        assert longest < 240, longest
        before = json.loads((Path(__file__).parent / "OLD_VERSION_SHA_BEFORE_V1.json").read_bytes())
        assert all(sha(path) == digest for path, digest in before.items())
        result = dict(status="PASS_LOCAL_SYNTHETIC_ONLY", cases=self.results,
            evidence_root=str(self.archive), test_records_base=str(self.base),
            production_records_base=str(PRODUCTION_BASE), longest_path_chars=longest,
            test_base_length=len(str(self.base)), production_base_length=len(str(PRODUCTION_BASE)),
            only_mock="SSH subprocess.Popen", server_connected=False,
            real_policy_write_or_init=False, policy_snapshot_sha256=sha(self.policy_snapshot),
            old_versions_unchanged=True, no_cleanup_or_retry=True)
        write(self.archive / "COMMANDS.json", self.commands)
        write(self.archive / "TEST_RESULT.json", result)
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    assert os.name == "nt", "fixed Windows transport runtime required"
    TestRun().run()
