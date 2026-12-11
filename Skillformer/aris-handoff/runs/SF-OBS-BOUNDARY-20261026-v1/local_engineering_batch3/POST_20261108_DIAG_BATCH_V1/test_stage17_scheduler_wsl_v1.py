# -*- coding: utf-8 -*-
"""Scheduler tests for stage v17 with fake run-one children (WSL/POSIX: process groups, /proc).

The real `schedule` runs with these stand-ins:
- `check_batch`: returns the cap without gating;
- `pin`: request pins return only the per-run time limit;
- `admission_check`: a scripted decision;
- `__file__`: points at a fake child, which acts out the case given by its run index and admission number.
Covered: the parallel limit, re-admission after a refusal before training, admissions running out
(NOT_STARTED_GPU), a child that started training then failed (CHILD_FAILED, never re-run), an overdue child
ended through its own process group (members that ignore SIGTERM included), children in the caller's session,
the batch deadline (NOT_STARTED_DEADLINE before admission; TERMINATED_AT_BATCH_DEADLINE for running children,
within the supervisor's 20 s), `end_groups` with leaders that ignore SIGTERM, the batch directory being created
by the scheduler and never reused, and the state/result files.
usage: python -I -B test_stage17_scheduler_wsl_v1.py
"""
from __future__ import annotations

import hashlib
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle"))  # old closure files
sys.path.insert(2, str(HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"))
import a4_remote_stage_v17 as stage  # noqa: E402

FAKE_CHILD = r'''
import json, os, signal, sys, time
from pathlib import Path
args = sys.argv[1:]
index = int(args[args.index("--index") + 1]); admission = int(args[args.index("--admission") + 1])
spec = json.loads(Path(args[args.index("--spec") + 1]).read_text())
out = Path(spec["runs"][index]["output_dir"])
log = Path(spec["batch_output_dir"]).parent / "timeline.jsonl"
def note(kind):
    with open(log, "a") as f:
        f.write(json.dumps({"index": index, "admission": admission, "kind": kind, "t": time.time(),
                            "pgid": os.getpgid(0), "pid": os.getpid()}) + "\n")
note("start")
case = spec["cases"][index]
if case == "ok":
    time.sleep(1.0); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "refuse_once":
    if admission == 1:
        time.sleep(0.3); note("end"); sys.exit(3)
    time.sleep(0.5); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "refuse_always":
    time.sleep(0.3); note("end"); sys.exit(3)
if case == "fail_after_start":
    out.mkdir(parents=True); time.sleep(0.5); note("end"); sys.exit(2)
if case == "hang":
    out.mkdir(parents=True)
    if os.fork() == 0:  # a grandchild in the same process group that ignores SIGTERM must also be ended
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        note("grandchild")
    time.sleep(300)
if case == "orphan":  # the leader exits at once while its worker (ignoring SIGTERM) keeps running
    out.mkdir(parents=True)
    if os.fork() == 0:
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        note("grandchild")
        time.sleep(300)
    time.sleep(0.5); note("end"); sys.exit(2)
if case == "stubborn":  # the leader itself ignores SIGTERM and overruns
    out.mkdir(parents=True)
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    time.sleep(300)
if case == "noisy":  # far more output than the log cap
    sys.stdout.buffer.write(b"x" * (3 << 20)); sys.stdout.flush()
    sys.stderr.buffer.write(b"e" * 1000); sys.stderr.flush()
    out.mkdir(parents=True); note("end"); sys.exit(0)
'''


def make_spec(root, cases, per_run=5):
    runs = []
    for i, _ in enumerate(cases):
        runs.append({"run_id": "r%d" % i, "policy": {"path": "/x", "sha256": "0" * 64},
                     "request": {"path": "/req%d" % i, "sha256": "0" * 64},
                     "output_dir": str(root / "runs" / ("r%d" % i) / "training")})
    batch = root / "batch"  # created by the scheduler itself
    spec = {"runs": runs, "max_parallel": 3, "poll_seconds": 30, "max_admissions": 2, "cases": cases,
            "batch_output_dir": str(batch)}
    path = root / "spec.json"
    path.write_text(json.dumps(spec))
    return spec, path, batch


class Scheduler(unittest.TestCase):
    def run_schedule(self, cases, *, per_run=5, deadline=60.0, decide=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self._last_root = str(root)
        child = root / "fake_child.py"
        child.write_text(FAKE_CHILD)
        spec, path, batch = make_spec(root, cases, per_run)
        decisions = []

        def admission(cap, running, margin):
            value = decide(running) if decide else "ADMIT"
            decisions.append((value, len(running)))
            return {"decision": value, "running": len(running)}
        with patch.object(stage, "check_batch", lambda s: 1000), \
                patch.object(stage, "pin", lambda item, cap=0: json.dumps({"limits": {"seconds": per_run}}).encode()), \
                patch.object(stage, "admission_check", admission), patch.object(stage, "CHILD_GRACE", 1.0), \
                patch.object(stage, "__file__", str(child)):
            started = time.monotonic()
            result = stage.schedule(spec, path, "0" * 64, time.monotonic() + deadline, batch)
            elapsed = time.monotonic() - started
        timeline = [json.loads(x) for x in (root / "timeline.jsonl").read_text().splitlines()] \
            if (root / "timeline.jsonl").exists() else []
        state = json.loads((batch / stage.STATE).read_text())
        stored = json.loads((batch / stage.RESULT).read_text())
        self.assertEqual(stored["runs"], result["runs"])
        self.assertEqual(state["runs"], result["runs"])
        return result, timeline, decisions, elapsed

    def test_parallel_limit_readmission_failure_and_exhaustion(self):
        cases = ["ok", "refuse_once", "refuse_always", "fail_after_start", "ok", "ok"]
        result, timeline, _, _ = self.run_schedule(cases)
        status = {k: v["status"] for k, v in result["runs"].items()}
        self.assertEqual(status, {"r0": "CHILD_EXIT0", "r1": "CHILD_EXIT0", "r2": "NOT_STARTED_GPU",
                                  "r3": "CHILD_FAILED", "r4": "CHILD_EXIT0", "r5": "CHILD_EXIT0"})
        self.assertEqual([a["admission"] for a in result["runs"]["r1"]["admissions"]], [1, 2])
        self.assertEqual(len(result["runs"]["r2"]["admissions"]), 2)
        self.assertEqual(len(result["runs"]["r3"]["admissions"]), 1)  # started training: never run again
        events = sorted((e["t"], 1 if e["kind"] == "start" else -1) for e in timeline)
        live = peak = 0
        for _, delta in events:
            live += delta
            peak = max(peak, live)
        self.assertLessEqual(peak, 3)
        self.assertTrue(all(e["pgid"] == e["pid"] for e in timeline if e["kind"] == "start"))  # own process group
        RESULTS["parallel_readmission_failure_exhaustion"] = {"peak_parallel": peak, "status": status}

    def test_overdue_child_group_ended_inside_the_session(self):
        cases = ["hang", "ok"]
        session = os.getsid(0)
        seen = {}

        def decide(running):
            for child in running.values():
                seen["sid"] = os.getsid(child["process"].pid)
                seen["pgid"] = (os.getpgid(child["process"].pid), child["process"].pid)
            return "ADMIT"
        result, timeline, _, elapsed = self.run_schedule(cases, per_run=2, deadline=40.0, decide=decide)
        self.assertEqual(seen["sid"], session)  # same session: the supervisor's census still sees the children
        self.assertEqual(seen["pgid"][0], seen["pgid"][1])  # but each child leads its own process group
        self.assertEqual(result["runs"]["r0"]["status"], "CHILD_FAILED")
        self.assertTrue(result["runs"]["r0"].get("overdue_terminated"))
        self.assertEqual(result["runs"]["r1"]["status"], "CHILD_EXIT0")
        self.assertLess(elapsed, 30)
        grandchildren = [e["pid"] for e in timeline if e["kind"] == "grandchild"]
        self.assertEqual(len(grandchildren), 1)
        time.sleep(1.0)
        self.assertEqual([p for p in [e["pid"] for e in timeline] if alive(p)], [])
        RESULTS["overdue_group_ended_including_sigterm_ignoring_grandchild"] = {"elapsed": round(elapsed, 1)}

    def test_wait_is_not_retry_and_deadline_stops_admission(self):
        calls = {"n": 0}

        def decide(running):
            calls["n"] += 1
            return "WAIT" if calls["n"] <= 2 else "ADMIT"
        with patch.object(stage, "time", wraps=time) as fake_time:
            fake_time.sleep = lambda s: time.sleep(min(s, 0.2))
            result, timeline, decisions, _ = self.run_schedule(["ok", "ok"], decide=decide)
        self.assertEqual({k: v["status"] for k, v in result["runs"].items()}, {"r0": "CHILD_EXIT0", "r1": "CHILD_EXIT0"})
        self.assertEqual(len(result["runs"]["r0"]["admissions"]), 1)
        self.assertEqual([d[0] for d in decisions][:2], ["WAIT", "WAIT"])
        result, timeline, _, _ = self.run_schedule(["ok", "ok", "ok"], per_run=30, deadline=20.0)
        status = {k: v["status"] for k, v in result["runs"].items()}
        self.assertTrue(all(s == "NOT_STARTED_DEADLINE" for s in status.values()), status)
        self.assertEqual(timeline, [])
        RESULTS["wait_not_retry_and_deadline"] = status

    def test_running_children_ended_at_batch_deadline(self):
        def decide(running):
            for child in running.values():
                child["deadline"] = float("inf")  # reach the batch-deadline path instead of the overdue path
            return "ADMIT"
        result, timeline, _, elapsed = self.run_schedule(["hang", "hang", "ok"], per_run=5, deadline=12.0,
                                                         decide=decide)
        status = {k: v["status"] for k, v in result["runs"].items()}
        self.assertEqual(status, {"r0": "TERMINATED_AT_BATCH_DEADLINE", "r1": "TERMINATED_AT_BATCH_DEADLINE",
                                  "r2": "CHILD_EXIT0"})
        self.assertLess(elapsed, 12.0 + 8.0)  # inside the supervisor's 20 s after the deadline
        time.sleep(1.0)
        self.assertEqual([p for p in [e["pid"] for e in timeline] if alive(p)], [])
        RESULTS["batch_deadline_ends_running_groups"] = {"elapsed": round(elapsed, 1), "status": status}

    def test_end_groups_leader_ignoring_sigterm(self):
        code = "; ".join(["import os, signal, sys, time", "signal.signal(signal.SIGTERM, signal.SIG_IGN)",
                          "pid = os.fork()", "print(os.getpid(), flush=True)", "time.sleep(300)"])
        procs = [subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, preexec_fn=stage.child_setup)
                 for _ in range(3)]
        pids = [int(p.stdout.readline()) for p in procs for _ in range(2)]
        started = time.monotonic()
        codes = stage.end_groups(procs, 2.0)
        took = time.monotonic() - started
        for p in procs:
            p.stdout.close()
        self.assertEqual(codes, [-signal.SIGKILL] * 3)
        self.assertTrue(1.9 <= took < 5.0, took)  # one shared grace for all groups, then SIGKILL
        time.sleep(1.0)
        self.assertEqual([p for p in pids if alive(p)], [])
        RESULTS["end_groups_stubborn_leaders"] = {"seconds": round(took, 2), "codes": codes}

    def test_batch_directory_must_not_exist(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "batch").mkdir()
        spec = {"per_task_user_execution_authorized": True, "batch_output_dir": str(root / "batch")}
        path = root / "spec.json"
        path.write_bytes(json.dumps(spec).encode())
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        with patch.object(stage, "schedule", lambda *a: self.fail("scheduler must not start")):
            code = stage.main(["batch", "--spec", str(path), "--spec-sha256", sha, "--supervised-deadline", "1e12"])
        self.assertEqual(code, 2)
        with patch.object(stage, "check_batch", lambda s: 1000),                 patch.object(stage, "pin", lambda item, cap=0: json.dumps({"limits": {"seconds": 5}}).encode()):
            spec2, path2, batch2 = make_spec(root / "second", ["ok"]) if (root / "second").mkdir() is None else None
            batch2.mkdir()
            with self.assertRaises(FileExistsError):
                stage.schedule(spec2, path2, "0" * 64, time.monotonic() + 60, batch2)
        RESULTS["existing_batch_directory_refused"] = True


def alive(pid):
    try:
        return Path("/proc/%d/stat" % pid).read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError:
        return False


class ReviewOneFixes(Scheduler):
    """Review round 1: B2 (leader exits with a live worker; overdue leaders share one grace) and B5 (bounded logs)."""

    def test_leader_exit_ends_surviving_worker_before_release(self):
        result, timeline, decisions, _ = self.run_schedule(["orphan", "ok"], per_run=30, deadline=60.0)
        self.assertEqual(result["runs"]["r0"]["status"], "CHILD_FAILED")
        self.assertFalse(result["runs"]["r0"].get("overdue_terminated", False))
        grandchildren = [e["pid"] for e in timeline if e["kind"] == "grandchild"]
        self.assertEqual(len(grandchildren), 1)
        time.sleep(1.0)
        self.assertEqual([p for p in grandchildren if alive(p)], [])
        RESULTS["leader_exit_ends_surviving_worker"] = True

    def test_overdue_stubborn_leaders_share_one_grace(self):
        with patch.object(stage, "OVERDUE_GRACE", 2.0):
            result, timeline, _, elapsed = self.run_schedule(["stubborn"] * 3, per_run=1, deadline=60.0)
        status = {k: v["status"] for k, v in result["runs"].items()}
        self.assertEqual(set(status.values()), {"CHILD_FAILED"})
        self.assertTrue(all(v.get("overdue_terminated") for v in result["runs"].values()))
        self.assertLess(elapsed, 1 + 1.0 + 5 + 2.0 + 3)  # limit + grace + one poll + ONE shared grace + slack
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["overdue_stubborn_leaders_one_grace"] = {"elapsed": round(elapsed, 1)}

    def test_child_logs_are_bounded(self):
        tmp_result, _, _, _ = self.run_schedule(["noisy"], per_run=30, deadline=60.0)
        self.assertEqual(tmp_result["runs"]["r0"]["status"], "CHILD_EXIT0")
        RESULTS["child_logs_bounded"] = LOGS.pop()


for _name in ("test_leader_exit_ends_surviving_worker_before_release", "test_overdue_stubborn_leaders_share_one_grace",
              "test_child_logs_are_bounded"):
    setattr(Scheduler, _name, getattr(ReviewOneFixes, _name))
del ReviewOneFixes  # its tests now belong to Scheduler, so nothing runs twice

LOGS = []
_original_run_schedule = Scheduler.run_schedule


def _run_schedule_with_logs(self, cases, **kw):
    """Also records the child log sizes of a noisy run before the temporary directory goes away."""
    out = _original_run_schedule(self, cases, **kw)
    if cases == ["noisy"]:
        root = Path(self._last_root)
        logs = sorted((root / "runs" / "r0").glob("child_a*_std*.bin"))
        sizes = {p.name: p.stat().st_size for p in logs}
        note = (root / "runs" / "r0" / "child_a1_stdout.bin").read_bytes()[-64:]
        assert all(size <= (1 << 20) for size in sizes.values()), sizes
        assert sizes["child_a1_stderr.bin"] == 1000 and b"log truncated" in note, (sizes, note)
        LOGS.append({"sizes": sizes, "note": note.decode("ascii", "replace").strip()})
    return out


Scheduler.run_schedule = _run_schedule_with_logs
RESULTS = {}

if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
