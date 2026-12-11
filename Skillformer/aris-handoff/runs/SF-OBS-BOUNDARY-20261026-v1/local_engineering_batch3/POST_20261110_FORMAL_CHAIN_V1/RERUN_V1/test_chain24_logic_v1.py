# -*- coding: utf-8 -*-
"""Pure-logic tests of chain v24 (server; no paths outside temp dirs). Suite `chain24`.

Covered (design v10.1): the chain imports; `rerun_identity` identical in stage v17r and common v24; the failure
phase (§5.2: connect positive, banner, empty-stderr 255, corroborating-only, traceback then timeout, clean timeout,
partial stdout, helper errors); the ledger state table (§3.2); reservation rules by phase (init next index, gaps,
superseded, contact, in progress); the readback sequence (init/open/runner, eligible predecessors re-derived from
raw records); the ledger view (upload and clock entries outside, own entry removable); coexistence coverage (§5.3).
usage: python -I -B test_chain24_logic_v1.py
"""
from __future__ import annotations

import inspect
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
for extra in (HERE, B3 / "POST_20261108_DIAG_BATCH_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              B3 / "POST_20261108_RAW_STAB_DIAG_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1",
              B3 / "POST_20261106_DETACHED_LAUNCH_V1", B3 / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import a4_action_common_v24 as c  # noqa: E402
import a4_remote_stage_v17r as stage  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402

RESULTS = {}
MARK = "a4_dr_lraw1001:1:" + "a" * 32
TPLAN = {"path": "/t/plan.json", "sha256": "1" * 64}


class Imports(unittest.TestCase):
    def test_chain_imports_and_identity_copy(self):
        import a4_action_gate_v24  # noqa: F401
        import a4_action_runner_v24  # noqa: F401
        import a4_detached_accept_v15  # noqa: F401
        self.assertEqual(inspect.getsource(c.rerun_identity), inspect.getsource(stage.rerun_identity))
        for run in c.LQ_RUN_IDS:
            for k in (1, 2, 3):
                self.assertEqual(c.rerun_identity(run, k, c.WORK), stage.rerun_identity(run, k, c.WORK))
        self.assertEqual(c.task_entry_identity("a4_dr_qout1003_k2")["attempt_id"], "a4_dr_k2_qout1003")
        with self.assertRaises(ValueError):
            c.task_entry_identity("a4_dr_braw1001")
        RESULTS["imports_identity"] = "ok"


class Phase(unittest.TestCase):
    def test_failure_phase(self):
        f = c.failure_phase
        pos = b"ssh: connect to host 10.4.42.243 port 22: Connection timed out\n"
        cases = {
            "connect": (f(255, 0, pos, []), "transport_connect"),
            "connect+kex": (f(255, 0, pos + b"kex_exchange_identification: read: Connection reset\n", []),
                            "transport_connect"),
            "banner": (f(255, 0, b"Connection timed out during banner exchange\n", []), "transport_connect"),
            "empty255": (f(255, 0, b"", []), "other"),
            "kex_only": (f(255, 0, b"kex_exchange_identification: Connection closed by remote host\n", []), "other"),
            "wrong_host": (f(255, 0, b"ssh: connect to host 10.9.9.9 port 22: Connection timed out\n", []), "other"),
            "remote_exit": (f(2, 0, b"Traceback (most recent call last):\n", []), "other"),
            "partial_stdout": (f(255, 10, pos, []), "other"),
            "helper_error": (f(255, 0, pos, ["stdout.bin exceeds cap"]), "other"),
            "timeout_clean": (f(None, 0, b"", ["process timeout; no retry"]), "transport_timeout"),
            "traceback_then_timeout": (f(None, 0, b"Traceback\n", ["process timeout; no retry"]), "other"),
            "timeout_plus_cap": (f(None, 0, b"", ["process timeout; no retry", "x exceeds cap"]), "other"),
        }
        for name, (got, want) in cases.items():
            self.assertEqual(got, want, name)
        RESULTS["failure_phase"] = {k: v[0] for k, v in cases.items()}


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_entry_states(self):
        s = c.entry_state
        self.assertEqual(s({"status": "LOCKED_NOT_STARTED", "attempts_started": 0}, False), "RESERVED_NO_SSH")
        self.assertIsNone(s({"status": "LOCKED_NOT_STARTED", "attempts_started": 0}, True))
        self.assertEqual(s({"status": "NOT_RUN_NO_RETRY", "remote_occupancy": "RELEASED_NOT_RUN"}, False),
                         "RESERVED_NO_SSH")
        self.assertEqual(s({"status": "LAUNCH_REFUSED", "remote_occupancy": "RELEASED_NEVER_STARTED"}, True),
                         "REFUSED_BEFORE_SPAWN")
        self.assertEqual(s({"status": "OPEN_ONCE"}, True), "IN_PROGRESS")
        for occ in ("LAUNCHED", "LAUNCH_UNKNOWN", "RUNNING_BY_READBACK"):
            self.assertEqual(s({"status": "LAUNCH_TERMINAL", "completed_action": "task-launch",
                                "remote_occupancy": occ}, True), "LAUNCH_ACTIVE")
        self.assertEqual(s({"remote_occupancy": "RELEASED", "terminal_by_readback": {"outcome": "COMPLETE"}}, True),
                         "TERMINAL_BATCH")
        self.assertEqual(s({"remote_occupancy": "RELEASED", "terminal_by_readback": {"outcome": "WATCHDOG_KILLED"}},
                           True), "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE")
        RESULTS["entry_states"] = "ok"

    def plan(self, k):
        return {"action": "task-launch", "entry": c.rerun_identity("lraw1001", k, c.WORK)["entry"]}

    def test_reservation_rules(self):
        check = c.check_reservation
        policy = {}
        check(policy, self.plan(1), "init", self.root)  # first reservation
        with self.assertRaises(ValueError):
            check(policy, self.plan(2), "init", self.root)  # not the next index
        policy["a4_dr_lraw1001"] = {"status": "LOCKED_NOT_STARTED", "attempts_started": 0}
        check(policy, self.plan(1), "open", self.root)
        check(policy, self.plan(2), "init", self.root)  # proof A below it
        with self.assertRaises(ValueError):
            check(policy, self.plan(3), "init", self.root)  # gap: _k2 absent
        policy["a4_dr_lraw1001_k2"] = {"status": "LOCKED_NOT_STARTED", "attempts_started": 0}
        with self.assertRaises(ValueError):
            check(policy, self.plan(1), "open", self.root)  # superseded
        policy["a4_dr_lraw1001_k2"] = {"status": "OPEN_ONCE", "attempts_started": 1, "active_action": "task-launch"}
        check(policy, self.plan(2), "runner", self.root)
        with self.assertRaises(ValueError):
            check(policy, self.plan(1), "runner", self.root)  # superseded, and another is in progress
        policy["a4_dr_lraw1001_k2"] = {"completed_action": "task-launch", "remote_occupancy": "LAUNCHED"}
        with self.assertRaises(ValueError):
            check(policy, self.plan(3), "init", self.root)  # the run already had its extra attempt
        RESULTS["reservations"] = "ok"

    def write_record(self, entry, summary, stdout=b"", stderr=b""):
        """A runner-shaped record: the summary pins both captured streams and the marker (code review round 1)."""
        rec = self.root / entry / "ATTEMPT1"
        rec.mkdir(parents=True)
        (rec / "stdout.bin").write_bytes(stdout)
        (rec / "stderr.bin").write_bytes(stderr)
        streams = {name: {"captured": True, "bytes": len(body), "sha256": c.digest(body)}
                   for name, body in (("stdout", stdout), ("stderr", stderr))}
        raw = json.dumps(dict({"marker": MARK, "streams": streams}, **summary)).encode()
        (rec / "SUMMARY.json").write_bytes(raw)
        return c.digest(raw)

    def rb_plan(self, i):
        return {"action": "task-readback", "entry": "a4_dr_lraw1001_r%d" % i,
                "payload": {"target_entry": "a4_dr_lraw1001", "target_plan": TPLAN}}

    def test_readback_sequence(self):
        target = {"completed_action": "task-launch", "remote_occupancy": "LAUNCHED", "plan": TPLAN, "task_marker": MARK}
        policy = {"a4_dr_lraw1001": target}
        seq = c.check_readback_sequence
        seq(policy, self.rb_plan(1), "init", self.root)
        with self.assertRaises(ValueError):
            seq(policy, self.rb_plan(3), "init", self.root)  # r1, r2 unused
        policy["a4_dr_lraw1001_r1"] = {"status": "LOCKED_NOT_STARTED", "attempts_started": 0}
        seq(policy, self.rb_plan(1), "open", self.root)
        policy["a4_dr_lraw1001_r1"] = {"status": "OPEN_ONCE", "attempts_started": 1, "execution_forbidden": False,
                                        "active_action": "task-readback"}
        seq(policy, self.rb_plan(1), "runner", self.root)
        # predecessor plan file for r2's target check
        pplan = self.root / "r1plan.json"
        pplan.write_bytes(c.canonical({"payload": {"target_entry": "a4_dr_lraw1001", "target_plan": TPLAN}}))
        ppin = {"path": str(pplan), "sha256": c.digest(pplan.read_bytes())}
        closed = {"execution_forbidden": True, "active_action": None, "completed_action": "task-readback",
                  "plan": ppin}
        policy["a4_dr_lraw1001_r1"] = dict(closed, status="READBACK_PASS", readback_result={"outcome": "COMPLETE"})
        with self.assertRaises(ValueError):
            seq(policy, self.rb_plan(2), "init", self.root)  # a terminal outcome is not eligible
        policy["a4_dr_lraw1001_r1"] = dict(closed, status="READBACK_PASS",
                                           readback_result={"outcome": "RUNNING_BY_READBACK"})
        seq(policy, self.rb_plan(2), "init", self.root)
        # a READBACK_FAILED predecessor: eligible only when its raw record proves a transport failure
        sha_ok = self.write_record("a4_dr_lraw1001_r1", {"ssh_exit": 255, "transport_errors": []},
                                   stderr=b"ssh: connect to host 10.4.42.243 port 22: Connection refused\n")
        policy["a4_dr_lraw1001_r1"] = dict(closed, status="READBACK_FAILED", result_summary_sha256=sha_ok)
        seq(policy, self.rb_plan(2), "init", self.root)
        for name, summary, stderr in (("bad1", {"ssh_exit": 255, "transport_errors": []}, b""),
                                      ("bad2", {"ssh_exit": 2, "transport_errors": []}, b"Traceback\n")):
            tmp = Ledger.__new__(Ledger)
            tmp.root = self.root / name
            sha_bad = tmp.write_record("a4_dr_lraw1001_r1", summary, stderr=stderr)
            policy["a4_dr_lraw1001_r1"] = dict(closed, status="READBACK_FAILED", result_summary_sha256=sha_bad)
            with self.assertRaises(ValueError):
                seq(policy, self.rb_plan(2), "init", self.root / name)
        RESULTS["readback_sequence"] = "ok"

    def test_ledger_view(self):
        policy = {"a4_diagb_task_1109": {"x": 1}, "a4_diagb_readback_1109": {"y": 1}, "a4_dr_bundle": {"u": 1},
                  "scaleout_clock_remeasure_z": {"c": 1}, "a4_dr_lraw1001": {"s": 1}, "a4_dr_lraw1001_r1": {"r": 1}}
        base = c.ledger_view_sha(policy)
        policy["a4_dr_bundle"] = {"u": 2}
        policy["scaleout_clock_remeasure_w"] = {"c": 2}
        self.assertEqual(c.ledger_view_sha(policy), base)  # upload and clock entries are outside the view
        policy["a4_dr_lraw1002"] = {"s": 2}
        self.assertNotEqual(c.ledger_view_sha(policy), base)
        self.assertEqual(c.ledger_view_sha(policy, without="a4_dr_lraw1002"), base)
        RESULTS["ledger_view"] = "ok"


class Coexist(unittest.TestCase):
    def rows(self, *args_list):
        return [{"pid": 100 + i, "comm": "python", "args": a} for i, a in enumerate(args_list)]

    def test_coverage(self):
        root = "/mnt/disk1/thsxw/unitraj_av2_v1"
        cl107 = root + "/env/x/bin/python -B " + root + "/code/task_CL107_formal_v3/train_entry.py --mode train --config y"
        cl98 = "/usr/bin/python3 -B " + root + "/code/task_CL98_ledger_autobot_training/production_entry.py --config z serve"
        rsync = "rsync --server --sender -logDtpre.iLsfxCIvu . " + root + "/data/h5_trainorder/x/"
        wait107 = "/usr/bin/python3 " + root + "/code/task_CL107_formal_v3/wait.py"
        keyless_wait = "/bin/sh " + root + "/scripts/wait_gpu.sh"
        keyless_train = "/usr/bin/python3 " + root + "/scripts/x.py --mode train"
        gpu_unlisted = root + "/env/x/bin/python " + root + "/code/task_CL110_x/serve.py"
        procs = coexist.classify(self.rows(cl107, cl98, rsync), [{"pid": 100, "used_mib": 10228}])
        self.assertTrue(coexist.check_coverage(procs, {"task_CL107_formal_v3"}, True))
        self.assertEqual(coexist.approval_flags(procs, ["task_CL107_formal_v3"]),
                         {"other_mainline_gpu_job_or_waiter_running_user_confirmed": True,
                          "other_mainline_server_action_running_user_confirmed": True})
        self.assertEqual(coexist.approval_flags([], ["task_CL107_formal_v3"])[
            "other_mainline_server_action_running_user_confirmed"], False)  # R1 true, RUNNING false is valid
        for args, apps in ((wait107, []), (keyless_wait, []), (keyless_train, []), (gpu_unlisted, [{"pid": 100, "used_mib": 6000}])):
            with self.assertRaises(ValueError):
                coexist.check_coverage(coexist.classify(self.rows(args), apps), {"task_CL107_formal_v3"}, True)
        with self.assertRaises(ValueError):  # a non-GPU process without a window confirmation
            coexist.check_coverage(coexist.classify(self.rows(cl98), []), set(), False)
        RESULTS["coexistence"] = "ok"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
