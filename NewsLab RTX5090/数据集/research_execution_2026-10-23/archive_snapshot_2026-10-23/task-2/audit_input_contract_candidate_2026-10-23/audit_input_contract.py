"""Thin audit-input contract for the existing aggregation candidate.

CANDIDATE_NOT_INTEGRATED.  This module validates population evidence and then
calls the existing ``aggregate_window_rows`` implementation.  It does not
implement aggregation, inference, or selector logic.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path


CANDIDATE_PATH = Path(
    r"D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py"
)
_SPEC = importlib.util.spec_from_file_location("audit_real_stat_inference", CANDIDATE_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"cannot import aggregation candidate: {CANDIDATE_PATH}")
_AGGREGATION = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _AGGREGATION
_SPEC.loader.exec_module(_AGGREGATION)

SEEDS = tuple(_AGGREGATION.SEEDS)
SEED_COLUMNS = tuple(f"loss_policy_seed_{seed}" for seed in SEEDS)
STATE_COLUMNS = tuple(f"action_state_seed_{seed}" for seed in SEEDS)
RESULT_REQUIRED = {
    "policy_id", "model", "city", "vehicle_day", "recording_id", "window_id",
    "seed_ids", "loss_s0", "loss_bstar", *SEED_COLUMNS, *STATE_COLUMNS,
}
INVENTORY_REQUIRED = {
    "model", "city", "vehicle_day", "recording_id", "window_id",
    "supervised_eligible", "legal_action_count",
}
DAY_REQUIRED = {"model", "city", "vehicle_day"}


class ContractError(ValueError):
    """Input contradicts the explicit audit contract."""


def _bool(value, field):
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.strip().lower() in {"true", "false"}:
        return value.strip().lower() == "true"
    raise ContractError(f"{field} must be an explicit boolean")


def _require_fields(row, required, kind):
    missing = required - set(row)
    if missing:
        raise ContractError(f"{kind} missing fields: {sorted(missing)}")


def _day_key(row):
    return (str(row["model"]).lower(), str(row["city"]), str(row["vehicle_day"]))


def _window_key(row):
    return (
        str(row["model"]).lower(), str(row["city"]), str(row["vehicle_day"]),
        str(row["recording_id"]), str(row["window_id"]),
    )


def audit_and_aggregate(*, policy_roster, day_roster, window_inventory, result_rows, inventory_complete):
    """Validate an external census and align existing aggregation to its days.

    ``inventory_complete`` is evidence supplied by the caller, not inferred
    from result absence.  False yields UNKNOWN/INCOMPLETE and never NA.
    """

    policies = [str(value) for value in policy_roster]
    if not policies or len(set(policies)) != len(policies) or any(not value for value in policies):
        raise ContractError("policy_roster must contain unique nonempty identities")

    days = {}
    for raw in day_roster:
        _require_fields(raw, DAY_REQUIRED, "day roster row")
        key = _day_key(raw)
        if key in days:
            raise ContractError(f"duplicate day identity: {key}")
        days[key] = dict(raw)

    if not _bool(inventory_complete, "inventory_complete"):
        return {
            "schema": "audit-input-contract-candidate-v0.1",
            "status": "INCOMPLETE",
            "inventory_complete": False,
            "calendar": [
                {"model": k[0], "city": k[1], "vehicle_day": k[2],
                 "status": "UNKNOWN_INCOMPLETE_INVENTORY"}
                for k in sorted(days)
            ],
            "aggregated": [],
            "window_audit": [],
        }

    inventory = {}
    eligible_by_day = {key: [] for key in days}
    for raw in window_inventory:
        _require_fields(raw, INVENTORY_REQUIRED, "inventory row")
        day_key = _day_key(raw)
        if day_key not in days:
            raise ContractError(f"inventory row has unknown day identity: {day_key}")
        key = _window_key(raw)
        if key in inventory:
            raise ContractError(f"duplicate window identity: {key}")
        eligible = _bool(raw["supervised_eligible"], "supervised_eligible")
        count = raw["legal_action_count"]
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ContractError(f"legal_action_count must be a nonnegative integer for {key}")
        item = dict(raw)
        item["model"] = key[0]
        item["supervised_eligible"] = eligible
        inventory[key] = item
        if eligible:
            eligible_by_day[day_key].append(key)

    results = {}
    baseline_by_window = {}
    for raw in result_rows:
        _require_fields(raw, RESULT_REQUIRED, "result row")
        policy = str(raw["policy_id"])
        if policy not in policies:
            raise ContractError(f"result row has unknown policy identity: {policy!r}")
        window_key = _window_key(raw)
        key = (policy, *window_key)
        if key in results:
            raise ContractError(f"duplicate result identity: {key}")
        if window_key not in inventory:
            raise ContractError(f"result row has unknown window identity: {window_key}")
        if not inventory[window_key]["supervised_eligible"]:
            raise ContractError(f"ineligible window must not have a result row: {key}")
        supplied_seed_columns = {name for name in raw if name.startswith("loss_policy_seed_")}
        if supplied_seed_columns != set(SEED_COLUMNS):
            raise ContractError(
                f"seed columns do not exactly match registered seeds for {key}: "
                f"{sorted(supplied_seed_columns)}"
            )
        try:
            supplied_seed_ids = tuple(int(value) for value in raw["seed_ids"])
        except (TypeError, ValueError) as exc:
            raise ContractError(f"seed_ids must be the explicit registered sequence for {key}") from exc
        if supplied_seed_ids != SEEDS or len(set(supplied_seed_ids)) != len(SEEDS):
            raise ContractError(f"seed_ids do not exactly match registered unique seeds for {key}")
        values = [raw["loss_s0"], raw["loss_bstar"], *(raw[name] for name in SEED_COLUMNS)]
        try:
            numeric = [float(value) for value in values]
        except (TypeError, ValueError) as exc:
            raise ContractError(f"non-numeric loss for {key}") from exc
        if not all(math.isfinite(value) for value in numeric):
            raise ContractError(f"non-finite loss for {key}")
        if any(value < 0 for value in numeric):
            raise ContractError(f"negative ADE loss for {key}")
        states = tuple(str(raw[name]) for name in STATE_COLUMNS)
        legal_count = inventory[window_key]["legal_action_count"]
        allowed_states = {"structural_noop"} if legal_count == 0 else {"action", "voluntary_abstain"}
        if any(state not in allowed_states for state in states):
            raise ContractError(
                f"per-seed action states contradict legal_action_count for {key}; "
                f"expected {sorted(allowed_states)}"
            )
        if legal_count == 0 and len(set(numeric)) != 1:
            raise ContractError(f"structural no-op must encode identical finite losses for {key}")
        for state, policy_loss in zip(states, numeric[2:]):
            if state == "voluntary_abstain" and policy_loss != numeric[0]:
                raise ContractError(f"voluntary abstain seed loss must equal S0 for {key}")
        prior_baseline = baseline_by_window.setdefault(window_key, numeric[0])
        if prior_baseline != numeric[0]:
            raise ContractError(f"S0 baseline differs across policies for window {window_key}")
        results[key] = dict(raw)

    eligible_windows = {key for keys in eligible_by_day.values() for key in keys}
    expected_results = {(policy, *key) for policy in policies for key in eligible_windows}
    missing_results = sorted(expected_results - set(results))
    if missing_results:
        raise ContractError(f"eligible census windows missing result rows: {missing_results}")

    candidate_rows = {policy: [] for policy in policies}
    window_audit = []
    for key in sorted(expected_results):
        policy, model, city, vehicle_day, recording_id, window_id = key
        window_key = (model, city, vehicle_day, recording_id, window_id)
        meta = inventory[window_key]
        result = results[key]
        candidate = {
            "model": meta["model"], "city": meta["city"],
            "vehicle_day": meta["vehicle_day"], "recording_id": meta["recording_id"],
            # The underlying candidate deduplicates only (model, window_id).
            # Encode the audited composite identity to prevent local window-id
            # collisions across recordings without changing aggregation math.
            "window_id": json.dumps(list(window_key), ensure_ascii=False, separators=(",", ":")),
            "eligible": "true",
            "loss_s0": result["loss_s0"], "loss_bstar": result["loss_bstar"],
            **{name: result[name] for name in SEED_COLUMNS},
        }
        candidate_rows[policy].append(candidate)
        audit = {
            "policy_id": policy, "model": model, "city": city,
            "vehicle_day": vehicle_day, "recording_id": recording_id,
            "window_id": window_id, "status": "VALIDATED_ENCODING",
        }
        states = {str(seed): result[name] for seed, name in zip(SEEDS, STATE_COLUMNS)}
        audit["per_seed_action_state"] = states
        if meta["legal_action_count"] == 0:
            audit.update(structural_noop_h=0.0, structural_noop_u=0.0)
        elif all(state == "voluntary_abstain" for state in states.values()):
            audit.update(policy_abstain_u=0.0, headroom_constraint="UNCONSTRAINED_CAN_BE_POSITIVE")
        window_audit.append(audit)

    aggregated = []
    aggregated_days = set()
    for policy in policies:
        rows = _AGGREGATION.aggregate_window_rows(candidate_rows[policy])
        for row in rows:
            item = {"policy_id": policy, **row}
            aggregated.append(item)
            aggregated_days.add((policy, row["model"], row["city"], row["vehicle_day"]))
    calendar = []
    for key in sorted(days):
        has_eligible = bool(eligible_by_day[key])
        if has_eligible:
            missing_policies = [policy for policy in policies if (policy, *key) not in aggregated_days]
            if missing_policies:
                raise ContractError(f"candidate aggregation omitted policies {missing_policies} for eligible day: {key}")
        calendar.append({
            "model": key[0], "city": key[1], "vehicle_day": key[2],
            "status": "OBSERVED" if has_eligible else "NA_NO_ELIGIBLE_WINDOWS",
            "eligible_window_count": len(eligible_by_day[key]),
        })

    return {
        "schema": "audit-input-contract-candidate-v0.1",
        "status": "COMPLETE",
        "inventory_complete": True,
        "calendar": calendar,
        "aggregated": aggregated,
        "window_audit": window_audit,
    }

