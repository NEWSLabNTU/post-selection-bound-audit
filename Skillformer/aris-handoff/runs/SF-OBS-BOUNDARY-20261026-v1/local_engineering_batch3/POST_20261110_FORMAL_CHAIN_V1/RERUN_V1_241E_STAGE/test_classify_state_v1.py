# -*- coding: utf-8 -*-
"""classify_attempt_v1 (per-run rules) and amended_state_v1 (selection) on synthetic evidence. Suite `classify`.

classify_run is driven directly with a synthetic context (the re-verification step is the reviewed acceptor's and is
exercised by the real-entry walk). Cases follow the self-check tables of design v2-v8: (一) by failure record, end
window, margin unproved and proved short, D1-D4, G, (二) with a zero-byte diagnostics file, (三) never admitted,
NOT_STARTED_GPU after five refusals, a bad linkage, H reached (pass and fail), F unprovable; reruns: clock stop,
five late spawns, a substituted deadline, (一) with the monotonic end window.
amended_state.decide runs with classify.classify replaced by synthetic reports and a synthetic policy.
usage: python -I -B test_classify_state_v1.py
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
for extra in (HERE, B3 / "POST_20261108_DIAG_BATCH_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              B3 / "POST_20261108_RAW_STAB_DIAG_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1",
              B3 / "POST_20261106_DETACHED_LAUNCH_V1", B3 / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import classify_attempt_v1 as cl  # noqa: E402
import amended_state_v1 as st  # noqa: E402
import a4_action_common_v24 as c  # noqa: E402
import a4_detached_supervisor_v15 as sup  # noqa: E402
import a4_remote_stage_v17r as stage  # noqa: E402

RESULTS = {}
R = "lraw1001"
T0 = datetime(2026, 11, 10, 0, 0, tzinfo=timezone.utc)
TPLAN = {"path": "/t/plan.json", "sha256": "1" * 64}
MARK = "a4_dr_lraw1001:1:" + "a" * 32


def jl(rows):
    return ("".join(json.dumps(r) + "\n" for r in rows)).encode()


class DiskMap:
    """Stands in for the acceptor's verified artifact map: every file under RETURNED/ (tests that need a narrower
    map pass a plain dict)."""
    def __init__(self, base):
        self.base = base

    def get(self, name):
        path = self.base / name
        return path.read_bytes() if path.is_file() else None


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.rec = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, name, raw):
        p = self.rec / "RETURNED" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(raw if isinstance(raw, bytes) else json.dumps(raw).encode())

    def ctx(self, rerun=False, gate_pass=True, evidence_failure=False, prefix="valid"):
        row = {"gate": {"pass": gate_pass}}
        if evidence_failure:
            row["evidence_failure"] = "x"
        return {"c": c, "rerun": rerun, "cap": 57600 if rerun else 21600, "record": self.rec,
                "verified": {"runs": {R: row}}, "artifacts": DiskMap(self.rec / "RETURNED"), "_prefix": prefix}

    @staticmethod
    def refresh(ctx):
        """What the acceptor attached for the current files (round 2: nothing for COMPLETE or UNKNOWN runs):
        'valid' (FAILURE_PREFIX_EVIDENCE with the returned SHAs), 'mismatch' (attached SHAs differ), 'invalid'
        (the validator refuses the pieces, e.g. another attempt's record), None (nothing attached)."""
        row, mode = ctx["verified"]["runs"][R], ctx.get("_prefix")
        row.pop("prefix_evidence", None)
        if mode in {"valid", "mismatch"}:
            evidence = {"status": "FAILURE_PREFIX_EVIDENCE"}
            for key, name in (("failure_record", "failure_record.json"), ("prefix_curve", "prefix_curve.json")):
                raw = ctx["artifacts"].get(R + "/" + name)
                if raw is not None:
                    evidence[key] = {"sha256": "0" * 64 if mode == "mismatch" else c.digest(raw)}
            row["prefix_evidence"] = evidence
        elif mode == "invalid":
            row["prefix_evidence"] = {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": "attempt identity differs"}

    @staticmethod
    def fake_verify(ctx):
        """Stands in for stabilization_artifacts_v6.validate_prefix_failure (exercised for real by the server's
        complete-run and cutoff cases): refuses in mode 'invalid', else summarizes the returned pieces' SHAs."""
        def verify(curve_raw, failure_raw, log_raw, request):
            if ctx.get("_prefix") == "invalid":
                raise ValueError("prefix record identity differs from the attempt")
            return {"prefix_curve": curve_raw and {"sha256": c.digest(curve_raw)},
                    "failure_record": failure_raw and {"sha256": c.digest(failure_raw)}}
        return verify

    def original_run(self, *, last=9600, end_extra=30, inner_margin=4000, failure=None, steps=None, diags=None,
                     curve=True, log=None, klass="FAILED", sched="CHILD_FAILED", stderr=b"", admissions=None):
        T = 21600
        start = T0
        end = start + timedelta(seconds=T + end_extra)
        if steps is None:
            steps = [{"update": u, "loss": 1.0} for u in range(1, last + 1)]
        if diags is None:
            diags = [{"kind": "step0_V0", "update": 0, "V0_ADE": 2.0}]
            diags += [{"kind": "validation", "update": u, "V0_ADE": 2.0 - u / 20000} for u in range(960, last + 1, 960)]
        fr = failure if failure is not None else {"error": cl.BUDGET_ERROR, "phase": "training",
                                                  "last_completed_update": last}
        if fr:
            diags = diags + [dict(kind="failure", **fr)]
            self.put(R + "/failure_record.json", fr)
        self.put(R + "/steps.jsonl", jl(steps))
        self.put(R + "/diagnostics.jsonl", jl(diags))
        if curve:
            self.put(R + "/prefix_curve.json", {"validations": [{"update": d["update"], "V0_ADE": d["V0_ADE"]}
                                                                for d in diags if d.get("kind") == "validation"]})
        if log is not None:
            self.put(R + "/gradient_norm_rescaled.jsonl", log)
        adm = admissions or [{"admission": 1, "started_at_utc": start.isoformat(), "finished_at_utc": end.isoformat(),
                              "exit_code": 2}]
        n = len(adm)
        for m in range(1, n + 1):
            self.put("%s/child_a%d_stdout.bin" % (R, m), b"")
            self.put("%s/child_a%d_stderr.bin" % (R, m), stderr if m == n else b"")
        state = {"runs": {R: {"status": sched, "admissions": adm, "exit_code": adm[-1]["exit_code"]}}}
        pins = {"status": klass, "files": {"training/steps": 1}, "gpu_evidence": {},
                "child_logs": {"child_a%d_%s.bin" % (m, s): 1 for m in range(1, n + 1) for s in ("stdout", "stderr")}}
        s = start + timedelta(seconds=T + inner_margin - 72 * 3600)
        launch = {"server_started_at": s.isoformat(), "timeouts": {"inner": 72 * 3600}}
        auth = {"expires_at": (start + timedelta(days=3)).isoformat()}
        return state, pins, launch, auth

    def run_cls(self, ctx, state, pins, launch, auth, seconds=21600):
        self.refresh(ctx)
        with patch.object(cl, "verify_prefix", self.fake_verify(ctx)):
            return cl.classify_run(ctx, R, state, {"runs": {R: {"status": state["runs"][R]["status"]}}}, {R: pins},
                                   {R: state["runs"][R]["status"]}, {"limits": {"seconds": seconds}}, auth, launch)


class Original(Base):
    def test_one_by_failure_record(self):
        out = self.run_cls(self.ctx(), *self.original_run())
        self.assertEqual(out["class"], "一", out)
        self.assertEqual(out["tail"], {"completed_unwritten_updates": 0})
        RESULTS["one"] = out["class"]

    def test_end_window_outside(self):
        out = self.run_cls(self.ctx(), *self.original_run(end_extra=900))
        self.assertEqual(out["class"], "四")

    def test_margin_unproved_and_short(self):
        out = self.run_cls(self.ctx(), *self.original_run(inner_margin=800))  # T_cap + 600 inside [S+I-300, S+I]
        self.assertEqual(out["class"], "四")
        self.assertTrue(out["report_user"])
        out = self.run_cls(self.ctx(), *self.original_run(inner_margin=400))  # T_cap + 600 > S + I
        self.assertEqual(out["class"], "四")
        self.assertTrue(out["report_user"])
        RESULTS["margins"] = "ok"

    def test_definite_failures(self):
        cases = {"D3": dict(log=b'{"x": 1}'), "D1": dict(failure={"error": "nonfinite S6 loss", "phase": "training",
                                                                    "last_completed_update": 9600}),
                 "D4": dict(steps=[{"update": 1, "loss": float("nan")}], last=1)}
        for name, kw in cases.items():
            self.setUp()
            out = self.run_cls(self.ctx(), *self.original_run(**kw))
            self.assertEqual(out["class"], "DEFINITE_FAIL", (name, out))
        diags = [{"kind": "step0_V0", "update": 0, "V0_ADE": 2.0}] + [
            {"kind": "validation", "update": u, "V0_ADE": v} for u, v in ((960, 1.0), (1920, 0.5), (2880, 0.4),
                                                                          (3840, 0.4), (4800, 1.3), (5760, 1.4))]
        self.setUp()
        out = self.run_cls(self.ctx(), *self.original_run(last=5760, diags=diags))
        self.assertEqual(out["class"], "DEFINITE_FAIL")
        self.assertIn("D2", out["reasons"][0])
        RESULTS["definite"] = "ok"

    def test_g_mismatch(self):
        state, pins, launch, auth = self.original_run()
        diags = cl.parse_jsonl((self.rec / "RETURNED" / R / "diagnostics.jsonl").read_bytes(), "d")[0]
        diags[-1]["last_completed_update"] = 9550
        self.put(R + "/diagnostics.jsonl", jl(diags))
        out = self.run_cls(self.ctx(), state, pins, launch, auth)
        self.assertEqual(out["class"], "四")
        RESULTS["g"] = out["reasons"]

    def test_two_with_zero_byte_diagnostics(self):
        state, pins, launch, auth = self.original_run(steps=[], diags=[], curve=False, last=0,
                                                      failure={"error": cl.BUDGET_ERROR, "phase": "setup",
                                                               "last_completed_update": 0})
        self.put(R + "/diagnostics.jsonl", b"")  # the recorder wrote nothing (the failure row is optional)
        self.put(R + "/steps.jsonl", b"")
        out = self.run_cls(self.ctx(), state, pins, launch, auth)
        self.assertEqual(out["class"], "二", out)
        RESULTS["two"] = out["class"]

    def test_three_never_admitted_and_gpu_exhausted(self):
        state = {"runs": {R: {"status": "NOT_STARTED_DEADLINE", "admissions": [], "exit_code": None}}}
        pins = {"status": "NOT_STARTED_DEADLINE", "files": {}, "gpu_evidence": {}, "child_logs": {}}
        out = self.run_cls(self.ctx(), state, pins, {}, {"expires_at": T0.isoformat()})
        self.assertEqual(out["class"], "三")
        adm = []
        gpu = {}
        for m in range(1, 6):
            adm.append({"admission": m, "started_at_utc": T0.isoformat(), "finished_at_utc": T0.isoformat(),
                        "exit_code": 3})
            self.put("%s/child_a%d_stdout.bin" % (R, m), b'{"status": "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"}\n')
            self.put("%s/child_a%d_stderr.bin" % (R, m), b"")
            self.put("%s/gpu_checks_a%d_startup.json" % (R, m), {"decision": "INSUFFICIENT"})
            gpu["gpu_checks_a%d/startup.json" % m] = 1
        state = {"runs": {R: {"status": "NOT_STARTED_GPU", "admissions": adm, "exit_code": 3}}}
        pins = {"status": "NOT_STARTED_GPU", "files": {}, "gpu_evidence": gpu,
                "child_logs": {"child_a%d_%s.bin" % (m, s): 1 for m in range(1, 6) for s in ("stdout", "stderr")}}
        out = self.run_cls(self.ctx(), state, pins, {}, {"expires_at": T0.isoformat()})
        self.assertEqual(out["class"], "三", out)
        RESULTS["three"] = "ok"

    def test_bad_linkage(self):
        adm = [{"admission": 1, "started_at_utc": T0.isoformat(), "finished_at_utc": T0.isoformat(), "exit_code": 2},
               {"admission": 2, "started_at_utc": T0.isoformat(),
                "finished_at_utc": (T0 + timedelta(seconds=21630)).isoformat(), "exit_code": 2}]
        state, pins, launch, auth = self.original_run(admissions=adm)
        with self.assertRaises(cl.Missing):
            self.run_cls(self.ctx(), state, pins, launch, auth)
        RESULTS["linkage"] = "missing"

    def test_h_reached(self):
        # round 2 item 1: a COMPLETE run carries the acceptor's success contract only (no failure-prefix field)
        state, pins, launch, auth = self.original_run(last=19200, klass="COMPLETE", sched="CHILD_EXIT0", failure={})
        state["runs"][R]["admissions"][0]["exit_code"] = 0
        state["runs"][R]["exit_code"] = 0
        self.assertEqual(self.run_cls(self.ctx(gate_pass=True, prefix=None), state, pins, launch, auth)["class"], "PASS")
        self.assertEqual(self.run_cls(self.ctx(gate_pass=False, prefix=None), state, pins, launch, auth)["class"],
                         "DEFINITE_FAIL")
        self.assertEqual(self.run_cls(self.ctx(evidence_failure=True, prefix=None), state, pins, launch, auth)["class"],
                         "DEFINITE_FAIL")
        self.put(R + "/failure_record.json", {"error": cl.BUDGET_ERROR, "phase": "training", "last_completed_update": 1})
        with self.assertRaises(cl.Missing):  # a failure record beside a completed run is contradictory
            self.run_cls(self.ctx(gate_pass=True, prefix=None), state, pins, launch, auth)
        RESULTS["h_reached"] = "PASS without failure-prefix metadata; gate fail, evidence failure, contradiction"

    def test_unknown_committed_prefix(self):  # round 2 item 2: cap-ended UNKNOWN, valid curve, no failure record
        out = self.run_cls(self.ctx(prefix=None), *self.original_run(
            failure={}, klass="UNKNOWN", stderr=cl.CHILD_TERMINATED.encode() + b"\n"))
        self.assertEqual(out["class"], "一", out)
        RESULTS["unknown_committed_prefix"] = out["class"]

    def test_f_contradicting_progress(self):  # round 2 item 2: a diagnostic beyond the step file's bound
        diags = [{"kind": "step0_V0", "update": 0, "V0_ADE": 2.0}, {"kind": "validation", "update": 19100, "V0_ADE": 1.0}]
        out = self.run_cls(self.ctx(), *self.original_run(last=19000, diags=diags, curve=False, failure={},
                                                            stderr=cl.CHILD_TERMINATED.encode() + b"\n"))
        self.assertEqual(out["class"], "四", out)
        self.assertIn("beyond the step file's bound", out["reasons"][0])
        RESULTS["f_contradicting_progress"] = out["reasons"][0]

    def test_recorder_row_types(self):  # round 2 item 2: only the recorder's own typed rows count as progress
        refused = []
        for name, rows in (("unknown_kind", [{"kind": "mystery", "update": 5}]),
                           ("validation_without_value", [{"kind": "validation", "update": 960}]),
                           ("step0_not_at_zero", [{"kind": "step0_V0", "update": 3, "V0_ADE": 2.0}]),
                           ("out_of_order", [{"kind": "validation", "update": 1920, "V0_ADE": 1.0},
                                             {"kind": "validation", "update": 960, "V0_ADE": 1.0}])):
            self.setUp()
            with self.assertRaises(cl.Missing, msg=name):
                self.run_cls(self.ctx(), *self.original_run(last=1000, diags=rows, curve=False))
            refused.append(name)
        self.setUp()
        with self.assertRaises(cl.Missing):
            self.run_cls(self.ctx(), *self.original_run(steps=[{"update": 1, "loss": 1.0}, {"update": 3, "loss": 1.0}],
                                                        last=3))
        refused.append("step_rows_not_1_to_n")
        RESULTS["recorder_row_refusals"] = refused

    def test_f_unprovable(self):
        out = self.run_cls(self.ctx(), *self.original_run(last=19150, failure={},
                                                            stderr=cl.CHILD_TERMINATED.encode() + b"\n"))
        self.assertEqual(out["class"], "四")
        self.assertIn("F", out["reasons"][0])
        RESULTS["f"] = "ok"

    # code review round 1, item 8
    def diag_only(self):
        return [{"kind": "step0_V0", "update": 0, "V0_ADE": 2.0}, {"kind": "validation", "update": 960, "V0_ADE": 1.9}]

    def test_b_diagnostic_only_progress(self):
        out = self.run_cls(self.ctx(), *self.original_run(steps=[], diags=self.diag_only(), curve=False, last=1000))
        self.assertEqual(out["class"], "一", out)  # B by a validated diagnostic row at update >= 1
        RESULTS["b_diagnostic_only"] = out["class"]

    def test_f_empty_steps(self):
        out = self.run_cls(self.ctx(), *self.original_run(steps=[], diags=self.diag_only(), curve=False, failure={},
                                                            stderr=cl.CHILD_TERMINATED.encode() + b"\n"))
        self.assertEqual(out["class"], "四", out)  # F(ii) needs an actual last step row
        self.assertIn("F", out["reasons"][0])
        RESULTS["f_empty_steps"] = out["class"]

    def test_unverified_prefix_records(self):
        found = {}
        for mode in ("invalid", "mismatch"):
            self.setUp()
            out = self.run_cls(self.ctx(prefix=mode), *self.original_run())
            self.assertEqual(out["class"], "四", (mode, out))
            self.assertIn("not verified", out["reasons"][0])
            found[mode] = out["class"]
        RESULTS["unverified_prefix"] = found

    def test_artifact_map_only(self):  # item 7: a file outside the verified map is never read
        state, pins, launch, auth = self.original_run()
        names = [p.relative_to(self.rec / "RETURNED").as_posix() for p in (self.rec / "RETURNED").rglob("*") if p.is_file()]
        verified = {n: (self.rec / "RETURNED" / n).read_bytes() for n in names}
        self.put(R + "/gradient_norm_rescaled.jsonl", b'{"update": 5}\n')  # an extra local file (would be D3)
        ctx = self.ctx()
        ctx["artifacts"] = verified
        self.assertEqual(self.run_cls(ctx, state, pins, launch, auth)["class"], "一")
        self.assertEqual(self.run_cls(self.ctx(), state, pins, launch, auth)["class"], "DEFINITE_FAIL")
        RESULTS["artifact_map_only"] = "ok"


class Rerun(Base):
    """Every guard record comes from stage v17r's own evaluate_guard (the producer); item 9 replays them."""
    def launch(self):
        return {"origin": 1000.0, "timeouts": {"inner": 144660},
                "launch_clock_pair": {"monotonic": 1001.0, "utc": T0.isoformat()},
                "server_started_at": T0.isoformat()}

    def guard(self, launch, mono, utc, exp=None):
        d_mono = launch["origin"] + launch["timeouts"]["inner"]
        d_utc = sup.supervised_deadline_utc(launch, d_mono)
        exp = exp or T0 + timedelta(days=3)
        g = stage.evaluate_guard((mono, utc), d_mono, d_utc, exp, 57600)
        return dict(g, auth_deadline_monotonic=mono + (exp - utc).total_seconds()), d_mono, d_utc, exp

    def state(self, status, adm, d_mono, d_utc, exp, stop=None, code=None):
        return {"runs": {R: {"status": status, "admissions": adm, "exit_code": code}}, "stop_sample": stop,
                "supervised_deadline_monotonic": d_mono, "supervised_deadline_utc": d_utc.isoformat(),
                "auth_expires_at": exp.isoformat(), "T": 57600}

    def not_started(self, status, n=0):
        return {"status": status, "files": {}, "gpu_evidence": {},
                "child_logs": {"child_a%d_%s.bin" % (m, s): 1 for m in range(1, n + 1) for s in ("stdout", "stderr")},
                "training_dir_present": False, "gpu_checks_dir_present": {str(m): False for m in range(1, n + 1)}}

    def test_clock_stop(self):
        launch = self.launch()
        g, d_mono, d_utc, exp = self.guard(launch, 2000.0, T0 + timedelta(seconds=999 - 120))  # wall clock 120 s off
        self.assertEqual(g["outcome"], "CLOCK_STOP")
        state = self.state("CLOCK_INCONSISTENT_NOT_SPAWNED", [], d_mono, d_utc, exp, stop=g)
        pins = self.not_started("CLOCK_INCONSISTENT_NOT_SPAWNED")
        auth = {"expires_at": exp.isoformat()}
        out = self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
        self.assertEqual(out["class"], "UNCLASSIFIED_CLOCK_STOP", out)
        refused = []
        # a consistent sample whose saved remainders were shifted by +0.6 s and -0.6 s to manufacture a clock stop
        ok, _, _, _ = self.guard(launch, 2000.0, T0 + timedelta(seconds=999))
        self.assertEqual(ok["outcome"], "PASS")
        forged = dict(ok, remaining_supervised_utc_s=ok["remaining_supervised_utc_s"] + 0.6,
                      remaining_supervised_s=ok["remaining_supervised_s"] - 0.6, outcome="CLOCK_STOP", failed=["clock"])
        for name, stop in (("substituted_deadline", dict(g, supervised_deadline_monotonic=d_mono + 20)),
                           ("shifted_remainders", forged), ("saved_decision_only", dict(ok, outcome="CLOCK_STOP",
                                                                                         failed=["clock"]))):
            state["stop_sample"] = stop
            with self.assertRaises(cl.Missing, msg=name):
                self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
            refused.append(name)
        RESULTS["clock_stop"] = refused

    def test_deadline_stop_replayed(self):
        launch = self.launch()
        utc = T0 + timedelta(seconds=999)
        g, d_mono, d_utc, exp = self.guard(launch, 2000.0, utc, exp=utc + timedelta(hours=1))
        self.assertEqual((g["outcome"], g["failed"]), ("DEADLINE", ["auth"]))
        auth = {"expires_at": exp.isoformat()}
        pins = self.not_started("NOT_STARTED_DEADLINE")
        state = self.state("NOT_STARTED_DEADLINE", [], d_mono, d_utc, exp, stop=g)
        self.assertEqual(self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)["class"], "三")
        for name, bad in (("training_dir_present", dict(pins, training_dir_present=True)),  # round 2 item 8
                          ("attestation_missing", {k: v for k, v in pins.items() if k != "training_dir_present"}),
                          ("gpu_check_dir", dict(pins, gpu_checks_dir_present={"1": True}))):
            with self.assertRaises(cl.Missing, msg=name):
                self.run_cls(self.ctx(rerun=True), state, bad, launch, auth, 57600)
        RESULTS["not_started_attestation_refusals"] = ["training_dir_present", "attestation_missing", "gpu_check_dir"]
        far, _, _, far_exp = self.guard(launch, 2000.0, utc)  # a sample that replays as PASS
        refused = []
        for name, st, a in (("no_stop_sample", self.state("NOT_STARTED_DEADLINE", [], d_mono, d_utc, exp), auth),
                            ("stop_replays_pass", self.state("NOT_STARTED_DEADLINE", [], d_mono, d_utc, far_exp,
                                                              stop=dict(far, outcome="DEADLINE", failed=["auth"])),
                             {"expires_at": far_exp.isoformat()}),
                            ("clock_stop_saved_as_deadline", self.state(
                                "NOT_STARTED_DEADLINE", [], d_mono, d_utc, exp,
                                stop=self.guard(launch, 2000.0, utc - timedelta(seconds=120),
                                                exp=utc + timedelta(hours=1))[0] | {"outcome": "DEADLINE"}), auth)):
            with self.assertRaises(cl.Missing, msg=name):
                self.run_cls(self.ctx(rerun=True), st, pins, launch, a, 57600)
            refused.append(name)
        RESULTS["deadline_stop"] = refused

    def spawn_late(self, launch, tamper=None):
        adm = []
        for m in range(1, 6):
            mono, utc = 2000.0 + 100 * m, T0 + timedelta(seconds=999 + 100 * m)
            g, d_mono, d_utc, exp = self.guard(launch, mono, utc)
            now_mono, now_utc = mono + 61.0, utc + timedelta(seconds=61)
            adm.append({"admission": m, "started_at_utc": utc.isoformat(), "started_monotonic": mono,
                        "finished_at_utc": (utc + timedelta(seconds=70)).isoformat(), "finished_monotonic": mono + 70,
                        "exit_code": 5, "guard": g, "overdue_terminated": False})
            rec = {"status": stage.SPAWN_LATE, "failed_checks": ["elapsed"], "admitted_monotonic": mono,
                   "now_monotonic": now_mono, "elapsed_s": now_mono - mono, "remaining_supervised_s": d_mono - now_mono,
                   "remaining_auth_monotonic_s": g["auth_deadline_monotonic"] - now_mono,
                   "remaining_auth_wall_s": (exp - now_utc).total_seconds(), "supervised_deadline_monotonic": d_mono,
                   "auth_deadline_monotonic": g["auth_deadline_monotonic"], "auth_expires_at": exp.isoformat(),
                   "now_utc": now_utc.isoformat(), "admission": m}
            if tamper and m == 5:
                rec = tamper(rec)
            self.put("%s/child_a%d_stdout.bin" % (R, m), (json.dumps(rec) + "\n").encode())
            self.put("%s/child_a%d_stderr.bin" % (R, m), b"")
        return self.state("NOT_STARTED_SPAWN_LATE", adm, d_mono, d_utc, exp, code=5), exp

    def test_spawn_late_five(self):
        launch = self.launch()
        state, exp = self.spawn_late(launch)
        pins = self.not_started("NOT_STARTED_SPAWN_LATE", 5)
        auth = {"expires_at": exp.isoformat()}
        out = self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
        self.assertEqual(out["class"], "四", out)
        refused = []
        for name, tamper in (("admission_number", lambda r: dict(r, admission=4)),
                             ("status", lambda r: {k: v for k, v in r.items() if k != "status"}),
                             ("expiry", lambda r: dict(r, auth_expires_at=(exp + timedelta(hours=1)).isoformat())),
                             ("auth_remainder", lambda r: dict(r, remaining_auth_monotonic_s=r["remaining_auth_monotonic_s"] + 0.5)),
                             ("a_mono", lambda r: dict(r, auth_deadline_monotonic=r["auth_deadline_monotonic"] + 30)),
                             ("failed_checks", lambda r: dict(r, failed_checks=["elapsed", "auth_wall"]))):
            self.setUp()
            state, _ = self.spawn_late(launch, tamper)
            with self.assertRaises(cl.Missing, msg=name):
                self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
            refused.append(name)
        self.setUp()
        state, _ = self.spawn_late(launch)
        state["runs"][R]["admissions"][0]["guard"]["remaining_auth_s"] += 0.6  # an admission guard off its replay
        with self.assertRaises(cl.Missing):
            self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
        refused.append("admission_guard_remainder")
        RESULTS["spawn_late"] = {"class": out["class"], "refused": refused}

    def test_rerun_one_monotonic_window(self):
        launch = self.launch()
        mono, utc = 2000.0, T0 + timedelta(seconds=999)
        g, d_mono, d_utc, exp = self.guard(launch, mono, utc)
        last = 19000
        steps = [{"update": u, "loss": 1.0} for u in range(1, last + 1)]
        diags = [{"kind": "step0_V0", "update": 0, "V0_ADE": 2.0}] + [
            {"kind": "validation", "update": u, "V0_ADE": 2.0 - u / 20000} for u in range(960, last + 1, 960)]
        fr = {"error": cl.BUDGET_ERROR, "phase": "training", "last_completed_update": last}
        self.put(R + "/failure_record.json", fr)
        self.put(R + "/steps.jsonl", jl(steps))
        self.put(R + "/diagnostics.jsonl", jl(diags + [dict(kind="failure", **fr)]))
        self.put(R + "/prefix_curve.json", {"validations": [{"update": d["update"], "V0_ADE": d["V0_ADE"]}
                                                            for d in diags[1:]]})
        self.put(R + "/child_a1_stdout.bin", b"")
        self.put(R + "/child_a1_stderr.bin", b"")
        adm = [{"admission": 1, "started_at_utc": utc.isoformat(), "started_monotonic": mono,
                # the wall clock stepped back 120 s during training: UTC end looks early, monotonic is authoritative
                "finished_at_utc": (utc + timedelta(seconds=57600 + 30 - 120)).isoformat(),
                "finished_monotonic": mono + 57630, "exit_code": 2, "guard": g, "overdue_terminated": False}]
        state = self.state("CHILD_FAILED", adm, d_mono, d_utc, exp, code=2)
        pins = {"status": "FAILED", "files": {"x": 1}, "gpu_evidence": {},
                "child_logs": {"child_a1_stdout.bin": 1, "child_a1_stderr.bin": 1}, "training_dir_present": True,
                "gpu_checks_dir_present": {"1": True}}
        auth = {"expires_at": exp.isoformat()}
        out = self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
        self.assertEqual(out["class"], "一", out)
        state["stop_sample"] = g  # a started run carries no stop sample
        with self.assertRaises(cl.Missing):
            self.run_cls(self.ctx(rerun=True), state, pins, launch, auth, 57600)
        RESULTS["rerun_one"] = out["class"]


class State(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.policy_path = self.root / "policy.json"

    def tearDown(self):
        self.tmp.cleanup()

    def decide(self, policy, classes, rerun_reports=None):
        policy = dict(policy, **{c.ORIGINAL_READBACK: {"status": "READBACK_PASS",
                                                      "readback_result": {"outcome": "COMPLETE"}}})
        self.policy_path.write_text(json.dumps(policy))

        def fake(policy_path, entry):
            if entry == c.ORIGINAL_READBACK:
                return {"readback_summary_sha256": "0" * 64,
                        "runs": {r: {"class": classes.get(r, "PASS"), "report_user": []} for r in c.LQ_RUN_IDS}}
            return rerun_reports[entry]
        with patch.object(st.classify, "classify", fake):
            return st.decide(self.policy_path, self.root)

    def rb(self, i, outcome="RUNNING_BY_READBACK", status="READBACK_PASS", tplan=TPLAN, **extra):
        plan = self.root / ("rb%d.json" % i)
        plan.write_bytes(c.canonical({"payload": {"target_entry": "a4_dr_lraw1001", "target_plan": tplan}}))
        row = {"status": status, "execution_forbidden": True, "active_action": None, "completed_action": "task-readback",
               "plan": {"path": str(plan), "sha256": c.digest(plan.read_bytes())}}
        if outcome is not None:
            row["readback_result"] = {"outcome": outcome}
        return dict(row, **extra)

    def failed_rb(self, i, stderr):
        rec = self.root / ("a4_dr_lraw1001_r%d" % i) / "ATTEMPT1"
        if rec.exists():  # a previous case of the same test wrote this record
            shutil.rmtree(rec)
        rec.mkdir(parents=True)
        (rec / "stdout.bin").write_bytes(b"")
        (rec / "stderr.bin").write_bytes(stderr)
        streams = {n: {"captured": True, "bytes": len(b), "sha256": c.digest(b)} for n, b in (("stdout", b""), ("stderr", stderr))}
        raw = json.dumps({"ssh_exit": 255, "transport_errors": [], "marker": MARK, "streams": streams}).encode()
        (rec / "SUMMARY.json").write_bytes(raw)
        return self.rb(i, outcome=None, status="READBACK_FAILED", result_summary_sha256=c.digest(raw))

    ACTIVE = {"completed_action": "task-launch", "remote_occupancy": "LAUNCHED", "plan": TPLAN, "task_marker": MARK}

    def test_selection_paths(self):
        self.assertEqual(self.decide({}, {})["outcome"], "SELECT_L")
        out = self.decide({}, {"lraw1001": "一", "lraw1002": "二"})
        self.assertEqual((out["outcome"], out["run_id"], out["k"]), ("NEXT_ATTEMPT", "lraw1001", 1))
        self.assertEqual(self.decide({}, {"lraw1002": "DEFINITE_FAIL"})["outcome"], "SELECT_Q")
        out = self.decide({}, {"lout1003": "四", "qraw1002": "三"})
        self.assertEqual((out["outcome"], out["run_id"]), ("NEXT_ATTEMPT", "qraw1002"))
        self.assertEqual(self.decide({}, {"lraw1001": "四", "qout1001": "DEFINITE_FAIL"})["outcome"], "STOP_3_4_3")
        RESULTS["selection"] = "ok"

    def test_reruns(self):
        released = {"a4_dr_lraw1001": {"remote_occupancy": "RELEASED",
                                       "terminal_by_readback": {"outcome": "COMPLETE", "readback_entry": "a4_dr_lraw1001_r1"}},
                    "a4_dr_lraw1001_r1": self.rb(1, "COMPLETE")}
        rep = {"a4_dr_lraw1001_r1": {"outcome": "COMPLETE", "runs": {"lraw1001": {"class": "一", "report_user": []}}}}
        self.assertEqual(self.decide(released, {"lraw1001": "一"}, rep)["outcome"], "STOPPED_EXHAUSTED")
        rep["a4_dr_lraw1001_r1"]["runs"]["lraw1001"]["class"] = "PASS"
        self.assertEqual(self.decide(released, {"lraw1001": "一"}, rep)["outcome"], "SELECT_L")
        out = self.decide({"a4_dr_lraw1001": self.ACTIVE}, {"lraw1001": "一"})
        self.assertEqual((out["outcome"], out["entry"], out["readback_index"]), ("AWAIT_READBACK", "a4_dr_lraw1001", 1))
        reserved = {"a4_dr_lraw1001": {"status": "LOCKED_NOT_STARTED", "attempts_started": 0}}
        out = self.decide(reserved, {"lraw1001": "一"})
        self.assertEqual((out["outcome"], out["k"]), ("NEXT_ATTEMPT", 2))
        certified = {"a4_dr_lraw1001": {"remote_occupancy": "RELEASED", "terminal_by_readback": {
            "outcome": "WATCHDOG_KILLED", "readback_entry": "a4_dr_lraw1001_r1"}},
                     "a4_dr_lraw1001_r1": self.rb(1, "WATCHDOG_KILLED")}
        crep = {"a4_dr_lraw1001_r1": {"outcome": "WATCHDOG_KILLED",
                                      "runs": {"lraw1001": {"class": "四", "report_user": []}}}}
        self.assertEqual(self.decide(certified, {"lraw1001": "一"}, crep)["outcome"], "SELECT_Q")
        # round 2 item 7: certified terminals go through the same re-verification as COMPLETE
        reports = {}
        for name, policy, reports_in in (
                ("certified_not_reverifiable", certified, {}),  # the classifier raises (KeyError in the stand-in)
                ("certified_outcome_differs", certified, {"a4_dr_lraw1001_r1": dict(crep["a4_dr_lraw1001_r1"],
                                                                                    outcome="COMPLETE")}),
                ("complete_outcome_differs", released, {"a4_dr_lraw1001_r1": dict(rep["a4_dr_lraw1001_r1"],
                                                                                  outcome="FAILED")})):
            out = self.decide(policy, {"lraw1001": "一"}, reports_in)
            self.assertEqual(out["outcome"], "REPORT_USER", (name, out))
            reports[name] = out["reason"][:60]
        RESULTS["reruns"] = {"terminal_reverification_refusals": reports}

    def test_ledger_accounting(self):  # code review round 1, item 6
        exc = {"lraw1001": "一"}
        awaits = {}
        out = self.decide({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": self.rb(1, "RUNNING_BY_READBACK")}, exc)
        awaits["after_running"] = (out["outcome"], out.get("readback_index"))
        out = self.decide({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": self.rb(1, "UNRESOLVED")}, exc)
        awaits["after_unresolved"] = (out["outcome"], out.get("readback_index"))
        connect = ("ssh: connect to host %s port 22: Connection timed out\n" % c.SSH_ENDPOINT).encode()  # this site
        out = self.decide({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": self.failed_rb(1, connect)}, exc)
        awaits["after_transport_connect"] = (out["outcome"], out.get("readback_index"))
        self.assertEqual(set(awaits.values()), {("AWAIT_READBACK", 2)}, awaits)
        reports = {}
        cases = {
            "reservation_of_passed_run": ({"a4_dr_lraw1001": {"status": "LOCKED_NOT_STARTED", "attempts_started": 0}}, {}),
            "r1_locked_unopened": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": {
                "status": "LOCKED_NOT_STARTED", "attempts_started": 0, "execution_forbidden": True}}, exc),
            "r1_open": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": {
                "status": "OPEN_ONCE", "attempts_started": 1, "execution_forbidden": False,
                "active_action": "task-readback"}}, exc),
            "r1_terminal_outcome_target_active": ({"a4_dr_lraw1001": self.ACTIVE,
                                                   "a4_dr_lraw1001_r1": self.rb(1, "COMPLETE")}, exc),
            "r1_failed_other": ({"a4_dr_lraw1001": self.ACTIVE,
                                 "a4_dr_lraw1001_r1": self.failed_rb(1, b"Traceback (most recent call last):\n")}, exc),
            "r1_targets_other_launch": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": self.rb(
                1, tplan={"path": "/t/other.json", "sha256": "2" * 64})}, exc),
            "r2_without_r1": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r2": self.rb(2)}, exc),
            "readback_without_task": ({"a4_dr_lraw1001_r1": self.rb(1)}, exc),
            "three_nonterminal": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1001_r1": self.rb(1),
                                   "a4_dr_lraw1001_r2": self.rb(2), "a4_dr_lraw1001_r3": self.rb(3)}, exc),
            "released_by_r1_with_r2": ({"a4_dr_lraw1001": {"remote_occupancy": "RELEASED", "terminal_by_readback": {
                "outcome": "COMPLETE", "readback_entry": "a4_dr_lraw1001_r1"}},
                "a4_dr_lraw1001_r1": self.rb(1, "COMPLETE"), "a4_dr_lraw1001_r2": self.rb(2, "COMPLETE")}, exc),
            "no_contact_with_readback": ({"a4_dr_lraw1001": {"status": "LOCKED_NOT_STARTED", "attempts_started": 0},
                                          "a4_dr_lraw1001_r1": self.rb(1)}, exc),
            "two_active_runs": ({"a4_dr_lraw1001": self.ACTIVE, "a4_dr_lraw1002": dict(
                self.ACTIVE, task_marker="a4_dr_lraw1002:1:" + "a" * 32)}, {"lraw1001": "一", "lraw1002": "二"}),
        }
        for name, (policy, classes) in cases.items():
            out = self.decide(policy, classes)
            reports[name] = out["outcome"]
            self.assertEqual(out["outcome"], "REPORT_USER", (name, out))
        RESULTS["ledger_accounting"] = {"await": awaits, "report_user": sorted(reports)}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
