# -*- coding: utf-8 -*-
"""compute_u_v4 (amendment v6.1 doubling test) on synthetic calibration evidence (server, CPU). Suite `computeu4`.

The H arm's real-data path (compute_u_v3's reviewed handoff and readback verification) needs the local ledger and
readbacks; it is exercised by the recorded dry run (U_V4_H_ARM_DRYRUN_FINAL_20261114.json) and replaced here by six
synthetic accepted H runs. Everything after that is real: the 2H arm is six 38,400-update calibration runs built with
test_artifacts8_v1.Run (the producer that follows the real writers' byte contracts), frozen attempt histories
(e_attempt_schema_v1), eng_gates_v2.classify_calibration (item 6 gates, item 7 handling), artifacts v8 re-verification
of EVERY accepted row (completed or failed) before any outcome, and the decision. Outputs are fed to the approved
u_approval_check_v2 (its tool pin patched to this tool's SHA), which must accept them with the same U.

Covered:
- decide() equals u_approval_check_v2.recompute; the exact boundary G == 0.01 (m_H 100.0, m_2H 99.0) gives U = 38,400;
  negative g; m earliest on ties; incomplete grid, int and negative values refused;
- U = 19,200 and U = 38,400 end to end through u_approval_check_v2; deterministic bytes; report bound to the output;
- verified stops (Codex ATTEMPT10 blocking 1): a genuine gate failure (rescaled steps, consistently bound) and a genuine
  NUMERIC failure (trainer-written record, failed_run_evidence) give STOPPED_REPORT with the verified class;
  m(19,200) = 0 gives STOPPED_REPORT;
- refused (no output, no instability asserted): a history-only gate change that turns PASS into a stability failure;
  a NUMERIC history with successful raw evidence; a NUMERIC history with missing evidence; a pending row; history gate
  inputs that differ from the evidence; a request of another attempt; a receipt for another request; a provenance other
  than the receipt's; an observed checkpoint other than the receipt's; a plan binding another excerpt; another
  preregistration.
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
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import compute_u_v4 as v4  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402  (helpers; its TestCases are not collected here)
import test_rules_v2 as t2  # noqa: E402
import u_approval_check_v2 as ua  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
EXCERPT_FILE = P1 / "SERVER_FIXTURES_S2" / "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"
RUNS, GATE_FAIL_RUNS = {}, {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rows():
    return {row["run_id"]: row for row in t2.cal_rows()}


def make_run(row, rescaled_at=()):
    return a8.Run(updates=38400, head=row["head"], lr=3e-4, q="full", seed=row["seed"], attention="qk_rms",
                  attempt="a00_" + row["run_id"], rescaled_at=rescaled_at)


def cal_run(run_id, gate_fail=False):
    """Accepted 38,400-update runs (built once): m(38,400) = 2.5 at 38,400; gate_fail adds two rescaled steps."""
    cache = GATE_FAIL_RUNS if gate_fail else RUNS
    if run_id not in cache:
        cache[run_id] = make_run(rows()[run_id], (3, 7) if gate_fail else ())
    return cache[run_id]


def h_runs(m_h):
    out = {}
    for head in v4.HEADS:
        for seed in v4.SEEDS:
            run_id = v4.h_run_id(head, seed)
            value = m_h(head, seed) if callable(m_h) else m_h
            out[run_id] = {"run_id": run_id, "head": head, "seed": seed, "prefix_curve_sha256": "1" * 64, "m": value,
                           "m_update": 19200, "source": {"site": "synthetic"}, "request_training": {}}
    return out


class Bundle:
    """mode per run: pass | empty | numeric_genuine | numeric_success_evidence | numeric_missing_evidence |
    history_rescaled | gate_failure; plus targeted tampering keys."""

    def __init__(self, test, mutate=None):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        mutate = mutate or {}
        plan = {"schema": er.PLAN_SCHEMA_UCAL, "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "purpose": "u_calibration_2h", "candidate": "Q",
                "amendment_excerpt": {"path": str(EXCERPT_FILE), "sha256": mutate.get("excerpt", v4.EXCERPT_SHA256)},
                "rows": list(rows().values())}
        plan_raw = canonical(plan)
        self.plan_sha = sha(plan_raw)
        histories, runs = {}, {}
        for run_id, row in sorted(rows().items()):
            mode = mutate.get("mode", {}).get(run_id, "pass")
            run = cal_run(run_id, gate_fail=mode == "gate_failure")
            identity = t2.cal_ident(row, self.plan_sha)
            request = {"attempt_id": run.attempt, "e_run_id": run_id,
                       "e_plan": {"path": "/x/ucal_plan.json", "sha256": self.plan_sha},
                       "training": run.spec, "codec": run.codec}
            request_raw = canonical(request)
            completion = {"schema": v4.COMPLETION_SCHEMA, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                          "parent_supervision": "SUCCESS", "child_exit_code": 0, "attempt_id": run.attempt,
                          "request_sha256": sha(request_raw), "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                          "freeze_sha256": "3" * 64, "checkpoint_sha256": a8.CKPT, "provenance_sha256": sha(run.prov_raw)}
            observed = a8.CKPT
            returned = run.complete_returned()
            if mode == "empty":
                histories[run_id] = t2.history(identity, [])
                continue
            if mode.startswith("numeric"):
                attempt = t2.attempt(identity, 0, "numeric")
                if mode == "numeric_genuine":
                    record = a8.TrainerFailures.in_loop(None, run, "nonfinite_gradient_element")
                    record_raw = run.record_raw(record)
                    attempt["failure"] = art.failure_projection(record_raw, run.spec, a8.PREREG, run.attempt, run.codec)
                    returned, completion, observed = run.trainer_returned(record), None, None
                elif mode == "numeric_success_evidence":
                    completion, observed = None, None  # successful raw evidence, no failure record
            else:
                gate = art.gate_projection(run.prov_raw, run.spec, a8.PREREG, run.attempt, run.codec)
                if mode == "history_rescaled":
                    gate = dict(gate, rescaled_count=1)
                attempt = t2.attempt(identity, 0, "pass", gate=copy.deepcopy(gate))
                if run_id in mutate.get("tamper_gate", ()):
                    attempt["gate_inputs"]["validations"][3]["V0_ADE"] += 0.0625
            attempt["request_sha256"] = mutate.get("request_sha", {}).get(run_id, sha(request_raw))
            histories[run_id] = t2.history(identity, [attempt])
            if mode == "numeric_missing_evidence":
                continue
            if completion is not None and run_id in mutate.get("receipt_other_request", ()):
                completion["request_sha256"] = "9" * 64
            if completion is not None and run_id in mutate.get("other_provenance", ()):
                completion["provenance_sha256"] = "8" * 64
            if run_id in mutate.get("other_checkpoint", ()):
                observed = "6" * 64
            runs[run_id] = {"request": self.pin("req_%s.json" % run_id, request_raw),
                            "completion": None if completion is None else self.pin("cmp_%s.json" % run_id,
                                                                                    canonical(completion)),
                            "returned": {path: self.pin("ret_%s_%d" % (run_id, i), raw)
                                         for i, (path, raw) in enumerate(sorted(returned.items()))},
                            "observed_checkpoint_sha256": observed}
        bundle = {"schema": v4.INPUTS_SCHEMA, "plan": self.pin("plan.json", plan_raw),
                  "histories": self.pin("histories.json", canonical(histories)), "rulings": None, "runs": runs}
        self.path = self.root / "inputs.json"
        self.path.write_bytes(canonical(bundle))

    def pin(self, name, raw):
        path = self.root / name
        path.write_bytes(raw)
        return {"path": str(path), "sha256": sha(raw)}


def compute(bundle, m_h=2.51, prereg=a8.PREREG):
    with patch.object(v4, "check_pins", lambda: {"path": str(EXCERPT_FILE), "sha256": v4.EXCERPT_SHA256}), \
            patch.object(v4, "h_arm", lambda snapshot: (h_runs(m_h), {"handoff": "synthetic"}, None)), \
            patch.object(v4, "preregistration_source", lambda: {"path": "/x/preregistration.json", "sha256": prereg}):
        return v4.compute("/x/snapshot.json", str(bundle.path))


def approve(output_raw):
    output = json.loads(output_raw)
    confirmation = canonical({"user_words_verbatim": "Adopt U", "confirmed_at_utc": "2026-11-20T01:00:00Z",
                              "compute_u_sha256": sha(output_raw), "selected_candidate": "Q", "U": output["U"]})
    with patch.object(ua, "COMPUTE_U_V4_SHA256", output["tool"]["compute_u_v4_sha256"]):
        return ua.check_u_approval(output_raw, confirmation, "Q", output["U"], EXCERPT_FILE.read_bytes())


class Decision(unittest.TestCase):
    def test_decide_equals_approval_recompute(self):
        cases = {"flat_H": lambda h, s: (2.51, 2.5), "raw_slow": lambda h, s: (2.6 if h == "raw_waypoint" else 2.51, 2.5),
                 "near_0.01": lambda h, s: (2.5 / 0.99, 2.5), "negative_g": lambda h, s: (2.4 if s == 1001 else 2.505, 2.5),
                 "exact_0.01": lambda h, s: (100.0, 99.0)}
        table = {}
        for name, pair in cases.items():
            minima = {h: {s: pair(h, s) for s in v4.SEEDS} for h in v4.HEADS}
            status, U, per_seed, G = v4.decide(minima)
            g_table, G2, status2, U2 = ua.recompute(per_seed)
            self.assertEqual((status, U, G), (status2, U2, G2), name)
            self.assertTrue(all(per_seed[h][s]["g"] == g_table[h][s] for h in ua.HEADS for s in ua.SEEDS), name)
            table[name] = (status, U, G["raw_waypoint"])
        self.assertEqual(table["exact_0.01"], ("U_SELECTED_UMAX", 38400, 0.01))  # G == 0.01 is not strictly below
        zero = {h: {s: (0.0 if (h, s) == ("raw_waypoint", 1002) else 2.6, 2.5) for s in v4.SEEDS} for h in v4.HEADS}
        self.assertEqual(v4.decide(zero)[:2], ("STOPPED_REPORT", None))
        table["m_H_zero"] = "STOPPED_REPORT"
        with self.assertRaises(v4.URuleError):
            v4.decide({"raw_waypoint": {}})
        RESULTS["decide"] = table

    def test_minimum(self):
        grid = [{"update": 1920 * k, "V0_ADE": 3.0} for k in range(1, 21)]
        grid[4]["V0_ADE"] = grid[9]["V0_ADE"] = 1.0
        self.assertEqual(v4.minimum(grid, 1920, 38400, "x"), (1.0, 9600))
        for name, bad in (("incomplete", grid[:19]), ("int_value", [dict(p, V0_ADE=3) for p in grid]),
                          ("negative", [dict(p, V0_ADE=-1.0) for p in grid])):
            with self.assertRaises(v4.URuleError, msg=name):
                v4.minimum(bad, 1920, 38400, "x")
        RESULTS["minimum"] = "ok"


class EndToEnd(unittest.TestCase):
    def test_paths_through_u_approval(self):
        out = {}
        bundle = Bundle(self)
        output, raw, report = compute(bundle, m_h=2.51)
        self.assertEqual((output["status"], output["U"]), ("U_SELECTED_H", 19200))
        self.assertEqual(set(output), set(ua.OUTPUT_KEYS))
        approval = approve(raw)
        self.assertEqual((approval["U"], approval["path"]), (19200, "U_SELECTED_H"))
        self.assertEqual(report["output_sha256"], sha(raw))
        self.assertNotIn("report_only", output)
        self.assertTrue(all(row["class"] == "CAL_PASS" and row["verified"] == "COMPLETE" and row["m"] == 2.5
                            for row in output["calibration_arm"].values()))
        out["H"] = approval["U"]
        output, raw, _ = compute(bundle, m_h=lambda h, s: 2.6 if h == "output_only_frozen_D" else 2.51)
        self.assertEqual((output["status"], approve(raw)["U"]), ("U_SELECTED_UMAX", 38400))
        self.assertEqual(raw, compute(bundle, m_h=lambda h, s: 2.6 if h == "output_only_frozen_D" else 2.51)[1])
        out["UMAX"], out["deterministic"] = 38400, True
        RESULTS["end_to_end"] = out

    def test_verified_stops(self):
        out = {}
        first = sorted(rows())[0]
        for mode, cause, verified in (("gate_failure", "GATES", "COMPLETE"), ("numeric_genuine", "NUMERIC", "FAILED")):
            output, raw, report = compute(Bundle(self, {"mode": {first: mode}}))
            row = output["calibration_arm"][first]
            self.assertEqual((output["status"], output["U"], output["per_seed"]), ("STOPPED_REPORT", None, {}), mode)
            self.assertEqual((row["class"], row["cause"], row["instability"], row["verified"]),
                             ("CAL_STOP_STABILITY", cause, True, verified), mode)
            with self.assertRaises(ValueError):
                approve(raw)
            out[mode] = {"class": row["class"], "cause": row["cause"], "verified": row["verified"]}
        output, _, report = compute(Bundle(self), m_h=lambda h, s: 0.0 if (h, s) == ("raw_waypoint", 1001) else 2.6)
        self.assertEqual((output["status"], output["U"]), ("STOPPED_REPORT", None))
        out["m_H_zero"] = report["stop"]["cause"]
        RESULTS["verified_stops"] = out

    def test_refusals(self):
        table = {}
        first = sorted(rows())[0]
        cases = {"history_only_gate_change_to_failure": {"mode": {first: "history_rescaled"}},
                 "numeric_history_with_success_evidence": {"mode": {first: "numeric_success_evidence"}},
                 "numeric_history_with_missing_evidence": {"mode": {first: "numeric_missing_evidence"}},
                 "pending_row": {"mode": {first: "empty"}},
                 "history_gate_differs": {"tamper_gate": (first,)},
                 "request_of_another_attempt": {"request_sha": {first: "7" * 64}},
                 "receipt_for_another_request": {"receipt_other_request": (first,)},
                 "provenance_other_than_receipt": {"other_provenance": (first,)},
                 "checkpoint_other_than_receipt": {"other_checkpoint": (first,)},
                 "plan_binds_another_excerpt": {"excerpt": "0" * 64}}
        for name, mutate in cases.items():
            with self.assertRaises(v4.URuleError, msg=name) as caught:
                compute(Bundle(self, mutate))
            table[name] = str(caught.exception)[:110]
        with self.assertRaises(v4.URuleError) as caught:
            compute(Bundle(self), prereg="b" * 64)
        table["other_preregistration"] = str(caught.exception)[:110]
        RESULTS["refusals"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
