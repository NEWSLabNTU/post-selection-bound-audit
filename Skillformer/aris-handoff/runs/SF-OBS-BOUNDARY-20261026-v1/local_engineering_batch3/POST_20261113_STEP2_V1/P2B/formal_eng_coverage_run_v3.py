# -*- coding: utf-8 -*-
"""Dedicated gate for one run of batch E, version 3 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7,
design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen entry v2 (a96db35c...) by
P2B_BUILD_PARTS/derive_entry_v3.py. Changes, and nothing else:
- imports e_roster_v2, e_attempt_schema_v2 and lock_q_grid_v3; ENTRY_FILES names them and eng_gates_v3;
- E plans only (schema skillformer_e_plan_v3, roster v2 with segment Q1c, not lock-gated). A calibration plan is
  refused: the pre-U calibration batch stays with entry v2 and stage v19 (package 2a, frozen);
- runs execute only through stage v20 run-one.
The U approval (u_approval_check_v2), the lock binding check, the joint gating and the common gate are unchanged.

v2 text follows.

Dedicated gate for one run of batch E or of the pre-U calibration batch, version 2 (package 1 round 2,
2026-11-13). Gate only: it executes nothing (Codex P1 round 1 integration note NB(b)); runs execute only through
stage v19 run-one -> formal_training_run_v17.supervise_and_accept.

Bound to boundary v17 / run v17 (trainer v8, native v4, recorder v1). Two plan kinds, one per authorization purpose
under the `calibration_pilot` key (not confirmatory, engineering only; products never enter formal selection or B
scoring; K must be frozen, as for every D0/V0 training):

1. Batch E plan, schema skillformer_e_plan_v2, purpose engineering_coverage_E (FORMAL_GRID_CHAIN_DESIGN_V5 section
   2.1; DELEGATED_DECISIONS_V5 D3). Exact keys {schema, contract_id, purpose, branch, attention, U,
   roster_tool_sha256, u_sources {compute_u, confirmation, amendment_excerpt}, segments {name: {rows}}}.
   - Finding 1(a): U and the selected candidate come from u_approval_check_v2 on the pinned compute_u_v4 output, the
     user's confirmation and the amendment v6.1 excerpt; the plan branch and U must equal them.
   - Finding 1(b): the WHOLE plan is validated against the registered roster (e_roster_v1.check_plan_roster); the run
     is the plan row named by `e_run_id`; grids come from the roster, never from the plan; the plan pins the roster
     tool's SHA-256.
   - Finding 1(d): a lock-gated segment (Q2a, Q2b, Edet_Qa, Edet_Qb) needs a pinned Q grid lock whose SHA the
     authorization repeats; lock_q_grid_v2.check_lock_binding checks it is a decided lock of this tool for exactly this
     plan and approval and that it unlocks this segment with the preapproved roster (the full recomputation from the
     Q1 histories happens locally before the stage-2 approval). Other segments carry no lock.
   - Pending user matter "joint identity under Q" (DD5 D2; ENGINEERING_DECISIONS_V1 decision 15): Q2a/Q2b joint rows
     are refused unless a pinned user decision record approves the joint identity.
2. Pre-U calibration plan, schema skillformer_ucal_plan_v1, purpose u_calibration_2h (amendment v6.1, "U 前校准批次";
   separately approved; NOT batch E and not E evidence). Exact keys {schema, contract_id, purpose, candidate "Q",
   amendment_excerpt {path, sha256}, rows}. The excerpt must be the reviewed amendment v6.1 text
   (AMENDMENT_V6_ENTRY_EXCERPT_V2.md, SHA pinned here); the rows must equal the six registered calibration rows
   (e_roster_v1.check_calibration_rows). No U approval (the batch exists to determine U).

Common to both (finding 4): boundary v17's common_gate (canonical request bytes, the recorder choke point before any
data or GPU action); this gate also requires the recorder block to equal RECORDER_BLOCK and kind s6 on cuda:0; the
training block must equal the plan row on q, head, learning rate, seed and updates, with the row's attention and the
roster grid as registered_learning_rates. All pinned controls are strict canonical JSON (conflict C13).
"""
import hashlib
import sys
from pathlib import Path

import e_attempt_schema_v2 as sch
import e_roster_v2 as roster
import lock_q_grid_v3 as qlock
from formal_data_boundary_v5 import CONTRACT, BoundaryError, read_verified, require
from formal_training_boundary_v17 import RECORDER_BLOCK, common_gate, registered_constants
from u_approval_check_v2 import UApprovalError, check_u_approval

K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
ENTRY_FILES = ("formal_eng_coverage_run_v3.py", "u_approval_check_v2.py", "e_roster_v2.py", "e_attempt_schema_v2.py",
               "lock_q_grid_v3.py", "eng_gates_v3.py")
PURPOSE_E = "engineering_coverage_E"
PURPOSE_UCAL = "u_calibration_2h"
E_PLAN_KEYS = frozenset({"schema", "contract_id", "purpose", "branch", "attention", "U", "roster_tool_sha256",
                         "u_sources", "segments"})
U_SOURCE_KEYS = frozenset({"compute_u", "confirmation", "amendment_excerpt"})
UCAL_PLAN_KEYS = frozenset({"schema", "contract_id", "purpose", "candidate", "amendment_excerpt", "rows"})
AMENDMENT_V61_EXCERPT_SHA256 = "96ddd87924c0d8ce2ceb7e3267e3dee7d71c4f6d65cd5ac8effd1fd7f01beaf6"
JOINT_DECISION_SCHEMA = "skillformer_user_decision_v1"
JOINT_DECISION_KEYS = frozenset({"schema", "matter", "decision", "joint", "user_words_verbatim", "decided_at_utc"})
JOINT_MATTER = "joint_identity_under_Q"
JOINT_IDENTITY = {"learning_rate": 3e-4, "attention": "qk_rms"}


def frozen_k(prereg):
    """The diagnostic entry's check, verbatim (as v1): the user-authorized K freeze with evidence references."""
    item = prereg["unresolved"][K_ITEM]
    require(item.get("status") == "FROZEN" and item.get("basis") and item.get("frozen_by")
            and item.get("evidence"), "batch E requires an approved K freeze with evidence")
    values = item.get("value", {})
    for key, candidates in (("K_E", [4, 6, 8, 12, 16]), ("K_M", [2, 3, 4]), ("K_N", [2, 3])):
        require(type(values.get(key)) is int and values[key] in candidates,
                "frozen K is outside the registered candidate set")
    require(type(values.get("n_min")) is int and values["n_min"] == 30, "frozen n_min differs")
    for evidence in item["evidence"]:
        require(isinstance(evidence.get("path"), str) and evidence["path"]
                and isinstance(evidence.get("sha256"), str) and len(evidence["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in evidence["sha256"]), "K freeze evidence malformed")


def _pinned(entry, label):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"} and isinstance(entry["path"], str)
            and Path(entry["path"]).is_absolute(), label + " reference differs")
    return read_verified(entry["path"], entry["sha256"])


def _strict(raw, label):
    try:
        value = sch.strict_loads(raw)
    except BoundaryError as exc:
        raise BoundaryError("%s is not strict canonical JSON: %s" % (label, exc)) from exc
    require(isinstance(value, dict), label + " is not a JSON object")
    return value


def _check_spec(spec, row, attention, grid):
    try:
        same = all(spec.get(key) == row[key] and type(spec.get(key)) is type(row[key])
                   for key in ("q", "head", "learning_rate", "seed", "updates"))
    except (KeyError, TypeError) as exc:
        raise BoundaryError("the plan row is malformed: %s" % exc) from exc
    require(same and spec.get("attention") == attention and spec.get("registered_learning_rates") == list(grid),
            "the training block differs from its plan row (q, head, rate, seed, updates, attention, grid)")


def _check_joint_decision(raw):
    record = _strict(raw, "joint identity decision")
    require(set(record) == JOINT_DECISION_KEYS and record["schema"] == JOINT_DECISION_SCHEMA
            and record["matter"] == JOINT_MATTER and record["decision"] == "APPROVED"
            and record["joint"] == JOINT_IDENTITY
            and isinstance(record["user_words_verbatim"], str) and record["user_words_verbatim"].strip()
            and isinstance(record["decided_at_utc"], str) and record["decided_at_utc"],
            "the user decision on the joint identity under Q is not an approval record")
    return record


def _e_gate(scope, plan_raw, plan_sha256, plan):
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(auth.get("purpose") == PURPOSE_E and set(plan) == E_PLAN_KEYS and plan["purpose"] == PURPOSE_E,
            "E plan keys or purpose differ")
    sources = plan["u_sources"]
    require(isinstance(sources, dict) and set(sources) == U_SOURCE_KEYS, "E plan U sources differ")
    try:
        approval = check_u_approval(_pinned(sources["compute_u"], "compute_u_v4 output"),
                                    _pinned(sources["confirmation"], "U confirmation"), plan["branch"], plan["U"],
                                    _pinned(sources["amendment_excerpt"], "amendment v6.1 excerpt"))
    except UApprovalError as exc:
        raise BoundaryError("U approval: " + str(exc)) from exc
    here = Path(__file__).resolve().parent
    roster_sha = hashlib.sha256((here / "e_roster_v2.py").read_bytes()).hexdigest()
    require(plan["roster_tool_sha256"] == roster_sha, "the plan pins another roster tool")
    index = roster.check_plan_roster(plan, approval)
    run_id = request.get("e_run_id")
    require(isinstance(run_id, str) and run_id in index, "e_run_id is not a row of the approved E plan")
    segment, row = index[run_id]
    _check_spec(spec, row, plan["attention"], roster.grid(segment, row["head"]))
    lock_sha = None
    if segment in roster.SEGMENT_LOCK:
        lock_raw = _pinned(request.get("q_lock"), "Q grid lock")
        lock = qlock.check_lock_binding(plan, plan_sha256, lock_raw, approval, segment)
        require(auth.get("q_lock_sha256") == lock["lock_sha256"], "the authorization pins another Q grid lock")
        lock_sha = lock["lock_sha256"]
    else:
        require(request.get("q_lock") is None and auth.get("q_lock_sha256") is None,
                "only a lock-gated segment carries a Q grid lock")
    if roster.joint_identity_record_required(segment, row["role"]):
        decision_raw = _pinned(request.get("joint_identity_decision"), "joint identity decision")
        _check_joint_decision(decision_raw)
        require(auth.get("joint_identity_decision_sha256") == hashlib.sha256(decision_raw).hexdigest(),
                "the authorization pins another joint identity decision")
    scope["e_approval"] = approval
    return {"plan_schema": roster.PLAN_SCHEMA_E, "e_plan_sha256": plan_sha256, "run_id": run_id,
            "segment": segment, "role": row["role"], "q_lock_sha256": lock_sha, "U": approval["U"]}


def _ucal_gate(scope, plan_sha256, plan):
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(auth.get("purpose") == PURPOSE_UCAL and set(plan) == UCAL_PLAN_KEYS and plan["purpose"] == PURPOSE_UCAL
            and plan["candidate"] == "Q", "calibration plan keys, purpose or candidate differ")
    excerpt = plan["amendment_excerpt"]
    require(isinstance(excerpt, dict) and excerpt.get("sha256") == AMENDMENT_V61_EXCERPT_SHA256,
            "the calibration plan does not bind the reviewed amendment v6.1 text")
    _pinned(excerpt, "amendment v6.1 excerpt")
    index = roster.check_calibration_rows(plan["rows"])
    run_id = request.get("e_run_id")
    require(isinstance(run_id, str) and run_id in index, "e_run_id is not a row of the calibration plan")
    row = index[run_id]
    _check_spec(spec, row, roster.CALIBRATION_ATTENTION, [roster.CALIBRATION_LR])
    require(request.get("q_lock") is None and auth.get("q_lock_sha256") is None
            and request.get("joint_identity_decision") is None, "the calibration batch carries no lock or decision")
    return {"plan_schema": roster.PLAN_SCHEMA_UCAL, "e_plan_sha256": plan_sha256, "run_id": run_id,
            "segment": roster.CALIBRATION_SEGMENT, "role": roster.CALIBRATION_ROLE, "q_lock_sha256": None, "U": None}


def eng_gate(data, hashes, output):
    scope = common_gate(data, hashes, output, "calibration_pilot")
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(request.get("not_confirmatory") is True and request.get("engineering_only") is True,
            "engineering-only, not-confirmatory declaration required")
    codes = request.get("engineering_code_sha256", {})
    require(set(codes) == set(ENTRY_FILES) and codes == auth.get("engineering_tool_sha256"),
            "E entry authorization missing")
    here = Path(__file__).resolve().parent
    for name in ENTRY_FILES:
        read_verified(here / name, codes[name])
    registered_constants(scope["prereg"])
    frozen_k(scope["prereg"])
    require(spec.get("kind") == "s6" and spec.get("device") == "cuda:0", "batch E and calibration run S6 on the GPU")
    require(scope.get("recorder") == RECORDER_BLOCK, "the recorder block is not the registered block (finding 4)")
    plan_entry = request.get("e_plan")
    require(isinstance(plan_entry, dict) and auth.get("e_plan_sha256") == plan_entry.get("sha256"),
            "the plan is not the approved one")
    plan_raw = _pinned(plan_entry, "plan")
    plan = _strict(plan_raw, "plan")
    plan_sha256 = plan_entry["sha256"]
    require(plan.get("contract_id") == CONTRACT, "plan contract differs")
    require(plan.get("schema") == roster.PLAN_SCHEMA_E,
            "entry v3 serves batch-E plans (skillformer_e_plan_v3) only; the calibration batch uses entry v2")
    identity = _e_gate(scope, plan_raw, plan_sha256, plan)
    if spec["head"] != "raw_waypoint":
        require(isinstance(request.get("codec"), dict) and spec.get("codec_id") == "codec-1",
                "codec-1 completion reference required")
    scope["e_identity"] = identity
    return scope


def main(argv=None):
    """NB(b): no standalone execution route. Runs execute only through stage v20 run-one, which carries the startup GPU
    evidence and admission control."""
    print("formal_eng_coverage_run_v3 is a gate only; batch E executes only through a4_remote_stage_v20 run-one",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
