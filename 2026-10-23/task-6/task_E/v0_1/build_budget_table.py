#!/usr/bin/env python3
"""Build the registered eight-step storage budget table from A and D evidence.

Projected peaks preserve the actual component coexistence observed at one D stage
snapshot; they do not add maxima from different stages. Component scaling is a
no-safety-factor point estimate. Pilot maxima are never promoted to hard bounds.
"""

import argparse
import csv
import json
from pathlib import Path


STEPS = [2, 4, 6, 8, 10, 12, 16, 20]
MODELS = ["autobot", "wayformer"]


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def model_inspection(execution, model, explicit_path=None):
    if explicit_path:
        return load(explicit_path)
    entry = execution["models"][model]
    path = entry.get("inspection_json")
    if not path:
        raise ValueError("missing {} inspection_json".format(model))
    return load(path)


def pick_stage_snapshot(execution, model):
    eligible = []
    for snapshot in execution.get("stage_snapshots", []):
        name = str(snapshot.get("stage", "")).lower()
        components = snapshot.get("coexisting_components", {})
        if model in name or any(model in str(key).lower() for key in components):
            eligible.append(snapshot)
    if not eligible:
        return None
    return max(eligible, key=lambda row: int(row.get("coexisting_allocated_bytes", 0)))


def project_component(name, pilot_bytes, candidate, execution, model, bytes_per_target):
    lname = name.lower()
    pilot_anchors = int(execution["anchor_count"])
    targets = int(candidate["{}_predicted_targets".format(model)])
    other_model = "wayformer" if model == "autobot" else "autobot"
    if "shared" in lname and "scenario" in lname:
        return int(candidate["shared_scenario_bytes"]), "A_shared_exact"
    if model in lname and ("h5" in lname or "cache" in lname):
        return round(targets * bytes_per_target), "pilot_H5_mean_per_target"
    if other_model in lname and ("h5" in lname or "cache" in lname):
        return 0, "excluded_by_V1.2_sequential_model_cache_lifecycle"
    if "writer" in lname or "temporary" in lname or "temp" in lname:
        pilot_targets = int(execution["models"][model].get("target_groups", 0))
        if pilot_targets <= 0:
            return None, "missing_pilot_target_count_for_writer_component"
        return round(int(pilot_bytes) * targets / pilot_targets), "pilot_writer_component_per_target"
    if "index" in lname or "staging" in lname or "scenario" in lname:
        if pilot_anchors <= 0:
            return None, "missing_pilot_anchor_count"
        return round(int(pilot_bytes) * int(candidate["anchor_count"]) / pilot_anchors), "pilot_component_per_anchor"
    return int(pilot_bytes), "pilot_fixed_component"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-counts", required=True)
    parser.add_argument("--execution", required=True)
    parser.add_argument("--autobot-inspection")
    parser.add_argument("--wayformer-inspection")
    parser.add_argument("--budget-bytes", type=int, default=4_000_000_000_000)
    parser.add_argument("--output-json", required=True)
    args = parser.parse_args()

    counts = load(args.a_counts)
    execution = load(args.execution)
    if [row.get("step_seconds") for row in counts.get("candidates", [])] != STEPS:
        raise SystemExit("A candidate rows must be exactly {} in registered order".format(STEPS))

    inspections = {
        "autobot": model_inspection(execution, "autobot", args.autobot_inspection),
        "wayformer": model_inspection(execution, "wayformer", args.wayformer_inspection),
    }
    for model in MODELS:
        execution["models"][model]["target_groups"] = inspections[model]["target_groups"]

    rows = []
    missing = []
    for candidate in counts["candidates"]:
        row = {
            "step_seconds": int(candidate["step_seconds"]),
            "anchor_count": int(candidate["anchor_count"]),
            "shared_scenario_bytes": candidate.get("shared_scenario_bytes"),
            "conversion_manifest_ready": bool(candidate.get("conversion_manifest_ready", False)),
            "models": {},
        }
        for model in MODELS:
            target_field = "{}_predicted_targets".format(model)
            targets = candidate.get(target_field)
            snapshot = pick_stage_snapshot(execution, model)
            detail = {
                "predicted_targets": targets,
                "observed_stage": None if snapshot is None else snapshot.get("stage"),
                "projected_components": {},
                "projected_peak_bytes": None,
                "budget_feasible": None,
                "missing": [],
            }
            if targets is None:
                detail["missing"].append(target_field)
            if candidate.get("shared_scenario_bytes") is None:
                detail["missing"].append("shared_scenario_bytes")
            if snapshot is None:
                detail["missing"].append("actual_coexistence_stage_snapshot")
            bpt = inspections[model].get("allocated_bytes_per_target")
            if bpt is None:
                detail["missing"].append("allocated_bytes_per_target")
            if not detail["missing"]:
                component_names = [str(name).lower() for name in snapshot.get("coexisting_components", {})]
                if not any("shared" in name and "scenario" in name for name in component_names):
                    detail["missing"].append("same_stage_shared_scenario_component")
                if not any(model in name and ("h5" in name or "cache" in name) for name in component_names):
                    detail["missing"].append("same_stage_{}_h5_component".format(model))
                component_sum = sum(int(value) for value in snapshot.get("coexisting_components", {}).values())
                declared_total = int(snapshot.get("coexisting_allocated_bytes", -1))
                if component_sum != declared_total:
                    detail["missing"].append("stage_component_sum_mismatch")
            if not detail["missing"]:
                projected_total = 0
                for name, pilot_bytes in snapshot.get("coexisting_components", {}).items():
                    value, basis = project_component(name, pilot_bytes, candidate, execution, model, bpt)
                    detail["projected_components"][name] = {"bytes": value, "basis": basis}
                    if value is None:
                        detail["missing"].append("projection:{}".format(name))
                    else:
                        projected_total += value
                if not detail["missing"]:
                    detail["projected_peak_bytes"] = projected_total
                    detail["budget_feasible"] = projected_total <= args.budget_bytes
            for item in detail["missing"]:
                missing.append({"step_seconds": row["step_seconds"], "model": model, "item": item})
            row["models"][model] = detail
        row["budget_feasible_both_models"] = all(
            row["models"][model]["budget_feasible"] is True for model in MODELS
        ) if all(row["models"][model]["budget_feasible"] is not None for model in MODELS) else None
        row["conversion_manifests_ready_both_models"] = bool(
            row["conversion_manifest_ready"] and counts.get("conversion_manifests_ready", False)
        )
        rows.append(row)

    feasible = [row for row in rows if row["budget_feasible_both_models"] is True]
    s_star = feasible[0]["step_seconds"] if feasible else None
    result = {
        "schema": "task-e-budget-table-v0.1",
        "candidate_steps_seconds": STEPS,
        "budget_bytes_decimal": args.budget_bytes,
        "projection_basis": "same-stage actual coexistence components, scaled by pilot mean per anchor or per target with no safety factor",
        "pilot_max_is_hard_upper_bound": False,
        "rows": rows,
        "s_star_budget_candidate_seconds": s_star,
        "s_star_budget_determined": s_star is not None,
        "s_star_conversion_manifest_ready": False if s_star is None else next(
            row["conversion_manifests_ready_both_models"] for row in rows if row["step_seconds"] == s_star
        ),
        "missing_cost_or_count_items": missing,
        "interpretation": [
            "Budget feasibility and conversion-manifest readiness are independent fields.",
            "The first feasible registered step is selected; no unregistered step is interpolated.",
            "Projected values are point estimates from the stratified pilot and are not hard upper bounds.",
            "No H5 read timing is used as training throughput or a training-duration estimate.",
        ],
    }
    output = Path(args.output_json)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    csv_path = output.with_suffix(".csv")
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        fields = [
            "step_seconds", "anchor_count", "shared_scenario_bytes",
            "autobot_predicted_targets", "autobot_projected_peak_bytes", "autobot_budget_feasible",
            "wayformer_predicted_targets", "wayformer_projected_peak_bytes", "wayformer_budget_feasible",
            "budget_feasible_both_models", "conversion_manifests_ready_both_models",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({
                "step_seconds": row["step_seconds"],
                "anchor_count": row["anchor_count"],
                "shared_scenario_bytes": row["shared_scenario_bytes"],
                "autobot_predicted_targets": row["models"]["autobot"]["predicted_targets"],
                "autobot_projected_peak_bytes": row["models"]["autobot"]["projected_peak_bytes"],
                "autobot_budget_feasible": row["models"]["autobot"]["budget_feasible"],
                "wayformer_predicted_targets": row["models"]["wayformer"]["predicted_targets"],
                "wayformer_projected_peak_bytes": row["models"]["wayformer"]["projected_peak_bytes"],
                "wayformer_budget_feasible": row["models"]["wayformer"]["budget_feasible"],
                "budget_feasible_both_models": row["budget_feasible_both_models"],
                "conversion_manifests_ready_both_models": row["conversion_manifests_ready_both_models"],
            })
    print(json.dumps({"output_json": str(output), "output_csv": str(csv_path), "s_star": s_star}))


if __name__ == "__main__":
    main()

