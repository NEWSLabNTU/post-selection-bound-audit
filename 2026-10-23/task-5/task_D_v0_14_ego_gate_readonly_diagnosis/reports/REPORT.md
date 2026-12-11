# Task D v0.14 — read-only diagnosis of the AutoBot ego gate

## Result

The expected number of ego **training targets** in the frozen eight-anchor sample is 7, not 8. All 292 expected training-target triples were present in the AutoBot H5, including those seven ego targets. The failure was caused by a checker predicate that required every scene's `metadata.sdc_id` to also appear as a training target.

No code, H5, ledger record, reservation, or production process was changed. The gate was not retried and neither HELD token was closed.

## 1. A's frozen training targets

The eight frozen target lists were compared directly with A's final registered 2-second list, SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`. All eight lists and their ordering match exactly. They contain 292 targets in total and exactly seven literal `ego` targets.

The one anchor without an ego training target is:

- recording: `2021.08.18.06.42.12_veh-51`
- actual anchor timestamp: `1629269771999923`
- A eligible targets: 30

A's existing exclusion table, SHA-256 `c68bc38adb8e844ee04bb832f89be732d2ce6dc0a5406f6b3ff5e36824748efe`, gives one reason for this ego:

- `trajectory_filter_vehicle_moving_distance_lt_2m`
- moving distance: `0.0036178517739862181 m`
- valid length / track length: `81 / 81`
- anchor valid: true
- future valid frames: 60

This is a normal training-target exclusion under A's frozen training rule. It is not a missing or corrupt track.

## 2. What the 292-triple comparison proves

`run_sample_h5_gate.py` builds expected triples from A's `eligible_vehicle_track_ids_json`. It maps the literal target `ego` to each scene's `metadata.sdc_id`, then reads every H5 record and compares `(recording_id, actual_anchor_timestamp_us, center_objects_id)` counters.

The actual gate report shows:

- expected targets: 292
- actual targets: 292
- missing: 0
- unexpected: 0
- duplicates: 0

For the seven anchors whose A target list contains `ego`, `actual_exact_count` for the corresponding `metadata.sdc_id` is 1. Therefore the exact 292-triple match includes all seven expected ego training targets.

The checker then separately appended all eight scenes to an ego-evidence list and required `actual_exact_count == 1` for every scene. That extra condition is incorrect for training acceptance: the eighth scene has a readable `sdc_id`, but A did not designate that ego as a training target.

## 3. Scene identity versus training-target identity

All eight scenario pickle metadata records were successfully read. The gate report contains a `scenario_id` and `metadata_sdc_id="ego"` for every scene, including the excluded-ego scene.

That proves the ego identity mapping is available for all eight scenarios. It does not imply that all eight egos satisfy A's training-target filter or must appear as H5 center-object records.

This gate exercised the training preprocessing path with `only_train_on_ego=false`. It did not run A's independent ego evaluation entry. A's ego evaluation rule does not use the 2 m movement threshold or the training full-window validity ratio, so the training exclusion cannot be reused as an ego-evaluation exclusion. No per-anchor ego-evaluation result was produced or claimed here.

## 4. Reusing the existing H5

The existing AutoBot output can be reassessed without rerunning `process_data_chunk` and without modifying the H5. The writer completed preprocessing, wrote `0.h5`, reopened it, counted all 292 identities, wrote `file_list.pkl` and `gate_report.json`, and only then failed the extra eight-of-eight ego assertion.

A future read-only re-evaluator can bind to:

- H5 SHA-256 `9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80`
- frozen sample SHA-256 `82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb`
- A registered-list SHA-256 above
- a reviewed checker version/hash

It should require ego target identity only for the seven anchors whose A frozen target list includes ego, while independently requiring all eight scene metadata identities to be readable. Any new result should be a new report; the existing failed report and H5 must not be overwritten.

## 5. Ledger status and correct finalization semantics

The existing AutoBot reservation is:

- token: `c7544df5afc64bd6982c8eba301bb34e`
- state: `HELD`
- reserved: `1,073,807,360 B`
- actual/output allocation: `200,314,880 B`
- output root: `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12`

The output is reusable evidence but is not approved for training while the reservation remains HELD.

Current v1.2 `commit`, `authorize_write`, and `extend` all require an ACTIVE reservation. There is no reactivate/resume transition. `close-held` instead creates an artifact with `HELD_RESIDUAL_COMMIT` provenance and changes the reservation to `CLOSED_RESIDUAL`; that is residual accounting, not acceptance of a training artifact. It must not be presented as an approved production commit.

The smallest correct recovery therefore needs separate approval for:

1. the corrected read-only acceptance predicate described above;
2. a read-only re-evaluation of the existing H5, with no preprocessing or H5 rewrite; and
3. a narrow, tested ledger finalization path for this exact HELD token after successful revalidation, with production-acceptance provenance. This is a new ledger transition because v1.2 has no valid HELD-to-COMMITTED path.

The new token must not be folded into the old zero-write-token exception. If the output is rejected instead of accepted, `close-held` may account it as residual, but that would deliberately leave it unapproved for training.

## Evidence status

- A expects seven ego training targets: **proved**.
- Exact exclusion reason for the eighth ego: **proved from A's existing exclusion table**.
- All 292 expected triples, including the seven expected egos, are present: **proved by the existing H5-derived gate report**.
- All eight scene metadata `sdc_id` values are readable: **proved by the same report**.
- Existing H5 can be read-only reassessed: **proved from the completed writer sequence and preserved H5/report hashes**.
- Existing v1.2 can directly approve/commit the HELD artifact: **disproved by the active-only state machine**.
- Ego evaluation eligibility/result for this anchor: **not run and not claimed**.

