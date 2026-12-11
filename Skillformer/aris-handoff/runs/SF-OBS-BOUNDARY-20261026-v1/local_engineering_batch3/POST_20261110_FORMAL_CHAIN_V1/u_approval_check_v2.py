# -*- coding: utf-8 -*-
"""Check a batch-E plan's U against its approval sources, version 2 (package 1 round 2, 2026-11-13).

Governing rules
- Amendment v6.1 (AMENDMENT_REQUEST.md, user-decided 2026-11-13T13:51:50Z "Adopt, U_max 38,400"; Codex method review
  PASS, CODEX_REVIEW_ATTEMPT7): U is set by the complete-schedule doubling test. Selectable U: 19,200 or 38,400. For
  each main head h and seed s, g_hs = (m_hs(19,200) - m_hs(38,400)) / m_hs(19,200), m = the lowest V0 ADE over the 20
  scheduled evaluations; G_h = the median over the three seeds. U = 19,200 iff G_raw < 0.01 and G_out < 0.01 (strict);
  otherwise U = 38,400 ("U_max; plateau not demonstrated"). A stop of the calibration gives no U.
- Amendment v5 section 5.3 as modified by v6.1: the H arm comes only through the reviewed handoff paths; the 2H arm
  from the pre-U calibration batch's accepted evidence; U is computed by the new U tool (compute_u_v4). compute_u_v2
  output is a reference record only and never an approval source.
- DD5 D3: U and scale need the user's confirmation; batch E starts only after the approved U.

What changed against u_approval_check_v1 (68730e6e...; kept as the reviewed BLOCK record) and what it closes
- Codex P1 round 1 finding 1(a): v1 returned U but dropped selected_candidate, so a U from one branch could authorize a
  plan of the other. v2 requires `plan_branch` and returns selected_candidate; the U output, the user confirmation and
  the plan must all name the same candidate, and the plan's U must equal the approved U.
- Source rule: only schema skillformer_u_rule_application_v4 is accepted. v2 outputs are refused (reference only,
  amendment v5 section 5.3) and v3 outputs are refused (their only lawful status for this contract is U_UNDETERMINED,
  which cannot authorize E).
- The decision is RECOMPUTED here from the per-seed minima in the output (I-BIND): g, G, status and U must equal the
  recomputation; a field that disagrees is refused, never trusted.
- The amendment text is bound: the caller passes the amendment v6.1 excerpt bytes, whose SHA-256 must equal the one
  the output names.
- The U tool is pinned: COMPUTE_U_V4_SHA256 must equal the output's tool SHA. Frozen 2026-11-14 at the reviewed
  compute_u_v4 (CODEX_REVIEW_ATTEMPT11 PASS, 870acd65...); the placeholder value is still refused (fail closed).
- Strict, canonical inputs (conflict C13): every input (the U output and the user confirmation record, both written
  by our tools) must be canonical bytes (e_attempt_schema_v1.strict_loads); duplicate keys, NaN or Infinity are
  refused.

v4 output contract (frozen here; compute_u_v4 must emit exactly it)
{schema, status in {U_SELECTED_H, U_SELECTED_UMAX, STOPPED_REPORT}, selected_candidate "Q", U 19200|38400|null,
 U_max 38400, rule "amendment v6.1", per_seed {head: {"1001"|"1002"|"1003": {m_H, m_2H, g}}}, per_head_G {head: G},
 h_arm {run_id: pins}, calibration_arm {run_id: pins}, amendment_excerpt {path, sha256}, tool {compute_u_v4_sha256}}.
User confirmation record: {user_words_verbatim, confirmed_at_utc, compute_u_sha256, selected_candidate, U}.
"""
from __future__ import annotations

import hashlib
import math
import re

import e_attempt_schema_v1 as sch
from formal_data_boundary_v3 import BoundaryError, canonical

SCHEMA_V4 = "skillformer_u_rule_application_v4"
REFUSED_SCHEMAS = {"skillformer_u_rule_application_v2": "compute_u_v2 output is a reference record only (amendment "
                                                         "v5 section 5.3); it is never an approval source",
                   "skillformer_u_rule_application_v3": "compute_u_v3 output (U_UNDETERMINED under the registered "
                                                         "rule) cannot authorize batch E; amendment v6.1 applies"}
COMPUTE_U_V4_SHA256 = "870acd65aa98752813c3b0b0550e2e93f95e7a08c201da53f3fd276d11a24e83"
STATUSES = ("U_SELECTED_H", "U_SELECTED_UMAX", "STOPPED_REPORT")
H, U_MAX, THRESHOLD = 19200, 38400, 0.01
HEADS = ("raw_waypoint", "output_only_frozen_D")
SEEDS = ("1001", "1002", "1003")
RULE = "amendment v6.1"
CANDIDATE = "Q"
OUTPUT_KEYS = frozenset({"schema", "status", "selected_candidate", "U", "U_max", "rule", "per_seed", "per_head_G",
                         "h_arm", "calibration_arm", "amendment_excerpt", "tool"})
CONFIRMATION_KEYS = frozenset({"user_words_verbatim", "confirmed_at_utc", "compute_u_sha256", "selected_candidate",
                               "U"})
SHA_RE = re.compile(r"[0-9a-f]{64}")
UTC_RE = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|\+00:00)")


class UApprovalError(BoundaryError):
    pass


def _require(ok, message):
    if not ok:
        raise UApprovalError(message)


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _load(raw, label, *, canonical_bytes):
    _require(isinstance(raw, (bytes, bytearray)) and raw, label + " missing")
    try:
        value = sch.strict_loads(bytes(raw))
    except BoundaryError as exc:
        raise UApprovalError("%s is not strict JSON: %s" % (label, exc)) from exc
    _require(isinstance(value, dict), label + " is not a JSON object")
    if canonical_bytes:
        _require(canonical(value) == bytes(raw), label + " is not canonical bytes")
    return value


def _positive(value):
    return type(value) is float and math.isfinite(value) and value > 0.0


def recompute(per_seed):
    """(per-seed g, per-head G, status, U) from the per-seed minima, exactly as amendment v6.1 item 5."""
    _require(isinstance(per_seed, dict) and set(per_seed) == set(HEADS), "per_seed heads differ")
    g_table, G = {}, {}
    for head in HEADS:
        seeds = per_seed[head]
        _require(isinstance(seeds, dict) and set(seeds) == set(SEEDS), "per_seed seeds differ for " + head)
        g_table[head] = {}
        for seed in SEEDS:
            row = seeds[seed]
            _require(isinstance(row, dict) and set(row) == {"m_H", "m_2H", "g"}, "per_seed row keys differ")
            m_h, m_2h = row["m_H"], row["m_2H"]
            _require(_positive(m_h) and type(m_2h) is float and math.isfinite(m_2h) and m_2h >= 0.0,
                     "a per-seed minimum is not a finite float (m(19,200) must be positive)")
            g_table[head][seed] = (m_h - m_2h) / m_h
        G[head] = sorted(g_table[head].values())[1]
    selected_h = all(G[head] < THRESHOLD for head in HEADS)
    return g_table, G, ("U_SELECTED_H" if selected_h else "U_SELECTED_UMAX"), (H if selected_h else U_MAX)


def check_u_approval(u_raw, confirmation_raw, plan_branch, plan_u, amendment_excerpt_raw):
    """Returns {selected_candidate, U, path, compute_u_sha256, confirmation_sha256, amendment_excerpt_sha256,
    per_head_G}; raises UApprovalError otherwise."""
    _require(COMPUTE_U_V4_SHA256 != "PIN_AFTER_FREEZE" and SHA_RE.fullmatch(COMPUTE_U_V4_SHA256) is not None,
             "the U tool compute_u_v4 is not frozen yet; no U can be approved")
    u = _load(u_raw, "U output", canonical_bytes=True)
    schema = u.get("schema")
    _require(schema not in REFUSED_SCHEMAS, REFUSED_SCHEMAS.get(schema, ""))
    _require(set(u) == OUTPUT_KEYS and schema == SCHEMA_V4, "not a compute_u_v4 output")
    _require(u["status"] in STATUSES, "unknown U status")
    _require(u["status"] != "STOPPED_REPORT" and u["U"] is not None,
             "the calibration stopped without a U; batch E cannot start (the user decides)")
    _require(u["rule"] == RULE and u["U_max"] == U_MAX and type(u["U_max"]) is int, "the U rule or U_max differs")
    _require(u["selected_candidate"] == CANDIDATE, "the U output does not name candidate Q")
    tool = u["tool"]
    _require(isinstance(tool, dict) and set(tool) == {"compute_u_v4_sha256"}
             and tool["compute_u_v4_sha256"] == COMPUTE_U_V4_SHA256, "the U output was not produced by the frozen U tool")
    excerpt = u["amendment_excerpt"]
    _require(isinstance(amendment_excerpt_raw, (bytes, bytearray)) and amendment_excerpt_raw
             and isinstance(excerpt, dict) and set(excerpt) == {"path", "sha256"}
             and excerpt["sha256"] == _sha(bytes(amendment_excerpt_raw)),
             "the U output does not bind the amendment v6.1 text given here")
    for arm in ("h_arm", "calibration_arm"):
        pins = u[arm]
        _require(isinstance(pins, dict) and len(pins) == 6, arm + " does not name six runs")
    g_table, G, status, U = recompute(u["per_seed"])
    for head in HEADS:
        for seed in SEEDS:
            _require(u["per_seed"][head][seed]["g"] == g_table[head][seed], "a recorded g differs from its recomputation")
    _require(isinstance(u["per_head_G"], dict) and set(u["per_head_G"]) == set(HEADS)
             and all(u["per_head_G"][head] == G[head] for head in HEADS), "a recorded G differs from its recomputation")
    _require(u["status"] == status and u["U"] == U and type(u["U"]) is int,
             "the U status or value differs from amendment v6.1 item 5 recomputed")
    u_sha = _sha(bytes(u_raw))
    confirmation = _load(confirmation_raw, "user confirmation", canonical_bytes=True)
    _require(set(confirmation) == CONFIRMATION_KEYS, "user confirmation keys differ")
    _require(isinstance(confirmation["user_words_verbatim"], str) and confirmation["user_words_verbatim"].strip(),
             "the confirmation carries no verbatim user words")
    _require(isinstance(confirmation["confirmed_at_utc"], str) and UTC_RE.fullmatch(confirmation["confirmed_at_utc"]),
             "the confirmation carries no UTC time")
    _require(confirmation["compute_u_sha256"] == u_sha, "the confirmation names another U output")
    _require(confirmation["selected_candidate"] == CANDIDATE and confirmation["U"] == U
             and type(confirmation["U"]) is int, "the confirmed candidate or U differs from the U output")
    _require(isinstance(plan_branch, str) and plan_branch == CANDIDATE, "the plan branch is not the selected candidate")
    _require(type(plan_u) is int and plan_u == U, "the plan's U differs from the approved U")
    return {"selected_candidate": CANDIDATE, "U": U, "path": status, "compute_u_sha256": u_sha,
            "confirmation_sha256": _sha(bytes(confirmation_raw)),
            "amendment_excerpt_sha256": excerpt["sha256"], "per_head_G": dict(G)}
