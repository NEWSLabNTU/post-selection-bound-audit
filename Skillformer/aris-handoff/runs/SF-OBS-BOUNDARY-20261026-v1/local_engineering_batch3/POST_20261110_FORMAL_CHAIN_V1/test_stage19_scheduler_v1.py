# -*- coding: utf-8 -*-
"""Scheduler tests for stage v19 with fake run-one children (server, POSIX: process groups, /proc). Suite `stage19`.

As in the stage v18 tests, the real `schedule` runs with stand-ins: `check_batch` returns a batch info with the cap
and per-run identities (time limit, expiry, recorder), `admission_check` is scripted, `classify_failure` reads a
marker the fake child leaves (the real one is tested in test_stage19_classify_v1), and `__file__` points at a fake
child that acts out its case. GUARD_MARGIN, SPAWN_LIMIT and CHILD_GRACE are shortened so the cases run in seconds.

New in v19:
- the v17r spawn-clock rules: a guard sample before admission (DEADLINE, CLOCK_STOP on skewed deadlines, the run's
  authorization expiry), the admission's own stamp passed to the child with the run's T, exit 5 readmitted like
  exit 3 and, when exhausted, NOT_STARTED_DEADLINE with cause SPAWN_LATE;
- scheduler_pid in the state and the real bind_scheduler run inside a live child; run-one refused before any closure
  load when there is no state, another parent, or a finished batch, and exit 5 for a late spawn;
- design 3(iii)/(iv): nothing stays pending after the loop; the terminal-state check refuses inconsistent end states;
- the never-started cause (GPU, DEADLINE, PAUSED, SPAWN_LATE, CLOCK_INCONSISTENT).
Kept from v18 (process level): pause after NUMERIC/OTHER failures, parallel limit, readmission, process groups inside
the session, overdue and stubborn groups with one shared grace, a leader exiting with a live worker, the batch
deadline, bounded child logs and the refusal of an existing batch directory.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]  # run v17 (GPU_MARGIN_MIB) imports the data boundary
import a4_remote_stage_v19 as stage  # noqa: E402

FAKE_CHILD = r'''
import json, os, signal, sys, time
from pathlib import Path
args = sys.argv[1:]
def arg(name):
    return args[args.index(name) + 1]
index = int(arg("--index")); admission = int(arg("--admission"))
spec = json.loads(Path(arg("--spec")).read_text())
out = Path(spec["runs"][index]["output_dir"])
log = Path(spec["batch_output_dir"]).parent / "timeline.jsonl"
def note(kind, **extra):
    with open(log, "a") as f:
        f.write(json.dumps(dict(extra, index=index, admission=admission, kind=kind, t=time.time(),
                                pgid=os.getpgid(0), pid=os.getpid())) + "\n")
note("start", run_seconds=float(arg("--run-seconds")), admitted=float(arg("--admitted-monotonic")),
     now=time.monotonic(), auth_deadline=float(arg("--auth-deadline-monotonic")),
     supervised=float(arg("--supervised-deadline-monotonic")), expires=arg("--auth-expires-at"))
def fail(mark, after):
    out.mkdir(parents=True); time.sleep(after); (out / "MARK").write_text(mark); note("end"); sys.exit(2)
case = spec["cases"][index]
if case == "ok":
    time.sleep(1.0); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "ok_slow":
    time.sleep(3.0); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "bound":
    sys.path.insert(0, spec["stage_dir"])
    import a4_remote_stage_v19 as st
    try:
        st.bind_scheduler(spec)
        note("bound_ok")
    except ValueError as exc:
        note("bound_refused", error=str(exc))
    out.mkdir(parents=True); sys.exit(0)
if case == "refuse_once":
    if admission == 1:
        time.sleep(0.3); note("end"); sys.exit(3)
    time.sleep(0.5); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "refuse_slow":
    time.sleep(2.0); note("end"); sys.exit(3)
if case == "refuse_always":
    time.sleep(0.3); note("end"); sys.exit(3)
if case == "late_once":
    if admission == 1:
        time.sleep(0.3); note("end"); sys.exit(5)
    time.sleep(0.5); out.mkdir(parents=True); note("end"); sys.exit(0)
if case == "late_always":
    time.sleep(0.3); note("end"); sys.exit(5)
if case == "late_slow":
    time.sleep(2.0); note("end"); sys.exit(5)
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
RECORDER = {"recorder_byte_cap": 320 << 20, "diag_every": 100, "anomaly_norm": 100.0, "anomaly_gap": 10,
            "snapshot_every": 960}


def fake_classify(output_dir, identity):
    mark = Path(output_dir) / "MARK"
    if not mark.is_file():
        return "OTHER_FAILURE", {"record": "MISSING"}
    return ("NUMERIC_FAILURE" if mark.read_text() == "NUMERIC" else "OTHER_FAILURE"), {"record": "VALID"}


def iso_in(seconds):
    return (datetime.now(timezone.utc) + timedelta(seconds=seconds)).isoformat()


def make_spec(root, cases, parallel, admissions=2):
    runs = [{"run_id": "r%d" % i, "policy": {"path": "/x", "sha256": "0" * 64},
             "request": {"path": "/req%d" % i, "sha256": "0" * 64},
             "output_dir": str(root / "runs" / ("r%d" % i) / "training")} for i, _ in enumerate(cases)]
    batch = root / "batch"
    spec = {"runs": runs, "max_parallel": parallel, "poll_seconds": 30, "max_admissions": admissions, "cases": cases,
            "batch_output_dir": str(batch), "stage_dir": str(HERE)}
    path = root / "spec.json"
    path.write_text(json.dumps(spec))
    return spec, path, batch


def fake_info(spec, per_run, expires):
    return {"cap": 1000, "purpose": stage.PURPOSE_E, "plan_sha256": "e" * 64, "segment": "Q1", "q_lock_sha256": None,
            "edet": None, "continuation_sha256": None,
            "identities": {r["run_id"]: {"attempt_id": "att_" + r["run_id"], "seconds": per_run, "expires_at": expires,
                                         "recorder": dict(RECORDER)} for r in spec["runs"]}}


def alive(pid):
    try:
        return Path("/proc/%d/stat" % pid).read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError:
        return False


class Scheduler(unittest.TestCase):
    def run_schedule(self, cases, *, parallel=2, per_run=5, deadline=60.0, decide=None, keep=None, admissions=2,
                     expires_in=86400.0, utc_skew=0.0, guard=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        child = root / "fake_child.py"
        child.write_text(FAKE_CHILD)
        spec, path, batch = make_spec(root, cases, parallel, admissions)
        expires = iso_in(expires_in)

        def admission(cap, running, margin):
            return {"decision": decide(running) if decide else "ADMIT", "running": len(running)}
        patches = [patch.object(stage, "check_batch", lambda s: fake_info(s, per_run, expires)),
                   patch.object(stage, "admission_check", admission), patch.object(stage, "CHILD_GRACE", 1.0),
                   patch.object(stage, "GUARD_MARGIN", 1.0), patch.object(stage, "SPAWN_LIMIT", 1.0),
                   patch.object(stage, "classify_failure", fake_classify), patch.object(stage, "__file__", str(child))]
        if guard is not None:
            patches.append(patch.object(stage, "evaluate_guard", guard))
        with contextlib.ExitStack() as stack:
            for item in patches:
                stack.enter_context(item)
            started = time.monotonic()
            d_mono = time.monotonic() + deadline
            d_utc = datetime.now(timezone.utc) + timedelta(seconds=deadline + utc_skew)
            result = stage.schedule(spec, path, "0" * 64, d_mono, d_utc, batch)
            elapsed = time.monotonic() - started
        timeline = [json.loads(x) for x in (root / "timeline.jsonl").read_text().splitlines()] \
            if (root / "timeline.jsonl").exists() else []
        state = json.loads((batch / stage.STATE).read_text())
        stored = json.loads((batch / stage.RESULT).read_text())
        self.assertEqual((stored["runs"], state["runs"]), (result["runs"], result["runs"]))
        self.assertEqual((stored["batch_status"], stored["pause"]), (result["batch_status"], result["pause"]))
        self.assertEqual((stored["schema"], state["schema"]), (stage.RESULT_SCHEMA, stage.STATE_SCHEMA))
        self.assertEqual(state["scheduler_pid"], os.getpid())
        self.assertTrue(all(row["recorder"] == RECORDER for row in state["runs"].values()))
        for row in state["runs"].values():  # every row ends terminal with a cause iff never started
            self.assertIn(row["status"], stage.SCHEDULER_TERMINAL)
            self.assertEqual(row["not_started_cause"] is None, row["status"] not in stage.NEVER_STARTED)
        if keep is not None:
            keep.update(root=root, logs={p.name: p.stat().st_size for p in (root / "runs" / "r0").glob("child_a*")},
                        note=(root / "runs" / "r0" / "child_a1_stdout.bin").read_bytes()[-64:]
                        if (root / "runs" / "r0" / "child_a1_stdout.bin").exists() else b"")
        return result, timeline, elapsed

    @staticmethod
    def status(result):
        return {k: v["status"] for k, v in result["runs"].items()}

    @staticmethod
    def causes(result):
        return {k: v["not_started_cause"] for k, v in result["runs"].items()}

    def test_readmission_exhaustion_and_spawn_late(self):
        result, timeline, _ = self.run_schedule(["ok", "refuse_once", "refuse_always", "late_once", "late_always"])
        self.assertEqual(self.status(result), {"r0": "CHILD_EXIT0", "r1": "CHILD_EXIT0", "r2": "NOT_STARTED_GPU",
                                               "r3": "CHILD_EXIT0", "r4": "NOT_STARTED_DEADLINE"})
        self.assertEqual(self.causes(result), {"r0": None, "r1": None, "r2": "GPU", "r3": None, "r4": "SPAWN_LATE"})
        self.assertEqual([a["exit_code"] for a in result["runs"]["r3"]["admissions"]], [5, 0])
        self.assertEqual([a["exit_code"] for a in result["runs"]["r4"]["admissions"]], [5, 5])
        self.assertEqual((result["batch_status"], result["pause"], result["not_started"]),
                         ("ALL_RUNS_ENDED", None, ["r2", "r4"]))
        events = sorted((e["t"], 1 if e["kind"] == "start" else -1) for e in timeline if e["kind"] in ("start", "end"))
        live = peak = 0
        for _, delta in events:
            live += delta
            peak = max(peak, live)
        self.assertLessEqual(peak, 2)
        starts = [e for e in timeline if e["kind"] == "start"]
        self.assertTrue(all(e["pgid"] == e["pid"] for e in starts))
        self.assertTrue(all(e["run_seconds"] == 5.0 and 0 <= e["now"] - e["admitted"] <= 5.0 for e in starts))
        admissions = [a for row in result["runs"].values() for a in row["admissions"]]
        self.assertTrue(all(a["guard"]["outcome"] == "PASS" and "started_monotonic" in a and "finished_monotonic" in a
                            and a["overdue_terminated"] is False for a in admissions))
        self.assertTrue(all(abs(e["auth_deadline"] - (e["admitted"] + 86400.0)) < 120.0 for e in starts))
        RESULTS["readmission_exhaustion_spawn_late"] = {"peak_parallel": peak, "status": self.status(result),
                                                        "causes": self.causes(result)}

    def test_child_bound_to_live_scheduler(self):
        result, timeline, _ = self.run_schedule(["bound"], parallel=1)
        self.assertEqual(self.status(result), {"r0": "CHILD_EXIT0"})
        self.assertEqual([e["kind"] for e in timeline if e["kind"].startswith("bound")], ["bound_ok"])
        RESULTS["child_bound_to_live_scheduler"] = True

    def test_numeric_failure_pauses_queue(self):
        result, timeline, _ = self.run_schedule(["fail_numeric", "ok", "ok"], parallel=1)
        self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "NOT_STARTED_PAUSED",
                                               "r2": "NOT_STARTED_PAUSED"})
        self.assertEqual(self.causes(result), {"r0": None, "r1": "PAUSED", "r2": "PAUSED"})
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

    def test_running_sibling_finishes_and_later_refusals_are_not_readmitted(self):
        result, _, _ = self.run_schedule(["fail_numeric_after_r1", "ok_slow", "ok"], parallel=2)
        self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "CHILD_EXIT0", "r2": "NOT_STARTED_PAUSED"})
        for late in ("refuse_slow", "late_slow"):
            result, _, _ = self.run_schedule(["fail_numeric_after_r1", late, "ok"], parallel=2)
            self.assertEqual(self.status(result), {"r0": "NUMERIC_FAILURE", "r1": "NOT_STARTED_PAUSED",
                                                   "r2": "NOT_STARTED_PAUSED"}, late)
            self.assertEqual(len(result["runs"]["r1"]["admissions"]), 1)
        result, _, _ = self.run_schedule(["fail_other_after_r1", "fail_numeric_late"], parallel=2)
        self.assertEqual((result["pause"]["run_id"], self.status(result)), ("r0", {"r0": "OTHER_FAILURE",
                                                                                   "r1": "NUMERIC_FAILURE"}))
        RESULTS["sibling_finishes_refusals_not_readmitted_first_failure_named"] = True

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
        self.assertTrue(result["runs"]["r0"]["admissions"][-1]["overdue_terminated"])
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
        admitted = [k for k, v in result["runs"].items() if v["admissions"]]
        self.assertIn("r0", admitted)
        self.assertTrue(all(result["runs"][k]["status"] == "OTHER_FAILURE"
                            and result["runs"][k]["admissions"][-1]["overdue_terminated"] for k in admitted))
        self.assertTrue(all(v["status"] == "NOT_STARTED_PAUSED" for k, v in result["runs"].items() if k not in admitted))
        self.assertLess(elapsed, 1 + 1.0 + 1.0 + 5 + 2.0 + 3)
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["leader_exit_and_stubborn_leaders"] = {"elapsed": round(elapsed, 1)}

    def test_guard_deadline_clock_and_expiry(self):
        out = {}
        result, timeline, _ = self.run_schedule(["ok", "ok"], per_run=30, deadline=20.0)
        self.assertEqual((self.status(result), self.causes(result)),
                         ({"r0": "NOT_STARTED_DEADLINE", "r1": "NOT_STARTED_DEADLINE"},
                          {"r0": "DEADLINE", "r1": "DEADLINE"}))
        self.assertEqual((timeline, result["batch_status"], result["stop_sample"]["outcome"]),
                         ([], "ALL_RUNS_ENDED", "DEADLINE"))
        out["deadline"] = result["stop_sample"]["failed"]
        result, timeline, _ = self.run_schedule(["ok", "ok"], deadline=60.0, utc_skew=5.0)
        self.assertEqual((set(self.status(result).values()), set(self.causes(result).values())),
                         ({"NOT_STARTED_DEADLINE"}, {"CLOCK_INCONSISTENT"}))
        self.assertEqual((timeline, result["stop_sample"]["outcome"], result["stop_sample"]["failed"]),
                         ([], "CLOCK_STOP", ["clock"]))
        out["clock"] = result["stop_sample"]["failed"]
        result, timeline, _ = self.run_schedule(["ok"], deadline=60.0, expires_in=3.0)
        self.assertEqual((self.status(result), self.causes(result), result["stop_sample"]["failed"], timeline),
                         ({"r0": "NOT_STARTED_DEADLINE"}, {"r0": "DEADLINE"}, ["auth"], []))
        out["auth"] = result["stop_sample"]["failed"]
        # the guard stops admissions after the first run when the remaining time no longer covers T + margin
        result, timeline, _ = self.run_schedule(["ok", "ok"], parallel=1, per_run=5, deadline=7.5)
        self.assertEqual((self.status(result), self.causes(result)),
                         ({"r0": "CHILD_EXIT0", "r1": "NOT_STARTED_DEADLINE"}, {"r0": None, "r1": "DEADLINE"}))
        out["second_run_stopped"] = self.status(result)
        RESULTS["guard_deadline_clock_expiry"] = out

    def test_nothing_stays_pending_after_the_loop(self):
        def always_pass(stamp, d_mono, d_utc, expiry, seconds):
            return {"outcome": "PASS", "failed": []}
        result, timeline, _ = self.run_schedule(["ok", "ok"], deadline=3.0, decide=lambda running: "WAIT",
                                                guard=always_pass)
        self.assertEqual((self.status(result), self.causes(result), timeline),
                         ({"r0": "NOT_STARTED_DEADLINE", "r1": "NOT_STARTED_DEADLINE"},
                          {"r0": "DEADLINE", "r1": "DEADLINE"}, []))
        RESULTS["nothing_pending_after_loop"] = self.status(result)

    def test_batch_deadline(self):
        def decide(running):
            for child in running.values():
                child["deadline"] = float("inf")
            return "ADMIT"
        # three runs admitted at once (max_parallel 3 only exercises the loop; check_batch, which refuses it, is stubbed)
        result, timeline, elapsed = self.run_schedule(["hang", "hang", "ok"], parallel=3, per_run=5, deadline=12.0,
                                                      decide=decide)
        self.assertEqual(self.status(result), {"r0": "TERMINATED_AT_BATCH_DEADLINE", "r1": "TERMINATED_AT_BATCH_DEADLINE",
                                               "r2": "CHILD_EXIT0"})
        self.assertLess(elapsed, 12.0 + 8.0)
        time.sleep(1.0)
        self.assertEqual([e["pid"] for e in timeline if alive(e["pid"])], [])
        RESULTS["batch_deadline"] = self.status(result)

    def test_logs_bounded_and_batch_arguments_refused(self):
        keep = {}
        result, _, _ = self.run_schedule(["noisy"], per_run=30, keep=keep)
        self.assertEqual(self.status(result)["r0"], "CHILD_EXIT0")
        self.assertTrue(all(size <= (1 << 20) for size in keep["logs"].values()))
        self.assertIn(b"log truncated", keep["note"])
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        spec = {"per_task_user_execution_authorized": True, "batch_output_dir": str(root / "batch")}
        path = root / "spec.json"
        path.write_bytes(json.dumps(spec).encode())
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        codes = {}
        with patch.object(stage, "schedule", lambda *a: self.fail("scheduler must not start")):
            codes["no_utc_deadline"] = stage.main(["batch", "--spec", str(path), "--spec-sha256", sha,
                                                   "--supervised-deadline", "1e12"])
            codes["naive_utc_deadline"] = stage.main(["batch", "--spec", str(path), "--spec-sha256", sha,
                                                      "--supervised-deadline", "1e12",
                                                      "--supervised-deadline-utc", "2030-01-01T00:00:00"])
            (root / "batch").mkdir()
            codes["existing_directory"] = stage.main(["batch", "--spec", str(path), "--spec-sha256", sha,
                                                      "--supervised-deadline", "1e12",
                                                      "--supervised-deadline-utc", iso_in(3600)])
        self.assertEqual(codes, {"no_utc_deadline": 2, "naive_utc_deadline": 2, "existing_directory": 2})
        RESULTS["logs_bounded_and_batch_arguments_refused"] = {"logs": keep["logs"], "codes": codes}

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


class Terminal(unittest.TestCase):
    """Design 3(iv): check_terminal refuses every inconsistent end state; schedule then writes no result."""

    def state(self, root, statuses, pause=None):
        runs = [{"run_id": rid, "output_dir": str(root / rid / "training")} for rid in statuses]
        rows = {}
        for rid, status in statuses.items():
            never = status in stage.NEVER_STARTED
            rows[rid] = {"status": status, "not_started_cause": ("PAUSED" if status == "NOT_STARTED_PAUSED" else
                                                                 "GPU" if never else None),
                         "admissions": ([{"exit_code": 3}] if never else [{"exit_code": 0}])}
        return {"runs": rows, "pause": pause}, runs

    def test_refusals(self):
        out = {}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            state, runs = self.state(root, {"a": "CHILD_EXIT0", "b": "NOT_STARTED_GPU"})
            stage.check_terminal(state, runs)
            pause = {"run_id": "a", "status": "NUMERIC_FAILURE"}
            state, runs = self.state(root, {"a": "NUMERIC_FAILURE", "b": "NOT_STARTED_PAUSED"}, pause)
            stage.check_terminal(state, runs)
            cases = {}
            state, runs = self.state(root, {"a": "RUNNING"})
            cases["non_terminal"] = (state, runs)
            state, runs = self.state(root, {"a": "PENDING_READMISSION_SPAWN_LATE"})
            cases["pending_readmission"] = (state, runs)
            state, runs = self.state(root, {"a": "NOT_STARTED_PAUSED"})
            cases["paused_without_pause"] = (state, runs)
            state, runs = self.state(root, {"a": "CHILD_EXIT0"}, {"run_id": "a", "status": "CHILD_EXIT0"})
            cases["pause_names_success"] = (state, runs)
            state, runs = self.state(root, {"a": "OTHER_FAILURE"}, {"run_id": "a", "status": "NUMERIC_FAILURE"})
            cases["pause_status_differs"] = (state, runs)
            state, runs = self.state(root, {"a": "NOT_STARTED_GPU"})
            state["runs"]["a"]["admissions"] = [{"exit_code": 2}]
            cases["never_started_with_failure_exit"] = (state, runs)
            state, runs = self.state(root, {"a": "NOT_STARTED_GPU"})
            state["runs"]["a"]["not_started_cause"] = None
            cases["never_started_without_cause"] = (state, runs)
            state, runs = self.state(root, {"a": "CHILD_EXIT0"})
            state["runs"]["a"]["not_started_cause"] = "GPU"
            cases["started_with_cause"] = (state, runs)
            state, runs = self.state(root, {"a": "NOT_STARTED_DEADLINE"})
            (root / "a" / "training").mkdir(parents=True)
            cases["never_started_with_training_dir"] = (state, runs)
            for name, (state, runs) in cases.items():
                with self.assertRaises(ValueError, msg=name):
                    stage.check_terminal(state, runs)
                out[name] = "refused"
        RESULTS["terminal_refusals"] = out


class RunOneEntry(unittest.TestCase):
    """run-one is refused before any closure load: no state, another parent, a finished batch (exit 2); a late spawn
    exits 5 with its record."""

    def call(self, state, admitted_offset=0.0):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        batch = root / "batch"
        batch.mkdir()
        if state is not None:
            (batch / stage.STATE).write_text(json.dumps(state))
        spec = {"per_task_user_execution_authorized": True, "max_admissions": 2, "batch_output_dir": str(batch),
                "runs": []}
        path = root / "spec.json"
        path.write_bytes(json.dumps(spec).encode())
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        now = time.monotonic()
        argv = ["run-one", "--spec", str(path), "--spec-sha256", sha, "--index", "0", "--admission", "1",
                "--admitted-monotonic", repr(now + admitted_offset),
                "--supervised-deadline-monotonic", repr(now + 1e6), "--auth-deadline-monotonic", repr(now + 1e6),
                "--auth-expires-at", iso_in(1e6), "--run-seconds", "100"]
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(stage, "load_closure", lambda spec: self.fail("closure must not load")), \
                contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = stage.main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_entry_refusals(self):
        out = {}
        good = {"schema": stage.STATE_SCHEMA, "scheduler_pid": os.getppid(), "batch_status": "RUNNING"}
        code, _, err = self.call(None)
        out["no_state"] = (code, err.strip()[:60])
        self.assertEqual(code, 2)
        code, _, err = self.call(dict(good, scheduler_pid=os.getppid() + 1))
        out["other_parent"] = (code, err.strip()[:60])
        self.assertEqual(code, 2)
        code, _, err = self.call(dict(good, batch_status="ALL_RUNS_ENDED"))
        out["finished_batch"] = (code, err.strip()[:60])
        self.assertEqual(code, 2)
        code, _, _ = self.call(dict(good, schema="skillformer_a4_diag_batch_state_v1"))
        out["old_state_schema"] = code
        self.assertEqual(code, 2)
        code, text, _ = self.call(good, admitted_offset=-120.0)
        record = json.loads(text)
        self.assertEqual((code, record["status"], record["failed_checks"]), (5, stage.SPAWN_LATE, ["elapsed"]))
        out["late_spawn"] = record["failed_checks"]
        RESULTS["run_one_entry"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
