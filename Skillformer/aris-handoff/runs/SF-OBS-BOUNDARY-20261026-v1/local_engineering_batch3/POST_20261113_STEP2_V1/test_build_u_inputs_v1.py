# -*- coding: utf-8 -*-
"""build_u_inputs_v1 (package 2a, design V2 section 3.8) into the approved compute_u_v4 (server, CPU). Suite `ubuild1`.

The evidence is produced by test_artifacts8_v1.Run (the producer that follows the real writers' byte contracts); the
stage-1 and evidence entries are written in the step2_entries_v1 layout and every history only through
attempt_ledger_v1 (register_plan, register_launch, stage1, stage2). The builder then assembles the bundle from those
files alone and compute_u_v4 (its H arm replaced by six synthetic accepted runs, as in test_compute_u_v4_v1) runs on it.
The end-to-end test through the real accept v16 / C7 acceptor (design test 8) follows with those modules.

Covered:
- all six rows completed: U = 19,200 through compute_u_v4; the bundle has exactly the six evidence rows;
- one FAILED (genuine NUMERIC, checkpoint observed absent) row: STOPPED_REPORT with the verified class;
- one row with a reread (first evidence entry incomplete, second accepted): the bundle uses the reread entry;
- one row only stage-1 COMPLETE (stage 2 pending): no evidence row for it, compute_u_v4 refuses (pending);
- refused by the builder: a missing checkpoint observation (a hand-edited summary no longer matches the ledger's SHA),
  a completion file whose bytes differ, a returned file whose bytes differ, a pending launch, an existing out folder.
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
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402,F401

import attempt_ledger_v1 as L  # noqa: E402
import build_u_inputs_v1 as B  # noqa: E402
import compute_u_v4 as v4  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402
import test_compute_u_v4_v1 as tu  # noqa: E402  (helpers only)
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class Pipe:
    """mode per run: pass | numeric | reread | pending."""

    def __init__(self, test, modes=None):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        modes = modes or {}
        rows = tu.rows()
        plan = {"schema": er.PLAN_SCHEMA_UCAL, "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "purpose": "u_calibration_2h", "candidate": "Q",
                "amendment_excerpt": {"path": str(tu.EXCERPT_FILE), "sha256": v4.EXCERPT_SHA256},
                "rows": list(rows.values())}
        plan_raw = canonical(plan)
        self.plan_sha = sha(plan_raw)
        self.prep = self.root / "prep"
        (self.prep / "plan").mkdir(parents=True)
        (self.prep / "local" / "requests_by_sha").mkdir(parents=True)
        (self.prep / "plan" / "ucal_plan.json").write_bytes(plan_raw)
        (self.prep / "PREPARE_MANIFEST.json").write_bytes(canonical(
            {"plan_sha256": self.plan_sha, "files": {"plan/ucal_plan.json": self.plan_sha}}))
        self.entries = self.root / "entries"
        self.led = L.Ledger(self.root / "ledger", er.PLAN_SCHEMA_UCAL, self.plan_sha, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        s1_runs, completions, evidence, rereads = {}, {}, {}, {}
        self.attempts = {}
        for run_id, row in sorted(rows.items()):
            mode = modes.get(run_id, "pass")
            run = tu.cal_run(run_id)
            self.led.register_plan(row)
            request = {"attempt_id": run.attempt, "e_run_id": run_id,
                       "e_plan": {"path": "/x/ucal_plan.json", "sha256": self.plan_sha},
                       "training": run.spec, "codec": run.codec}
            request_raw = canonical(request)
            rsha = sha(request_raw)
            (self.prep / "local" / "requests_by_sha" / (rsha + ".json")).write_bytes(request_raw)
            self.led.register_launch(row, run.attempt, rsha, "launch_b1", "d" * 64)
            self.attempts[run_id] = (row, run.attempt, rsha)
            if mode == "numeric":
                record = a8.TrainerFailures.in_loop(None, run, "nonfinite_gradient_element")
                returned = run.trainer_returned(record)
                status1, ckpt, completion = "FAILED", {"present": False, "bytes": None, "sha256": None}, None
                failure = art.failure_projection(run.record_raw(record), run.spec, a8.PREREG, run.attempt, run.codec)
                gate = None
                status2 = "FAILED_ACCEPTED"
            else:
                returned = run.complete_returned()
                completion = canonical({"schema": v4.COMPLETION_SCHEMA, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                                        "parent_supervision": "SUCCESS", "child_exit_code": 0,
                                        "attempt_id": run.attempt, "request_sha256": rsha,
                                        "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "freeze_sha256": "3" * 64,
                                        "checkpoint_sha256": a8.CKPT, "provenance_sha256": sha(run.prov_raw)})
                status1, ckpt = "COMPLETE", {"present": True, "bytes": 1234, "sha256": a8.CKPT}
                failure = None
                gate = art.gate_projection(run.prov_raw, run.spec, a8.PREREG, run.attempt, run.codec)
                status2 = "COMPLETE_ACCEPTED"
            s1_runs[run_id] = {"attempt_id": run.attempt, "request_sha256": rsha, "status": status1,
                               "not_started_cause": None, "checkpoint": ckpt, "prefix_names": None,
                               "completion_sha256": None if completion is None else sha(completion), "pins": {}}
            if completion is not None:
                completions[run_id] = completion
            if mode != "pending":
                evidence[run_id] = (run.attempt, rsha, status2, returned, failure, gate)
            if mode == "reread":
                rereads[run_id] = True
        files = {"plan/ucal_plan.json": self.plan_sha}  # round 1 B5: the manifest lists every request, as prepare does
        for path in sorted((self.prep / "local" / "requests_by_sha").glob("*.json")):
            files["local/requests_by_sha/" + path.name] = path.stem
        (self.prep / "PREPARE_MANIFEST.json").write_bytes(canonical({"plan_sha256": self.plan_sha, "files": files}))
        s1 = {"schema": E.SCHEMA_STAGE1, "entry": "rb_b1", "batch_entry": "s2_ucal_b1", "plan_sha256": self.plan_sha,
              "batch_status": "ALL_RUNS_ENDED", "runs": s1_runs}
        s1_dir = self.entries / "rb_b1"
        s1_sha = E.write_new(s1_dir / E.STAGE1_NAME, canonical(s1))
        for run_id, raw in completions.items():
            E.write_new(E.completion_path(s1_dir, run_id), raw)
        for run_id, (row, aid, rsha) in self.attempts.items():
            self.led.stage1(row, aid, {"status": s1_runs[run_id]["status"], "readback_entry": "rb_b1",
                                       "summary_sha256": s1_sha}, "rb_b1", "e" * 64)
        if rereads:  # first evidence read: incomplete for the reread rows
            first = {run_id: (aid, rsha) for run_id, (aid, rsha, *_rest) in evidence.items() if run_id in rereads}
            self._evidence("ev_b1_1", {r: (a, s, "EVIDENCE_INCOMPLETE", {}, None, None) for r, (a, s) in first.items()},
                           False)
            self._evidence("ev_b1_2", {r: evidence[r] for r in first}, True)
            rest = {r: v for r, v in evidence.items() if r not in rereads}
        else:
            rest = evidence
        if rest:
            self._evidence("ev_b1", rest, False)

    def _evidence(self, entry, runs, reread):
        folder = self.entries / entry
        summary_runs = {}
        for run_id, (aid, rsha, status, returned, failure, gate) in runs.items():
            summary_runs[run_id] = {"attempt_id": aid, "request_sha256": rsha, "status": status, "reason": None,
                                    "returned": {p: sha(raw) for p, raw in returned.items()}}
            for rel, raw in returned.items():
                E.write_new(E.returned_path(folder, run_id, rel), raw)
        summary = {"schema": E.SCHEMA_EVIDENCE, "entry": entry, "stage1_entry": "rb_b1", "plan_sha256": self.plan_sha,
                   "reread": reread, "runs": summary_runs}
        s_sha = E.write_new(folder / E.EVIDENCE_NAME, canonical(summary))
        for run_id, (aid, rsha, status, returned, failure, gate) in runs.items():
            row = self.attempts[run_id][0]
            self.led.stage2(row, aid, status, entry, s_sha, "f" * 64, failure=failure, gate_inputs=gate)

    def build(self, name="out"):
        return B.build(self.prep, self.root / "ledger", self.entries, None, self.root / name)


class Holder:
    def __init__(self, path):
        self.path = path


class Build(unittest.TestCase):
    def test_all_pass_reaches_u(self):
        pipe = Pipe(self)
        path, digest, rows = pipe.build()
        self.assertEqual(len(rows), 6)
        bundle = json.loads(path.read_bytes())
        self.assertEqual(bundle["schema"], v4.INPUTS_SCHEMA)
        output, raw, _ = tu.compute(Holder(path), m_h=2.51)
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        self.assertTrue(all(r["verified"] == "COMPLETE" for r in output["calibration_arm"].values()))
        RESULTS["all_pass"] = {"U": output["U"], "bundle_sha256": digest}

    def test_numeric_failure_absent_checkpoint(self):
        first = sorted(tu.rows())[0]
        pipe = Pipe(self, {first: "numeric"})
        path, _, rows = pipe.build()
        self.assertIsNone(json.loads(path.read_bytes())["runs"][first]["completion"])
        self.assertIsNone(json.loads(path.read_bytes())["runs"][first]["observed_checkpoint_sha256"])
        output, _, _ = tu.compute(Holder(path))
        row = output["calibration_arm"][first]
        self.assertEqual((output["status"], row["cause"], row["verified"]), ("STOPPED_REPORT", "NUMERIC", "FAILED"))
        RESULTS["numeric"] = {"status": output["status"], "cause": row["cause"]}

    def test_reread_uses_second_entry(self):
        first = sorted(tu.rows())[0]
        pipe = Pipe(self, {first: "reread"})
        path, _, _ = pipe.build()
        returned = json.loads(path.read_bytes())["runs"][first]["returned"]
        self.assertTrue(all("/ev_b1_2/" in pin["path"].replace("\\", "/") for pin in returned.values()))
        output, _, _ = tu.compute(Holder(path), m_h=2.51)
        self.assertEqual(output["U"], 19200)
        RESULTS["reread"] = "second entry used; U 19200"

    def test_pending_stage2(self):
        first = sorted(tu.rows())[0]
        pipe = Pipe(self, {first: "pending"})
        path, _, rows = pipe.build()
        self.assertNotIn(first, rows)
        with self.assertRaises(v4.URuleError):
            tu.compute(Holder(path), m_h=2.51)
        RESULTS["pending"] = "no evidence row; compute_u_v4 refuses"

    def test_refusals(self):
        out = {}
        pipe = Pipe(self)
        first = sorted(tu.rows())[0]
        # a completion file whose bytes differ from the recorded SHA
        cpath = E.completion_path(pipe.entries / "rb_b1", first)
        good = cpath.read_bytes()
        cpath.write_bytes(good + b" ")
        with self.assertRaises(E.EntryError):
            pipe.build("o1")
        cpath.write_bytes(good)
        out["completion_bytes"] = "refused"
        # a returned file whose bytes differ
        rel = art.PROVENANCE_PATH
        rpath = E.returned_path(pipe.entries / "ev_b1", first, rel)
        rgood = rpath.read_bytes()
        rpath.write_bytes(rgood[:-1])
        with self.assertRaises(E.EntryError):
            pipe.build("o2")
        rpath.write_bytes(rgood)
        out["returned_bytes"] = "refused"
        # a hand-edited stage-1 summary (observation removed): no longer the ledger's summary
        spath = pipe.entries / "rb_b1" / E.STAGE1_NAME
        sgood = spath.read_bytes()
        summary = json.loads(sgood)
        summary["runs"][first]["checkpoint"] = None
        spath.write_bytes(canonical(summary))
        with self.assertRaises((B.BuildError, E.EntryError)):
            pipe.build("o3")
        spath.write_bytes(sgood)
        out["observation_removed"] = "refused"
        # existing out folder
        (pipe.root / "o4").mkdir()
        with self.assertRaises(B.BuildError):
            pipe.build("o4")
        out["existing_out"] = "refused"
        RESULTS["refusals"] = out

    def test_pending_launch(self):
        # a second ledger where one row only has a pending launch (no stage-1 outcome yet)
        tmp = Pipe(self)
        row, aid, rsha = tmp.attempts[sorted(tu.rows())[1]]
        led2 = L.Ledger(tmp.root / "ledger2", er.PLAN_SCHEMA_UCAL, tmp.plan_sha, er.CALIBRATION_SEGMENT,
                        er.CALIBRATION_ATTENTION, None)
        for r in tu.rows().values():
            led2.register_plan(r)
        led2.register_launch(row, aid, rsha, "launch_b1", "d" * 64)
        with self.assertRaises(B.BuildError):
            B.build(tmp.prep, tmp.root / "ledger2", tmp.entries, None, tmp.root / "o5")
        RESULTS["pending_launch"] = "refused"


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("UBUILD1_RESULTS " + json.dumps(RESULTS, sort_keys=True))
    sys.exit(0 if result.wasSuccessful() else 1)
