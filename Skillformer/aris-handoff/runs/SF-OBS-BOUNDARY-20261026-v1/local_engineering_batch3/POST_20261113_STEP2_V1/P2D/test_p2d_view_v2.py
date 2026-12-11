# -*- coding: utf-8 -*-
"""u_extension_view_v2 (server, CPU). Suite `p2dview2`. P2D_CARRY_FORWARD_V1 item 1 (code review ATTEMPT33 NB4, NB5).

1  producer regression: the REAL build_u_inputs_v1t builds the bundle from a ledger (attempt_ledger_v1t, real plan
   ce286e9e) and write-once entries in the step2_entries_v1 formats. The entries are:
   - for ucal_out_1001's replayed ORIGINAL attempt, the real r1/e1 entries and the failure record (FIXTURES_P2D);
   - for every later attempt, stage-1 and evidence entries holding synthetic producer outputs (test_artifacts8_v1.Run,
     bound to its attempt id and request).
   The bundle then goes through view -> the frozen compute_u_v4 (H arm, excerpt pin and preregistration source patched
   as in computeu4 / p2dview) -> bind, all v2:
   - k2 complete gives a numeric U and the binding;
   - k2 timeout gives a bound STOPPED_REPORT with no U;
   - the producer's histories equal the ledger's, and its rulings carry the extension record;
2  check-record metadata: v1's bind accepts a check whose amendment_excerpt_sha256 was altered (the gap ATTEMPT33 NB5
   names); v2's bind refuses it, and refuses any other altered check field (schema, extension record SHA, ledger
   histories SHA, removed attempt, view pin).
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401

import attempt_ledger_v1t as L  # noqa: E402
import build_u_inputs_v1t as B  # noqa: E402
import compute_u_v4 as v4  # noqa: E402
import e_attempt_schema_v1t as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import p2d_fixture_v1 as fx  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402
import test_p2d_view_v1 as tv1  # noqa: E402  (helpers: run_for, failure_record, patches, SNAP_M)
import u_extension_view_v1 as uv1  # noqa: E402
import u_extension_view_v2 as uv2  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
O = sch.ORIGINAL
OUT1 = O["run_id"]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class World2:
    """k2_outcome for ucal_out_1001: pass | timelimit. raw rows: k1 pass; out_1002/1003: k1 paused, k2 pass."""

    def __init__(self, test, k2_outcome="pass"):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.fx = fx.restore(self.root / "fx")
        self.entries = self.fx["entries"]  # the real ORIGINAL entries live here; later attempts are written beside
        self.rows = fx.plan_rows()
        self.ledger_root = self.root / "ledger"
        self.led = L.Ledger(self.ledger_root, er.PLAN_SCHEMA_UCAL, fx.PLAN_SHA, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        self.prep = self.root / "prep"
        plan_raw = (fx.FIX / "plan__ucal_plan.json").read_bytes()
        self.files = {"plan/ucal_plan.json": sha(plan_raw)}
        E.write_new(self.prep / "plan" / "ucal_plan.json", plan_raw)
        self.rulings = {OUT1: {O["attempt_id"]: fx.extension()}}
        for rid, row in sorted(self.rows.items()):
            self.led.register_plan(row)
            if rid == OUT1:
                self.replay_original(row)
                self.attempt(row, "s2_k2_" + rid, k2_outcome)
            elif rid.startswith("ucal_raw"):
                self.attempt(row, "s2_k1_" + rid, "pass")
            else:
                self.attempt(row, "s2_k1_" + rid, "paused")
                self.attempt(row, "s2_k2_" + rid, "pass")
        E.write_new(self.prep / "PREPARE_MANIFEST.json",
                    canonical({"plan_sha256": fx.PLAN_SHA, "files": self.files}))
        self.rulings_path = self.root / "rulings_in.json"
        self.rulings_path.write_bytes(canonical(self.rulings))
        for name in tv1.SNAP_M:
            (self.root / name).write_bytes(canonical({"snapshot": name}))

    def replay_original(self, row):
        real = fx.real_attempt()
        self.led.register_launch(row, O["attempt_id"], O["request_sha256"], "a4_s2u_ce286e9e_b1", "d" * 64)
        self.led.stage1(row, O["attempt_id"], dict(O["stage1"]), O["stage1"]["readback_entry"], "e" * 64)
        self.led.stage2(row, O["attempt_id"], "FAILED_ACCEPTED", O["stage2"]["evidence_entry"],
                        O["stage2"]["summary_sha256"], "f" * 64, failure=copy.deepcopy(real["failure"]))
        assert canonical(self.led.state(row)[0]["attempts"][0]) == canonical(real)

    def attempt(self, row, aid, outcome):
        rid = row["run_id"]
        rulings = self.rulings.get(rid)
        run = tv1.run_for(rid, aid)
        request_raw = canonical({"attempt_id": aid, "e_run_id": rid,
                                 "e_plan": {"path": "/x/ucal_plan.json", "sha256": fx.PLAN_SHA},
                                 "training": run.spec, "codec": run.codec})
        rsha = sha(request_raw)
        E.write_new(self.prep / "local" / "requests_by_sha" / (rsha + ".json"), request_raw)
        self.files["local/requests_by_sha/%s.json" % rsha] = rsha
        self.led.register_launch(row, aid, rsha, aid + "_L", sha(aid.encode()), rulings)
        s1 = aid + "_r1"
        if outcome == "paused":
            self.led.stage1(row, aid, {"status": "NOT_STARTED_PAUSED", "readback_entry": s1, "summary_sha256": "a" * 64},
                            s1, sha(s1.encode()), rulings)
            return
        folder1, folder2, e1 = self.entries / s1, self.entries / (aid + "_e1"), aid + "_e1"
        if outcome == "pass":
            completion_raw = canonical({
                "schema": v4.COMPLETION_SCHEMA, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                "parent_supervision": "SUCCESS", "child_exit_code": 0, "attempt_id": aid, "request_sha256": rsha,
                "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "freeze_sha256": "3" * 64,
                "checkpoint_sha256": a8.CKPT, "provenance_sha256": sha(run.prov_raw)})
            E.write_new(E.completion_path(folder1, rid), completion_raw)
            status1, status2, returned = "COMPLETE", "COMPLETE_ACCEPTED", run.complete_returned()
            ckpt = {"present": True, "bytes": 1234, "sha256": a8.CKPT}
            completion_sha = sha(completion_raw)
            failure, gate = None, art.gate_projection(run.prov_raw, run.spec, a8.PREREG, run.attempt, run.codec)
        else:
            record = tv1.failure_record(run, outcome)
            status1, status2, returned = "FAILED", "FAILED_ACCEPTED", run.trainer_returned(record)
            ckpt = {"present": False, "bytes": None, "sha256": None}
            completion_sha, gate = None, None
            failure = art.failure_projection(run.record_raw(record), run.spec, a8.PREREG, run.attempt, run.codec)
        s1_summary = {"schema": E.SCHEMA_STAGE1, "entry": s1, "batch_entry": aid, "plan_sha256": fx.PLAN_SHA,
                      "batch_status": "ALL_RUNS_ENDED",
                      "runs": {rid: {"attempt_id": aid, "request_sha256": rsha, "status": status1,
                                     "not_started_cause": None, "checkpoint": ckpt, "prefix_names": [],
                                     "completion_sha256": completion_sha, "pins": {}}}}
        s1_sha = E.write_new(folder1 / E.STAGE1_NAME, E.dumps(s1_summary))
        self.led.stage1(row, aid, {"status": status1, "readback_entry": s1, "summary_sha256": s1_sha}, s1,
                        sha(s1.encode()), rulings)
        for rel, raw in returned.items():
            E.write_new(E.returned_path(folder2, rid, rel), raw)
        s2_summary = {"schema": E.SCHEMA_EVIDENCE, "entry": e1, "stage1_entry": s1, "plan_sha256": fx.PLAN_SHA,
                      "reread": False,
                      "runs": {rid: {"attempt_id": aid, "request_sha256": rsha, "status": status2, "reason": None,
                                     "returned": {rel: sha(raw) for rel, raw in sorted(returned.items())}}}}
        s2_sha = E.write_new(folder2 / E.EVIDENCE_NAME, E.dumps(s2_summary))
        self.led.stage2(row, aid, status2, e1, s2_sha, sha(e1.encode()), failure=failure, gate_inputs=gate,
                        rulings=rulings)

    def produce(self, tag="u_inputs"):
        return B.build([str(self.prep)], str(self.ledger_root), str(self.entries), str(self.rulings_path),
                       str(self.root / tag))

    def compute(self, inputs, tag):
        output, raw, report = v4.compute(str(self.root / "snap_a.json"), str(inputs))
        out, rep = self.root / (tag + "_output.json"), self.root / (tag + "_report.json")
        out.write_bytes(raw)
        rep.write_bytes(v4.canonical(report))
        return output, out, rep


class Producer(unittest.TestCase):
    def setUp(self):
        tv1.patches(self)

    def run_world(self, outcome):
        w = World2(self, outcome)
        inputs, digest, rows = w.produce()
        bundle = json.loads(Path(inputs).read_bytes())
        hist = json.loads(Path(bundle["histories"]["path"]).read_bytes())
        for rid, row in w.rows.items():  # the producer's histories are the authoritative ledger's
            self.assertEqual(canonical(hist[rid]), canonical(w.led.state(row, w.rulings.get(rid))[0]))
        rulings = json.loads(Path(bundle["rulings"]["path"]).read_bytes())
        self.assertEqual(canonical(rulings[OUT1][O["attempt_id"]]), canonical(fx.extension()))
        self.assertEqual(sorted(rows), sorted(w.rows))
        check, _ = uv2.view(str(inputs), str(w.ledger_root), str(w.entries), str(w.root / "view"))
        output, out, rep = w.compute(w.root / "view" / "INPUTS.json", "u")
        binding_path = w.root / "binding.json"
        uv2.bind(str(check), str(w.root / "snap_a.json"), str(out), str(rep), str(binding_path))
        binding = json.loads(binding_path.read_bytes())
        self.assertEqual(binding["schema"], uv2.BINDING_SCHEMA)
        self.assertEqual(json.loads(Path(check).read_bytes())["schema"], uv2.CHECK_SCHEMA)
        return w, output, binding, check, out, rep

    def test_numeric_u(self):
        w, output, binding, check, out, rep = self.run_world("pass")
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        self.assertEqual((binding["status"], binding["U"]), ("U_SELECTED_H", 19200))
        self.assertEqual(output["calibration_arm"][OUT1]["last_attempt_id"], "s2_k2_ucal_out_1001")
        RESULTS["1_producer_numeric_u"] = {"U": binding["U"], "evidence_rows": 6, "check_schema": uv2.CHECK_SCHEMA}

    def test_bound_stop(self):
        w, output, binding, check, out, rep = self.run_world("timelimit")
        arm = output["calibration_arm"][OUT1]
        self.assertEqual((output["status"], output["U"], arm["cause"]), ("STOPPED_REPORT", None, "TIME_LIMIT"))
        self.assertEqual((binding["status"], binding["U"]), ("STOPPED_REPORT", None))
        RESULTS["1_producer_bound_stop"] = "%s %s; U None" % (arm["class"], arm["cause"])


class Metadata(unittest.TestCase):
    def setUp(self):
        tv1.patches(self)

    def test_check_field_mutations(self):
        table = {}
        w = World2(self, "pass")
        inputs, _, _ = w.produce()
        check2, _ = uv2.view(str(inputs), str(w.ledger_root), str(w.entries), str(w.root / "view2"))
        _, out, rep = w.compute(w.root / "view2" / "INPUTS.json", "u2")
        check1, _ = uv1.view(str(inputs), str(w.ledger_root), str(w.entries), str(w.root / "view1"))
        _, out1, rep1 = w.compute(w.root / "view1" / "INPUTS.json", "u1")

        def mutated(check_path, tag, change):
            record = json.loads(Path(check_path).read_bytes())
            change(record)
            path = w.root / ("check_%s.json" % tag)
            path.write_bytes(canonical(record))
            return path
        # the gap: v1 accepts an altered amendment field; v2 refuses it
        bad1 = mutated(check1, "v1_amend", lambda r: r.update(amendment_excerpt_sha256="9" * 64))
        uv1.bind(str(bad1), str(w.root / "snap_a.json"), str(out1), str(rep1), str(w.root / "b_v1_amend.json"))
        table["v1_accepts_altered_amendment"] = True
        cases = {"amendment_excerpt_sha256": lambda r: r.update(amendment_excerpt_sha256="9" * 64),
                 "extension_record_sha256": lambda r: r.update(extension_record_sha256="8" * 64),
                 "ledger_histories_sha256": lambda r: r.update(ledger_histories_sha256="7" * 64),
                 "removed_attempt": lambda r: r["removed"].update(attempt_id="s2_k2_ucal_out_1001"),
                 "schema_v1": lambda r: r.update(schema=uv1.CHECK_SCHEMA),
                 "view_pin": lambda r: r["view"]["histories.json"].update(sha256="6" * 64)}
        for name, change in cases.items():
            bad = mutated(check2, name, change)
            with self.assertRaises(ValueError, msg=name) as caught:
                uv2.bind(str(bad), str(w.root / "snap_a.json"), str(out), str(rep), str(w.root / ("b_%s.json" % name)))
            self.assertFalse((w.root / ("b_%s.json" % name)).exists())
            table[name] = str(caught.exception)[:90]
        uv2.bind(str(check2), str(w.root / "snap_a.json"), str(out), str(rep), str(w.root / "b_ok.json"))
        table["genuine_check_binds"] = True
        RESULTS["2_metadata"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
