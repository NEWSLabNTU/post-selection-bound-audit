#!/usr/bin/env python3
"""Reconcile Task A counts with Task D's completed native-H5 cost pilot."""

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path


STEPS = [2, 4, 6, 8, 10, 12, 16, 20]
MODELS = ("autobot", "wayformer")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_csv(path):
    with path.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def fmt_int(value):
    return f"{int(value):,}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, required=True)
    ap.add_argument("--output-dir", type=Path, required=True)
    args = ap.parse_args()
    cfg = load_json(args.config)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    sources = {k: Path(v) for k, v in cfg["sources"].items()}
    for name, expected in cfg["source_sha256"].items():
        actual = sha256(sources[name])
        if actual != expected:
            raise RuntimeError(f"source hash mismatch: {name}: {actual} != {expected}")

    anchors = load_csv(sources["anchor_manifest"])
    execution = load_json(sources["task_d_execution"])
    d_summary = load_json(sources["task_d_summary"])
    inspections = {m: load_json(sources[f"{m}_inspection"]) for m in MODELS}
    observed = {m: load_csv(sources[f"{m}_per_anchor"]) for m in MODELS}
    observed_by_key = {
        m: {(r["recording_id"], r["actual_anchor_timestamp_us"]): r for r in observed[m]}
        for m in MODELS
    }

    if len(anchors) != 32 or execution["anchor_count"] != 32:
        raise RuntimeError("expected exactly 32 anchors")
    if execution.get("training_started") or execution.get("gpu_used"):
        raise RuntimeError("pilot safety flags are not CPU-only/no-training")

    # Native payload size is fixed except center_objects_id: |S3 for ego and
    # |S16 for other IDs. Infer the fixed remainder from the observed minimum.
    base_without_center_id = {
        m: int(inspections[m]["padded_uncompressed_bytes"]["min_per_target"]) - 3
        for m in MODELS
    }
    joined = []
    strata = defaultdict(lambda: {
        "anchors": 0, "targets": 0, "ego_targets": 0,
        "autobot_payload": 0, "wayformer_payload": 0,
    })
    for a in anchors:
        key = (a["recording_id"], a["actual_anchor_timestamp_us"])
        ids = json.loads(a["eligible_vehicle_track_ids_json"])
        ego_targets = sum(1 for x in ids if x == "ego")
        row = {
            "cost_stratum": a["cost_stratum"],
            "recording_id": a["recording_id"],
            "actual_anchor_timestamp_us": a["actual_anchor_timestamp_us"],
            "autobot_predicted_targets": int(a["autobot_predicted_targets"]),
            "wayformer_predicted_targets": int(a["wayformer_predicted_targets"]),
            "autobot_actual_targets": int(observed_by_key["autobot"][key]["actual_targets"]),
            "wayformer_actual_targets": int(observed_by_key["wayformer"][key]["actual_targets"]),
            "autobot_delta": int(observed_by_key["autobot"][key]["actual_minus_predicted"]),
            "wayformer_delta": int(observed_by_key["wayformer"][key]["actual_minus_predicted"]),
            "ego_targets": ego_targets,
        }
        for model in MODELS:
            n = row[f"{model}_actual_targets"]
            payload = n * base_without_center_id[model] + ego_targets * 3 + (n - ego_targets) * 16
            row[f"{model}_padded_uncompressed_and_dataset_storage_bytes"] = payload
        joined.append(row)
        s = strata[a["cost_stratum"]]
        s["anchors"] += 1
        s["targets"] += row["autobot_actual_targets"]
        s["ego_targets"] += ego_targets
        s["autobot_payload"] += row["autobot_padded_uncompressed_and_dataset_storage_bytes"]
        s["wayformer_payload"] += row["wayformer_padded_uncompressed_and_dataset_storage_bytes"]

    fields = list(joined[0].keys())
    write_csv(args.output_dir / "PER_ANCHOR_TARGET_AND_PAYLOAD.csv", joined, fields)

    for model in MODELS:
        if sum(r[f"{model}_actual_targets"] for r in joined) != 334:
            raise RuntimeError(f"{model} target total is not 334")
        if any(r[f"{model}_delta"] != 0 for r in joined):
            raise RuntimeError(f"{model} per-anchor mismatch")
        exact_payload = sum(r[f"{model}_padded_uncompressed_and_dataset_storage_bytes"] for r in joined)
        reported = int(inspections[model]["padded_uncompressed_bytes"]["total"])
        if exact_payload != reported:
            raise RuntimeError(f"{model} payload reconstruction mismatch: {exact_payload} != {reported}")

    stratum_rows = []
    for name in ("Q1", "Q2", "Q3", "Q4"):
        s = strata[name]
        stratum_rows.append({
            "cost_stratum": name,
            "selected_anchors": s["anchors"],
            "actual_targets_each_model": s["targets"],
            "ego_targets": s["ego_targets"],
            "autobot_exact_dataset_storage_bytes": s["autobot_payload"],
            "wayformer_exact_dataset_storage_bytes": s["wayformer_payload"],
            "target_share": s["targets"] / 334,
        })
    write_csv(args.output_dir / "STRATIFIED_COST_SUMMARY.csv", stratum_rows, list(stratum_rows[0].keys()))

    budget_rows = []
    for step in STEPS:
        budget_rows.append({
            "step_seconds": step,
            "A_full_anchor_count": "",
            "A_full_autobot_targets": "",
            "A_full_wayformer_targets": "",
            "cost_measurement_ready": "true",
            "full_counts_ready": "false",
            "autobot_measured_allocated_bytes_per_target": f"{inspections['autobot']['allocated_bytes_per_target']:.12f}",
            "wayformer_measured_allocated_bytes_per_target": f"{inspections['wayformer']['allocated_bytes_per_target']:.12f}",
            "shared_scenario_bytes": "",
            "autobot_cache_bytes": "",
            "wayformer_cache_bytes": "",
            "autobot_lifecycle_peak_bytes": "",
            "wayformer_lifecycle_peak_bytes": "",
            "budget_feasible_both_models": "",
            "conversion_manifest_ready": "false",
            "decision": "PENDING_TASK_A_FULL_COUNTS_AND_STRATUM_COMPOSITION",
        })
    write_csv(args.output_dir / "BUDGET_TABLE_PENDING.csv", budget_rows, list(budget_rows[0].keys()))

    shared = cfg["server_read_only_observations"]["shared"]
    auto_tree = cfg["server_read_only_observations"]["autobot"]["retained_tree_allocated_bytes"]
    way_tree = cfg["server_read_only_observations"]["wayformer"]["retained_tree_allocated_bytes"]
    lifecycle = {
        "actual_pilot_autobot_post_commit": shared["total_allocated_bytes"] + auto_tree,
        "actual_pilot_final_both_h5_retained": cfg["server_read_only_observations"]["actual_pilot_final_retained_coexistence_bytes"],
        "v1_2_sequential_autobot_stage": shared["total_allocated_bytes"] + auto_tree,
        "v1_2_sequential_wayformer_stage": shared["total_allocated_bytes"] + way_tree,
        "v1_2_sequential_peak_for_pilot_artifact_layers": shared["total_allocated_bytes"] + max(auto_tree, way_tree),
    }
    result = {
        "schema": "task-e-completed-cost-analysis-v0.2",
        "status": "PILOT_COST_COMPLETE_S_STAR_PENDING_A_FULL_COUNTS",
        "source_sha256": cfg["source_sha256"],
        "production_identity": {
            "ledger_run_id": execution["ledger_run_id"],
            "selection_sha256": execution["selection_sha256"],
            "anchor_manifest_sha256": execution["anchor_manifest_sha256"],
            "unitraj_commit": "dea7c7447bb5ea68d907ef7e6f50cbcad80e7476"
        },
        "anchors": 32,
        "recordings": len({r["recording_id"] for r in anchors}),
        "per_anchor_count_mismatches": {m: sum(r[f"{m}_delta"] != 0 for r in joined) for m in MODELS},
        "strata": stratum_rows,
        "models": {},
        "shared_layer": shared,
        "payload_attribution_method": "exact per-anchor target identities; fixed padded numeric fields plus center_objects_id |S3 for ego and |S16 otherwise; reconstructed totals equal native H5 dataset storage totals",
        "lifecycle": lifecycle,
        "whole_task_runtime_tree_allocated_bytes": cfg["server_read_only_observations"]["whole_task_runtime_tree_allocated_bytes"],
        "budget_table": {
            "path": "BUDGET_TABLE_PENDING.csv",
            "registered_steps": STEPS,
            "s_star_candidate": None,
            "reason": "Task A full per-step counts and stratum composition are not complete; overall pilot means are not substituted.",
        },
    }
    for model in MODELS:
        ins = inspections[model]
        d = d_summary[model]
        result["models"][model] = {
            "targets": ins["target_groups"],
            "h5_files": ins["h5_file_count"],
            "h5_file_records": ins["files"],
            "h5_logical_bytes": ins["logical_bytes"],
            "h5_allocated_bytes": ins["allocated_bytes"],
            "logical_bytes_per_target": ins["logical_bytes_per_target"],
            "allocated_bytes_per_target": ins["allocated_bytes_per_target"],
            "padded_uncompressed": ins["padded_uncompressed_bytes"],
            "dataset_storage": ins["dataset_storage_bytes"],
            "hdf5_file_overhead_bytes": ins["hdf5_file_overhead_bytes"],
            "retained_tree_allocated_bytes": d["retained_tree_allocated_bytes"],
            "writer_peak_rss_bytes": d["peak_rss_bytes"],
            "layout": "native h5py contiguous; chunks=null; compression=null; shuffle=false; fletcher32=false",
            "padding_fields": [
                x["signature"] for x in ins["field_shape_dtype_counts"]
                if x["signature"]["field"] in {
                    "obj_trajs", "obj_trajs_mask", "obj_trajs_future_state",
                    "obj_trajs_future_mask", "map_polylines", "map_polylines_mask",
                    "map_polylines_center",
                }
            ],
        }
    baseline_bpt = 914648715 / 1334
    result["autobot_baseline_comparison"] = {
        "baseline_logical_bytes": 914648715,
        "baseline_targets": 1334,
        "baseline_logical_bytes_per_target": baseline_bpt,
        "pilot_logical_bytes_per_target": result["models"]["autobot"]["logical_bytes_per_target"],
        "difference_percent": (result["models"]["autobot"]["logical_bytes_per_target"] / baseline_bpt - 1) * 100,
    }
    (args.output_dir / "COST_ANALYSIS.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    lines = [
        "# Task E v0.2 — two-model native H5 cost result",
        "",
        "Status: **pilot cost complete; s* pending Task A full counts**.",
        "",
        "## Target reconciliation",
        "",
        "All 32 registered anchors were written by both native writers. AutoBot and Wayformer each produced 334 target groups; every per-anchor actual count equals Task A's prediction (0 mismatches for each model).",
        "",
        "## Native H5 cost",
        "",
        "| Model | targets | H5 logical bytes | H5 allocated bytes | allocated bytes/target | padded uncompressed bytes/target (mean) | HDF5 overhead |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for model in MODELS:
        m = result["models"][model]
        lines.append(
            f"| {model} | {m['targets']} | {fmt_int(m['h5_logical_bytes'])} | {fmt_int(m['h5_allocated_bytes'])} | {m['allocated_bytes_per_target']:.3f} | {m['padded_uncompressed']['mean_per_target']:.3f} | {fmt_int(m['hdf5_file_overhead_bytes'])} |"
        )
    lines += [
        "",
        "Both files use the native h5py contiguous, uncompressed layout (`chunks=null`, `compression=null`, `shuffle=false`, `fletcher32=false`). AutoBot pads agents/map to 15 and 256×20; Wayformer pads to 32 and 384×30. The detailed field shapes and dtypes are in `COST_ANALYSIS.json`.",
        "",
        "The AutoBot pilot is 0.1494% below the 914,648,715-byte / 1,334-target baseline on logical bytes per target. This is a comparison, not a hard upper bound.",
        "",
        "## Registered cost strata",
        "",
        "| Stratum | anchors | actual targets/model | AutoBot exact dataset bytes | Wayformer exact dataset bytes |",
        "|---|---:|---:|---:|---:|",
    ]
    for s in stratum_rows:
        lines.append(f"| {s['cost_stratum']} | {s['selected_anchors']} | {s['actual_targets_each_model']} | {fmt_int(s['autobot_exact_dataset_storage_bytes'])} | {fmt_int(s['wayformer_exact_dataset_storage_bytes'])} |")
    lines += [
        "",
        "These stratum bytes are exact HDF5 dataset storage reconstructed from each anchor's actual target identities and padded dtypes. File-level HDF5 metadata is reported only at whole-file level rather than distributed by an overall mean.",
        "",
        "## Shared layer and lifecycle peaks",
        "",
        f"Shared retained layer: {fmt_int(shared['total_allocated_bytes'])} actual allocated bytes = {fmt_int(shared['scenario_payload_allocated_bytes'])} scenario payload + {fmt_int(shared['dataset_index_allocated_bytes'])} index + {fmt_int(shared['runtime_staging_allocated_bytes'])} runtime staging + 8,192 manifest/directory bytes. The ledger committed {fmt_int(shared['ledger_committed_bytes'])} bytes, 8,192 bytes above the post-run tree measurement.",
        "",
        f"Actual pilot AutoBot post-commit coexistence: {fmt_int(lifecycle['actual_pilot_autobot_post_commit'])} bytes. Actual final pilot coexistence, with both undeletable H5 caches retained: {fmt_int(lifecycle['actual_pilot_final_both_h5_retained'])} bytes.",
        "",
        f"Under the registered V1.2 sequential lifecycle, the model-cache stages are charged separately: AutoBot {fmt_int(lifecycle['v1_2_sequential_autobot_stage'])} bytes and Wayformer {fmt_int(lifecycle['v1_2_sequential_wayformer_stage'])} bytes; the larger artifact-layer peak is {fmt_int(lifecycle['v1_2_sequential_peak_for_pilot_artifact_layers'])} bytes. The two model caches are not summed for that production lifecycle peak.",
        "",
        f"Writer process peak RSS was {fmt_int(result['models']['autobot']['writer_peak_rss_bytes'])} bytes (AutoBot) and {fmt_int(result['models']['wayformer']['writer_peak_rss_bytes'])} bytes (Wayformer). Each writer retained 12,288 bytes of `.work` staging. D recorded before/after writer endpoints rather than continuous disk samples; no separate transient full-cache duplicate was present in the writer implementation.",
        "",
        "## Registered-step budget table and s*",
        "",
        "`BUDGET_TABLE_PENDING.csv` contains all eight registered steps. Every budget decision remains pending because Task A's full per-step counts and stratum composition are not complete. The pilot-wide mean bytes/target is deliberately not substituted for the registered stratified algorithm.",
        "",
        "**s* cannot yet be determined.** Budget feasibility and conversion-manifest readiness therefore remain unset for every candidate step.",
        "",
        "No read-speed result is used as training throughput or a training-duration estimate. Both pilot H5 files remain on the server.",
    ]
    (args.output_dir / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "outputs": 5, "s_star": None}))


if __name__ == "__main__":
    main()

