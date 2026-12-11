# -*- coding: utf-8 -*-
"""Stage v19 `check_batch` (server, CPU only). Suite `stage19b`.

The closure load and the per-run entry gate are stubbed (`load_closure`, `run_scope`): each run's scope is what entry
v2 returns for a row of a real roster plan (test_e_roster_v1.make_plan, the six calibration rows), with its
e_identity, recorder block, limits and authorization. Everything after the gate is the real code: the plan is pinned
from disk and parsed by the real `_plan_row` (e_roster_v1.check_plan_roster / check_calibration_rows), E-det
composition (e_roster_v1.check_edet_batch), DD5 D6 order, and the continuation record through e_attempt_schema_v1 and
eng_gates_v2.requeue_eligible with tier-B rulings.

Covered (finding 2, design 6, decisions 8 and 13, the parallelism hook):
- accepted: a Q1 batch in D6 order; a lock-gated Q2a batch with one lock; the E-det pair with the explicit flag and
  the solo run; the calibration batch (no D6, purpose u_calibration_2h);
- refused: two segments, two plans, two locks, two caps, two purposes, a recorder block that differs, a plan kind that
  differs from the purpose, D6 order broken, an output directory not named training or inside the batch directory,
  shared attempt ids or outputs, the E-det pair without the flag or at max_parallel 1, pair and solo together, the
  solo run at max_parallel 2;
- continuation: never-started and single-OOM histories accepted; a decided (passed) row, a spent retry, an
  unruled tier-B failure, a repeated attempt id, another plan or segment, a row outside the batch and non-strict
  JSON refused; a tier-B failure ruled REGISTERED_OOM accepted.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import a4_remote_stage_v19 as stage  # noqa: E402
import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
import test_e_attempt_schema_v1 as ta  # noqa: E402  (helpers; its TestCases are not collected here)
import test_e_roster_v1 as tr  # noqa: E402
from formal_training_boundary_v17 import RECORDER_BLOCK  # noqa: E402

RESULTS = {}
U = tr.U


def d6_sorted(rows):
    return sorted(rows, key=lambda r: (r["role"] == "joint", -r["learning_rate"], r["q"], r["seed"], r["role"],
                                       r["head"]))


class Batch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.expires = (datetime.now(timezone.utc) + timedelta(days=2)).isoformat()

    def plan_file(self, plan, name="plan.json", pad=b""):
        raw = json.dumps(plan, sort_keys=True).encode() + pad
        path = self.root / name
        path.write_bytes(raw)
        return {"path": str(path), "sha256": hashlib.sha256(raw).hexdigest()}

    def scope(self, pin, plan, row, segment, *, purpose=stage.PURPOSE_E, cap=8192, lock=None, attempt=None,
              recorder=None, auth_extra=None, plan_schema=None):
        schema = plan_schema or (er.PLAN_SCHEMA_E if purpose == stage.PURPOSE_E else er.PLAN_SCHEMA_UCAL)
        auth = {"purpose": purpose, "expires_at": self.expires}
        auth.update(auth_extra or {})
        return {"request": {"attempt_id": attempt or "att1_" + row["run_id"],
                            "limits": {"gpu_memory_cap_mib": cap, "seconds": 3600},
                            "training": {"device": "cuda:0", "head": row["head"]}, "codec": None, "e_plan": pin},
                "auth": auth, "hashes": {"preregistration": "a" * 64},
                "recorder": dict(RECORDER_BLOCK if recorder is None else recorder),
                "e_identity": {"plan_schema": schema, "e_plan_sha256": pin["sha256"], "run_id": row["run_id"],
                               "segment": segment, "role": row["role"], "q_lock_sha256": lock,
                               "U": U if purpose == stage.PURPOSE_E else None},
                "e_approval": tr.approval(plan.get("branch", "Q")) if purpose == stage.PURPOSE_E else None}

    def spec(self, scopes, *, purpose=stage.PURPOSE_E, parallel=1, continuation=None, outputs=None):
        runs = []
        for i, scope in enumerate(scopes):
            rid = scope["e_identity"]["run_id"]
            output = outputs[i] if outputs else str(self.root / "tasks" / rid / "training")
            runs.append({"run_id": rid, "policy": {"path": "/p", "sha256": "0" * 64},
                         "request": {"path": "/r", "sha256": "0" * 64}, "output_dir": output})
        return {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": stage.STAGE,
                "purpose": purpose, "not_confirmatory": True, "module_sha256": {}, "module_root": "/m", "runs": runs,
                "plan": {}, "predecessor": {}, "shared": {}, "max_parallel": parallel, "poll_seconds": 60,
                "max_admissions": 3, "per_task_user_execution_authorized": False,
                "batch_output_dir": str(self.root / "batch"), "continuation": continuation}

    def check(self, spec, scopes):
        with patch.object(stage, "load_closure", lambda s: None), \
                patch.object(stage, "run_scope", lambda s, i: (scopes[i], s["runs"][i])):
            return stage.check_batch(spec)

    def refused(self, name, spec, scopes, table):
        with self.assertRaises(ValueError, msg=name) as caught:
            self.check(spec, scopes)
        table[name] = str(caught.exception)[:100]

    def q_scopes(self, segment="Q1", **kw):
        plan = tr.make_plan("Q")
        pin = self.plan_file(plan)
        rows = d6_sorted(tr.rows_of(plan, segment))
        return plan, pin, rows, [self.scope(pin, plan, row, segment, **kw) for row in rows]

    def test_accepted_batches(self):
        out = {}
        plan, pin, rows, scopes = self.q_scopes()
        info = self.check(self.spec(scopes), scopes)
        self.assertEqual((info["segment"], info["plan_sha256"], info["q_lock_sha256"], info["edet"], info["cap"]),
                         ("Q1", pin["sha256"], None, None, 8192))
        self.assertEqual(set(info["identities"]), {row["run_id"] for row in rows})
        self.assertTrue(all(item["recorder"] == RECORDER_BLOCK and item["seconds"] == 3600
                            for item in info["identities"].values()))
        out["q1"] = len(rows)
        plan, pin, rows, scopes = self.q_scopes("Q2a", lock="d" * 64)
        main = [s for s in scopes if s["e_identity"]["role"] != "joint"]
        info = self.check(self.spec(main), main)
        self.assertEqual((info["segment"], info["q_lock_sha256"]), ("Q2a", "d" * 64))
        out["q2a_locked"] = len(main)
        plan = tr.make_plan("L")
        pin = self.plan_file(plan)
        edet = {row["role"]: row for row in tr.rows_of(plan, "Edet")}
        pair = [self.scope(pin, plan, edet[role], "Edet", auth_extra={"edet_pair_parallel_authorized": True})
                for role in er.EDET_PAIR]
        self.assertEqual(self.check(self.spec(pair, parallel=2), pair)["edet"], "pair")
        solo = [self.scope(pin, plan, edet["edet_solo"], "Edet")]
        self.assertEqual(self.check(self.spec(solo), solo)["edet"], "solo")
        out["edet"] = ["pair", "solo"]
        cal_rows = [dict(row, run_id="ucal_%s_%d" % ("raw" if row["head"] == tr.R else "out", row["seed"]))
                    for row in er.calibration_rows()]
        cal_plan = {"schema": er.PLAN_SCHEMA_UCAL, "rows": cal_rows}
        pin = self.plan_file(cal_plan, "ucal.json")
        cal = [self.scope(pin, cal_plan, row, er.CALIBRATION_SEGMENT, purpose=stage.PURPOSE_UCAL) for row in cal_rows]
        info = self.check(self.spec(cal, purpose=stage.PURPOSE_UCAL), cal)
        self.assertEqual((info["segment"], info["purpose"], len(info["identities"])),
                         (er.CALIBRATION_SEGMENT, stage.PURPOSE_UCAL, 6))
        out["calibration"] = 6
        RESULTS["accepted_batches"] = out

    def test_refused_batches(self):
        table = {}
        plan, pin, rows, scopes = self.q_scopes()
        mixed = scopes[:1] + [self.scope(pin, plan, d6_sorted(tr.rows_of(plan, "Q2a"))[0], "Q2a", lock="d" * 64)]
        self.refused("two_segments", self.spec(mixed), mixed, table)
        other_pin = self.plan_file(plan, "plan2.json", pad=b" ")
        two_plans = scopes[:1] + [self.scope(other_pin, plan, rows[1], "Q1")]
        self.refused("two_plans", self.spec(two_plans), two_plans, table)
        _, _, _, locked = self.q_scopes("Q2a", lock="d" * 64)
        locked = [s for s in locked if s["e_identity"]["role"] != "joint"]
        locked[-1]["e_identity"]["q_lock_sha256"] = "f" * 64
        self.refused("two_locks", self.spec(locked), locked, table)
        bad = copy.deepcopy(scopes)
        bad[1]["request"]["limits"]["gpu_memory_cap_mib"] = 4096
        self.refused("two_caps", self.spec(bad), bad, table)
        bad = copy.deepcopy(scopes)
        bad[2]["recorder"]["diag_every"] = 50
        self.refused("recorder_differs", self.spec(bad), bad, table)
        bad = copy.deepcopy(scopes)
        bad[0]["auth"]["purpose"] = stage.PURPOSE_UCAL
        self.refused("purpose_differs", self.spec(bad), bad, table)
        bad = copy.deepcopy(scopes)
        bad[0]["e_identity"]["plan_schema"] = er.PLAN_SCHEMA_UCAL
        self.refused("plan_kind_differs", self.spec(bad), bad, table)
        broken = sorted(scopes, key=lambda s: (s["request"]["training"]["head"], s["e_identity"]["run_id"]))
        self.refused("d6_order_broken", self.spec(broken), broken, table)
        outputs = [str(self.root / "tasks" / s["e_identity"]["run_id"] / "train") for s in scopes]
        self.refused("output_not_training", self.spec(scopes, outputs=outputs), scopes, table)
        outputs = [str(self.root / "batch" / s["e_identity"]["run_id"] / "training") for s in scopes]
        self.refused("output_inside_batch", self.spec(scopes, outputs=outputs), scopes, table)
        bad = copy.deepcopy(scopes)
        bad[1]["request"]["attempt_id"] = bad[0]["request"]["attempt_id"]
        self.refused("shared_attempt_id", self.spec(bad), bad, table)
        lplan = tr.make_plan("L")
        lpin = self.plan_file(lplan, "lplan.json")
        edet = {row["role"]: row for row in tr.rows_of(lplan, "Edet")}
        pair = [self.scope(lpin, lplan, edet[role], "Edet") for role in er.EDET_PAIR]
        self.refused("edet_pair_without_flag", self.spec(pair, parallel=2), pair, table)
        flagged = [self.scope(lpin, lplan, edet[role], "Edet", auth_extra={"edet_pair_parallel_authorized": True})
                   for role in er.EDET_PAIR]
        self.refused("edet_pair_one_flag_only", self.spec(flagged[:1] + pair[1:], parallel=2),
                     flagged[:1] + pair[1:], table)
        self.refused("edet_pair_serial", self.spec(flagged, parallel=1), flagged, table)
        three = flagged + [self.scope(lpin, lplan, edet["edet_solo"], "Edet",
                                      auth_extra={"edet_pair_parallel_authorized": True})]
        self.refused("edet_pair_and_solo", self.spec(three, parallel=2), three, table)
        solo = [self.scope(lpin, lplan, edet["edet_solo"], "Edet")]
        self.refused("edet_solo_parallel", self.spec(solo, parallel=2), solo, table)
        bad = [self.scope(lpin, lplan, edet["edet_solo"], "Edet", auth_extra={"edet_pair_parallel_authorized": 1})]
        self.refused("flag_not_bool", self.spec(bad), bad, table)
        RESULTS["refused_batches"] = table

    def continuation(self, record, name="cont.json"):
        raw = sch.dumps(record) if not isinstance(record, bytes) else record
        path = self.root / name
        path.write_bytes(raw)
        return {"path": str(path), "sha256": hashlib.sha256(raw).hexdigest()}

    def test_continuation(self):
        table = {}
        plan, pin, rows, scopes = self.q_scopes()
        scopes = [s for s in scopes if s["e_identity"]["run_id"] in (rows[0]["run_id"], rows[1]["run_id"])]
        for s in scopes:
            s["request"]["attempt_id"] = "k2_" + s["e_identity"]["run_id"]
        row0, row1 = rows[0], rows[1]
        ident0 = sch.history_identity(er.PLAN_SCHEMA_E, pin["sha256"], "Q1", row0, plan["attention"])
        ident1 = sch.history_identity(er.PLAN_SCHEMA_E, pin["sha256"], "Q1", row1, plan["attention"])

        def record(histories, rulings=None, **change):
            base = {"schema": stage.CONTINUATION_SCHEMA, "plan_sha256": pin["sha256"], "segment": "Q1",
                    "histories": histories, "rulings": rulings or {}}
            base.update(change)
            return base

        def accepted(name, rec):
            info = self.check(self.spec(scopes, continuation=self.continuation(rec)), scopes)
            self.assertTrue(stage._is_hex64(info["continuation_sha256"]), name)
            table[name] = "accepted"

        def refused(name, rec):
            self.refused(name, self.spec(scopes, continuation=self.continuation(rec)), scopes, table)

        paused = ta.history(ident0, [ta.attempt(ident0, 1, "paused")])
        oom = ta.history(ident1, [ta.attempt(ident1, 1, "oom")])
        accepted("never_started_and_single_oom", record({row0["run_id"]: paused, row1["run_id"]: oom}))
        self.assertIsNone(self.check(self.spec(scopes), scopes)["continuation_sha256"])
        refused("decided_row", record({row0["run_id"]: ta.history(ident0, [ta.attempt(ident0, 1, "pass")])}))
        refused("retry_spent", record({row1["run_id"]: ta.history(ident1, [ta.attempt(ident1, 1, "oom"),
                                                                          ta.attempt(ident1, 2, "oom")])}))
        memlike = ta.history(ident1, [ta.attempt(ident1, 1, "memlike")])
        refused("tier_b_unruled", record({row1["run_id"]: memlike}))
        attempt = memlike["attempts"][0]
        label = fk.memory_like(attempt["failure"]["failure_evidence"]["exception_types"], attempt["failure"]["error"])
        ruling = {"schema": sch.SCHEMA_RULING, "attempt_id": attempt["attempt_id"],
                  "failure_record_sha256": attempt["failure"]["record_sha256"], "memory_like": label,
                  "ruling": "REGISTERED_OOM", "user_reply_verbatim": "Registered OOM",
                  "replied_at_utc": "2026-11-14T01:00:00Z"}
        accepted("tier_b_ruled_registered_oom",
                 record({row1["run_id"]: memlike}, {row1["run_id"]: {attempt["attempt_id"]: ruling}}))
        refused("tier_b_ruled_not_oom", record({row1["run_id"]: memlike},
                                               {row1["run_id"]: {attempt["attempt_id"]: dict(ruling, ruling="NOT_OOM")}}))
        repeat = ta.history(ident0, [ta.attempt(ident0, 1, "paused")])
        repeat["attempts"][0]["attempt_id"] = "k2_" + row0["run_id"]
        refused("repeated_attempt_id", record({row0["run_id"]: repeat}))
        refused("other_plan", record({row0["run_id"]: paused}, plan_sha256="f" * 64))
        refused("other_segment", record({row0["run_id"]: paused}, segment="Q2a"))
        refused("row_outside_batch", record({rows[2]["run_id"]: paused}))
        refused("empty_histories", record({}))
        refused("ruling_for_unlisted_row", record({row0["run_id"]: paused}, {row1["run_id"]: {}}))
        raw = sch.dumps(record({row0["run_id"]: paused}))
        refused("duplicate_key", raw.replace(b'{"histories"', b'{"segment":"Q1","histories"', 1))
        refused("wrong_schema", record({row0["run_id"]: paused}, schema="skillformer_e_continuation_v0"))
        RESULTS["continuation"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
