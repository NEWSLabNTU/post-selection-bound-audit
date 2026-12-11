# -*- coding: utf-8 -*-
"""Entry v2 plan gates, boundary v17's recorder choke point and run v17's worker-side and parent-side pieces (server,
CPU only). Suite `entry2run17`.

The full common_gate path (controls, policy, request bytes) is exercised by the walk of the real entry on a policy
copy up to the SSH boundary (memory 'reviews walk the real entry'), not here.

Entry v2 (findings 1(a)/(b)/(d), NB(b), decision 15, amendment v6.1):
- main() refuses with exit 2 before reading anything;
- _e_gate on a real Q plan with pinned U sources (check_u_approval stubbed: tested in test_lock_u_v2): a Q1 row is
  admitted without a lock; refused: an unknown e_run_id, another roster tool SHA, a lock on Q1, a lock-gated row
  without a lock or with an authorization naming another lock, a Q2a joint row without the user's joint-identity
  decision (accepted with an APPROVED record pinned by the authorization), a training block that differs from its
  row, and a U approval error;
- _ucal_gate: the six calibration rows with the reviewed v6.1 excerpt; refused: another excerpt, five rows, an
  unknown row, a lock, another learning rate.
Boundary v17 (finding 4, decision 1): RECORDER_BLOCK values and types; check_recorder_block refuses 321 MiB, 64 MiB,
type changes, missing or extra keys, a missing block on S6, a block on codec-1, diagnostic markers; the formal gate is
closed; the closure lists run v17, trainer v8 and failure_kind_v1 and not trainer v7.
Run v17 (findings 4-7, decision 2):
- soft_limits / reserve_ok with WORKER_RESERVE_SECONDS;
- preload_checks refuses before any data or GPU action: recorder block, missing or non-PASS startup observation, cap
  mismatch, undisclosed shared timing, no evidence directory;
- run_failure_fields: the shared classification, OTHER only (a NUMERIC exception falls back to other_exception);
- run_written_record's key set equals artifacts v8's RUN_RECORD_KEYS after the writer's additions;
- record_parent_failure over a real PrefixWriter prefix: the record validates with artifacts v8 failed_run_evidence
  (recorder files included), binds the published products, never replaces an existing record, leaves no pending file,
  and writes nothing for a non-S6 run or without a provenance;
- supervise_and_accept calls record_parent_failure on a parent-side failure and re-raises it.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_roster_v1 as er  # noqa: E402
import formal_eng_coverage_run_v2 as entry  # noqa: E402
import formal_training_boundary_v17 as boundary  # noqa: E402
import formal_training_run_v17 as run17  # noqa: E402
import lock_q_grid_v2 as lq  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402  (helpers; its TestCases are not collected here)
import test_e_roster_v1 as tr  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402
from formal_data_boundary_v5 import CONTRACT, BoundaryError  # noqa: E402

RESULTS = {}
EXCERPT_NAME = "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def find_excerpt():
    for path in (HERE / "SERVER_FIXTURES_S2" / EXCERPT_NAME, HERE.parent / "POST_20261113_STEP2_V1" / EXCERPT_NAME):
        if path.is_file():
            return path
    raise FileNotFoundError("the amendment v6.1 excerpt must be uploaded next to the tests: " + EXCERPT_NAME)


class Files:
    def __init__(self, test):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def pin(self, name, raw):
        path = self.root / name
        path.write_bytes(raw)
        return {"path": str(path), "sha256": sha(raw)}


def spec_of(row, attention, grid):
    return {"kind": "s6", "q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
            "seed": row["seed"], "updates": row["updates"], "attention": attention,
            "registered_learning_rates": list(grid)}


class EntryE(unittest.TestCase):
    def setUp(self):
        self.files = Files(self)
        plan = tr.make_plan("Q")
        plan["roster_tool_sha256"] = sha((HERE / "e_roster_v1.py").read_bytes())
        plan["u_sources"] = {name: self.files.pin(name + ".json", b'{"x":1}\n')
                             for name in ("compute_u", "confirmation", "amendment_excerpt")}
        self.plan = plan
        self.raw = canonical(plan)
        self.sha = sha(self.raw)
        self.approval = {"selected_candidate": "Q", "U": tr.U, "path": "U_SELECTED_H", "compute_u_sha256": "1" * 64,
                         "confirmation_sha256": "2" * 64, "amendment_excerpt_sha256": "3" * 64,
                         "per_head_G": {"raw_waypoint": 0.001, "output_only_frozen_D": 0.002}}

    def scope(self, segment, row, **request_extra):
        request = {"e_run_id": row["run_id"], "training": spec_of(row, "qk_rms", er.grid(segment, row["head"]))}
        request.update(request_extra)
        return {"request": request, "auth": {"purpose": entry.PURPOSE_E}}

    def gate(self, scope, *, approval_error=None):
        def fake(u_raw, confirmation_raw, branch, plan_u, excerpt_raw):
            if approval_error:
                raise entry.UApprovalError(approval_error)
            return dict(self.approval)
        with patch.object(entry, "check_u_approval", fake):
            return entry._e_gate(scope, self.raw, self.sha, self.plan)

    def lock(self):
        rows = t2.seg_rows(self.plan, "Q1")
        histories = {rid: t2.hist(t2.e_ident(self.sha, "Q1", row), "pass") for rid, row in rows.items()}
        raw, record = lq.build_lock(self.raw, self.sha, self.approval, histories)
        self.assertEqual(record["decision"], "Q-a")
        return raw

    def test_e_gate(self):
        out = {}
        q1 = tr.rows_of(self.plan, "Q1")[0]
        identity = self.gate(self.scope("Q1", q1))
        self.assertEqual((identity["segment"], identity["q_lock_sha256"], identity["U"], identity["run_id"]),
                         ("Q1", None, tr.U, q1["run_id"]))
        out["q1"] = identity["segment"]
        lock_raw = self.lock()
        lock_pin = self.files.pin("lock.json", lock_raw)
        q2a = [row for row in tr.rows_of(self.plan, "Q2a") if row["role"] == "main"][0]
        scope = self.scope("Q2a", q2a, q_lock=lock_pin)
        scope["auth"]["q_lock_sha256"] = sha(lock_raw)
        identity = self.gate(scope)
        self.assertEqual((identity["segment"], identity["q_lock_sha256"]), ("Q2a", sha(lock_raw)))
        out["q2a_locked"] = identity["role"]
        joint = [row for row in tr.rows_of(self.plan, "Q2a") if row["role"] == "joint"][0]
        decision = canonical({"schema": entry.JOINT_DECISION_SCHEMA, "matter": entry.JOINT_MATTER,
                              "decision": "APPROVED", "joint": dict(entry.JOINT_IDENTITY),
                              "user_words_verbatim": "Adopt the joint identity", "decided_at_utc": "2026-11-20T00:00:00Z"})
        scope = self.scope("Q2a", joint, q_lock=lock_pin, joint_identity_decision=self.files.pin("jd.json", decision))
        scope["auth"].update(q_lock_sha256=sha(lock_raw), joint_identity_decision_sha256=sha(decision))
        self.assertEqual(self.gate(scope)["role"], "joint")
        out["q2a_joint_with_decision"] = True
        refusals = {}

        def refused(name, scope, **kw):
            with self.assertRaises(ValueError, msg=name) as caught:
                self.gate(scope, **kw)
            refusals[name] = str(caught.exception)[:80]

        refused("unknown_row", dict(self.scope("Q1", q1), request=dict(self.scope("Q1", q1)["request"],
                                                                       e_run_id="zz_99")))
        refused("u_approval_error", self.scope("Q1", q1), approval_error="not frozen")
        bad = self.scope("Q1", q1)
        bad["request"]["training"]["learning_rate"] = 3e-5
        refused("training_differs", bad)
        bad = self.scope("Q1", q1)
        bad["request"]["training"]["attention"] = "standard"
        refused("attention_differs", bad)
        refused("lock_on_q1", self.scope("Q1", q1, q_lock=lock_pin))
        refused("q2a_without_lock", self.scope("Q2a", q2a))
        scope = self.scope("Q2a", q2a, q_lock=lock_pin)
        scope["auth"]["q_lock_sha256"] = "0" * 64
        refused("auth_names_another_lock", scope)
        scope = self.scope("Q2a", joint, q_lock=lock_pin)
        scope["auth"]["q_lock_sha256"] = sha(lock_raw)
        refused("joint_without_decision", scope)
        rejected = canonical(dict(json.loads(decision), decision="REJECTED"))
        scope = self.scope("Q2a", joint, q_lock=lock_pin, joint_identity_decision=self.files.pin("jr.json", rejected))
        scope["auth"].update(q_lock_sha256=sha(lock_raw), joint_identity_decision_sha256=sha(rejected))
        refused("joint_decision_rejected", scope)
        scope = self.scope("Q2a", joint, q_lock=lock_pin, joint_identity_decision=self.files.pin("jd2.json", decision))
        scope["auth"].update(q_lock_sha256=sha(lock_raw), joint_identity_decision_sha256="0" * 64)
        refused("auth_names_another_decision", scope)
        plan = dict(self.plan, roster_tool_sha256="0" * 64)
        with patch.object(entry, "check_u_approval", lambda *a: dict(self.approval)), \
                self.assertRaises(ValueError):
            entry._e_gate(self.scope("Q1", q1), canonical(plan), sha(canonical(plan)), plan)
        refusals["other_roster_tool"] = "refused"
        RESULTS["e_gate"] = {"accepted": out, "refusals": refusals}

    def test_main_refuses(self):
        with patch.object(Path, "read_bytes", lambda *a: self.fail("main must not read files")):
            self.assertEqual(entry.main(["--anything"]), 2)
        RESULTS["entry_main_refuses"] = 2


class EntryCalibration(unittest.TestCase):
    def test_ucal_gate(self):
        files = Files(self)
        excerpt = find_excerpt().read_bytes()
        self.assertEqual(sha(excerpt), entry.AMENDMENT_V61_EXCERPT_SHA256)
        rows = t2.cal_rows()
        plan = {"schema": er.PLAN_SCHEMA_UCAL, "contract_id": CONTRACT, "purpose": entry.PURPOSE_UCAL,
                "candidate": "Q", "amendment_excerpt": files.pin("excerpt.md", excerpt), "rows": rows}

        def scope(row, **extra):
            request = {"e_run_id": row["run_id"],
                       "training": spec_of(row, "qk_rms", [er.CALIBRATION_LR])}
            request.update(extra)
            return {"request": request, "auth": {"purpose": entry.PURPOSE_UCAL}}
        identity = entry._ucal_gate(scope(rows[0]), "f" * 64, plan)
        self.assertEqual((identity["segment"], identity["role"], identity["U"]),
                         (er.CALIBRATION_SEGMENT, er.CALIBRATION_ROLE, None))
        refusals = {}
        other = dict(plan, amendment_excerpt=files.pin("other.md", b"another text"))
        cases = {"other_excerpt": (scope(rows[0]), other), "five_rows": (scope(rows[0]), dict(plan, rows=rows[:5])),
                 "unknown_row": (dict(scope(rows[0]), request=dict(scope(rows[0])["request"], e_run_id="ucal_x")),
                                 plan),
                 "lock": (scope(rows[0], q_lock={"path": "/x", "sha256": "0" * 64}), plan),
                 "candidate_l": (scope(rows[0]), dict(plan, candidate="L")),
                 "e_purpose": (dict(scope(rows[0]), auth={"purpose": entry.PURPOSE_E}), plan)}
        bad = scope(rows[0])
        bad["request"]["training"]["learning_rate"] = 1e-3
        cases["other_lr"] = (bad, plan)
        for name, (sc, pl) in cases.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                entry._ucal_gate(sc, "f" * 64, pl)
            refusals[name] = str(caught.exception)[:80]
        RESULTS["ucal_gate"] = refusals


class Boundary17(unittest.TestCase):
    def test_recorder_block_and_closure(self):
        self.assertEqual(boundary.RECORDER_BLOCK, {"recorder_byte_cap": 335544320, "diag_every": 100,
                                                   "anomaly_norm": 100.0, "anomaly_gap": 10, "snapshot_every": 960})
        base = {"training": {"kind": "s6"}, "recorder": dict(boundary.RECORDER_BLOCK)}
        self.assertEqual(boundary.check_recorder_block(base), boundary.RECORDER_BLOCK)
        self.assertIsNone(boundary.check_recorder_block({"training": {"kind": "codec-1"}}))
        cases = {"cap_321_mib": dict(base, recorder=dict(base["recorder"], recorder_byte_cap=321 << 20)),
                 "cap_64_mib": dict(base, recorder=dict(base["recorder"], recorder_byte_cap=64 << 20)),
                 "cap_float": dict(base, recorder=dict(base["recorder"], recorder_byte_cap=335544320.0)),
                 "norm_int": dict(base, recorder=dict(base["recorder"], anomaly_norm=100)),
                 "diag_every_bool": dict(base, recorder=dict(base["recorder"], diag_every=True)),
                 "extra_key": dict(base, recorder=dict(base["recorder"], note=1)),
                 "missing_key": dict(base, recorder={k: v for k, v in base["recorder"].items() if k != "diag_every"}),
                 "no_block": {"training": {"kind": "s6"}},
                 "codec_with_block": {"training": {"kind": "codec-1"}, "recorder": dict(boundary.RECORDER_BLOCK)},
                 "diagnostic_block": dict(base, diagnostic={}),
                 "diagnostic_variant": dict(base, training={"kind": "s6", "diagnostic_variant": "L"}),
                 "not_object": [],
                 "training_not_object": {"training": "s6"}}
        refusals = {}
        for name, request in cases.items():
            with self.assertRaises(BoundaryError, msg=name):
                boundary.check_recorder_block(request)
            refusals[name] = "refused"
        with self.assertRaises(BoundaryError):
            boundary.formal_gate({}, {}, "/x")
        files = boundary.TRAINING_FILES
        self.assertTrue({"formal_training_boundary_v17.py", "formal_training_run_v17.py", "formal_s6_train_v8.py",
                         "failure_kind_v1.py", "formal_s6_train_v6.py"} <= set(files))
        self.assertFalse({"formal_s6_train_v7.py", "formal_training_run_v16.py",
                          "formal_training_boundary_v16.py"} & set(files))
        RESULTS["boundary17"] = {"refusals": refusals, "training_files": list(files)}


def iso_in(seconds):
    return (datetime.now(timezone.utc) + timedelta(seconds=seconds)).isoformat()


class Run17(unittest.TestCase):
    def test_reserve(self):
        reserve = run17.WORKER_RESERVE_SECONDS
        now = time.monotonic()
        expiry = datetime.now(timezone.utc) + timedelta(hours=5)
        soft_deadline, soft_expiry = run17.soft_limits(now + 3600, expiry.isoformat())
        self.assertEqual(soft_deadline, now + 3600 - reserve)
        self.assertEqual(datetime.fromisoformat(soft_expiry), expiry - timedelta(seconds=reserve))
        run17.reserve_ok(time.monotonic() + reserve + 60, iso_in(reserve + 60))
        for name, (deadline, expires) in {"deadline_inside_reserve": (time.monotonic() + reserve - 5, iso_in(1e5)),
                                          "expiry_inside_reserve": (time.monotonic() + 1e5, iso_in(reserve - 5))}.items():
            with self.assertRaises(BoundaryError, msg=name):
                run17.reserve_ok(deadline, expires)
        RESULTS["run17_reserve"] = {"WORKER_RESERVE_SECONDS": reserve, "provisional": True}

    def test_preload_checks(self):
        cap = 8192
        good_request = {"training": {"kind": "s6", "device": "cuda:0", "shared_resource_timing": True},
                        "recorder": dict(boundary.RECORDER_BLOCK), "limits": {"gpu_memory_cap_mib": cap}}
        startup = {"decision": "PASS", "phase": "startup", "cap_mib": cap}
        good = {"request": good_request, "gpu_startup_observation": startup, "gpu_evidence_dir": "/x/gpu_checks_a1"}
        out = run17.preload_checks(good)
        self.assertEqual((out["recorder"], out["cap"]), (boundary.RECORDER_BLOCK, cap))
        cpu = {"request": {"training": {"kind": "s6", "device": "cpu", "shared_resource_timing": False},
                           "recorder": dict(boundary.RECORDER_BLOCK), "limits": {}}}
        self.assertIsNone(run17.preload_checks(cpu)["startup"])
        cases = {"recorder_cap": dict(good, request=dict(good_request, recorder=dict(boundary.RECORDER_BLOCK,
                                                                                   recorder_byte_cap=64 << 20))),
                 "no_startup": {k: v for k, v in good.items() if k != "gpu_startup_observation"},
                 "startup_insufficient": dict(good, gpu_startup_observation=dict(startup, decision="INSUFFICIENT")),
                 "startup_post_load_phase": dict(good, gpu_startup_observation=dict(startup, phase="post_load")),
                 "cap_differs": dict(good, gpu_startup_observation=dict(startup, cap_mib=4096)),
                 "timing_undisclosed": dict(good, request=dict(good_request, training=dict(good_request["training"],
                                                                                         shared_resource_timing=False))),
                 "no_evidence_dir": dict(good, gpu_evidence_dir="")}
        spies = []
        refusals = {}
        with patch.object(run17, "load_d0_v0", lambda *a: spies.append("load")), \
                patch.object(run17, "observe_gpu", lambda *a: spies.append("gpu")):
            for name, scope in cases.items():
                with self.assertRaises((BoundaryError, KeyError), msg=name):
                    run17.preload_checks(scope)
                refusals[name] = "refused"
        self.assertEqual(spies, [])
        RESULTS["run17_preload_checks"] = refusals

    def test_failure_fields_and_record_keys(self):
        table = {}
        for name, exc, check, kind in (
                ("budget", BoundaryError("training time budget exceeded"), True, "time_or_authorization_limit"),
                ("disk", OSError(28, "No space left on device"), False, "io_error"),
                ("host_oom", MemoryError(), False, "host_out_of_memory"),
                ("generic", ValueError("x"), False, "other_exception")):
            fields = run17.run_failure_fields(exc, "parent_acceptance", 40, check)
            self.assertEqual((fields["failure_class"], fields["failure_kind"]), ("OTHER", kind), name)
            table[name] = kind
        numeric = run17.fk.NumericFailure("non-finite loss at update 3", "nonfinite_loss",
                                          {"update": 3, "phase": "train", "check": "loss_finite", "tensors": []})
        fields = run17.run_failure_fields(numeric, "worker_finalization", 40, False)
        self.assertEqual((fields["failure_class"], fields["failure_kind"]), ("OTHER", "other_exception"))
        table["numeric_falls_back"] = fields["failure_kind"]
        run = a8.Run()
        record = run17.run_written_record(run.result, BoundaryError("training time budget exceeded"),
                                          "worker_finalization", run.outputs(), [], raised_by_check=True)
        keys = (set(record) - {"rescaled_steps"}) | {"rescaled_log", "unlogged_event", "worker_seconds", "identity",
                                                     "status"}
        self.assertEqual(keys, set(art.RUN_RECORD_KEYS))
        RESULTS["run17_failure_fields"] = table

    def parent_case(self, *, existing=None, kind="s6", with_provenance=True):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        training = Path(tmp.name) / "q1r1001" / "training"
        (training / "prefix").mkdir(parents=True)
        run = a8.Run()
        best = min(run.validations, key=lambda item: item["V0_ADE"])["update"]
        checkpoint = b"c" * 1234
        ck_sha = sha(checkpoint)
        curve_raw = canonical(run.curve(20, checkpoint_sha=ck_sha))
        provenance = copy.deepcopy(run.provenance)
        provenance.update(checkpoint_sha256=ck_sha, total_worker_seconds=20.0)
        provenance["prefix"] = {"curve": {"name": art.CURVE, "bytes": len(curve_raw), "sha256": sha(curve_raw)},
                                "checkpoint": {"name": "prefix/prefix_best_checkpoint_u%d.pt" % best, "sha256": ck_sha,
                                               "bytes": len(checkpoint), "best_update": best}}
        prov_raw = canonical(provenance)
        (training / "prefix" / "prefix_curve.json").write_bytes(curve_raw)
        (training / "prefix" / ("prefix_best_checkpoint_u%d.pt" % best)).write_bytes(checkpoint)
        (training / "checkpoint.pt").write_bytes(checkpoint)
        if with_provenance:
            (training / "provenance.json").write_bytes(prov_raw)
        if run.events:
            (training / art.LOG).write_bytes(run.events_raw)
        diagnostics = training / "diagnostics"
        diagnostics.mkdir()
        (diagnostics / art.STEPS_NAME).write_bytes(run.steps_raw)
        (diagnostics / art.DIAG_NAME).write_bytes(run.diag_raw)
        if existing is not None:
            (training / "prefix" / "failure_record.json").write_bytes(existing)
        scope = {"output": str(training), "request": {"training": {"kind": kind}, "limits": {"output_bytes": 1 << 30}}}
        candidate = {"status": "CANDIDATE_WRITTEN", "provenance_sha256": sha(prov_raw)}
        run17.record_parent_failure(scope, candidate, BoundaryError("completion receipt already exists"))
        return run, training, ck_sha

    def test_record_parent_failure(self):
        run, training, ck_sha = self.parent_case()
        base = training.parent
        returned = {path: (base / path).read_bytes() for path in art.RETURNED_PATHS if (base / path).is_file()}
        self.assertIn(art.FAILURE_PATH, returned)
        names = sorted(p.name for p in (training / "prefix").iterdir())
        self.assertFalse([n for n in names if n.endswith(".pending")])
        out = art.failed_run_evidence(returned, run.spec, a8.PREREG, run.attempt, run.codec, checkpoint=ck_sha,
                                      prefix_names=names)
        self.assertEqual(out["status"], "ACCEPTED", out["reason"])
        self.assertEqual((out["failure"]["failure_class"], out["failure"]["failure_kind"],
                          out["summary"]["failure_record"]["phase"]),
                         ("OTHER", "configuration_or_contract", "parent_acceptance"))
        self.assertEqual(out["products"]["checkpoint.pt"], {"expect": "required", "sha256": ck_sha})
        table = {"accepted": out["failure"]["failure_kind"]}
        _, training, _ = self.parent_case(existing=b"existing record")
        self.assertEqual((training / "prefix" / "failure_record.json").read_bytes(), b"existing record")
        self.assertFalse([p for p in (training / "prefix").iterdir() if p.name.endswith(".pending")])
        table["existing_kept"] = True
        _, training, _ = self.parent_case(kind="codec-1")
        self.assertFalse((training / "prefix" / "failure_record.json").exists())
        _, training, _ = self.parent_case(with_provenance=False)
        self.assertFalse((training / "prefix" / "failure_record.json").exists())
        table["non_s6_and_no_provenance_write_nothing"] = True
        RESULTS["run17_record_parent_failure"] = table

    def test_supervise_and_accept(self):
        calls = []
        failure = BoundaryError("completion receipt already exists")
        with patch.object(run17, "bounded_call", lambda fn, args, deadline: {"status": "CANDIDATE_WRITTEN"}), \
                patch.object(run17, "_accept_candidate", lambda scope, candidate, deadline: (_ for _ in ()).throw(failure)), \
                patch.object(run17, "record_parent_failure", lambda scope, candidate, exc: calls.append((candidate, exc))):
            with self.assertRaises(BoundaryError) as caught:
                run17.supervise_and_accept({"output": "/x"}, time.monotonic() + 60)
        self.assertIs(caught.exception, failure)
        self.assertEqual(calls, [({"status": "CANDIDATE_WRITTEN"}, failure)])
        child_error = RuntimeError("bounded child failed")
        calls.clear()
        with patch.object(run17, "bounded_call", lambda fn, args, deadline: (_ for _ in ()).throw(child_error)), \
                patch.object(run17, "record_parent_failure", lambda scope, candidate, exc: calls.append((candidate, exc))):
            with self.assertRaises(RuntimeError):
                run17.supervise_and_accept({"output": "/x"}, time.monotonic() + 60)
        self.assertEqual(calls, [(None, child_error)])
        RESULTS["run17_supervise_and_accept"] = True


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
