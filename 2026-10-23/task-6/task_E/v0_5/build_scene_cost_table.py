#!/usr/bin/env python3
"""Build the locally supported scene-cost table without server access."""

import argparse
import csv
import hashlib
import json
from collections import Counter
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
        if sha256(sources[name]) != expected:
            raise RuntimeError(f"source hash mismatch: {name}")

    a_counts = load_json(sources["task_A_stride_counts"])["steps_seconds"]
    with sources["task_A_pilot_manifest"].open(encoding="utf-8", newline="") as f:
        pilot_rows = list(csv.DictReader(f))
    strata = Counter(row["cost_stratum"] for row in pilot_rows)
    if strata != {"Q1": 8, "Q2": 8, "Q3": 8, "Q4": 8}:
        raise RuntimeError("pilot stratum balance mismatch")

    production = load_json(sources["task_C_production"])
    d_status = load_json(sources["task_D_status"])
    cost = load_json(sources["task_E_cost_v0_2"])
    old_receipt = load_json(sources["old_boundary_receipt"])
    scenes_log = load_json(sources["task_D_scenes_log"])

    training_anchors = int(a_counts["2"]["eligible_anchors_post_cap"])
    pilot_count = int(scenes_log["scenarios"])
    shared = cost["shared_layer"]
    per_scene_payload = int(shared["scenario_payload_allocated_bytes"]) / pilot_count
    per_scene_index = int(shared["dataset_index_allocated_bytes"]) / pilot_count
    train_payload = round(training_anchors * per_scene_payload)
    train_index = round(training_anchors * per_scene_index)
    train_manifest_directory = int(shared["production_manifest_allocated_bytes"]) + int(shared["directory_overhead_bytes"])
    training_estimate = train_payload + train_index + train_manifest_directory

    dev_actual = int(d_status["dev"]["post_exit_tree_allocated_bytes"])
    dev_count = int(d_status["dev"]["scenario_files"])
    new_train_dev = training_estimate + dev_actual

    legacy_scene_entries = [x for x in production["legacy_committed"] if x["stage"] == "scenes"]
    old_label = sum(int(x["actual_allocated_bytes"]) for x in legacy_scene_entries if x["task_id"] == "legacy-label-conversion")
    engineering_trials = sum(int(x["actual_allocated_bytes"]) for x in legacy_scene_entries if x["task_id"] != "legacy-label-conversion")
    if old_label != int(old_receipt["last_complete"]["writer_allocated"]):
        raise RuntimeError("old-label writer bytes do not reconcile")
    if int(old_receipt["published_count"]) != 120:
        raise RuntimeError("old-label published recording count mismatch")

    smoke = int(d_status["smoke"]["post_exit_allocated_bytes"])
    retained_pilot = int(shared["total_allocated_bytes"])
    persistent_coexistence = new_train_dev + old_label + engineering_trials + smoke + retained_pilot
    observed_active_staging = int(shared["runtime_staging_allocated_bytes"])
    observed_temp_peak = persistent_coexistence + observed_active_staging
    fixed = int(cfg["registered"]["stage_fixed_overhead_bytes"])
    ledger_reserved_peak = persistent_coexistence + fixed

    rows = [
        {
            "component": "new_81frame_training_scenarios",
            "population": training_anchors,
            "population_unit": "A_2s_anchor",
            "cost_kind": "balanced_pilot_point_estimate",
            "bytes": training_estimate,
            "index_treatment": f"included once: {train_index} estimated bytes",
            "temporary_treatment": "excluded; active staging shown separately",
            "notes": f"payload={train_payload}; manifest+directory={train_manifest_directory}; not a hard upper bound",
        },
        {
            "component": "new_81frame_development_scenarios",
            "population": dev_count,
            "population_unit": "scenario",
            "cost_kind": "post_exit_tree_actual",
            "bytes": dev_actual,
            "index_treatment": "included in measured tree; not added again",
            "temporary_treatment": "post-exit tree only",
            "notes": "complete D development output, not pilot32 and not an early snapshot",
        },
        {
            "component": "new_81frame_train_plus_development",
            "population": training_anchors + dev_count,
            "population_unit": "scene",
            "cost_kind": "training_estimate_plus_development_actual",
            "bytes": new_train_dev,
            "index_treatment": "training estimated once; development actual once",
            "temporary_treatment": "excluded",
            "notes": "development is not counted a second time",
        },
        {
            "component": "old_label_recording_level_scenarios",
            "population": int(old_receipt["published_count"]),
            "population_unit": "published_recording_of_710_planned",
            "cost_kind": "clean_committed_actual",
            "bytes": old_label,
            "index_treatment": "included in old writer tree",
            "temporary_treatment": "staging empty at boundary receipt",
            "notes": "separate retained ledger entry; does not include engineering trials, smoke, dev, or Task E pilot",
        },
        {
            "component": "other_retained_engineering_trial_scenarios",
            "population": 2,
            "population_unit": "tree",
            "cost_kind": "ledger_actual",
            "bytes": engineering_trials,
            "index_treatment": "included",
            "temporary_treatment": "not separately reported",
            "notes": "anchor_81_trial_v0_1 plus anchor_backward_velocity_v0_1",
        },
        {
            "component": "accepted_smoke_scenarios",
            "population": int(d_status["smoke"]["converted"]),
            "population_unit": "scenario",
            "cost_kind": "post_exit_actual",
            "bytes": smoke,
            "index_treatment": "included",
            "temporary_treatment": "post-exit tree",
            "notes": "separate retained tree",
        },
        {
            "component": "retained_task_E_pilot_scenarios",
            "population": pilot_count,
            "population_unit": "scenario",
            "cost_kind": "actual_allocated_tree",
            "bytes": retained_pilot,
            "index_treatment": "included",
            "temporary_treatment": "its retained tree includes 757760 bytes recorded as runtime staging",
            "notes": "kept separate from the projected full training layer",
        },
        {
            "component": "persistent_coexistence_total",
            "population": "",
            "population_unit": "",
            "cost_kind": "mixed_estimate_and_actual",
            "bytes": persistent_coexistence,
            "index_treatment": "all component indexes included once",
            "temporary_treatment": "active future staging excluded",
            "notes": "new train estimate + full dev actual + all listed retained scene trees",
        },
        {
            "component": "coexistence_plus_observed_active_staging_diagnostic",
            "population": "",
            "population_unit": "",
            "cost_kind": "diagnostic_not_bound",
            "bytes": observed_temp_peak,
            "index_treatment": "no extra index",
            "temporary_treatment": f"adds {observed_active_staging} pilot-observed active staging bytes once",
            "notes": "not a hard upper bound",
        },
        {
            "component": "ledger_admission_total_with_fixed_overhead",
            "population": "",
            "population_unit": "",
            "cost_kind": "conditional_reservation_arithmetic",
            "bytes": ledger_reserved_peak,
            "index_treatment": "no extra index",
            "temporary_treatment": f"adds registered {fixed}-byte fixed overhead once instead of observed staging",
            "notes": "fixed overhead is a gate reservation, not measured occupancy",
        },
    ]
    write_csv(args.output_dir / "SCENE_COST_TABLE.csv", rows)

    result = {
        "schema": "task-e-scene-cost-analysis-v0.5",
        "status": "SCENE_TABLE_COMPLETE_PER_STRATUM_BYTES_MISSING",
        "source_sha256": cfg["source_sha256"],
        "pilot_strata": dict(sorted(strata.items())),
        "training_estimate": {
            "anchors": training_anchors,
            "scenario_payload_bytes": train_payload,
            "dataset_index_bytes_included_once": train_index,
            "manifest_and_directory_bytes_included_once": train_manifest_directory,
            "total_bytes": training_estimate,
            "hard_upper_bound": False,
            "stratum_resolved": False,
        },
        "development_actual": {
            "scenarios": dev_count,
            "post_exit_tree_allocated_bytes": dev_actual,
            "index_already_included": True,
        },
        "old_label_actual": {
            "published_recordings": int(old_receipt["published_count"]),
            "planned_recordings": 710,
            "allocated_bytes": old_label,
            "staging_empty_at_boundary": old_receipt["staging_entries"] == [],
            "scope": "recording-level legacy full-run writer; separate from new 81-frame anchor scenarios",
            "separate_existing_scene_trees_not_included": [
                "anchor_81_trial_v0_1",
                "anchor_backward_velocity_v0_1",
                "task_D_dev_smoke_2026-10-23_v2",
                "task_D_dev_anchors_2026-10-23_v1",
                "task_E_native_h5_cost_pilot_v0_1/scenarios"
            ],
        },
        "coexistence": {
            "persistent_estimated_bytes": persistent_coexistence,
            "observed_active_staging_bytes": observed_active_staging,
            "with_observed_active_staging_diagnostic_bytes": observed_temp_peak,
            "registered_fixed_overhead_bytes": fixed,
            "ledger_admission_total_bytes": ledger_reserved_peak,
            "scene_cap_bytes": int(cfg["registered"]["scene_cap_bytes"]),
        },
        "per_stratum_reconstruction": {
            "status": "BLOCKED_MISSING_PER_SCENARIO_ALLOCATED_BYTES",
            "ledger_granularity": "one aggregate commit task-e-shared-scenes32-v1 for all 32 scenes; no per-scene committed-byte rows are present locally",
            "locally_present": [
                "A pilot manifest with Q1-Q4, recording_id, actual_anchor_timestamp_us, and actual_anchor_token",
                "aggregate 32-scene payload/index/staging totals",
                "server output root path"
            ],
            "missing_existing_server_metadata": [
                "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_E_native_h5_cost_pilot_v0_1/scenarios/dataset_mapping.pkl",
                "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_E_native_h5_cost_pilot_v0_1/scenarios/dataset_summary.pkl",
                "per-file stat rows for the 32 sd_nuplan_v1.1_<actual_anchor_token>.pkl files: relative path, st_size, st_blocks"
            ],
            "minimal_read_only_query": "read dataset_mapping.pkl only to bind actual_anchor_token to relative file; collect stat -c '%n,%s,%b' for the 32 bound scenario files and compute allocated bytes as st_blocks*512; join to the local A pilot manifest by actual_anchor_token, then compute Q1-Q4 means and weight by A full quartile counts",
            "new_conversion_required": False,
        },
        "prior_scope": {
            "protocol_prior_bytes": int(cfg["registered"]["old_prior_bytes"]),
            "available_evidence_object": "legacy recording-level 710-recording full conversion",
            "not_directly_applicable_to": "new 81-frame anchor-scene layer",
            "approved_erratum_scope": "15-recording pilot only; explicitly does not cover full conversion or HDF5",
            "minimum_erratum_required": "bind §2.5's 0.779 TB prior explicitly to the legacy recording-level object; state that the new 81-frame anchor layer uses its own stratified per-scene pilot plus complete dev actual, while the 0.90 TB cap and 4 TB floor remain unchanged and the retained 120-recording legacy tree is separately charged",
        },
    }
    (args.output_dir / "SCENE_COST_ANALYSIS.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    report = f"""# Task E v0.5 — scene cost table correction

## Corrected arithmetic

The earlier {256190584192:,}-byte figure already contained the complete development tree. Adding development again produced the reported discrepancy. The corrected decomposition is:

- New 81-frame training layer point estimate: **{training_estimate:,} bytes**.
- Complete D development tree actual: **{dev_actual:,} bytes** for {dev_count:,} scenarios, including its index.
- New train+development total: **{new_train_dev:,} bytes**. Development is counted once.
- Retained old-label tree actual: **{old_label:,} bytes**.

The old-label value comes from the C production ledger entry and reconciles to the clean boundary receipt: **120 of 710 planned recordings**, no writer staging entries, {old_label:,} allocated bytes. It does not cover the two engineering-trial trees, accepted smoke, complete development tree, or Task E pilot scenarios; those remain separate rows in `SCENE_COST_TABLE.csv`.

Including every locally documented retained scene tree, the persistent coexistence estimate is **{persistent_coexistence:,} bytes**. Adding the pilot-observed active staging once gives a diagnostic peak of **{observed_temp_peak:,} bytes**. The registered 4 GiB fixed overhead is a ledger reservation rather than measured occupancy; substituting it for the observed staging gives **{ledger_reserved_peak:,} bytes** for conditional admission arithmetic.

Indexes are included exactly once: the training index is estimated from the 32-scene pilot, while the complete development and retained-tree actuals already contain their own indexes. No index is added again at the coexistence rows.

## Per-stratum scene cost

It cannot be reconstructed from the local delivery. The A pilot manifest has 8 anchors in each Q1-Q4 stratum and supplies the identity binding, but D retained only aggregate scene payload/index/staging bytes locally. Its ledger evidence is one aggregate commit, `task-e-shared-scenes32-v1`, for all 32 scenes; there are no per-scene committed-byte rows. No local file contains the 32 individual scenario file sizes.

The minimum read-only evidence is the existing server `dataset_mapping.pkl` and `dataset_summary.pkl` under `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_E_native_h5_cost_pilot_v0_1/scenarios`, plus `stat` metadata (`relative path`, `st_size`, `st_blocks`) for the 32 `sd_nuplan_v1.1_<actual_anchor_token>.pkl` files. Join `actual_anchor_token` to the local A pilot manifest, calculate allocated bytes as `st_blocks*512`, compute Q1-Q4 means, and weight by the A full quartile counts. No new conversion is needed. This query was not run because server access was excluded.

Until those rows are retrieved, the training figure is a balanced-pilot aggregate point estimate, not a hard bound or a registered stratum-resolved estimate.

## §2.5 prior scope

The local archive ties the approximately 0.779 TB prior lineage to the legacy recording-level full conversion, planned over 710 recordings. The later clean boundary stopped that object at 120 recordings and {old_label:,} bytes. The approved budget-semantics erratum applies only to its 15-recording pilot and explicitly does not cover full conversion or HDF5.

Therefore the 0.779 TB prior must not be used directly as evidence that the new 81-frame anchor layer fails. The minimum protocol correction is to bind the prior to the legacy recording-level object, define the new anchor-layer estimate from its own stratified per-scene pilot plus complete dev actual, and keep the 0.90 TB cap, 4 TB floor, and separate charging of the retained 120-recording tree unchanged.
"""
    (args.output_dir / "REPORT.md").write_text(report, encoding="utf-8")

    erratum = """# Minimum §2.5 scope erratum draft — not approved

The approximately 0.779 TB ScenarioNet prior in §2.5 applies to the legacy recording-level train+development conversion object and must not be treated as the occupancy estimate for the new 81-frame anchor-scene layer. The new layer shall use its own stratified per-anchor scene-cost pilot plus the complete development output actual. The 0.90 TB hard cap and 4 TB free-space floor are unchanged. The retained 120-recording legacy tree remains a separate committed charge within the same `scenes` ledger unless a later approved lifecycle decision authorizes reuse or deletion.
"""
    (args.output_dir / "MINIMUM_ERRATUM_DRAFT.md").write_text(erratum, encoding="utf-8")
    print(json.dumps({
        "training_estimate_bytes": training_estimate,
        "development_actual_bytes": dev_actual,
        "old_label_actual_bytes": old_label,
        "persistent_coexistence_bytes": persistent_coexistence,
        "per_stratum_status": "BLOCKED_MISSING_PER_SCENARIO_ALLOCATED_BYTES",
    }))


if __name__ == "__main__":
    main()
