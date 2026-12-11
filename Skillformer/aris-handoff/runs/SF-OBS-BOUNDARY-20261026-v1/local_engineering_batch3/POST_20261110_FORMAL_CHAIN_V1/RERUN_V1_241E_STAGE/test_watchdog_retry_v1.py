# -*- coding: utf-8 -*-
"""Supervisor v15 watchdog cancel retry (round 3; runs on the server, POSIX). Suite `wdretry`.

The real `watchdog()` runs in its own session (as remote v16 starts it) with a trivial supervisor child that writes
the note "1" and exits. Only `proc.scan` is replaced, by a scripted census sequence, and `proc.send` by a recorder
that never signals. Cases:
- (a) 3 uncertain censuses (unknown/unreadable, no active process), then a clear one -> NOT_NEEDED long before the
  term deadline; 4 cancel scans kept, the last one clear (the acceptor's proof);
- (b) 10 uncertain censuses, then clear -> NOT_NEEDED; only 4 cancel scans kept: the first and the last three;
- (c) a census with a live marker-carrying process (not the watchdog) -> exactly one cancel scan, then the unchanged
  term phase at the term deadline (status CLEARED from the scripted clear term/sweep censuses; nothing signalled).
usage: python -I -B test_watchdog_retry_v1.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
EXTRA = [str(HERE), str(B3 / "POST_20261108_DIAG_BATCH_V1"), str(B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle"),
         str(B3 / "POST_20261108_RAW_STAB_DIAG_V1"), str(B3 / "POST_20261108_STABILIZED_DEPLOY_V1"),
         str(B3 / "POST_20261106_DETACHED_LAUNCH_V1"), str(B3 / "POST_20261106_SHARED_GPU_V1")]
RESULTS = {}

HELPER = r'''
import json, os, sys, time
sys.path[:0] = json.loads(sys.argv[1])
import a4_detached_supervisor_v15 as sup
from a4_action_wire_v3 import timeouts
root, plan = sys.argv[2], json.loads(sys.argv[3])
marker = "a4_twdretry:1:" + "ab" * 16
os.environ[sup.proc.MARKER] = marker
calls, sends = [], []
def fake_scan(scope, deadline, *, proc=None, uid=None, session=None, task_session=None):
    i = len(calls)
    calls.append(round(time.monotonic() - origin, 2))
    kind = plan[i] if i < len(plan) else "clear"
    census = {"matches": [], "unreadable": 0, "unknown": 0, "excluded": []}
    if kind == "unknown":
        census["unknown"] = 1
    elif kind == "unreadable":
        census["unreadable"] = 1
    elif kind == "active":
        census["matches"] = [{"pid": 4194303, "ppid": 1, "session": 4194303, "starttime": 7, "state": "S", "comm": "python"}]
    return census
def fake_send(row, scope, sig, deadline):
    sends.append(row["pid"])
    return "UNVERIFIED"
sup.proc.scan = fake_scan
sup.proc.send = fake_send
origin = time.monotonic()
limits = {"action_seconds": 20, "gate_overhead_seconds": 30, "return_bytes": 1 << 16, "output_bytes": 1 << 16}
launch = {"origin": origin, "timeouts": timeouts(limits), "marker": marker, "entry": "a4_twdretry", "plan_sha256": "0" * 64}
child = [sys.executable, "-I", "-c", "import os, sys; os.write(int(sys.argv[1]), b'1')"]
sup.watchdog(__import__("pathlib").Path(root), launch, child)
proof = json.loads(open(os.path.join(root, "watchdog.json"), "rb").read())
term = sup.proc.times(origin, launch["timeouts"])["term"] - origin
print(json.dumps({"status": proof["status"], "elapsed": round(time.monotonic() - origin, 2), "term_at": round(term, 2),
                  "calls": calls, "sends": sends, "signals": proof["signals"],
                  "scans": [[s.get("phase", "sweep"), s["census"]["unknown"], s["census"]["unreadable"], len(s["census"]["matches"])]
                            for s in proof["scans"]]}))
'''


def run(plan):
    with tempfile.TemporaryDirectory() as tmp:
        done = subprocess.run([sys.executable, "-I", "-B", "-c", HELPER, json.dumps(EXTRA), tmp, json.dumps(plan)],
                              capture_output=True, text=True, timeout=180, start_new_session=True)
        if done.returncode != 0:
            raise AssertionError(done.stderr[-3000:])
        return json.loads(done.stdout.strip().splitlines()[-1])


class Retry(unittest.TestCase):
    def test_a_uncertain_then_clear(self):
        out = run(["unknown", "unreadable", "unknown"])
        self.assertEqual(out["status"], "NOT_NEEDED")
        self.assertLess(out["elapsed"], 15)
        self.assertLess(out["elapsed"], out["term_at"] - 10)
        self.assertEqual(len(out["calls"]), 4)
        self.assertEqual([s[0] for s in out["scans"]], ["cancel"] * 4)
        self.assertEqual(out["scans"][-1][1:], [0, 0, 0])
        self.assertEqual((out["sends"], out["signals"]), ([], []))
        gaps = [b - a for a, b in zip(out["calls"], out["calls"][1:])]
        self.assertTrue(all(g >= 0.9 for g in gaps), gaps)  # retried at CANCEL_RETRY_SECONDS, not in a busy loop
        RESULTS["a"] = {"elapsed": out["elapsed"], "term_at": out["term_at"], "scans": out["scans"]}

    def test_b_many_uncertain_kept_bounded(self):
        out = run(["unknown"] * 10)
        self.assertEqual(out["status"], "NOT_NEEDED")
        self.assertEqual(len(out["calls"]), 11)
        self.assertEqual(len(out["scans"]), 4)
        self.assertEqual(out["scans"][0][1], 1)  # the first (uncertain) census is kept
        self.assertEqual(out["scans"][-1][1:], [0, 0, 0])
        RESULTS["b"] = {"calls": len(out["calls"]), "kept": out["scans"]}

    def test_c_active_goes_to_term(self):
        out = run(["active"])
        self.assertEqual(out["status"], "CLEARED")
        phases = [s[0] for s in out["scans"]]
        self.assertEqual(phases.count("cancel"), 1)
        self.assertEqual(out["scans"][0][3], 1)
        self.assertIn("term", phases)
        self.assertGreaterEqual(out["elapsed"], out["term_at"])
        self.assertEqual((out["sends"], out["signals"]), ([], []))
        RESULTS["c"] = {"elapsed": out["elapsed"], "term_at": out["term_at"], "phases": phases}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
