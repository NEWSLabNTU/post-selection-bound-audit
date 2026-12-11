# -*- coding: utf-8 -*-
"""test_p2j_receipt_v1 (package 2j test, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 4 item 3). Derived from the frozen test_p2i_receipt_v1 (438eede2...) by P2J_BUILD_PARTS/derive_tests_p2j.py: chain s2ej names in the code body; the v17i under test is CHAIN_S2EJ's byte copy (the v17 comparison stays the s2ef file).
Predecessor text follows.

Package 2i receipt budget (server 241, CPU, POSIX). Suite `p2ireceipt`. PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3
item 1 (design PASS CODEX_REVIEW_ATTEMPT57).

Each case runs in a helper process started with the task marker in its environment (so the forked receipt writer
carries it in /proc/<pid>/environ and the REAL signal path of a4_detached_process_v3 applies). The helper loads the
frozen supervisor v17 (CHAIN_S2EF) or the derived v17i (CHAIN_S2EI) and calls its real write_watchdog, which uses the
real bounded_receipt (fork, pidfd, poll, signal_bound SIGKILL, waitpid). Declared test substitutions in the helper:
- proc.atomic_file is replaced, in the forked writer, by the same steps with a sleep injected AFTER the pending bytes
  are written, flushed and fsynced and BEFORE os.replace (b2's visible state); the writer records its pid, ppid and
  starttime first;
- proc.signal_bound is wrapped to record its return status (the real function runs).
Cases: (a) delay 2 s, hard far: v17 False with a complete .pending, v17i True with watchdog.json; (b) early-cleared
post-kill timing (hard = now + 5): v17 False, v17i True within about 4.5 s; (c) very near hard (hard = now + 1.5):
v17i False (deadline hard - 0.5); (d) a stall beyond the budget (RECEIPT_SECONDS patched to 3, delay 10 s): v17i False.
Every False case asserts the writer's identity (ppid = the helper), the signal status SENT, that the writer exited and
was reaped, no watchdog.json and a complete canonical .pending. Limitation (stated): a sleeping writer does not prove
immediate termination of a process blocked in uninterruptible I/O.
"""
from __future__ import annotations

import json
import os
import secrets
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
FRONT = [str(STEP2 / "CHAIN_S2EJ"), str(HERE), str(STEP2 / "P2B"), str(STEP2), str(P1)]
EXTRA = [str(B3 / "POST_20261106_SHARED_GPU_V1"), str(B3 / "POST_20261106_DETACHED_LAUNCH_V1"),
         str(B3 / "POST_20261108_STABILIZED_DEPLOY_V1")]
SUPERVISORS = {"v17": (STEP2 / "CHAIN_S2EF" / "a4_detached_supervisor_v17.py",
                       "9246cd36ef08db501fa67869c94882bc5f9ec11d32d2a7d4b77d163af4cc3b9c"),
               "v17i": (STEP2 / "CHAIN_S2EJ" / "a4_detached_supervisor_v17i.py", None)}
MARKER_NAME = "SF_A4_TASK_MARKER"
RESULTS = {}

HELPER = r'''
import hashlib, importlib.util, json, os, sys, time
from pathlib import Path
args = json.loads(sys.argv[1])
sys.path[:0] = args["front"]
import s2_paths_v1
sys.path.extend(args["extra"])
import a4_action_common_v26j  # the import path as the chain sets it
raw = Path(args["supervisor"]).read_bytes()
assert args["sha"] is None or hashlib.sha256(raw).hexdigest() == args["sha"]
spec = importlib.util.spec_from_file_location(args["modname"], args["supervisor"])
sup = importlib.util.module_from_spec(spec)
sys.modules[args["modname"]] = sup
spec.loader.exec_module(sup)
proc = sup.proc
if args["budget"] is not None:
    sup.RECEIPT_SECONDS = args["budget"]
out = {"signals": []}
real_signal_bound = proc.signal_bound

def recording(fd, row, scope, sig, deadline, **kw):
    status = real_signal_bound(fd, row, scope, sig, deadline, **kw)
    out["signals"].append({"pid": row["pid"], "starttime": row["starttime"], "sig": int(sig), "status": status})
    return status

def delayed(path, raw, deadline):  # TEST: atomic_file with a sleep after fsync, before os.replace
    proc.before(deadline)
    pending = path.with_name(path.name + ".pending")
    with pending.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    me = proc.proc_stat(Path("/proc") / str(os.getpid()), deadline)
    Path(args["info"]).write_text(json.dumps({"pid": os.getpid(), "ppid": os.getppid(), "starttime": me["starttime"]}))
    time.sleep(args["delay"])
    proc.before(deadline)
    os.replace(pending, path)
    proc.before(deadline)

proc.signal_bound = recording
proc.atomic_file = delayed
root = Path(args["root"])
launch = {"entry": args["entry"], "plan_sha256": "0" * 64, "marker": os.environ["SF_A4_TASK_MARKER"]}
identity = proc.proc_stat(Path("/proc") / str(os.getpid()), time.monotonic() + 5)
t0 = time.monotonic()
hard = t0 + args["hard_in"]
returned = sup.write_watchdog(root, launch, identity, "NOT_NEEDED", [], [], hard)
out.update(returned=returned, seconds=round(time.monotonic() - t0, 3), helper_pid=os.getpid())
info = json.loads(Path(args["info"]).read_text()) if Path(args["info"]).is_file() else None
out["writer"] = info
if info is not None:
    try:
        waited = os.waitpid(info["pid"], os.WNOHANG)
        out["reaped"] = "late" if waited[0] == info["pid"] else "not_yet"
        if waited[0] != info["pid"]:
            end = time.monotonic() + 5
            while time.monotonic() < end:
                waited = os.waitpid(info["pid"], os.WNOHANG)
                if waited[0] == info["pid"]:
                    out["reaped"] = "late"
                    break
                time.sleep(0.1)
    except ChildProcessError:
        out["reaped"] = "by_bounded_receipt"
    stat = Path("/proc") / str(info["pid"]) / "stat"
    alive = False
    if stat.exists():
        try:
            alive = int(stat.read_bytes().rsplit(b")", 1)[1].split()[19]) == info["starttime"]
        except (OSError, ValueError, IndexError):
            alive = False
    out["writer_alive_after"] = alive
final, pending = root / "watchdog.json", root / "watchdog.json.pending"
out["final"] = final.read_text() if final.exists() else None
out["pending"] = pending.read_text() if pending.exists() else None
print(json.dumps(out))
'''


def run_case(version, delay, hard_in, budget=None):
    supervisor, sha = SUPERVISORS[version]
    tmp = Path(tempfile.mkdtemp(prefix="p2i_receipt_"))
    root = tmp / "root"
    root.mkdir()
    entry = "a4_s2e_b99548f5_b999"
    marker = entry + ":1:" + secrets.token_hex(16)
    args = {"front": FRONT, "extra": EXTRA, "supervisor": str(supervisor), "sha": sha, "modname": "_p2i_sup_" + version,
            "budget": budget, "delay": delay, "hard_in": hard_in, "root": str(root), "info": str(tmp / "writer.json"),
            "entry": entry}
    env = dict(os.environ, **{MARKER_NAME: marker})
    done = subprocess.run([sys.executable, "-I", "-B", "-c", HELPER, json.dumps(args)], env=env,
                          capture_output=True, timeout=120, cwd=str(tmp))
    assert done.returncode == 0, done.stderr.decode("utf-8", "replace")[-3000:]
    out = json.loads(done.stdout.decode("utf-8").strip().splitlines()[-1])
    out["marker"] = marker
    return out


class Receipt(unittest.TestCase):
    def proof_ok(self, text, marker):
        doc = json.loads(text)
        self.assertEqual(text, json.dumps(doc, ensure_ascii=True, sort_keys=True, allow_nan=False,
                                          separators=(",", ":")) + "\n")
        self.assertEqual((doc["status"], doc["marker"], doc["schema"]),
                         ("NOT_NEEDED", marker, "skillformer_a4_detached_watchdog_v2"))

    def published(self, out):
        self.assertTrue(out["returned"], out)
        self.assertIsNone(out["pending"])
        self.proof_ok(out["final"], out["marker"])
        self.assertEqual(out["signals"], [])
        self.assertFalse(out["writer_alive_after"])

    def killed(self, out):
        self.assertFalse(out["returned"], out)
        self.assertIsNone(out["final"])
        self.proof_ok(out["pending"], out["marker"])  # complete .pending, as b2
        writer = out["writer"]
        self.assertIsNotNone(writer)
        self.assertEqual(writer["ppid"], out["helper_pid"])
        self.assertEqual([(s["pid"], s["starttime"], s["status"]) for s in out["signals"]],
                         [(writer["pid"], writer["starttime"], "SENT")])
        self.assertFalse(out["writer_alive_after"], out)
        self.assertIn(out.get("reaped"), ("by_bounded_receipt", "late"))

    def test_a_delay_far_from_hard(self):
        old = run_case("v17", 2, 3600)
        self.killed(old)
        new = run_case("v17i", 2, 3600)
        self.published(new)
        RESULTS["a_v17"] = {"returned": old["returned"], "seconds": old["seconds"], "signal": old["signals"][0]["status"],
                            "reaped": old["reaped"], "state": "complete .pending, no watchdog.json (b2's state)"}
        RESULTS["a_v17i"] = {"returned": new["returned"], "seconds": new["seconds"], "state": "watchdog.json published"}

    def test_b_early_cleared_post_kill(self):
        old = run_case("v17", 2, 5)
        self.killed(old)
        new = run_case("v17i", 2, 5)
        self.published(new)
        self.assertLess(new["seconds"], 4.6)
        RESULTS["b_hard_in_5"] = {"v17": old["returned"], "v17i": new["returned"], "v17i_seconds": new["seconds"]}

    def test_c_very_near_hard(self):
        new = run_case("v17i", 2, 1.5)
        self.killed(new)
        self.assertLess(new["seconds"], 1.3)
        RESULTS["c_hard_in_1_5"] = {"v17i": new["returned"], "seconds": new["seconds"],
                                    "signal": new["signals"][0]["status"], "reaped": new["reaped"]}

    def test_d_stall_beyond_budget(self):
        new = run_case("v17i", 10, 3600, budget=3)
        self.killed(new)
        self.assertLess(new["seconds"], 4.0)
        RESULTS["d_budget_3_delay_10"] = {"v17i": new["returned"], "seconds": new["seconds"],
                                          "signal": new["signals"][0]["status"], "reaped": new["reaped"]}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    RESULTS["limitation"] = "a sleeping writer does not prove immediate termination of a process in uninterruptible I/O"
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
