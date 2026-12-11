# -*- coding: utf-8 -*-
"""prepare_step2_v2d (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen prepare_step2_v2c (c8f59fa1...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: CONFIG_SCHEMA skillformer_step2e_prepare_config_v2; config key `v64` (null or the pin {path, sha256} of the confirmed amendment v6.4 V2 text, e4c19638...) instead of `v63`, so a v2c config is refused by the key-set and schema checks; V64_EXCERPT_SHA256 and V64_SECONDS = 64,800 replace the V63 constants; cap_rule's 38,400-update non-E-det branch needs exactly 64,800 s with the v64 pin and returns "V64"; the E-det and general branches keep <= 21,600 s and require no v64 pin; nothing else. The v2c text below describes the v6.3 rule this replaces.
Predecessor text follows.

prepare_step2_v2c (package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.1, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen prepare_step2_v2 (d3e54030...) by P2E_BUILD_PARTS/derive_prepare_v2c.py. Changes (amendment
v6.3 V2, 092461d7..., confirmed by the user 2026-11-16):
- config key `v63`: null or the pin {path, sha256} of the confirmed amendment v6.3 V2 text;
- the cap rule (both directions), run in build for live generation and frozen regeneration alike:
  - E-det segment: every row at EDET_UPDATES (960), limits.seconds <= 21,600, v63 null;
  - non-E-det segment, every row at U_LENGTH = 38,400: limits.seconds exactly 36,000, v63 pinned to the confirmed text;
  - non-E-det segment at another registered U: limits.seconds <= 21,600, v63 null;
  - mixed update counts in one batch: refused;
- the command line sets up the verified closure path.
Nothing else changes.

Predecessor text follows.

Deterministic generator of a batch-E batch (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 3-7, design PASS
CODEX_REVIEW_ATTEMPT20; carry-forward P2B_DESIGN_CARRY_FORWARD_V1). Successor of prepare_step2_v1 (frozen; it keeps the
pre-U calibration batch). Docstring fix carried from P2A_CARRY_FORWARD_V1 item 2: the continuation cover holds each
history's SHA only, no ledger version.

What it generates (never edited by hand; the user approves the generated set, compared byte for byte):
- per batch row: the training request and the policy authorization for entry v3 (formal_eng_coverage_run_v3 on boundary
  v17's common_gate), attempt id s2_k<k>_<run_id>;
- the stage v20 batch spec (skillformer_stage2_batch_v3, purpose engineering_coverage_E);
- task files written flat by the launch: task_spec.json, request_/policy_<run>.json, continuation.json (when a row has
  an attempt), q_lock.json (lock-gated segments), joint_identity_decision.json (when a joint row is in the batch);
- task/gates.json: the gate results this batch rests on (registered lock SHA, Q1c gate, E-det triple state), pinned in
  the launch payload, so validation re-runs from the frozen snapshot and never from the live ledger (2a code review
  round 1 B3);
- plan/: e_plan.json and the three U source files under their plan-folder names (the plan folder upload's content);
- PREPARE_MANIFEST.json: every generated file's SHA-256, the config SHA, this tool's SHA.
The E plan itself comes from make_e_plan_v1 (plan folder <work_root>/a4_s2e_plan/: e_plan.json and the three U source
files at the server paths the plan pins).

Rules enforced here (code, not approval text):
- one segment per batch, rows of that segment in DD5 D6 order (e_roster_v2.check_d6_order), each row launchable
  (attempt_ledger_v2: no pending launch, requeue-eligible), k = attempts + 1; a row with an attempt goes into the
  continuation record with its current history and rulings;
- parallelism (user decision 2026-11-14): Q1 and Q1c at max_parallel 1; the E-det pair {edet_pair_a, edet_pair_b} at 2
  with edet_pair_parallel_authorized, the E-det solo alone at 1; Q2 at 1, or 2 only with a COMPLETE_VALID triple state
  of release 2 (edet_triple_state_v1.admits_q2), pinned as e_two_lane_triple_state_sha256;
- E-det and Q2 need the plan's registered Q lock (q_lock_registry_v1), verified now with lock_q_grid_v3.verify_lock from
  the ledger's Q1 histories, and it must unlock the segment; E-det must be the locked path's segment;
- E-det pair continuation only when both pair members never trained (carry-forward item 1); a pair member that trained
  without completing makes the triple INCOMPLETE (decision 13), so no pair batch is generated;
- Q2 needs the Q1c stage-2 gate (every Q1c row ACCEPTED_PASS, or a pinned q1c_stop_proceed user record bound to its
  current history) and the E-det triple state COMPLETE_VALID (recomputed here from the ledger and the E-det evidence
  through edet_report_v3); release 1 never permits progression by itself;
- joint rows need a pinned joint identity decision (the entry gate checks it again on the server).
usage: python -I -B prepare_step2_v2.py <config.json> <out folder (must not exist)>
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONFIG_SCHEMA = "skillformer_step2e_prepare_config_v2"  # v2d: v2c configs (key v63) are refused
MANIFEST_SCHEMA = "skillformer_step2e_prepare_manifest_v1"
COVER_SCHEMA = "skillformer_step2_continuation_cover_v1"
GATES_SCHEMA = "skillformer_step2e_gates_v1"
Q1C_RECORD_SCHEMA = "skillformer_user_decision_v1"
Q1C_RECORD_KEYS = frozenset({"schema", "matter", "e_plan_sha256", "run_id", "history_sha256", "decision",
                             "user_words_verbatim", "decided_at_utc"})
CONFIG_KEYS = frozenset({"schema", "template", "work_root", "entry", "limits", "expires_at", "poll_seconds",
                         "max_admissions", "max_parallel", "plan", "u_local", "segment", "rows", "ledger_root",
                         "rulings", "joint_decision", "edet_inputs", "q1c_proceed", "v64"})  # v2d
TEMPLATE_KEYS = frozenset({"request", "policy", "task"})
LIMIT_KEYS = frozenset({"seconds", "output_bytes", "gpu_memory_cap_mib"})
ENTRY_RE = re.compile(r"a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2}")
DIAG_REQUEST_KEYS = ("diagnostic", "diagnostic_observation", "calibration_code_sha256", "calibration_stage",
                     "a4_designated", "a4_plan_phase", "a4_plan_sha256", "updates_are_provisional")
DIAG_TRAINING_KEYS = ("diagnostic_observation", "diagnostic_variant")
DIAG_POLICY_KEYS = ("calibration_tool_sha256",)
PURPOSE = "engineering_coverage_E"
PLAN_DIR = "a4_s2e_plan"
V64_EXCERPT_SHA256 = "e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440"  # v2d: amendment v6.4 V2
V64_SECONDS = 64800  # v2d: the v6.4 per-run cap for U-length non-E-det rows
U_LENGTH = 38400  # v2c: the confirmed U (2026-11-16); v6.3 applies to rows that train exactly this many updates
GENERAL_SECONDS_MAX = 6 * 3600  # v2c: the user's general per-run cap (common v26 RUN_SECONDS_MAX), unchanged
STAGE1_SEGMENTS = ("Q1", "Q1c")
Q2_SEGMENTS = ("Q2a", "Q2b")


class PrepareError(ValueError):
    """A refused input: nothing is written."""


def require(ok, message):
    if not ok:
        raise PrepareError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def modules():
    """The reviewed closure (imports deferred so the module can be compiled anywhere)."""
    import a4_remote_stage_v20 as stage
    import attempt_ledger_v2 as ledger
    import e_attempt_schema_v2 as sch
    import e_roster_v2 as roster
    import edet_report_v3 as edet_report
    import edet_triple_state_v1 as triple
    import eng_gates_v3 as gates
    import formal_eng_coverage_run_v3 as entry
    import formal_training_boundary_v17 as boundary
    import lock_q_grid_v3 as qlock
    import q_lock_registry_v1 as registry
    from formal_data_boundary_v3 import canonical
    from u_approval_check_v2 import check_u_approval
    return {"stage": stage, "ledger": ledger, "sch": sch, "roster": roster, "edet_report": edet_report,
            "triple": triple, "gates": gates, "entry": entry, "boundary": boundary, "qlock": qlock,
            "registry": registry, "canonical": canonical, "check_u_approval": check_u_approval}


def _read_pinned(item, label):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, label + ": pin fields differ")
    raw = Path(item["path"]).read_bytes()
    require(sha(raw) == item["sha256"], label + ": file differs from its pin")
    return raw


def _json(raw, label):
    try:
        value = json.loads(raw)
    except ValueError as exc:
        raise PrepareError(label + " is not JSON: %s" % exc) from exc
    require(isinstance(value, dict), label + " is not an object")
    return value


def _rebase(path, old_root, new_root):
    require(isinstance(path, str) and path.startswith(old_root + "/"), "template path outside its bundle: " + path)
    return new_root + "/" + path[len(old_root) + 1:]


def check_config(config, roster):
    require(isinstance(config, dict) and set(config) == CONFIG_KEYS and config["schema"] == CONFIG_SCHEMA,
            "config keys or schema differ")
    require(isinstance(config["template"], dict) and set(config["template"]) == TEMPLATE_KEYS, "template pins differ")
    work = config["work_root"]
    require(isinstance(work, str) and work.startswith("/") and not work.endswith("/") and ".." not in work,
            "work_root must be an absolute server path")
    require(isinstance(config["entry"], str) and ENTRY_RE.fullmatch(config["entry"]) is not None,
            "entry must be a4_s2e_<plan8>_b<n>")
    limits = config["limits"]
    require(isinstance(limits, dict) and set(limits) == LIMIT_KEYS and all(type(v) is int and v > 0
            for v in limits.values()) and 256 <= limits["gpu_memory_cap_mib"] <= 32768, "limits malformed")
    require(type(config["poll_seconds"]) is int and 30 <= config["poll_seconds"] <= 600
            and type(config["max_admissions"]) is int and 1 <= config["max_admissions"] <= 5,
            "scheduler controls malformed")
    require(type(config["max_parallel"]) is int and config["max_parallel"] in (1, 2), "max_parallel is 1 or 2")
    require(isinstance(config["expires_at"], str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", config["expires_at"]) is not None, "expires_at must be UTC +00:00")
    require(config["segment"] in roster.SEGMENTS["Q"], "segment is not a Q segment")
    rows = config["rows"]
    require(isinstance(rows, list) and rows and len(set(rows)) == len(rows)
            and all(isinstance(r, str) for r in rows), "rows must be distinct run ids")
    require(config["rulings"] is None or isinstance(config["rulings"], dict), "rulings malformed")
    require(isinstance(config["q1c_proceed"], list), "q1c_proceed is a list of pins")
    require(config["v64"] is None or (isinstance(config["v64"], dict) and set(config["v64"]) == {"path", "sha256"}),
            "v64 pin differs")  # v2d


def cap_rule(config, segment, batch_rows, roster):
    """v2d (amendment v6.4 V2, both directions; package 2j design V3 section 3). Returns the rule branch applied."""
    seconds = config["limits"]["seconds"]
    updates = {row["updates"] for row in batch_rows}
    require(len(updates) == 1, "a batch mixes update counts")
    (count,) = updates
    if segment in roster.EDET_SEGMENTS:
        require(count == roster.EDET_UPDATES and seconds <= GENERAL_SECONDS_MAX and config["v64"] is None,
                "an E-det batch keeps at most 21,600 s and carries no v64 pin")
        return "EDET"
    if count == U_LENGTH:
        require(seconds == V64_SECONDS and config["v64"] is not None,
                "a 38,400-update batch-E batch runs at exactly 64,800 s with the confirmed v6.4 text pinned")
        require(sha(_read_pinned(config["v64"], "amendment v6.4")) == V64_EXCERPT_SHA256,
                "the v64 pin is not the confirmed amendment v6.4 V2 text")
        return "V64"
    require(seconds <= GENERAL_SECONDS_MAX and config["v64"] is None,
            "a batch outside amendment v6.4 keeps at most 21,600 s and carries no v64 pin")
    return "GENERAL"


def _approval(config, plan, m):
    u_local = config["u_local"]
    require(isinstance(u_local, dict) and set(u_local) == set(plan["u_sources"]), "u_local names differ")
    raws = {}
    for name, item in u_local.items():
        require(isinstance(item, dict) and item.get("sha256") == plan["u_sources"][name]["sha256"],
                "local %s is not the plan's pin" % name)
        raws[name] = _read_pinned(item, name)
    return m["check_u_approval"](raws["compute_u"], raws["confirmation"], plan["branch"], plan["U"],
                                 raws["amendment_excerpt"]), raws


def _segment_histories(m, root, plan, plan_sha, segment, rulings):
    led = m["ledger"].Ledger(root, m["roster"].PLAN_SCHEMA_E, plan_sha, segment, plan["attention"])
    out, pending = {}, {}
    for row in plan["segments"][segment]["rows"]:
        history, launch, _ = led.state(row, rulings.get(row["run_id"]))
        out[row["run_id"]] = history
        if launch is not None:
            pending[row["run_id"]] = launch["attempt_id"]
    return out, pending


def _q1c_gate(m, plan_raw, plan_sha, approval, root, plan, rulings, proceed_pins):
    """Every Q1c row ACCEPTED_PASS, or a pinned proceed record bound to its current history. Returns the gate record."""
    gates, sch, canonical = m["gates"], m["sch"], m["canonical"]
    histories, pending = _segment_histories(m, root, plan, plan_sha, "Q1c", rulings)
    result = gates.classify_segment(plan_raw, plan_sha, approval, "Q1c", histories,
                                    {k: v for k, v in rulings.items() if k in histories} or None)
    records = {}
    for item in proceed_pins:
        raw = _read_pinned(item, "q1c proceed record")
        record = sch.strict_loads(raw)
        require(isinstance(record, dict) and set(record) == Q1C_RECORD_KEYS and record["schema"] == Q1C_RECORD_SCHEMA
                and record["matter"] == "q1c_stop_proceed" and record["decision"] == "PROCEED_TO_STAGE2"
                and record["e_plan_sha256"] == plan_sha and isinstance(record["user_words_verbatim"], str)
                and record["user_words_verbatim"].strip() and isinstance(record["decided_at_utc"], str),
                "a q1c proceed record is malformed")
        require(record["run_id"] not in records, "two proceed records for one Q1c row")
        records[record["run_id"]] = (record, sha(raw))
    rows = {}
    for rid, out in sorted(result["runs"].items()):
        hist_sha = sha(canonical(histories[rid]))
        if out["closeout"] == "PASS" and rid not in pending:
            rows[rid] = {"class": out["class"], "history_sha256": hist_sha, "proceed_record_sha256": None}
            continue
        require(rid in records, "Q1c row %s is %s: stage 2 needs its closeout or a pinned proceed record"
                % (rid, out["class"]))
        record, record_sha = records[rid]
        require(record["history_sha256"] == hist_sha, "the proceed record for %s names another history" % rid)
        rows[rid] = {"class": out["class"], "history_sha256": hist_sha, "proceed_record_sha256": record_sha}
    require(set(records) <= set(rows) and all(rows[r]["proceed_record_sha256"] for r in records),
            "a proceed record names a passing row or a row outside Q1c")
    return {"rows": rows}


def _lock(m, plan_raw, plan_sha, approval, root, plan, rulings, segment):
    registered = m["registry"].registered(root, plan_sha)
    require(registered is not None, "no Q lock is registered for this plan")
    lock_raw, lock_sha, ruling_raw = registered
    q1, pending = _segment_histories(m, root, plan, plan_sha, "Q1", rulings)
    require(not pending, "a Q1 row has a pending launch")
    q1_rulings = {k: v for k, v in rulings.items() if k in q1} or None
    record = m["qlock"].verify_lock(plan_raw, plan_sha, approval, lock_raw, q1, q1_rulings, ruling_raw)
    m["qlock"].admits(record, plan, segment) if segment in Q2_SEGMENTS else None
    return lock_raw, lock_sha, record


def _edet_report(m, plan_raw, plan_sha, inputs):
    require(isinstance(inputs, dict) and set(inputs) == {"batches", "runs", "preregistration_sha256"},
            "edet_inputs fields differ")
    batches = []
    for item in inputs["batches"]:
        require(isinstance(item, dict) and set(item) == {"spec", "result"}, "edet batch pins differ")
        batches.append({"spec_raw": _read_pinned(item["spec"], "edet spec"), "spec_sha256": item["spec"]["sha256"],
                        "result_raw": _read_pinned(item["result"], "edet result"),
                        "result_sha256": item["result"]["sha256"]})
    runs = {}
    for rid, item in inputs["runs"].items():
        require(isinstance(item, dict) and set(item) == {"request", "completion", "returned"}, "edet run pins differ")
        runs[rid] = {"request_raw": _read_pinned(item["request"], "edet request"),
                     "completion_raw": _read_pinned(item["completion"], "edet completion"),
                     "returned": {path: _read_pinned(pin, "edet returned " + path)
                                  for path, pin in item["returned"].items()}}
    return m["edet_report"].determinism_report(plan_raw, plan_sha, batches, runs,
                                               preregistration_sha256=inputs["preregistration_sha256"])


def compute_gates(config, m, plan_raw, plan, plan_sha, approval):
    """The live gate results for this batch (read from the ledger, the registry and the pinned evidence)."""
    roster, canonical = m["roster"], m["canonical"]
    segment, root = config["segment"], config["ledger_root"]
    rulings = config["rulings"] or {}
    gates_record = {"schema": GATES_SCHEMA, "e_plan_sha256": plan_sha, "segment": segment, "lock_sha256": None,
                    "q1c_gate": None, "triple_state": None, "triple_state_sha256": None}
    lock_raw = None
    if segment in STAGE1_SEGMENTS:
        return gates_record, None
    lock_raw, lock_sha, lock = _lock(m, plan_raw, plan_sha, approval, root, plan, rulings, segment)
    gates_record["lock_sha256"] = lock_sha
    if segment in roster.EDET_SEGMENTS:
        require(m["triple"].EDET_FOR_LOCK[lock["decision"]] == segment, "the E-det segment is not on the locked path")
        return gates_record, lock_raw
    gates_record["q1c_gate"] = _q1c_gate(m, plan_raw, plan_sha, approval, root, plan, rulings, config["q1c_proceed"])
    edet_segment = m["triple"].EDET_FOR_LOCK[lock["decision"]]
    histories, pending = _segment_histories(m, root, plan, plan_sha, edet_segment, rulings)
    require(not pending, "an E-det row has a pending launch")
    report = None if config["edet_inputs"] is None else _edet_report(m, plan_raw, plan_sha, config["edet_inputs"])
    state_raw, state = m["triple"].triple_state(plan_raw, plan_sha, approval, lock_raw, histories,
                                                {k: v for k, v in rulings.items() if k in histories} or None, report)
    m["triple"].admits_q2(state, plan_sha, lock_sha, config["max_parallel"])
    gates_record["triple_state"] = state
    gates_record["triple_state_sha256"] = sha(state_raw)
    return gates_record, lock_raw


def build(config, frozen=None):
    """{relative name: bytes} of every generated file. `frozen` = {histories, rulings, gates, lock} from the pinned
    outputs (validation path): then neither the ledger nor the registry is read."""
    m = modules()
    stage, sch, roster, entry, boundary, canonical = (m["stage"], m["sch"], m["roster"], m["entry"], m["boundary"],
                                                      m["canonical"])
    check_config(config, roster)
    plan_raw = _read_pinned(config["plan"], "E plan")
    plan = sch.strict_loads(plan_raw)
    require(canonical(plan) == plan_raw and plan.get("schema") == roster.PLAN_SCHEMA_E and plan.get("branch") == "Q",
            "not a canonical v3 Q plan")
    plan_sha = sha(plan_raw)
    approval, u_raws = _approval(config, plan, m)
    index = roster.check_plan_roster(plan, approval)
    work, name = config["work_root"], config["entry"]
    require(name.startswith("a4_s2e_%s_" % plan_sha[:8]), "entry must carry the plan's first 8 hex: " + plan_sha[:8])
    plan_dir = work + "/" + PLAN_DIR
    require(plan["u_sources"]["compute_u"]["path"].startswith(plan_dir + "/")
            and all(item["path"].startswith(plan_dir + "/") for item in plan["u_sources"].values()),
            "the plan's U sources are not in the plan folder")
    segment = config["segment"]
    seg_rows = {row["run_id"]: row for row in plan["segments"][segment]["rows"]}
    require(set(config["rows"]) <= set(seg_rows), "a batch row is not a row of the segment")
    batch_rows = [seg_rows[rid] for rid in config["rows"]]
    roster.check_d6_order(batch_rows)
    cap_rule(config, segment, batch_rows, roster)  # v2c
    roles = [row["role"] for row in batch_rows]
    mp = config["max_parallel"]
    if segment in STAGE1_SEGMENTS:
        require(mp == 1, "Q1 and Q1c are serial (user decision 2026-11-14)")
    elif segment in roster.EDET_SEGMENTS:
        kind = roster.check_edet_batch(roles, mp, pair_parallel_authorized=(mp == 2))
    else:
        require(not any(role in roster.EDET_ROLES for role in roles), "E-det roles outside an E-det batch")
    rulings_all = config["rulings"] or {}
    require(set(rulings_all) <= set(index), "rulings name a run outside the plan")

    if frozen is None:
        gates_record, lock_raw = compute_gates(config, m, plan_raw, plan, plan_sha, approval)
        led = m["ledger"].Ledger(config["ledger_root"], roster.PLAN_SCHEMA_E, plan_sha, segment, plan["attention"],
                                 gates_record["lock_sha256"] if segment in roster.SEGMENT_LOCK else None)
    else:
        require(isinstance(frozen, dict) and set(frozen) == {"histories", "rulings", "gates", "lock"},
                "the frozen snapshot fields differ")
        gates_record, lock_raw = frozen["gates"], frozen["lock"]
        require(isinstance(gates_record, dict) and gates_record.get("schema") == GATES_SCHEMA
                and gates_record.get("e_plan_sha256") == plan_sha and gates_record.get("segment") == segment,
                "the frozen gates record differs")
        require((lock_raw is None) == (gates_record["lock_sha256"] is None)
                and (lock_raw is None or sha(lock_raw) == gates_record["lock_sha256"]), "the frozen lock differs")
        if segment in Q2_SEGMENTS:
            m["triple"].admits_q2(gates_record["triple_state"], plan_sha, gates_record["lock_sha256"], mp)
    lock_sha = gates_record["lock_sha256"]
    attempts_k, cont_histories, cont_rulings, cover_rows = {}, {}, {}, {}
    for row in batch_rows:
        rid = row["run_id"]
        row_rulings = rulings_all.get(rid)
        identity = sch.history_identity(roster.PLAN_SCHEMA_E, plan_sha, segment, row, plan["attention"])
        if frozen is None:
            history, pending, _ = led.state(row, row_rulings)
            require(pending is None and led.launchable(row, row_rulings), "row %s is not launchable" % rid)
        else:
            history = frozen["histories"].get(rid) or sch.make_history(identity, [])
        require(m["gates"].requeue_eligible(history, identity, row_rulings) is True,
                "row %s is not requeue-eligible (a decided row is never re-admitted)" % rid)
        attempts_k[rid] = len(history["attempts"]) + 1
        if history["attempts"]:
            cont_histories[rid] = m["gates"].validate_history(history, identity, row_rulings)
            cover_rows[rid] = {"history_sha256": sha(canonical(cont_histories[rid]))}
            if row_rulings:
                cont_rulings[rid] = row_rulings
    if segment in roster.EDET_SEGMENTS and kind == "pair":
        for row in batch_rows:  # carry-forward item 1: whole-pair requeue only when neither member ever trained
            history = cont_histories.get(row["run_id"])
            require(history is None or m["triple"]._never_trained(history),
                    "pair member %s trained before: the triple is INCOMPLETE (decision 13, new identity)"
                    % row["run_id"])
    if frozen is not None:
        require(set(frozen["histories"]) == set(cont_histories)
                and frozen["rulings"] == {k: v for k, v in cont_rulings.items()},
                "the frozen continuation snapshot differs from the regenerated one")

    joint_rows = [row for row in batch_rows if roster.joint_identity_record_required(segment, row["role"])]
    joint_raw = None
    if joint_rows:
        require(config["joint_decision"] is not None, "joint rows need the user's joint identity decision")
        joint_raw = _read_pinned(config["joint_decision"], "joint identity decision")
        entry._check_joint_decision(joint_raw)
    else:
        require(config["joint_decision"] is None, "a joint decision is given for a batch without joint rows")

    t_request = _json(_read_pinned(config["template"]["request"], "template request"), "template request")
    t_policy = _json(_read_pinned(config["template"]["policy"], "template policy"), "template policy")
    t_task = _json(_read_pinned(config["template"]["task"], "template task"), "template task")
    old_root = t_task.get("module_root")
    require(isinstance(old_root, str) and old_root.startswith("/"), "template module_root differs")
    base = work + "/" + name
    bundle, batch_dir = base + "_bundle", base + "/batch"
    files = {"task/gates.json": canonical(gates_record), "plan/e_plan.json": plan_raw}
    for uname, item in plan["u_sources"].items():
        files["plan/" + item["path"][len(plan_dir) + 1:]] = u_raws[uname]
    q_lock_pin = None
    if segment in roster.SEGMENT_LOCK:
        require(lock_raw is not None, "a lock-gated segment needs the registered lock")
        files["task/q_lock.json"] = lock_raw
        q_lock_pin = {"path": base + "/q_lock.json", "sha256": lock_sha}
    joint_pin = None
    if joint_raw is not None:
        files["task/joint_identity_decision.json"] = joint_raw
        joint_pin = {"path": base + "/joint_identity_decision.json", "sha256": sha(joint_raw)}
    closure = dict(stage.REVIEWED)
    training_codes = {n: closure[n] for n in boundary.TRAINING_FILES}
    require(all(n in closure for n in entry.ENTRY_FILES), "an entry v3 file is outside stage v20's REVIEWED closure")
    engineering_codes = {n: closure[n] for n in entry.ENTRY_FILES}
    model_sources = {k: {"path": _rebase(v["path"], old_root, bundle), "sha256": v["sha256"]}
                     for k, v in t_request["model_sources"].items()}
    shared = {k: {"path": _rebase(v["path"], old_root, bundle), "sha256": v["sha256"]}
              for k, v in t_task["shared"].items()}
    plan_pin_a4 = {"path": _rebase(t_task["plan"]["path"], old_root, bundle), "sha256": t_task["plan"]["sha256"]}
    two_lane = gates_record["triple_state_sha256"] if (segment in Q2_SEGMENTS and mp == 2) else None
    run_entries = []
    for row in batch_rows:
        rid, k = row["run_id"], attempts_k[row["run_id"]]
        attempt_id = "s2_k%d_%s" % (k, rid)
        output = base + "/runs/" + rid + "/training"
        request = copy.deepcopy(t_request)
        for key in DIAG_REQUEST_KEYS:
            request.pop(key, None)
        training = {key: value for key, value in request["training"].items() if key not in DIAG_TRAINING_KEYS}
        training.update({"q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
                         "seed": row["seed"], "updates": row["updates"], "attention": plan["attention"],
                         "registered_learning_rates": roster.grid(segment, row["head"]), "kind": "s6",
                         "device": "cuda:0", "resume": False, "codec_id": "codec-1"})
        request.update({"attempt_id": attempt_id, "output_dir": output, "limits": dict(config["limits"]),
                        "training": training, "training_code_sha256": training_codes,
                        "engineering_code_sha256": engineering_codes, "not_confirmatory": True,
                        "engineering_only": True, "e_run_id": rid,
                        "e_plan": {"path": plan_dir + "/e_plan.json", "sha256": plan_sha},
                        "q_lock": q_lock_pin,
                        "joint_identity_decision": joint_pin if row in joint_rows else None,
                        "recorder": dict(boundary.RECORDER_BLOCK), "model_sources": model_sources,
                        "status": "LOCAL_DESIGN_VALIDATED_NOT_EXECUTION_AUTHORIZATION"})
        request_raw = canonical(request)
        auth = copy.deepcopy(t_policy["calibration_pilot"])
        for key in DIAG_POLICY_KEYS:
            auth.pop(key, None)
        auth.update({"authorized": True, "purpose": PURPOSE, "request_sha256": sha(request_raw),
                     "expires_at": config["expires_at"], "limits": dict(config["limits"]),
                     "training_tool_sha256": training_codes, "engineering_tool_sha256": engineering_codes,
                     "e_plan_sha256": plan_sha, "q_lock_sha256": lock_sha if q_lock_pin else None,
                     "device": "cuda:0", "gpu_startup_queries_and_run_authorized": True})
        if segment in roster.EDET_SEGMENTS and mp == 2:
            auth["edet_pair_parallel_authorized"] = True
        if row in joint_rows:
            auth["joint_identity_decision_sha256"] = sha(joint_raw)
        if two_lane is not None:
            auth["e_two_lane_triple_state_sha256"] = two_lane
        policy = copy.deepcopy(t_policy)
        policy["calibration_pilot"] = auth
        policy_raw = canonical(policy)
        files["task/request_%s.json" % rid] = request_raw
        files["task/policy_%s.json" % rid] = policy_raw
        files["local/requests_by_sha/%s.json" % sha(request_raw)] = request_raw
        run_entries.append({"run_id": rid, "output_dir": output,
                            "request": {"path": base + "/request_%s.json" % rid, "sha256": sha(request_raw)},
                            "policy": {"path": base + "/policy_%s.json" % rid, "sha256": sha(policy_raw)}})
    continuation = None
    if cont_histories:
        record = {"schema": stage.CONTINUATION_SCHEMA, "plan_sha256": plan_sha, "segment": segment,
                  "histories": cont_histories, "rulings": cont_rulings}
        record_raw = canonical(record)
        files["task/continuation.json"] = record_raw
        continuation = {"path": base + "/continuation.json", "sha256": sha(record_raw)}
        files["local/CONTINUATION_COVER.json"] = canonical({"schema": COVER_SCHEMA, "continuation_sha256":
                                                            sha(record_raw), "rows": cover_rows})
    spec = {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": stage.STAGE,
            "purpose": PURPOSE, "not_confirmatory": True, "module_sha256": closure, "module_root": bundle,
            "runs": run_entries, "plan": plan_pin_a4, "predecessor": copy.deepcopy(t_task["predecessor"]),
            "shared": shared, "max_parallel": mp, "poll_seconds": config["poll_seconds"],
            "max_admissions": config["max_admissions"], "per_task_user_execution_authorized": True,
            "batch_output_dir": batch_dir, "continuation": continuation}
    files["task/task_spec.json"] = canonical(spec)
    manifest = {"schema": MANIFEST_SCHEMA, "tool_sha256": sha(Path(__file__).read_bytes()),
                "config_sha256": sha(canonical(config)), "plan_sha256": plan_sha, "entry": name, "segment": segment,
                "attempts": {r["run_id"]: "s2_k%d_%s" % (attempts_k[r["run_id"]], r["run_id"]) for r in batch_rows},
                "u_sources_sha256": {k: sha(v) for k, v in u_raws.items()},
                "files": {key: sha(value) for key, value in sorted(files.items())}}
    files["PREPARE_MANIFEST.json"] = canonical(manifest)
    return files


def write(files, out):
    out = Path(out)
    require(not out.exists(), "the output folder exists already")
    for fname, raw in sorted(files.items()):
        path = out / fname
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(raw)


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    config = json.loads(Path(argv[0]).read_bytes())
    files = build(config)
    write(files, argv[1])
    print(json.dumps({"out": argv[1], "files": len(files),
                      "manifest_sha256": sha(files["PREPARE_MANIFEST.json"])}, indent=1))
    return 0


if __name__ == "__main__":
    sys.path[:0] = [str(HERE), str(HERE.parent / "P2B"), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"),
                    str(HERE.parent)]
    import s2_paths_v1  # v2c: the verified closure path
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))
