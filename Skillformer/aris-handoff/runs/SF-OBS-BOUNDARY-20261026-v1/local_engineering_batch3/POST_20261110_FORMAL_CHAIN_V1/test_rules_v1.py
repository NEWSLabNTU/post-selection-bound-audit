# -*- coding: utf-8 -*-
"""Server tests for the batch-E rule tools: u_approval_check_v1, eng_gates_v1, lock_q_grid_v1, edet_report_v1 (suite
`rules`). Pure Python; the worked examples of DELEGATED_DECISIONS_V5 D3 are test cases."""
from __future__ import annotations

import hashlib
import json
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import edet_report_v1 as edet  # noqa: E402
import eng_gates_v1 as gates  # noqa: E402
import lock_q_grid_v1 as lock  # noqa: E402
import u_approval_check_v1 as uac  # noqa: E402

RESULTS = {}


def raw(value):
    return json.dumps(value, sort_keys=True).encode("utf-8")


def u_output(qualifying, undefined):
    smallest = qualifying[0] if qualifying else None
    status = ("PENDING_RULING_ON_UNDEFINED_RATIO" if undefined and (smallest is None or undefined[0] < smallest)
              else "COMPUTED_PENDING_STAGE2_BUDGET" if qualifying else "U_UNDETERMINED")
    return raw({"schema": uac.SCHEMA, "status": status, "qualifying_t_k": qualifying,
                "undefined_t_k_pending_ruling": undefined, "smallest_qualifying_t_k_without_budget": smallest,
                "final_U": None})


def confirmation(u_raw, u_max, u, **extra):
    return raw(dict({"user_words_verbatim": "确认 U", "confirmed_at_local": "2026-11-11 10:00",
                     "compute_u_sha256": hashlib.sha256(u_raw).hexdigest(), "u_max": u_max, "U": u}, **extra))


class UApproval(unittest.TestCase):
    def test_paths(self):
        table = {}
        normal = u_output([7680, 15360, 19200], [])
        self.assertEqual(uac.check_u_approval(normal, confirmation(normal, 19200, 7680), 7680)["U"], 7680)
        self.assertEqual(uac.check_u_approval(normal, confirmation(normal, 11520, 7680), 7680)["U"], 7680)
        table["normal_smallest_within_budget"] = 7680
        refusals = {
            "not_smallest": (normal, confirmation(normal, 19200, 15360), 15360, None),
            "above_budget": (normal, confirmation(normal, 3840, 7680), 7680, None),
            "plan_differs": (normal, confirmation(normal, 19200, 7680), 15360, None),
            "sha_differs": (normal, raw(dict(json.loads(confirmation(normal, 19200, 7680)),
                                             compute_u_sha256="0" * 64)), 7680, None),
            "no_user_words": (normal, raw(dict(json.loads(confirmation(normal, 19200, 7680)),
                                               user_words_verbatim=" ")), 7680, None),
            "rulings_on_normal_path": (normal, confirmation(normal, 19200, 7680), 7680, raw({})),
            "status_inconsistent": (raw(dict(json.loads(normal), status="U_UNDETERMINED")),
                                    confirmation(normal, 19200, 7680), 7680, None),
            "undetermined": (u_output([], []), confirmation(u_output([], []), 19200, 19200), 19200, None),
            "non_candidate_value": (u_output([7000], []), confirmation(u_output([7000], []), 19200, 7000), 7000, None),
        }
        for name, (u_raw, conf, plan, rulings) in refusals.items():
            with self.assertRaises((uac.UApprovalError, ValueError), msg=name):
                uac.check_u_approval(u_raw, conf, plan, rulings)
            table[name] = "REFUSED"
        pending = u_output([15360], [3840, 7680])
        sha = hashlib.sha256(pending).hexdigest()

        def rulings(values):
            return raw({"user_words_verbatim": "裁定", "compute_u_sha256": sha, "rulings": values})
        both_no = rulings({"3840": "DOES_NOT_QUALIFY", "7680": "DOES_NOT_QUALIFY"})
        self.assertEqual(uac.check_u_approval(pending, confirmation(pending, 19200, 15360), 15360, both_no)["U"], 15360)
        second_yes = rulings({"3840": "DOES_NOT_QUALIFY", "7680": "QUALIFIES"})
        self.assertEqual(uac.check_u_approval(pending, confirmation(pending, 19200, 7680), 7680, second_yes)["U"], 7680)
        table["pending_rulings_recompute"] = [15360, 7680]
        for name, value in {"missing": rulings({"3840": "QUALIFIES"}),
                            "extra": rulings({"3840": "QUALIFIES", "7680": "QUALIFIES", "11520": "QUALIFIES"}),
                            "unknown_value": rulings({"3840": "MAYBE", "7680": "QUALIFIES"}),
                            "absent": None}.items():
            with self.assertRaises((uac.UApprovalError, ValueError), msg=name):
                uac.check_u_approval(pending, confirmation(pending, 19200, 3840), 3840, value)
            table["pending_" + name] = "REFUSED"
        RESULTS["u_approval_paths"] = table


def curve(values, horizon=19200):
    step = horizon // 20
    return [{"update": step * (i + 1), "V0_ADE": float(v)} for i, v in enumerate(values)]


class Gates(unittest.TestCase):
    def test_run_gates_table(self):
        good = [5, 4, 3, 2.5, 2, 1.9, 1.8, 1.7, 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
        cases = {
            "pass": (good, 6.0, 19200, 0, (True, True)),
            "median_not_below_step0": (good, 1.0, 19200, 0, (True, False)),
            "alarm_pair_starting_at_4th": (good[:3] + [9.1, 9.1] + good[5:], 6.0, 19200, 0, (True, False)),
            "pair_starting_at_3rd_not_counted": ([5, 4, 13, 13] + good[4:], 14.0, 19200, 0, (True, True)),
            "single_spike_no_alarm": (good[:6] + [9.0] + good[7:], 6.0, 19200, 0, (True, True)),
            "rescaled_once": (good, 6.0, 19200, 1, (False, True)),
            "short_grid": (good[:19], 6.0, 19200, 0, (False, False)),
            "nan_point": (good[:19] + [float("nan")], 6.0, 19200, 0, (False, False)),
            "step0_missing": (good, None, 19200, 0, (False, False)),
            "incomplete_horizon": (good, 6.0, 15360, 0, (False, True)),
        }
        table = {}
        for name, (values, step0, completed, rescaled, expected) in cases.items():
            result = gates.run_gates(step0, curve(values), completed, 19200, rescaled)
            self.assertEqual((result["numerical_gate"], result["learning_gate"]), expected, name)
            table[name] = [result["numerical_gate"], result["learning_gate"], result["alarm_update"]]
        self.assertEqual(table["alarm_pair_starting_at_4th"][2], 4800)
        RESULTS["run_gates_table"] = table

    def test_low_end_and_classes(self):
        ref = gates.run_gates(6.0, curve([5] + [2.0] * 19), 19200, 19200, 0)
        bad_ref = gates.run_gates(1.0, curve([5] + [2.0] * 19), 19200, 19200, 0)
        ident = {"q": "full", "head": "raw_waypoint", "seed": 1001, "horizon": 19200}
        grid = [1e-5, 3e-5, 1e-4]
        low_ok = gates.run_gates(6.0, curve([5] + [3.0] * 19), 19200, 19200, 0)
        low_bad = gates.run_gates(6.0, curve([5] + [3.1] * 19), 19200, 19200, 0)
        lo, hi = dict(ident, learning_rate=1e-5), dict(ident, learning_rate=1e-4)
        out = {
            "ratio_1_5_passes": gates.low_end_check(low_ok, ref, lo, hi, grid)["status"],
            "ratio_above_fails": gates.low_end_check(low_bad, ref, lo, hi, grid)["status"],
            "reference_failed": gates.low_end_check(low_ok, bad_ref, lo, hi, grid)["status"],
            "other_seed": gates.low_end_check(low_ok, ref, dict(lo, seed=1002), hi, grid)["status"],
            "reference_not_top": gates.low_end_check(low_ok, ref, lo, dict(hi, learning_rate=3e-5), grid)["status"],
        }
        self.assertEqual(out, {"ratio_1_5_passes": "PASS", "ratio_above_fails": "CLEARLY_NOT_LEARNING",
                               "reference_failed": "REFERENCE_DID_NOT_PASS", "other_seed": "INVALID_PAIRING",
                               "reference_not_top": "INVALID_PAIRING"})
        passing = {"numerical_gate": True, "learning_gate": True}
        rows = {
            "transport": ({"stage1": "COMPLETE", "transport_failed": True}, "TRANSPORT_REREAD"),
            "not_started": ({"stage1": "NOT_STARTED_GPU"}, "NOT_STARTED"),
            "deadline": ({"stage1": "NOT_STARTED_DEADLINE"}, "NOT_STARTED"),
            "unknown": ({"stage1": "UNKNOWN"}, "UNKNOWN_CONFIRM_FIRST"),
            "stage2_pending": ({"stage1": "FAILED", "stage2": None}, "AWAITING_EVIDENCE_READBACK"),
            "incomplete": ({"stage1": "COMPLETE", "stage2": "EVIDENCE_INCOMPLETE"}, "EVIDENCE_INCOMPLETE"),
            "numeric": ({"stage1": "FAILED", "stage2": "FAILED_ACCEPTED", "failure_class": "NUMERIC",
                         "failure_kind": "nonfinite_gradient_element"}, "ACCEPTED_STABILITY_FAILURE"),
            "oom_first": ({"stage1": "FAILED", "stage2": "FAILED_ACCEPTED", "failure_class": "OTHER",
                           "failure_kind": "gpu_out_of_memory"}, "INFRA_RETRY_ONCE"),
            "oom_second": ({"stage1": "FAILED", "stage2": "FAILED_ACCEPTED", "failure_class": "OTHER",
                            "failure_kind": "gpu_out_of_memory", "infra_retries_used": 1}, "OTHER_STOP_REPORT"),
            "io": ({"stage1": "FAILED", "stage2": "FAILED_ACCEPTED", "failure_class": "OTHER",
                    "failure_kind": "io_error"}, "OTHER_STOP_REPORT"),
            "complete_fails_learning": ({"stage1": "COMPLETE", "stage2": "COMPLETE_ACCEPTED",
                                         "gates": {"numerical_gate": True, "learning_gate": False}},
                                        "ACCEPTED_STABILITY_FAILURE"),
            "complete_pass": ({"stage1": "COMPLETE", "stage2": "COMPLETE_ACCEPTED", "gates": passing}, "ACCEPTED_PASS"),
            "low_end_fail": ({"stage1": "COMPLETE", "stage2": "COMPLETE_ACCEPTED", "gates": passing,
                              "low_end": {"pass": False}}, "LOW_END_NOT_LEARNING"),
        }
        for name, (row, expected) in rows.items():
            self.assertEqual(gates.classify(row), expected, name)
        for bad in ({"stage1": "FAILED", "stage2": "COMPLETE_ACCEPTED", "gates": passing},
                    {"stage1": "COMPLETE", "stage2": "FAILED_ACCEPTED", "failure_class": "NUMERIC"},
                    {"stage1": "DONE"}):
            with self.assertRaises(ValueError):
                gates.classify(bad)
        rule7 = gates.outside_q_first_segment({"a": "ACCEPTED_PASS", "b": "OTHER_STOP_REPORT"})
        self.assertTrue(rule7["stop_and_report"])
        RESULTS["low_end_and_classes"] = {"low_end": out, "classes": {k: v[1] for k, v in rows.items()}}


class LockQ(unittest.TestCase):
    def test_lock(self):
        six = ["q%d" % i for i in range(6)]
        all_pass = dict.fromkeys(six, "ACCEPTED_PASS")
        out = {
            "all_pass": lock.lock_q_grid(all_pass)["decision"],
            "one_failure_others_unknown": lock.lock_q_grid(dict(dict.fromkeys(six, "UNKNOWN_CONFIRM_FIRST"),
                                                                q0="ACCEPTED_STABILITY_FAILURE"))["decision"],
            "not_started_closable": lock.lock_q_grid(dict(all_pass, q3="NOT_STARTED"))["decision"],
            "other_stops": lock.lock_q_grid(dict(all_pass, q3="OTHER_STOP_REPORT"))["decision"],
            "incomplete_first": lock.lock_q_grid(dict(all_pass, q2="EVIDENCE_INCOMPLETE"))["decision"],
            "incomplete_after_reread": lock.lock_q_grid(dict(all_pass, q2="EVIDENCE_INCOMPLETE"), {"q2": 1})["decision"],
        }
        self.assertEqual(out, {"all_pass": "Q-a", "one_failure_others_unknown": "Q-b",
                               "not_started_closable": "UNRESOLVED", "other_stops": "STOP_REPORT",
                               "incomplete_first": "UNRESOLVED", "incomplete_after_reread": "STOP_REPORT"})
        self.assertEqual(lock.lock_q_grid(dict(all_pass, q1="ACCEPTED_STABILITY_FAILURE"))["grid"], [3e-5, 1e-4, 3e-4])
        with self.assertRaises(ValueError):
            lock.lock_q_grid(dict.fromkeys(six[:5], "ACCEPTED_PASS"))
        RESULTS["lock_q_grid"] = out


T0 = datetime(2026, 11, 12, 0, 0, tzinfo=timezone.utc)


def edet_run(name, start, seconds, losses=None, sha="s" * 64, accepted=True):
    losses = losses or [{"update": u, "loss": 1.0 / u, "learning_rate_used": 1e-4} for u in range(1, 961)]
    return {"run_id": name, "accepted": accepted, "losses": losses, "checkpoint_sha256": sha,
            "training_started_at_utc": (T0 + timedelta(seconds=start)).isoformat(),
            "training_finished_at_utc": (T0 + timedelta(seconds=start + seconds)).isoformat()}


class EDet(unittest.TestCase):
    def test_examples_and_rules(self):
        single = edet_run("single", 0, 100)
        out = {}
        example1 = edet.determinism_report(single, [edet_run("p", 1000, 100), edet_run("q", 1000, 240)])
        self.assertEqual((example1["release"], round(example1["pair_steps_per_second"], 6)), (1, 8.0))
        out["decision_example_100_240"] = example1["reasons"]
        example2 = edet.determinism_report(single, [edet_run("p", 1000, 120), edet_run("q", 1020, 120)])
        self.assertAlmostEqual(example2["pair_steps_per_second"], 1920 / 140)
        self.assertAlmostEqual(min(example2["overlap_fraction"]), 100 / 120)
        self.assertEqual(example2["release"], 1)
        out["decision_example_offset_20s"] = example2["reasons"]
        released = edet.determinism_report(single, [edet_run("p", 1000, 150), edet_run("q", 1000, 150)])
        self.assertEqual((released["release"], released["reproducibility"]), (2, "bitwise"))
        out["released"] = released["pair_over_single"]
        lossy = edet_run("q", 1000, 150, losses=[{"update": u, "loss": 1.0 / u + (1e-12 if u == 500 else 0.0),
                                                   "learning_rate_used": 1e-4} for u in range(1, 961)])
        differs = edet.determinism_report(single, [edet_run("p", 1000, 150), lossy])
        self.assertEqual((differs["release"], differs["reproducibility"]), (1, "seed-level reproducible"))
        sha = edet.determinism_report(single, [edet_run("p", 1000, 150), edet_run("q", 1000, 150, sha="t" * 64)])
        self.assertEqual(sha["release"], 1)
        missing = edet_run("q", 1000, 150)
        missing["training_finished_at_utc"] = None
        self.assertEqual(edet.determinism_report(single, [edet_run("p", 1000, 150), missing])["release"], 1)
        local = edet_run("q", 1000, 150)
        local["training_started_at_utc"] = "2026-11-12T08:16:40+08:00"
        self.assertEqual(edet.determinism_report(single, [edet_run("p", 1000, 150), local])["release"], 1)
        unaccepted = edet.determinism_report(single, [edet_run("p", 1000, 150),
                                                      edet_run("q", 1000, 150, accepted=False)])
        self.assertEqual(unaccepted["release"], 1)
        short = edet_run("p", 1000, 150, losses=[{"update": u, "loss": 1.0, "learning_rate_used": 1e-4}
                                                  for u in range(1, 900)])
        self.assertEqual(edet.determinism_report(single, [short, edet_run("q", 1000, 150)])["release"], 1)
        RESULTS["edet_examples_and_rules"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL", "tests_run": program.result.testsRun,
              "failures": len(program.result.failures), "errors": len(program.result.errors), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
