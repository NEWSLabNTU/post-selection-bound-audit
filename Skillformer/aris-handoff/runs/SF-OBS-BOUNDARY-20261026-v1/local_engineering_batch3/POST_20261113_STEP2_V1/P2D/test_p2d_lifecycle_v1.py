# -*- coding: utf-8 -*-
"""Package 2d lifecycle through chain s2t (server, CPU, POSIX). Suite `life2d`. PACKAGE2D_TIMELIMIT_DESIGN_V2.md
section 5 items 2 (preparation and stage part), 4 and 7; carry-forward items 2 and 4.

On a byte copy of the REAL calibration ledger ce286e9e and the real r1/e1 entries (FIXTURES_P2D), with the REAL
prepare_step2_v1t, bindings_s2_v1t, common v25t (task_config with the frozen snapshot, the cap rule,
check_ledger_admission, plan_rulings), runner v25t register_launches, gate v25t ledger_step and stage v19t
check_continuation. Declared patches (as life1): the bundle composition (covered by the local walk) and the template
launch location (same bytes, SHA-checked by json_pin). The generated plan must be the real plan ce286e9e.

- b2 (ucal_out_1001 k2 with the extension, ucal_out_1002 k2, ucal_out_1003 k2; 36,000 s; W 14,400 -> 124,380 s) is
  generated, admitted, registered and advanced through stage 1 and stage 2; the frozen plans validate after each
  transition; a second launch is refused;
- stage v19t check_continuation accepts the generated continuation record and refuses it with the record removed or
  altered;
- preparation refuses (nothing written): 18,000 s and 21,600 s for the three rows, 36,001 s, no v62 pin, a pin of other
  bytes, a mixed batch (first batch: six rows) at 36,000 s, the record removed, altered or put on ucal_out_1002, no or
  an empty entries_root, changed failure-file bytes;
- common v25t's cap rule refuses the same violations from the generated plan (requests and spec altered in memory).
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2T"), str(HERE), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v25t as c  # noqa: E402  (first: the 241 wire wins)
import a4_action_gate_v25t as gate  # noqa: E402
import a4_action_runner_v25t as runner  # noqa: E402
import a4_remote_stage_v19t as stage  # noqa: E402
import attempt_ledger_v1t as L  # noqa: E402
import bindings_s2_v1t as bind  # noqa: E402
import e_attempt_schema_v1t as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import p2d_fixture_v1 as fx  # noqa: E402
import prepare_step2_v1t as prep  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from a4_action_wire_v3 import now  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

FIX = STEP2 / "FIXTURES_P2"
EXCERPT = P1 / "SERVER_FIXTURES_S2" / er.CALIBRATION_EXCERPT_NAME
RESULTS = {}
O = sch.ORIGINAL
OUT = ["ucal_out_1001", "ucal_out_1002", "ucal_out_1003"]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(Path(path).read_bytes())}


def jload(path):
    return json.loads(Path(path).read_bytes())


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.fx = fx.restore(self.tmp / "fx")
        for patcher in (patch.object(c, "TEMPLATE_LAUNCH", {"path": str(FIX / "TEMPLATE_LAUNCH_qout1001.json"),
                                                            "sha256": c.TEMPLATE_LAUNCH["sha256"]}),
                        patch.object(c, "bundle_files", lambda: {}), patch.object(c, "check_bundle", lambda files: None)):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.R = {"ucal_out_1001": {O["attempt_id"]: fx.extension()}}

    def cont(self, rows=None, rulings="default"):
        return {"ledger_root": str(self.fx["ledger"]), "rows": list(rows or OUT),
                "rulings": self.R if rulings == "default" else rulings}

    def config_raw(self, entry="a4_s2u_ce286e9e_b2", continuation="default", seconds=36000, v62="default",
                   entries_root="default"):
        expiry = (now() + timedelta(hours=48)).replace(microsecond=0)
        return {"schema": prep.CONFIG_SCHEMA, "purpose": prep.PURPOSE,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": c.WORK, "entry": entry,
                "limits": {"seconds": seconds, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
                "continuation": self.cont() if continuation == "default" else continuation,
                "excerpt": pin(EXCERPT), "v62": pin(self.fx["v62"]) if v62 == "default" else v62,
                "entries_root": str(self.fx["entries"]) if entries_root == "default" else entries_root}


class PlanIdentity(Base):
    def test_generated_plan_is_the_real_plan(self):
        with self.assertRaises(prep.PrepareError) as caught:
            prep.build(self.config_raw(entry="a4_s2u_00000000_b2"))
        self.assertEqual(str(caught.exception).rsplit(": ", 1)[1], fx.PLAN_SHA[:8])
        RESULTS["plan"] = {"plan8": fx.PLAN_SHA[:8], "work_root": c.WORK}


class Lifecycle(Base):
    def batch(self, tag, config):
        cfg = self.tmp / ("cfg_%s.json" % tag)
        put(cfg, canonical(config))
        folder = self.tmp / ("bind_%s" % tag)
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
                rows[rid] = {"class": status, "not_started_cause": None,
                             "checkpoint": {"present": False, "bytes": None, "sha256": None}, "prefix_names": [],
                             "completion_sha256": None, "pins": {}}
        verified = {"outcome": "COMPLETE", "batch_status": "ALL_RUNS_ENDED", "runs": rows}
        r1 = jload(folder / "READBACK_R1_FINAL.json")
        gate.ledger_step(("stage1", launch, verified, record), r1, pin(folder / "READBACK_R1_FINAL.json"),
                         r1["entry"], self.fx["ledger"], self.fx["entries"])

    def stage2(self, launch, outcomes):
        spec, requests, _ = c.task_config(launch)
        led = c.ledger_for(spec, requests, self.fx["ledger"])
        rulings = c.plan_rulings(launch)
        for rid, (status, kind) in outcomes.items():
            aid = requests[rid]["attempt_id"]
            failure = t2.failure_for(aid, kind) if status == "FAILED_ACCEPTED" else None
            gate_in = t2.gate_flat(38400) if status == "COMPLETE_ACCEPTED" else None
            led.stage2(c.calibration_row(rid), aid, status, launch["entry"] + "_e1", "b" * 64, "f" * 64,
                       failure=failure, gate_inputs=gate_in, rulings=rulings.get(rid))

    def valid(self, folder, launch):
        c.task_config(launch)
        c.validate_plan(jload(folder / "READBACK_R1_FINAL.json"))

    def test_b2_lifecycle(self):
        out = {}
        f2, l2 = self.batch("b2", self.config_raw())
        self.assertEqual(c.plan_rulings(l2), self.R)
        c.check_ledger_admission(l2, ledger_root=self.fx["ledger"])
        spec, requests, auths = c.task_config(l2)
        self.assertEqual(sorted(requests), OUT)
        self.assertEqual({r: q["attempt_id"] for r, q in requests.items()}, {r: "s2_k2_" + r for r in OUT})
        self.assertEqual({q["limits"]["seconds"] for q in requests.values()}, {36000})
        self.assertEqual(l2["limits"]["action_seconds"], 124380)
        out["generated"] = {"rows": OUT, "seconds": 36000, "action_seconds": l2["limits"]["action_seconds"]}
        # stage v19t check_continuation on the generated record; refused with the record removed or altered
        cont_raw = (f2 / "PREP" / "task" / "continuation.json").read_bytes()
        self.assertEqual(sha(cont_raw), spec["continuation"]["sha256"])
        plan_row = {r["run_id"]: r for r in jload(f2 / "PREP" / "plan" / "ucal_plan.json")["rows"]}
        rows = {rid: (er.PLAN_SCHEMA_UCAL, fx.PLAN_SHA, er.CALIBRATION_SEGMENT, plan_row[rid], er.CALIBRATION_ATTENTION,
                      requests[rid]["attempt_id"]) for rid in OUT}
        info = {"plan_sha256": fx.PLAN_SHA, "segment": er.CALIBRATION_SEGMENT}

        def stage_check(raw, tag):
            path = self.tmp / ("cont_%s.json" % tag)
            path.write_bytes(raw)
            return stage.check_continuation({"continuation": {"path": str(path), "sha256": sha(raw)}}, info, rows)
        self.assertEqual(stage_check(cont_raw, "ok"), sha(cont_raw))
        record = json.loads(cont_raw)
        refusals = {}
        for name, change in (("record_removed", lambda r: r.update(rulings={})),
                             ("decision_altered", lambda r: r["rulings"]["ucal_out_1001"][O["attempt_id"]].update(
                                 user_decision_verbatim="确认")),
                             ("failure_sha_altered", lambda r: r["rulings"]["ucal_out_1001"][O["attempt_id"]].update(
                                 failure_record_sha256="8" * 64))):
            altered = copy.deepcopy(record)
            change(altered)
            with self.assertRaises(ValueError, msg=name):
                stage_check(canonical(altered), name)
            refusals[name] = "refused"
        out["stage_check_continuation"] = dict(refusals, generated="accepted")
        # registration and the ledger steps; the frozen plans validate after each transition
        led = c.ledger_for(spec, requests, self.fx["ledger"])
        self.assertEqual(runner.register_launches(l2, led, "d" * 64), 3)
        self.valid(f2, l2)
        with self.assertRaises(Exception):
            c.check_ledger_admission(l2, ledger_root=self.fx["ledger"])
        self.stage1(f2, l2, {"ucal_out_1001": "COMPLETE", "ucal_out_1002": "COMPLETE", "ucal_out_1003": "FAILED"})
        self.valid(f2, l2)
        self.stage2(l2, {"ucal_out_1001": ("COMPLETE_ACCEPTED", None), "ucal_out_1002": ("COMPLETE_ACCEPTED", None),
                         "ucal_out_1003": ("FAILED_ACCEPTED", "timelimit")})
        self.valid(f2, l2)
        with self.assertRaises(Exception):
            c.check_ledger_admission(l2, ledger_root=self.fx["ledger"])
        history, pending, _ = led.state(c.calibration_row("ucal_out_1001"), self.R["ucal_out_1001"])
        self.assertEqual(([a["attempt_id"] for a in history["attempts"]], pending),
                         ([O["attempt_id"], "s2_k2_ucal_out_1001"], None))
        # ucal_out_1003 timed out under 36,000 s: final (no further batch can be generated for it)
        with self.assertRaises(prep.PrepareError):
            prep.build(self.config_raw(entry="a4_s2u_ce286e9e_b3", continuation=self.cont(["ucal_out_1003"], None)))
        out["ledger_steps"] = "registered 3; stage 1 and 2 recorded; frozen plans valid; out_1003 timeout final"
        RESULTS["7_b2_lifecycle"] = out

    def test_prepare_refusals(self):
        table = {}
        other = self.tmp / "other_v62.md"
        other.write_bytes(self.fx["v62"].read_bytes() + b"\n")
        empty = self.tmp / "empty_entries"
        empty.mkdir()
        cases = {"seconds_18000": dict(seconds=18000),
                 "seconds_21600_general_branch": dict(seconds=21600, v62=None),
                 "seconds_36001": dict(seconds=36001),
                 "no_v62_pin": dict(v62=None),
                 "v62_pin_other_bytes": dict(v62=pin(other)),
                 "mixed_first_batch_36000": dict(continuation=None),  # six rows incl. the raw rows, at 36,000 s
                 "record_removed": dict(continuation=self.cont(rulings=None)),
                 "record_altered": dict(continuation=self.cont(rulings={"ucal_out_1001": {
                     O["attempt_id"]: fx.extension(user_decision_verbatim="确认")}})),
                 "record_on_out_1002": dict(continuation=self.cont(rulings=dict(self.R, ucal_out_1002={
                     "s2_k1_ucal_out_1002": fx.extension(attempt_id="s2_k1_ucal_out_1002")}))),
                 "entries_root_none": dict(entries_root=None),
                 "entries_root_empty": dict(entries_root=str(empty))}
        for name, change in cases.items():
            # a malformed record is refused by the ledger read inside build (LedgerError); both are ValueErrors and
            # build is pure (nothing is written before it returns)
            with self.assertRaises((prep.PrepareError, L.LedgerError), msg=name) as caught:
                prep.build(self.config_raw(**change))
            table[name] = "%s: %s" % (type(caught.exception).__name__, str(caught.exception)[:90])
        self.fx["failure"].write_bytes(self.fx["failure"].read_bytes() + b" ")
        with self.assertRaises(prep.PrepareError) as caught:
            prep.build(self.config_raw())
        table["failure_bytes_differ"] = str(caught.exception)[:90]
        cfg = self.tmp / "cfg_bad.json"
        put(cfg, canonical(self.config_raw()))
        with self.assertRaises(Exception):
            bind.batch(str(cfg), 14400, self.tmp / "bind_bad")
        self.assertFalse((self.tmp / "bind_bad").exists())
        table["bindings_nothing_written"] = True
        RESULTS["4_prepare_refusals"] = table

    def test_common_cap_rule(self):
        table = {}
        f2, l2 = self.batch("cap", self.config_raw())
        spec, requests, _ = c.task_config(l2)
        config_pin = l2["payload"]["prepare"]["config"]
        c.v62_cap_rule(config_pin, spec, requests)
        table["generated"] = "accepted"
        config = jload(config_pin["path"])

        def with_config(tag, **change):
            path = self.tmp / ("capcfg_%s.json" % tag)
            put(path, canonical(dict(config, **change)))
            return pin(path)

        def secs(value):
            return {rid: dict(q, limits=dict(q["limits"], seconds=value)) for rid, q in requests.items()}
        other = self.tmp / "other_v62.md"
        other.write_bytes(self.fx["v62"].read_bytes() + b"\n")
        raw_spec = dict(spec, runs=spec["runs"] + [dict(spec["runs"][0], run_id="ucal_raw_1001")])
        raw_requests = dict(requests, ucal_raw_1001=requests["ucal_out_1001"])
        cases = {"seconds_18000": (config_pin, spec, secs(18000)),
                 "seconds_21600": (config_pin, spec, secs(21600)),
                 "seconds_36001": (config_pin, spec, secs(36001)),
                 "no_v62_pin": (with_config("nov62", v62=None), spec, requests),
                 "v62_pin_other_bytes": (with_config("other", v62=pin(other)), spec, requests),
                 "mixed_batch": (config_pin, raw_spec, raw_requests),
                 "raw_row_alone_36000": (config_pin, dict(spec, runs=[dict(spec["runs"][0], run_id="ucal_raw_1001")]),
                                         {"ucal_raw_1001": requests["ucal_out_1001"]})}
        for name, args in cases.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                c.v62_cap_rule(*args)
            table[name] = str(caught.exception)[:90]
        RESULTS["4_common_cap_rule"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
