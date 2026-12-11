"""Align supplied oracle headroom and policy utility on one audited population.

CANDIDATE_NOT_INTEGRATED.  H is supplied by an external post-hoc oracle record;
this module never derives H from policy results and performs no inference.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path


INPUT_CONTRACT_PATH = Path(
    r"D:\Codex\2026-10-22\task-2\audit_input_contract_candidate_2026-10-23\audit_input_contract.py"
)
_SPEC = importlib.util.spec_from_file_location("frozen_v02_audit_input_contract", INPUT_CONTRACT_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"cannot import input contract: {INPUT_CONTRACT_PATH}")
_INPUT = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _INPUT
_SPEC.loader.exec_module(_INPUT)

ContractError = _INPUT.ContractError
SEEDS = _INPUT.SEEDS
SEED_COLUMNS = _INPUT.SEED_COLUMNS

CONTEXT_FIELDS = {
    "model_name", "checkpoint_sha256", "K", "loss_definition",
    "action_set_version", "sample_census_version", "action_manifest_sha256",
}
ORACLE_FIELDS = {
    "model", "city", "vehicle_day", "recording_id", "window_id",
    "H", "loss_s0", "enumerated_action_count", "action_manifest_sha256",
}


def _require_context(context, label):
    missing = CONTEXT_FIELDS - set(context)
    if missing:
        raise ContractError(f"{label} context missing fields: {sorted(missing)}")
    if isinstance(context["K"], bool) or not isinstance(context["K"], int) or context["K"] <= 0:
        raise ContractError(f"{label} context K must be a positive integer")
    return {name: context[name] for name in sorted(CONTEXT_FIELDS)}


def _window_key(row):
    return (
        str(row["model"]).lower(), str(row["city"]), str(row["vehicle_day"]),
        str(row["recording_id"]), str(row["window_id"]),
    )


def _normalized_model(value):
    # Only case normalization is registered here.  No model aliases are
    # guessed; a future alias must be an explicit contract field/revision.
    return str(value).lower()


def align_headroom_and_policy(*, registered_context, oracle_context, policy_contexts,
                              policy_roster, day_roster, window_inventory,
                              policy_result_rows, oracle_rows, inventory_complete):
    """Return raw day-level H and U after exact context/population validation."""

    canonical_context = _require_context(registered_context, "registered")
    if _require_context(oracle_context, "oracle") != canonical_context:
        raise ContractError("oracle evaluation context does not exactly match registered context")
    policies = [str(value) for value in policy_roster]
    if set(policy_contexts) != set(policies):
        raise ContractError("policy context identities do not exactly match policy roster")
    for policy in policies:
        if _require_context(policy_contexts[policy], f"policy {policy}") != canonical_context:
            raise ContractError(f"policy {policy} evaluation context does not exactly match registered context")

    registered_model = _normalized_model(canonical_context["model_name"])
    for label, rows in (
        ("day roster", day_roster), ("window inventory", window_inventory),
        ("policy result", policy_result_rows), ("oracle", oracle_rows),
    ):
        for row in rows:
            if "model" not in row or _normalized_model(row["model"]) != registered_model:
                raise ContractError(f"{label} row model does not match registered model_name")

    policy_output = _INPUT.audit_and_aggregate(
        policy_roster=policies, day_roster=day_roster,
        window_inventory=window_inventory, result_rows=policy_result_rows,
        inventory_complete=inventory_complete,
    )
    if policy_output["status"] != "COMPLETE":
        return {
            "schema": "audit-headroom-alignment-candidate-v0.1",
            "status": "INCOMPLETE", "reason": "population inventory incomplete",
            "calendar": policy_output["calendar"], "day_h": [], "day_u": [],
        }

    inventory = {}
    eligible = set()
    for raw in window_inventory:
        key = _window_key(raw)
        inventory[key] = raw
        if _INPUT._bool(raw["supervised_eligible"], "supervised_eligible"):
            eligible.add(key)

    oracle = {}
    for raw in oracle_rows:
        missing = ORACLE_FIELDS - set(raw)
        if missing:
            raise ContractError(f"oracle row missing fields: {sorted(missing)}")
        key = _window_key(raw)
        if key in oracle:
            raise ContractError(f"duplicate oracle window: {key}")
        if key not in inventory or key not in eligible:
            raise ContractError(f"extra oracle row outside eligible census: {key}")
        try:
            h = float(raw["H"])
        except (TypeError, ValueError) as exc:
            raise ContractError(f"oracle H is non-numeric for {key}") from exc
        if not math.isfinite(h) or h < 0:
            raise ContractError(f"oracle H must be finite and nonnegative for {key}")
        try:
            oracle_j0 = float(raw["loss_s0"])
        except (TypeError, ValueError) as exc:
            raise ContractError(f"oracle loss_s0 is non-numeric for {key}") from exc
        if not math.isfinite(oracle_j0) or oracle_j0 < 0:
            raise ContractError(f"oracle loss_s0 must be finite and nonnegative for {key}")
        if h > oracle_j0:
            raise ContractError(f"oracle H exceeds its recorded S0 ADE for {key}")
        count = raw["enumerated_action_count"]
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ContractError(f"invalid oracle action count for {key}")
        if count != inventory[key]["legal_action_count"]:
            raise ContractError(f"oracle action count does not match census for {key}")
        if str(raw["action_manifest_sha256"]) != str(canonical_context["action_manifest_sha256"]):
            raise ContractError(f"oracle action manifest declaration mismatch for {key}")
        if count == 0 and h != 0:
            raise ContractError(f"structural no-op requires H=0 for {key}")
        oracle[key] = {"H": h, "loss_s0": oracle_j0}

    missing_oracle = sorted(eligible - set(oracle))
    if missing_oracle:
        raise ContractError(f"eligible census windows missing oracle rows: {missing_oracle}")

    policy_results = {
        (str(row["policy_id"]), *_window_key(row)): row for row in policy_result_rows
    }
    for policy in policies:
        for key in eligible:
            row = policy_results[(policy, *key)]
            s0 = float(row["loss_s0"])
            if s0 != oracle[key]["loss_s0"]:
                raise ContractError(f"oracle and policy S0 ADE differ for {(policy, *key)}")
            h = oracle[key]["H"]
            seed_u = [s0 - float(row[column]) for column in SEED_COLUMNS]
            if any(value > h for value in seed_u):
                raise ContractError(f"per-seed policy utility exceeds H for {(policy, *key)}")
            if math.fsum(seed_u) / len(seed_u) > h:
                raise ContractError(f"mean policy utility exceeds H for {(policy, *key)}")

    # Dedicated numeric carrier into the existing hierarchy: carrier_s0=H and
    # all carrier seed losses=0, hence D0=H.  These are NOT prediction losses
    # and are never mixed with real S0 metrics.  This avoids cancellation in
    # J0-(J0-H); the original supplied oracle records remain authoritative.
    h_rows = []
    for key in sorted(eligible):
        model, city, vehicle_day, recording_id, window_id = key
        h = oracle[key]["H"]
        h_rows.append({
            "model": model, "city": city, "vehicle_day": vehicle_day,
            "recording_id": recording_id,
            "window_id": json.dumps(list(key), ensure_ascii=False, separators=(",", ":")),
            "eligible": "true", "loss_s0": h, "loss_bstar": h,
            **{column: 0.0 for column in SEED_COLUMNS},
        })
    h_aggregated = _INPUT._AGGREGATION.aggregate_window_rows(h_rows)
    day_h = [
        {"model": row["model"], "city": row["city"],
         "vehicle_day": row["vehicle_day"], "H": row["D"]}
        for row in h_aggregated if row["comparison"] == "S0"
    ]
    day_u = [
        {"policy_id": row["policy_id"], "model": row["model"],
         "city": row["city"], "vehicle_day": row["vehicle_day"], "U": row["D"]}
        for row in policy_output["aggregated"] if row["comparison"] == "S0"
    ]
    return {
        "schema": "audit-headroom-alignment-candidate-v0.1",
        "status": "COMPLETE", "context": canonical_context,
        "calendar": policy_output["calendar"], "day_h": day_h, "day_u": day_u,
        "oracle_records": [dict(row) for row in oracle_rows],
        "h_aggregation_channel": "NUMERIC_CARRIER_H_MINUS_ZERO_NOT_PREDICTION_LOSS",
        "oracle_coverage": {
            "eligible_windows": len(eligible), "oracle_rows": len(oracle),
            "count_match_only_not_action_completeness_proof": True,
            "action_manifest_declaration_checked": True,
            "action_manifest_contents_verified": False,
        },
    }

