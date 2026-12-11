# -*- coding: utf-8 -*-
"""Remote v16 round 3: the readback retakes an uncertain marker census (server, POSIX; suite `rbcensus`).

A real stub task is launched with remote v16's real `launch` (the sup15 test (a) bundle and config builders, its own
a4_tdr* roots, removed after) and waited for until its watchdog proof exists and no process carries its marker. Then
the real `readback` is called on it with `proc.scan` wrapped:
- real: the unwrapped census -> COMPLETE;
- uncertain_then_clear: the first 3 censuses get one extra `unknown` -> COMPLETE after at least 4 censuses (real
  same-account noise on a shared host may add more);
- always_uncertain: every census gets one extra `unknown` -> UNRESOLVED after exactly CENSUS_ROUNDS censuses;
- live_marker: every census carries a fake live marker process -> UNRESOLVED (never COMPLETE), retaken only while
  uncertain (fewer than CENSUS_ROUNDS censuses);
- short_deadline: always uncertain with a 45 s readback deadline -> UNRESOLVED before CENSUS_ROUNDS, no
  TimeoutError (retries stop CENSUS_RESERVE_SECONDS before the deadline).
The test process reaps its own exited children (the watchdog it started) before the readbacks, as the SSH runner's
exit does in production. Nothing is signalled. usage: python -I -B test_readback_census_v1.py
"""
from __future__ import annotations

import json
import os
import sys
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_supervisor15_remote16_v1 as t  # noqa: E402  (bundle/config builders, WORK, remote)

remote = t.remote
RESULTS = {}


class Census(t.Dispatch):
    def finished_task(self):
        bundle = self.make_bundle("k")
        files = {p.name: t.digest(p.read_bytes()) for p in bundle.iterdir()}
        task = Path(t.WORK) / ("a4_tdrq_%s" % self.tag)  # bundle root is a4_tdrk_<tag>
        self.roots.append(task)
        config = self.config(bundle, task, files)
        origin = time.monotonic()
        ack = remote.launch(config, origin, origin + 300)
        self.assertIn(ack["outcome"], {"LAUNCHED", "LAUNCH_TERMINAL"})
        deadline = time.monotonic() + 330
        while time.monotonic() < deadline and (not (task / "watchdog.json").exists() or t.cmdlines(str(bundle))):
            time.sleep(0.5)
        self.assertTrue((task / "watchdog.json").exists())
        # This test process started the watchdog (remote.launch's Popen), so it is the watchdog's parent: reap it, as
        # the exiting SSH runner process does in production; an unreaped same-session zombie is (rightly) unknown.
        while True:
            try:
                if os.waitpid(-1, os.WNOHANG)[0] == 0:
                    break
            except ChildProcessError:
                break
        return {"target": config["target"], "files": config["files"], "task_limits": config["limits"],
                "bundle_files": config["bundle_files"], "gpu_memory_cap_mib": config["gpu_memory_cap_mib"],
                "launch_sha256": ack["launch_sha256"], "task_return_bytes": 1 << 20}

    def run_case(self, rb, mode, seconds=400):
        real = remote.proc.scan
        calls = []

        def wrapped(scope, deadline, **kwargs):
            census = real(scope, deadline, **kwargs)
            calls.append(1)
            n = len(calls)
            if mode in ("always_uncertain", "short_deadline") or (mode == "uncertain_then_clear" and n <= 3):
                census = dict(census, unknown=census["unknown"] + 1)
            elif mode == "live_marker":  # every census: a fake live marker process (state is terminal)
                census = dict(census, matches=[{"pid": 4194303, "ppid": 1, "session": 4194303, "starttime": 7,
                                                "state": "S", "comm": "python", "etime": 1.0,
                                                "started_at_epoch": time.time()}])
            return census
        with patch.object(remote.proc, "scan", wrapped):
            out = remote.readback(rb, time.monotonic() + seconds)
        return out["outcome"], len(calls)

    def test_readback_census_retry(self):
        rb = self.finished_task()
        found = {mode: self.run_case(rb, mode) for mode in ("real", "uncertain_then_clear", "always_uncertain",
                                                            "live_marker")}
        found["short_deadline"] = self.run_case(rb, "short_deadline", seconds=45)  # retries stop, no TimeoutError
        self.assertEqual(found["real"][0], "COMPLETE", found)
        self.assertEqual(found["short_deadline"][0], "UNRESOLVED", found)
        self.assertLess(found["short_deadline"][1], remote.CENSUS_ROUNDS, found)
        # the first 3 censuses are forced uncertain; real same-account noise on a shared host may add more
        self.assertEqual(found["uncertain_then_clear"][0], "COMPLETE", found)
        self.assertGreaterEqual(found["uncertain_then_clear"][1], 4, found)
        self.assertEqual(found["always_uncertain"], ("UNRESOLVED", remote.CENSUS_ROUNDS), found)
        self.assertEqual(found["live_marker"][0], "UNRESOLVED", found)  # terminal state, live marker: never COMPLETE
        self.assertLess(found["live_marker"][1], remote.CENSUS_ROUNDS, found)  # stops once certain
        RESULTS["cases"] = found


if __name__ == "__main__":
    suite = unittest.TestSuite([Census("test_readback_census_retry")])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"results": RESULTS, "failures": len(result.failures), "errors": len(result.errors),
                      "tests": result.testsRun}, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
