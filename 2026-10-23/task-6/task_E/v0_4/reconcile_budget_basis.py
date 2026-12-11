#!/usr/bin/env python3
"""Clarify H5, shared-scenario, and dynamic-gate budget conclusions."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    cfg = load_json(args.config)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    sources = {k: Path(v) for k, v in cfg["sources"].items()}
    for name, expected in cfg["source_sha256"].items():
        actual = sha256(sources[name])
        if actual != expected:
            raise RuntimeError(f"source hash mismatch: {name}")

    a_counts = load_json(sources["task_A_stride_counts"])["steps_seconds"]
    production = load_json(sources["task_C_production"])
    d_status = load_json(sources["task_D_status"])
    dev_reservation = load_json(sources["task_D_dev_reservation"])
    cost = load_json(sources["task_E_cost_v0_2"])
    old_budget = load_json(sources["task_E_budget_v0_3"])
    with sources["task_E_table_v0_3"].open(encoding="utf-8", newline="") as f:
        old_rows = list(csv.DictReader(f))

    registered = cfg["registered"]
    scene_cap = int(registered["scene_cap_bytes"])
    fixed = int(registered["stage_fixed_overhead_bytes"])
    prior = int(registered["scene_prior_estimate_bytes"])

    if len(old_rows) != 8:
        raise RuntimeError("v0.3 budget table does not contain eight candidates")
    h5_pass = all(
        int(row["autobot_h5_body_estimated_bytes"]) <= 1_100_000_000_000
        and int(row["wayformer_h5_body_estimated_bytes"]) <= 2_250_000_000_000
        for row in old_rows
    )
    if not h5_pass:
        raise RuntimeError("v0.3 H5-only budget check no longer passes")

    scene_legacy = [x for x in production["legacy_committed"] if x["stage"] == "scenes"]
    legacy_label = sum(int(x["actual_allocated_bytes"]) for x in scene_legacy if x["task_id"] == "legacy-label-conversion")
    engineering_trials = sum(int(x["actual_allocated_bytes"]) for x in scene_legacy if x["task_id"] != "legacy-label-conversion")
    smoke = int(d_status["smoke"]["committed_actual_bytes"])
    baseline = int(dev_reservation["project_gate"]["committed_bytes"])
    if baseline != legacy_label + engineering_trials + smoke:
        raise RuntimeError("documented scene baseline does not reconcile")

    pilot_scenes = int(d_status["task_e"]["shared_scenes"])
    pilot_allocated = int(cost["shared_layer"]["total_allocated_bytes"])
    pilot_mean = pilot_allocated / pilot_scenes
    training_2s_anchors = int(a_counts["2"]["eligible_anchors_post_cap"])
    dev_allocated = int(d_status["dev"]["post_exit_tree_allocated_bytes"])
    balanced_pilot_point_estimate = round(training_2s_anchors * pilot_mean) + dev_allocated

    retained_pilot = int(d_status["task_e"]["shared_scenes_ledger_committed_bytes"])
    point_estimate_stage_total = baseline + retained_pilot + balanced_pilot_point_estimate + fixed
    prior_stage_total = baseline + retained_pilot + prior + fixed

    evidence = {
        "schema": "task-e-budget-basis-clarification-v0.4",
        "status": "H5_PASS_SCENARIO_SCOPE_UNRESOLVED_DYNAMIC_GATE_PENDING",
        "source_sha256": cfg["source_sha256"],
        "h5_budget": {
            "status": "PASS_ALL_EIGHT",
            "first_h5_feasible_candidate_seconds": 2,
            "combined_s_star_frozen": False,
            "reason": "all eight v0.3 H5-body estimates are below their model-specific registered caps",
        },
        "scenario_budget": {
            "status": "UNRESOLVED_SCOPE_NOT_PROVEN",
            "hard_cap_bytes": scene_cap,
            "hard_cap_is_occupancy_prediction": False,
            "registered_prior_estimate_bytes": prior,
            "registered_prior_is_measurement": False,
            "pilot": {
                "training_scenes": pilot_scenes,
                "allocated_bytes": pilot_allocated,
                "allocated_bytes_per_scene": pilot_mean,
                "stratification": "8 anchors from each A rank quartile; equal weights match A's near-equal quartile sizes",
                "pilot_max_used_as_bound": False,
            },
            "A_2s_training_anchors": training_2s_anchors,
            "development_scenes_measured": int(d_status["dev"]["scenario_files"]),
            "development_tree_allocated_bytes_measured": dev_allocated,
            "balanced_pilot_A_point_estimate_train_development_bytes": balanced_pilot_point_estimate,
            "pilot_A_point_estimate_is_hard_bound": False,
            "scope_warning": "per-stratum shared bytes are absent, so the balanced-pilot overall mean is not a registered stratum-resolved estimate; the evidence also does not prove that its anchor-scene scope is identical to the broader §2.5 prior scope",
            "known_committed_before_dev_bytes": baseline,
            "legacy_label_committed_within_same_cap_bytes": legacy_label,
            "engineering_trial_scenes_within_same_cap_bytes": engineering_trials,
            "smoke_scenes_within_same_cap_bytes": smoke,
            "retained_task_E_pilot_scenes_bytes": retained_pilot,
            "point_estimate_stage_total_including_known_retained_and_one_fixed_overhead_bytes": point_estimate_stage_total,
            "point_estimate_stage_total_within_cap": point_estimate_stage_total <= scene_cap,
            "registered_prior_stage_total_if_additive_to_retained_baseline_bytes": prior_stage_total,
            "registered_prior_stage_total_within_cap_if_additive": prior_stage_total <= scene_cap,
            "decision": "0.90 TB is a cap, not an estimate. The pilot/A estimate is favorable but scope-equivalence to §2.5 is unverified; the registered prior conflicts with the cap when retained legacy occupancy is additive. Do not claim all eight candidates fully feasible from scene evidence yet.",
        },
        "dynamic_launch_gate": {
            "status": "PENDING_FRESH_DF_AND_LEDGER",
            "dated_snapshot_is_current": False,
            "checkpoint_optimizer_and_extra_audit_cache_role": "live sequential-stage ledger inputs required by §2.6 before training launch; they do not change the H5-only stride ranking and are not promoted to a separate H5-cap prerequisite",
            "step_selection_effect": "the unresolved shared-scene scope is common to all strides; if cleared, the first H5-feasible stride remains 2 seconds",
        },
        "combined_conclusion": {
            "budget_feasible_s_star_candidate_seconds": 2,
            "candidate_is_conditional": True,
            "condition": "shared ScenarioNet scope and retained legacy treatment must be reconciled under the 0.90 TB scene cap",
            "s_star_frozen": False,
        },
    }

    conclusions = [
        {
            "conclusion": "H5 budget",
            "status": "PASS_ALL_EIGHT",
            "first_candidate_seconds": 2,
            "basis": "exact A target identities and strata plus native H5 pilot costs",
            "remaining_condition": "none for model-specific H5 caps",
        },
        {
            "conclusion": "Scenario budget basis",
            "status": "UNRESOLVED_SCOPE_NOT_PROVEN",
            "first_candidate_seconds": "",
                "basis": "0.90 TB hard cap; 0.779 TB registered prior; 0.256 TB balanced-pilot diagnostic; retained legacy is charged to the same cap",
            "remaining_condition": "reconcile §2.5 scope and retained legacy reuse/additivity before claiming full feasibility",
        },
        {
            "conclusion": "Current dynamic gate",
            "status": "PENDING_LAUNCH_RECHECK",
            "first_candidate_seconds": "",
            "basis": "dated df snapshot only; §2.6 sequential live ledger",
            "remaining_condition": "fresh df and ledger/reservation check immediately before launch",
        },
    ]

    (args.output_dir / "SCENARIO_BUDGET_EVIDENCE.json").write_text(
        json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    write_csv(args.output_dir / "BUDGET_CONCLUSIONS.csv", conclusions)

    report = f"""# Task E v0.4 — budget-basis clarification

## Three separate conclusions

1. **H5 budget: PASS for all eight candidate strides.** The model-specific H5-body estimates remain below the registered 1.10 TB AutoBot and 2.25 TB Wayformer caps. The first H5-feasible value is **2 seconds**.
2. **Scenario budget basis: unresolved; not proved by the 0.90 TB value.** The 900,000,000,000-byte value is the registered hard cap, not an occupancy prediction. It may be used for a conditional total-space calculation but cannot itself prove that the shared layer fits.
3. **Current dynamic gate: pending launch-time verification.** No current `df` or ledger read was performed. A fresh read remains required immediately before any future launch.

## Shared-scenario evidence

The native Task E pilot measured {pilot_allocated:,} allocated bytes for {pilot_scenes} shared training scenes, or {pilot_mean:,.0f} bytes per scene. The pilot used eight anchors from each A target-count quartile; A's final quartiles are equal-sized up to one anchor. Applying the balanced-pilot overall mean to the fixed 2-second base of {training_2s_anchors:,} training anchors and adding the measured {d_status['dev']['scenario_files']:,}-scene development tree ({dev_allocated:,} bytes) gives a **diagnostic point estimate of {balanced_pilot_point_estimate:,} bytes ({balanced_pilot_point_estimate/1e9:.3f} GB)** for train+development.

This is an independent diagnostic, not a hard upper bound or a registered stratum-resolved projection. Per-scene bytes were not retained by stratum, so within-stratum variability and stratum means cannot be reconstructed. The overall mean therefore cannot by itself pass the scene gate. More importantly, the local evidence does not prove that this anchor-scene scope is identical to the broader §2.5 prior scope.

Section 2.5 separately records an approximately 0.779 TB mini-ratio prior and explicitly says it is not a measurement. The prior and the new 0.256 TB point estimate therefore must not be silently merged or substituted for each other.

## Retained legacy charging

The old-label published ScenarioNet tree is already charged as **{legacy_label:,} bytes** inside the same `scenes` cap. Engineering trial scenes add {engineering_trials:,} bytes and the accepted smoke adds {smoke:,} bytes, reconciling to the {baseline:,}-byte committed baseline seen by D. The retained Task E pilot scenes add {retained_pilot:,} bytes.

Using the pilot/A point estimate, known retained scene artifacts and one fixed stage overhead gives {point_estimate_stage_total:,} bytes, below the 0.90 TB cap. If the registered 0.779 TB prior is additive to that retained baseline, the corresponding total is {prior_stage_total:,} bytes, above the cap. Reuse, replacement, or deletion of the old-label tree is not authorized or established. Therefore scene feasibility remains conditional on resolving scope and retained-artifact treatment; v0.3's use of 0.90 TB as though it were a prediction is withdrawn.

## Effect on s*

The evidence supports **2 seconds as the first H5-budget candidate**, but does not yet support the unconditional statement that all eight candidates pass the complete budget. The scene-layer uncertainty is common to all strides because §2.5 forbids using a larger UniTraj stride to shrink ScenarioNet. If the scene gate is cleared, the first candidate remains 2 seconds. It is not frozen.

Checkpoint, optimizer/scheduler state, and extra audit cache are §2.6 live sequential-stage ledger items. They must be priced before training launch and included in the fresh disk gate, but they do not change the present H5-only stride ordering and are not treated as a separate H5-cap prerequisite.
"""
    (args.output_dir / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps({
        "h5": "PASS_ALL_EIGHT",
        "scenario": "UNRESOLVED_SCOPE_NOT_PROVEN",
        "dynamic_gate": "PENDING_LAUNCH_RECHECK",
        "conditional_candidate_seconds": 2,
    }))


if __name__ == "__main__":
    main()
