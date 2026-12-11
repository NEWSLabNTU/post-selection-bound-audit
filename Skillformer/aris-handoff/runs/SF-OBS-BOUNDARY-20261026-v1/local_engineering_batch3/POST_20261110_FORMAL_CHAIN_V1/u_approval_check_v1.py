# -*- coding: utf-8 -*-
"""Check a batch-E plan's U against its approval sources (FORMAL_GRID_CHAIN_DESIGN_V5 section 2.1;
DELEGATED_DECISIONS_V5 D3, "Entry and the approval source of U"). Pure function, no I/O beyond the caller's bytes.

Inputs (all bytes, so the SHA of exactly what was checked is recorded):
- `u_raw`: the `compute_u_v2` output (schema `skillformer_u_rule_application_v2`);
- `confirmation_raw`: the user's confirmation of U and scale, a JSON object with
  `user_words_verbatim` (non-empty string), `confirmed_at_local` (string), `u_max` (int, the stage-2 budget's U cap),
  `U` (int) and `compute_u_sha256` (the SHA-256 of `u_raw`);
- `rulings_raw`: only on the pending path, the user's rulings, a JSON object with `user_words_verbatim`,
  `compute_u_sha256` and `rulings`: {t_k as a decimal string: "QUALIFIES" or "DOES_NOT_QUALIFY"} covering exactly the
  listed `undefined_t_k_pending_ruling`;
- `plan_u`: the U written in the E plan.

Paths, by `compute_u_v2` status:
- COMPUTED_PENDING_STAGE2_BUDGET: U must be the smallest qualifying t_k not above u_max (registered text: "U is the
  smallest qualifying t_k within the stage-2 budget"). No qualifying t_k within the budget is a refusal.
- PENDING_RULING_ON_UNDEFINED_RATIO: every pending t_k needs a ruling; the qualifying set is recomputed with them and
  the normal path then applies. A missing, extra or unknown ruling is a refusal.
- U_UNDETERMINED: always a refusal ("if no t_k qualifies, U is undetermined"); only a preregistration amendment,
  decided by the user, can change that, and no ruling here substitutes for it.
In every path the confirmation's U and the plan's U must equal the computed U, and every record must name the SHA of
the `compute_u_v2` output it rests on. Returns the approved U and the evidence; raises UApprovalError otherwise.
"""
from __future__ import annotations

import hashlib
import json

CANDIDATES = (3840, 7680, 11520, 15360, 19200)
SCHEMA = "skillformer_u_rule_application_v2"
RULINGS = ("QUALIFIES", "DOES_NOT_QUALIFY")


class UApprovalError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise UApprovalError(message)


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _object(raw, label):
    require(isinstance(raw, bytes) and raw, label + " missing")
    value = json.loads(raw)
    require(isinstance(value, dict), label + " is not a JSON object")
    return value


def _int_list(value, label):
    require(isinstance(value, list) and all(type(t) is int and t in CANDIDATES for t in value)
            and value == sorted(set(value)), label + " is not an ordered list of registered candidates")
    return value


def check_u_approval(u_raw, confirmation_raw, plan_u, rulings_raw=None):
    u = _object(u_raw, "compute_u output")
    u_sha = _sha(u_raw)
    status = u.get("status")
    require(u.get("schema") == SCHEMA and u.get("final_U") is None, "not a compute_u_v2 output")
    qualifying = _int_list(u.get("qualifying_t_k"), "qualifying_t_k")
    undefined = _int_list(u.get("undefined_t_k_pending_ruling"), "undefined_t_k_pending_ruling")
    require(not set(qualifying) & set(undefined), "a candidate is both qualifying and pending")
    smallest = qualifying[0] if qualifying else None
    require(u.get("smallest_qualifying_t_k_without_budget") == smallest, "smallest qualifying candidate differs")
    expected_status = ("PENDING_RULING_ON_UNDEFINED_RATIO" if undefined and (smallest is None or undefined[0] < smallest)
                       else "COMPUTED_PENDING_STAGE2_BUDGET" if qualifying else "U_UNDETERMINED")
    require(status == expected_status, "compute_u status does not follow from its own lists")
    if status == "U_UNDETERMINED":
        raise UApprovalError("U is undetermined under the registered rule; batch E cannot start (a preregistration "
                             "amendment is the user's decision)")
    confirmation = _object(confirmation_raw, "user confirmation")
    require(isinstance(confirmation.get("user_words_verbatim"), str) and confirmation["user_words_verbatim"].strip()
            and isinstance(confirmation.get("confirmed_at_local"), str) and confirmation["confirmed_at_local"]
            and confirmation.get("compute_u_sha256") == u_sha
            and type(confirmation.get("u_max")) is int and confirmation["u_max"] > 0
            and type(confirmation.get("U")) is int, "user confirmation of U and scale differs")
    rulings_sha = None
    if status == "PENDING_RULING_ON_UNDEFINED_RATIO":
        rulings = _object(rulings_raw, "user rulings")
        table = rulings.get("rulings")
        require(isinstance(rulings.get("user_words_verbatim"), str) and rulings["user_words_verbatim"].strip()
                and rulings.get("compute_u_sha256") == u_sha and isinstance(table, dict)
                and set(table) == {str(t) for t in undefined} and all(v in RULINGS for v in table.values()),
                "a ruling is missing, extra or unknown")
        qualifying = sorted(set(qualifying) | {t for t in undefined if table[str(t)] == "QUALIFIES"})
        rulings_sha = _sha(rulings_raw)
    else:
        require(rulings_raw is None, "rulings given on a path that has none")
    within = [t for t in qualifying if t <= confirmation["u_max"]]
    require(within, "no qualifying t_k within the stage-2 budget; batch E cannot start")
    approved = within[0]
    require(confirmation["U"] == approved, "the confirmed U is not the smallest qualifying t_k within the budget")
    require(type(plan_u) is int and plan_u == approved, "the plan's U differs from the approved U")
    return {"U": approved, "path": status, "compute_u_sha256": u_sha, "confirmation_sha256": _sha(confirmation_raw),
            "rulings_sha256": rulings_sha, "qualifying_used": qualifying, "u_max": confirmation["u_max"]}
