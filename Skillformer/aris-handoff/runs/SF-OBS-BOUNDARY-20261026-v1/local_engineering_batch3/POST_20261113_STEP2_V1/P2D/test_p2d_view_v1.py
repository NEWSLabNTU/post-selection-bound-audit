# -*- coding: utf-8 -*-
"""Package 2d U path (server, CPU). Suite `p2dview`. PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 5 items 5 and 6;
carry-forward P2D_DESIGN_CARRY_FORWARD_V1 items 1 and 3.

Each World is a new attempt ledger (attempt_ledger_v1t) on the REAL calibration plan (ce286e9e, FIXTURES_P2D):
ucal_out_1001's first attempt is replayed byte-equal to the real ORIGINAL attempt (asserted), the extension record is
applied, and every later attempt carries synthetic accepted evidence from test_artifacts8_v1.Run (the producer that
follows the real writers' byte contracts, as chain1 and computeu4), bound to its own attempt id and request. The view
(u_extension_view_v1, real), the frozen compute_u_v4 (real; only its H arm, excerpt pin and preregistration source are
patched, as in computeu4: the H arm's real-data path needs the live handoff) and the binding (real, re-executing the
frozen tool in-process) then run unchanged. Entries for the ORIGINAL re-verification are the real r1/e1 copies.

5  k2 complete -> numeric U, check and binding; k2 timeout / NUMERIC / failed gate / exhausted retry / tier-B NOT_OOM ->
   bound STOPPED_REPORT (no U); pending INFRA_RETRY_ONCE, tier-B REGISTERED_OOM, out_1002 never started, awaiting and
   incomplete-before-reread evidence -> refused (no output); tier-B rulings survive the view byte-equal and give the
   class of the full history; a view while the ORIGINAL attempt is last -> refused, nothing written;
6  binding refused for: an output of another view (another selected attempt; a later failure removed; another row
   changed), another snapshot, an edited output or report, a view file changed after the check, a changed bundle, and
   a calibration_arm naming the ORIGINAL attempt or another retry count.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401

import attempt_ledger_v1t as L  # noqa: E402
import compute_u_v4 as v4  # noqa: E402
import e_attempt_schema_v1t as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import eng_gates_v2t as gates  # noqa: E402
import p2d_fixture_v1 as fx  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402
import test_compute_u_v4_v1 as tu  # noqa: E402  (helpers only: h_runs, EXCERPT_FILE)
import u_extension_view_v1 as uv  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

RESULTS = {}
O = sch.ORIGINAL
OUT1 = O["run_id"]
RUNS = {}
SNAP_M = {"snap_a.json": 2.51, "snap_b.json": 2.6}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def run_for(rid, aid, gate_fail=False):
    key = (rid, aid, gate_fail)
    if key not in RUNS:
        row = fx.plan_rows()[rid]
        RUNS[key] = a8.Run(updates=38400, head=row["head"], lr=3e-4, q="full", seed=row["seed"], attention="qk_rms",
                           attempt=aid, rescaled_at=(3, 7) if gate_fail else ())
    return RUNS[key]


def failure_record(run, kind):
    tf = a8.TrainerFailures
    if kind == "numeric":
        return tf.in_loop(None, run, "nonfinite_gradient_element")
    if kind == "oom":
        oom = {"update": 13, "phase": "forward", "check": "OutOfMemoryError", "tensors": [],
               "exception_types": list(a8.OOM_TYPES), "raised_by_check": False}
        return tf.other_record(None, run, "OTHER", "gpu_out_of_memory", oom, a8.OOM_MESSAGE)
    if kind == "memlike":
        cls, k, evidence, message = a8.other_evidence(RuntimeError("CUDA error: out of memory"), 13, "forward")
        return tf.other_record(None, run, cls, k, evidence, message)
    if kind == "timelimit":
        cls, k, evidence, message = a8.other_evidence(BoundaryError(a8.BUDGET), 13, "pre_step_check",
                                                      raised_by_check=True)
        return tf.other_record(None, run, cls, k, evidence, message)
    raise AssertionError(kind)


def patches(stack_test):
    def h_arm(snapshot):
        name = Path(snapshot).name
        return tu.h_runs(SNAP_M[name]), {"handoff": "synthetic", "snapshot": name}, None
    for patcher in (patch.object(v4, "check_pins", lambda: {"path": str(tu.EXCERPT_FILE), "sha256": v4.EXCERPT_SHA256}),
                    patch.object(v4, "h_arm", h_arm),
                    patch.object(v4, "preregistration_source",
                                 lambda: {"path": "/x/preregistration.json", "sha256": a8.PREREG})):
        patcher.start()
        stack_test.addCleanup(patcher.stop)


class World:
    """outcomes: {run_id: [outcome per attempt after the replayed ORIGINAL (out_1001) / the k1 paused (out_100x)]}.
    outcome: pass | gatefail | numeric | oom | memlike | timelimit | awaiting | incomplete; tier_b: {aid: value}."""

    def __init__(self, test, outcomes=None, tier_b=None, name="w"):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.fx = fx.restore(self.root / "fx")
        self.rows = fx.plan_rows()
        self.ledger_root = self.root / "ledger"
        self.led = L.Ledger(self.ledger_root, er.PLAN_SCHEMA_UCAL, fx.PLAN_SHA, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        self.rulings = {OUT1: {O["attempt_id"]: fx.extension()}}
        self.evidence = {}
        outcomes = dict({OUT1: ["pass"], "ucal_out_1002": ["pass"], "ucal_out_1003": ["pass"]}, **(outcomes or {}))
        for rid, row in sorted(self.rows.items()):
            self.led.register_plan(row)
            if rid == OUT1:
                self.replay_original(row)
            elif rid.startswith("ucal_raw"):
                self.attempt(row, "s2_k1_" + rid, "pass", "b1")
                continue
            else:
                self.attempt(row, "s2_k1_" + rid, "paused", "b1")
            for k, outcome in enumerate(outcomes.get(rid, []), 2):
                self.attempt(row, "s2_k%d_%s" % (k, rid), outcome, "b%d" % k)
        for aid, value in (tier_b or {}).items():
            last = self.history(OUT1)["attempts"][-1]
            assert last["attempt_id"] == aid
            self.rulings[OUT1][aid] = {"schema": sch.SCHEMA_RULING, "attempt_id": aid,
                                       "failure_record_sha256": last["failure"]["record_sha256"],
                                       "memory_like": sch.memory_like_label(last), "ruling": value,
                                       "user_reply_verbatim": "test reply", "replied_at_utc": "2026-11-16T01:00:00Z"}
        self.write_bundle()

    def r(self, rid):
        return self.rulings.get(rid)

    def history(self, rid):
        history, pending, _ = self.led.state(self.rows[rid], self.r(rid))
        assert pending is None
        return history

    def replay_original(self, row):
        real = fx.real_attempt()
        self.led.register_launch(row, O["attempt_id"], O["request_sha256"], "a4_s2u_ce286e9e_b1", "d" * 64)
        self.led.stage1(row, O["attempt_id"], dict(O["stage1"]), O["stage1"]["readback_entry"], "e" * 64)
        self.led.stage2(row, O["attempt_id"], "FAILED_ACCEPTED", O["stage2"]["evidence_entry"],
                        O["stage2"]["summary_sha256"], "f" * 64, failure=copy.deepcopy(real["failure"]))
        assert canonical(self.led.state(row)[0]["attempts"][0]) == canonical(real)

    def pin(self, name, raw):
        path = self.root / "ev" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return {"path": str(path), "sha256": sha(raw)}

    def attempt(self, row, aid, outcome, batch):
        rid = row["run_id"]
        rulings = self.r(rid)
        run = run_for(rid, aid, outcome == "gatefail")
        request = {"attempt_id": aid, "e_run_id": rid, "e_plan": {"path": "/x/ucal_plan.json", "sha256": fx.PLAN_SHA},
                   "training": run.spec, "codec": run.codec}
        request_raw = canonical(request)
        entry = "a4_s2u_ce286e9e_" + batch
        self.led.register_launch(row, aid, sha(request_raw), entry, sha(aid.encode()), rulings)
        status1 = "NOT_STARTED_PAUSED" if outcome == "paused" else (
            "COMPLETE" if outcome in ("pass", "gatefail", "awaiting", "incomplete") else "FAILED")
        r1 = entry + "_r1"
        self.led.stage1(row, aid, {"status": status1, "readback_entry": r1, "summary_sha256": "a" * 64}, r1,
                        sha(r1.encode()), rulings)
        if outcome in ("paused", "awaiting"):
            return
        e1 = entry + "_e1"
        if outcome == "incomplete":
            self.led.stage2(row, aid, "EVIDENCE_INCOMPLETE", e1, "b" * 64, sha(e1.encode()), rulings=rulings)
            return
        item = {"request": self.pin("req_%s.json" % aid, request_raw)}
        if outcome in ("pass", "gatefail"):
            gate = art.gate_projection(run.prov_raw, run.spec, a8.PREREG, run.attempt, run.codec)
            completion = {"schema": v4.COMPLETION_SCHEMA, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                          "parent_supervision": "SUCCESS", "child_exit_code": 0, "attempt_id": aid,
                          "request_sha256": sha(request_raw), "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                          "freeze_sha256": "3" * 64, "checkpoint_sha256": a8.CKPT,
                          "provenance_sha256": sha(run.prov_raw)}
            returned = run.complete_returned()
            self.led.stage2(row, aid, "COMPLETE_ACCEPTED", e1, "b" * 64, sha(e1.encode()), gate_inputs=gate,
                            rulings=rulings)
            item.update(completion=self.pin("cmp_%s.json" % aid, canonical(completion)), observed=a8.CKPT)
        else:
            record = failure_record(run, outcome)
            failure = art.failure_projection(run.record_raw(record), run.spec, a8.PREREG, run.attempt, run.codec)
            returned = run.trainer_returned(record)
            self.led.stage2(row, aid, "FAILED_ACCEPTED", e1, "b" * 64, sha(e1.encode()), failure=failure,
                            rulings=rulings)
            item.update(completion=None, observed=None)
        item["returned"] = {path: self.pin("ret_%s_%d" % (aid, i), raw)
                            for i, (path, raw) in enumerate(sorted(returned.items()))}
        self.evidence[rid] = {"request": item["request"], "completion": item["completion"],
                              "returned": item["returned"], "observed_checkpoint_sha256": item["observed"]}

    def write_bundle(self):
        histories = {rid: self.history(rid) for rid in self.rows}
        runs = {}
        for rid, history in histories.items():
            last = history["attempts"][-1] if history["attempts"] else None
            if (last is not None and not last["transport_failed"] and last["stage2"] is not None
                    and last["stage2"]["status"] in ("COMPLETE_ACCEPTED", "FAILED_ACCEPTED")
                    and rid in self.evidence):  # the replayed ORIGINAL has no synthetic evidence (view refuses first)
                runs[rid] = self.evidence[rid]
        rulings = {rid: v for rid, v in self.rulings.items() if v}
        self.histories = histories
        bundle = {"schema": v4.INPUTS_SCHEMA, "plan": {"path": str(self.fx["plan"]),
                                                      "sha256": sha(self.fx["plan"].read_bytes())},
                  "histories": self.pin("histories.json", canonical(histories)),
                  "rulings": self.pin("rulings.json", canonical(rulings)), "runs": runs}
        self.bundle = self.root / "INPUTS.json"
        self.bundle.write_bytes(canonical(bundle))
        for name in SNAP_M:
            (self.root / name).write_bytes(canonical({"snapshot": name}))

    def view(self, tag="view"):
        self.view_dir = self.root / tag
        self.check, _ = uv.view(str(self.bundle), str(self.ledger_root), str(self.fx["entries"]), str(self.view_dir))
        return self.check

    def compute(self, inputs=None, snapshot="snap_a.json", tag="u"):
        inputs = inputs or self.view_dir / "INPUTS.json"
        output, raw, report = v4.compute(str(self.root / snapshot), str(inputs))
        out, rep = self.root / (tag + "_output.json"), self.root / (tag + "_report.json")
        out.write_bytes(raw)
        rep.write_bytes(v4.canonical(report))
        return output, out, rep

    def bind(self, out, rep, snapshot="snap_a.json", check=None, tag="binding"):
        path = self.root / (tag + ".json")
        uv.bind(str(check or self.check), str(self.root / snapshot), str(out), str(rep), str(path))
        return json.loads(path.read_bytes())


class UPath(unittest.TestCase):
    def setUp(self):
        patches(self)

    def full_class(self, w):
        return gates.classify_calibration_row(fx.PLAN_SHA, w.rows[OUT1], w.histories[OUT1], w.rulings[OUT1])

    def test_numeric_u(self):
        w = World(self)
        check = json.loads(Path(w.view()).read_bytes())
        view_h = json.loads((w.view_dir / "histories.json").read_bytes())
        self.assertEqual([a["attempt_id"] for a in view_h[OUT1]["attempts"]], ["s2_k2_ucal_out_1001"])
        for rid in w.rows:  # every other history byte-equal
            if rid != OUT1:
                self.assertEqual(canonical(view_h[rid]), canonical(w.histories[rid]))
        self.assertFalse((w.view_dir / "rulings.json").exists())  # only the extension was there
        output, out, rep = w.compute()
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        binding = w.bind(out, rep)
        self.assertEqual((binding["status"], binding["U"], binding["recomputed_equal"]), ("U_SELECTED_H", 19200, True))
        self.assertEqual(check["removed"]["attempt_id"], O["attempt_id"])
        RESULTS["5_numeric_u"] = {"U": output["U"], "removed": check["removed"]["attempt_id"],
                                  "arm_last": output["calibration_arm"][OUT1]["last_attempt_id"]}

    def test_bound_stops(self):
        table = {}
        cases = {"k2_timeout": ({OUT1: ["timelimit"]}, None, "TIME_LIMIT"),
                 "k2_numeric": ({OUT1: ["numeric"]}, None, "NUMERIC"),
                 "k2_gate_failure": ({OUT1: ["gatefail"]}, None, "GATES"),
                 "k2_oom_k3_oom": ({OUT1: ["oom", "oom"]}, None, "INFRA_RETRY_SPENT"),
                 "k2_oom_k3_timeout": ({OUT1: ["oom", "timelimit"]}, None, "TIME_LIMIT"),
                 "k2_tier_b_not_oom": ({OUT1: ["memlike"]}, {"s2_k2_ucal_out_1001": "NOT_OOM"},
                                       "MEMORY_LIKE_RULED_NOT_OOM")}
        for name, (outcomes, tier_b, cause) in cases.items():
            with self.subTest(name):
                w = World(self, outcomes, tier_b)
                w.view()
                output, out, rep = w.compute()
                arm = output["calibration_arm"][OUT1]
                self.assertEqual((output["status"], output["U"], output["per_seed"]), ("STOPPED_REPORT", None, {}))
                self.assertEqual(arm["cause"], cause)
                full = self.full_class(w)  # the view gives the class of the full history (v2t, with the record)
                self.assertEqual((arm["class"], arm["cause"], arm["retries_used"], arm["last_attempt_id"]),
                                 (full["class"], full["cause"], full["retries_used"], full["last_attempt_id"]))
                if tier_b:
                    view_r = json.loads((w.view_dir / "rulings.json").read_bytes())
                    self.assertEqual(canonical(view_r[OUT1]["s2_k2_ucal_out_1001"]),
                                     canonical(w.rulings[OUT1]["s2_k2_ucal_out_1001"]))
                binding = w.bind(out, rep)
                self.assertEqual((binding["status"], binding["U"]), ("STOPPED_REPORT", None))
                table[name] = "%s %s; bound, U None" % (arm["class"], arm["cause"])
        RESULTS["5_bound_stops"] = table

    def test_refused_no_output(self):
        table = {}
        cases = {"k2_tier_a_oom_pending_retry": ({OUT1: ["oom"]}, None),
                 "k2_tier_b_registered_oom": ({OUT1: ["memlike"]}, {"s2_k2_ucal_out_1001": "REGISTERED_OOM"}),
                 "out_1002_never_started": ({"ucal_out_1002": []}, None),
                 "out_1003_never_started": ({"ucal_out_1003": []}, None),
                 "k2_awaiting_evidence": ({OUT1: ["awaiting"]}, None),
                 "k2_incomplete_before_reread": ({OUT1: ["incomplete"]}, None)}
        for name, (outcomes, tier_b) in cases.items():
            with self.subTest(name):
                w = World(self, outcomes, tier_b)
                w.view()
                with self.assertRaises(v4.URuleError) as caught:
                    w.compute()
                self.assertFalse((w.root / "u_output.json").exists())
                table[name] = str(caught.exception)[:100]
        RESULTS["5_refused"] = table

    def test_view_before_later_attempt(self):
        w = World(self, {OUT1: []})
        with self.assertRaises(uv.ViewError) as caught:
            w.view()
        self.assertFalse(w.view_dir.exists())
        RESULTS["5_view_before_later"] = str(caught.exception)[:100]


class Binding(unittest.TestCase):
    def setUp(self):
        patches(self)

    def refused(self, fn):
        with self.assertRaises(ValueError) as caught:
            fn()
        return str(caught.exception)[:100]

    def test_refusals(self):
        table = {}
        w = World(self)
        w.view()
        output, out, rep = w.compute()
        # another view: another selected attempt (k2 OOM, k3 pass)
        w2 = World(self, {OUT1: ["oom", "pass"]})
        w2.view()
        o2, out2, rep2 = w2.compute()
        self.assertEqual(o2["calibration_arm"][OUT1]["last_attempt_id"], "s2_k3_ucal_out_1001")
        table["another_selected_attempt"] = self.refused(lambda: w.bind(out2, rep2, tag="b1"))
        # another view: a later failure removed (the k2 OOM taken out of w2's view by hand)
        hist = json.loads((w2.view_dir / "histories.json").read_bytes())
        hist[OUT1]["attempts"] = [a for a in hist[OUT1]["attempts"] if a["attempt_id"] != "s2_k2_ucal_out_1001"]
        (w2.root / "edited").mkdir()
        h_raw = canonical(hist)
        (w2.root / "edited" / "histories.json").write_bytes(h_raw)
        inputs = json.loads((w2.view_dir / "INPUTS.json").read_bytes())
        inputs["histories"] = {"path": str(w2.root / "edited" / "histories.json"), "sha256": sha(h_raw)}
        (w2.root / "edited" / "INPUTS.json").write_bytes(canonical(inputs))
        o3, out3, rep3 = w2.compute(w2.root / "edited" / "INPUTS.json", tag="removed")
        self.assertEqual(o3["calibration_arm"][OUT1]["retries_used"], 0)
        table["later_failure_removed"] = self.refused(lambda: w2.bind(out3, rep3, tag="b2"))
        # another view: another row changed (raw_1001 failing its gate)
        w5 = WorldRawGateFail(self)
        w5.view()
        o5, out5, rep5 = w5.compute()
        self.assertEqual(o5["status"], "STOPPED_REPORT")
        table["another_row_changed"] = self.refused(lambda: w.bind(out5, rep5, tag="b3"))
        # another snapshot
        ob, outb, repb = w.compute(snapshot="snap_b.json", tag="snapb")
        self.assertEqual(ob["status"], "U_SELECTED_UMAX")
        table["output_of_another_snapshot"] = self.refused(lambda: w.bind(outb, repb, tag="b4"))
        table["bound_to_another_snapshot"] = self.refused(lambda: w.bind(out, rep, snapshot="snap_b.json", tag="b5"))
        # edited output / report
        edited = w.root / "edited_output.json"
        raw_out = out.read_bytes()
        self.assertIn(b'"U":19200', raw_out)
        edited.write_bytes(raw_out.replace(b'"U":19200', b'"U":38400'))
        table["edited_output"] = self.refused(lambda: w.bind(edited, rep, tag="b6"))
        edited_rep = w.root / "edited_report.json"
        edited_rep.write_bytes(rep.read_bytes() + b" ")
        table["edited_report"] = self.refused(lambda: w.bind(out, edited_rep, tag="b7"))
        # calibration_arm naming the ORIGINAL attempt / another retry count (the frozen tool's output doctored in place)
        real_compute = v4.compute

        def doctored(field, value):
            def fake(snapshot, inputs):
                output_, raw_, report_ = real_compute(snapshot, inputs)
                output_ = copy.deepcopy(output_)
                output_["calibration_arm"][OUT1][field] = value
                raw_ = canonical(output_)
                return output_, raw_, dict(report_, output_sha256=sha(raw_))
            return fake
        for field, value, label in (("last_attempt_id", O["attempt_id"], "arm_names_original"),
                                    ("retries_used", 1, "arm_other_retry_count")):
            with patch.object(v4, "compute", doctored(field, value)):
                od, outd, repd = w.compute(tag="doct_" + label)
                table[label] = self.refused(lambda: w.bind(outd, repd, tag="b_" + label))
        # the genuine output still binds; then a view file changed after the check; then a changed bundle
        binding = w.bind(out, rep, tag="ok")
        self.assertEqual(binding["U"], 19200)
        h = w.view_dir / "histories.json"
        original = h.read_bytes()
        h.write_bytes(original + b" ")
        table["view_file_changed"] = self.refused(lambda: w.bind(out, rep, tag="b8"))
        h.write_bytes(original)
        w.bundle.write_bytes(w.bundle.read_bytes() + b" ")
        table["bundle_changed"] = self.refused(lambda: w.bind(out, rep, tag="b9"))
        RESULTS["6_binding_refusals"] = table


class WorldRawGateFail(World):
    """raw_1001's attempt completes with two rescaled steps (a gate failure): another row changed."""

    def attempt(self, row, aid, outcome, batch):
        if row["run_id"] == "ucal_raw_1001":
            outcome = "gatefail"
        return World.attempt(self, row, aid, outcome, batch)


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
