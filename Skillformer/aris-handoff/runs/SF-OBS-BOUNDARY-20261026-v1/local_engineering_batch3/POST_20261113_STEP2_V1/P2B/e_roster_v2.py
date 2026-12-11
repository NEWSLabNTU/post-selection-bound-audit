# -*- coding: utf-8 -*-
"""Batch-E roster, version 2 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 3, design PASS
CODEX_REVIEW_ATTEMPT20). Derived from e_roster_v1 (dc6f6b58..., frozen, still used by the 2a calibration chain) by
asserted replacements (P2B_BUILD_PARTS/derive_e_roster_v2.py). Differences from v1, and nothing else:
- User decision 2026-11-14T10:13:32Z ("补 1e-4 覆盖"; AMENDMENT_REQUEST.md): segment Q1c, branch Q, not lock-gated:
  six rows q full x {raw_waypoint, output_only_frozen_D} x lr 1e-4 x seeds 1001-1003, U updates, role main. It is in
  both Q paths. It is never an input of the Q lock (lock_q_grid_v3 reads Q1 only), and its rows never enter formal
  learning-rate selection, U or B.
- GRIDS["Q1c"] = {main: (1e-4,), joint: ()}; the branch grids Q_A, Q_B, the fallbacks and LOCK_DECISIONS are
  unchanged.
- Plan schema skillformer_e_plan_v3 and roster schema skillformer_e_roster_v2, so a v1-roster tool and a v2-roster
  tool refuse each other's plans by schema.
- The calibration roster (amendment v6.1) is byte-for-byte the same code as v1.

v1 text follows.

The batch-E roster (DELEGATED_DECISIONS_V5 D3, content "same as v2" = DELEGATED_DECISIONS_V2.md:69-81,103) as pure
code, plus the separate pre-U calibration roster of amendment v6.1 (package 1 round 2, 2026-11-13).

Purpose
- One reviewed source for the D3 rosters, grids, attention per branch, lock-gated segments, low-end pairing and E-det
  roles. The plan generator (make_e_plan_v1), the E gate (formal_eng_coverage_run_v2), eng_gates_v2, lock_q_grid_v2,
  e_attempt_schema_v1, edet_report_v2 and stage v19 import it; none of them re-encodes the roster, and no plan field
  can supply a grid, a role, a pairing or a count (general rule I-BIND of finding 1).
- Pure: standard library plus formal_data_boundary_v3 (canonical/digest/BoundaryError; engineering decision 4). No
  I/O, no torch.

What is new (there is no predecessor: the roster was prose, and formal_eng_coverage_run_v1 checked only the
requested row) and what each part closes
- Codex P1 round 1, finding 1(b): `check_plan_roster` validates the WHOLE plan of the approved branch against the
  registered roster: exact segment set, exact identity multiset per segment (counts, tuples, multiplicity, roles),
  plan-wide distinct run ids, per-path distinct identities, exact row key set, strict types. Grids are code
  constants, never plan fields (conflict C15). Branch and U are bound to the U approval (finding 1(a)).
- Finding 1(c,d) support: SEGMENT_LOCK, LOCK_DECISIONS and `roster_sha256` give lock_q_grid_v2 the stage-2 roster
  binding; the lock itself is verified only in lock_q_grid_v2 (conflict C4: no lock code here).
- Finding 2: E-det segments Edet (L), Edet_Qa and Edet_Qb, three rows each with roles edet_pair_a, edet_pair_b,
  edet_solo; `identity_key` is role-qualified for E-det so the three rows never collide (combined case 7a);
  `check_edet_batch` is the role-based composition rule of conflict C16/C18.
- Finding 3: roles low_end and low_end_reference and `reference_run_id` come from the roster; `low_end_pairs` derives
  the pairing by the registered rule (same q, head, seed, horizon; reference at the grid top; low end at the grid
  minimum) and cross-checks it against the D3 table and the plan.
- Conflict C2: ONE role vocabulary {main, joint, low_end, low_end_reference, edet_pair_a, edet_pair_b, edet_solo};
  F3's "q1" role is dropped (Q1 rows are main), F1's "reference" is renamed low_end_reference.
- Decision 13 (incomplete E-det triple) needs no roster code: a restart is a new user-approved identity (new plan).
- Decision 15 / pending user matter "joint identity under Q": `joint_identity_record_required` names the rows that
  entry v2 must refuse unless a pinned user decision record exists (Q2a/Q2b joint). The roster still lists them,
  because the registered D3 counts include them; this hook does not decide the user matter.
- Pending user matter "parallelism": `check_edet_batch` admits the E-det pair only with max_parallel 2 AND an explicit
  `pair_parallel_authorized=True` that the caller must take from the approved authorization; the solo runs alone.
  Non-E-det batches keep max_parallel from the approved batch spec (not decided here).
- Amendment v6.1 (U by complete-schedule doubling test): a SEPARATE calibration roster of six rows, role
  u_calibration_2h, segment name U_CALIBRATION_2H, plan schema skillformer_ucal_plan_v1. It is kept outside SEGMENTS,
  ROLES and every E function, so it can never be taken as E (calibration rows are never E evidence, never replace E
  rows, never enter formal LR selection or B scoring; v6.1 "U 前校准批次").

Readings (ENGINEERING_DECISIONS_V1 decision 17): unspecified details of the delegated D2/D3 text, recorded as
readings for the reviewer and the user, NOT as registered rules. Rows that rest on a reading carry its id in
`expected_rows(...)[i]["reading"]`:
- R17A_EDET_UNDER_Q: E-det under Q = (ego_only, raw_waypoint, seed 1001) at the locked grid top (Q-a 1e-3, Q-b 3e-4),
  so Q E-det is lock-gated (Edet_Qa / Edet_Qb). L E-det is DD2:103 directly (top of the L grid, 1e-4).
- R17B_QB_JOINT: the Q-b joint rows are the Q-a joint rows (full, ego_only, ego_map x joint_original x seed 1001) at
  3e-4 (DD2:79 says only "joint 3 条").
- R17C_QB_EGO_ONLY_LOW_END_REFERENCE: the Q-b ego_only low-end reference is the Q2b ego_only 3e-4 seed-1001 main row
  of the same head (DD2:81 states the analogue only for L).

Other fixed details
- U is 19,200 or 38,400 (amendment v6.1 rule 1); every E row trains U updates except E-det (960).
- The calibration rows train 38,400 updates with V0 every 1,920 (20 points) and the alarm after 7,680 (v6.1 rules 3
  and 6); their gates are formal_s6_diag_record_v1.diagnostic_gates, applied by the calibration consumer, not here.
- Run ids match ^[a-z0-9_]{1,24}$ (Windows RETURNED path limit).
- Every refusal raises RosterError, a BoundaryError (so a ValueError); a malformed row never escapes as
  AttributeError, KeyError or TypeError.
"""
from __future__ import annotations

import math
import re

from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA = "skillformer_e_roster_v2"
PLAN_SCHEMA_E = "skillformer_e_plan_v3"
PLAN_SCHEMA_UCAL = "skillformer_ucal_plan_v1"

R, O, J = "raw_waypoint", "output_only_frozen_D", "joint_original"
MAIN_HEADS = (R, O)
HEADS = (R, O, J)
QS = ("full", "ego_only", "ego_map")
SEEDS = (1001, 1002, 1003)
ALLOWED_U = (19200, 38400)  # amendment v6.1 rule 1: "可选的 U 只有 19,200 和 38,400"
EDET_UPDATES = 960
RUN_ID_RE = re.compile(r"[a-z0-9_]{1,24}")

L_MAIN = (1e-5, 3e-5, 1e-4)
L_JOINT = (1e-4,)
Q_A = (1e-4, 3e-4, 1e-3)
Q_B = (3e-5, 1e-4, 3e-4)
Q_JOINT = (3e-4,)
Q1C_MAIN = (1e-4,)  # user decision 2026-11-14: 1e-4 coverage under Q

ATTENTION = {"L": "standard", "Q": "qk_rms"}
SEGMENTS = {"L": ("L", "Edet"), "Q": ("Q1", "Q1c", "Q2a", "Q2b", "Edet_Qa", "Edet_Qb")}
SEGMENT_BRANCH = {segment: branch for branch, segments in SEGMENTS.items() for segment in segments}
ALL_SEGMENTS = tuple(SEGMENT_BRANCH)
GRIDS = {"L": {"main": L_MAIN, "joint": L_JOINT}, "Edet": {"main": L_MAIN, "joint": L_JOINT},
         "Q1": {"main": Q_A, "joint": Q_JOINT}, "Q1c": {"main": Q1C_MAIN, "joint": ()},
         "Q2a": {"main": Q_A, "joint": Q_JOINT},
         "Edet_Qa": {"main": Q_A, "joint": Q_JOINT},
         "Q2b": {"main": Q_B, "joint": Q_JOINT}, "Edet_Qb": {"main": Q_B, "joint": Q_JOINT}}
SEGMENT_LOCK = {"Q2a": "Q-a", "Edet_Qa": "Q-a", "Q2b": "Q-b", "Edet_Qb": "Q-b"}
PATHS = {"L": (("L", "Edet"),), "Q": (("Q1", "Q1c", "Q2a", "Edet_Qa"), ("Q1", "Q1c", "Q2b", "Edet_Qb"))}
LOCK_DECISIONS = {"Q-a": {"grid": Q_A, "fallback_step2": (3e-4, 1e-3), "stage2_segments": ("Q2a", "Edet_Qa")},
                  "Q-b": {"grid": Q_B, "fallback_step2": (1e-4, 3e-4), "stage2_segments": ("Q2b", "Edet_Qb")}}

EDET_SEGMENTS = ("Edet", "Edet_Qa", "Edet_Qb")
EDET_PAIR = ("edet_pair_a", "edet_pair_b")
EDET_ROLES = EDET_PAIR + ("edet_solo",)
ROLES = ("main", "joint", "low_end", "low_end_reference") + EDET_ROLES
REFERENCE_ROLES = ("main", "low_end_reference")
ROW_KEYS = frozenset({"run_id", "q", "head", "learning_rate", "seed", "updates", "role", "reference_run_id"})
FORBIDDEN_PLAN_KEYS = frozenset({"grids", "runs", "segment", "q_lock"})  # v1 plan fields: a plan never supplies them
JOINT_IDENTITY_GATED = frozenset({("Q2a", "joint"), ("Q2b", "joint")})  # DD5 D2: user approval of the Q joint identity

EXPECTED_COUNTS = {"L": 23, "Edet": 3, "Q1": 6, "Q1c": 6, "Q2a": 15, "Q2b": 21, "Edet_Qa": 3, "Edet_Qb": 3}
EXPECTED_ROLE_COUNTS = {
    "L": {"main": 12, "joint": 5, "low_end": 4, "low_end_reference": 2},
    "Q1": {"main": 6},
    "Q1c": {"main": 6},
    "Q2a": {"main": 12, "joint": 3},
    "Q2b": {"main": 12, "joint": 3, "low_end": 4, "low_end_reference": 2},
    "Edet": {"edet_pair_a": 1, "edet_pair_b": 1, "edet_solo": 1},
    "Edet_Qa": {"edet_pair_a": 1, "edet_pair_b": 1, "edet_solo": 1},
    "Edet_Qb": {"edet_pair_a": 1, "edet_pair_b": 1, "edet_solo": 1}}

READINGS = {
    "R17A_EDET_UNDER_Q": "E-det under Q = (ego_only, raw_waypoint, seed 1001) at the locked grid top (Q-a 1e-3, "
                         "Q-b 3e-4); Q E-det is lock-gated (ENGINEERING_DECISIONS_V1 decision 17; DD2:103)",
    "R17B_QB_JOINT": "Q-b joint rows = the Q-a joint rows (full, ego_only, ego_map x joint_original x seed 1001) at "
                     "3e-4 (ENGINEERING_DECISIONS_V1 decision 17; DD2:79 says only 'joint 3 条')",
    "R17C_QB_EGO_ONLY_LOW_END_REFERENCE": "the Q-b ego_only low-end reference is the Q2b ego_only 3e-4 seed-1001 main "
                                          "row of the same head (ENGINEERING_DECISIONS_V1 decision 17; by analogy "
                                          "to DD2:81)"}

# Amendment v6.1, "U 前校准批次": NOT an E segment, never in SEGMENTS/ROLES/PATHS.
CALIBRATION_SEGMENT = "U_CALIBRATION_2H"
CALIBRATION_ROLE = "u_calibration_2h"
CALIBRATION_Q = "full"
CALIBRATION_LR = 3e-4
CALIBRATION_ATTENTION = "qk_rms"
CALIBRATION_UPDATES = 38400
CALIBRATION_INTERVAL = 1920
CALIBRATION_EVALUATIONS = 20
CALIBRATION_ALARM_AFTER = 7680  # v6.1 rule 6: 38,400 / 5
CALIBRATION_AMENDMENT = "amendment v6.1"
CALIBRATION_EXCERPT_NAME = "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"  # the gate pins its path and SHA-256
CALIBRATION_ROW_KEYS = frozenset({"run_id", "q", "head", "learning_rate", "seed", "attention", "updates", "interval",
                                  "role"})


class RosterError(BoundaryError):
    """A plan, row, batch or calibration roster that differs from the registered roster."""


def _require(ok, message):
    if not ok:
        raise RosterError(message)


def _is_int(value):
    return type(value) is int


def _is_lr(value):
    return type(value) is float and math.isfinite(value) and value > 0.0


def check_u(U):
    """U as an exact int in ALLOWED_U (bool and float refused)."""
    _require(_is_int(U) and U in ALLOWED_U, "U must be one of %s" % (ALLOWED_U,))
    return U


def _branch_segment(branch, segment):
    _require(isinstance(branch, str) and branch in SEGMENTS, "unknown branch")
    _require(isinstance(segment, str) and segment in SEGMENTS[branch],
             "segment is not an E segment of branch %s" % branch)


def grid(segment, head):
    """The registered learning-rate grid for one head in one segment (a fresh list; code constant, never a plan field)."""
    _require(isinstance(segment, str) and segment in GRIDS, "unknown E segment")
    _require(isinstance(head, str) and head in HEADS, "unknown head")
    return list(GRIDS[segment]["joint" if head == J else "main"])


def _ident(q, head, lr, seed, updates):
    return {"q": q, "head": head, "learning_rate": lr, "seed": seed, "updates": updates}


def _row(q, head, lr, seed, updates, role, reference=None, reading=None):
    return {"q": q, "head": head, "learning_rate": lr, "seed": seed, "updates": updates, "role": role,
            "reference": reference, "reading": reading}


def _segment_rows(segment, U):
    """The D3 table for one segment (DD2:71-81, :103), constructed explicitly."""
    rows = []
    if segment in ("Edet", "Edet_Qa", "Edet_Qb"):
        top = max(GRIDS[segment]["main"])
        reading = None if segment == "Edet" else "R17A_EDET_UNDER_Q"
        for role in EDET_ROLES:
            rows.append(_row("ego_only", R, top, 1001, EDET_UPDATES, role, reading=reading))
        return rows
    if segment == "Q1":
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row("full", head, 1e-3, seed, U, "main"))
        return rows
    if segment == "Q1c":
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row("full", head, 1e-4, seed, U, "main"))
        return rows
    main_lr = {"L": 1e-4, "Q2a": 1e-3, "Q2b": 3e-4}[segment]
    for q in ("ego_map", "ego_only"):
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row(q, head, main_lr, seed, U, "main"))
    if segment == "L":
        for seed in SEEDS:
            rows.append(_row("full", J, 1e-4, seed, U, "joint"))
        rows.append(_row("ego_map", J, 1e-4, 1001, U, "joint"))
        rows.append(_row("ego_only", J, 1e-4, 1001, U, "joint"))
    else:
        reading = "R17B_QB_JOINT" if segment == "Q2b" else None
        for q in ("full", "ego_only", "ego_map"):
            rows.append(_row(q, J, 3e-4, 1001, U, "joint", reading=reading))
    if segment in ("L", "Q2b"):
        low, top = min(GRIDS[segment]["main"]), max(GRIDS[segment]["main"])
        for head in MAIN_HEADS:
            rows.append(_row("full", head, top, 1001, U, "low_end_reference"))
        for q in ("full", "ego_only"):
            for head in MAIN_HEADS:
                reading = "R17C_QB_EGO_ONLY_LOW_END_REFERENCE" if (segment == "Q2b" and q == "ego_only") else None
                rows.append(_row(q, head, low, 1001, U, "low_end", reference=_ident(q, head, top, 1001, U),
                                 reading=reading))
    return rows


def expected_rows(branch, segment, U):
    """The registered rows of one E segment: dicts {q, head, learning_rate, seed, updates, role, reference, reading}.
    `reference` is the 5-field identity of the low-end reference row (None otherwise); `reading` names the decision-17
    reading a row rests on (None for registered rows). E-det rows train 960 updates whatever U is."""
    _branch_segment(branch, segment)
    check_u(U)
    return _segment_rows(segment, U)


def identity_key(row):
    """(q, head, learning_rate, seed, updates, role-if-E-det-else-'run'), with strict types. Role-qualified for E-det so
    the three E-det rows never collide; a non-E role is not part of the key (it is derived from the roster)."""
    _require(isinstance(row, dict), "a roster row is not an object")
    q, head, lr = row.get("q"), row.get("head"), row.get("learning_rate")
    seed, updates, role = row.get("seed"), row.get("updates"), row.get("role")
    _require(isinstance(q, str) and q in QS, "row q is not registered")
    _require(isinstance(head, str) and head in HEADS, "row head is not registered")
    _require(_is_lr(lr), "row learning_rate is not a finite positive float")
    _require(_is_int(seed) and seed in SEEDS, "row seed is not a registered int seed")
    _require(_is_int(updates) and updates > 0, "row updates is not a positive int")
    _require(isinstance(role, str) and role in ROLES, "row role is not an E roster role")
    return (q, head, lr, seed, updates, role if role in EDET_ROLES else "run")


def _five(row):
    return (row["q"], row["head"], row["learning_rate"], row["seed"], row["updates"])


def _check_plan_row(row):
    _require(isinstance(row, dict), "a plan row is not an object")
    _require(set(row) == ROW_KEYS, "plan row keys differ from %s" % sorted(ROW_KEYS))
    run_id = row["run_id"]
    _require(isinstance(run_id, str) and RUN_ID_RE.fullmatch(run_id) is not None,
             "run_id must match ^[a-z0-9_]{1,24}$")
    identity_key(row)
    ref = row["reference_run_id"]
    _require(ref is None or isinstance(ref, str), "reference_run_id is neither null nor a string")


def _derive_pairs(segment, rows):
    """Finding 3's derivation: a low-end row (grid minimum < grid top) pairs with exactly one row of the same q, head,
    seed and horizon at the grid top whose role is main or low_end_reference."""
    main = GRIDS[segment]["main"]
    low, top = min(main), max(main)
    pairs = {}
    for row in rows:
        if row["role"] != "low_end":
            continue
        _require(row["head"] in MAIN_HEADS and row["learning_rate"] == low and low < top,
                 "a low-end row is not at the grid minimum below the grid top")
        candidates = [other for other in rows
                      if other["role"] in REFERENCE_ROLES and other["q"] == row["q"] and other["head"] == row["head"]
                      and other["seed"] == row["seed"] and other["updates"] == row["updates"]
                      and other["learning_rate"] == top]
        _require(len(candidates) == 1, "the low-end reference is missing or ambiguous")
        pairs[row["run_id"]] = candidates[0]["run_id"]
    return pairs


def _check_segment(branch, segment, U, rows):
    expected = expected_rows(branch, segment, U)
    want = sorted((identity_key(row), row["role"]) for row in expected)
    have = sorted((identity_key(row), row["role"]) for row in rows)
    _require(want == have, "segment %s rows differ from the registered D3 roster" % segment)
    by_id = {row["run_id"]: row for row in rows}
    pairs = _derive_pairs(segment, rows)
    table = {identity_key(row): row["reference"] for row in expected if row["role"] == "low_end"}
    for row in rows:
        if row["role"] == "low_end":
            ref_id = row["reference_run_id"]
            _require(isinstance(ref_id, str) and ref_id in by_id,
                     "a low-end row's reference_run_id is not a row of segment %s" % segment)
            _require(pairs[row["run_id"]] == ref_id, "a low-end row names another reference than the derived one")
            reference = table[identity_key(row)]
            _require(_five(by_id[ref_id]) == _five(reference), "the low-end pairing differs from the D3 table")
        else:
            _require(row["reference_run_id"] is None, "only a low-end row names a reference")


def check_plan_roster(plan, approval):
    """Validate a whole-branch E plan (schema skillformer_e_plan_v2) against the registered roster.

    `approval` is the U approval result (u_approval_check_v2); only its `selected_candidate` and `U` are read and both
    must equal the plan's. Returns {run_id: (segment, row_copy)} for every row of every segment of the branch. The
    plan's other keys (contract, purpose, u_sources, roster_tool_sha256, ...) are the entry's to check."""
    _require(isinstance(plan, dict), "the E plan is not an object")
    _require(isinstance(approval, dict), "the U approval is not an object")
    _require(plan.get("schema") == PLAN_SCHEMA_E, "the plan is not an E plan (%s)" % PLAN_SCHEMA_E)
    _require(not (FORBIDDEN_PLAN_KEYS & set(plan)), "the plan supplies grids, runs, segment or q_lock")
    branch = plan.get("branch")
    _require(isinstance(branch, str) and branch in SEGMENTS, "unknown branch")
    candidate = approval.get("selected_candidate")
    _require(isinstance(candidate, str) and candidate == branch, "the plan branch is not the approved selected_candidate")
    U = check_u(plan.get("U"))
    _require(_is_int(approval.get("U")) and approval["U"] == U, "the plan U is not the approved U")
    _require(isinstance(plan.get("attention"), str) and plan["attention"] == ATTENTION[branch],
             "the plan attention is not the branch's")
    segments = plan.get("segments")
    _require(isinstance(segments, dict) and set(segments) == set(SEGMENTS[branch]),
             "the plan segments differ from %s" % (SEGMENTS[branch],))
    index, by_segment = {}, {}
    for segment in SEGMENTS[branch]:
        entry = segments[segment]
        _require(isinstance(entry, dict) and set(entry) == {"rows"} and isinstance(entry["rows"], list),
                 "segment %s is not {rows: [...]}" % segment)
        rows = []
        for row in entry["rows"]:
            _check_plan_row(row)
            _require(row["run_id"] not in index, "duplicate run_id in the plan: %s" % row["run_id"])
            copy = dict(row)
            index[copy["run_id"]] = (segment, copy)
            rows.append(copy)
        by_segment[segment] = rows
    for segment in SEGMENTS[branch]:
        _check_segment(branch, segment, U, by_segment[segment])
    for path in PATHS[branch]:
        keys = [identity_key(row) for segment in path for row in by_segment[segment]]
        _require(len(set(keys)) == len(keys), "duplicate identity within path %s" % (path,))
    return index


def low_end_pairs(index, segment):
    """{low_run_id: reference_run_id} for one segment of a checked index, derived by rule and cross-checked against
    each row's reference_run_id."""
    _require(isinstance(segment, str) and segment in ALL_SEGMENTS, "unknown E segment")
    _require(isinstance(index, dict), "the roster index is not an object")
    rows = []
    for run_id, item in index.items():
        _require(isinstance(item, tuple) and len(item) == 2 and isinstance(item[1], dict)
                 and item[1].get("run_id") == run_id, "malformed roster index")
        if item[0] == segment:
            _check_plan_row(item[1])
            rows.append(item[1])
    pairs = _derive_pairs(segment, rows)
    for low, ref in pairs.items():
        _require(index[low][1]["reference_run_id"] == ref, "a low-end row names another reference than the derived one")
    return pairs


def roster_sha256(plan, segment):
    """sha256(canonical(rows of the segment sorted by run_id)): independent of row order, bound to the run ids. Call it on
    a plan that check_plan_roster accepted."""
    try:
        rows = plan["segments"][segment]["rows"]
        _require(isinstance(rows, list) and all(isinstance(row, dict) and isinstance(row.get("run_id"), str)
                                                for row in rows), "segment rows malformed")
        ordered = sorted(rows, key=lambda row: row["run_id"])
        _require(len({row["run_id"] for row in rows}) == len(rows), "duplicate run_id")
        return digest(canonical(ordered))
    except RosterError:
        raise
    except (KeyError, TypeError, ValueError) as exc:
        raise RosterError("cannot hash the segment roster: %s" % exc) from exc


def match_identity(segment, fields):
    """The registered row of `segment` whose identity_key and role equal `fields` {q, head, learning_rate, seed,
    updates, role}. For non-E-det segments U is the row's updates (must be in ALLOWED_U); E-det rows do not depend on
    U. Used by e_attempt_schema_v1 to bind an attempt identity to the roster."""
    _require(isinstance(segment, str) and segment in ALL_SEGMENTS, "unknown E segment")
    _require(isinstance(fields, dict), "identity fields are not an object")
    key = identity_key(fields)
    U = ALLOWED_U[0] if segment in EDET_SEGMENTS else check_u(fields.get("updates"))
    matches = [row for row in expected_rows(SEGMENT_BRANCH[segment], segment, U)
               if identity_key(row) == key and row["role"] == fields["role"]]
    _require(len(matches) == 1, "the identity is not a registered row of segment %s" % segment)
    return dict(matches[0])


def readings_of(branch, segment, U):
    """[(identity_key, role, reading_id)] for the rows of a segment that rest on a decision-17 reading."""
    return [(identity_key(row), row["role"], row["reading"]) for row in expected_rows(branch, segment, U)
            if row["reading"] is not None]


def joint_identity_record_required(segment, role):
    """Hook for the pending user matter "joint identity under Q" (DD5 D2; decision 15): True for Q2a/Q2b joint rows,
    which entry v2 must refuse unless a pinned user decision record exists. Decides nothing itself."""
    _require(isinstance(segment, str) and isinstance(role, str), "segment and role must be strings")
    return (segment, role) in JOINT_IDENTITY_GATED


def check_edet_batch(roles, max_parallel, *, pair_parallel_authorized):
    """E-det batch composition (conflicts C16/C18): {edet_pair_a, edet_pair_b} at max_parallel 2, admitted only with
    an explicit authorization of two-way parallelism (pending user matter; MAX_PARALLEL_RUNS=1 otherwise), or
    {edet_solo} alone at max_parallel 1. Returns "pair" or "solo"; refuses everything else."""
    _require(isinstance(roles, (list, tuple)) and all(isinstance(role, str) for role in roles),
             "E-det batch roles malformed")
    _require(_is_int(max_parallel), "max_parallel is not an int")
    _require(type(pair_parallel_authorized) is bool, "pair_parallel_authorized is not a bool")
    got = sorted(roles)
    if got == sorted(EDET_PAIR):
        _require(max_parallel == 2, "the E-det pair runs at max_parallel 2")
        _require(pair_parallel_authorized is True,
                 "the E-det pair needs an explicit two-way parallel authorization (pending user matter)")
        return "pair"
    _require(got == ["edet_solo"] and max_parallel == 1,
             "an E-det batch is the pair at max_parallel 2 or the solo run alone at max_parallel 1")
    return "solo"


def edet_batch_ok(roles, max_parallel, *, pair_parallel_authorized):
    try:
        check_edet_batch(roles, max_parallel, pair_parallel_authorized=pair_parallel_authorized)
    except RosterError:
        return False
    return True


def check_d6_order(rows):
    """DD5 D6 batch order (optional stage check): learning rate high to low, the two main heads of the same (q, lr,
    seed, horizon, role) adjacent, joint rows last. `rows` are plan rows in batch order."""
    _require(isinstance(rows, (list, tuple)), "batch rows are not a list")
    for row in rows:
        identity_key(row)
    seen_joint, last_lr = False, None
    groups = {}
    position = 0
    for row in rows:
        if row["role"] == "joint":
            seen_joint = True
            continue
        _require(not seen_joint, "joint rows go last (DD5 D6)")
        _require(last_lr is None or row["learning_rate"] <= last_lr, "learning rates go from high to low (DD5 D6)")
        last_lr = row["learning_rate"]
        group = (row["q"], row["learning_rate"], row["seed"], row["updates"], row["role"])
        groups.setdefault(group, []).append(position)
        position += 1
    for group, positions in groups.items():
        if group[4] in EDET_ROLES:
            continue
        _require(len(positions) <= 2, "a (q, lr, seed, horizon, role) group has more than the two main heads")
        if len(positions) == 2:
            _require(positions[1] == positions[0] + 1, "the two heads of the same seed are adjacent (DD5 D6)")
    return True


# ---------------------------------------------------------------------------------------------------------------
# Amendment v6.1 pre-U calibration roster (separate from E).

def calibration_rows():
    """The six registered calibration rows (no run ids): q full, both main heads, seeds 1001-1003, lr 3e-4, qk_rms,
    38,400 updates, V0 every 1,920, role u_calibration_2h."""
    return [{"q": CALIBRATION_Q, "head": head, "learning_rate": CALIBRATION_LR, "seed": seed,
             "attention": CALIBRATION_ATTENTION, "updates": CALIBRATION_UPDATES, "interval": CALIBRATION_INTERVAL,
             "role": CALIBRATION_ROLE} for head in MAIN_HEADS for seed in SEEDS]


def calibration_identity_key(row):
    """(q, head, learning_rate, seed, updates, role) of a calibration row, with strict types and the registered values.
    Role-qualified, so it can never equal an E identity_key."""
    _require(isinstance(row, dict), "a calibration row is not an object")
    q, head, lr = row.get("q"), row.get("head"), row.get("learning_rate")
    seed, updates, role = row.get("seed"), row.get("updates"), row.get("role")
    _require(isinstance(q, str) and q == CALIBRATION_Q, "calibration q is not full")
    _require(isinstance(head, str) and head in MAIN_HEADS, "calibration head is not a main head")
    _require(_is_lr(lr) and lr == CALIBRATION_LR, "calibration learning_rate is not 3e-4")
    _require(_is_int(seed) and seed in SEEDS, "calibration seed is not a registered int seed")
    _require(_is_int(updates) and updates == CALIBRATION_UPDATES, "calibration updates is not 38,400")
    _require(isinstance(role, str) and role == CALIBRATION_ROLE, "calibration role differs")
    return (q, head, lr, seed, updates, role)


def check_calibration_rows(rows):
    """The calibration plan's rows must equal the six registered rows exactly (keys, types, values, multiplicity).
    Returns {run_id: row_copy}."""
    _require(isinstance(rows, list), "calibration rows are not a list")
    index = {}
    have = []
    for row in rows:
        _require(isinstance(row, dict) and set(row) == CALIBRATION_ROW_KEYS,
                 "calibration row keys differ from %s" % sorted(CALIBRATION_ROW_KEYS))
        run_id = row["run_id"]
        _require(isinstance(run_id, str) and RUN_ID_RE.fullmatch(run_id) is not None,
                 "run_id must match ^[a-z0-9_]{1,24}$")
        _require(run_id not in index, "duplicate calibration run_id")
        key = calibration_identity_key(row)
        _require(isinstance(row["attention"], str) and row["attention"] == CALIBRATION_ATTENTION,
                 "calibration attention is not qk_rms")
        _require(_is_int(row["interval"]) and row["interval"] == CALIBRATION_INTERVAL,
                 "calibration V0 interval is not 1,920")
        index[run_id] = dict(row)
        have.append(key)
    want = sorted(calibration_identity_key(row) for row in calibration_rows())
    _require(sorted(have) == want, "calibration rows differ from the six registered rows")
    return index


def check_calibration_subset(index, run_ids):
    """A separately approved calibration batch: a non-empty list of distinct run ids of the checked calibration index."""
    _require(isinstance(index, dict) and isinstance(run_ids, (list, tuple)) and run_ids,
             "a calibration batch names at least one run")
    _require(all(isinstance(run_id, str) and run_id in index for run_id in run_ids),
             "a calibration batch names a run outside the calibration roster")
    _require(len(set(run_ids)) == len(run_ids), "a calibration batch names a run twice")
    return list(run_ids)


# ---------------------------------------------------------------------------------------------------------------

def _self_check():
    """Import-time consistency of the constants (fails closed; never stripped like assert)."""
    for branch, segments in SEGMENTS.items():
        for U in ALLOWED_U:
            by_segment = {}
            for segment in segments:
                rows = expected_rows(branch, segment, U)
                _require(len(rows) == EXPECTED_COUNTS[segment], "roster count differs: " + segment)
                counts = {}
                for row in rows:
                    counts[row["role"]] = counts.get(row["role"], 0) + 1
                    _require(row["learning_rate"] in GRIDS[segment]["joint" if row["head"] == J else "main"],
                             "a roster lr is outside its grid: " + segment)
                    _require(row["reading"] is None or row["reading"] in READINGS, "unknown reading id")
                _require(counts == EXPECTED_ROLE_COUNTS[segment], "roster role counts differ: " + segment)
                keys = [identity_key(row) for row in rows]
                _require(len(set(keys)) == len(keys), "duplicate identity in segment " + segment)
                by_segment[segment] = rows
            for path in PATHS[branch]:
                keys = [identity_key(row) for segment in path for row in by_segment[segment]]
                _require(len(set(keys)) == len(keys), "duplicate identity in path %s" % (path,))
    _require(set(SEGMENT_LOCK) <= set(SEGMENTS["Q"]), "lock-gated segments are Q segments")
    for decision, entry in LOCK_DECISIONS.items():
        _require(all(SEGMENT_LOCK.get(segment) == decision for segment in entry["stage2_segments"]),
                 "lock decision and stage-2 segments differ")
    _require(CALIBRATION_SEGMENT not in SEGMENT_BRANCH and CALIBRATION_ROLE not in ROLES
             and all(CALIBRATION_SEGMENT not in path for paths in PATHS.values() for path in paths),
             "the calibration roster leaked into E")
    _require(CALIBRATION_INTERVAL * CALIBRATION_EVALUATIONS == CALIBRATION_UPDATES
             and CALIBRATION_UPDATES // 5 == CALIBRATION_ALARM_AFTER, "calibration schedule constants differ")
    _require(len(calibration_rows()) == 6 and len({calibration_identity_key(row) for row in calibration_rows()}) == 6,
             "the calibration roster is not six distinct rows")


_self_check()
