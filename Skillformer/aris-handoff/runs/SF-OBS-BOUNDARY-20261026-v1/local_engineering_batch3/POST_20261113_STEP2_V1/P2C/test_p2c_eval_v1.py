# -*- coding: utf-8 -*-
"""The E-nf entry formal_enf_eval_v1 on the 241 controls, V0 store and codec-1 (package 2c; PACKAGE2C_ENF_DESIGN_V3.md
section 7 tests 1, 2, 3a, 3, 4 and the deadline cases of P2C_DESIGN_CARRY_FORWARD_V1 item 1; suite `p2ceval`, server,
CPU).

Setup (test-only, labelled): p2c_fixture_v1.World on the Q-b path, every row passing, except that four rows carry
checkpoints saved from the REAL SceneModel (formal_native_model_v4, attention qk_rms) built from the deployed model
sources: a raw_waypoint row (q full), an output_only row (q full), an ego_only row and a raw row whose state has a NaN
weight; a fifth raw row has a state with one key removed. prepare_enf_v1 runs in its own process; the E-nf modules
are imported from the assembled bundle only, and the scope comes from the REAL stage v21 run_scope (enf_gate).
Declared patches: none in tests 1, 2, 3a; in test 3 the targets are restricted to the model rows and V0 to its first 8
records (a slice of the REAL InputSequence) on the CPU device; in test 5 bounded_call / check_budget are replaced
in-process to place a deadline at acceptance and before publication, and the REAL bounded_call (spawn) ends a
sleeping stub at a 4 s deadline.
1  enf_gate accepts the generated request; refuses: roles [D0, V0], a D0 artifact, another purpose, a target outside
   the locked path, a wrong checkpoint layout, a target also listed as unevaluable, missing coverage, an expired
   authorization, a plan pin mismatch, a codec producer V0 other than the loaded V0, another attempt-id form;
   boundary v17's training common_gate refuses the E-nf request and policy.
2  Loader: with the E-nf policy the V0 manifests authenticate; D0 is refused.
3a Codec: the FROZEN load_codec_checkpoint on codec_view(scope) loads codec-1; refused: another D0 producer SHA,
   another freeze, a historical (old-asset) codec SHA.
3  Worker (evaluate_targets with model_builder): strict loads of raw / output_only / ego_only states, counts 0/8;
   the NaN state counts 8/8; a missing key gives UNEVALUABLE_ERROR; a wrong SHA (same size) and another size give
   UNEVALUABLE_PIN_MISMATCH; a malformed prediction shape gives UNEVALUABLE_ERROR (CountError) and the next target
   still runs; nothing is written; a deadline between targets and one inside a batch escape as EnfDeadline.
4  Receipt: a 36-target report with 400-character reasons fits under 64 KiB; an oversized one does not.
5  Parent deadlines: a deadline at acceptance and one before publication leave no receipt and a failure record; the
   REAL bounded_call ends a worker that outlives its deadline (no receipt, failure record).
"""
from __future__ import annotations

import copy
import io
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
sys.path.insert(0, str(HERE))
import p2c_fixture_v1 as fx  # noqa: E402

import torch  # noqa: E402

import e_roster_v2 as er  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

torch.set_num_threads(4)
RESULTS = {}
W = {}


def sha(raw):
    return fx.sha(raw)


def state_bytes(state):
    buffer = io.BytesIO()
    torch.save(state, buffer)
    return buffer.getvalue()


class Head:
    """The first n records of a REAL InputSequence (declared slice)."""

    def __init__(self, seq, n):
        self.seq, self.n = seq, n

    def __len__(self):
        return self.n

    def __getitem__(self, item):
        assert isinstance(item, slice)
        return self.seq[slice(*item.indices(self.n))]


def setUpModule():
    tmp = tempfile.TemporaryDirectory()
    W["tmp"] = tmp
    w = fx.World(tmp.name)
    w.register_qb()
    W["w"] = w
    import formal_native_model_v2 as native2
    import formal_native_model_v4 as native4
    ns, config = native2.native_types(w.t_request["model_sources"])
    path_rows = {}
    for segment in fx.PATH_SEGMENTS_QB:
        for rid, row in w.rows(segment).items():
            path_rows[rid] = row
    settled = {rid for rid in w.rows("Q1")}
    free = {rid: row for rid, row in path_rows.items() if rid not in settled}

    def pick(cond, taken):
        return next(rid for rid in sorted(free) if cond(free[rid]) and rid not in taken)
    taken = set()
    raw_full = pick(lambda r: r["head"] == er.R and r["q"] == "full", taken)
    taken.add(raw_full)
    out_full = pick(lambda r: r["head"] == er.O and r["q"] == "full", taken)
    taken.add(out_full)
    ego = pick(lambda r: r["q"] == "ego_only" and r["head"] in (er.R, er.O), taken)
    taken.add(ego)
    nan_row = pick(lambda r: r["head"] == er.R, taken)
    taken.add(nan_row)
    missing = pick(lambda r: r["head"] == er.R, taken)
    taken.add(missing)
    states = {}
    torch.manual_seed(7)
    for rid in (raw_full, out_full, ego, nan_row, missing):
        row = free[rid]
        codec = ns["TrajectoryVAE"]() if row["head"] != er.R else None
        model = native4.SceneModel(ns, config, row["q"], row["head"], codec, attention="qk_rms")
        states[rid] = {k: v.detach().clone() for k, v in model.state_dict().items()}
    first = next(k for k, v in states[nan_row].items() if v.dtype.is_floating_point and v.numel() > 0)
    states[nan_row][first] = torch.full_like(states[nan_row][first], float("nan"))
    states[missing].pop(sorted(states[missing])[-1])
    for rid, state in states.items():
        w.ckpt[rid] = state_bytes(state)
    w.settle_default(("Q1c", "Q2b", "Edet_Qb"))
    files = w.prepare_subprocess(w.config(), w.tmp / "prep")
    entry = json.loads(files["PREPARE_MANIFEST.json"])["entry"]
    bundle = w.assemble(files, entry)
    sys.path.insert(0, str(bundle))
    import a4_remote_stage_v21 as stage
    import formal_enf_eval_v1 as enf
    assert Path(enf.__file__).parent == bundle, "the E-nf entry was not imported from the bundle"
    spec = json.loads(files["task/task_spec.json"])
    stage.load_closure(spec)
    scope, run = stage.run_scope(spec, 0)
    W.update(stage=stage, enf=enf, spec=spec, scope=scope, files=files, bundle=bundle, entry=entry,
             rows={"raw_full": raw_full, "out_full": out_full, "ego": ego, "nan": nan_row, "missing": missing},
             ns=ns, config=config)


def tearDownModule():
    W["tmp"].cleanup()


class Gate(unittest.TestCase):
    def mutated(self, req_fn=None, auth_fn=None):
        enf, scope = W["enf"], W["scope"]
        data, hashes = dict(scope["data"]), dict(scope["hashes"])
        request = json.loads(data["request"])
        policy = json.loads(data["policy"])
        if req_fn:
            req_fn(request)
        data["request"] = canonical(request)
        hashes["request"] = sha(data["request"])
        auth = policy["calibration_pilot"]
        auth["request_sha256"] = hashes["request"]
        if auth_fn:
            auth_fn(auth)
        data["policy"] = canonical(policy)
        hashes["policy"] = sha(data["policy"])
        return enf.enf_gate(data, hashes, Path(scope["output"]))

    def refused(self, pattern, req_fn=None, auth_fn=None):
        with self.assertRaisesRegex(Exception, pattern):
            self.mutated(req_fn, auth_fn)

    def test_1_gate(self):
        scope = self.mutated()
        self.assertEqual(scope["request"]["attempt_id"], "s2n_k1_enf")
        request = W["scope"]["request"]
        t0 = request["targets"][0]
        other = next(r["run_id"] for r in W["w"].plan["segments"]["Q2a"]["rows"])

        def roles(a):
            a["roles"] = ["D0", "V0"]

        def d0(r):
            r["data_artifacts"]["D0"] = copy.deepcopy(r["data_artifacts"]["V0"])

        def purpose(a):
            a["purpose"] = "engineering_coverage_E"

        def outside(r):
            r["targets"][0]["run_id"] = other

        def layout(r):
            r["targets"][0]["checkpoint"]["path"] = r["targets"][0]["checkpoint"]["path"].rsplit("/", 1)[0] + "/other.pt"

        def both(r):
            r["unevaluable"].append({"run_id": t0["run_id"], "status": "UNEVALUABLE_NOT_STARTED", "reason": "x",
                                     "segment": t0["segment"], "e_class": "NOT_STARTED", "e_attempt_id": None,
                                     "outstanding": []})

        def gap(r):
            r["targets"].pop()

        def expired(a):
            a["expires_at"] = (datetime.now(timezone.utc) - timedelta(minutes=1)).replace(microsecond=0).isoformat()

        def plan_pin(r):
            r["e_plan"]["sha256"] = "0" * 64

        def producer_v0(r):
            r["codec_producer_data"]["V0"]["inputs"]["sha256"] = "1" * 64

        def attempt(r):
            r["attempt_id"] = "s2_k1_enf"
        cases = [("V0-only", None, roles), ("V0 inputs and targets only", d0, None), ("V0-only", None, purpose),
                 ("not a locked-path row", outside, None), ("not the E layout", layout, None),
                 ("appears twice", both, None), ("cover the locked path exactly", gap, None),
                 ("approval expired", None, expired), ("(?i)sha|differ|digest|hash", plan_pin, None),
                 ("codec producer's V0 identity differs", producer_v0, None), ("s2n_k<k>_enf", attempt, None)]
        for pattern, req_fn, auth_fn in cases:
            with self.subTest(pattern=pattern):
                self.refused(pattern, req_fn, auth_fn)
        import formal_training_boundary_v17 as boundary
        with self.assertRaises(Exception):
            boundary.common_gate(W["scope"]["data"], W["scope"]["hashes"], Path(W["scope"]["output"]),
                                 "calibration_pilot")
        RESULTS["gate"] = {"refusals": len(cases) + 1}


class Loader(unittest.TestCase):
    def test_2_loader(self):
        from formal_data_load_v5 import authenticated_manifest
        scope = W["scope"]
        for kind in ("inputs", "targets"):
            authenticated_manifest(scope["data"], scope["hashes"], role="V0", authorization_key="calibration_pilot",
                                   kind=kind)
        with self.assertRaisesRegex(Exception, "role is not authorized|D0"):
            authenticated_manifest(scope["data"], scope["hashes"], role="D0", authorization_key="calibration_pilot",
                                   kind="inputs")
        RESULTS["loader"] = "V0 ok, D0 refused"


class Codec(unittest.TestCase):
    def test_3a_codec(self):
        import formal_training_boundary_v17 as boundary
        enf, scope, ns = W["enf"], W["scope"], W["ns"]
        request = scope["request"]
        codec = boundary.load_codec_checkpoint(enf.codec_view(scope), ns["TrajectoryVAE"](), request["codec"])
        self.assertFalse(codec.training)
        bad_d0 = copy.deepcopy(scope)
        bad_d0["request"]["codec_producer_data"]["D0"]["inputs"]["sha256"] = "2" * 64
        with self.assertRaisesRegex(Exception, "provenance binding differs"):
            boundary.load_codec_checkpoint(enf.codec_view(bad_d0), ns["TrajectoryVAE"](), request["codec"])
        bad_freeze = dict(scope, hashes=dict(scope["hashes"], freeze="3" * 64))
        with self.assertRaisesRegex(Exception, "provenance binding differs"):
            boundary.load_codec_checkpoint(enf.codec_view(bad_freeze), ns["TrajectoryVAE"](), request["codec"])
        old = dict(request["codec"], sha256=scope["old_sha256"][0])
        with self.assertRaisesRegex(Exception, "historical asset"):
            boundary.load_codec_checkpoint(enf.codec_view(scope), ns["TrajectoryVAE"](), old)
        RESULTS["codec"] = "frozen loader on the view: loads; D0 SHA, freeze and old-asset refused"


class Worker(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        enf, scope = W["enf"], W["scope"]
        from formal_data_load_v5 import InputSequence
        cls.seq = InputSequence(scope["data"], scope["hashes"], role="V0", authorization_key=enf.AUTH_KEY)
        cls.inputs = Head(cls.seq, 8)
        cls.device = torch.device("cpu")

    def scope_for(self, rids, mutate=None):
        scope = W["scope"]
        targets = [copy.deepcopy(t) for t in scope["request"]["targets"] if t["run_id"] in rids]
        if mutate:
            mutate(targets)
        return dict(scope, request=dict(scope["request"], targets=targets))

    def run_targets(self, scope, check=lambda: None, builder=None):
        enf = W["enf"]
        build = builder or enf.model_builder(scope, W["ns"], W["config"], self.device)
        return enf.evaluate_targets(scope, self.inputs, 8, self.device, check, build)

    def tree(self):
        return sorted(str(p) for p in Path(W["w"].tmp).rglob("*"))

    def test_3_worker(self):
        rows = W["rows"]
        before = self.tree()
        scope = self.scope_for(set(rows.values()))
        out = self.run_targets(scope)
        for key in ("raw_full", "out_full", "ego"):
            self.assertEqual((out[rows[key]]["status"], out[rows[key]]["numerator"], out[rows[key]]["denominator"]),
                             ("EVALUATED", 0, 8), key)
        self.assertEqual((out[rows["nan"]]["status"], out[rows["nan"]]["numerator"]), ("EVALUATED", 8))
        self.assertEqual(out[rows["missing"]]["status"], "UNEVALUABLE_ERROR")
        self.assertIn("RuntimeError", out[rows["missing"]]["reason"])
        self.assertEqual(self.tree(), before, "the target loop wrote a file")
        junk = next(t["run_id"] for t in W["scope"]["request"]["targets"] if t["run_id"] not in rows.values()
                    and t["category"] == "PRODUCT")  # synthetic bytes that match their pin: not a checkpoint
        res = self.run_targets(self.scope_for({junk}))
        self.assertEqual(res[junk]["status"], "UNEVALUABLE_ERROR")
        raw_path = Path(next(t for t in scope["request"]["targets"] if t["run_id"] == rows["raw_full"])["checkpoint"]["path"])
        original = raw_path.read_bytes()
        try:
            flipped = bytearray(original)
            flipped[-1] ^= 1
            raw_path.write_bytes(bytes(flipped))
            res = self.run_targets(self.scope_for({rows["raw_full"]}))
            self.assertEqual((res[rows["raw_full"]]["status"], res[rows["raw_full"]]["reason"]),
                             ("UNEVALUABLE_PIN_MISMATCH", "SHA-256 differs from the pin"))
            raw_path.write_bytes(original + b"x")
            res = self.run_targets(self.scope_for({rows["raw_full"]}))
            self.assertEqual(res[rows["raw_full"]]["status"], "UNEVALUABLE_PIN_MISMATCH")
        finally:
            raw_path.write_bytes(original)
        enf = W["enf"]
        real = enf.model_builder(W["scope"], W["ns"], W["config"], self.device)

        class Bad:
            def predict(self, packed):
                return (torch.zeros(3, 30, 2),)

        def builder(target, raw):
            return Bad() if target["run_id"] == rows["raw_full"] else real(target, raw)
        res = self.run_targets(self.scope_for({rows["raw_full"], rows["ego"]}), builder=builder)
        self.assertEqual(res[rows["raw_full"]]["status"], "UNEVALUABLE_ERROR")
        self.assertIn("CountError", res[rows["raw_full"]]["reason"])
        self.assertEqual(res[rows["ego"]]["status"], "EVALUATED")
        RESULTS["worker"] = {k: out[v]["status"] for k, v in rows.items()}

    def lifetime_run(self, loop):
        """Four targets in this order: a real model (success), a callback whose prediction raises, a build that
        raises, a real model (valid successor). Returns (live earlier objects at each build, statuses)."""
        import weakref
        enf, rows = W["enf"], W["rows"]
        real = enf.model_builder(W["scope"], W["ns"], W["config"], self.device)
        targets = {t["run_id"]: t for t in W["scope"]["request"]["targets"]}
        junk = [r for r in sorted(targets) if r not in rows.values() and targets[r]["category"] == "PRODUCT"][:2]
        order = [rows["raw_full"], junk[0], junk[1], rows["ego"]]
        live, seen = weakref.WeakSet(), []

        class Raising:
            def predict(self, packed):
                raise RuntimeError("test: prediction failure after the callback exists")

        def builder(target, raw):
            seen.append(len(live))
            k = len(seen) - 1
            if k == 2:
                raise RuntimeError("test: model build failure")
            obj = Raising() if k == 1 else real(target, raw)
            live.add(obj)
            return obj
        scope = dict(W["scope"], request=dict(W["scope"]["request"], targets=[copy.deepcopy(targets[r]) for r in order]))
        res = loop(scope, self.inputs, 8, self.device, lambda: None, builder)
        return seen, [res[r]["status"] for r in order], len(live)

    def test_3e_model_lifetime(self):
        """Code review round 1 B1 regression on the REAL target loop (CPU, weak references, no gc call in the test):
        at every build no earlier model or callback object is alive, and the valid successor still evaluates."""
        enf = W["enf"]
        seen, statuses, left = self.lifetime_run(enf.evaluate_targets)
        self.assertEqual(seen, [0, 0, 0, 0])
        self.assertEqual(statuses, ["EVALUATED", "UNEVALUABLE_ERROR", "UNEVALUABLE_ERROR", "EVALUATED"])
        self.assertEqual(left, 0)
        import enf_count_v1 as count
        from formal_native_model_v4 import pack_inputs
        from formal_s6_train_v8 import EVAL_BATCH

        def old_loop(scope, inputs, n_records, device, check, build_model):  # the reviewed round-1 loop, verbatim logic
            out = {}
            for target in scope["request"]["targets"]:
                check()
                rid = target["run_id"]
                raw, problem = enf._read_checkpoint(target["checkpoint"])
                try:
                    model = build_model(target, raw)

                    def predict(batch, model=model):
                        check()
                        return model.predict(pack_inputs(batch, device))[0]
                    counted = count.count_target(predict, inputs, n_records, EVAL_BATCH)
                except enf.ORDINARY_ERRORS + (count.CountError,) as exc:
                    out[rid] = {"status": "UNEVALUABLE_ERROR", "reason": str(exc)}
                    continue
                finally:
                    model = None
                out[rid] = dict(counted)
            return out
        old_seen, old_statuses, _ = self.lifetime_run(old_loop)
        self.assertGreater(max(old_seen), 0, "sensitivity control: the old loop must show the retained model")
        RESULTS["model_lifetime"] = {"fixed": seen, "old_loop_control": old_seen, "statuses": statuses}

    def test_3d_deadlines(self):
        enf, rows = W["enf"], W["rows"]
        scope = self.scope_for({rows["raw_full"], rows["ego"]})
        calls = {"n": 0}

        def between(limit):
            def check():
                calls["n"] += 1
                if calls["n"] >= limit:
                    raise enf.EnfDeadline("test deadline")
            return check
        calls["n"] = 0
        with self.assertRaises(enf.EnfDeadline):  # first check of the second target
            self.run_targets(scope, check=between(3))
        calls["n"] = 0
        with self.assertRaises(enf.EnfDeadline):  # the predict wrapper's check inside the first target
            self.run_targets(scope, check=between(2))
        RESULTS["deadline_child"] = "between targets and inside a batch: EnfDeadline escapes, no report"


class Receipt(unittest.TestCase):
    def test_4_receipt(self):
        enf = W["enf"]
        scope = W["scope"]
        request = scope["request"]
        counted = {t["run_id"]: {"category": t["category"], "segment": t["segment"], "e_class": t["e_class"],
                                 "e_attempt_id": t["e_attempt_id"], "outstanding": list(t["outstanding"]),
                                 "checkpoint_sha256": t["checkpoint"]["sha256"], "status": "UNEVALUABLE_ERROR",
                                 "reason": "R" * 400} for t in request["targets"]}
        report = enf.build_report(scope, counted, 1000)
        raw = canonical(dict(report, device="cuda:0", torch_version=torch.__version__))
        receipt = enf.receipt_bytes(scope, raw, "4" * 64)
        self.assertLessEqual(len(receipt), enf.RECEIPT_CAP)
        self.assertEqual(len(request["targets"]) + len(request["unevaluable"]), 36)
        big = dict(report, device="x" * (70 << 10), torch_version="t")
        self.assertGreater(len(enf.receipt_bytes(scope, canonical(big), "4" * 64)), enf.RECEIPT_CAP)
        RESULTS["receipt"] = {"rows": 36, "bytes": len(receipt), "cap": enf.RECEIPT_CAP}


class Parent(unittest.TestCase):
    def fresh_scope(self, tag):
        scope = copy.deepcopy(W["scope"])
        out = Path(W["w"].tmp) / ("parent_" + tag) / "training"
        out.parent.mkdir()
        scope["output"] = str(out)
        return scope

    def writer(self):
        enf = W["enf"]

        def call(worker, args, deadline):
            scope = args[0]
            out = Path(scope["output"])
            out.mkdir()
            report = canonical({"schema": enf.REPORT_SCHEMA, "test": True})
            prov = canonical({"schema": "skillformer_enf_provenance_v1", "test": True})
            (out / enf.REPORT_NAME).write_bytes(report)
            (out / enf.PROVENANCE_NAME).write_bytes(prov)
            return {"status": "CANDIDATE_WRITTEN", "report_sha256": sha(report), "provenance_sha256": sha(prov)}
        return call

    def test_5_parent_deadlines(self):
        enf = W["enf"]
        import formal_data_supervisor_v3 as supervisor
        import formal_training_boundary_v17 as boundary
        real_budget = boundary.check_budget
        for label, fail_at in (("acceptance", 1), ("publication", 2)):
            scope = self.fresh_scope(label)
            calls = {"n": 0}

            def budget(deadline, expires_at, fail_at=fail_at, calls=calls):
                calls["n"] += 1
                if calls["n"] == fail_at:
                    raise ValueError("training time budget exceeded (test deadline at %s)" % label)
                return real_budget(deadline, expires_at)
            with patch.object(supervisor, "bounded_call", self.writer()), patch.object(boundary, "check_budget", budget):
                with self.assertRaisesRegex(ValueError, "test deadline"):
                    enf.supervise_and_accept_enf(scope, time.monotonic() + 600)
            out = Path(scope["output"])
            self.assertFalse((out / enf.RECEIPT_NAME).exists() or (out / ".completion.pending").exists()
                             and fail_at == 1)
            self.assertFalse((out / enf.RECEIPT_NAME).exists())
            self.assertTrue((out / enf.FAILURE_NAME).exists())
        scope = self.fresh_scope("hard")
        Path(scope["output"]).mkdir()
        import p2c_worker_stub_v1 as stub
        with patch.object(enf, "enf_worker", stub.sleeping_worker):
            started = time.monotonic()
            with self.assertRaisesRegex(Exception, "time budget exceeded|terminated"):
                enf.supervise_and_accept_enf(scope, time.monotonic() + 4)
            self.assertLess(time.monotonic() - started, 60)
        out = Path(scope["output"])
        self.assertFalse((out / enf.RECEIPT_NAME).exists())
        self.assertTrue((out / enf.FAILURE_NAME).exists())
        RESULTS["deadline_parent"] = "acceptance, publication and the real bounded_call: no receipt, failure record"


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
