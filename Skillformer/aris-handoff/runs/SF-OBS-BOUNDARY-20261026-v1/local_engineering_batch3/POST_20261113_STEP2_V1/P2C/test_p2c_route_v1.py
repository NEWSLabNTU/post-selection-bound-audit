# -*- coding: utf-8 -*-
"""Package 2c E-nf route through chain s2n (server, CPU, POSIX). Suite `life2c`. PACKAGE2C_ENF_DESIGN_V3.md section 7
tests 5, 7, 8b and the chain interfaces; modelled on life2b (same declared patches).

Frozen (class Chain): the REAL prepare_enf_v1, bindings_s2_v3 and common v27 (task_config re-running prepare from the
frozen snapshot {targets, lock}, check_ledger_admission, plan_rows, dependencies, required_scopes, action_kind).
Declared patches: the bundle composition (covered by the local walk) and the template-launch location (a byte-identical
copy, SHA-checked). The fixture's work root is the real WORK path but nothing is written there (write_files False).
- C1: the generated E-nf launch plan validates; attempt s2n_k1_enf; admission returns None; the plan folder upload
  and evidence readbacks are refused; a tampered targets pin is refused; a retry entry b2 carries s2n_k2_enf; after
  the ledger moves (a retry launch registered on a record row) the frozen launch plan still validates while a live
  prepare is refused (pending launch); dependencies need the plan folder upload PASS and accept the full set.
Route (class Route, test 8b): a World under a temporary work root; per case its own prepare (entry b<k>, attempt
s2n_k<k>_enf) and assembly; the server half in a fresh process with the bundle first on the path: the REAL stage v21
run_scope (enf_gate), the REAL supervise_and_accept_enf with the REAL bounded_call (spawn) running the REAL enf_worker
under p2c_worker_stub_v1.route_worker's declared patches (device cpu, no GPU reservation, V0 = the first 8 records of
the REAL InputSequence); then locally the REAL supervisor v18 finish_batch / classify_enf_run on synthetic scheduler
outputs (stdout.bin, batch_result.json), remote v19 batch_evidence, accept v18 accept_runs, and gate v27 ledger_step
writing ENF_RESULT.json (declared patch: common v27 task_config returns the generated spec / request for this
synthetic task root, as life2b R2).
- R-ok: REPORT_ACCEPTED, the report equal to NONFINITE_V0_REPORT.json, the EVIDENCE_INCOMPLETE_AFTER_REREAD reason kept;
- R-fail: the worker raises: FAILED run, FAILED_ACTION, no receipt;
- R-malformed: a report row removed: the receipt is recorded invalid, FAILED_ACTION (the readback itself passes);
- R-big: a report past 64 KiB: the parent refuses the receipt: FAILED, FAILED_ACTION;
- R-alluneval: every target unevaluable: ALL_UNEVALUABLE (never a clean zero).
- R1: the runner v27 launch and readback payloads boot in the REAL remote command (env -i, python -I, cwd /tmp) with
  only the final remote.run replaced by a stub; every injected module (supervisor v18, remote v19, ...) imports.
"""
from __future__ import annotations

import copy
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
sys.path.insert(0, str(HERE))
import p2c_fixture_v1 as fx  # noqa: E402

B3 = STEP2.parent
sys.path.insert(0, str(STEP2 / "CHAIN_S2N"))
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v27 as c  # noqa: E402
import a4_action_gate_v27 as gate  # noqa: E402
import a4_action_runner_v27 as runner  # noqa: E402
import a4_detached_accept_v18 as accept  # noqa: E402
import a4_detached_remote_v19 as remote  # noqa: E402
import a4_detached_supervisor_v18 as sup  # noqa: E402
import bindings_s2_v3 as bind  # noqa: E402
import p2c_worker_stub_v1 as stub  # noqa: E402
import prepare_enf_v1 as pe  # noqa: E402
from a4_action_wire_v3 import now  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

FIX = STEP2 / "FIXTURES_P2"
RESULTS = {}


def sha(raw):
    return fx.sha(raw)


def jload(path):
    return json.loads(Path(path).read_bytes())


class Chain(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        for patcher in (patch.object(c, "TEMPLATE_LAUNCH", {"path": str(FIX / "TEMPLATE_LAUNCH_qout1001.json"),
                                                            "sha256": c.TEMPLATE_LAUNCH["sha256"]}),
                        patch.object(c, "bundle_files", lambda: {}), patch.object(c, "check_bundle", lambda files: None)):
            patcher.start()
            self.addCleanup(patcher.stop)
        template = c.json_pin(c.TEMPLATE_LAUNCH)  # declared: its task_spec pin names a local path; the copy is SHA-checked
        spec_pin = template["payload"]["files"]["task_spec.json"]
        self.assertEqual(sha((FIX / "task_spec.json").read_bytes()), spec_pin["sha256"])
        template["payload"]["files"]["task_spec.json"] = {"path": str(FIX / "task_spec.json"),
                                                          "sha256": spec_pin["sha256"]}
        patcher = patch.object(c, "template_launch", lambda: copy.deepcopy(template))
        patcher.start()
        self.addCleanup(patcher.stop)
        self.w = fx.World(self.tmp, work=c.WORK, write_files=False)
        self.w.register_qb()
        q2b = sorted(self.w.rows("Q2b"))
        pairs = set(fx.er.low_end_pairs(self.w.index, "Q2b").items())
        flat = {x for p in pairs for x in p}
        self.oom = next(r for r in q2b if r not in flat)
        self.w.settle_default(("Q1c", "Q2b", "Edet_Qb"), {self.oom: "oom"})
        self.records = self.w.records()
        self.plan_dir = self.tmp / "plan_folder"
        self.plan_dir.mkdir()
        (self.plan_dir / "e_plan.json").write_bytes(self.w.plan_raw)
        for item in self.w.sources.values():
            shutil.copyfile(item["local_path"], self.plan_dir / Path(item["server_path"]).name)

    def bindings(self, k, tag=""):
        cfg = self.tmp / ("cfg_%d%s.json" % (k, tag))
        cfg.write_bytes(canonical(self.w.config(k=k, decisions=self.records)))
        folder = self.tmp / ("bind_%d%s" % (k, tag))
        bind.batch(str(cfg), 14400, str(self.plan_dir), folder)
        return folder, jload(folder / "LAUNCH_FINAL.json")

    def test_c1_chain(self):
        folder, launch = self.bindings(1)
        spec, requests, auths = c.task_config(launch)
        self.assertEqual([r["run_id"] for r in spec["runs"]], ["enf"])
        self.assertEqual(c.plan_rows(spec, requests), {"enf": "s2n_k1_enf"})
        self.assertIsNone(c.check_ledger_admission(launch))
        self.assertEqual(launch["limits"]["output_bytes"], c.batch_output_bytes(1))
        self.assertTrue(any("E-nf run" in s for s in c.required_scopes(launch)))
        for name in ("UPLOAD_BUNDLE_FINAL.json", "READBACK_R1_FINAL.json", "READBACK_R2_FINAL.json"):
            c.validate_plan(jload(folder / name))
        self.assertFalse((folder / "UPLOAD_PLAN_FINAL.json").exists())
        up_plan = dict(jload(folder / "UPLOAD_BUNDLE_FINAL.json"), entry=c.PLAN_ENTRY,
                       remote_root=c.path_for(c.WORK, c.PLAN_ENTRY))
        with self.assertRaisesRegex(Exception, "plan folder is batch E's"):
            c.validate_plan(up_plan)
        ev = dict(jload(folder / "READBACK_R1_FINAL.json"), action="task-evidence-readback",
                  entry=launch["entry"] + "_e1")
        with self.assertRaisesRegex(Exception, "stage-1 readbacks only"):
            c.validate_plan(ev)
        tampered = copy.deepcopy(launch)
        bad = self.tmp / "targets_tampered.json"
        bad.write_bytes(Path(launch["payload"]["files"]["targets.json"]["path"]).read_bytes() + b" ")
        tampered["payload"]["files"]["targets.json"] = {"path": str(bad), "sha256": sha(bad.read_bytes())}
        with self.assertRaises(Exception):
            c.task_config(tampered)
        _, launch2 = self.bindings(2)
        self.assertEqual(c.task_config(launch2)[1]["enf"]["attempt_id"], "s2n_k2_enf")
        led = self.w.ledger_for("Q2b")
        row = self.w.rows("Q2b")[self.oom]
        led.register_launch(row, "s2_k2_" + self.oom, self.w.e_request(self.oom, "s2_k2_" + self.oom),
                            self.w.batch, "d" * 64)
        c.task_config(launch)  # the frozen snapshot, not the live ledger
        with self.assertRaisesRegex(pe.PrepareError, "pending launch"):
            pe.build(self.w.config(k=3, decisions=self.records))
        payload = launch["payload"]
        policy = {payload["bundle"]["entry"]: {"status": "PASS", "completed_action": "upload",
                                               "remote_root": payload["bundle"]["root"],
                                               "file_sha256": c.file_shas(payload["bundle"]["files"])}}
        for item in payload["role_stores"].values():
            policy[item["entry"]] = {"status": "PASS", "completed_action": "aggregate",
                                     "role_store": {"manifests": item["manifests"], "root": item["root"]}}
        codec = requests["enf"]["codec"]
        policy[payload["codec_task"]["entry"]] = {
            "status": "PASS", "completed_action": "task", "stage": "codec-1",
            "phase_plan_sha256": c.template_codec_plan_sha(), "request_sha256": codec["producer_request_sha256"],
            "training_evidence_sha256": {"checkpoint.pt": codec["sha256"], "completion.json": codec["completion_sha256"],
                                         "provenance.json": codec["provenance_sha256"]}}
        with self.assertRaisesRegex(Exception, "plan folder upload PASS"):
            c.dependencies(policy, launch)
        policy[c.PLAN_ENTRY] = {"status": "PASS", "completed_action": "upload",
                                "remote_root": c.path_for(c.WORK, c.PLAN_ENTRY),
                                "file_sha256": c.file_shas(payload["plan_folder"]["files"])}
        c.dependencies(policy, launch)
        RESULTS["c1"] = {"attempt": "s2n_k1_enf", "retry_entry": launch2["entry"], "records": len(self.records),
                         "frozen_after_ledger_move": "valid", "live_prepare": "refused (pending launch)"}


class Route(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.tmpdir = tmp
        cls.w = w = fx.World(tmp.name)
        w.register_qb()
        import formal_native_model_v2 as native2
        import formal_native_model_v4 as native4
        import torch
        ns, config = native2.native_types(w.t_request["model_sources"])
        q1c = w.rows("Q1c")
        raw = next(r for r in sorted(q1c) if q1c[r]["head"] == fx.er.R)
        torch.manual_seed(11)
        model = native4.SceneModel(ns, config, q1c[raw]["q"], "raw_waypoint", None, attention="qk_rms")
        buffer = io.BytesIO()
        torch.save(model.state_dict(), buffer)
        w.ckpt[raw] = buffer.getvalue()
        cls.raw = raw
        q2b = sorted(w.rows("Q2b"))
        flat = {x for p in fx.er.low_end_pairs(w.index, "Q2b").items() for x in p}
        cls.incomplete = next(r for r in q2b if r not in flat)
        w.settle_default(("Q1c", "Q2b", "Edet_Qb"), {cls.incomplete: "incomplete1"})
        cls.k = 0

    @classmethod
    def tearDownClass(cls):
        cls.tmpdir.cleanup()

    def case(self, mode):
        Route.k += 1
        w = self.w
        files = w.prepare_subprocess(w.config(k=Route.k), w.tmp / ("prep_%d" % Route.k))
        entry = json.loads(files["PREPARE_MANIFEST.json"])["entry"]
        bundle = w.assemble(files, entry)
        root = w.work / entry
        proc = subprocess.run([sys.executable, "-I", "-B", "-c", stub.ROUTE_SERVER, str(bundle), str(root), mode,
                               str(HERE)], capture_output=True, text=True, timeout=2400)
        self.assertEqual(proc.returncode, 0, proc.stderr[-3000:])
        server = json.loads(proc.stdout.strip().splitlines()[-1])
        expected = {"ok": "COMPLETE", "malformed": "COMPLETE", "alluneval": "COMPLETE", "fail": "FAILED", "big": "FAILED"}
        self.assertEqual(server["status"], expected[mode], json.dumps(server)[:1500])
        spec = json.loads(files["task/task_spec.json"])
        request = json.loads(files["task/request_enf.json"])
        auth = json.loads(files["task/policy_enf.json"])["calibration_pilot"]
        ok = server["status"] == "COMPLETE"
        sched = {"enf": {"status": "CHILD_EXIT0" if ok else "OTHER_FAILURE",
                         "admissions": [{"admission": 1, "exit_code": 0 if ok else 2}], "not_started_cause": None,
                         "attempt_id": request["attempt_id"]}}
        batch_status = "ALL_RUNS_ENDED" if ok else "PAUSED_AFTER_FAILURE"
        summary = {"schema": "skillformer_stage2_batch_result_v3", "batch_status": batch_status, "runs": sched,
                   "pause": None}
        fx.put(root / "batch" / "batch_result.json", json.dumps(summary).encode())
        fx.put(root / "batch" / "batch_state.json", json.dumps(summary).encode())
        fx.put(root / "stdout.bin", json.dumps({"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": batch_status,
                                                "runs": {"enf": sched["enf"]["status"]}}).encode())
        fx.put(root / "stderr.bin", b"")
        result = {"child_exit": 0}
        self.assertEqual(sup.finish_batch(root, {}, result), "COMPLETE")
        details = result["details"]
        terminal = json.loads(canonical({"task": {"status": "BATCH_TERMINAL", "details": details}}))
        evidence = remote.batch_evidence(root, spec, terminal, time.monotonic() + 600)
        target_plan = {"entry": entry, "payload": {"files": {
            "request_enf.json": {"path": str(root / "request_enf.json"), "sha256": spec["runs"][0]["request"]["sha256"]}}}}
        with patch.object(c, "task_config", lambda plan, ready=True: (spec, {"enf": request}, {"enf": auth})):
            rows, saved, _ = accept.accept_runs({"run_evidence": evidence}, target_plan, terminal)
            verified = {"outcome": "COMPLETE", "runs": rows, "batch_status": details["batch_status"]}
            record = w.tmp / ("rec_" + entry)
            for name, data in saved.items():
                fx.put(record / "RETURNED" / name, data)
            s1 = entry + "_r1"
            gate.ledger_step(("stage1", target_plan, verified, record), {"entry": s1}, {"sha256": "e" * 64}, s1,
                             w.tmp / "ledger_unused", w.tmp / "entries_s2")
        result_entry = jload(w.tmp / "entries_s2" / s1 / gate.ENF_RESULT_NAME)
        return server, details["runs"]["enf"], rows["enf"], result_entry, root

    def test_r_ok(self):
        server, pins, row, result, root = self.case("ok")
        self.assertEqual((server["status"], pins["status"], result["outcome"]), ("COMPLETE", "COMPLETE", "REPORT_ACCEPTED"))
        self.assertTrue(row["enf_receipt"]["valid"])
        report = result["report"]
        on_disk = (self.w.tmp / "entries_s2" / (result["entry"]) / gate.ENF_REPORT_NAME).read_bytes()
        self.assertEqual(on_disk, canonical(report))
        self.assertEqual(sha(on_disk), result["receipt"]["report_sha256"])
        self.assertEqual(report["rows"][self.raw]["status"], "EVALUATED")
        garbage = [r for r, v in report["rows"].items() if v["category"] is not None and r != self.raw]
        self.assertTrue(garbage and all(report["rows"][r]["status"] == "UNEVALUABLE_ERROR" for r in garbage))
        self.assertEqual((report["rows"][self.incomplete]["status"], report["rows"][self.incomplete]["reason"]),
                         ("UNEVALUABLE_ERROR", "EVIDENCE_INCOMPLETE_AFTER_REREAD"))
        self.assertEqual(report["records"], 8)
        self.assertFalse(report["all_unevaluable"])
        self.assertEqual(result["attempt_id"], "s2n_k%d_enf" % Route.k)
        RESULTS["r_ok"] = {"outcome": result["outcome"], "rows": len(report["rows"]),
                           "evaluated": report["aggregate"]["categories"]["PRODUCT"]["evaluated"]}

    def test_r_fail(self):
        server, pins, row, result, root = self.case("fail")
        # the worker fails before its output directory exists: no failure record can be written, so the run's own
        # files establish nothing: UNKNOWN (never COMPLETE), and the action is FAILED_ACTION
        self.assertEqual((server["status"], pins["status"], result["outcome"], result["run_class"]),
                         ("FAILED", "UNKNOWN", "FAILED_ACTION", "UNKNOWN"))
        self.assertFalse((root / "runs" / "enf" / "training").exists())
        RESULTS["r_fail"] = result["outcome"]

    def test_r_malformed(self):
        server, pins, row, result, root = self.case("malformed")
        self.assertEqual((server["status"], pins["status"], result["outcome"]), ("COMPLETE", "COMPLETE", "FAILED_ACTION"))
        self.assertFalse(row["enf_receipt"]["valid"])
        self.assertIn("cover", result["receipt_error"])
        RESULTS["r_malformed"] = result["receipt_error"][:80]

    def test_r_big(self):
        server, pins, row, result, root = self.case("big")
        self.assertEqual((server["status"], pins["status"], result["outcome"]), ("FAILED", "FAILED", "FAILED_ACTION"))
        self.assertIn("64 KiB", server["error"])
        RESULTS["r_big"] = server["error"][:80]

    def test_r_alluneval(self):
        server, pins, row, result, root = self.case("alluneval")
        self.assertEqual((server["status"], result["outcome"]), ("COMPLETE", "ALL_UNEVALUABLE"))
        self.assertTrue(result["report"]["all_unevaluable"])
        self.assertTrue(all(r["status"].startswith("UNEVALUABLE") for r in result["report"]["rows"].values()))
        RESULTS["r_alluneval"] = result["outcome"]


class Boot(unittest.TestCase):
    def test_r1_boot_payloads(self):
        tmp = tempfile.TemporaryDirectory(dir=str(Path(c.WORK) / "selftests"))
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name) / "a4_s2n_t"
        root.mkdir()
        files_pins = {"task_spec.json": {"path": str(root / "task_spec.json"), "sha256": "0" * 64}}
        (root / "task_spec.json").write_bytes(b"{}")
        files_pins["task_spec.json"]["sha256"] = sha(b"{}")
        request = {"limits": {"gpu_memory_cap_mib": 8192, "seconds": 7200, "output_bytes": c.ENF_OUTPUT_BYTES}}
        target = {"entry": root.name, "remote_root": str(root), "action": "task-launch",
                  "limits": {"action_seconds": 30000, "gate_overhead_seconds": 60,
                             "output_bytes": c.batch_output_bytes(1), "return_bytes": 62914560},
                  "payload": {"files": files_pins, "stage": c.STAGE,
                              "bundle": {"entry": root.name + "_bundle", "root": str(root) + "_bundle", "files": {}},
                              "role_stores": {"D0": {"root": "/x/D0"}, "V0": {"root": "/x/V0"}},
                              "codec_task": {"root": "/x/codec", "bundle_root": "/x/codec_bundle"}}}
        marker = root.name + ":1:" + "ab" * 16
        out = {}
        with patch.object(c, "task_config", lambda plan, ready=True: ({"runs": []}, {"enf": request}, {})):
            for action in ("task-launch", "task-readback"):
                plan = {"entry": root.name if action == "task-launch" else root.name + "_r1", "action": action,
                        "remote_root": str(root), "chain_sha256": c.chain_pins(),
                        "limits": dict(target["limits"], output_bytes=None, return_bytes=c.BATCH_READBACK_MIN)
                        if action == "task-readback" else target["limits"],
                        "payload": {"target_plan_sha256": "a" * 64} if action == "task-readback" else target["payload"]}
                config = runner.config_for(plan, "c" * 64, now() + timedelta(hours=2), target, marker)
                script = runner.payload_for(plan, config)
                head, last = script.rstrip(b"\n").rsplit(b"\n", 1)
                self.assertTrue(last.startswith(b"raise SystemExit(m.run("))
                probe = head + b"\nprint('BOOT_OK ' + ','.join(sorted(k for k in sys.modules if k in %r)))\n" % (
                    tuple(runner.SOURCES),)
                proc = subprocess.run(["/bin/sh", "-c", runner.command(plan)], input=probe, capture_output=True,
                                      timeout=900, cwd="/tmp")
                self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace")[-2000:])
                names = proc.stdout.decode().strip().split(" ", 1)[1].split(",")
                self.assertEqual(sorted(names), sorted(runner.SOURCES))
                out[action] = len(names)
        RESULTS["r1_boot"] = out


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
