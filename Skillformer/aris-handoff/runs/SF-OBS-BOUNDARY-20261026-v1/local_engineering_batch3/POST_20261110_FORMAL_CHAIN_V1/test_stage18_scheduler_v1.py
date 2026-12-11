# -*- coding: utf-8 -*-
"""Scheduler tests for stage v18 with fake run-one children (server, POSIX: process groups, /proc). Suite `stage18`.

As in the stage v17 tests, the real `schedule` runs with stand-ins: `check_batch` returns the cap and empty identities,
`pin` returns only the per-run time limit, `admission_check` is scripted, and `__file__` points at a fake child that
acts out its case. `classify_failure` is replaced by a reader of a marker the fake child leaves (`MARK` = NUMERIC or
OTHER); the real `classify_failure` is tested on real failure records in test_stage18_classify_v1.
New in v18: the pause after a verified failure (NUMERIC and OTHER), queued runs and later GPU refusals becoming
NOT_STARTED_PAUSED, running siblings finishing normally, overdue children counted as failures, batch_status and the
not-started list. Kept from v17 (process level): parallel limit, readmission, exhaustion, process groups inside the
session, overdue and stubborn groups with one shared grace, a leader exiting with a live worker, the batch deadline,
the bounded child logs and the refusal of an existing batch directory.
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
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]  # run v16 (GPU_MARGIN_MIB) imports the data boundary
import a4_remote_stage_v18 as stage  # noqa: E402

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
def fail(mark, after):
    out.mkdir(parents=True); time.sleep(after); (out / "MARK").write_text(mark); note("end"); sys.exit(2)
note("start")
case = spec["cases"][index]
if case == "ok":
    time.sleep(1.0); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "ok_slow":
    time.sleep(3.0); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "refuse_once":
    if admission == 1:
        time.sleep(0.3); note("end"); sys.exit(3)
    time.sleep(0.5); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "refuse_slow":
    time.sleep(2.0); note("end"); sys.exit(3)
if case == "refuse_always":
    time.sleep(0.3); note("end"); sys.exit(3)
def after_r1():  # deterministic order: fail only once the scheduler has admitted r1 (it creates r1's directory)
    sibling = Path(spec["runs"][1]["output_dir"]).parent
    for _ in range(600):
        if sibling.exists():
            return
        time.sleep(0.05)
if case == "fail_numeric":
    fail("NUMERIC", 0.5)
if case == "fail_other":
    fail("OTHER", 0.5)
if case == "fail_numeric_after_r1":
    after_r1(); fail("NUMERIC", 0.1)
if case == "fail_other_after_r1":
    after_r1(); fail("OTHER", 0.1)
if case == "fail_numeric_late":
    fail("NUMERIC", 2.0)
if case == "fail_config":  # refused before any training directory exists
    time.sleep(0.3); note("end"); sys.exit(2)
if case == "hang":
    out.mkdir(parents=True)
    if os.fork() == 0:
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        note("grandchild")
    time.sleep(300)
if case == "orphan":
    out.mkdir(parents=True)
    if os.fork() == 0:
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        note("grandchild")
        time.sleep(300)
    time.sleep(0.5); note("end"); sys.exit(2)
if case == "stubborn":
    out.mkdir(parents=True)
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    time.sleep(300)
if case == "noisy":
    sys.stdout.buffer.write(b"x" * (3 << 20)); sys.stdout.flush()
    sys.stderr.buffer.write(b"e" * 1000); sys.stderr.flush()
    out.mkdir(parents=True); note("end"); sys.exit(0)
'''
RESULTS = {}


def fake_classify(output_dir, identity):
    mark = Path(output_dir) / "MARK"
    if not mark.is_file():
        return "OTHER_FAILURE", {"record": "MISSING"}
    return ("NUMERIC_FAILURE" if mark.read_text() == "NUMERIC" else "OTHER_FAILURE"), {"record": "VALID"}


def make_spec(root, cases, parallel):
    runs = [{"run_id": "r%d" % i, "policy": {"path": "/x", "sha256": "0" * 64},
             "request": {"path": "/req%d" % i, "sha256": "0" * 64},
             "output_dir": str(root / "runs" / ("r%d" % i) / "training")} for i, _ in enumerate(cases)]
    batch = root / "batch"
    spec = {"runs": runs, "max_parallel": parallel, "poll_seconds": 30, "max_admissions": 2, "cases": cases,
            "batch_output_dir": str(batch)}
    path = root / "spec.json"
    path.write_text(json.dumps(spec))
    return spec, path, batch


def alive(pid):
    try:
        return Path("/proc/%d/stat" % pid).read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError:
        return False


class Scheduler(unittest.TestCase):
    def run_schedule(self, cases, *, parallel=2, per_run=5, deadline=60.0, decide=None, keep=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        child = root / "fake_child.py"
        child.write_text(FAKE_CHILD)
        spec, path, batch = make_spec(root, cases, parallel)

        def admission(cap, running, margin):
            return {"decision": decide(running) if decide else "ADMIT", "running": len(running)}
        with patch.object(stage, "check_batch", lambda s: (1000, {r["run_id"]: {} for r in s["runs"]})), \
                patch.object(stage, "pin", lambda item, cap=0: json.dumps({"limits": {"seconds": per_run}}).encode()), \
                patch.object(stage, "admission_check", admission), patch.object(stage, "CHILD_GRACE", 1.0), \
                patch.object(stage, "classify_failure", fake_classify), patch.object(stage, "__file__", str(child)):
            started = time.monotonic()
            result = stage.schedule(spec, path, "0" * 64, time.monotonic() + deadline, batch)
            elapsed = time.monotonic() - started
        timeline = [json.loads(x) for x in (root / "timeline.jsonl").read_text().splitlines()] \
            if (root / "timeline.jsonl").exists() else []
        state = json.loads((batch / stage.STATE).read_text())
        stored = json.loads((batch / stage.RESULT).read_text())
        self.assertEqual((stored["runs"], state["runs"]), (result["runs"], result["runs"]))
        self.assertEqual((stored["batch_status"], stored["pause"]), (result["batch_status"], result["pause"]))
        if keep is not None:
            keep.update(root=root, logs={p.name: p.stat().st_size for p in (root / "runs" / "r0").glob("child_a*")},
                        note=(root / "runs" / "r0" / "child_a1_stdout.bin").read_bytes()[-64:]
                        if (root / "runs" / "r0" / "child_a1_stdout.bin").exists() else b"")
        return result, timeline, elapsed

    @staticmethod
    def status(result):
        return {k: v["status"] for k, v in result["runs"].items()}

    def test_all_ok_readmission_and_exhaustion_do_not_pause(self):
        result, timeline, _ = self.run_schedule(["ok", "refuse_once", "refuse_always", "ok"])
        self.assertEqual(self.status(result), {"r0": "CHILD_EXIT0", "r1": "CHILD_EXIT0", "r2": "NOT_STARTED_GPU",
                                               "r3": "CHILD_EXIT0"})
        self.assertEqual([a["admission"] for a in result["runs"]["r1"]["admissions"]], [1, 2])
        self.assertEqual((result["batch_status"], result["pause"], result["not_started"]), ("ALL_RUNS_ENDED", None, ["r2"]))
        events = sorted((e["t"], 1 if e["kind"] == "start" else -1) for e in timeline)
        live = peak = 0
        for _, delta in events:
            live += delta
            peak = max(peak, live)
        self.assertLessEqual(peak, 2)
        self.assertTrue(all(e["pgid"] == e["pid"] for e in timeline if e["kind"] == "start"))
        RESULTS["no_pause_without_failure"] = {"peak_parallel": peak, "status": self.status(result)}

    def test_numeric_failure_pauses_queue(self):
        result, timeline, _ = self.run_schedule(["fail_numeric", "ok", "ok"], parallel=1)
        self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "NOT_STARTED_PAUSED",
                                               "r2": "NOT_STARTED_PAUSED"})
        self.assertEqual((result["batch_status"], result["pause"]["run_id"], result["pause"]["status"]),
                         ("PAUSED_AFTER_FAILURE", "r0", "NUMERIC_FAILURE"))
        self.assertEqual({e["index"] for e in timeline if e["kind"] == "start"}, {0})  # nothing admitted afterwards
        self.assertEqual(result["not_started"], ["r1", "r2"])
        RESULTS["numeric_failure_pauses"] = self.status(result)

    def test_other_failure_pauses_including_refusal_before_training(self):
        for case in ("fail_other", "fail_config"):
            result, _, _ = self.run_schedule([case, "ok"], parallel=1)
            self.assertEqual(self.status(result), {"r0": "OTHER_FAILURE", "r1": "NOT_STARTED_PAUSED"}, case)
            self.assertEqual(result["batch_status"], "PAUSED_AFTER_FAILURE")
        self.assertEqual(result["runs"]["r0"]["failure_evidence"], {"record": "MISSING"})
        RESULTS["other_failure_pauses"] = True

    def test_running_sibling_finishes_and_later_refusal_is_not_readmitted(self):
        # r0 fails only after r1 was admitted, so the order no longer depends on how fast the state file is fsynced
        result, _, _ = self.run_schedule(["fail_numeric_after_r1", "ok_slow", "ok"], parallel=2)
        self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "CHILD_EXIT0", "r2": "NOT_STARTED_PAUSED"})
        result, _, _ = self.run_schedule(["fail_numeric_after_r1", "refuse_slow", "ok"], parallel=2)
        self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "NOT_STARTED_PAUSED",
                                               "r2": "NOT_STARTED_PAUSED"})
        self.assertEqual(len(result["runs"]["r1"]["admissions"]), 1)
        result, _, _ = self.run_schedule(["fail_other_after_r1", "fail_numeric_late"], parallel=2)
        self.assertEqual((result["pause"]["run_id"], self.status(result)), ("r0", {"r0": "OTHER_FAILURE",
                                                                                   "r1": "NUMERIC_FAILURE"}))
        RESULTS["sibling_finishes_refusal_not_readmitted_first_failure_named"] = True

    def test_overdue_child_is_a_failure_and_its_group_ends(self):
        session = os.getsid(0)
        seen = {}

        def decide(running):
            for child in running.values():
                seen["sid"] = os.getsid(child["process"].pid)
            return "ADMIT"
        result, timeline, elapsed = self.run_schedule(["hang", "ok"], per_run=2, deadline=40.0, decide=decide)
        self.assertEqual(seen["sid"], session)
        self.assertEqual(self.status(result), {"r0": "OTHER_FAILURE", "r1": "CHILD_EXIT0"})
        self.assertTrue(result["runs"]["r0"].get("overdue_terminated"))
        self.assertLess(elapsed, 30)
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["overdue_is_failure_group_ended"] = {"elapsed": round(elapsed, 1)}

    def test_leader_exit_and_stubborn_leaders(self):
        result, timeline, _ = self.run_schedule(["orphan", "ok"], per_run=30)
        self.assertEqual(self.status(result)["r0"], "OTHER_FAILURE")
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if e["kind"] == "grandchild" and alive(e["pid"])], [])
        with patch.object(stage, "OVERDUE_GRACE", 2.0):
            result, timeline, elapsed = self.run_schedule(["stubborn", "stubborn"], per_run=1)
        # r0 is always admitted and overdue; r1 too unless r0 was already found overdue (slow state fsync), in which
        # case the pause correctly keeps r1 out
        admitted = [k for k, v in result["runs"].items() if v["admissions"]]
        self.assertIn("r0", admitted)
        self.assertTrue(all(result["runs"][k]["status"] == "OTHER_FAILURE" and result["runs"][k]["overdue_terminated"]
                            for k in admitted))
        self.assertTrue(all(v["status"] == "NOT_STARTED_PAUSED" for k, v in result["runs"].items() if k not in admitted))
        self.assertLess(elapsed, 1 + 1.0 + 5 + 2.0 + 3)
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["leader_exit_and_stubborn_leaders"] = {"elapsed": round(elapsed, 1)}

    def test_batch_deadline(self):
        result, timeline, _ = self.run_schedule(["ok", "ok"], per_run=30, deadline=20.0)
        self.assertEqual(set(self.status(result).values()), {"NOT_STARTED_DEADLINE"})
        self.assertEqual((timeline, result["batch_status"]), ([], "ALL_RUNS_ENDED"))

        def decide(running):
            for child in running.values():
                child["deadline"] = float("inf")
            return "ADMIT"
        # v17's setup: three runs admitted at once, so each admission's `decide` lifts the per-run limit of the runs
        # already running (max_parallel 3 only exercises the loop here; check_batch, which refuses it, is stubbed)
        result, timeline, elapsed = self.run_schedule(["hang", "hang", "ok"], parallel=3, per_run=5, deadline=12.0,
                                                      decide=decide)
        self.assertEqual(self.status(result), {"r0": "TERMINATED_AT_BATCH_DEADLINE", "r1": "TERMINATED_AT_BATCH_DEADLINE",
                                               "r2": "CHILD_EXIT0"})
        self.assertLess(elapsed, 12.0 + 8.0)
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["batch_deadline"] = self.status(result)

    def test_logs_bounded_and_existing_directory_refused(self):
        keep = {}
        result, _, _ = self.run_schedule(["noisy"], per_run=30, keep=keep)
        self.assertEqual(self.status(result)["r0"], "CHILD_EXIT0")
        self.assertTrue(all(size <= (1 << 20) for size in keep["logs"].values()))
        self.assertIn(b"log truncated", keep["note"])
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
        RESULTS["logs_bounded_and_existing_directory_refused"] = keep["logs"]

    def test_end_groups_leader_ignoring_sigterm(self):
        code = "; ".join(["import os, signal, sys, time", "signal.signal(signal.SIGTERM, signal.SIG_IGN)",
                          "pid = os.fork()", "print(os.getpid(), flush=True)", "time.sleep(300)"])
        procs = [subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, preexec_fn=stage.child_setup)
                 for _ in range(2)]
        pids = [int(p.stdout.readline()) for p in procs for _ in range(2)]
        codes = stage.end_groups(procs, 2.0)
        for p in procs:
            p.stdout.close()
        self.assertEqual(codes, [-signal.SIGKILL] * 2)
        time.sleep(1.0)
        self.assertEqual([p for p in pids if alive(p)], [])
        RESULTS["end_groups_stubborn"] = codes


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
