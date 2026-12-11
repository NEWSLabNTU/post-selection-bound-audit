# -*- coding: utf-8 -*-
"""prepare_step2_v2 + make_e_plan_v1 + the REAL stage v20 check_batch (package 2b; design V3 sections 3-7, tests 5-7).
Suite `p2bprep` (server, CPU).

Test-only inputs (labelled and disclosed): a synthetic compute_u_v4-shaped U output whose g/G/status/U are consistent
with amendment v6.1 item 5 and which names the frozen compute_u_v4 SHA (so u_approval_check_v2 recomputes and accepts
it), a synthetic user confirmation, the reviewed amendment v6.1 excerpt. One declared patch: in test_q2_two_lanes the
E-det determinism report (which needs real E-det training evidence) is replaced by a report dict of release 2; the
triple state, its pin and every other check run unpatched.

1  make_e_plan_v1 builds a v3 plan from the approval; register writes every row once.
2  Q1 batch: deterministic; max_parallel 2 refused; the real stage v20 check_batch accepts the six runs (entry v3,
   boundary v17 common gate, plan row, no lock).
3  Q1c batch accepted by the real check; a joint-free batch carries no joint decision.
4  E-det before a registered lock refused; after a Q-b lock (Q1 failures on both heads registered through the ledger and
   the registry): the Edet_Qb pair batch at max_parallel 2 is accepted by the real check (lock binding, pair flag),
   the Edet_Qa batch is refused (not the locked path), the pair at 1 is refused.
5  Q2b before the Q1c gate is satisfied refused; with the triple state PENDING (no report) refused at 1 and 2 lanes.
6  Q2b main rows at 2 lanes with a COMPLETE_VALID release-2 triple state (declared report patch) accepted by the real
   check (lane pins equal, lock binding); joint rows without a decision refused.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1), str(STEP2)]
import s2_paths_v1  # noqa: E402

import a4_remote_stage_v20 as stage  # noqa: E402
import attempt_ledger_v2 as L  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import edet_report_v3 as rep3  # noqa: E402
import lock_q_grid_v3 as ql  # noqa: E402
import make_e_plan_v1 as mk  # noqa: E402
import prepare_step2_v2 as prep  # noqa: E402
import q_lock_registry_v1 as reg  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
import u_approval_check_v2 as uac  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

FIX = STEP2 / "FIXTURES_P2"
DEPLOYED = Path(json.loads((FIX / "task_spec.json").read_bytes())["module_root"])
EXCERPT = P1 / "SERVER_FIXTURES_S2" / er.CALIBRATION_EXCERPT_NAME
RESULTS = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return {"path": str(path), "sha256": sha(Path(path).read_bytes())}


def u_sources(tmp, work):
    """Synthetic U output (U = 19,200: every g = 0.005) and confirmation, plus the reviewed excerpt."""
    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.99, "g": (2.0 - 1.99) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}
    g_table, G, status, U = uac.recompute(per_seed)
    excerpt_raw = EXCERPT.read_bytes()
    u = {"schema": uac.SCHEMA_V4, "status": status, "selected_candidate": "Q", "U": U, "U_max": uac.U_MAX,
         "rule": uac.RULE, "per_seed": per_seed, "per_head_G": G,
         "h_arm": {"h%d" % i: {"test": True} for i in range(6)},
         "calibration_arm": {"c%d" % i: {"test": True} for i in range(6)},
         "amendment_excerpt": {"path": "/test/excerpt", "sha256": sha(excerpt_raw)},
         "tool": {"compute_u_v4_sha256": uac.COMPUTE_U_V4_SHA256}}
    u_raw = canonical(u)
    conf_raw = canonical({"user_words_verbatim": "TEST ONLY", "confirmed_at_utc": "2026-11-15T00:00:00Z",
                          "compute_u_sha256": sha(u_raw), "selected_candidate": "Q", "U": U})
    files = {"compute_u": ("u_output.json", u_raw), "confirmation": ("u_confirmation.json", conf_raw),
             "amendment_excerpt": (EXCERPT.name, excerpt_raw)}
    local = Path(tmp) / "u_local"
    local.mkdir()
    out = {}
    for name, (fname, raw) in files.items():
        (local / fname).write_bytes(raw)
        out[name] = {"server_path": str(Path(work) / prep.PLAN_DIR / fname), "sha256": sha(raw),
                     "local_path": str(local / fname)}
    return out


def closure_source(name, expected):
    for folder in (HERE,) + tuple(s2_paths_v1.FOLDERS) + (FIX, DEPLOYED):
        path = Path(folder) / name
        if path.is_file() and sha(path.read_bytes()) == expected:
            return path
    raise AssertionError("no source with the pinned bytes for " + name)


def assemble(files, work, entry):
    base = Path(work) / entry
    for rel, raw in files.items():
        if rel.startswith("task/") or rel.startswith("plan/"):
            path = (base / rel[5:]) if rel.startswith("task/") else (Path(work) / prep.PLAN_DIR / rel[5:])
            if path.exists():
                assert path.read_bytes() == raw, rel
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
    bundle = Path(str(base) + "_bundle")
    bundle.mkdir(parents=True, exist_ok=True)
    for name, expected in stage.REVIEWED.items():
        shutil.copyfile(closure_source(name, expected), bundle / name)
    shutil.copyfile(HERE / "a4_remote_stage_v20.py", bundle / "a4_remote_stage_v20.py")
    spec = json.loads(files["task/task_spec.json"])
    request = json.loads(files["task/request_%s.json" % spec["runs"][0]["run_id"]])
    for item in list(spec["shared"].values()) + list(request["model_sources"].values()) + [spec["plan"]]:
        target = Path(item["path"])
        if not target.exists():
            source = DEPLOYED / target.name
            assert sha(source.read_bytes()) == item["sha256"], target.name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    return bundle


CHECK = r"""
import json, sys
bundle = sys.argv[1]
sys.path[:0] = [bundle]
import a4_remote_stage_v20 as stage
spec = json.loads(open(sys.argv[2] + "/task_spec.json", "rb").read())
info = stage.check_batch(spec)
print(json.dumps({"purpose": info["purpose"], "segment": info["segment"], "edet": info["edet"],
                  "lock": info["q_lock_sha256"], "runs": sorted(info["identities"]),
                  "continuation_sha256": info["continuation_sha256"]}))
"""


def real_check(bundle):
    proc = subprocess.run([sys.executable, "-I", "-B", "-c", CHECK, str(bundle), str(bundle)[:-len("_bundle")]],
                          capture_output=True, text=True, timeout=900)
    if proc.returncode != 0:
        raise AssertionError("stage v20 check_batch refused:\n" + proc.stderr[-4000:])
    return json.loads(proc.stdout.strip().splitlines()[-1])


class Prepare(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.sources = u_sources(self.tmp, self.work)
        cfg = {"schema": mk.CONFIG_SCHEMA, "branch": "Q", "u_sources": self.sources}
        (self.tmp / "mk.json").write_bytes(json.dumps(cfg).encode())
        mk.write((self.tmp / "mk.json").read_bytes(), self.tmp / "plan_out")
        self.plan_raw = (self.tmp / "plan_out" / "e_plan.json").read_bytes()
        self.plan = json.loads(self.plan_raw)
        self.plan_sha = sha(self.plan_raw)
        self.ledger = self.tmp / "ledger"
        self.registered = mk.register(self.tmp / "plan_out", self.ledger)
        self.n = 0

    def config(self, segment, rows, max_parallel=1, joint=None, proceed=(), edet_inputs=None):
        self.n += 1
        expiry = (datetime.now(timezone.utc) + timedelta(hours=40)).replace(microsecond=0)
        return {"schema": prep.CONFIG_SCHEMA,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": str(self.work), "entry": "a4_s2e_%s_b%d" % (self.plan_sha[:8], self.n),
                "limits": {"seconds": 16200, "output_bytes": 46137344, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
                "max_parallel": max_parallel, "plan": pin(self.tmp / "plan_out" / "e_plan.json"),
                "u_local": {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in self.sources.items()},
                "segment": segment, "rows": rows, "ledger_root": str(self.ledger), "rulings": None,
                "joint_decision": joint, "edet_inputs": edet_inputs, "q1c_proceed": list(proceed)}

    def seg_ids(self, segment, order=True):
        rows = self.plan["segments"][segment]["rows"]
        if order:  # DD5 D6: learning rate high to low, the two heads of one seed adjacent, joint last
            rows = sorted(rows, key=lambda r: (r["role"] == "joint", -r["learning_rate"], r["q"], r["seed"],
                                               r["head"]))
        return [r["run_id"] for r in rows]

    def settle(self, segment, kinds, lock=None):
        """Drive ledger rows to a result: kinds {run_id: 'pass'|'numeric'}."""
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
        self.assertEqual(lock["decision"], "Q-b")
        return reg.register_lock(self.ledger, self.plan_sha, lock_raw)

    def test_1_2_3_stage1(self):
        self.assertEqual(self.registered["rows_registered"],
                         sum(len(s["rows"]) for s in self.plan["segments"].values()))
        cfg = self.config("Q1", self.seg_ids("Q1"))
        a, b = prep.build(cfg), prep.build(cfg)
        self.assertEqual(a, b)
        with self.assertRaises(prep.PrepareError):
            prep.build(self.config("Q1", self.seg_ids("Q1"), max_parallel=2))
        got = real_check(assemble(a, self.work, cfg["entry"]))
        self.assertEqual((got["segment"], got["edet"], got["lock"], len(got["runs"])), ("Q1", None, None, 6))
        cfg = self.config("Q1c", self.seg_ids("Q1c"))
        got_c = real_check(assemble(prep.build(cfg), self.work, cfg["entry"]))
        self.assertEqual((got_c["segment"], len(got_c["runs"])), ("Q1c", 6))
        RESULTS["stage1"] = {"Q1": got, "Q1c": got_c}

    def test_4_edet(self):
        roles = {r["role"]: r["run_id"] for r in self.plan["segments"]["Edet_Qb"]["rows"]}
        pair = [roles["edet_pair_a"], roles["edet_pair_b"]]
        with self.assertRaisesRegex(Exception, "no Q lock is registered"):
            prep.build(self.config("Edet_Qb", pair, max_parallel=2))
        lock_sha = self.register_qb()
        cfg = self.config("Edet_Qb", pair, max_parallel=2)
        files = prep.build(cfg)
        for rel, raw in files.items():
            if rel.startswith("task/policy_"):
                self.assertTrue(json.loads(raw)["calibration_pilot"]["edet_pair_parallel_authorized"])
        got = real_check(assemble(files, self.work, cfg["entry"]))
        self.assertEqual((got["segment"], got["edet"], got["lock"]), ("Edet_Qb", "pair", lock_sha))
        with self.assertRaises((prep.PrepareError, BoundaryError)):  # roster v2 check_edet_batch refuses
            prep.build(self.config("Edet_Qb", pair, max_parallel=1))
        qa = {r["role"]: r["run_id"] for r in self.plan["segments"]["Edet_Qa"]["rows"]}
        with self.assertRaisesRegex(Exception, "not on the locked path"):
            prep.build(self.config("Edet_Qa", [qa["edet_pair_a"], qa["edet_pair_b"]], max_parallel=2))
        RESULTS["edet"] = got

    def q2_main(self):
        return [rid for rid in self.seg_ids("Q2b")
                if next(r for r in self.plan["segments"]["Q2b"]["rows"] if r["run_id"] == rid)["role"] != "joint"]

    def test_5_q2_refusals(self):
        self.register_qb()
        main = self.q2_main()[:2]
        with self.assertRaisesRegex(Exception, "needs its closeout or a pinned proceed record"):
            prep.build(self.config("Q2b", main))
        self.settle("Q1c", {r["run_id"]: "pass" for r in self.plan["segments"]["Q1c"]["rows"]})
        for mp in (1, 2):
            with self.assertRaisesRegex(Exception, "E-det is PENDING"):
                prep.build(self.config("Q2b", main, max_parallel=mp))
        RESULTS["q2_refusals"] = "Q1c gate, triple PENDING at 1 and 2 lanes"

    def test_6_q2_two_lanes(self):
        lock_sha = self.register_qb()
        self.settle("Q1c", {r["run_id"]: "pass" for r in self.plan["segments"]["Q1c"]["rows"]})
        self.settle("Edet_Qb", {r["run_id"]: "pass" for r in self.plan["segments"]["Edet_Qb"]["rows"]}, lock=lock_sha)
        original = prep._edet_report  # DECLARED PATCH: real E-det evidence does not exist in a unit test
        prep._edet_report = lambda m, plan_raw, plan_sha, inputs: {
            "schema": rep3.SCHEMA, "plan_sha256": plan_sha, "segment": "Edet_Qb", "reproducibility": "bitwise",
            "release": 2, "reasons": [], "test_patch": True}
        try:
            main = self.q2_main()[:2]
            cfg = self.config("Q2b", main, max_parallel=2, edet_inputs={"batches": [], "runs": {},
                                                                         "preregistration_sha256": "0" * 64})
            files = prep.build(cfg)
            gates = json.loads(files["task/gates.json"])
            self.assertEqual((gates["triple_state"]["state"], gates["triple_state"]["release"]), ("COMPLETE_VALID", 2))
            pins = {json.loads(raw)["calibration_pilot"]["e_two_lane_triple_state_sha256"]
                    for rel, raw in files.items() if rel.startswith("task/policy_")}
            self.assertEqual(pins, {gates["triple_state_sha256"]})
            got = real_check(assemble(files, self.work, cfg["entry"]))
            self.assertEqual((got["segment"], got["lock"]), ("Q2b", lock_sha))
            joint = [r["run_id"] for r in self.plan["segments"]["Q2b"]["rows"] if r["role"] == "joint"]
            with self.assertRaises(prep.PrepareError):
                prep.build(self.config("Q2b", joint, edet_inputs={"batches": [], "runs": {},
                                                                  "preregistration_sha256": "0" * 64}))
        finally:
            prep._edet_report = original
        RESULTS["q2_two_lanes"] = got


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
