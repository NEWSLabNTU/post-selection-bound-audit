# -*- coding: utf-8 -*-
"""lock_q_grid_v2 and u_approval_check_v2 (server, CPU only, no torch). Suite `locku2`.

lock_q_grid_v2 (finding 1(c)/(d), decision 7, the pending Q-b protection hook):
- decide(): the registered rule (DD5 D3 rule 6) over six classes: Q-a only when all six pass, Q-b on any accepted
  stability failure without waiting for the rest, UNRESOLVED otherwise; unknown labels and wrong counts refused; the
  HEAD_DISCORDANT_STOP hook is disabled by default and, only when enabled explicitly, gives STOP_REPORT for a
  one-head failure against three passes of the other head;
- build_lock(): classes recomputed by eng_gates_v2.classify_segment from the plan, approval and histories (no label is
  accepted); Q-a/Q-b give canonical locks with exactly LOCK_KEYS; non-stability stops give a STOP_REPORT pending
  record; a tier-B ruling's SHA is bound;
- verify_lock(): byte equality with the recomputation; tampering, another history and pending locks refused;
- check_lock_binding(): the server-side gate refuses another plan, U, approval, tool, decision field, an added key,
  a pending lock, and a segment the decision does not unlock.

u_approval_check_v2 (finding 1(a), amendment v6.1, source rule): the placeholder tool pin refuses everything; v2/v3
outputs refused; g, G, status and U recomputed (G exactly 0.01 is not < 0.01: U_max); every disagreement, a
non-canonical or non-strict input, another tool, another excerpt, a confirmation naming another output, candidate
or U, a plan of the other branch or another U, and malformed minima refused.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
import lock_q_grid_v2 as lq  # noqa: E402
import test_rules_v2 as t2  # noqa: E402  (builders; its TestCases are not collected here)
import u_approval_check_v2 as ua  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
R, O = t2.R, t2.O


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class Decide(unittest.TestCase):
    RUNS = ["q1_%02d" % i for i in range(6)]
    HEADS = {run: (R if i < 3 else O) for i, run in enumerate(RUNS)}

    def decide(self, classes, **kw):
        return lq.decide(dict(zip(self.RUNS, classes)), self.HEADS, **kw)

    def test_registered_rule_and_hook(self):
        P, F, N, X = "ACCEPTED_PASS", "ACCEPTED_STABILITY_FAILURE", "NOT_STARTED", "OTHER_STOP_REPORT"
        table = {
            "all_pass": self.decide([P] * 6)["decision"],
            "one_failure_rest_unresolved": self.decide([F, N, N, N, N, N])["decision"],
            "failure_and_other_stop": self.decide([F, X, P, P, P, P])["decision"],
            "five_pass_one_not_started": self.decide([P, P, P, P, P, N])["decision"],
            "hook_default_off_one_head": self.decide([F, P, P, P, P, P])["decision"],
            "hook_on_one_head_other_passes": self.decide([F, P, P, P, P, P], enable_head_discordant=True)["decision"],
            "hook_on_one_head_unresolved": self.decide([F, P, P, P, P, N], enable_head_discordant=True)["decision"],
            "hook_on_both_heads": self.decide([F, P, P, F, P, P], enable_head_discordant=True)["decision"],
        }
        self.assertEqual(table, {"all_pass": "Q-a", "one_failure_rest_unresolved": "Q-b",
                                 "failure_and_other_stop": "Q-b", "five_pass_one_not_started": "UNRESOLVED",
                                 "hook_default_off_one_head": "Q-b", "hook_on_one_head_other_passes": "STOP_REPORT",
                                 "hook_on_one_head_unresolved": "UNRESOLVED", "hook_on_both_heads": "Q-b"})
        self.assertIs(lq.HEAD_DISCORDANT_STOP, False)
        self.assertEqual(self.decide([P, P, P, P, P, N])["close_out"], {self.RUNS[5]: N})
        refusals = {}
        for name, args, kw in (("five_runs", (dict(zip(self.RUNS[:5], [P] * 5)), self.HEADS), {}),
                               ("unknown_label", (dict(zip(self.RUNS, [P] * 5 + ["PASSED"])), self.HEADS), {}),
                               ("heads_differ", (dict(zip(self.RUNS, [P] * 6)), {}), {}),
                               ("hook_not_bool", (dict(zip(self.RUNS, [P] * 6)), self.HEADS),
                                {"enable_head_discordant": 1})):
            with self.assertRaises(ValueError, msg=name) as caught:
                lq.decide(*args, **kw)
            refusals[name] = str(caught.exception)[:70]
        RESULTS["decide"] = {"table": table, "refusals": refusals}


class Lock(unittest.TestCase):
    def setUp(self):
        self.fx = t2.Fixture()
        self.approval = dict(self.fx.approval, compute_u_sha256="1" * 64, confirmation_sha256="2" * 64)
        self.rows = t2.seg_rows(self.fx.plan, "Q1")
        self.ids = sorted(self.rows)

    def histories(self, states):
        return self.fx.histories("Q1", dict(zip(self.ids, states)))

    def build(self, states, rulings=None):
        histories = self.histories(states)
        return lq.build_lock(self.fx.raw, self.fx.sha, self.approval, histories, rulings) + (histories,)

    def test_build_and_verify(self):
        table = {}
        raw, record, histories = self.build(["pass"] * 6)
        self.assertEqual((record["schema"], record["decision"], record["grid"], set(record)),
                         (lq.SCHEMA_LOCK, "Q-a", list(er.Q_A), set(lq.LOCK_KEYS)))
        self.assertEqual(raw, canonical(record))
        verified = lq.verify_lock(self.fx.raw, self.fx.sha, self.approval, raw, histories)
        self.assertEqual(verified["lock_sha256"], sha(raw))
        table["all_pass"] = record["decision"]
        raw_b, record, _ = self.build(["numeric"] + ["empty"] * 5)
        self.assertEqual((record["decision"], record["stability_failures"]), ("Q-b", [self.ids[0]]))
        table["numeric_first"] = record["decision"]
        _, record, _ = self.build(["gatefail", "io"] + ["pass"] * 4)
        table["gatefail_with_other_stop"] = record["decision"]
        self.assertEqual(record["decision"], "Q-b")
        _, record, _ = self.build(["oom"] + ["pass"] * 5)
        self.assertEqual((record["schema"], record["decision"], record["close_out"]),
                         (lq.SCHEMA_PENDING, "UNRESOLVED", {self.ids[0]: "INFRA_RETRY_ONCE"}))
        table["oom_pending"] = record["decision"]
        _, record, _ = self.build(["io"] + ["pass"] * 5)
        self.assertEqual((record["schema"], record["decision"], record["stop_report"]),
                         (lq.SCHEMA_PENDING, "STOP_REPORT", {self.ids[0]: "OTHER_STOP_REPORT"}))
        table["io_stop"] = record["decision"]
        histories = self.histories(["memlike"] + ["pass"] * 5)
        attempt = histories[self.ids[0]]["attempts"][0]
        failure = attempt["failure"]
        ruling = {"schema": sch.SCHEMA_RULING, "attempt_id": attempt["attempt_id"],
                  "failure_record_sha256": failure["record_sha256"],
                  "memory_like": fk.memory_like(failure["failure_evidence"]["exception_types"], failure["error"]),
                  "ruling": "REGISTERED_OOM", "user_reply_verbatim": "retry once",
                  "replied_at_utc": "2026-11-14T02:00:00Z"}
        rulings = {self.ids[0]: {attempt["attempt_id"]: ruling}}
        _, record = lq.build_lock(self.fx.raw, self.fx.sha, self.approval, histories, rulings)
        self.assertEqual((record["decision"], record["q1_results"][self.ids[0]]["rulings_sha256"]),
                         ("UNRESOLVED", sha(canonical(rulings[self.ids[0]]))))
        _, record = lq.build_lock(self.fx.raw, self.fx.sha, self.approval, histories)
        self.assertEqual((record["decision"], record["stop_report"]),
                         ("STOP_REPORT", {self.ids[0]: "OTHER_STOP_REPORT"}))
        table["tier_b"] = {"ruled": "UNRESOLVED", "unruled": "STOP_REPORT"}
        RESULTS["build"] = table
        refusals = {}
        raw, record, histories = self.build(["pass"] * 6)
        tampered = canonical(dict(record, decision="Q-b"))
        other = self.histories(["paused_then_pass"] + ["pass"] * 5)
        pending, _, pending_h = self.build(["oom"] + ["pass"] * 5)
        indented = json.dumps(record, indent=1, sort_keys=True).encode()
        for name, lock_raw, hist in (("tampered", tampered, histories), ("other_history", raw, other),
                                     ("pending", pending, pending_h), ("not_canonical", indented, histories),
                                     ("not_bytes", record, histories)):
            with self.assertRaises(ValueError, msg=name) as caught:
                lq.verify_lock(self.fx.raw, self.fx.sha, self.approval, lock_raw, hist)
            refusals[name] = str(caught.exception)[:70]
        RESULTS["verify_refusals"] = refusals

    def test_server_binding(self):
        raw, record, _ = self.build(["pass"] * 6)
        plan = self.fx.plan
        out = {segment: lq.check_lock_binding(plan, self.fx.sha, raw, self.approval, segment)["lock_sha256"] == sha(raw)
               for segment in ("Q2a", "Edet_Qa")}
        self.assertEqual(out, {"Q2a": True, "Edet_Qa": True})
        raw_b, _, _ = self.build(["numeric"] + ["empty"] * 5)
        self.assertTrue(lq.check_lock_binding(plan, self.fx.sha, raw_b, self.approval, "Q2b"))
        pending, _, _ = self.build(["oom"] + ["pass"] * 5)
        other_plan = copy.deepcopy(plan)
        other_plan["U"] = 38400
        refusals = {}
        cases = {"q2b_under_qa": (plan, self.fx.sha, raw, self.approval, "Q2b"),
                 "q1_segment": (plan, self.fx.sha, raw, self.approval, "Q1"),
                 "other_plan_sha": (plan, "f" * 64, raw, self.approval, "Q2a"),
                 "other_u": (other_plan, self.fx.sha, raw, self.approval, "Q2a"),
                 "other_approval": (plan, self.fx.sha, raw, dict(self.approval, compute_u_sha256="3" * 64), "Q2a"),
                 "pending": (plan, self.fx.sha, pending, self.approval, "Q2a"),
                 "added_key": (plan, self.fx.sha, canonical(dict(record, note="x")), self.approval, "Q2a"),
                 "other_tool": (plan, self.fx.sha, canonical(dict(record, lock_tool_sha256="0" * 64)), self.approval,
                                "Q2a"),
                 "hook_flag": (plan, self.fx.sha, canonical(dict(record, head_discordant_stop=True)), self.approval,
                               "Q2a"),
                 "grid_differs": (plan, self.fx.sha, canonical(dict(record, grid=list(er.Q_B))), self.approval,
                                  "Q2a"),
                 "stage2_roster_differs": (plan, self.fx.sha, canonical(dict(
                     record, stage2_roster_sha256=dict(record["stage2_roster_sha256"], Q2a="0" * 64))),
                     self.approval, "Q2a")}
        for name, args in cases.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                lq.check_lock_binding(*args)
            refusals[name] = str(caught.exception)[:70]
        RESULTS["server_binding_refusals"] = refusals


TOOL = "7" * 64
EXCERPT = b"amendment v6.1 excerpt bytes for the test"


def u_output(minima, **change):
    """minima = {head: [(m_H, m_2H)] * 3}."""
    per_seed, G = {}, {}
    for head in ua.HEADS:
        per_seed[head] = {}
        for seed, (m_h, m_2h) in zip(ua.SEEDS, minima[head]):
            per_seed[head][seed] = {"m_H": m_h, "m_2H": m_2h, "g": (m_h - m_2h) / m_h}
        G[head] = sorted(row["g"] for row in per_seed[head].values())[1]
    selected = all(G[head] < 0.01 for head in ua.HEADS)
    out = {"schema": ua.SCHEMA_V4, "status": "U_SELECTED_H" if selected else "U_SELECTED_UMAX",
           "selected_candidate": "Q", "U": 19200 if selected else 38400, "U_max": 38400, "rule": ua.RULE,
           "per_seed": per_seed, "per_head_G": G,
           "h_arm": {"q%s%d" % (h, s): {"sha256": "a" * 64} for h in ("raw", "out") for s in (1001, 1002, 1003)},
           "calibration_arm": {"c%s%d" % (h, s): {"sha256": "b" * 64} for h in ("raw", "out")
                               for s in (1001, 1002, 1003)},
           "amendment_excerpt": {"path": "/x/AMENDMENT_V6_ENTRY_EXCERPT_V2.md", "sha256": sha(EXCERPT)},
           "tool": {"compute_u_v4_sha256": TOOL}}
    out.update(change)
    return out


def confirmation(u_raw, U, **change):
    out = {"user_words_verbatim": "Adopt U", "confirmed_at_utc": "2026-11-20T01:00:00Z",
           "compute_u_sha256": sha(u_raw), "selected_candidate": "Q", "U": U}
    out.update(change)
    return canonical(out)


FLAT = {head: [(2.0, 1.995)] * 3 for head in ua.HEADS}  # g = 0.0025 everywhere -> U = 19,200


class UApproval(unittest.TestCase):
    def check(self, u, conf=None, branch="Q", plan_u=None, excerpt=EXCERPT, u_raw=None):
        u_raw = canonical(u) if u_raw is None else u_raw
        U = u.get("U") if isinstance(u, dict) else None
        conf = confirmation(u_raw, U) if conf is None else conf
        with patch.object(ua, "COMPUTE_U_V4_SHA256", TOOL):
            return ua.check_u_approval(u_raw, conf, branch, U if plan_u is None else plan_u, excerpt)

    def test_placeholder_refuses(self):
        """Frozen pin (2026-11-14): the reviewed compute_u_v4; any other tool SHA and the placeholder are refused."""
        self.assertEqual(ua.COMPUTE_U_V4_SHA256, "870acd65aa98752813c3b0b0550e2e93f95e7a08c201da53f3fd276d11a24e83")
        u = u_output(FLAT)  # names tool TOOL ("7" * 64), not the frozen one
        raw = canonical(u)
        with self.assertRaises(ValueError) as caught:
            ua.check_u_approval(raw, confirmation(raw, 19200), "Q", 19200, EXCERPT)
        with patch.object(ua, "COMPUTE_U_V4_SHA256", "PIN_AFTER_FREEZE"), self.assertRaises(ValueError) as placeholder:
            ua.check_u_approval(raw, confirmation(raw, 19200), "Q", 19200, EXCERPT)
        RESULTS["placeholder_refuses"] = {"other_tool": str(caught.exception)[:80],
                                          "placeholder": str(placeholder.exception)[:80]}

    def test_paths(self):
        out = self.check(u_output(FLAT))
        self.assertEqual((out["U"], out["path"], out["selected_candidate"]), (19200, "U_SELECTED_H", "Q"))
        raw_slow = dict(FLAT, raw_waypoint=[(2.0, 1.95)] * 3)  # g = 0.025 on raw -> U_max
        out_umax = self.check(u_output(raw_slow))
        self.assertEqual((out_umax["U"], out_umax["path"]), (38400, "U_SELECTED_UMAX"))
        edge = dict(FLAT, output_only_frozen_D=[(100.0, 99.0)] * 3)  # g = 0.01 exactly: not < 0.01
        self.assertEqual(u_output(edge)["per_head_G"]["output_only_frozen_D"], 0.01)
        self.assertEqual(self.check(u_output(edge))["U"], 38400)
        worse = dict(FLAT, raw_waypoint=[(2.0, 2.2), (2.0, 1.999), (2.0, 1.998)])  # negative g allowed, median used
        self.assertEqual(self.check(u_output(worse))["U"], 19200)
        RESULTS["u_paths"] = {"flat": out["U"], "raw_slow": out_umax["U"], "edge_0.01": 38400, "negative_g": 19200}

    def test_refusals(self):
        table = {}
        good = u_output(FLAT)
        good_raw = canonical(good)

        def refused(name, **kw):
            with self.assertRaises(ValueError, msg=name) as caught:
                self.check(**kw)
            table[name] = str(caught.exception)[:80]

        refused("v2_output", u=dict(good, schema="skillformer_u_rule_application_v2"))
        refused("v3_output", u=dict(good, schema="skillformer_u_rule_application_v3"))
        refused("stopped", u=dict(good, status="STOPPED_REPORT", U=None))
        refused("u_lies", u=dict(good, U=38400))
        refused("status_lies", u=dict(good, status="U_SELECTED_UMAX"))
        bad = copy.deepcopy(good)
        bad["per_seed"]["raw_waypoint"]["1001"]["g"] = 0.001
        refused("g_differs", u=bad)
        refused("G_differs", u=dict(good, per_head_G=dict(good["per_head_G"], raw_waypoint=0.0)))
        refused("other_tool", u=dict(good, tool={"compute_u_v4_sha256": "8" * 64}))
        refused("other_excerpt", u=good, excerpt=b"another text")
        refused("other_candidate", u=dict(good, selected_candidate="L"))
        refused("u_max_differs", u=dict(good, U_max=19200))
        refused("five_h_runs", u=dict(good, h_arm=dict(list(good["h_arm"].items())[:5])))
        refused("extra_key", u=dict(good, note="x"))
        bad = copy.deepcopy(good)
        bad["per_seed"]["raw_waypoint"]["1002"]["m_H"] = 2
        refused("int_minimum", u=bad)
        bad = copy.deepcopy(good)
        bad["per_seed"]["raw_waypoint"]["1002"].update(m_H=0.0)
        refused("zero_minimum", u=bad)
        refused("not_canonical", u=good, u_raw=json.dumps(good, indent=1, sort_keys=True).encode())
        refused("duplicate_key", u=good, u_raw=good_raw.replace(b'{"U":19200', b'{"U":19200,"U":19200', 1))
        refused("nan", u=good, u_raw=good_raw.replace(b'"m_H":2.0', b'"m_H":NaN', 1))
        refused("confirmation_other_output", u=good, conf=confirmation(good_raw, 19200, compute_u_sha256="9" * 64))
        refused("confirmation_other_u", u=good, conf=confirmation(good_raw, 38400))
        refused("confirmation_other_candidate", u=good, conf=confirmation(good_raw, 19200, selected_candidate="L"))
        refused("confirmation_no_words", u=good, conf=confirmation(good_raw, 19200, user_words_verbatim=" "))
        refused("confirmation_local_time", u=good,
                conf=confirmation(good_raw, 19200, confirmed_at_utc="2026-11-20T09:00:00+08:00"))
        refused("confirmation_not_canonical", u=good, conf=json.dumps(json.loads(confirmation(good_raw, 19200)),
                                                                      indent=1).encode())
        refused("plan_other_branch", u=good, branch="L")
        refused("plan_other_u", u=good, plan_u=38400)
        refused("plan_u_float", u=good, plan_u=19200.0)
        RESULTS["u_refusals"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
