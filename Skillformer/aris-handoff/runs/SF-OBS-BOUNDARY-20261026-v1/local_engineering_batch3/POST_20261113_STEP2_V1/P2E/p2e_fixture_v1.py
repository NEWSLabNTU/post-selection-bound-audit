# -*- coding: utf-8 -*-
"""Shared helpers for the package-2e tests (test only; 2026-11-16).

- u_sources38(tmp, work): TEST synthetic U sources with U = 38,400 (every g = 0.05, so U_SELECTED_UMAX through the real
  u_approval_check_v2.recompute) and the reviewed v6.1 excerpt (P2E carry-forward item 6: consistent U = 38,400);
- World: a real make_e_plan_v1 plan from those sources, registered in a temporary attempt_ledger_v2 ledger, with
  settle (drive rows to a result through the real ledger API), register_qb (the real lock_q_grid_v3 Q-b lock, registered
  by q_lock_registry_v1), and config() for prepare_step2_v2c (v63 pin, joint decision pin, E-det inputs);
- edet_patch(prep): the DECLARED PATCH of test_p2b_prepare_v1 test_6 (real E-det evidence does not exist in a test):
  prepare's _edet_report returns a release-2 bitwise report;
- d6_rows(plan, segment) and split_check(plan, segment, batches): the operator verification of a Q2b split (design V2
  section 3.4, carry-forward item 4): the D6 order is built first (segment_rows are sorted by run id), then disjoint
  complete coverage, intact head pairs, references to the same or an earlier batch, and joint rows last.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
FIX = STEP2 / "FIXTURES_P2"
FIX_E = STEP2 / "FIXTURES_P2E"
V63_FILE = FIX_E / "AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md"
JOINT_FILE = FIX_E / "JOINT_IDENTITY_DECISION_V1.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(Path(path).read_bytes())}


def u_sources38(tmp, work):
    import e_roster_v2 as er
    import prepare_step2_v2c as prep
    import u_approval_check_v2 as uac
    from formal_data_boundary_v3 import canonical
    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.9, "g": (2.0 - 1.9) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}
    _, G, status, U = uac.recompute(per_seed)
    assert (status, U) == ("U_SELECTED_UMAX", 38400), (status, U)
    excerpt_raw = (P1 / "SERVER_FIXTURES_S2" / er.CALIBRATION_EXCERPT_NAME).read_bytes()
    u = {"schema": uac.SCHEMA_V4, "status": status, "selected_candidate": "Q", "U": U, "U_max": uac.U_MAX,
         "rule": uac.RULE, "per_seed": per_seed, "per_head_G": G,
         "h_arm": {"h%d" % i: {"test": True} for i in range(6)},
         "calibration_arm": {"c%d" % i: {"test": True} for i in range(6)},
         "amendment_excerpt": {"path": "/test/excerpt", "sha256": sha(excerpt_raw)},
         "tool": {"compute_u_v4_sha256": uac.COMPUTE_U_V4_SHA256}}
    u_raw = canonical(u)
    conf_raw = canonical({"user_words_verbatim": "TEST ONLY", "confirmed_at_utc": "2026-11-16T00:00:00Z",
                          "compute_u_sha256": sha(u_raw), "selected_candidate": "Q", "U": U})
    files = {"compute_u": ("u_output.json", u_raw), "confirmation": ("u_confirmation.json", conf_raw),
             "amendment_excerpt": (er.CALIBRATION_EXCERPT_NAME, excerpt_raw)}
    local = Path(tmp) / "u_local"
    local.mkdir()
    out = {}
    for name, (fname, raw) in files.items():
        (local / fname).write_bytes(raw)
        out[name] = {"server_path": str(work) + "/" + prep.PLAN_DIR + "/" + fname, "sha256": sha(raw),
                     "local_path": str(local / fname)}
    return out


def d6_rows(plan, segment):
    """Plan rows of a segment in DD5 D6 execution order (segment_rows are sorted by run id, not executed in that
    order): learning rate high to low, the two heads of one (q, seed) adjacent, joint rows last."""
    rows = sorted(plan["segments"][segment]["rows"],
                  key=lambda r: (r["role"] == "joint", -r["learning_rate"], r["q"], r["seed"], r["role"], r["head"]))
    return rows


def split_check(plan, segment, batches):
    """Operator verification of a split of one segment into batches (lists of run ids, in launch order)."""
    import e_roster_v2 as er
    full = d6_rows(plan, segment)
    er.check_d6_order(full)
    order = [r["run_id"] for r in full]
    flat = [rid for batch in batches for rid in batch]
    if len(flat) != len(set(flat)):
        raise ValueError("the batches overlap")
    if flat != order:
        raise ValueError("the batches do not cover the segment exactly, in D6 order")
    where = {rid: i for i, batch in enumerate(batches) for rid in batch}
    rows = {r["run_id"]: r for r in full}
    groups = {}
    for r in full:
        if r["role"] in er.EDET_ROLES or r["role"] == "joint":
            continue
        groups.setdefault((r["q"], r["learning_rate"], r["seed"], r["updates"], r["role"]), []).append(r["run_id"])
    for key, members in groups.items():
        if len({where[m] for m in members}) != 1:
            raise ValueError("a head pair is cut across batches: %s" % (members,))
    for rid, r in rows.items():
        ref = r.get("reference_run_id")
        if ref is not None and where.get(ref, -1) > where[rid]:
            raise ValueError("%s references a row of a later batch" % rid)
    joint = [rid for rid in order if rows[rid]["role"] == "joint"]
    if joint and (any(where[j] != len(batches) - 1 for j in joint) or batches[-1][-len(joint):] != joint):
        raise ValueError("joint rows are not last in the last batch")
    for batch in batches:
        er.check_d6_order([rows[rid] for rid in batch])
    return True


class World:
    def __init__(self, tmp, work):
        import attempt_ledger_v2 as L  # noqa: F401
        import make_e_plan_v1 as mk
        self.tmp, self.work = Path(tmp), str(work)
        self.sources = u_sources38(self.tmp, self.work)
        cfg = {"schema": mk.CONFIG_SCHEMA, "branch": "Q", "u_sources": self.sources}
        (self.tmp / "mk.json").write_bytes(json.dumps(cfg).encode())
        mk.write((self.tmp / "mk.json").read_bytes(), self.tmp / "plan_out")
        self.plan_raw = (self.tmp / "plan_out" / "e_plan.json").read_bytes()
        self.plan = json.loads(self.plan_raw)
        assert self.plan["U"] == 38400
        self.plan_sha = sha(self.plan_raw)
        self.ledger = self.tmp / "ledger"
        mk.register(self.tmp / "plan_out", self.ledger)
        self.u_local = {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in self.sources.items()}
        self.lock_sha = None

    def ids(self, segment):
        return [r["run_id"] for r in d6_rows(self.plan, segment)]

    def config(self, b, segment, rows, *, seconds=36000, v63="default", max_parallel=1, joint=None,
               edet_inputs=None, proceed=(), expires_hours=40):
        import a4_action_common_v26c as c
        import prepare_step2_v2c as prep
        expiry = (datetime.now(timezone.utc) + timedelta(hours=expires_hours)).replace(microsecond=0)
        return {"schema": prep.CONFIG_SCHEMA,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": self.work, "entry": "a4_s2e_%s_b%d" % (self.plan_sha[:8], b),
                "limits": {"seconds": seconds, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
                "max_parallel": max_parallel, "plan": pin(self.tmp / "plan_out" / "e_plan.json"),
                "u_local": self.u_local, "segment": segment, "rows": list(rows), "ledger_root": str(self.ledger),
                "rulings": None, "joint_decision": joint, "edet_inputs": edet_inputs, "q1c_proceed": list(proceed),
                "v63": pin(V63_FILE) if v63 == "default" else v63}

    def settle(self, segment, kinds, lock=None):
        import attempt_ledger_v2 as L
        import e_roster_v2 as er
        import test_rules_v2 as t2
        led = L.Ledger(self.ledger, er.PLAN_SCHEMA_E, self.plan_sha, segment, er.ATTENTION["Q"], lock)
        rows = {r["run_id"]: r for r in self.plan["segments"][segment]["rows"]}
        for rid, kind in kinds.items():
            row, aid = rows[rid], "s2_k1_" + rid
            led.register_launch(row, aid, sha(aid.encode()), "a4_s2e_t_b0", "d" * 64)
            led.stage1(row, aid, {"status": "COMPLETE" if kind == "pass" else "FAILED", "readback_entry": "rb",
                                  "summary_sha256": "a" * 64}, "rb", "e" * 64)
            if kind == "pass":
                led.stage2(row, aid, "COMPLETE_ACCEPTED", "ev", "b" * 64, "f" * 64,
                           gate_inputs=t2.gate_flat(row["updates"]))
            else:
                led.stage2(row, aid, "FAILED_ACCEPTED", "ev", "b" * 64, "f" * 64, failure=t2.failure_for(aid, kind))

    def register_qb(self):
        import attempt_ledger_v2 as L
        import e_roster_v2 as er
        import lock_q_grid_v3 as ql
        import q_lock_registry_v1 as reg
        import test_rules_v2 as t2
        import u_approval_check_v2 as uac
        q1 = self.plan["segments"]["Q1"]["rows"]
        kinds = {r["run_id"]: "pass" for r in q1}
        kinds[next(r["run_id"] for r in q1 if r["head"] == t2.R)] = "numeric"
        kinds[next(r["run_id"] for r in q1 if r["head"] == t2.O)] = "numeric"
        self.settle("Q1", kinds)
        led = L.Ledger(self.ledger, er.PLAN_SCHEMA_E, self.plan_sha, "Q1", er.ATTENTION["Q"], None)
        hs = {r["run_id"]: led.state(r)[0] for r in q1}
        approval = uac.check_u_approval(*(Path(self.sources[k]["local_path"]).read_bytes()
                                          for k in ("compute_u", "confirmation")), "Q", self.plan["U"],
                                        Path(self.sources["amendment_excerpt"]["local_path"]).read_bytes())
        lock_raw, lock = ql.build_lock(self.plan_raw, self.plan_sha, approval, hs)
        assert lock["decision"] == "Q-b", lock["decision"]
        self.lock_sha = reg.register_lock(self.ledger, self.plan_sha, lock_raw)
        return self.lock_sha

    def open_q2b(self):
        """Q-b lock, Q1c all pass, E-det Qb all pass (with the declared E-det report patch active in the caller)."""
        lock = self.register_qb()
        self.settle("Q1c", {r["run_id"]: "pass" for r in self.plan["segments"]["Q1c"]["rows"]})
        self.settle("Edet_Qb", {r["run_id"]: "pass" for r in self.plan["segments"]["Edet_Qb"]["rows"]}, lock=lock)
        return lock


EDET_INPUTS = {"batches": [], "runs": {}, "preregistration_sha256": "0" * 64}


def edet_patch(prep):
    """DECLARED PATCH (as test_p2b_prepare_v1 test_6): real E-det evidence does not exist in a unit test."""
    import edet_report_v3 as rep3
    original = prep._edet_report
    prep._edet_report = lambda m, plan_raw, plan_sha, inputs: {
        "schema": rep3.SCHEMA, "plan_sha256": plan_sha, "segment": "Edet_Qb", "reproducibility": "bitwise",
        "release": 2, "reasons": [], "test_patch": True}
    return lambda: setattr(prep, "_edet_report", original)
