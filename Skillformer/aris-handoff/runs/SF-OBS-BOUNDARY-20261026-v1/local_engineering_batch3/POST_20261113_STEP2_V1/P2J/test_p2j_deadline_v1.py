# -*- coding: utf-8 -*-
"""Package 2j deadline path with a fixed clock (server, CPU). Suite `p2jdeadline`. PACKAGE2J_V64_CAP_DESIGN_V3.md
section 4 item 2 (design V2 B1, V3 B1 and NB1).

The frozen stage v20 run_one (P2B/a4_remote_stage_v20.py) is driven with a fixed monotonic and UTC sample. Genuine:
run_one itself (entry checks, the run-seconds cross-check, the hard deadline, check_budget), bind_scheduler (a batch
state naming this process's parent as the running scheduler), formal_training_run_v17.soft_limits and the scheduler
guard evaluate_guard. Disclosed substitutions:
- the stage module's clock: `time.monotonic` returns M0 and `datetime.now` returns U0 (one fixed sample taken from the
  real clocks at setUp, so boundary v17's check_budget, which reads the real clocks, sees consistent values);
- load_closure is neutral and run_scope returns a minimal scope (the request's limits and the authorization expiry
  that run_one cross-checks) and run entry (output_dir in a temporary folder); the module SHAs of the imported
  formal_training_run_v17 and formal_training_boundary_v17 are asserted equal to stage v20's REVIEWED pins;
- observe_gpu returns a fixed startup observation (no GPU query; V3 NB1);
- a recorder replaces supervise_and_accept at its handoff: it captures the deadline and scope, calls the real
  soft_limits on them and stops the test with Handoff (V3 NB1).
Cases (run_seconds 64,800 unless stated; "ample" = 200,000 s):
1  ample time: handoff; hard deadline M0 + 64,800; soft monotonic M0 + 64,200; soft expiry = authorization expiry
   - 600 s;
2  per clock (supervised, auth_monotonic, auth_wall), the other two ample: exactly 65,400 s remaining hands off with
   the same deadline and soft limits; 65,399 s raises SpawnLate whose failed_checks names exactly that clock, and the
   recorder is never reached;
3  an admitted run's hard deadline is always M0 + 64,800 (all handoffs of cases 1-2);
4  scheduler admission (evaluate_guard, consistent clocks): remaining 65,460 s on every clock -> PASS; 65,459 s on
   supervised (monotonic and UTC together) or on the authorization -> DEADLINE naming those checks;
5  old cap: run_seconds 36,000, ample time: hard deadline M0 + 36,000, soft M0 + 35,400 (the b3 cutoff: the worker
   stopped by its own soft budget 600 s before the hard 36,000 s);
6  the request's limits.seconds must equal run_seconds (64,800 request with run_seconds 64,799 -> refused before
   handoff).
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import time
import types
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2EJ"), str(HERE), str(STEP2 / "P2B"), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v26j as c  # noqa: E402,F401  (first: the 241 wire wins)
import a4_remote_stage_v20 as stage  # noqa: E402
import formal_training_boundary_v17 as boundary  # noqa: E402
import formal_training_run_v17 as worker  # noqa: E402

RESULTS = {}
AMPLE = 200000


class Handoff(Exception):
    """The recorder reached supervise_and_accept: the test stops here (not a ValueError/RuntimeError, so run_one's
    post-load handler does not see it)."""


def file_sha(module):
    return hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()


class Deadline(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.m0 = float(int(time.monotonic()))  # an integer value: m0 + n and (m0 + n) - m0 are exact
        self.u0 = datetime.now(timezone.utc).replace(microsecond=0)
        self.calls = []
        u0 = self.u0

        class FixedDateTime(datetime):
            @classmethod
            def now(cls, tz=None):
                return u0 if tz is not None else u0.replace(tzinfo=None)

        self.n = 0
        self.scope_seconds = None
        recorder = self.recorder
        for patcher in (patch.object(stage, "time", types.SimpleNamespace(monotonic=lambda: self.m0)),
                        patch.object(stage, "datetime", FixedDateTime),
                        patch.object(stage, "load_closure", lambda spec: None),
                        patch.object(stage, "run_scope", self.run_scope),
                        patch.object(worker, "observe_gpu", lambda cap, phase, evidence_dir: {
                            "phase": phase, "decision": "SUFFICIENT", "cap_mib": cap, "test_fixed": True}),
                        patch.object(worker, "supervise_and_accept", recorder)):
            patcher.start()
            self.addCleanup(patcher.stop)
        batch = self.tmp / "batch"
        batch.mkdir()
        (batch / stage.STATE).write_bytes(json.dumps({
            "schema": stage.STATE_SCHEMA, "scheduler_pid": os.getppid(), "batch_status": "RUNNING"}).encode())
        self.spec = {"batch_output_dir": str(batch)}

    # -- substitutions ---------------------------------------------------------------------------------------
    def run_scope(self, spec, index):
        self.n += 1
        run_dir = self.tmp / ("run%d" % self.n)
        run_dir.mkdir()
        entry = {"run_id": "t%d" % self.n, "output_dir": str(run_dir / "training")}
        scope = {"request": {"limits": {"seconds": self.scope_seconds, "gpu_memory_cap_mib": 8192}},
                 "auth": {"expires_at": self.expires_at}}
        return scope, entry

    def recorder(self, scope, deadline):
        soft = worker.soft_limits(deadline, scope["auth"]["expires_at"])
        self.calls.append({"deadline": deadline, "soft": soft, "expires_at": scope["auth"]["expires_at"],
                           "startup": scope["gpu_startup_observation"]})
        raise Handoff()

    # -- driver ----------------------------------------------------------------------------------------------
    def drive(self, run_seconds, *, supervised=AMPLE, auth_mono=AMPLE, auth_wall=AMPLE, request_seconds=None):
        """run_one with the given remaining seconds on each clock; ('HANDOFF', call) or ('SPAWN_LATE', record)."""
        self.scope_seconds = run_seconds if request_seconds is None else request_seconds
        self.expires_at = (self.u0 + timedelta(seconds=auth_wall)).isoformat()
        before = len(self.calls)
        try:
            stage.run_one(self.spec, 0, 1, self.m0 - 1.0, self.m0 + supervised, self.m0 + auth_mono, self.expires_at,
                          run_seconds)
        except Handoff:
            self.assertEqual(len(self.calls), before + 1)
            return "HANDOFF", self.calls[-1]
        except stage.SpawnLate as exc:
            self.assertEqual(len(self.calls), before, "the recorder ran after SpawnLate")
            return "SPAWN_LATE", exc.record
        self.fail("run_one returned without the handoff")

    def assert_limits(self, call, run_seconds):
        expiry = datetime.fromisoformat(call["expires_at"])
        self.assertEqual(call["deadline"], self.m0 + run_seconds)
        self.assertEqual(call["soft"][0], self.m0 + run_seconds - 600)
        self.assertEqual(datetime.fromisoformat(call["soft"][1]), expiry - timedelta(seconds=600))
        self.assertTrue(call["startup"]["test_fixed"])

    # -- tests -----------------------------------------------------------------------------------------------
    def test_0_genuine_modules(self):
        self.assertEqual(file_sha(worker), stage.REVIEWED["formal_training_run_v17.py"])
        self.assertEqual(file_sha(boundary), stage.REVIEWED["formal_training_boundary_v17.py"])
        self.assertEqual((stage.ENTRY_MARGIN, stage.GUARD_MARGIN, stage.SPAWN_LIMIT, worker.WORKER_RESERVE_SECONDS),
                         (600, 660, 60, 600))
        RESULTS["0_modules"] = {"formal_training_run_v17": file_sha(worker)[:12],
                                "formal_training_boundary_v17": file_sha(boundary)[:12],
                                "stage_v20": file_sha(stage)[:12], "margins": "entry 600, guard 660, spawn 60, reserve 600"}

    def test_1_ample(self):
        kind, call = self.drive(64800)
        self.assertEqual(kind, "HANDOFF")
        self.assert_limits(call, 64800)
        RESULTS["1_ample_64800"] = {"hard": "M0 + %d" % (call["deadline"] - self.m0),
                                    "soft": "M0 + %d" % (call["soft"][0] - self.m0),
                                    "soft_expiry": "auth expiry - %d s" % (
                                        datetime.fromisoformat(call["expires_at"])
                                        - datetime.fromisoformat(call["soft"][1])).total_seconds()}

    def test_2_entry_boundaries(self):
        out = {}
        for clock, key in (("supervised", "supervised"), ("auth_monotonic", "auth_mono"), ("auth_wall", "auth_wall")):
            kind, call = self.drive(64800, **{key: 65400})
            self.assertEqual(kind, "HANDOFF", clock)
            self.assert_limits(call, 64800)
            kind2, record = self.drive(64800, **{key: 65399})
            self.assertEqual(kind2, "SPAWN_LATE", clock)
            self.assertEqual(record["failed_checks"], [clock])
            self.assertEqual(record["status"], stage.SPAWN_LATE)
            out[clock] = {"65400": "handoff, hard M0 + 64800, soft M0 + 64200",
                          "65399": "SpawnLate failed_checks %s, recorder not reached" % record["failed_checks"]}
        RESULTS["2_entry_per_clock"] = out
        RESULTS["3_admitted_hard_deadline"] = "always M0 + 64,800 in every handoff (cases 1-2)"

    def test_4_admission_guard(self):
        out = {}
        stamp = (self.m0, self.u0)

        def guard(sup, auth):
            return stage.evaluate_guard(stamp, self.m0 + sup, self.u0 + timedelta(seconds=sup),
                                        self.u0 + timedelta(seconds=auth), 64800)
        ok = guard(65460, 65460)
        self.assertEqual((ok["outcome"], ok["required_s"]), ("PASS", 65460))
        out["65460_all"] = ok["outcome"]
        low_sup = guard(65459, 65460)
        self.assertEqual((low_sup["outcome"], low_sup["failed"]), ("DEADLINE", ["supervised_mono", "supervised_utc"]))
        out["65459_supervised"] = "%s %s" % (low_sup["outcome"], low_sup["failed"])
        low_auth = guard(65460, 65459)
        self.assertEqual((low_auth["outcome"], low_auth["failed"]), ("DEADLINE", ["auth"]))
        out["65459_auth"] = "%s %s" % (low_auth["outcome"], low_auth["failed"])
        RESULTS["4_admission_guard"] = out

    def test_5_old_cap(self):
        kind, call = self.drive(36000)
        self.assertEqual(kind, "HANDOFF")
        self.assert_limits(call, 36000)
        RESULTS["5_old_cap_36000"] = {"hard": "M0 + %d" % (call["deadline"] - self.m0),
                                      "soft": "M0 + %d" % (call["soft"][0] - self.m0)}

    def test_6_request_seconds_differ(self):
        with self.assertRaises(ValueError) as caught:
            self.drive(64799, request_seconds=64800)
        self.assertNotIsInstance(caught.exception, stage.SpawnLate)
        self.assertEqual(self.calls, [])
        RESULTS["6_request_seconds_differ"] = str(caught.exception)[:100]


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
