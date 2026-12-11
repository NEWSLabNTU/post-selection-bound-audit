# -*- coding: utf-8 -*-
"""Tests for stage v17r (server, POSIX: process groups, /proc). Suite `stage17r`.

As in the v17/v18 scheduler tests, the real `schedule` runs with stand-ins: `check_batch` returns the run facts,
`admission_check` is scripted, and `__file__` points at a fake child that acts out an exit code per admission.
`sample` is wrapped to inject clock steps. The real `run_one` entry check runs with `load_closure` stubbed (it
returns before any closure import when the check fails).
Covered (design v10.1 §2.1, §6 and self-check cases):
- `rerun_identity`: names, attempt ID ending in the run ID, refusal outside the 12 L/Q runs;
- `evaluate_guard`: PASS, DEADLINE, clock precedence (forward step: both `clock` and `supervised_utc` fail);
- admission rows carry the stamp, the guard and the monotonic end; per-admission overdue flag;
- readmission after exit 3 and exit 5; exhaustion: five exit 3 (NOT_STARTED_GPU), five exit 5
  (NOT_STARTED_SPAWN_LATE), mixed 3,5,3,5,3 (NOT_STARTED_GPU), 5,5 then a guard refusal (NOT_STARTED_DEADLINE);
- clock-evidence stop: a persistent backward step before admission 1 (no child spawned) and before admission 2;
- run-one entry check: a late child (elapsed), a wall-clock expiry inside T + 600 with monotonic values passing
  (auth_wall), and a passing check that proceeds to the closure path.
usage: python -I -B test_stage17r_v1.py
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools"),
                str(HERE.parents[1] / "POST_20261108_DIAG_BATCH_V1")]  # run v15 (GPU_MARGIN_MIB)
import a4_remote_stage_v17r as stage  # noqa: E402

RESULTS = {}
FAKE_CHILD = r'''
import json, os, sys, time
from pathlib import Path
args = sys.argv[1:]
admission = int(args[args.index("--admission") + 1])
spec = json.loads(Path(args[args.index("--spec") + 1]).read_text())
out = Path(spec["runs"][0]["output_dir"])
with open(Path(spec["batch_output_dir"]).parent / "timeline.jsonl", "a") as f:
    f.write(json.dumps({"admission": admission, "args": args, "pid": os.getpid(), "pgid": os.getpgid(0)}) + "\n")
seq = spec["seq"]
code = seq[min(admission - 1, len(seq) - 1)]
if code == "ok":
    out.mkdir(parents=True); sys.exit(0)
if code == "fail":
    out.mkdir(parents=True); sys.exit(2)
if code == "hang":
    out.mkdir(parents=True); time.sleep(300)
time.sleep(0.2); sys.exit(int(code))
'''
T = 3


class Base(unittest.TestCase):
    def run_schedule(self, seq, *, shift=None, decide=None, slack=300.0, expiry_days=1.0):  # the first closure import takes ~30 s on the server
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        child = root / "fake_child.py"
        child.write_text(FAKE_CHILD)
        task = root / "a4_dr_lraw1001"
        task.mkdir()
        spec = {"runs": [{"run_id": "lraw1001", "policy": {"path": "/x", "sha256": "0" * 64},
                          "request": {"path": "/y", "sha256": "0" * 64},
                          "output_dir": str(task / "runs/lraw1001/training")}],
                "max_parallel": 1, "poll_seconds": 60, "max_admissions": 5, "seq": seq,
                "batch_output_dir": str(task / "batch")}
        path = root / "spec.json"
        path.write_text(json.dumps(spec))
        expiry = datetime.now(timezone.utc) + timedelta(days=expiry_days)
        info = {"cap": 1000, "T": T, "expiry": expiry, "run_id": "lraw1001", "k": 1}
        samples = {"n": 0}
        real = stage.sample

        def fake_sample():
            samples["n"] += 1
            mono, utc = real()
            return (mono, utc + timedelta(seconds=shift(samples["n"]))) if shift else (mono, utc)

        def admission(cap, running, margin):
            return {"decision": decide() if decide else "ADMIT"}
        now_mono, now_utc = real()
        d_mono = now_mono + T + stage.GUARD_MARGIN + slack
        d_utc = now_utc + timedelta(seconds=T + stage.GUARD_MARGIN + slack)
        with patch.object(stage, "check_batch", lambda s: info), patch.object(stage, "admission_check", admission), \
                patch.object(stage, "sample", fake_sample), patch.object(stage, "CHILD_GRACE", 1.0), \
                patch.object(stage, "SPAWN_LIMIT", 1), patch.object(stage, "__file__", str(child)):
            result = stage.schedule(spec, path, "0" * 64, d_mono, d_utc, task / "batch")
        state = json.loads((task / "batch" / stage.STATE).read_text())
        self.assertEqual(state["runs"], result["runs"])
        timeline = [json.loads(x) for x in (task / "timeline.jsonl").read_text().splitlines()] \
            if (task / "timeline.jsonl").exists() else []
        return result, state, timeline, (d_mono, d_utc)


class Identity(unittest.TestCase):
    def test_rerun_identity(self):
        a = stage.rerun_identity("lraw1001", 1, "/w")
        b = stage.rerun_identity("lraw1001", 2, "/w")
        self.assertEqual((a["entry"], a["attempt_id"]), ("a4_dr_lraw1001", "a4_dr_k1_lraw1001"))
        self.assertEqual((b["entry"], b["attempt_id"]), ("a4_dr_lraw1001_k2", "a4_dr_k2_lraw1001"))
        self.assertTrue(b["attempt_id"].endswith("lraw1001"))  # v17 run_scope: attempt_id.endswith(run_id)
        self.assertEqual(b["output_dir"], "/w/a4_dr_lraw1001_k2/runs/lraw1001/training")
        self.assertEqual(b["readbacks"], ["a4_dr_lraw1001_k2_r1", "a4_dr_lraw1001_k2_r2", "a4_dr_lraw1001_k2_r3"])
        for bad in (("braw1001", 1), ("lraw1001", 4), ("lraw1004", 1)):
            with self.assertRaises(ValueError):
                stage.rerun_identity(bad[0], bad[1], "/w")
        self.assertEqual(len(stage.LQ_RUN_IDS), 12)
        RESULTS["identity"] = "ok"


class ScopeK(unittest.TestCase):
    """Code review round 1: `_k2`/`_k3` through the real `check_batch` identity and path check (the k-specific part);
    `run_scope` (k-agnostic control validation) and the closure load are stubbed here; the integrated server walk
    runs the real `run_scope` for `a4_dr_qout1003_k3`."""
    def check(self, run_id, k_attempt, k_paths):
        ident = stage.rerun_identity(run_id, k_paths, "/w")
        spec = {"runs": [{"run_id": run_id, "policy": {"path": ident["policy"], "sha256": "0" * 64},
                          "request": {"path": ident["request"], "sha256": "0" * 64}, "output_dir": ident["output_dir"]}],
                "max_parallel": 1, "poll_seconds": 60, "max_admissions": 5, "batch_output_dir": ident["task_root"] + "/batch"}
        head = stage.LQ_GRID[run_id]
        request = {"attempt_id": "a4_dr_k%d_%s" % (k_attempt, run_id), "output_dir": ident["output_dir"],
                   "training": {"diagnostic_variant": head[0], "head": head[1], "seed": head[2]},
                   "limits": {"seconds": stage.RERUN_SECONDS, "gpu_memory_cap_mib": 10240}}
        scope = {"request": request, "auth": {"limits": request["limits"], "expires_at": "2026-11-12T00:00:00+00:00"}}
        boundary = type(sys)("formal_training_boundary_v15")
        boundary.check_budget = lambda *a: None
        with patch.object(stage, "load_closure", lambda s: None), \
                patch.object(stage, "run_scope", lambda s, i: (scope, s["runs"][0])), \
                patch.dict(sys.modules, {"formal_training_boundary_v15": boundary}):
            return stage.check_batch(spec)

    def test_k_identities(self):
        for run_id, k in (("lraw1001", 1), ("qout1003", 2), ("qout1003", 3), ("lout1002", 3)):
            info = self.check(run_id, k, k)
            self.assertEqual((info["run_id"], info["k"], info["T"]), (run_id, k, stage.RERUN_SECONDS))
        for attempt, paths in ((2, 1), (1, 2), (3, 2)):
            with self.assertRaises(ValueError):
                self.check("qout1003", attempt, paths)
        RESULTS["scope_k"] = "k1/k2/k3 accepted; attempt/path k mismatches refused"


class Guard(unittest.TestCase):
    def test_guard_outcomes_and_precedence(self):
        mono, utc = time.monotonic(), datetime.now(timezone.utc)
        exp = utc + timedelta(days=1)
        ok = stage.evaluate_guard((mono, utc), mono + T + 700, utc + timedelta(seconds=T + 700), exp, T)
        self.assertEqual(ok["outcome"], "PASS")
        late = stage.evaluate_guard((mono, utc), mono + T + 500, utc + timedelta(seconds=T + 500), exp, T)
        self.assertEqual((late["outcome"], late["failed"]), ("DEADLINE", ["supervised_mono", "supervised_utc"]))
        # forward step of 120 s: T + 700 monotonic, T + 580 UTC -> clock stop, not NOT_STARTED_DEADLINE (case 149)
        step = stage.evaluate_guard((mono, utc + timedelta(seconds=120)), mono + T + 700,
                                    utc + timedelta(seconds=T + 700), exp, T)
        self.assertEqual(step["outcome"], "CLOCK_STOP")
        self.assertIn("supervised_utc", step["failed"])
        auth = stage.evaluate_guard((mono, utc), mono + T + 700, utc + timedelta(seconds=T + 700),
                                    utc + timedelta(seconds=T + 600), T)
        self.assertEqual((auth["outcome"], auth["failed"]), ("DEADLINE", ["auth"]))
        RESULTS["guard"] = "ok"


class Schedule(Base):
    def test_ok_run_records(self):
        result, state, timeline, (d_mono, d_utc) = self.run_schedule(["ok"])
        row = result["runs"]["lraw1001"]
        self.assertEqual(row["status"], "CHILD_EXIT0", json.dumps(state["stop_sample"]))
        a = row["admissions"][0]
        self.assertEqual(a["guard"]["outcome"], "PASS")
        self.assertEqual(a["guard"]["sampled_monotonic"], a["started_monotonic"])
        self.assertEqual(a["guard"]["sampled_at_utc"], a["started_at_utc"])
        self.assertEqual(a["guard"]["required_s"], T + 660)
        self.assertLessEqual(a["started_monotonic"], a["finished_monotonic"])
        self.assertIs(a["overdue_terminated"], False)
        self.assertEqual(state["supervised_deadline_monotonic"], d_mono)
        self.assertEqual(state["supervised_deadline_utc"], d_utc.isoformat())
        args = timeline[0]["args"]
        self.assertEqual(float(args[args.index("--admitted-monotonic") + 1]), a["started_monotonic"])
        self.assertEqual(float(args[args.index("--supervised-deadline-monotonic") + 1]), d_mono)
        self.assertEqual(timeline[0]["pgid"], timeline[0]["pid"])
        RESULTS["ok"] = row["status"]

    def test_exhaustion_paths(self):
        cases = {"gpu5": ([3, 3, 3, 3, 3], "NOT_STARTED_GPU"), "late5": ([5, 5, 5, 5, 5], "NOT_STARTED_SPAWN_LATE"),
                 "mixed": ([3, 5, 3, 5, 3], "NOT_STARTED_GPU"), "late_then_ok": ([5, "ok"], "CHILD_EXIT0"),
                 "fail": (["fail"], "CHILD_FAILED")}
        seen = {}
        for name, (seq, expected) in cases.items():
            result, _, timeline, _ = self.run_schedule(seq)
            row = result["runs"]["lraw1001"]
            self.assertEqual(row["status"], expected, name)
            seen[name] = (row["status"], len(row["admissions"]))
        self.assertEqual(seen["gpu5"][1], 5)
        self.assertEqual(seen["late5"][1], 5)
        self.assertEqual(seen["fail"][1], 1)  # started training: never run again
        RESULTS["exhaustion"] = seen

    def test_guard_refusal_after_two_late_spawns(self):
        # the clocks stay consistent, but after two admissions the deadline no longer leaves T + 660
        def decide():
            return "ADMIT"
        tmp_seq = [5, 5, "ok"]
        calls = {"n": 0}
        real_eval = stage.evaluate_guard

        def eval_after(stamp, d_mono, d_utc, expiry, seconds):
            calls["n"] += 1
            if calls["n"] > 4:  # each admission evaluates twice (pre-check, stamp); third admission refused
                return real_eval((stamp[0] + 400, stamp[1] + timedelta(seconds=400)), d_mono, d_utc, expiry, seconds)
            return real_eval(stamp, d_mono, d_utc, expiry, seconds)
        with patch.object(stage, "evaluate_guard", eval_after):
            result, state, _, _ = self.run_schedule(tmp_seq, decide=decide)
        row = result["runs"]["lraw1001"]
        self.assertEqual(row["status"], "NOT_STARTED_DEADLINE")
        self.assertEqual([a["exit_code"] for a in row["admissions"]], [5, 5])
        self.assertEqual(state["stop_sample"]["outcome"], "DEADLINE")
        RESULTS["late_late_deadline"] = row["status"]

    def test_clock_stop_before_first_admission(self):
        result, state, timeline, _ = self.run_schedule(["ok"], shift=lambda n: -120.0)
        row = result["runs"]["lraw1001"]
        self.assertEqual(row["status"], "CLOCK_INCONSISTENT_NOT_SPAWNED")
        self.assertEqual(row["admissions"], [])
        self.assertEqual(timeline, [])  # no child spawned
        self.assertEqual(state["stop_sample"]["outcome"], "CLOCK_STOP")
        RESULTS["clock_stop_first"] = row["status"]

    def test_clock_stop_before_second_admission(self):
        # admission 1 (samples 1-2) consistent; the step persists from sample 3 on (case 139)
        result, state, timeline, _ = self.run_schedule([3, "ok"], shift=lambda n: 0.0 if n <= 2 else -120.0)
        row = result["runs"]["lraw1001"]
        self.assertEqual(row["status"], "CLOCK_INCONSISTENT_NOT_SPAWNED")
        self.assertEqual([a["exit_code"] for a in row["admissions"]], [3])
        self.assertEqual(len(timeline), 1)
        RESULTS["clock_stop_second"] = row["status"]

    def test_overdue_flag_on_admission(self):
        result, _, _, _ = self.run_schedule(["hang"])
        row = result["runs"]["lraw1001"]
        self.assertEqual(row["status"], "CHILD_FAILED")
        self.assertIs(row["admissions"][0]["overdue_terminated"], True)
        RESULTS["overdue"] = "ok"

    def test_existing_batch_dir_refused(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = Path(tmp.name) / "batch"
        out.mkdir()
        info = {"cap": 1, "T": T, "expiry": datetime.now(timezone.utc) + timedelta(days=1), "run_id": "lraw1001",
                "k": 1}
        spec = {"runs": [{"output_dir": str(Path(tmp.name) / "o")}], "max_admissions": 5, "poll_seconds": 60}
        with patch.object(stage, "check_batch", lambda s: info), self.assertRaises(FileExistsError):
            stage.schedule(spec, Path(tmp.name) / "s", "0" * 64, time.monotonic() + 9999,
                           datetime.now(timezone.utc) + timedelta(seconds=9999), out)
        RESULTS["existing_dir"] = "refused"


class EntryCheck(unittest.TestCase):
    def call(self, admitted, d_mono, a_mono, expiry):
        with patch.object(stage, "load_closure", lambda spec: None), \
                patch.object(stage, "run_scope", side_effect=RuntimeError("closure path reached")):
            return stage.run_one({}, 0, 1, admitted, d_mono, a_mono, expiry.isoformat())

    def test_late_child_refused(self):
        now = time.monotonic()
        far = now + stage.RERUN_SECONDS + 5000
        with self.assertRaises(stage.SpawnLate) as ctx:
            self.call(now - 61, far, far, datetime.now(timezone.utc) + timedelta(days=1))
        record = ctx.exception.record
        self.assertEqual(record["failed_checks"], ["elapsed"])
        self.assertGreater(record["elapsed_s"], 60)
        RESULTS["entry_elapsed"] = record["failed_checks"]

    def test_wall_clock_expiry_refused_with_monotonic_passing(self):
        now = time.monotonic()
        far = now + stage.RERUN_SECONDS + 5000
        expiry = datetime.now(timezone.utc) + timedelta(seconds=stage.RERUN_SECONDS + 300)
        with self.assertRaises(stage.SpawnLate) as ctx:
            self.call(now, far, far, expiry)
        self.assertEqual(ctx.exception.record["failed_checks"], ["auth_wall"])
        for key in ("admitted_monotonic", "now_monotonic", "supervised_deadline_monotonic",
                    "auth_deadline_monotonic", "auth_expires_at", "now_utc", "remaining_auth_wall_s"):
            self.assertIn(key, ctx.exception.record)
        RESULTS["entry_auth_wall"] = ctx.exception.record["failed_checks"]

    def test_passing_check_reaches_closure_path(self):
        now = time.monotonic()
        far = now + stage.RERUN_SECONDS + 5000
        with self.assertRaises(RuntimeError) as ctx:
            self.call(now, far, far, datetime.now(timezone.utc) + timedelta(days=1))
        self.assertIn("closure path reached", str(ctx.exception))
        RESULTS["entry_pass"] = "ok"

    def test_main_prints_record_and_exits_5(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        spec_path = Path(tmp.name) / "spec.json"
        spec_path.write_bytes(b'{"per_task_user_execution_authorized": true}')
        import hashlib
        sha = hashlib.sha256(spec_path.read_bytes()).hexdigest()
        now = time.monotonic()
        far = now + stage.RERUN_SECONDS + 5000
        with patch.object(stage, "load_closure", lambda spec: None):
            code = stage.main(["run-one", "--spec", str(spec_path), "--spec-sha256", sha, "--index", "0",
                               "--admission", "1", "--admitted-monotonic", repr(now - 90),
                               "--supervised-deadline-monotonic", repr(far), "--auth-deadline-monotonic", repr(far),
                               "--auth-expires-at", (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()])
        self.assertEqual(code, 5)
        RESULTS["main_exit5"] = code


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
