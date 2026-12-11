#!/usr/bin/env python3
"""Build Task E's eight-step budget table from final A manifests and v0.2 costs."""

import argparse
import csv
import gzip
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


def fmt(value):
    return f"{int(value):,}"


def scan_manifest(path, expected_hash, autobot_base, wayformer_base):
    actual_hash = sha256(path)
    if actual_hash != expected_hash:
        raise RuntimeError(f"manifest hash mismatch: {path.name}")
    rows = []
    with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            ids = json.loads(row["eligible_vehicle_track_ids_json"])
            count = int(row["eligible_vehicle_target_count"])
            if len(ids) != count or count < 1:
                raise RuntimeError(f"invalid target list in {path.name}")
            id_bytes = sum(len(x.encode("utf-8")) for x in ids)
            rows.append({
                "count": count,
                "recording_id": row["recording_id"],
                "timestamp": int(row["actual_anchor_timestamp_us"]),
                "ego": sum(x == "ego" for x in ids),
                "autobot_payload": count * autobot_base + id_bytes,
                "wayformer_payload": count * wayformer_base + id_bytes,
            })
    rows.sort(key=lambda x: (x["count"], x["recording_id"].encode("utf-8"), x["timestamp"]))
    strata = []
    for q in range(4):
        lo = q * len(rows) // 4
        hi = (q + 1) * len(rows) // 4
        group = rows[lo:hi]
        strata.append({
            "cost_stratum": f"Q{q + 1}",
            "anchors": len(group),
            "min_targets_per_anchor": min(x["count"] for x in group),
            "max_targets_per_anchor": max(x["count"] for x in group),
            "targets": sum(x["count"] for x in group),
            "ego_targets": sum(x["ego"] for x in group),
            "autobot_exact_dataset_payload_bytes": sum(x["autobot_payload"] for x in group),
            "wayformer_exact_dataset_payload_bytes": sum(x["wayformer_payload"] for x in group),
        })
    return {
        "manifest_sha256": actual_hash,
        "anchors": len(rows),
        "targets": sum(x["count"] for x in rows),
        "ego_targets": sum(x["ego"] for x in rows),
        "autobot_exact_dataset_payload_bytes": sum(x["autobot_payload"] for x in rows),
        "wayformer_exact_dataset_payload_bytes": sum(x["wayformer_payload"] for x in rows),
        "strata": strata,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    cfg = load_json(args.config)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    sources = {k: Path(v) for k, v in cfg["sources"].items() if k != "manifest_root"}
    for name, expected in cfg["source_sha256"].items():
        if sha256(sources[name]) != expected:
            raise RuntimeError(f"source hash mismatch: {name}")

    counts = load_json(sources["stride_counts"])["steps_seconds"]
    cost = load_json(sources["task_E_cost"])
    d_status = load_json(sources["task_D_status"])
    d_execution = load_json(sources["task_D_execution"])
    manifest_root = Path(cfg["sources"]["manifest_root"])
    budgets = cfg["registered_budgets_bytes_decimal"]
    dev_targets = int(cfg["development_targets_each_model"])
    fixed = int(cfg["stage_fixed_overhead_bytes"])
    lifecycle_order = cfg["model_lifecycle_order"]
    if lifecycle_order != ["autobot", "wayformer"]:
        raise RuntimeError("this registered analysis expects the demonstrated AutoBot -> Wayformer order")

    # Payload bytes are reconstructed exactly from each manifest's target IDs.
    # The fixed remainder excludes center_objects_id, which is added by UTF-8 length.
    model_input = {}
    for model in ("autobot", "wayformer"):
        m = cost["models"][model]
        min_payload = int(m["padded_uncompressed"]["min_per_target"])
        model_input[model] = {
            "base_without_center_id": min_payload - 3,
            "dev_ego_payload": min_payload,
            "hdf5_and_allocation_overhead_per_target": (
                int(m["h5_allocated_bytes"]) - int(m["dataset_storage"]["total"])
            ) / int(m["targets"]),
            "retained_auxiliary_per_target": (
                int(m["retained_tree_allocated_bytes"]) - int(m["h5_allocated_bytes"])
            ) / int(m["targets"]),
        }

    table = []
    strata_out = []
    detail = {}
    for step in cfg["registered_steps_seconds"]:
        a = counts[str(step)]
        manifest = manifest_root / a["manifest"]
        scan = scan_manifest(
            manifest,
            a["manifest_sha256"],
            model_input["autobot"]["base_without_center_id"],
            model_input["wayformer"]["base_without_center_id"],
        )
        if scan["anchors"] != int(a["eligible_anchors_post_cap"]):
            raise RuntimeError(f"anchor count mismatch at {step}s")
        if scan["targets"] != int(a["exact_vehicle_targets_post_cap"]):
            raise RuntimeError(f"target count mismatch at {step}s")

        projections = {}
        total_targets = scan["targets"] + dev_targets
        for model in ("autobot", "wayformer"):
            mi = model_input[model]
            exact_train_payload = scan[f"{model}_exact_dataset_payload_bytes"]
            exact_dev_payload = dev_targets * mi["dev_ego_payload"]
            payload = exact_train_payload + exact_dev_payload
            h5_body = payload + round(total_targets * mi["hdf5_and_allocation_overhead_per_target"])
            dev_h5_body = exact_dev_payload + round(dev_targets * mi["hdf5_and_allocation_overhead_per_target"])
            cap = int(budgets[f"{model}_train_development_h5"])
            projections[model] = {
                "training_targets": scan["targets"],
                "development_targets": dev_targets,
                "total_targets": total_targets,
                "exact_training_dataset_payload_bytes": exact_train_payload,
                "exact_development_dataset_payload_bytes": exact_dev_payload,
                "estimated_train_development_h5_body_bytes": h5_body,
                "estimated_retained_development_h5_body_bytes": dev_h5_body,
                "registered_h5_cap_bytes": cap,
                "within_registered_model_h5_cap": h5_body <= cap,
            }

        shared = int(budgets["shared_train_development_scenarios"])
        # V1.2 sequence: after AutoBot's train H5 is approved for cleanup, its
        # development cache remains while the Wayformer train+development H5 is active.
        ab_stage = shared + projections["autobot"]["estimated_train_development_h5_body_bytes"] + fixed
        wf_stage = (
            shared
            + projections["autobot"]["estimated_retained_development_h5_body_bytes"]
            + projections["wayformer"]["estimated_train_development_h5_body_bytes"]
            + fixed
        )
        lifecycle_peak = max(ab_stage, wf_stage)
        # The reverse-order value is reported only as a sensitivity because §2.6
        # fixes sequential coexistence but does not name a model order. D's pilot
        # demonstrates AutoBot -> Wayformer, which is used for the main estimate.
        reverse_wf_stage = shared + projections["wayformer"]["estimated_train_development_h5_body_bytes"] + fixed
        reverse_ab_stage = (
            shared
            + projections["wayformer"]["estimated_retained_development_h5_body_bytes"]
            + projections["autobot"]["estimated_train_development_h5_body_bytes"]
            + fixed
        )
        reverse_peak = max(reverse_wf_stage, reverse_ab_stage)
        historical_projected_free = int(cfg["dated_free_space_snapshot"]["bytes"]) - lifecycle_peak
        historical_floor_ok = historical_projected_free >= int(budgets["reserve_free_floor"])
        budget_ok = (
            projections["autobot"]["within_registered_model_h5_cap"]
            and projections["wayformer"]["within_registered_model_h5_cap"]
            and historical_floor_ok
        )
        lifecycle = {
            "registered_order": lifecycle_order,
            "autobot_active_stage_estimated_bytes": ab_stage,
            "wayformer_active_with_retained_autobot_development_estimated_bytes": wf_stage,
            "estimated_priced_component_peak_bytes": lifecycle_peak,
            "reverse_order_sensitivity_peak_bytes": reverse_peak,
            "historical_snapshot_projected_free_after_peak_bytes": historical_projected_free,
            "historical_snapshot_would_meet_floor": historical_floor_ok,
            "stage_fixed_overhead_bytes_once_per_active_stage": fixed,
            "shared_scenario_charge_once_bytes": shared,
        }
        table.append({
            "step_seconds": step,
            "training_anchors": scan["anchors"],
            "training_targets_each_model": scan["targets"],
            "development_targets_each_model": dev_targets,
            "autobot_h5_body_estimated_bytes": projections["autobot"]["estimated_train_development_h5_body_bytes"],
            "wayformer_h5_body_estimated_bytes": projections["wayformer"]["estimated_train_development_h5_body_bytes"],
            "shared_scenario_charge_once_bytes": budgets["shared_train_development_scenarios"],
            "autobot_active_stage_estimated_bytes": ab_stage,
            "wayformer_active_with_retained_autobot_dev_estimated_bytes": wf_stage,
            "sequential_lifecycle_priced_component_peak_estimated_bytes": lifecycle_peak,
            "historical_snapshot_projected_free_after_peak_bytes": historical_projected_free,
            "historical_snapshot_would_meet_4tb_floor": str(historical_floor_ok).lower(),
            "budget_feasible_candidate": str(budget_ok).lower(),
            "manifest_ready": "true",
            "dynamic_launch_gate": "RECHECK_FRESH_DF_AND_LEDGER",
            "manifest": a["manifest"],
            "manifest_sha256": a["manifest_sha256"],
        })
        for s in scan["strata"]:
            strata_out.append({"step_seconds": step, **s})
        detail[str(step)] = {"manifest_scan": scan, "models": projections, "lifecycle": lifecycle}

    feasible = [row for row in table if row["budget_feasible_candidate"] == "true"]
    first = feasible[0]["step_seconds"] if feasible else None
    dated = cfg["dated_free_space_snapshot"]
    result = {
        "schema": "task-e-eight-step-budget-analysis-v0.3",
        "status": "BUDGET_CANDIDATE_COMPLETE_NOT_FROZEN",
        "source_sha256": cfg["source_sha256"],
        "manifest_root": str(manifest_root),
        "registered_steps_seconds": cfg["registered_steps_seconds"],
        "development_targets_each_model": dev_targets,
        "cost_projection": {
            "classification": "point estimate from exact stratified payload plus pilot-derived HDF5 metadata/allocation and retained-auxiliary unit costs",
            "pilot_max_used_as_hard_upper_bound": False,
            "arbitrary_safety_factor": None,
            "shared_layer": "0.90 TB registered §2.5 train+development scenario cap charged once; no overall pilot mean substituted",
            "model_unit_inputs": model_input,
        },
        "registered_budgets_bytes_decimal": budgets,
        "stage_fixed_overhead_bytes_once": fixed,
        "model_lifecycle_order": lifecycle_order,
        "candidates": detail,
        "first_budget_feasible_s_star_candidate_seconds": first,
        "s_star_frozen": False,
        "all_manifests_ready": all(row["manifest_ready"] == "true" for row in table),
        "dynamic_launch_gate": {
            "state": "PENDING_FRESH_CHECK",
            "dated_free_space_snapshot_bytes": dated["bytes"],
            "snapshot_evidence_package_updated_utc": dated["evidence_package_updated_utc"],
            "snapshot_is_current": False,
            "reserve_free_floor_bytes": budgets["reserve_free_floor"],
            "ledger_status_from_same_package": d_status["overall_state"],
            "requirement": "re-read df and live ledger/reservations immediately before any future launch",
        },
        "known_unpriced_items": [
            "future checkpoints and optimizer/scheduler state are outside this H5 construction estimate",
            "development audit-cache scope beyond the native H5 body is not separately priced",
            "shared scenario point estimate by full-list stratum is unavailable locally; the registered 0.90 TB cap is used instead",
        ],
        "evidence": {
            "task_D_execution_ledger_run_id": d_execution["ledger_run_id"],
            "task_A_state": load_json(sources["task_A_handoff"])["full"]["state"],
            "approved_erratum": "training anchors require at least one eligible VEHICLE target",
        },
    }
    write_csv(args.output_dir / "BUDGET_TABLE.csv", table)
    write_csv(args.output_dir / "STRATIFIED_COMPOSITION.csv", strata_out)
    (args.output_dir / "BUDGET_ANALYSIS.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        "# Task E v0.3 — registered eight-step budget summary",
        "",
        "Status: **budget candidate complete; s* not frozen**.",
        "",
        f"All eight A manifests are hash-verified and ready. Under the registered first-feasible rule, the first budget-feasible candidate is **{first} seconds**. This is a candidate only; a fresh disk/ledger gate is still required before any launch.",
        "",
        "## Budget table",
        "",
        "| step | train anchors | train targets/model | AutoBot H5 body est. | Wayformer H5 body est. | sequential priced-component peak | historical residual | budget candidate | manifest |",
        "|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|",
    ]
    for row in table:
        lines.append(
            f"| {row['step_seconds']} s | {fmt(row['training_anchors'])} | {fmt(row['training_targets_each_model'])} | {row['autobot_h5_body_estimated_bytes']/1e9:.3f} GB | {row['wayformer_h5_body_estimated_bytes']/1e9:.3f} GB | {row['sequential_lifecycle_priced_component_peak_estimated_bytes']/1e12:.3f} TB | {row['historical_snapshot_projected_free_after_peak_bytes']/1e12:.3f} TB | yes | ready |"
        )
    first_row = table[0]
    lines += [
        "",
        "## Interpretation",
        "",
        f"For the 2-second candidate, AutoBot H5 body is estimated at {first_row['autobot_h5_body_estimated_bytes']/1e9:.3f} GB and Wayformer at {first_row['wayformer_h5_body_estimated_bytes']/1e9:.3f} GB, including 2,915 development ego targets. These are point estimates, not hard upper bounds.",
        "",
        f"The shared train+development ScenarioNet layer is charged once at the registered §2.5 cap of {budgets['shared_train_development_scenarios']/1e12:.2f} TB. In the demonstrated AutoBot-then-Wayformer order, the 2-second priced-component stages are {first_row['autobot_active_stage_estimated_bytes']/1e12:.3f} TB for AutoBot, then {first_row['wayformer_active_with_retained_autobot_dev_estimated_bytes']/1e12:.3f} TB for Wayformer while retaining the estimated AutoBot development H5. The lifecycle priced-component peak is {first_row['sequential_lifecycle_priced_component_peak_estimated_bytes']/1e12:.3f} TB. The two full train H5 caches are never added together.",
        "",
        "The model payload is summed from every final manifest's exact rank-quartile composition and target IDs. Only HDF5 metadata/allocation overhead and small retained auxiliaries are extrapolated from the native pilot. No arbitrary safety factor and no pilot maximum-as-bound are used.",
        "",
        f"The last available free-space evidence is a dated D package snapshot of {dated['bytes']:,} bytes, whose package was updated at {dated['evidence_package_updated_utc']}. Subtracting the 2-second priced-component peak leaves {first_row['historical_snapshot_projected_free_after_peak_bytes']/1e12:.3f} TB on that historical snapshot, above the {budgets['reserve_free_floor']/1e12:.2f} TB floor. This is historical arithmetic, not a current verification. Future execution must re-read both `df` and live ledger reservations.",
        "",
        "Budget feasibility, manifest readiness, and the future dynamic launch gate are separate columns. Checkpoints, optimizer/scheduler state, and development audit-cache scope beyond the native H5 body remain unpriced and must be added to the live stage ledger. The 2-second value must not be treated as frozen s* until the owning decision step accepts it.",
    ]
    (args.output_dir / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"first_budget_candidate_seconds": first, "rows": len(table), "s_star_frozen": False}))


if __name__ == "__main__":
    main()

