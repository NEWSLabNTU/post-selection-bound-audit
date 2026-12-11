# -*- coding: utf-8 -*-
"""Supervisor v15 and remote v16 on the server (POSIX). Suite `sup15`.

Unit parts:
- `supervised_deadline_utc` uses the receipt's paired sample, and refuses a malformed pair;
- `classify_run` v15: never-admitted runs (no directory, zero admissions), the new not-started classes,
  `training_dir_present` and per-admission `gpu_checks_dir_present`.
Detached dispatch (design v10.1 §2.2 tests a-c), with test roots `a4_tdr*_<pid>` in the work root, removed after:
- (a) a test copy of the original bundle with supervisor v14 -> v15 and stage v17 -> a stub `a4_remote_stage_v17r.py`;
  remote v16's real `launch` writes launch.json (with `launch_clock_pair`) and starts the watchdog; the test reads
  /proc of the real watchdog, supervisor and stage processes; the terminal envelope carries the monotonic fields in
  order; the stage received `--supervised-deadline-utc` equal to the receipt formula;
- (b) the old bundle (supervisor v14, no v15/v17r) is refused before any task-root write or spawn;
- (c) one changed byte in a bundle file is refused the same way.
usage: python -I -B test_supervisor15_remote16_v1.py
"""
from __future__ import annotations

import base64
import gzip
import hashlib
import json
import os
import secrets
import shutil
import sys
import tempfile
import time
import unittest
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
for extra in (HERE, B3 / "POST_20261108_DIAG_BATCH_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              B3 / "POST_20261108_RAW_STAB_DIAG_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1",
              B3 / "POST_20261106_DETACHED_LAUNCH_V1", B3 / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import a4_detached_supervisor_v15 as sup  # noqa: E402
import a4_detached_remote_v16 as remote  # noqa: E402
from a4_action_wire_v3 import WORK, canonical, digest, instant, now, timeouts  # noqa: E402

RESULTS = {}
ORIGINAL_BUNDLE = Path(WORK) / "a4_diagb_bundle_1109"
ROLES = [WORK + "/a4_roles_d0_20261106_v1/D0", WORK + "/a4_roles_v0_20261106_v1/V0"]  # 241 site
STUB_STAGE = r'''
import json, sys, time
from pathlib import Path
args = sys.argv[1:]
spec = json.loads(Path(args[args.index("--spec") + 1]).read_text())
out = Path(spec["batch_output_dir"])
(out.parent / "stage_args.json").write_text(json.dumps(args))
out.mkdir()
run = spec["runs"][0]["run_id"]
state = {"runs": {run: {"status": "NOT_STARTED_DEADLINE", "admissions": [], "exit_code": None}}}
(out / "batch_state.json").write_text(json.dumps(state))
time.sleep(4)
(out / "batch_result.json").write_text(json.dumps(state))
print(json.dumps({"status": "BATCH_SCHEDULER_COMPLETE", "runs": {run: "NOT_STARTED_DEADLINE"}}))
'''


def cmdlines(fragment):
    found = []
    for name in os.listdir("/proc"):
        if name.isdigit():
            try:
                raw = Path("/proc/%s/cmdline" % name).read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            except OSError:
                continue
            if fragment in raw:
                found.append(raw)
    return found


class Units(unittest.TestCase):
    def test_deadline_utc_formula(self):
        launch = {"origin": 100.0, "launch_clock_pair": {"monotonic": 101.5, "utc": "2026-11-11T00:00:00+00:00"}}
        value = sup.supervised_deadline_utc(launch, 1101.5)
        self.assertEqual(value, instant("2026-11-11T00:00:00+00:00") + timedelta(seconds=1000))
        for bad in ({"monotonic": 99.0, "utc": "2026-11-11T00:00:00+00:00"}, {"monotonic": 101, "utc": "x"},
                    {"monotonic": 101.5}):
            with self.assertRaises((ValueError, KeyError, TypeError)):
                sup.supervised_deadline_utc(dict(launch, launch_clock_pair=bad), 1101.5)
        RESULTS["deadline_utc"] = "ok"

    def test_classify_v15(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp)
            row = sup.classify_run(runs / "lraw1001", "CLOCK_INCONSISTENT_NOT_SPAWNED", "raw_waypoint", 0)
            self.assertEqual(row["status"], "CLOCK_INCONSISTENT_NOT_SPAWNED")
            self.assertEqual((row["training_dir_present"], row["gpu_checks_dir_present"]), (False, {}))
            with self.assertRaises(ValueError):  # no directory but admissions recorded
                sup.classify_run(runs / "lraw1002", "NOT_STARTED_DEADLINE", "raw_waypoint", 1)
            r = runs / "lraw1003"
            r.mkdir()
            for m in (1, 2):
                (r / ("child_a%d_stdout.bin" % m)).write_bytes(b"{}")
                (r / ("child_a%d_stderr.bin" % m)).write_bytes(b"")
            (r / "gpu_checks_a1").mkdir()
            row = sup.classify_run(r, "NOT_STARTED_SPAWN_LATE", "raw_waypoint", 2)
            self.assertEqual(row["status"], "NOT_STARTED_SPAWN_LATE")
            self.assertEqual(row["gpu_checks_dir_present"], {"1": True, "2": False})
            self.assertIs(row["training_dir_present"], False)
            (r / "training").mkdir()
            row = sup.classify_run(r, "NOT_STARTED_SPAWN_LATE", "raw_waypoint", 2)
            self.assertEqual((row["status"], row["training_dir_present"]), ("UNKNOWN", True))
        RESULTS["classify"] = "ok"


class Dispatch(unittest.TestCase):
    def setUp(self):
        self.tag = "%d%s" % (os.getpid(), secrets.token_hex(2))
        self.roots = []

    def tearDown(self):
        for root in self.roots:
            shutil.rmtree(root, ignore_errors=True)

    def make_bundle(self, name, *, replace=True, flip=False):
        bundle = Path(WORK) / ("a4_tdr%s_%s" % (name, self.tag))
        self.roots.append(bundle)
        bundle.mkdir()
        for path in ORIGINAL_BUNDLE.iterdir():
            if replace and path.name in {"a4_detached_supervisor_v14.py", "a4_remote_stage_v17.py",
                                         "a4_action_wire_v3.py"}:
                continue
            shutil.copyfile(path, bundle / path.name)
        if replace:
            shutil.copyfile(HERE / "a4_detached_supervisor_v15.py", bundle / "a4_detached_supervisor_v15.py")
            shutil.copyfile(HERE / "a4_action_wire_v3.py", bundle / "a4_action_wire_v3.py")  # 241 site wire
            (bundle / "a4_remote_stage_v17r.py").write_text(STUB_STAGE)
        return bundle

    def config(self, bundle, task, bundle_files):
        run = "lraw1001"
        spec = {"runs": [{"run_id": run, "policy": {"path": str(task / ("policy_%s.json" % run)), "sha256": "0" * 64},
                          "request": {"path": str(task / ("request_%s.json" % run)), "sha256": "0" * 64},
                          "output_dir": str(task / "runs" / run / "training")}],
                "run_heads": {run: "raw_waypoint"}, "batch_output_dir": str(task / "batch")}
        controls = {"task_spec.json": canonical(spec), "policy_%s.json" % run: b'{"p": 1}',
                    "request_%s.json" % run: b'{"r": 1}'}
        package = gzip.compress(canonical({k: base64.b64encode(v).decode("ascii") for k, v in controls.items()}))
        marker = task.name + ":1:" + secrets.token_hex(16)
        limits = {"action_seconds": 120, "gate_overhead_seconds": 60, "return_bytes": 1 << 20, "output_bytes": 1 << 20}
        return {"action": "task-launch", "entry": task.name, "plan_sha256": "0" * 64,
                "target": {"entry": task.name, "plan_sha256": "0" * 64, "remote_root": str(task), "marker": marker},
                "transport_seconds": 300, "return_bytes": 1 << 20,
                "cutoff": (now() + timedelta(days=1)).isoformat(), "files": {k: digest(v) for k, v in controls.items()},
                "gpu_memory_cap_mib": 8192, "limits": limits, "stage": "diag_rerun", "bundle_root": str(bundle),
                "bundle_files": bundle_files, "package_b64": base64.b64encode(package).decode("ascii"),
                "role_roots": ROLES, "codec_roots": []}

    def test_a_real_watchdog_supervisor_stage(self):
        bundle = self.make_bundle("b")
        files = {p.name: digest(p.read_bytes()) for p in bundle.iterdir()}
        self.assertEqual(len(files), 43)
        task = Path(WORK) / ("a4_tdrt_%s" % self.tag)
        self.roots.append(task)
        config = self.config(bundle, task, files)
        origin = time.monotonic()
        ack = remote.launch(config, origin, origin + 300)
        self.assertIn(ack["outcome"], {"LAUNCHED", "LAUNCH_TERMINAL"})
        launch = json.loads((task / "launch.json").read_bytes())
        self.assertEqual(digest((task / "launch.json").read_bytes()), ack["launch_sha256"])
        pair = launch["launch_clock_pair"]
        self.assertEqual(set(pair), {"monotonic", "utc"})
        self.assertLessEqual(origin, pair["monotonic"])
        seen = cmdlines(str(bundle))
        watch = [c for c in seen if "a4_detached_supervisor_v15.py watchdog" in c]
        superv = [c for c in seen if "a4_detached_supervisor_v15.py supervise" in c]
        stage = [c for c in seen if str(bundle / "a4_remote_stage_v17r.py") in c]
        self.assertEqual((len(watch), len(superv), len(stage)), (1, 1, 1), seen)
        deadline = time.monotonic() + 330  # the watchdog ends by its own hard deadline (origin + remote_hard) at latest
        while time.monotonic() < deadline and (not (task / "watchdog.json").exists() or cmdlines(str(bundle))):
            time.sleep(0.5)
        proof = json.loads((task / "watchdog.json").read_bytes())
        self.assertIn(proof["status"], {"NOT_NEEDED", "CLEARED"})
        first = proof["scans"][0]["census"] if proof["scans"] else {}
        RESULTS["watchdog"] = {"status": proof["status"], "signals": len(proof["signals"]),
                               "first_scan": {k: (len(v) if isinstance(v, list) else v) for k, v in first.items()}}
        state = json.loads((task / "state.json").read_bytes())
        self.assertEqual(state["status"], "COMPLETE", state)
        body = json.loads((task / "result.json").read_bytes())
        t = body["task"]
        self.assertEqual(t["status"], "BATCH_TERMINAL")
        self.assertTrue(launch["origin"] <= t["server_started_monotonic"] <= t["child_started_monotonic"]
                        <= t["child_finished_monotonic"] <= t["terminal_finished_monotonic"]
                        <= launch["origin"] + timeouts(launch["limits"])["remote_hard"], t)
        args = json.loads((task / "stage_args.json").read_text())
        d_mono = float(args[args.index("--supervised-deadline") + 1])
        d_utc = args[args.index("--supervised-deadline-utc") + 1]
        self.assertEqual(d_mono, launch["origin"] + launch["timeouts"]["inner"])
        self.assertEqual(d_utc, sup.supervised_deadline_utc(launch, d_mono).isoformat())
        run = t["details"]["runs"]["lraw1001"]
        self.assertEqual((run["status"], run["training_dir_present"], run["gpu_checks_dir_present"]),
                         ("NOT_STARTED_DEADLINE", False, {}))
        time.sleep(1.0)
        self.assertEqual(cmdlines(str(bundle)), [])
        RESULTS["dispatch_a"] = {"ack": ack["outcome"], "stage_args_ok": True}

    def refused(self, bundle, files, label):
        task = Path(WORK) / ("a4_tdr%s_%s" % (label, self.tag))
        self.roots.append(task)
        config = self.config(bundle, task, files)
        origin = time.monotonic()
        with self.assertRaises((ValueError, OSError)):
            remote.launch(config, origin, origin + 300)
        self.assertFalse(os.path.lexists(task))  # no task-root write
        self.assertEqual(cmdlines(config["target"]["marker"]), [])
        self.assertEqual(cmdlines(str(bundle)), [])  # no spawn

    def test_b_old_bundle_refused(self):
        good = self.make_bundle("g")
        files = {p.name: digest(p.read_bytes()) for p in good.iterdir()}
        old = self.make_bundle("o", replace=False)  # supervisor v14 and stage v17, no v15/v17r
        self.refused(old, files, "x")
        RESULTS["dispatch_b"] = "refused"

    def test_c_changed_byte_refused(self):
        good = self.make_bundle("h")
        files = {p.name: digest(p.read_bytes()) for p in good.iterdir()}
        target = good / "a4_detached_supervisor_v15.py"
        target.write_bytes(target.read_bytes() + b"\n")
        self.refused(good, files, "y")
        RESULTS["dispatch_c"] = "refused"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
