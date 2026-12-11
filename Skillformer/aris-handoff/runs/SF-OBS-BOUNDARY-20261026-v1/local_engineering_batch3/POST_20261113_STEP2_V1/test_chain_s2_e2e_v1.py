# -*- coding: utf-8 -*-
"""Design test 8 (PACKAGE2_DESIGN_ADDENDUM_V2 section 6; carry-forward item 3): from synthetic producer outputs through
the REAL chain pieces to the U input bundle and compute_u_v4 (server, CPU, POSIX). Suite `chain1`.

The six calibration runs are test_artifacts8_v1.Run outputs (the producer that follows the real writers' byte
contracts; its checkpoint SHA is set to the SHA of the bytes written as checkpoint.pt). They are written into a test
task root a4_s2t_<pid> under WORK (removed after). Then, unpatched:
- supervisor v16 finish_batch classifies every run from its own files (COMPLETE / FAILED), pins every product and
  recorder file, observes the checkpoint (present or absent) and the prefix listing, and checks batch_status;
- remote v17 batch_evidence returns the stage-1 set (completion receipts) bound to those pins;
- accept v16 accept_runs / stage1_summary / stage1_completions build the stage-1 entry; the attempt ledger records
  stage1 per run (register_plan, register_launch, stage1);
- remote v17 evidence_readback (C7) returns exactly the requested RETURNED_PATHS files equal to their pins;
- accept_evidence_v1 verify_wire / write_entry judge them with artifacts v8; the ledger records stage2;
- build_u_inputs_v1 assembles the bundle from those files alone; compute_u_v4 runs its 2H arm on it.
Declared patches: common v25 task_config (the spec/requests of this synthetic batch; the real one re-runs prepare, as in
prep1 and the walk) and transport_seconds; compute_u_v4's H arm and pins as in test_compute_u_v4_v1.
Covered: all six completed -> U = 19,200; one genuine NUMERIC failure with checkpoint.pt absent -> STOPPED_REPORT with
the verified class; a provenance changed on the server after stage 1 -> the C7 read refuses (pin mismatch); a request
for checkpoint.pt -> refused (not in RETURNED_PATHS).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = HERE.parent
sys.path[:0] = [str(HERE / "CHAIN_S2"), str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v25 as c  # noqa: E402  (first: the 241 wire wins)
import test_artifacts8_v1 as a8  # noqa: E402

CKPT_BYTES = b"synthetic checkpoint bytes for the chain test\n"
a8.CKPT = hashlib.sha256(CKPT_BYTES).hexdigest()  # before any Run is built: provenance binds this SHA
a8.Run.curve.__defaults__ = (a8.CKPT,)  # the curve default was bound to the old constant at definition

import a4_detached_accept_v16 as accept  # noqa: E402
import a4_detached_remote_v17 as remote  # noqa: E402
import a4_detached_supervisor_v16 as sup  # noqa: E402
import accept_evidence_v1 as acc_e  # noqa: E402
import attempt_ledger_v1 as L  # noqa: E402
import build_u_inputs_v1 as B  # noqa: E402
import compute_u_v4 as v4  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_compute_u_v4_v1 as tu  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
FREEZE = "3" * 64


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


class Batch:
    def __init__(self, test, numeric=None):
        self.root = Path(c.WORK) / ("a4_s2t_%d_%d" % (os.getpid(), int(time.time() * 1000) % 100000))
        self.root.mkdir()
        test.addCleanup(shutil.rmtree, self.root, True)
        self.local = Path(c.WORK) / "selftests" / ("s2t_local_%d_%d" % (os.getpid(), int(time.time() * 1000) % 100000))
        self.local.mkdir(parents=True)
        test.addCleanup(shutil.rmtree, self.local, True)
        rows = tu.rows()
        plan = {"schema": er.PLAN_SCHEMA_UCAL, "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "purpose": "u_calibration_2h", "candidate": "Q",
                "amendment_excerpt": {"path": str(tu.EXCERPT_FILE), "sha256": v4.EXCERPT_SHA256},
                "rows": list(rows.values())}
        self.plan_raw = canonical(plan)
        self.plan_sha = sha(self.plan_raw)
        self.prep = self.local / "prep"
        put(self.prep / "plan" / "ucal_plan.json", self.plan_raw)
        put(self.prep / "PREPARE_MANIFEST.json", canonical({"plan_sha256": self.plan_sha,
                                                            "files": {"plan/ucal_plan.json": self.plan_sha}}))
        self.requests, spec_runs, sched = {}, [], {}
        self.rows = rows
        for rid, row in sorted(rows.items()):
            run = tu.cal_run(rid)
            request = {"attempt_id": run.attempt, "e_run_id": rid,
                       "e_plan": {"path": "/x/ucal_plan.json", "sha256": self.plan_sha}, "training": run.spec,
                       "codec": run.codec, "limits": {"gpu_memory_cap_mib": 8192, "seconds": 16200,
                                                      "output_bytes": c.RUN_OUTPUT_BYTES},
                       "preregistration_sha256": a8.PREREG}
            raw = canonical(request)
            self.requests[rid] = request
            put(self.root / ("request_%s.json" % rid), raw)
            put(self.prep / "local" / "requests_by_sha" / (sha(raw) + ".json"), raw)
            out = self.root / "runs" / rid / "training"
            spec_runs.append({"run_id": rid, "output_dir": str(out),
                              "request": {"path": str(self.root / ("request_%s.json" % rid)), "sha256": sha(raw)},
                              "policy": {"path": str(self.root / ("policy_%s.json" % rid)), "sha256": "0" * 64}})
            run_root = self.root / "runs" / rid
            if rid == numeric:
                record = a8.TrainerFailures.in_loop(None, run, "nonfinite_gradient_element")
                files = run.trainer_returned(record)
                status = "NUMERIC_FAILURE"
            else:
                files = run.complete_returned()
                put(run_root / "training" / "checkpoint.pt", CKPT_BYTES)
                completion = {"schema": "skillformer_training_completion_v3", "contract_id": c.CONTRACT,
                              "status": "ACCEPTED_BY_PARENT_SUPERVISOR", "parent_supervision": "SUCCESS",
                              "child_exit_code": 0, "attempt_id": run.attempt, "request_sha256": sha(raw),
                              "freeze_sha256": FREEZE, "checkpoint_sha256": a8.CKPT,
                              "provenance_sha256": sha(run.prov_raw)}
                put(run_root / "training" / "completion.json", canonical(completion))
                status = "CHILD_EXIT0"
            for rel, data in files.items():
                put(run_root / rel, data)
            sched[rid] = {"status": status, "admissions": [{"admission": 1, "exit_code": 0}],
                          "not_started_cause": None, "attempt_id": run.attempt}
        files = {"plan/ucal_plan.json": self.plan_sha}  # round 1 B5: the manifest lists every request, as prepare does
        for path in sorted((self.prep / "local" / "requests_by_sha").glob("*.json")):
            files["local/requests_by_sha/" + path.name] = path.stem
        (self.prep / "PREPARE_MANIFEST.json").write_bytes(canonical({"plan_sha256": self.plan_sha, "files": files}))
        self.spec = {"runs": spec_runs, "batch_output_dir": str(self.root / "batch"),
                     "shared": {"freeze": {"path": "/x/role_freeze.json", "sha256": FREEZE}}}
        put(self.root / "task_spec.json", json.dumps(self.spec).encode())
        batch_status = "PAUSED_AFTER_FAILURE" if numeric else "ALL_RUNS_ENDED"
        summary = {"schema": "skillformer_stage2_batch_result_v2", "batch_status": batch_status, "runs": sched,
                   "pause": None if not numeric else {"run_id": numeric, "status": "NUMERIC_FAILURE"}}
        put(self.root / "batch" / "batch_result.json", json.dumps(summary).encode())
        put(self.root / "batch" / "batch_state.json", json.dumps(summary).encode())
        put(self.root / "stdout.bin", json.dumps({"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": batch_status,
                                                  "runs": {k: v["status"] for k, v in sched.items()}}).encode())
        put(self.root / "stderr.bin", b"")
        self.entry = self.root.name
        self.target_plan = {"entry": self.entry, "remote_root": str(self.root),
                            "payload": {"files": {"request_%s.json" % r: {"sha256": sha(canonical(q))}
                                                  for r, q in self.requests.items()}}}

    def fake_task_config(self, plan, ready=True):
        return self.spec, self.requests, {r: {"expires_at": "2026-12-01T00:00:00+00:00"} for r in self.requests}


class ChainE2E(unittest.TestCase):
    def run_chain(self, numeric=None, tamper=False):
        b = Batch(self, numeric)
        with patch.object(c, "task_config", b.fake_task_config), patch.object(c, "transport_seconds", lambda p: 3600):
            result = {"child_exit": 0}
            self.assertEqual(sup.finish_batch(b.root, {}, result), "COMPLETE")
            details = result["details"]
            terminal = {"task": {"status": "BATCH_TERMINAL", "details": details}}
            deadline = time.monotonic() + 600
            evidence = remote.batch_evidence(b.root, b.spec, terminal, deadline)
            rows, saved, _ = accept.accept_runs({"run_evidence": evidence}, b.target_plan, terminal)
            verified = {"outcome": "COMPLETE", "runs": rows, "batch_status": details["batch_status"]}
            record = b.local / "rb_record"
            for name, raw in saved.items():
                put(record / "RETURNED" / name, raw)
            entries, ledger_root = b.local / "entries", b.local / "ledger"
            s1_name = b.entry + "_r1"
            summary = accept.stage1_summary(verified, b.target_plan, s1_name)
            s1_sha = E.write_new(entries / s1_name / E.STAGE1_NAME, E.dumps(summary))
            for rid, raw in accept.stage1_completions(record, verified).items():
                E.write_new(E.completion_path(entries / s1_name, rid), raw)
            led = L.Ledger(ledger_root, er.PLAN_SCHEMA_UCAL, b.plan_sha, er.CALIBRATION_SEGMENT,
                           er.CALIBRATION_ATTENTION, None)
            for rid, row in b.rows.items():
                q = b.requests[rid]
                led.register_plan(row)
                led.register_launch(row, q["attempt_id"], sha(canonical(q)), b.entry, "d" * 64)
                led.stage1(row, q["attempt_id"], {"status": summary["runs"][rid]["status"], "readback_entry": s1_name,
                                                  "summary_sha256": s1_sha}, s1_name, s1_sha)
            if tamper:
                rid = sorted(b.rows)[0]
                path = b.root / "runs" / rid / art.PROVENANCE_PATH
                path.write_bytes(path.read_bytes() + b" ")
            want = {rid: {p: {"size_bytes": v["bytes"], "sha256": v["sha256"]} for p, v in r["pins"].items()
                          if p in art.RETURNED_PATHS} for rid, r in summary["runs"].items()}
            launch = {"schema": remote.LAUNCH_SCHEMA, "entry": b.entry, "plan_sha256": "a" * 64, "marker": b.entry + ":1:x",
                      "attempt": 1, "remote_root": str(b.root), "stage": remote.BATCH}
            body = canonical({"task": {"status": "BATCH_TERMINAL", "details": details}})
            state = {"entry": b.entry, "plan_sha256": "a" * 64, "marker": b.entry + ":1:x", "attempt": 1,
                     "status": "COMPLETE", "result_sha256": sha(body)}
            put(b.root / "launch.json", canonical(launch))
            put(b.root / "state.json", canonical(state))
            put(b.root / "result.json", body)
            target = {"entry": b.entry, "plan_sha256": "a" * 64, "remote_root": str(b.root), "marker": b.entry + ":1:x"}
            config = {"target": target, "launch_sha256": sha(canonical(launch)), "task_return_bytes": 64 << 20,
                      "terminal_sha256": sha(body), "evidence_files": {r: sorted(p) for r, p in want.items()},
                      "return_bytes": 1536 << 20}
            if tamper:
                with self.assertRaises(ValueError):
                    remote.evidence_readback(config, deadline)
                return None
            with self.assertRaises(ValueError):  # checkpoint.pt is never returned
                remote.evidence_readback(dict(config, evidence_files={sorted(b.rows)[0]: ["training/checkpoint.pt"]}),
                                         deadline)
            response = remote.evidence_readback(config, deadline)
            e_name = b.entry + "_e1"
            plan = {"entry": e_name, "action": "task-evidence-readback", "limits": {},
                    "payload": {"stage1_entry": s1_name, "terminal_sha256": sha(body),
                                "launch_sha256": sha(canonical(launch)), "evidence_files": want}}
            wire = canonical(dict({"schema": remote.WIRE_SCHEMA, "entry": e_name, "action": "task-evidence-readback",
                                   "plan_sha256": "b" * 64, "target": target, "started_at_utc": "2026-11-14T10:00:00+00:00",
                                   "finished_at_utc": "2026-11-14T10:00:05+00:00"}, **response))
            outcome, artifacts = acc_e.verify_wire(wire, plan, "b" * 64, target, b.target_plan, 0)
            e_record = b.local / "ev_record"
            for name, raw in artifacts.items():
                put(e_record / "RETURNED" / name, raw)
            written = acc_e.write_entry(outcome, plan, b.target_plan, e_name, entries, e_record, False)
            for rid, row in b.rows.items():
                item = written["runs"][rid]
                led.stage2(row, b.requests[rid]["attempt_id"], item["status"], e_name, written["summary_sha256"],
                           "f" * 64, failure=item["failure"], gate_inputs=item["gate_inputs"])
            path, digest, evidence_rows = B.build(b.prep, ledger_root, entries, None, b.local / "u_inputs")
            return {"details": details, "written": written, "inputs": path, "rows": evidence_rows,
                    "summary": summary}

    def test_all_complete_to_u(self):
        got = self.run_chain()
        self.assertEqual(got["details"]["batch_status"], "ALL_RUNS_ENDED")
        self.assertTrue(all(r["checkpoint"]["present"] and r["checkpoint"]["sha256"] == a8.CKPT
                            for r in got["summary"]["runs"].values()))
        self.assertTrue(all(v["status"] == "COMPLETE_ACCEPTED" for v in got["written"]["runs"].values()))
        output, _, _ = tu.compute(tu.Holder(got["inputs"]) if hasattr(tu, "Holder") else Holder(got["inputs"]), m_h=2.51)
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        RESULTS["all_complete"] = {"U": output["U"], "evidence_rows": len(got["rows"])}

    def test_numeric_failure_checkpoint_absent(self):
        first = sorted(tu.rows())[0]
        got = self.run_chain(numeric=first)
        self.assertEqual(got["details"]["batch_status"], "PAUSED_AFTER_FAILURE")
        s1 = got["summary"]["runs"][first]
        self.assertEqual((s1["status"], s1["checkpoint"]), ("FAILED", {"present": False, "bytes": None, "sha256": None}))
        self.assertEqual(got["written"]["runs"][first]["status"], "FAILED_ACCEPTED")
        output, _, _ = tu.compute(Holder(got["inputs"]))
        row = output["calibration_arm"][first]
        self.assertEqual((output["status"], row["cause"], row["verified"]), ("STOPPED_REPORT", "NUMERIC", "FAILED"))
        RESULTS["numeric"] = {"status": output["status"], "cause": row["cause"]}

    def test_tampered_provenance_refused(self):
        self.assertIsNone(self.run_chain(tamper=True))
        RESULTS["tampered"] = "C7 read refused"


class Holder:
    def __init__(self, path):
        self.path = path


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("CHAIN1_RESULTS " + json.dumps(RESULTS, sort_keys=True))
    sys.exit(0 if result.wasSuccessful() else 1)
