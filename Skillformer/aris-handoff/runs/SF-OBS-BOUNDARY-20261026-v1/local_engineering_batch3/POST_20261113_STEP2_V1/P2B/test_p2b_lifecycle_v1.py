# -*- coding: utf-8 -*-
"""Package 2b lifecycle through chain s2e (server, CPU, POSIX). Suite `life2b`. Design V3 section 9 tests 4, 7, 9 at
the chain interfaces; modelled on the 2a suite life1 (same declared patches).

Frozen: the REAL make_e_plan_v1, prepare_step2_v2, bindings_s2_v2, common v26 (task_config re-running prepare from the
frozen snapshot {continuation, gates, q_lock}, check_ledger_admission, plan_rulings), runner v26 register_launches,
gate v26 ledger_step, attempt_ledger_v2, q1_results_collect_v1 and q_lock_registry_v1. Declared patches: the bundle
composition (covered by the local walk) and the template-launch location (a byte-identical copy, SHA-checked); the U
approval sources are the synthetic, consistent ones of test_p2b_prepare_v1 (labelled TEST).
- F1: Q1 batch b998 registered, stage 1 (five COMPLETE, one NOT_STARTED_DEADLINE), stage 2; the frozen plans validate
  after every transition and a second launch is refused; continuation b999 for the late row; then the collector builds
  and registers a Q-a lock; the Edet_Qa pair batch (max_parallel 2) is generated, its launch plan validates from its
  frozen snapshot and is admitted; a new Q1 event is refused after the registration (first-lock freeze).
- F2: tier-B memory-like failure of a Q1c row: continuation without a ruling or with NOT_OOM refused; with
  REGISTERED_OOM generated, admitted and registered with the snapshot's rulings.
Remote: synthetic producer outputs (test_artifacts8_v1.Run) for batch-E Q1 rows in test task roots a4_s2t_* under WORK
(removed after). Declared patches: common v26 task_config / plan_rulings / readback_plan for these synthetic batches.
- R1: the runner v26 launch and readback payloads run in the REAL remote command (env -i, python -I, cwd /tmp) with
  only the final remote.run replaced by a stub; every injected module (supervisor v17, remote v18, ...) imports.
- R2: one terminal Q1 batch through supervisor v17 finish_batch (stage v20 result schema v3), remote v18 batch_evidence,
  accept v17, gate v26 ledger_step stage 1, the real C7 bootstrap with runner v26 target_and_marker / config_for /
  payload_for, runner validate (accept_evidence_v2) and gate ledger_step stage 2: the row ends COMPLETE_ACCEPTED in
  attempt_ledger_v2.
"""
from __future__ import annotations

import hashlib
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
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2E"), str(HERE), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v26 as c  # noqa: E402  (first: the 241 wire wins)
import test_artifacts8_v1 as a8  # noqa: E402

CKPT_BYTES = b"synthetic checkpoint bytes for the 2b lifecycle test\n"
a8.CKPT = hashlib.sha256(CKPT_BYTES).hexdigest()
a8.Run.curve.__defaults__ = (a8.CKPT,)

import a4_action_gate_v26 as gate  # noqa: E402
import a4_action_runner_v26 as runner  # noqa: E402
import a4_detached_accept_v17 as accept  # noqa: E402
import a4_detached_remote_v18 as remote  # noqa: E402
import a4_detached_supervisor_v17 as sup  # noqa: E402
import attempt_ledger_v2 as L  # noqa: E402
import bindings_s2_v2 as bind  # noqa: E402
import e_attempt_schema_v2 as sch  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import make_e_plan_v1 as mk  # noqa: E402
import prepare_step2_v2 as prep  # noqa: E402
import q1_results_collect_v1 as collect  # noqa: E402
import q_lock_registry_v1 as reg  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_p2b_prepare_v1 as tp  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from a4_action_wire_v3 import now  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

FIX = STEP2 / "FIXTURES_P2"
RESULTS = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(Path(path).read_bytes())}


def jload(path):
    return json.loads(Path(path).read_bytes())


class Frozen(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        for patcher in (patch.object(c, "TEMPLATE_LAUNCH", {"path": str(FIX / "TEMPLATE_LAUNCH_qout1001.json"),
                                                            "sha256": c.TEMPLATE_LAUNCH["sha256"]}),
                        patch.object(c, "bundle_files", lambda: {}), patch.object(c, "check_bundle", lambda files: None)):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.sources = tp.u_sources(self.tmp, c.WORK)
        cfg = {"schema": mk.CONFIG_SCHEMA, "branch": "Q", "u_sources": self.sources}
        put(self.tmp / "mk.json", json.dumps(cfg).encode())
        mk.write((self.tmp / "mk.json").read_bytes(), self.tmp / "plan_out")
        self.plan_raw = (self.tmp / "plan_out" / "e_plan.json").read_bytes()
        self.plan = json.loads(self.plan_raw)
        self.plan_sha = sha(self.plan_raw)
        self.ledger, self.entries = self.tmp / "ledger", self.tmp / "entries"
        mk.register(self.tmp / "plan_out", self.ledger)
        self.u_local = {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in self.sources.items()}

    def rows(self, segment):
        rows = sorted(self.plan["segments"][segment]["rows"], key=lambda r: (-r["learning_rate"], r["seed"], r["head"]))
        return [r["run_id"] for r in rows]

    def config(self, b, segment, rows, max_parallel=1, rulings=None):
        expiry = (now() + timedelta(hours=40)).replace(microsecond=0)
        return {"schema": prep.CONFIG_SCHEMA,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": c.WORK, "entry": "a4_s2e_%s_b%d" % (self.plan_sha[:8], b),
                "limits": {"seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
                "max_parallel": max_parallel, "plan": pin(self.tmp / "plan_out" / "e_plan.json"),
                "u_local": self.u_local, "segment": segment, "rows": rows, "ledger_root": str(self.ledger),
                "rulings": rulings, "joint_decision": None, "edet_inputs": None, "q1c_proceed": []}

    def batch(self, b, segment, rows, max_parallel=1, rulings=None, tag=""):
        cfg = self.tmp / ("cfg_%d%s.json" % (b, tag))
        put(cfg, canonical(self.config(b, segment, rows, max_parallel, rulings)))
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
            elif status == "FAILED":
                rows[rid] = {"class": status, "not_started_cause": None,
                             "checkpoint": {"present": False, "bytes": None, "sha256": None}, "prefix_names": [],
                             "completion_sha256": None, "pins": {}}
            else:
                rows[rid] = {"class": status, "not_started_cause": "DEADLINE", "checkpoint": None,
                             "prefix_names": None, "completion_sha256": None, "pins": {}}
        verified = {"outcome": "COMPLETE", "batch_status": "ALL_RUNS_ENDED", "runs": rows}
        r1 = jload(folder / "READBACK_R1_FINAL.json")
        gate.ledger_step(("stage1", launch, verified, record), r1, pin(folder / "READBACK_R1_FINAL.json"),
                         r1["entry"], self.ledger, self.entries)

    def stage2(self, launch, outcomes):
        spec, requests, _ = c.task_config(launch)
        led = c.ledger_for(spec, requests, self.ledger)
        rulings = c.plan_rulings(launch)
        for rid, (status, kind) in outcomes.items():
            aid = requests[rid]["attempt_id"]
            failure = t2.failure_for(aid, kind) if status == "FAILED_ACCEPTED" else None
            gate_in = t2.gate_flat(requests[rid]["training"]["updates"]) if status == "COMPLETE_ACCEPTED" else None
            led.stage2(c.batch_row(rid, requests), aid, status, launch["entry"] + "_e1", "b" * 64, "f" * 64,
                       failure=failure, gate_inputs=gate_in, rulings=rulings.get(rid))

    def valid(self, folder, launch):
        c.task_config(launch)
        c.validate_plan(jload(folder / "READBACK_R1_FINAL.json"))

    def launch(self, launch):
        c.check_ledger_admission(launch, ledger_root=self.ledger)
        spec, requests, _ = c.task_config(launch)
        return runner.register_launches(launch, c.ledger_for(spec, requests, self.ledger), "d" * 64)

    def test_f1_q1_to_lock_to_edet(self):
        q1 = self.rows("Q1")
        f1, l1 = self.batch(998, "Q1", q1)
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
        self.stage1(f2, l2, {late: "COMPLETE"})
        self.stage2(l2, {late: ("COMPLETE_ACCEPTED", None)})
        self.valid(f2, l2)
        self.valid(f1, l1)
        ccfg = {"schema": collect.CONFIG_SCHEMA, "ledger_root": str(self.ledger),
                "plan": pin(self.tmp / "plan_out" / "e_plan.json"), "u_local": self.u_local, "rulings": None,
                "q_ruling": None}
        put(self.tmp / "collect.json", json.dumps(ccfg).encode())
        manifest = collect.write((self.tmp / "collect.json").read_bytes(), self.tmp / "Q1_RESULTS_1")
        lock_raw, lock_sha, _ = reg.registered(self.ledger, self.plan_sha)
        self.assertEqual((json.loads(lock_raw)["decision"], manifest["registry"]), ("Q-a", lock_sha))
        report = (self.tmp / "Q1_RESULTS_1" / "REPORT.zh.md").read_text(encoding="utf-8")
        self.assertIn("Q-a", report)
        roles = {r["role"]: r["run_id"] for r in self.plan["segments"]["Edet_Qa"]["rows"]}
        f3, l3 = self.batch(997, "Edet_Qa", [roles["edet_pair_a"], roles["edet_pair_b"]], max_parallel=2)
        self.valid(f3, l3)
        self.assertEqual(self.launch(l3), 2)
        led_q1 = L.Ledger(self.ledger, er.PLAN_SCHEMA_E, self.plan_sha, "Q1", er.ATTENTION["Q"], None)
        row = next(r for r in self.plan["segments"]["Q1"]["rows"] if r["run_id"] == late)
        with self.assertRaises(L.LedgerError):
            led_q1.register_launch(row, "s2_k3_" + late, "1" * 64, "a4_s2e_x_b1", "2" * 64)
        RESULTS["f1"] = {"lock": "Q-a registered", "edet_pair": "generated, valid from frozen snapshot, admitted",
                         "q1_after_lock": "refused"}

    def test_f2_tier_b_q1c(self):
        q1c = self.rows("Q1c")
        f1, l1 = self.batch(996, "Q1c", q1c)
        self.launch(l1)
        x = q1c[0]
        self.stage1(f1, l1, dict({r: "COMPLETE" for r in q1c[1:]}, **{x: "FAILED"}))
        self.stage2(l1, dict({r: ("COMPLETE_ACCEPTED", None) for r in q1c[1:]}, **{x: ("FAILED_ACCEPTED", "memlike")}))
        led = L.Ledger(self.ledger, er.PLAN_SCHEMA_E, self.plan_sha, "Q1c", er.ATTENTION["Q"], None)
        row = next(r for r in self.plan["segments"]["Q1c"]["rows"] if r["run_id"] == x)
        record = led.state(row)[0]["attempts"][-1]

        def ruling(value):
            return {x: {record["attempt_id"]: {"schema": sch.SCHEMA_RULING, "attempt_id": record["attempt_id"],
                                               "failure_record_sha256": record["failure"]["record_sha256"],
                                               "memory_like": sch.memory_like_label(record), "ruling": value,
                                               "user_reply_verbatim": "TEST ruling",
                                               "replied_at_utc": "2026-11-20T01:00:00Z"}}}
        with self.assertRaisesRegex(Exception, "launchable|requeue-eligible"):
            self.batch(995, "Q1c", [x], tag="none")
        with self.assertRaisesRegex(Exception, "launchable|requeue-eligible"):
            self.batch(995, "Q1c", [x], rulings=ruling("NOT_OOM"), tag="not")
        f2, l2 = self.batch(995, "Q1c", [x], rulings=ruling("REGISTERED_OOM"), tag="reg")
        self.assertEqual(c.plan_rulings(l2), ruling("REGISTERED_OOM"))
        self.assertEqual(self.launch(l2), 1)
        self.valid(f2, l2)
        RESULTS["f2"] = "no ruling / NOT_OOM refused; REGISTERED_OOM continuation generated, admitted, registered"


class SyntheticBatch:
    """A terminal batch-E batch in a test task root under WORK; runs {run_id: (row, attempt)}, all complete."""

    def __init__(self, test, plan_sha, runs, prep_dir):
        self.root = Path(c.WORK) / ("a4_s2t_%d_%d" % (os.getpid(), int(time.time() * 1000) % 1000000))
        self.root.mkdir()
        test.addCleanup(shutil.rmtree, self.root, True)
        self.requests, spec_runs, sched, files_pins = {}, [], {}, {}
        for rid, (row, attempt) in sorted(runs.items()):
            run = a8.Run(updates=row["updates"], head=row["head"], lr=row["learning_rate"], q=row["q"],
                         seed=row["seed"], attention="qk_rms", attempt=attempt, rescaled_at=())
            request = {"attempt_id": attempt, "e_run_id": rid, "e_plan": {"path": "/x/e_plan.json", "sha256": plan_sha},
                       "q_lock": None, "training": run.spec, "codec": run.codec, "preregistration_sha256": a8.PREREG,
                       "limits": {"gpu_memory_cap_mib": 8192, "seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES}}
            raw = canonical(request)
            self.requests[rid] = request
            put(self.root / ("request_%s.json" % rid), raw)
            put(prep_dir / "local" / "requests_by_sha" / (sha(raw) + ".json"), raw)
            files_pins["request_%s.json" % rid] = {"path": str(self.root / ("request_%s.json" % rid)), "sha256": sha(raw)}
            run_root = self.root / "runs" / rid
            files = run.complete_returned()
            put(run_root / "training" / "checkpoint.pt", CKPT_BYTES)
            put(run_root / "training" / "completion.json", canonical({
                "schema": "skillformer_training_completion_v3", "contract_id": c.CONTRACT,
                "status": "ACCEPTED_BY_PARENT_SUPERVISOR", "parent_supervision": "SUCCESS", "child_exit_code": 0,
                "attempt_id": attempt, "request_sha256": sha(raw), "freeze_sha256": "3" * 64,
                "checkpoint_sha256": a8.CKPT, "provenance_sha256": sha(run.prov_raw)}))
            for rel, data in files.items():
                put(run_root / rel, data)
            sched[rid] = {"status": "CHILD_EXIT0", "admissions": [{"admission": 1, "exit_code": 0}],
                          "not_started_cause": None, "attempt_id": attempt}
            spec_runs.append({"run_id": rid, "output_dir": str(run_root / "training"),
                              "request": files_pins["request_%s.json" % rid],
                              "policy": {"path": str(self.root / ("policy_%s.json" % rid)), "sha256": "0" * 64}})
        self.spec = {"runs": spec_runs, "batch_output_dir": str(self.root / "batch"),
                     "shared": {"freeze": {"path": "/x/role_freeze.json", "sha256": "3" * 64}}}
        put(self.root / "task_spec.json", json.dumps(self.spec).encode())
        summary = {"schema": "skillformer_stage2_batch_result_v3", "batch_status": "ALL_RUNS_ENDED", "runs": sched,
                   "pause": None}
        put(self.root / "batch" / "batch_result.json", json.dumps(summary).encode())
        put(self.root / "batch" / "batch_state.json", json.dumps(summary).encode())
        put(self.root / "stdout.bin", json.dumps({"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": "ALL_RUNS_ENDED",
                                                  "runs": {k: v["status"] for k, v in sched.items()}}).encode())
        put(self.root / "stderr.bin", b"")
        self.entry = self.root.name
        self.marker = self.entry + ":1:" + "ab" * 16
        self.target_plan = {"entry": self.entry, "remote_root": str(self.root), "action": "task-launch",
                            "limits": {"action_seconds": 72660, "gate_overhead_seconds": 60, "output_bytes": 1 << 30,
                                       "return_bytes": 62914560},
                            "payload": {"files": files_pins, "stage": c.STAGE,
                                        "bundle": {"entry": self.entry + "_bundle", "root": str(self.root) + "_bundle",
                                                   "files": {}}, "role_stores": {"D0": {"root": "/x/D0"}, "V0": {"root": "/x/V0"}},
                                        "codec_task": {"root": "/x/codec", "bundle_root": "/x/codec_bundle"}}}
        self.target_sha = "a" * 64


class Remote(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=str(Path(c.WORK) / "selftests"))
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.plan = {"schema": er.PLAN_SCHEMA_E, "branch": "Q", "U": 19200, "attention": "qk_rms",
                     "segments": {s: {"rows": mk.segment_rows(s, 19200)} for s in er.SEGMENTS["Q"]}}
        self.plan_sha = sha(canonical(self.plan))
        self.led = L.Ledger(self.tmp / "ledger", er.PLAN_SCHEMA_E, self.plan_sha, "Q1", "qk_rms", None)
        self.q1 = {r["run_id"]: r for r in self.plan["segments"]["Q1"]["rows"]}
        for row in self.q1.values():
            self.led.register_plan(row)
        self.batches = {}
        for patcher in (patch.object(c, "task_config", self.fake_task_config),
                        patch.object(c, "plan_rulings", lambda plan: {}),
                        patch.object(c, "readback_plan",
                                     lambda plan, ready=True: self.batches[plan["payload"]["target_entry"]].target_plan)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def fake_task_config(self, plan, ready=True):
        b = self.batches[plan["entry"]]
        return b.spec, b.requests, {r: {"expires_at": "2026-12-01T00:00:00+00:00"} for r in b.requests}

    def run_command(self, plan, script):
        proc = subprocess.run(["/bin/sh", "-c", runner.command(plan)], input=script, capture_output=True, timeout=900,
                              cwd="/tmp")
        return proc.returncode, proc.stdout, proc.stderr

    def new_batch(self, rid):
        b = SyntheticBatch(self, self.plan_sha, {rid: (self.q1[rid], "s2_k1_" + rid)}, self.tmp / "prep")
        self.batches[b.entry] = b
        return b

    def test_r1_boot_payloads(self):
        b = self.new_batch(sorted(self.q1)[0])
        out = {}
        for action in ("task-launch", "task-readback"):
            plan = {"entry": b.entry if action == "task-launch" else b.entry + "_r1", "action": action,
                    "remote_root": str(b.root), "chain_sha256": c.chain_pins(),
                    "limits": dict(b.target_plan["limits"], output_bytes=None, return_bytes=c.BATCH_READBACK_MIN)
                    if action == "task-readback" else b.target_plan["limits"],
                    "payload": {"target_plan_sha256": b.target_sha} if action == "task-readback" else b.target_plan["payload"]}
            config = runner.config_for(plan, "c" * 64, now() + timedelta(hours=2), b.target_plan, b.marker)
            script = runner.payload_for(plan, config)
            head, last = script.rstrip(b"\n").rsplit(b"\n", 1)
            self.assertTrue(last.startswith(b"raise SystemExit(m.run("))
            stub = head + b"\nprint('BOOT_OK ' + ','.join(sorted(k for k in sys.modules if k in %r)))\n" % (
                tuple(runner.SOURCES),)
            code, stdout, stderr = self.run_command(plan, stub)
            self.assertEqual(code, 0, stderr.decode("utf-8", "replace")[-2000:])
            names = stdout.decode().strip().split(" ", 1)[1].split(",")
            self.assertEqual(sorted(names), sorted(runner.SOURCES))
            out[action] = len(names)
        RESULTS["r1_boot"] = out

    def test_r2_through_c7(self):
        rid = sorted(self.q1)[0]
        b = self.new_batch(rid)
        request = b.requests[rid]
        self.led.register_launch(c.batch_row(rid, b.requests), request["attempt_id"], sha(canonical(request)),
                                 b.entry, "d" * 64)
        result = {"child_exit": 0}
        self.assertEqual(sup.finish_batch(b.root, {}, result), "COMPLETE")
        details = result["details"]
        body = canonical({"task": {"status": "BATCH_TERMINAL", "details": details}})
        terminal = json.loads(body)
        evidence = remote.batch_evidence(b.root, b.spec, terminal, time.monotonic() + 600)
        rows, saved, _ = accept.accept_runs({"run_evidence": evidence}, b.target_plan, terminal)
        launch = {"schema": remote.LAUNCH_SCHEMA, "entry": b.entry, "plan_sha256": b.target_sha, "marker": b.marker,
                  "attempt": 1, "remote_root": str(b.root), "stage": remote.BATCH}
        put(b.root / "launch.json", canonical(launch))
        put(b.root / "state.json", canonical({"entry": b.entry, "plan_sha256": b.target_sha, "marker": b.marker,
                                              "attempt": 1, "status": "COMPLETE", "result_sha256": sha(body)}))
        put(b.root / "result.json", body)
        verified = {"outcome": "COMPLETE", "runs": rows, "batch_status": details["batch_status"],
                    "terminal_sha256": sha(body), "launch_sha256": sha(canonical(launch))}
        record = self.tmp / ("rb_" + b.entry)
        for name, raw in saved.items():
            put(record / "RETURNED" / name, raw)
        s1 = b.entry + "_r1"
        gate.ledger_step(("stage1", b.target_plan, verified, record), {"entry": s1}, {"sha256": "e" * 64}, s1,
                         self.tmp / "ledger", self.tmp / "entries")
        summary, _, _ = E.load_stage1(self.tmp / "entries", s1)
        want = {r: {p: {"size_bytes": v["bytes"], "sha256": v["sha256"]} for p, v in s["pins"].items()
                    if p in art.RETURNED_PATHS} for r, s in summary["runs"].items()}
        e_name = b.entry + "_e1"
        plan = {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
                "entry": e_name, "action": "task-evidence-readback", "remote_root": str(b.root),
                "chain_sha256": c.chain_pins(),
                "limits": {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": None,
                           "return_bytes": c.EVIDENCE_WIRE_CAP},
                "payload": {"target_plan": {"path": "/x/launch.json", "sha256": b.target_sha}, "target_entry": b.entry,
                            "target_plan_sha256": b.target_sha, "stage1_entry": s1, "terminal_sha256": sha(body),
                            "launch_sha256": sha(canonical(launch)), "evidence_files": want}}
        policy = {b.entry: {"completed_action": "task-launch", "remote_occupancy": "RELEASED", "task_marker": b.marker,
                            "terminal_by_readback": {"readback_entry": s1, "outcome": "COMPLETE",
                                                     "terminal_sha256": sha(body)},
                            "launch_result": {"launch_sha256": sha(canonical(launch))}},
                  s1: {"status": "READBACK_PASS", "completed_action": "task-readback",
                       "readback_result": {"outcome": "COMPLETE"}}}
        target, marker = runner.target_and_marker(policy, plan)
        self.assertEqual(marker, b.marker)
        plan_sha = sha(canonical(plan))
        config = runner.config_for(plan, plan_sha, now() + timedelta(hours=4), target, marker)
        code, stdout, stderr = self.run_command(plan, runner.payload_for(plan, config))
        self.assertEqual(code, 0, stderr.decode("utf-8", "replace")[-2000:])
        status, outcome, artifacts, _ = runner.validate(stdout, plan, plan_sha, target, marker, code)
        self.assertEqual((status, outcome["outcome"]), ("READBACK_PASS", "EVIDENCE_RETURNED"))
        e_record = self.tmp / ("ev_" + b.entry)
        for name, raw in artifacts.items():
            put(e_record / "RETURNED" / name, raw)
        gate.ledger_step(("stage2", target, {"evidence_result": outcome}, e_record, {"sha256": "f" * 64}, "READBACK_PASS"),
                         plan, {"sha256": plan_sha}, e_name, self.tmp / "ledger", self.tmp / "entries")
        history, pending, _ = self.led.state(self.q1[rid])
        last = history["attempts"][-1]
        self.assertEqual((pending, last["stage1"]["status"], last["stage2"]["status"]),
                         (None, "COMPLETE", "COMPLETE_ACCEPTED"))
        RESULTS["r2_c7"] = {"row": rid, "stage2": last["stage2"]["status"]}


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
