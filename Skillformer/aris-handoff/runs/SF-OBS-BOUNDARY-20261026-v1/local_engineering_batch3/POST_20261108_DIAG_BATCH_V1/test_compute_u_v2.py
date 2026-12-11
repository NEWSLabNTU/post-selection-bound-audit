# -*- coding: utf-8 -*-
"""Tests for compute_u_v2 (run on the server: run_server_tests_v1.py ... computeu2).

Synthetic readback attempt directories only; no data, no GPU.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compute_u_v2 as cu  # noqa: E402

IDS = {"raw_waypoint": "lraw1001", "output_only_frozen_D": "lout1001"}


def flat_curve(overrides=None):
    """ADE per update: a smooth decreasing curve with per-update overrides."""
    ade = {u: 2.0 - u / 19200.0 for u in range(960, 19201, 960)}
    ade.update(overrides or {})
    return ade


def make_attempt(root, curves, *, status="READBACK_PASS", outcome="COMPLETE", selected="L", mutate=None,
                 entry=cu.READBACK_ENTRY, plan=cu.READBACK_PLAN_SHA256):
    attempt = Path(root) / "ATTEMPT1"
    rows = {}
    for head, run_id in IDS.items():
        validations = [{"update": u, "V0_ADE": a} for u, a in sorted(curves[head].items())]
        curve = {"schema": "skillformer_calibration_prefix_v1", "status": "CALIBRATION_PREFIX_ONLY",
                 "identity": {"head": head, "seed": 1001, "updates": 19200, "interval": 960},
                 "validations": validations}
        if mutate:
            mutate(head, curve, validations)
        raw = json.dumps(curve).encode("utf-8")
        (attempt / "RETURNED" / run_id).mkdir(parents=True)
        (attempt / "RETURNED" / run_id / "prefix_curve.json").write_bytes(raw)
        rows[run_id] = {"class": "COMPLETE", "gate": {"pass": True}, "validations": validations,
                        "evidence_sha256": {cu.CURVE_PIN: hashlib.sha256(raw).hexdigest()}}
    selection = {"selected": selected, "a4_calibration_runs": dict(IDS) if selected else None}
    summary = {"status": status, "entry": entry, "plan_sha256": plan,
               "verified": {"outcome": outcome, "runs": rows, "selection": selection}}
    (attempt / "SUMMARY.json").write_text(json.dumps(summary), encoding="utf-8")
    return attempt


class ComputeU(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = self.root / "U.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_ok(self, attempt):
        self.assertEqual(cu.main(str(attempt), str(self.out)), 0)
        return json.loads(self.out.read_text(encoding="utf-8"))

    def plateau(self, start):
        """Constant ADE from `start` on: improvement 0 for every t_k whose 0.75 t_k >= start."""
        return {u: 0.5 for u in range(start, 19201, 960)}

    def test_smallest_qualifying(self):
        curves = {h: flat_curve(self.plateau(8640)) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["qualifying_t_k"], [11520, 15360, 19200])
        self.assertEqual(result["smallest_qualifying_t_k_without_budget"], 11520)
        self.assertEqual(result["status"], "COMPUTED_PENDING_STAGE2_BUDGET")
        self.assertIsNone(result["final_U"])

    def test_both_runs_must_qualify(self):
        curves = {"raw_waypoint": flat_curve(self.plateau(8640)), "output_only_frozen_D": flat_curve(self.plateau(11520))}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["smallest_qualifying_t_k_without_budget"], 15360)

    def test_exact_threshold_does_not_qualify(self):
        over = self.plateau(14400)
        over.update({8640: 100.0, 11520: 99.0})  # (100 - 99) / 100 == 0.01 exactly: not < 0.01
        curves = {h: flat_curve(over) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        entry = next(e for e in result["candidates"] if e["t_k"] == 11520)
        self.assertEqual(entry["candidate"], "DOES_NOT_QUALIFY")
        self.assertEqual(result["smallest_qualifying_t_k_without_budget"], 19200)

    def test_negative_improvement_qualifies_and_is_disclosed(self):
        worse = {2880: 0.4, 3840: 0.6}
        curves = {h: flat_curve(worse) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["smallest_qualifying_t_k_without_budget"], 3840)
        self.assertIn({"t_k": 3840, "run_id": "lraw1001"}, result["negative_improvements_to_disclose"])

    def test_none_qualify(self):
        curves = {h: {u: 10.0 * 0.9 ** (u // 960) for u in range(960, 19201, 960)} for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["status"], "U_UNDETERMINED")
        self.assertEqual(result["qualifying_t_k"], [])

    def assert_refused(self, attempt, text):
        with self.assertRaises(cu.URuleError) as ctx:
            cu.main(str(attempt), str(self.out))
        self.assertIn(text, str(ctx.exception))
        self.assertFalse(self.out.exists())

    def test_no_selection(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, selected=None), "no candidate")

    def test_not_readback_pass(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, status="READBACK_FAILED"),
                            "READBACK_PASS")

    def test_outcome_not_complete(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, outcome="TIMED_OUT"), "COMPLETE")

    def test_pin_mismatch(self):
        attempt = make_attempt(self.root, {h: flat_curve() for h in IDS})
        path = attempt / "RETURNED/lraw1001/prefix_curve.json"
        path.write_bytes(path.read_bytes() + b" ")
        self.assert_refused(attempt, "readback pin")

    def test_gate_not_passed(self):
        attempt = make_attempt(self.root, {h: flat_curve() for h in IDS})
        summary = json.loads((attempt / "SUMMARY.json").read_text(encoding="utf-8"))
        summary["verified"]["runs"]["lout1001"]["gate"]["pass"] = False
        (attempt / "SUMMARY.json").write_text(json.dumps(summary), encoding="utf-8")
        self.assert_refused(attempt, "gates")

    def test_curve_differs_from_row(self):
        attempt = make_attempt(self.root, {h: flat_curve() for h in IDS})
        summary = json.loads((attempt / "SUMMARY.json").read_text(encoding="utf-8"))
        summary["verified"]["runs"]["lraw1001"]["validations"][3]["V0_ADE"] += 1e-9
        (attempt / "SUMMARY.json").write_text(json.dumps(summary), encoding="utf-8")
        self.assert_refused(attempt, "readback row")

    def test_incomplete_grid(self):
        def drop(head, curve, validations):
            if head == "raw_waypoint":
                validations.pop()
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, mutate=drop), "complete 960-step")

    def test_identity_head(self):
        def swap(head, curve, validations):
            curve["identity"]["head"] = "output_only_frozen_D"
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, mutate=swap), "identity")

    def test_zero_at_t_k_is_legal(self):
        # Codex item 1 example: ADE reaches 0 at 19,200; earlier candidates are still computed
        curves = {h: flat_curve({**self.plateau(8640), 19200: 0.0}) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["qualifying_t_k"], [11520, 15360])
        last = next(e for e in result["candidates"] if e["t_k"] == 19200)
        self.assertEqual(last["candidate"], "DOES_NOT_QUALIFY")  # 0.5 -> 0.0 is a 100% improvement
        self.assertEqual(result["status"], "COMPUTED_PENDING_STAGE2_BUDGET")

    def test_zero_denominator_below_smallest_qualifying(self):
        zero = {**self.plateau(8640), 5760: 0.0}  # denominator of t_k = 7,680 is 0 for both runs
        curves = {h: flat_curve(zero) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        entry = next(e for e in result["candidates"] if e["t_k"] == 7680)
        self.assertEqual(entry["candidate"], "UNDEFINED_PENDING_RULING")
        self.assertEqual(result["undefined_t_k_pending_ruling"], [7680])
        self.assertEqual(result["qualifying_t_k"], [11520, 15360, 19200])
        self.assertEqual(result["status"], "PENDING_RULING_ON_UNDEFINED_RATIO")

    def test_zero_denominator_above_smallest_qualifying(self):
        zero = {**self.plateau(5760), 11520: 0.0, 15360: 0.0}  # t_k 15,360 has denominator ADE(11,520) = 0
        curves = {h: flat_curve(zero) for h in IDS}
        result = self.run_ok(make_attempt(self.root, curves))
        self.assertEqual(result["smallest_qualifying_t_k_without_budget"], 7680)
        self.assertIn(15360, result["undefined_t_k_pending_ruling"])
        self.assertEqual(result["status"], "COMPUTED_PENDING_STAGE2_BUDGET")

    def test_one_run_fails_other_undefined(self):
        raw = flat_curve({**self.plateau(8640), 5760: 0.0})       # undefined at 7,680
        out = flat_curve({5760: 1.0, 7680: 0.5})                  # 50% improvement: fails at 7,680
        result = self.run_ok(make_attempt(self.root, {"raw_waypoint": raw, "output_only_frozen_D": out}))
        entry = next(e for e in result["candidates"] if e["t_k"] == 7680)
        self.assertEqual(entry["candidate"], "DOES_NOT_QUALIFY")

    def test_negative_ade_refused(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve({2880: -0.1}) for h in IDS}), "non-negative")

    def test_not_registered_readback(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, entry="a4_diagt_readback_w0153"),
                            "registered")
        self.assert_refused(make_attempt(self.root / "p", {h: flat_curve() for h in IDS}, plan="0" * 64), "registered")

    def test_running_by_readback_refused(self):
        self.assert_refused(make_attempt(self.root, {h: flat_curve() for h in IDS}, outcome="RUNNING_BY_READBACK"),
                            "COMPLETE")

    def test_output_exists(self):
        attempt = make_attempt(self.root, {h: flat_curve() for h in IDS})
        self.out.write_text("x")
        with self.assertRaises(cu.URuleError) as ctx:
            cu.main(str(attempt), str(self.out))
        self.assertIn("output exists", str(ctx.exception))
        self.assertEqual(self.out.read_text(), "x")

    def test_rule_text_matches_registration(self):
        prereg = Path(__file__).resolve().parents[4] / "config" / "preregistration.json"
        if not prereg.is_file():
            self.skipTest("preregistration not mirrored in this test upload")
        value = json.loads(prereg.read_text(encoding="utf-8"))
        registered = value["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]["updates_U"]
        self.assertEqual(registered, cu.U_RULE_VERBATIM)


if __name__ == "__main__":
    os.environ.setdefault("PYTHONHASHSEED", "0")
    unittest.main(verbosity=2)
