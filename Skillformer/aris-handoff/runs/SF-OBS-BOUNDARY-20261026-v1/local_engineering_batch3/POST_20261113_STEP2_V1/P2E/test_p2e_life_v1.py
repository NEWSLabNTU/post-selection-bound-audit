# -*- coding: utf-8 -*-
"""Package 2e lifecycle through chain s2ec (server, CPU, POSIX). Suite `life2e`. PACKAGE2E_RUNCAP_DESIGN_V2.md
section 4 tests 3 and 4; modelled on life2b (same declared patches: the bundle composition, covered by the bundle-map
equality of p2eiso, and the template launch location, a byte-identical SHA-checked copy).

On a real make_e_plan_v1 plan with consistent U = 38,400 sources (p2e_fixture_v1), with the REAL prepare_step2_v2c,
bindings_s2_v2c, common v26c (task_config re-running prepare from the frozen snapshot, v63_cap_rule,
check_ledger_admission), runner v26c register_launches, gate v26c ledger_step and attempt_ledger_v2:
3  a Q1 batch at 36,000 s with the v63 pin: generated, admitted, registered (6), stage 1 (five COMPLETE, one
   NOT_STARTED_DEADLINE), stage 2; the frozen plans validate after every transition; a second admission is refused; the
   late row's continuation batch is generated at 36,000 s and admitted. An E-det pair batch (Q-b lock) at 16,200 s
   without the pin is generated, validates from its frozen snapshot and is admitted;
4  Q2b split (Q-b lock, Q1c and E-det Qb settled; DECLARED PATCH: the E-det report, as test_p2b_prepare_v1 test_6):
   batch A (the first 10 main rows in D6 order) and batch B (the other 8 main rows and the 3 joint rows, with the real
   joint identity decision pinned), both at 36,000 s with the pin, generated through bindings and valid; split_check
   passes; both pin the same lock and gates record; split_check refuses a cut head pair, overlapping batches, a missing
   row and joint rows not last.
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2EC"), str(HERE), str(STEP2 / "P2B"), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v26c as c  # noqa: E402  (first: the 241 wire wins)
import a4_action_gate_v26c as gate  # noqa: E402
import a4_action_runner_v26c as runner  # noqa: E402
import bindings_s2_v2c as bind  # noqa: E402
import p2e_fixture_v1 as fx  # noqa: E402
import prepare_step2_v2c as prep  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def jload(path):
    return json.loads(Path(path).read_bytes())


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        for patcher in (patch.object(c, "TEMPLATE_LAUNCH", {"path": str(fx.FIX / "TEMPLATE_LAUNCH_qout1001.json"),
                                                            "sha256": c.TEMPLATE_LAUNCH["sha256"]}),
                        patch.object(c, "bundle_files", lambda: {}), patch.object(c, "check_bundle", lambda files: None)):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.w = fx.World(self.tmp, c.WORK)
        self.ledger, self.entries = self.w.ledger, self.tmp / "entries"

    def batch(self, b, segment, rows, tag="", **kw):
        kw.setdefault("expires_hours", 160)
        cfg = self.tmp / ("cfg_%d%s.json" % (b, tag))
        put(cfg, canonical(self.w.config(b, segment, rows, **kw)))
        folder = self.tmp / ("bind_%d%s" % (b, tag))
        bind.batch(str(cfg), 14400, folder)
        return folder, jload(folder / "LAUNCH_FINAL.json")

    def stage1(self, folder, launch, statuses):
        record = self.tmp / ("rec_" + launch["entry"])
        rows = {}
        for rid, status in statuses.items():
            if status == "COMPLETE":
                raw = canonical({"receipt": rid, "batch": launch["entry"]})
                put(record / "RETURNED" / rid / "completion.json", raw)
                rows[rid] = {"class": status, "not_started_cause": None,
                             "checkpoint": {"present": True, "bytes": 10, "sha256": "e" * 64}, "prefix_names": [],
                             "completion_sha256": sha(raw), "pins": {}}
            else:
                rows[rid] = {"class": status, "not_started_cause": "DEADLINE", "checkpoint": None,
                             "prefix_names": None, "completion_sha256": None, "pins": {}}
        verified = {"outcome": "COMPLETE", "batch_status": "ALL_RUNS_ENDED", "runs": rows}
        r1 = jload(folder / "READBACK_R1_FINAL.json")
        gate.ledger_step(("stage1", launch, verified, record), r1, fx.pin(folder / "READBACK_R1_FINAL.json"),
                         r1["entry"], self.ledger, self.entries)

    def stage2(self, launch, outcomes):
        spec, requests, _ = c.task_config(launch)
        led = c.ledger_for(spec, requests, self.ledger)
        rulings = c.plan_rulings(launch)
        for rid, (status, kind) in outcomes.items():
            aid = requests[rid]["attempt_id"]
            gate_in = t2.gate_flat(requests[rid]["training"]["updates"]) if status == "COMPLETE_ACCEPTED" else None
            led.stage2(c.batch_row(rid, requests), aid, status, launch["entry"] + "_e1", "b" * 64, "f" * 64,
                       gate_inputs=gate_in, rulings=rulings.get(rid))

    def valid(self, folder, launch):
        c.task_config(launch)
        c.validate_plan(jload(folder / "READBACK_R1_FINAL.json"))

    def launch(self, launch):
        c.check_ledger_admission(launch, ledger_root=self.ledger)
        spec, requests, _ = c.task_config(launch)
        return runner.register_launches(launch, c.ledger_for(spec, requests, self.ledger), "d" * 64)


class Lifecycle(Base):
    def test_3a_q1(self):
        out = {}
        q1 = self.w.ids("Q1")
        f1, l1 = self.batch(998, "Q1", q1)
        spec, requests, _ = c.task_config(l1)
        self.assertEqual({q["limits"]["seconds"] for q in requests.values()}, {36000})
        out["Q1_window_action_seconds"] = l1["limits"]["action_seconds"]
        self.assertEqual(self.launch(l1), 6)
        self.valid(f1, l1)
        with self.assertRaisesRegex(Exception, "not launchable"):
            c.check_ledger_admission(l1, ledger_root=self.ledger)
        late = q1[-1]
        self.stage1(f1, l1, dict({r: "COMPLETE" for r in q1[:-1]}, **{late: "NOT_STARTED_DEADLINE"}))
        self.valid(f1, l1)
        self.stage2(l1, {r: ("COMPLETE_ACCEPTED", None) for r in q1[:-1]})
        self.valid(f1, l1)
        f2, l2 = self.batch(999, "Q1", [late])
        self.assertEqual(self.launch(l2), 1)
        self.valid(f2, l2)
        self.valid(f1, l1)
        out["Q1"] = "generated at 36,000 s, admitted, registered, stage 1 and 2 recorded, frozen plans valid"
        out["Q1_continuation"] = "late row generated at 36,000 s and admitted"
        RESULTS["3_lifecycle_q1"] = out

    def test_3b_edet(self):  # own fresh world: register_qb settles Q1 through the ledger API itself
        out = {}
        self.w.register_qb()
        roles = {r["role"]: r["run_id"] for r in self.w.plan["segments"]["Edet_Qb"]["rows"]}
        f3, l3 = self.batch(997, "Edet_Qb", [roles["edet_pair_a"], roles["edet_pair_b"]], seconds=16200, v63=None,
                            max_parallel=2)
        self.valid(f3, l3)
        self.assertEqual(self.launch(l3), 2)
        out["Edet_pair"] = "generated at 16,200 s without the pin, valid from its frozen snapshot, admitted"
        RESULTS["3_lifecycle_edet"] = out


class Split(Base):
    def test_4_q2b_split(self):
        out = {}
        restore = fx.edet_patch(prep)
        self.addCleanup(restore)
        lock = self.w.open_q2b()
        order = self.w.ids("Q2b")
        rows = {r["run_id"]: r for r in self.w.plan["segments"]["Q2b"]["rows"]}
        main = [rid for rid in order if rows[rid]["role"] != "joint"]
        joint = [rid for rid in order if rows[rid]["role"] == "joint"]
        self.assertEqual((len(order), len(main), len(joint)), (21, 18, 3))
        a_rows, b_rows = main[:10], main[10:] + joint
        fx.split_check(self.w.plan, "Q2b", [a_rows, b_rows])
        fa, la = self.batch(101, "Q2b", a_rows, edet_inputs=fx.EDET_INPUTS)
        fb, lb = self.batch(102, "Q2b", b_rows, edet_inputs=fx.EDET_INPUTS, joint=fx.pin(fx.JOINT_FILE))
        self.valid(fa, la)
        self.valid(fb, lb)
        files_a, files_b = la["payload"]["files"], lb["payload"]["files"]
        self.assertEqual(files_a["gates.json"]["sha256"], files_b["gates.json"]["sha256"])
        self.assertEqual(files_a["q_lock.json"]["sha256"], files_b["q_lock.json"]["sha256"])
        self.assertEqual(files_a["q_lock.json"]["sha256"], lock)  # the registered lock (registry SHA)
        _, req_a, _ = c.task_config(la)
        _, req_b, _ = c.task_config(lb)
        self.assertEqual({q["limits"]["seconds"] for q in list(req_a.values()) + list(req_b.values())}, {36000})
        out["batches"] = {"A": len(a_rows), "B": len(b_rows),
                          "action_seconds": [la["limits"]["action_seconds"], lb["limits"]["action_seconds"]]}
        out["same_lock_and_gates"] = True
        refusals = {}
        pair_cut = [main[:9], main[9:] + joint]
        moved_joint = [a_rows + joint[:1], main[10:] + joint[1:]]
        for name, batches in (("pair_cut", pair_cut), ("overlap", [a_rows, a_rows[-1:] + b_rows]),
                              ("missing_row", [a_rows, b_rows[1:]]), ("joint_not_last", moved_joint)):
            with self.assertRaises(ValueError, msg=name) as caught:
                fx.split_check(self.w.plan, "Q2b", batches)
            refusals[name] = str(caught.exception)[:90]
        out["split_check_refusals"] = refusals
        RESULTS["4_q2b_split"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
