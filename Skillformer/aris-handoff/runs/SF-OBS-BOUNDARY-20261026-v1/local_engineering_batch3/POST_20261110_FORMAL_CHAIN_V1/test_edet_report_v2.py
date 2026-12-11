# -*- coding: utf-8 -*-
"""edet_report_v2 (finding 2, decision 16; server, CPU only, no torch). Suite `edet2`.

Three accepted 960-update runs of the Edet_Qa rows of a real Q plan (test_e_roster_v1.make_plan) are built with
test_artifacts8_v1.Run, the synthetic producer that follows the real writers' byte contracts, plus their canonical
requests, completion receipts and two stage-v19-shaped batch specs and results. One fact is changed per case.

Accepted: release 2 with roles derived from batch membership and agreeing with the roster.
Release 1 (never a raise), each with its reason:
- solo window overlapping the pair window; pair throughput below 1.2 x single (5S < 3W); pair overlap below 90 %;
- a differing loss history (valid evidence: "seed-level reproducible"); bits(): -0.0 != +0.0, int and NaN refused;
- invalid evidence ("not_established"): another plan SHA, two runs, a receipt naming another provenance, a request
  differing outside the per-run keys, a shared attempt id, a non-canonical request, swapped roles, a paused batch, a
  spec that differs from its pin, a training time outside its admission window, wall and monotonic durations that
  disagree beyond 2 s + 0.1 %, garbage inputs.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import edet_report_v2 as er2  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import test_artifacts8_v1 as a8  # noqa: E402  (helpers; its TestCases are not collected here)
import test_e_roster_v1 as tr  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
SEGMENT = "Edet_Qa"
DAY = "2026-11-20T"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def at(clock):
    return DAY + clock + "+00:00"


def build(*, times=None, admissions=None, windows=None, zero_loss_for=None, request_extra=None, attempts=None,
          seconds=None, roles=None, pause=None):
    """(plan_raw, plan_sha, batches, runs). `roles` maps 'single'/'pair' to roster roles (default: the roster's)."""
    plan = tr.make_plan("Q")
    plan_raw = canonical(plan)
    plan_sha = sha(plan_raw)
    rows = {row["role"]: row for row in tr.rows_of(plan, SEGMENT)}
    roles = roles or {"single": ["edet_solo"], "pair": ["edet_pair_a", "edet_pair_b"]}
    times = times or {"edet_solo": ("10:00:00.000001", "10:20:00.000001"),
                      "edet_pair_a": ("11:00:00.000001", "11:30:00.000001"),
                      "edet_pair_b": ("11:00:00.000002", "11:30:00.000002")}
    admissions = admissions or {"edet_solo": ("09:59:30.000001", "10:24:00.000001"),
                                "edet_pair_a": ("10:55:00.000001", "11:35:00.000001"),
                                "edet_pair_b": ("10:55:00.000002", "11:35:00.000002")}
    windows = windows or {"single": ("09:59:00.000001", "10:25:00.000001"), "pair": ("10:50:00.000001", "11:40:00.000001")}
    runs, specs = {}, {"single": [], "pair": []}
    for role, row in rows.items():
        rid = row["run_id"]
        run = a8.Run(updates=960, head=row["head"], lr=row["learning_rate"], q=row["q"], seed=row["seed"],
                     attention="qk_rms", attempt=(attempts or {}).get(role, "att1_" + rid),
                     zero_loss_at=5 if zero_loss_for == role else None)
        output = "/x/tasks/%s/training" % rid
        request = {"attempt_id": run.attempt, "e_run_id": rid, "output_dir": output, "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                   "e_plan": {"path": "/x/plan.json", "sha256": plan_sha}, "training": run.spec, "codec": run.codec,
                   "limits": {"seconds": 3600, "output_bytes": 1 << 30, "gpu_memory_cap_mib": 8192}}
        request.update((request_extra or {}).get(role, {}))
        request_raw = canonical(request)
        start, finish = times[role]
        provenance = copy.deepcopy(run.provenance)
        provenance["result"]["training_started_at_utc"] = at(start)
        provenance["result"]["training_finished_at_utc"] = at(finish)
        wall = (art._utc(at(finish)) - art._utc(at(start))).total_seconds()
        provenance["result"]["training_seconds"] = (seconds or {}).get(role, wall)
        provenance.update(request_sha256=sha(request_raw), record_ids={"D0": [1, 2], "V0": [3]}, gpu_memory_cap_mib=8192,
                          code_sha256={"t.py": "1" * 64}, R03_code_sha256={"r.py": "2" * 64}, model_sources={},
                          freeze_sha256="3" * 64, data_sha256={"D0": {}, "V0": {}},
                          input_control_sha256={"preregistration": a8.PREREG, "request": sha(request_raw),
                                                "policy": sha(rid.encode()), "freeze": "3" * 64})
        prov_raw = canonical(provenance)
        returned = dict(run.complete_returned(), **{art.PROVENANCE_PATH: prov_raw})
        completion = canonical({"schema": er2.COMPLETION_SCHEMA, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                                "parent_supervision": "SUCCESS", "child_exit_code": 0, "attempt_id": run.attempt,
                                "request_sha256": sha(request_raw), "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                                "freeze_sha256": "3" * 64, "checkpoint_sha256": a8.CKPT,
                                "provenance_sha256": sha(prov_raw)})
        runs[rid] = {"request_raw": request_raw, "completion_raw": completion, "returned": returned}
        kind = "single" if role in roles["single"] else "pair"
        a_start, a_finish = admissions[role]
        specs[kind].append((rid, request_raw, output, at(a_start), at(a_finish)))
    batches = []
    for kind in ("single", "pair"):
        members = specs[kind]
        spec = {"schema": er2.SPEC_SCHEMA, "purpose": "engineering_coverage_E", "max_parallel": 1 if kind == "single" else 2,
                "runs": [{"run_id": rid, "request": {"path": "/x/r.json", "sha256": sha(raw)}, "output_dir": out,
                          "policy": {"path": "/x/p.json", "sha256": "0" * 64}} for rid, raw, out, _, _ in members]}
        result = {"schema": er2.RESULT_SCHEMA, "batch_status": "ALL_RUNS_ENDED", "pause": pause,
                  "batch": {"plan_sha256": plan_sha, "segment": SEGMENT},
                  "started_at_utc": at(windows[kind][0]), "finished_at_utc": at(windows[kind][1]),
                  "runs": {rid: {"status": "CHILD_EXIT0", "exit_code": 0,
                                 "admissions": [{"started_at_utc": s, "finished_at_utc": f, "exit_code": 0}]}
                           for rid, _, _, s, f in members}}
        spec_raw = json.dumps(spec, sort_keys=True, indent=1).encode()
        result_raw = json.dumps(result, sort_keys=True, indent=1).encode()
        batches.append({"spec_raw": spec_raw, "spec_sha256": sha(spec_raw), "result_raw": result_raw,
                        "result_sha256": sha(result_raw)})
    return plan_raw, plan_sha, batches, runs


def report(fixture):
    plan_raw, plan_sha, batches, runs = fixture
    return er2.determinism_report(plan_raw, plan_sha, batches, runs, preregistration_sha256=a8.PREREG)


class Report(unittest.TestCase):
    def test_accepted(self):
        out = report(build())
        self.assertEqual((out["release"], out["reproducibility"], out["reasons"]), (2, "bitwise", []), out["reasons"])
        rows = {row["role"]: row["run_id"] for row in tr.rows_of(tr.make_plan("Q"), SEGMENT)}
        self.assertEqual(out["roles"], {"single": rows["edet_solo"],
                                        "pair": sorted([rows["edet_pair_a"], rows["edet_pair_b"]])})
        self.assertEqual((out["timing"]["numbers"]["S_us"], out["timing"]["numbers"]["W_us"]),
                         (1200 * 10 ** 6, 1800 * 10 ** 6 + 1))
        RESULTS["accepted"] = {"release": out["release"], "roles": out["roles"]}

    def test_conditions(self):
        table = {}

        def release1(name, fixture, needle, reproducibility=None):
            out = report(fixture)
            self.assertEqual(out["release"], 1, name)
            self.assertTrue(any(needle in reason for reason in out["reasons"]), (name, out["reasons"]))
            if reproducibility:
                self.assertEqual(out["reproducibility"], reproducibility, name)
            table[name] = [reason[:90] for reason in out["reasons"]]

        release1("solo_overlaps_pair", build(windows={"single": ("09:59:00.000001", "10:25:00.000001"),
                                                      "pair": ("10:20:00.000001", "11:40:00.000001")}), "solo")
        release1("throughput_below_1.2", build(times={"edet_solo": ("10:00:00.000001", "10:10:00.000001"),
                                                      "edet_pair_a": ("11:00:00.000001", "11:30:00.000001"),
                                                      "edet_pair_b": ("11:00:00.000002", "11:30:00.000002")}), "(b)")
        release1("overlap_below_90", build(times={"edet_solo": ("10:00:00.000001", "10:20:00.000001"),
                                                  "edet_pair_a": ("11:00:00.000001", "11:20:00.000001"),
                                                  "edet_pair_b": ("11:10:00.000001", "11:30:00.000001")}), "(c)")
        release1("loss_history_differs", build(zero_loss_for="edet_pair_b"), "(a)", "seed-level reproducible")
        release1("outside_admission_window", build(admissions={"edet_solo": ("10:05:00.000001", "10:24:00.000001"),
                                                               "edet_pair_a": ("10:55:00.000001", "11:35:00.000001"),
                                                               "edet_pair_b": ("10:55:00.000002", "11:35:00.000002")}),
                 "admission window")
        release1("clock_disagreement", build(seconds={"edet_solo": 1100.0}), "2 s + 0.1 %")
        RESULTS["conditions"] = table

    def test_invalid_evidence(self):
        table = {}

        def invalid(name, fixture, mutate=None):
            plan_raw, plan_sha, batches, runs = fixture
            if mutate:
                plan_raw, plan_sha, batches, runs = mutate(plan_raw, plan_sha, batches, runs)
            out = er2.determinism_report(plan_raw, plan_sha, batches, runs, preregistration_sha256=a8.PREREG)
            self.assertEqual((out["release"], out["reproducibility"]), (1, "not_established"), (name, out["reasons"]))
            table[name] = out["reasons"][0][:110]

        base = build()
        invalid("other_plan_sha", base, lambda p, s, b, r: (p, "f" * 64, b, r))
        invalid("two_runs", base, lambda p, s, b, r: (p, s, b, dict(list(r.items())[:2])))

        def other_provenance(p, s, b, r):
            r = copy.deepcopy(r)
            rid = sorted(r)[0]
            receipt = json.loads(r[rid]["completion_raw"])
            receipt["provenance_sha256"] = "9" * 64
            r[rid]["completion_raw"] = canonical(receipt)
            return p, s, b, r
        invalid("receipt_names_other_provenance", base, other_provenance)
        invalid("request_differs", build(request_extra={"edet_pair_a": {"limits": {"seconds": 7200, "output_bytes": 1 << 30,
                                                                                  "gpu_memory_cap_mib": 8192}}}))
        invalid("shared_attempt_id", build(attempts={"edet_pair_a": "same_att", "edet_pair_b": "same_att"}))

        def noncanonical_request(p, s, b, r):
            r = copy.deepcopy(r)
            rid = sorted(r)[0]
            r[rid]["request_raw"] = json.dumps(json.loads(r[rid]["request_raw"]), indent=1).encode()
            return p, s, b, r
        invalid("noncanonical_request", base, noncanonical_request)
        invalid("roles_swapped", build(roles={"single": ["edet_pair_a"], "pair": ["edet_solo", "edet_pair_b"]}))
        invalid("paused_batch", build(pause={"run_id": "x", "status": "NUMERIC_FAILURE"}))

        def spec_tampered(p, s, b, r):
            b = copy.deepcopy(b)
            b[0]["spec_raw"] = b[0]["spec_raw"] + b" "
            return p, s, b, r
        invalid("spec_differs_from_pin", base, spec_tampered)
        for name, args in (("garbage_runs", (b"", "0" * 64, "x", None)), ("garbage_batches", (base[0], base[1], None, base[3]))):
            out = er2.determinism_report(*args, preregistration_sha256=a8.PREREG)
            self.assertEqual((out["release"], out["reproducibility"]), (1, "not_established"), name)
            table[name] = out["reasons"][0][:110]
        out = er2.determinism_report(*base, preregistration_sha256="x")
        self.assertEqual(out["release"], 1)
        table["bad_preregistration_constant"] = out["reasons"][0][:110]
        RESULTS["invalid_evidence"] = table

    def test_bits(self):
        self.assertNotEqual(er2.bits(0.0), er2.bits(-0.0))
        self.assertEqual(er2.bits(1.5), er2.bits(1.5))
        for value in (1, True, float("nan"), float("inf"), "1.0", None):
            with self.assertRaises(ValueError):
                er2.bits(value)
        RESULTS["bits"] = "ok"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
