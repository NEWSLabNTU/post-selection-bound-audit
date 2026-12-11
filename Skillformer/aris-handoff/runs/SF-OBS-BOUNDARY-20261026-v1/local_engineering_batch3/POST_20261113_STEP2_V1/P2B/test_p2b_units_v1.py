# -*- coding: utf-8 -*-
"""Package 2b unit tests (server, CPU; suite `p2bunit`). PACKAGE2B_DESIGN_ADDENDUM_V3.md section 9 tests 1-5b and 8
(counting core), carry-forward P2B_DESIGN_CARRY_FORWARD_V1 items 1-2.

1  roster v2: Q1c rows, both Q paths, no identity collision, plan schemas v2/v3 refuse each other, calibration roster
   identical to v1.
2  lock v3 decision table through classify_segment (gates v3): both heads with U empty -> Q-b; both heads with U
   non-empty -> UNRESOLVED; one head, other head passing -> STOP_REPORT [head_discordant]; same-head H and opposite-head
   H -> STOP_REPORT with head_discordant plus the H row (full reason list checked); all pass -> Q-a; H only ->
   STOP_REPORT; EVIDENCE_INCOMPLETE rereads 0 -> O, reread used -> H.
3  rulings: COMMON_Q_B on a pure head-discordant pending record -> decided Q-b bound to the ruling and verify_lock
   recomputes it; refused on another pending record, on same-head-H and opposite-head-H records, PER_HEAD (no lock),
   a forged reason list (H recomputed).
3b W rows: both heads failing plus a tier-B row without ruling -> UNRESOLVED; REGISTERED_OOM -> INFRA_RETRY_ONCE (still
   unresolved), and after a passing retry -> Q-b; NOT_OOM -> H, Q-b with reported_stops.
4  registry: first registration, identical re-registration, byte-different lock refused, pending never registered,
   another plan refused, interrupted registration refused, pending records write-once.
5b E-det triple state: pair tier-A OOM + completed partner -> INCOMPLETE; pair tier-B (before and after REGISTERED_OOM)
   -> INCOMPLETE; both pair OOM -> INCOMPLETE; both pair never started -> PENDING; one pair member paused while the
   partner trained -> INCOMPLETE; solo OOM -> PENDING, solo OOM twice -> INCOMPLETE; solo NOT_OOM -> INCOMPLETE; all
   pass without report -> PENDING; with an invalid report -> INCOMPLETE; with release 1 / 2 -> COMPLETE_VALID; admits_q2
   refuses 2 lanes on release 1 and any lane on INCOMPLETE.
8  enf_count: non-finite records in several separated batches all counted, final partial batch visited, overflow of
   finite values is not counted, one NaN counts the record once, aggregation with null pooled proportion.
"""
from __future__ import annotations

import copy
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
P1 = HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1), str(HERE.parent)]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v2 as sch  # noqa: E402
import e_roster_v1 as er1  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import edet_report_v3 as rep3  # noqa: E402
import edet_triple_state_v1 as ts  # noqa: E402
import enf_count_v1 as enf  # noqa: E402
import eng_gates_v3 as g3  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
import lock_q_grid_v3 as ql  # noqa: E402
import make_e_plan_v1 as mk  # noqa: E402
import q_lock_registry_v1 as reg  # noqa: E402
import test_rules_v2 as t2  # noqa: E402  (failure records and gate inputs; shapes are schema-version independent)
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

RESULTS = {}
R, O = "raw_waypoint", "output_only_frozen_D"
U = 19200


def make_plan(u=U):
    plan = {"schema": er.PLAN_SCHEMA_E, "branch": "Q", "U": u, "attention": er.ATTENTION["Q"],
            "segments": {seg: {"rows": mk.segment_rows(seg, u)} for seg in er.SEGMENTS["Q"]}}
    raw = canonical(plan)
    return plan, raw, hashlib.sha256(raw).hexdigest()


def attempt(identity, n, kind="pass", lock=None, rereads=0, gate=None):
    if kind == "gatefail":  # an accepted completion failing the learning gate (median not below step 0)
        kind, gate = "pass", t2.gate_flat(identity["updates"], 2.0, step0=1.0)
    rec = t2.attempt(identity, n, kind, lock, rereads, gate)
    rec["identity"] = copy.deepcopy(identity)
    return rec


def history(identity, records):
    return {"schema": sch.SCHEMA_HISTORY, "identity": copy.deepcopy(identity), "attempts": records}


def ruling_for(record, value):
    failure = record["failure"]
    label = fk.memory_like(failure["failure_evidence"]["exception_types"], failure["error"])
    return {"schema": sch.SCHEMA_RULING, "attempt_id": record["attempt_id"],
            "failure_record_sha256": failure["record_sha256"], "memory_like": label, "ruling": value,
            "user_reply_verbatim": "test ruling", "replied_at_utc": "2026-11-14T01:00:00Z"}


class Fx:
    def __init__(self):
        self.plan, self.raw, self.sha = make_plan()
        self.approval = {"selected_candidate": "Q", "U": U, "compute_u_sha256": "1" * 64,
                         "confirmation_sha256": "2" * 64}

    def rows(self, segment):
        return {row["run_id"]: row for row in self.plan["segments"][segment]["rows"]}

    def ident(self, segment, row):
        return sch.history_identity(er.PLAN_SCHEMA_E, self.sha, segment, row, er.ATTENTION["Q"])

    def histories(self, segment, states, lock=None):
        """states: {run_id: [kind, ...]} (attempt kinds of test_rules_v2.attempt); default: no attempt."""
        out = {}
        for rid, row in self.rows(segment).items():
            identity = self.ident(segment, row)
            kinds = states.get(rid, [])
            out[rid] = history(identity, [attempt(identity, i, k(kind), lock, rereads=(1 if kind == "incomplete1" else 0))
                                          for i, kind in enumerate(kinds)])
        return out


def q1_ids(fx):
    rows = fx.rows("Q1")
    raw = sorted(rid for rid, r in rows.items() if r["head"] == R)
    out = sorted(rid for rid, r in rows.items() if r["head"] == O)
    return raw, out


def k(kind):
    return {"incomplete1": "incomplete"}.get(kind, kind)


class Roster(unittest.TestCase):
    def test_1_roster_v2(self):
        rows = er.expected_rows("Q", "Q1c", U)
        self.assertEqual(sorted((r["q"], r["head"], r["learning_rate"], r["seed"], r["role"]) for r in rows),
                         sorted(("full", h, 1e-4, s, "main") for h in (R, O) for s in (1001, 1002, 1003)))
        self.assertTrue(all("Q1c" in path for path in er.PATHS["Q"]))
        self.assertNotIn("Q1c", er.SEGMENT_LOCK)
        fx = Fx()
        er.check_plan_roster(fx.plan, fx.approval)
        plan1 = dict(fx.plan, schema=er1.PLAN_SCHEMA_E)
        with self.assertRaises(BoundaryError):
            er.check_plan_roster(plan1, fx.approval)
        with self.assertRaises(BoundaryError):
            er1.check_plan_roster(fx.plan, fx.approval)
        self.assertEqual(er.calibration_rows(), er1.calibration_rows())
        ids = [r["run_id"] for seg in er.SEGMENTS["Q"] for r in mk.segment_rows(seg, U)]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(er.RUN_ID_RE.fullmatch(i) for i in ids))
        RESULTS["1_roster"] = {"rows": len(ids), "longest_run_id": max(len(i) for i in ids)}


class Lock(unittest.TestCase):
    def setUp(self):
        self.fx = Fx()
        self.raw_ids, self.out_ids = q1_ids(self.fx)

    def build(self, states, rulings=None, ruling_raw=None):
        hs = self.fx.histories("Q1", states)
        return ql.build_lock(self.fx.raw, self.fx.sha, self.fx.approval, hs, rulings, ruling_raw), hs

    def all_pass(self):
        return {rid: ["pass"] for rid in self.raw_ids + self.out_ids}

    def test_2_table(self):
        out = {}
        s = self.all_pass()
        (_, rec), _ = self.build(s)
        self.assertEqual(rec["decision"], "Q-a")
        out["all_pass"] = rec["decision"]
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]; s[self.out_ids[0]] = ["gatefail"]
        (_, rec), _ = self.build(s)
        self.assertEqual((rec["decision"], rec["schema"]), ("Q-b", ql.SCHEMA_LOCK))
        out["both_heads"] = rec["decision"]
        s[self.out_ids[1]] = []  # not started -> unresolved: the lock waits (broad reading)
        (_, rec), _ = self.build(s)
        self.assertEqual(rec["decision"], "UNRESOLVED")
        out["both_heads_unresolved"] = rec["decision"]
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]
        (_, rec), _ = self.build(s)
        self.assertEqual(rec["decision"], "STOP_REPORT")
        self.assertEqual(rec["reasons"], [{"reason": "head_discordant", "failing_head": R}])
        out["one_head"] = rec["reasons"]
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]; s[self.raw_ids[1]] = ["io"]
        (_, rec), _ = self.build(s)
        self.assertEqual([r["reason"] for r in rec["reasons"]], ["head_discordant", "closed_stop"])
        self.assertEqual(rec["reasons"][1]["run_id"], self.raw_ids[1])
        out["same_head_H"] = rec["reasons"]
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]; s[self.out_ids[0]] = ["timelimit"]
        (_, rec), _ = self.build(s)
        self.assertEqual([r["reason"] for r in rec["reasons"]], ["head_discordant", "closed_stop"])
        self.assertEqual(rec["reasons"][1]["head"], O)
        out["opposite_head_H"] = rec["reasons"]
        s = self.all_pass(); s[self.out_ids[2]] = ["config"]
        (_, rec), _ = self.build(s)
        self.assertEqual((rec["decision"], [r["reason"] for r in rec["reasons"]]), ("STOP_REPORT", ["closed_stop"]))
        s = self.all_pass(); s[self.out_ids[2]] = ["incomplete"]
        (_, rec), _ = self.build(s)
        self.assertEqual(rec["decision"], "UNRESOLVED")
        s[self.out_ids[2]] = ["incomplete1"]
        (_, rec), _ = self.build(s)
        self.assertEqual(rec["decision"], "STOP_REPORT")
        self.assertEqual(rec["reasons"][0]["stop_reason"], "EVIDENCE_INCOMPLETE_AFTER_REREAD")
        out["evidence_incomplete"] = "rereads 0 -> UNRESOLVED; used -> H"
        RESULTS["2_table"] = out

    def ruling(self, pending_raw, decision="COMMON_Q_B"):
        return canonical({"schema": ql.SCHEMA_RULING, "contract_id": ql.CONTRACT, "matter": ql.RULING_MATTER,
                          "e_plan_sha256": self.fx.sha, "pending_lock_sha256": hashlib.sha256(pending_raw).hexdigest(),
                          "decision": decision, "user_words_verbatim": "test", "decided_at_utc": "2026-11-15T01:00:00Z"})

    def test_3_rulings(self):
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]
        (pending_raw, pending), hs = self.build(s)
        ruling = self.ruling(pending_raw)
        (lock_raw, lock), _ = self.build(s, ruling_raw=ruling)
        self.assertEqual((lock["decision"], lock["user_ruling_sha256"]), ("Q-b", hashlib.sha256(ruling).hexdigest()))
        ql.verify_lock(self.fx.raw, self.fx.sha, self.fx.approval, lock_raw, hs, None, ruling)
        with self.assertRaises(BoundaryError):
            ql.verify_lock(self.fx.raw, self.fx.sha, self.fx.approval, lock_raw, hs, None, None)
        with self.assertRaises(BoundaryError):
            self.build(s, ruling_raw=self.ruling(pending_raw, "PER_HEAD_GRIDS_AMENDMENT"))
        with self.assertRaises(BoundaryError):
            self.build(s, ruling_raw=self.ruling(b"another pending record"))
        for extra in ({self.raw_ids[1]: ["io"]}, {self.out_ids[0]: ["timelimit"]}):
            s2 = {**s, **extra}
            (p_raw, _), _ = self.build(s2)
            with self.assertRaises(BoundaryError):
                self.build(s2, ruling_raw=self.ruling(p_raw))
        RESULTS["3_rulings"] = "COMMON_Q_B binds; PER_HEAD, other pending, same/opposite-head H refused"

    def test_3b_w_rows(self):
        s = self.all_pass(); s[self.raw_ids[0]] = ["numeric"]; s[self.out_ids[0]] = ["numeric"]
        s[self.raw_ids[1]] = ["memlike"]
        (_, rec), hs = self.build(s)
        self.assertEqual(rec["decision"], "UNRESOLVED")
        self.assertEqual(rec["unresolved"], {self.raw_ids[1]: "AWAITING_TIER_B_RULING"})
        memrec = hs[self.raw_ids[1]]["attempts"][0]
        (_, rec), _ = self.build(s, {self.raw_ids[1]: {memrec["attempt_id"]: ruling_for(memrec, "REGISTERED_OOM")}})
        self.assertEqual(rec["decision"], "UNRESOLVED")
        self.assertEqual(rec["unresolved"], {self.raw_ids[1]: "INFRA_RETRY_ONCE"})
        s_retry = dict(s, **{self.raw_ids[1]: ["memlike", "pass"]})
        hs2 = self.fx.histories("Q1", s_retry)
        first = hs2[self.raw_ids[1]]["attempts"][0]
        rul = {self.raw_ids[1]: {first["attempt_id"]: ruling_for(first, "REGISTERED_OOM")}}
        _, rec = ql.build_lock(self.fx.raw, self.fx.sha, self.fx.approval, hs2, rul)
        self.assertEqual(rec["decision"], "Q-b")
        (_, rec), _ = self.build(s, {self.raw_ids[1]: {memrec["attempt_id"]: ruling_for(memrec, "NOT_OOM")}})
        self.assertEqual(rec["decision"], "Q-b")
        self.assertEqual(rec["reported_stops"][0]["stop_reason"], "MEMORY_LIKE_RULED_NOT_OOM")
        RESULTS["3b_w_rows"] = "unresolved -> REGISTERED_OOM retry -> Q-b; NOT_OOM -> H reported"


class Registry(unittest.TestCase):
    def test_4_registry(self):
        fx = Fx()
        raw_ids, out_ids = q1_ids(fx)
        states = {rid: ["pass"] for rid in raw_ids + out_ids}
        hs = fx.histories("Q1", states)
        lock_raw, _ = ql.build_lock(fx.raw, fx.sha, fx.approval, hs)
        other = dict(states, **{raw_ids[0]: ["numeric"], out_ids[0]: ["numeric"]})
        other_raw, other_rec = ql.build_lock(fx.raw, fx.sha, fx.approval, fx.histories("Q1", other))
        assert other_rec["decision"] == "Q-b"
        states[raw_ids[0]] = []
        pending_raw, _ = ql.build_lock(fx.raw, fx.sha, fx.approval, fx.histories("Q1", states))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / fx.sha[:8]).mkdir()
            with self.assertRaises(BoundaryError):
                reg.register_lock(root, fx.sha, pending_raw)
            self.assertEqual(reg.record_pending(root, fx.sha, pending_raw)[0], "p0.json")
            self.assertEqual(reg.record_pending(root, fx.sha, pending_raw)[0], "p0.json")
            first = reg.register_lock(root, fx.sha, lock_raw)
            self.assertEqual(reg.register_lock(root, fx.sha, lock_raw), first)
            with self.assertRaises(BoundaryError):
                reg.register_lock(root, fx.sha, other_raw)
            with self.assertRaises(BoundaryError):
                reg.register_lock(root, "e" * 64, lock_raw)
            self.assertEqual(reg.registered(root, fx.sha)[1], first)
            (root / fx.sha[:8] / "QLOCK" / "lock_registration.json").unlink()
            with self.assertRaises(BoundaryError):
                reg.registered(root, fx.sha)
        RESULTS["4_registry"] = "first, identical, byte-different, pending, other plan, interrupted"


class Triple(unittest.TestCase):
    def setUp(self):
        self.fx = Fx()
        hs = self.fx.histories("Q1", {rid: ["pass"] for rid in sum(q1_ids(self.fx), [])})
        hs[q1_ids(self.fx)[0][0]] = self.fx.histories("Q1", {q1_ids(self.fx)[0][0]: ["numeric"]})[q1_ids(self.fx)[0][0]]
        hs[q1_ids(self.fx)[1][0]] = self.fx.histories("Q1", {q1_ids(self.fx)[1][0]: ["numeric"]})[q1_ids(self.fx)[1][0]]
        self.lock_raw, self.lock = ql.build_lock(self.fx.raw, self.fx.sha, self.fx.approval, hs)
        assert self.lock["decision"] == "Q-b"
        self.lock_sha = hashlib.sha256(self.lock_raw).hexdigest()
        self.roles = {r["role"]: rid for rid, r in self.fx.rows("Edet_Qb").items()}

    def state(self, kinds, rulings=None, report=None):
        states = {self.roles[role]: v for role, v in kinds.items()}
        hs = self.fx.histories("Edet_Qb", states, lock=self.lock_sha)
        _, rec = ts.triple_state(self.fx.raw, self.fx.sha, self.fx.approval, self.lock_raw, hs, rulings, report)
        return rec, hs

    def test_5b_states(self):
        P = ["pass"]
        cases = {
            "pair_oom_partner_done": ({"edet_pair_a": ["oom"], "edet_pair_b": P, "edet_solo": P}, "INCOMPLETE"),
            "pair_tierB_no_ruling": ({"edet_pair_a": ["memlike"], "edet_pair_b": P, "edet_solo": P}, "INCOMPLETE"),
            "both_pair_oom": ({"edet_pair_a": ["oom"], "edet_pair_b": ["oom"], "edet_solo": []}, "INCOMPLETE"),
            "pair_never_started": ({"edet_pair_a": ["gpu"], "edet_pair_b": ["gpu"], "edet_solo": []}, "PENDING"),
            "pair_paused_partner_trained": ({"edet_pair_a": ["paused"], "edet_pair_b": ["numeric"]}, "INCOMPLETE"),
            "solo_oom": ({"edet_pair_a": P, "edet_pair_b": P, "edet_solo": ["oom"]}, "PENDING"),
            "solo_oom_twice": ({"edet_pair_a": P, "edet_pair_b": P, "edet_solo": ["oom", "oom"]}, "INCOMPLETE"),
            "evidence_pending": ({"edet_pair_a": P, "edet_pair_b": ["awaiting"], "edet_solo": P}, "PENDING"),
            "all_pass_no_report": ({"edet_pair_a": P, "edet_pair_b": P, "edet_solo": P}, "PENDING"),
        }
        out = {}
        for name, (kinds, want) in cases.items():
            rec, _ = self.state(kinds)
            self.assertEqual(rec["state"], want, name)
            out[name] = rec["state"]
        kinds = {"edet_pair_a": ["memlike"], "edet_pair_b": P, "edet_solo": P}
        rec, hs = self.state(kinds)
        first = hs[self.roles["edet_pair_a"]]["attempts"][0]
        rec, _ = self.state(kinds, {self.roles["edet_pair_a"]: {first["attempt_id"]: ruling_for(first,
                                                                                                "REGISTERED_OOM")}})
        self.assertEqual(rec["state"], "INCOMPLETE")
        self.assertEqual(rec["rows"][self.roles["edet_pair_a"]]["class"], "INFRA_RETRY_ONCE")
        out["pair_tierB_registered_oom"] = rec["state"]
        kinds = {"edet_pair_a": P, "edet_pair_b": P, "edet_solo": ["memlike"]}
        rec, hs = self.state(kinds)
        self.assertEqual(rec["state"], "PENDING")
        first = hs[self.roles["edet_solo"]]["attempts"][0]
        rec, _ = self.state(kinds, {self.roles["edet_solo"]: {first["attempt_id"]: ruling_for(first, "NOT_OOM")}})
        self.assertEqual(rec["state"], "INCOMPLETE")
        all_pass = {"edet_pair_a": P, "edet_pair_b": P, "edet_solo": P}
        base_report = {"schema": rep3.SCHEMA, "plan_sha256": self.fx.sha, "segment": "Edet_Qb"}
        rec, _ = self.state(all_pass, report=dict(base_report, reproducibility="not_established", release=1,
                                                  reasons=["invalid evidence"]))
        self.assertEqual(rec["state"], "INCOMPLETE")
        for release in (1, 2):
            rec, _ = self.state(all_pass, report=dict(base_report, reproducibility="bitwise", release=release,
                                                      reasons=[]))
            self.assertEqual((rec["state"], rec["release"]), ("COMPLETE_VALID", release))
            self.assertTrue(ts.admits_q2(rec, self.fx.sha, self.lock_sha, 1))
            if release == 1:
                with self.assertRaises(BoundaryError):
                    ts.admits_q2(rec, self.fx.sha, self.lock_sha, 2)
            else:
                self.assertTrue(ts.admits_q2(rec, self.fx.sha, self.lock_sha, 2))
        rec, _ = self.state(cases["pair_oom_partner_done"][0])
        with self.assertRaises(BoundaryError):
            ts.admits_q2(rec, self.fx.sha, self.lock_sha, 1)
        RESULTS["5b_triple"] = out


class Closure(unittest.TestCase):
    def test_9_stage_v20_closure_complete(self):
        """Every project module imported (at any depth) by a stage v20 REVIEWED module is itself in REVIEWED (241 test
        t241p2b2 found u_approval_check_v2's import of e_attempt_schema_v1 missing; this checks the whole class)."""
        import ast
        import a4_remote_stage_v20 as stage
        folders = [HERE, P1, HERE.parent] + [Path(f) for f in s2_paths_v1.FOLDERS]
        project = {p.stem for folder in folders if folder.is_dir() for p in folder.glob("*.py")}
        names = dict(stage.REVIEWED, **{"a4_remote_stage_v20.py": None})
        missing = {}
        for name in names:
            source = next((folder / name for folder in folders if (folder / name).is_file()), None)
            if source is None:
                continue  # the 241 wire copy is not uploaded for the tests
            tree = ast.parse(source.read_bytes())
            for node in ast.walk(tree):
                mods = ([a.name for a in node.names] if isinstance(node, ast.Import) else
                        [node.module] if isinstance(node, ast.ImportFrom) and node.module and node.level == 0 else [])
                for mod in mods:
                    top = mod.split(".")[0]
                    if top in project and top + ".py" not in names and not top.startswith("test_"):
                        missing.setdefault(name, set()).add(top)
        self.assertEqual(missing, {}, "closure modules import unpinned project modules")
        RESULTS["9_closure"] = {"modules": len(names)}


class EnfCount(unittest.TestCase):
    def test_8_counting(self):
        import torch
        n, batch = 101, 32  # 4 batches, the last one partial (5 records)
        values = torch.zeros((n, 30, 2), dtype=torch.float64)
        bad = [0, 40, 63, 100]  # first, middle, batch end, last (partial) batch
        for i in bad:
            values[i, 3, 1] = float("nan")
        values[50] = 1e300  # finite but overflowing ADE arithmetic: not counted

        def predict(chunk):
            return chunk
        got = enf.count_target(predict, values, n, batch)
        self.assertEqual((got["status"], got["numerator"], got["denominator"], got["records_examined"]),
                         ("EVALUATED", len(bad), n, n))
        self.assertEqual(got["proportion"]["exact"], "4/101")
        report = enf.aggregate({"r1": dict(got, category="PRODUCT"),
                                "r2": {"status": "UNEVALUABLE_NO_CHECKPOINT", "category": None, "reason": "x"}})
        self.assertIsNone(report["categories"]["CALIBRATION_PREFIX_ONLY"]["pooled_proportion"])
        self.assertEqual(report["categories"]["PRODUCT"]["nonzero_runs"], ["r1"])
        self.assertTrue(report["report_to_user"])
        RESULTS["8_enf"] = {"numerator": got["numerator"], "denominator": n}


if __name__ == "__main__":
    import json
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
