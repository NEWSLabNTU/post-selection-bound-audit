# -*- coding: utf-8 -*-
"""Lifecycle regressions for code review round 1 (CODEX_REVIEW_ATTEMPT15 B1-B5) at the interfaces the review named
(server, CPU, POSIX). Suite `life1`.

Frozen (B3, B4): the REAL prepare_step2_v1, bindings_s2_v1, common v25 (task_config with the frozen snapshot,
check_ledger_admission, plan_rulings), runner v25 register_launches and gate v25 ledger_step; only the bundle composition
and the template-launch location are patched (the bundle check is covered by the local walk; the template copy is the
same bytes, SHA-checked by json_pin).
- B3: two batches (first batch b998, continuation b999 for a never-started row). After registration, stage 1 and
  stage 2 of each batch, the frozen plans still validate (task_config, readback plans), while a second launch of the
  same plan is refused (pending, then stale snapshot).
- B4: tier-B memory-like failure of row X: continuation without a ruling and with NOT_OOM refused; with REGISTERED_OOM
  generated, admitted, registered and advanced with the rulings carried from the snapshot; a second (tier-A) OOM of X
  then refuses another retry (registered limit); a later batch listing only row Y, omitting the settled tier-B row X,
  is generated and admitted.
Remote (B1, B2, B5): synthetic producer outputs (test_artifacts8_v1.Run, as chain1) in test task roots a4_s2t_* under
WORK (removed after). Declared patches: common v25 task_config / plan_rulings / readback_plan for these synthetic batches
(their requests are not prepare's: the producer's provenance binds its own training block).
- B1: the runner's generated launch and readback payloads run in the REAL remote command (env -i, python -I, cwd /tmp)
  with only the final remote.run replaced by a stub; every injected module imports;
- B2: the runner's target_and_marker gives the batch's locked marker; config_for / payload_for / command run the real
  C7 bootstrap and remote v17 against the terminal batch; runner validate (accept_evidence_v1) and gate ledger_step
  record stage 2;
- B5: batch A (five completed rows and a tier-A OOM failure) and batch B (the permitted retry of that row) end in a U
  bundle built from both preparation outputs and accepted by compute_u_v4 (U = 19,200); one preparation alone is refused.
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
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = HERE.parent
sys.path[:0] = [str(HERE / "CHAIN_S2"), str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v25 as c  # noqa: E402  (first: the 241 wire wins)
import test_artifacts8_v1 as a8  # noqa: E402

CKPT_BYTES = b"synthetic checkpoint bytes for the lifecycle test\n"
a8.CKPT = hashlib.sha256(CKPT_BYTES).hexdigest()
a8.Run.curve.__defaults__ = (a8.CKPT,)

import a4_action_gate_v25 as gate  # noqa: E402
import a4_action_runner_v25 as runner  # noqa: E402
import a4_detached_accept_v16 as accept  # noqa: E402
import a4_detached_remote_v17 as remote  # noqa: E402
import a4_detached_supervisor_v16 as sup  # noqa: E402
import attempt_ledger_v1 as L  # noqa: E402
import bindings_s2_v1 as bind  # noqa: E402
import build_u_inputs_v1 as B  # noqa: E402
import compute_u_v4 as v4  # noqa: E402
import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import prepare_step2_v1 as prep  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_compute_u_v4_v1 as tu  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from a4_action_wire_v3 import now  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

FIX = HERE / "FIXTURES_P2"
EXCERPT = P1 / "SERVER_FIXTURES_S2" / er.CALIBRATION_EXCERPT_NAME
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


# ------------------------------------------------------------------------------------------------ Frozen (B3, B4)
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
        try:
            prep.build(self.config_raw("a4_s2u_00000000_b1"))
        except prep.PrepareError as exc:
            self.plan8 = str(exc).rsplit(": ", 1)[1]

    def config_raw(self, entry, continuation=None):
        expiry = (now() + timedelta(hours=40)).replace(microsecond=0)
        return {"schema": prep.CONFIG_SCHEMA, "purpose": prep.PURPOSE,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": c.WORK, "entry": entry,
                "limits": {"seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
                "continuation": continuation, "excerpt": pin(EXCERPT)}

    def batch(self, b, continuation=None, tag=""):
        entry = "a4_s2u_%s_b%d" % (self.plan8, b)
        cfg = self.tmp / ("cfg_%d%s.json" % (b, tag))
        put(cfg, canonical(self.config_raw(entry, continuation)))
        folder = self.tmp / ("bind_%d%s" % (b, tag))
        bind.batch(str(cfg), 14400, folder)  # W >= common v25's 4 h minimum for a one-run continuation
        return folder, jload(folder / "LAUNCH_FINAL.json")

    def stage1(self, folder, launch, statuses, ledger, entries):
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
                         r1["entry"], ledger, entries)

    def stage2(self, launch, ledger, outcomes):
        spec, requests, _ = c.task_config(launch)
        led = c.ledger_for(spec, requests, ledger)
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

    def refused_launch(self, launch, ledger):
        with self.assertRaises(Exception):
            c.check_ledger_admission(launch, ledger_root=ledger)

    def test_b3_continuation_lifecycle(self):
        ledger, entries = self.tmp / "ledger", self.tmp / "entries"
        f1, l1 = self.batch(998)
        prep.register(f1 / "PREP", ledger)
        rows = [r["run_id"] for r in jload(f1 / "PREP" / "task" / "task_spec.json")["runs"]]
        c.check_ledger_admission(l1, ledger_root=ledger)
        spec, requests, _ = c.task_config(l1)
        led = c.ledger_for(spec, requests, ledger)
        self.assertEqual(runner.register_launches(l1, led, "d" * 64), 6)
        self.valid(f1, l1)
        self.refused_launch(l1, ledger)
        late = rows[-1]
        self.stage1(f1, l1, dict({r: "COMPLETE" for r in rows[:-1]}, **{late: "NOT_STARTED_DEADLINE"}), ledger, entries)
        self.valid(f1, l1)
        self.refused_launch(l1, ledger)
        self.stage2(l1, ledger, {r: ("COMPLETE_ACCEPTED", None) for r in rows[:-1]})
        self.valid(f1, l1)
        f2, l2 = self.batch(999, {"ledger_root": str(ledger), "rows": [late], "rulings": None})
        c.check_ledger_admission(l2, ledger_root=ledger)
        spec2, requests2, _ = c.task_config(l2)
        self.assertEqual(runner.register_launches(l2, c.ledger_for(spec2, requests2, ledger), "d" * 64), 1)
        self.valid(f2, l2)
        self.valid(f1, l1)
        self.refused_launch(l2, ledger)
        self.stage1(f2, l2, {late: "COMPLETE"}, ledger, entries)
        self.stage2(l2, ledger, {late: ("COMPLETE_ACCEPTED", None)})
        self.valid(f2, l2)
        self.valid(f1, l1)
        self.refused_launch(l2, ledger)
        history, pending, _ = led.state(c.calibration_row(late))
        self.assertEqual(([a["attempt_id"] for a in history["attempts"]], pending),
                         (["s2_k1_" + late, "s2_k2_" + late], None))
        RESULTS["b3"] = "frozen plans valid after every transition; second launches refused"

    def test_b4_tier_b_chain(self):
        ledger, entries = self.tmp / "ledger", self.tmp / "entries"
        f1, l1 = self.batch(996)
        prep.register(f1 / "PREP", ledger)
        rows = [r["run_id"] for r in jload(f1 / "PREP" / "task" / "task_spec.json")["runs"]]
        x, y = rows[0], rows[1]
        spec, requests, _ = c.task_config(l1)
        led = c.ledger_for(spec, requests, ledger)
        runner.register_launches(l1, led, "d" * 64)
        self.stage1(f1, l1, dict({r: "COMPLETE" for r in rows[2:]}, **{x: "FAILED", y: "NOT_STARTED_DEADLINE"}),
                    ledger, entries)
        self.stage2(l1, ledger, dict({r: ("COMPLETE_ACCEPTED", None) for r in rows[2:]},
                                     **{x: ("FAILED_ACCEPTED", "memlike")}))
        record = led.state(c.calibration_row(x))[0]["attempts"][-1]

        def ruling(value):
            return {record["attempt_id"]: {"schema": sch.SCHEMA_RULING, "attempt_id": record["attempt_id"],
                                           "failure_record_sha256": record["failure"]["record_sha256"],
                                           "memory_like": sch.memory_like_label(record), "ruling": value,
                                           "user_reply_verbatim": "TEST ruling", "replied_at_utc": "2026-11-20T01:00:00Z"}}
        out = {}
        with self.assertRaises(Exception):
            self.batch(995, {"ledger_root": str(ledger), "rows": [x], "rulings": None}, "none")
        out["no_ruling"] = "refused"
        with self.assertRaises(Exception):
            self.batch(995, {"ledger_root": str(ledger), "rows": [x], "rulings": {x: ruling("NOT_OOM")}}, "not")
        out["not_oom"] = "refused"
        f2, l2 = self.batch(995, {"ledger_root": str(ledger), "rows": [x], "rulings": {x: ruling("REGISTERED_OOM")}}, "reg")
        self.assertEqual(c.plan_rulings(l2), {x: ruling("REGISTERED_OOM")})
        c.check_ledger_admission(l2, ledger_root=ledger)
        spec2, requests2, _ = c.task_config(l2)
        runner.register_launches(l2, c.ledger_for(spec2, requests2, ledger), "d" * 64)
        self.valid(f2, l2)
        self.stage1(f2, l2, {x: "FAILED"}, ledger, entries)
        self.stage2(l2, ledger, {x: ("FAILED_ACCEPTED", "oom")})
        self.valid(f2, l2)
        out["registered_oom"] = "retry generated, admitted, registered, advanced"
        with self.assertRaises(Exception):
            self.batch(994, {"ledger_root": str(ledger), "rows": [x], "rulings": {x: ruling("REGISTERED_OOM")}}, "ex")
        out["exhausted"] = "refused"
        f4, l4 = self.batch(993, {"ledger_root": str(ledger), "rows": [y], "rulings": None}, "y")
        c.check_ledger_admission(l4, ledger_root=ledger)
        out["later_batch_omitting_settled_tier_b"] = "generated and admitted"
        RESULTS["b4"] = out


# ------------------------------------------------------------------------------------------------ Remote (B1, B2, B5)
class SyntheticBatch:
    """A terminal batch in a test task root under WORK; runs: {run_id: (mode, attempt)}, mode complete | oom."""

    def __init__(self, test, plan_sha, runs, prep_dir):
        self.root = Path(c.WORK) / ("a4_s2t_%d_%d" % (os.getpid(), int(time.time() * 1000) % 1000000))
        self.root.mkdir()
        test.addCleanup(shutil.rmtree, self.root, True)
        self.requests, spec_runs, sched, files_pins = {}, [], {}, {}
        for rid, (mode, attempt) in sorted(runs.items()):
            row = tu.rows()[rid]
            run = a8.Run(updates=38400, head=row["head"], lr=3e-4, q="full", seed=row["seed"], attention="qk_rms",
                         attempt=attempt, rescaled_at=())
            request = {"attempt_id": attempt, "e_run_id": rid, "e_plan": {"path": "/x/ucal_plan.json", "sha256": plan_sha},
                       "training": run.spec, "codec": run.codec, "preregistration_sha256": a8.PREREG,
                       "limits": {"gpu_memory_cap_mib": 8192, "seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES}}
            raw = canonical(request)
            self.requests[rid] = request
            put(self.root / ("request_%s.json" % rid), raw)
            put(prep_dir / "local" / "requests_by_sha" / (sha(raw) + ".json"), raw)
            files_pins["request_%s.json" % rid] = {"path": str(self.root / ("request_%s.json" % rid)), "sha256": sha(raw)}
            run_root = self.root / "runs" / rid
            if mode == "oom":
                oom = {"update": 13, "phase": "forward", "check": "OutOfMemoryError", "tensors": [],
                       "exception_types": list(a8.OOM_TYPES), "raised_by_check": False}
                record = run.trainer_record("training", 12, "OTHER", "gpu_out_of_memory", a8.OOM_MESSAGE, oom,
                                            detail={"update": 13, "phase": "forward"})
                files, status = run.trainer_returned(record), "OTHER_FAILURE"
            else:
                files, status = run.complete_returned(), "CHILD_EXIT0"
                put(run_root / "training" / "checkpoint.pt", CKPT_BYTES)
                put(run_root / "training" / "completion.json", canonical({
                    "schema": "skillformer_training_completion_v3", "contract_id": c.CONTRACT,
                    "status": "ACCEPTED_BY_PARENT_SUPERVISOR", "parent_supervision": "SUCCESS", "child_exit_code": 0,
                    "attempt_id": attempt, "request_sha256": sha(raw), "freeze_sha256": "3" * 64,
                    "checkpoint_sha256": a8.CKPT, "provenance_sha256": sha(run.prov_raw)}))
            for rel, data in files.items():
                put(run_root / rel, data)
            sched[rid] = {"status": status, "admissions": [{"admission": 1, "exit_code": 0}], "not_started_cause": None,
                          "attempt_id": attempt}
            spec_runs.append({"run_id": rid, "output_dir": str(run_root / "training"),
                              "request": files_pins["request_%s.json" % rid],
                              "policy": {"path": str(self.root / ("policy_%s.json" % rid)), "sha256": "0" * 64}})
        self.spec = {"runs": spec_runs, "batch_output_dir": str(self.root / "batch"),
                     "shared": {"freeze": {"path": "/x/role_freeze.json", "sha256": "3" * 64}}}
        put(self.root / "task_spec.json", json.dumps(self.spec).encode())
        status = "PAUSED_AFTER_FAILURE" if any(m == "oom" for m, _ in runs.values()) else "ALL_RUNS_ENDED"
        pause = next(({"run_id": r, "status": "OTHER_FAILURE"} for r, (m, _) in runs.items() if m == "oom"), None)
        summary = {"schema": "skillformer_stage2_batch_result_v2", "batch_status": status, "runs": sched, "pause": pause}
        put(self.root / "batch" / "batch_result.json", json.dumps(summary).encode())
        put(self.root / "batch" / "batch_state.json", json.dumps(summary).encode())
        put(self.root / "stdout.bin", json.dumps({"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": status,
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
        rows = tu.rows()
        plan = {"schema": er.PLAN_SCHEMA_UCAL, "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "purpose": "u_calibration_2h", "candidate": "Q",
                "amendment_excerpt": {"path": str(tu.EXCERPT_FILE), "sha256": v4.EXCERPT_SHA256},
                "rows": list(rows.values())}
        self.plan_raw = canonical(plan)
        self.plan_sha = sha(self.plan_raw)
        self.batches = {}
        self.led = L.Ledger(self.tmp / "ledger", er.PLAN_SCHEMA_UCAL, self.plan_sha, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        for row in rows.values():
            self.led.register_plan(row)
        for patcher in (patch.object(c, "task_config", self.fake_task_config),
                        patch.object(c, "plan_rulings", lambda plan: {}),
                        patch.object(c, "readback_plan", lambda plan, ready=True: self.batches[plan["payload"]["target_entry"]].target_plan)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def fake_task_config(self, plan, ready=True):
        b = self.batches[plan["entry"]]
        return b.spec, b.requests, {r: {"expires_at": "2026-12-01T00:00:00+00:00"} for r in b.requests}

    def prep_dir(self, name):
        folder = self.tmp / name
        put(folder / "plan" / "ucal_plan.json", self.plan_raw)
        return folder

    def seal(self, folder):
        files = {"plan/ucal_plan.json": self.plan_sha}
        for path in sorted((folder / "local" / "requests_by_sha").glob("*.json")):
            files["local/requests_by_sha/" + path.name] = path.stem
        put(folder / "PREPARE_MANIFEST.json", canonical({"plan_sha256": self.plan_sha, "files": files}))

    def run_command(self, plan, script):
        proc = subprocess.run(["/bin/sh", "-c", runner.command(plan)], input=script, capture_output=True, timeout=900,
                              cwd="/tmp")
        return proc.returncode, proc.stdout, proc.stderr

    def through_c7(self, b):
        """Stage 1 (real supervisor/remote/accept, gate ledger_step) and C7 through the runner's real bootstrap."""
        for rid, request in b.requests.items():
            self.led.register_launch(c.calibration_row(rid), request["attempt_id"], sha(canonical(request)), b.entry,
                                     "d" * 64)
        result = {"child_exit": 0}
        self.assertEqual(sup.finish_batch(b.root, {}, result), "COMPLETE")
        details = result["details"]
        body = canonical({"task": {"status": "BATCH_TERMINAL", "details": details}})
        terminal = json.loads(body)
        deadline = time.monotonic() + 600
        evidence = remote.batch_evidence(b.root, b.spec, terminal, deadline)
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
        want = {rid: {p: {"size_bytes": v["bytes"], "sha256": v["sha256"]} for p, v in r["pins"].items()
                      if p in art.RETURNED_PATHS} for rid, r in summary["runs"].items()}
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
        target, marker = runner.target_and_marker(policy, plan)  # B2: the one choice run() and the gate make
        self.assertEqual(marker, b.marker)
        plan_sha = sha(canonical(plan))
        config = runner.config_for(plan, plan_sha, now() + timedelta(hours=4), target, marker)  # > remote_term 7,999 s
        code, stdout, stderr = self.run_command(plan, runner.payload_for(plan, config))  # B1 + B2: the real bootstrap
        self.assertEqual(code, 0, stderr.decode("utf-8", "replace")[-2000:])
        status, outcome, artifacts, _ = runner.validate(stdout, plan, plan_sha, target, marker, code)
        self.assertEqual((status, outcome["outcome"]), ("READBACK_PASS", "EVIDENCE_RETURNED"))
        e_record = self.tmp / ("ev_" + b.entry)
        for name, raw in artifacts.items():
            put(e_record / "RETURNED" / name, raw)
        gate.ledger_step(("stage2", target, {"evidence_result": outcome}, e_record, {"sha256": "f" * 64}, "READBACK_PASS"),
                         plan, {"sha256": plan_sha}, e_name, self.tmp / "ledger", self.tmp / "entries")
        return plan

    def test_b1_boot_payloads(self):
        prep_a = self.prep_dir("prepA")
        r6 = sorted(tu.rows())[0]
        b = SyntheticBatch(self, self.plan_sha, {r6: ("complete", "s2_k1_" + r6)}, prep_a)
        self.batches[b.entry] = b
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
        RESULTS["b1_boot"] = out

    def test_b2_b5_two_batches_to_u(self):
        rows = sorted(tu.rows())
        r6 = rows[-1]
        prep_a, prep_b = self.prep_dir("prepA"), self.prep_dir("prepB")
        a = SyntheticBatch(self, self.plan_sha, dict({r: ("complete", "s2_k1_" + r) for r in rows[:-1]},
                                                     **{r6: ("oom", "s2_k1_" + r6)}), prep_a)
        self.batches[a.entry] = a
        self.seal(prep_a)
        self.through_c7(a)
        history = self.led.state(c.calibration_row(r6))[0]
        self.assertEqual(sch.dispositions_of(history, self.led.identity(c.calibration_row(r6)), retry_limit=1),
                         ["INFRA_OOM_EVIDENCE"])
        self.assertTrue(self.led.launchable(c.calibration_row(r6)))
        b = SyntheticBatch(self, self.plan_sha, {r6: ("complete", "s2_k2_" + r6)}, prep_b)
        self.batches[b.entry] = b
        self.seal(prep_b)
        self.through_c7(b)
        with self.assertRaises(B.BuildError):
            B.build([prep_a], self.tmp / "ledger", self.tmp / "entries", None, self.tmp / "u_a")
        path, digest, evidence_rows = B.build([prep_a, prep_b], self.tmp / "ledger", self.tmp / "entries", None,
                                             self.tmp / "u_ab")
        self.assertEqual(len(evidence_rows), 6)
        output, _, _ = tu.compute(Holder(path), m_h=2.51)
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        RESULTS["b2_b5"] = {"U": output["U"], "retried_row": r6, "single_preparation": "refused"}


class Holder:
    def __init__(self, path):
        self.path = path


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("LIFE1_RESULTS " + json.dumps(RESULTS, sort_keys=True))
    sys.exit(0 if result.wasSuccessful() else 1)
