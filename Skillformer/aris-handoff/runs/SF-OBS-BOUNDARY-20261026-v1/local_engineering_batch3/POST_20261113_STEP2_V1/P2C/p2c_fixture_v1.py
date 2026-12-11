# -*- coding: utf-8 -*-
"""Test-only fixture for package 2c (server, CPU; 2026-11-14). Not a reviewed chain file; never used by an action.

World builds, in a temporary folder:
- a v3 Q plan from make_e_plan_v1 with the synthetic, consistent U sources of test_p2b_prepare_v1 (labelled TEST) and
  its rows registered in a REAL attempt_ledger_v2;
- row histories driven through the REAL ledger events (register_launch, stage1, stage1_transport, stage2), each
  attempt with its own write-once stage-1 entry (step2_entries_v1 STAGE1_SUMMARY.json) and, after stage 2, its own
  evidence entry (EVIDENCE_SUMMARY.json and, for a failed attempt with a prefix, returned/<run>/training/prefix/
  prefix_curve.json), so every ledger SHA names real entry bytes;
- per attempt a synthetic E request (the reviewed 241 template request with the batch-E fields prepare_enf_v1 reads:
  e_plan pin, output_dir under <work>/a4_s2e_<plan8>_b1, model sources in that batch's bundle, data artifacts, codec,
  data-tool pins) saved under its SHA, and the checkpoint / prefix checkpoint bytes at their batch-E paths;
- the Q lock built by the REAL lock_q_grid_v3 from the ledger's Q1 histories and registered by q_lock_registry_v1;
- EVALUATE_AS_IS records bound to the current history SHA and class (classified by the REAL eng_gates_v3);
- the prepare_enf_v1 config, and assemble(): the generated task files under <work>/<entry>, the plan folder file, and a
  bundle with stage v21's REVIEWED closure (each file found with its pinned bytes) plus the deployed controls and model
  sources (SHA-checked), so the REAL stage v21 / enf_gate can run against it on 241.
"""
from __future__ import annotations

import copy
import hashlib
import json
import posixpath
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P2B = STEP2 / "P2B"
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
for folder in (P1, STEP2, P2B, HERE):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
import s2_paths_v1  # noqa: E402,F401  (the reviewed closure folders)
for folder in s2_paths_v1.FOLDERS:
    if folder.is_dir() and str(folder) not in sys.path:
        sys.path.append(str(folder))

import attempt_ledger_v2 as L  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import eng_gates_v3 as gates  # noqa: E402
import lock_q_grid_v3 as ql  # noqa: E402
import make_e_plan_v1 as mk  # noqa: E402
import prepare_enf_v1 as pe  # noqa: E402  (module import only: build() imports formal_enf_eval_v1 lazily)
import prepare_step2_v2 as prep2  # noqa: E402
import q_lock_registry_v1 as reg  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
import test_p2b_prepare_v1 as tp  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
import u_approval_check_v2 as uac  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

FIX = STEP2 / "FIXTURES_P2"
DEPLOYED = tp.DEPLOYED
PATH_SEGMENTS_QB = ("Q1", "Q1c", "Q2b", "Edet_Qb")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(Path(path).read_bytes())}


def put(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def stage21_reviewed():
    """stage v21's REVIEWED closure, read from its text without importing it (the test process must import the E-nf
    modules from the assembled bundle only)."""
    text = (HERE / "a4_remote_stage_v21.py").read_text(encoding="utf-8")
    start = text.index("REVIEWED = {")
    body = text[start:text.index("\n}\n", start)]
    pairs = re.findall(r'^\s*"([^"]+)": "([0-9a-f]{64})",?\s*$', body, re.M)
    assert len(pairs) == body.count('": "'), "REVIEWED parse differs"
    return dict(pairs)


def closure_source(name, expected):
    for folder in (HERE, P2B) + tuple(s2_paths_v1.FOLDERS) + (FIX, DEPLOYED):
        path = Path(folder) / name
        if path.is_file() and sha(path.read_bytes()) == expected:
            return path
    raise AssertionError("no source with the pinned bytes for " + name)


class World:
    def __init__(self, tmp, work=None, write_files=True):
        """work: the server work root the generated paths name (default: <tmp>/work, created); write_files False
        writes no checkpoint or prefix file (for chain tests whose work root is the real WORK)."""
        self.tmp = Path(tmp)
        self.work = Path(work) if work is not None else self.tmp / "work"
        self.write_files = write_files
        if work is None:
            self.work.mkdir()
        # server-side paths are POSIX strings (the walk runs on Windows with the real WORK root)
        self.ws = work if isinstance(work, str) else self.work.as_posix()
        self.sources = tp.u_sources(self.tmp, self.work)
        for item in self.sources.values():
            item["server_path"] = posixpath.join(self.ws, pe.PLAN_DIR, Path(item["local_path"]).name)
        cfg = {"schema": mk.CONFIG_SCHEMA, "branch": "Q", "u_sources": self.sources}
        put(self.tmp / "mk.json", json.dumps(cfg).encode())
        mk.write((self.tmp / "mk.json").read_bytes(), self.tmp / "plan_out")
        self.plan_path = self.tmp / "plan_out" / "e_plan.json"
        self.plan_raw = self.plan_path.read_bytes()
        self.plan = json.loads(self.plan_raw)
        self.plan_sha = sha(self.plan_raw)
        self.p8 = self.plan_sha[:8]
        self.ledger, self.entries = self.tmp / "ledger", self.tmp / "entries"
        mk.register(self.tmp / "plan_out", self.ledger)
        self.u_local = {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in self.sources.items()}
        self.approval = uac.check_u_approval(*(Path(self.sources[k]["local_path"]).read_bytes()
                                               for k in ("compute_u", "confirmation")), "Q", self.plan["U"],
                                             Path(self.sources["amendment_excerpt"]["local_path"]).read_bytes())
        self.index = er.check_plan_roster(self.plan, self.approval)
        self.t_request = json.loads((FIX / "request_qout1001.json").read_bytes())
        self.t_root = json.loads((FIX / "task_spec.json").read_bytes())["module_root"]
        self.lock_sha = None
        self.request_pins = {}
        self.ckpt = {}  # run_id -> checkpoint bytes override (product)
        self.prefix = {}  # run_id -> prefix checkpoint bytes override
        self.batch = "a4_s2e_%s_b1" % self.p8
        self.expiry = (datetime.now(timezone.utc) + timedelta(hours=40)).replace(microsecond=0)

    # ------------------------------------------------------------------ rows and ledger
    def rows(self, segment):
        return {row["run_id"]: row for row in self.plan["segments"][segment]["rows"]}

    def segment_of(self, rid):
        return self.index[rid][0]

    def ledger_for(self, segment):
        return L.Ledger(self.ledger, er.PLAN_SCHEMA_E, self.plan_sha, segment, er.ATTENTION["Q"],
                        self.lock_sha if segment in er.SEGMENT_LOCK else None)

    def e_request(self, rid, aid):
        request = copy.deepcopy(self.t_request)
        for key in prep2.DIAG_REQUEST_KEYS:
            request.pop(key, None)
        bundle = posixpath.join(self.ws, self.batch + "_bundle")
        request.update({"attempt_id": aid, "e_run_id": rid,
                        "output_dir": posixpath.join(self.ws, self.batch, "runs", rid, "training"),
                        "e_plan": {"path": posixpath.join(self.ws, pe.PLAN_DIR, "e_plan.json"), "sha256": self.plan_sha},
                        "model_sources": {k: {"path": bundle + "/" + Path(v["path"]).name, "sha256": v["sha256"]}
                                          for k, v in self.t_request["model_sources"].items()}})
        raw = canonical(request)
        path = self.tmp / "e_requests" / (sha(raw) + ".json")
        put(path, raw)
        self.request_pins[sha(raw)] = pin(path)
        return sha(raw)

    def training_dir(self, rid):
        return self.work / self.batch / "runs" / rid / "training"

    def _stage1_entry(self, rid, aid, req, status, n, prefix_name):
        never = status in E.sch.NEVER_STARTED
        if status == "COMPLETE":
            raw = self.ckpt.get(rid, ("synthetic checkpoint " + aid).encode())
            if self.write_files:
                put(self.training_dir(rid) / "checkpoint.pt", raw)
            ckpt = {"present": True, "bytes": len(raw), "sha256": sha(raw)}
            names = ["prefix_curve.json", prefix_name]
            completion = sha(("completion " + aid).encode())
        elif status == "FAILED":
            ckpt = {"present": False, "bytes": None, "sha256": None}
            names = ["failure_record.json"] + ([prefix_name, "prefix_curve.json"] if prefix_name else [])
            completion = None
        else:
            ckpt, names, completion = None, None, None
        entry = "rb_%s_%d" % (rid, n)
        run = {"attempt_id": aid, "request_sha256": req, "status": status,
               "not_started_cause": "PAUSED" if never else None, "checkpoint": ckpt,
               "prefix_names": sorted(names) if names else names, "completion_sha256": completion, "pins": {}}
        summary = {"schema": E.SCHEMA_STAGE1, "entry": entry, "batch_entry": self.batch, "plan_sha256": self.plan_sha,
                   "batch_status": "ALL_RUNS_ENDED", "runs": {rid: run}}
        E.check_stage1(summary)
        return entry, E.write_new(self.entries / entry / E.STAGE1_NAME, E.dumps(summary))

    def _evidence_entry(self, rid, aid, req, status, s1_entry, n, k, curve):
        entry = "ev_%s_%d_%d" % (rid, n, k)
        returned = {}
        if curve is not None:
            raw = canonical(curve)
            put(E.returned_path(self.entries / entry, rid, art.CURVE_PATH), raw)
            returned[art.CURVE_PATH] = sha(raw)
        summary = {"schema": E.SCHEMA_EVIDENCE, "entry": entry, "stage1_entry": s1_entry, "plan_sha256": self.plan_sha,
                   "reread": k > 0, "runs": {rid: {"attempt_id": aid, "request_sha256": req, "status": status,
                                                   "reason": None, "returned": returned}}}
        E.check_evidence(summary)
        return entry, E.write_new(self.entries / entry / E.EVIDENCE_NAME, E.dumps(summary))

    def attempt(self, rid, kind, n, *, median=2.0, step0=10.0, prefix=True):
        """One attempt of a row through the real ledger. kind: pass | gatefail | numeric | oom | memlike | io |
        never | unknown | transport | awaiting | incomplete0 | incomplete1 | pending."""
        segment = self.segment_of(rid)
        led, row = self.ledger_for(segment), self.rows(segment)[rid]
        aid = "s2_k%d_%s" % (n + 1, rid)
        req = self.e_request(rid, aid)
        led.register_launch(row, aid, req, self.batch, "d" * 64)
        if kind == "pending":
            return aid
        if kind == "transport":
            led.stage1_transport(row, aid, "rb_%s_%d" % (rid, n), "e" * 64)
            return aid
        status1 = {"pass": "COMPLETE", "gatefail": "COMPLETE", "awaiting": "COMPLETE", "incomplete0": "COMPLETE",
                   "incomplete1": "COMPLETE", "never": "NOT_STARTED_PAUSED", "unknown": "UNKNOWN"}.get(kind, "FAILED")
        failed = status1 == "FAILED"
        best = row["updates"] // 2
        prefix_name = "prefix_best_checkpoint_u%d.pt" % best if (status1 == "COMPLETE" or (failed and prefix)) else None
        curve = None
        if failed and prefix:
            raw = self.prefix.get(rid, ("synthetic prefix checkpoint " + aid).encode())
            if self.write_files:
                put(self.training_dir(rid) / "prefix" / prefix_name, raw)
            curve = {"schema": "skillformer_calibration_prefix_v1", "status": "CALIBRATION_PREFIX_ONLY",
                     "best_update": best,
                     "checkpoint": {"name": prefix_name, "sha256": sha(raw), "bytes": len(raw), "best_update": best}}
        s1_entry, s1_sha = self._stage1_entry(rid, aid, req, status1, n, prefix_name)
        led.stage1(row, aid, {"status": status1, "readback_entry": s1_entry, "summary_sha256": s1_sha}, s1_entry,
                   "e" * 64)
        if kind in ("never", "unknown", "awaiting"):
            return aid
        if kind in ("pass", "gatefail"):
            status2, failure = "COMPLETE_ACCEPTED", None
            gate = t2.gate_flat(row["updates"], median, step0=1.0 if kind == "gatefail" else step0)
        elif failed:
            status2, failure, gate = "FAILED_ACCEPTED", t2.failure_for(aid, kind), None
        else:
            status2, failure, gate = "EVIDENCE_INCOMPLETE", None, None
        ev_entry, ev_sha = self._evidence_entry(rid, aid, req, status2, s1_entry, n, 0, curve)
        led.stage2(row, aid, status2, ev_entry, ev_sha, "f" * 64, failure=failure, gate_inputs=gate)
        if kind == "incomplete1":
            ev_entry, ev_sha = self._evidence_entry(rid, aid, req, status2, s1_entry, n, 1, None)
            led.stage2(row, aid, status2, ev_entry, ev_sha, "f" * 64)
        return aid

    def settle(self, kinds, **options):
        """kinds {run_id: kind or [kind, ...] (attempts in order)}; options per run: {run_id: {median, step0, prefix}}."""
        for rid, spec in kinds.items():
            for n, kind in enumerate(spec if isinstance(spec, list) else [spec]):
                self.attempt(rid, kind, n, **options.get(rid, {}))

    def settle_default(self, segments, overrides=None, options=None):
        overrides, options = overrides or {}, options or {}
        kinds = {}
        for segment in segments:
            for rid in sorted(self.rows(segment)):
                kinds[rid] = overrides.get(rid, "pass")
        self.settle(kinds, **options)

    def register_qb(self, q1_overrides=None):
        """Q1 settled (one numeric failure per main head: the Q-b decision) and the Q-b lock registered."""
        q1 = self.rows("Q1")
        kinds = {rid: "pass" for rid in q1}
        kinds[next(r for r in sorted(q1) if q1[r]["head"] == t2.R)] = "numeric"
        kinds[next(r for r in sorted(q1) if q1[r]["head"] == t2.O)] = "numeric"
        kinds.update(q1_overrides or {})
        self.settle(kinds)
        led = self.ledger_for("Q1")
        histories = {rid: led.state(row)[0] for rid, row in q1.items()}
        lock_raw, lock = ql.build_lock(self.plan_raw, self.plan_sha, self.approval, histories)
        assert lock["decision"] == "Q-b", lock["decision"]
        reg.register_lock(self.ledger, self.plan_sha, lock_raw)
        self.lock_sha = sha(lock_raw)
        return lock

    # ------------------------------------------------------------------ classes and records
    def classes(self, segments=PATH_SEGMENTS_QB):
        out = {}
        for segment in segments:
            histories, pending = prep2._segment_histories(prep2.modules(), self.ledger, self.plan, self.plan_sha,
                                                          segment, {})
            result = gates.classify_segment(self.plan_raw, self.plan_sha, self.approval, segment, histories)
            for rid, row in result["runs"].items():
                out[rid] = (row, histories[rid], rid in pending)
        return out

    def records(self, rids=None, *, history_override=None, words="TEST ONLY: evaluate as is"):
        """Pinned EVALUATE_AS_IS records for every record-class row (or the given ones)."""
        pins = []
        for rid, (row, history, _) in sorted(self.classes().items()):
            kind, _ = pe.handling(row)
            if (rids is None and kind != "record") or (rids is not None and rid not in rids):
                continue
            record = {"schema": pe.DECISION_SCHEMA, "matter": pe.DECISION_MATTER, "e_plan_sha256": self.plan_sha,
                      "run_id": rid, "history_sha256": (history_override or {}).get(rid, sha(canonical(history))),
                      "class": row["class"], "decision": "EVALUATE_AS_IS", "user_words_verbatim": words,
                      "decided_at_utc": "2026-11-15T00:00:00Z"}
            path = self.tmp / "records" / ("%s_%s.json" % (rid, sha(canonical(record))[:8]))
            put(path, canonical(record))
            pins.append(pin(path))
        return pins

    # ------------------------------------------------------------------ prepare and assemble
    def config(self, k=1, decisions=(), expires=None):
        expiry = expires or self.expiry  # fixed per World: two builds of one config must be byte-identical
        return {"schema": pe.CONFIG_SCHEMA,
                "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                             "task": pin(FIX / "task_spec.json")},
                "work_root": self.ws, "entry": "a4_s2n_%s_b%d" % (self.p8, k),
                "limits": {"seconds": 7200, "output_bytes": 1 << 20, "gpu_memory_cap_mib": 8192},
                "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
                "plan": pin(self.plan_path), "u_local": self.u_local, "ledger_root": str(self.ledger), "rulings": None,
                "entries_root": str(self.entries), "e_requests": [self.request_pins[s] for s in sorted(self.request_pins)],
                "decisions": list(decisions)}

    def prepare_subprocess(self, config, out):
        """prepare_enf_v1 in its own process (its main puts P2C first), so this process never imports the E-nf entry
        from anywhere but an assembled bundle."""
        cfg = self.tmp / ("prep_cfg_%s.json" % sha(canonical(config))[:8])
        put(cfg, canonical(config))
        proc = subprocess.run([sys.executable, "-I", "-B", str(HERE / "prepare_enf_v1.py"), str(cfg), str(out)],
                              capture_output=True, text=True, timeout=900)
        if proc.returncode != 0:
            raise AssertionError("prepare_enf_v1 refused:\n" + proc.stderr[-3000:])
        return {str(p.relative_to(out)).replace("\\", "/"): p.read_bytes() for p in Path(out).rglob("*") if p.is_file()}

    def assemble(self, files, entry):
        base = self.work / entry
        for rel, raw in files.items():
            if rel.startswith("task/"):
                put(base / rel[5:], raw)
        plan_target = self.work / pe.PLAN_DIR / "e_plan.json"
        if not plan_target.exists():
            put(plan_target, self.plan_raw)
        bundle = Path(str(base) + "_bundle")
        bundle.mkdir(parents=True, exist_ok=True)
        for name, expected in stage21_reviewed().items():
            shutil.copyfile(closure_source(name, expected), bundle / name)
        shutil.copyfile(HERE / "a4_remote_stage_v21.py", bundle / "a4_remote_stage_v21.py")
        spec = json.loads(files["task/task_spec.json"])
        request = json.loads(files["task/request_enf.json"])
        for item in list(spec["shared"].values()) + list(request["model_sources"].values()):
            target = Path(item["path"])
            if not target.exists():
                source = DEPLOYED / target.name
                assert sha(source.read_bytes()) == item["sha256"], target.name
                shutil.copyfile(source, target)
        return bundle


CHECK = r"""
import json, sys
bundle, task = sys.argv[1], sys.argv[2]
sys.path[:0] = [bundle]
import a4_remote_stage_v21 as stage
spec = json.loads(open(task + "/task_spec.json", "rb").read())
info = stage.check_batch(spec)
print(json.dumps({"purpose": info["purpose"], "segment": info["segment"], "runs": sorted(info["identities"]),
                  "lock": info["q_lock_sha256"], "plan": info["plan_sha256"], "cap": info["cap"]}))
"""


def real_check(bundle, task_dir, spec_override=None):
    """The REAL stage v21 check_batch in a fresh process with the bundle first on the path."""
    task = Path(task_dir)
    if spec_override is not None:
        task = task.parent / (task.name + "_variant")
        if task.exists():
            shutil.rmtree(task)
        shutil.copytree(task_dir, task)
        (task / "task_spec.json").write_bytes(canonical(spec_override))
    proc = subprocess.run([sys.executable, "-I", "-B", "-c", CHECK, str(bundle), str(task)],
                          capture_output=True, text=True, timeout=900)
    if proc.returncode != 0:
        raise AssertionError("stage v21 check_batch refused:\n" + proc.stderr[-3000:])
    return json.loads(proc.stdout.strip().splitlines()[-1])
