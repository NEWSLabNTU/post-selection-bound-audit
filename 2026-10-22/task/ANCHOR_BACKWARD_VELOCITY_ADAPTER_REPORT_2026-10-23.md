# 81-frame anchor adapter: backward ego velocity finite regression

Status: **finite engineering regression passed; not a production/frozen-protocol approval**.

## Implemented deviation

The isolated adapter wraps ScenarioNet's real `convert_nuplan_scenario`, then replaces only the SDC velocity with a backward difference in the same scenario coordinate system:

`v[i] = (p[i] - p[i-1]) / ((timestamp_us[i]-timestamp_us[i-1])/1e6)`, for `i >= 1`; frame 0 copies frame 1. It uses integer SDK timestamps, rejects a non-positive/large gap through the candidate engineering interval 0.05--0.15 s, and rejects either invalid endpoint. It does not change position, heading, non-SDC tracks, maps, or timestamps. The interval is a fail-closed implementation guard, not a newly frozen scientific tolerance.

This removes the standard converter's forward-position reference at the prediction anchor. It does **not** make every historical feature strictly causal: frame 0 intentionally copies the velocity computed from frames 0 and 1. Bidirectional smoothing elsewhere has not been established and is not claimed.

## Tests and finite run

- Unit tests: 3/3 passed: actual-dt and first-frame copy; future-position perturbation leaves earlier backward velocities unchanged; gap/invalid pairs fail closed.
- Fixed manifest: 15 recordings, 30 scenarios (15 overlap + 15 preselected stress), selection SHA-256 `750c3909ac7d435eea99418d4e13260921a8327a459ab355b6c6e4d633317bb2`.
- Result: 30/30 published, 0 failed, 98,083,567 logical bytes, stderr empty, 31 s server wall time.
- Every output had 81 iterations and the pre-registered exact frame-20 token/timestamp and sequence hashes. Observed adjacent 10 Hz gaps ranged 99,865--100,114 us.
- `ScenarioDescription.update_summaries` was called after velocity replacement and before serialization; summaries therefore cover exactly 81 frames.
- Stress coverage in this fixed manifest: 15 missing-goal-at-anchor; 18 edge-scene labels (overlap included); 0 empty/None route examples. Empty route remains untested rather than being replaced by a favorable sample.
- Disk free after run: 8,402,413,858,816 bytes (>4 TB floor).

## Downstream/source audit

- Real UniTraj `base_dataset.py` SHA-256: `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`.
- Formal candidate config used by the existing finite preprocessing harness has `object_type: [VEHICLE]`. `get_interested_agents` enforces this list. `trajectory_filter` itself accepts VEHICLE/PEDESTRIAN/CYCLIST and excludes VEHICLE moving distance <2 m, valid ratio <0.5, and current-invalid tracks. Therefore VEHICLE-only is a config constraint, not an intrinsic filter property.
- `only_train_on_ego=true` bypasses `trajectory_filter` and selects the SDC as VEHICLE. Training target filtering must not be reused as ego evaluation eligibility without an explicit registered rule.
- UniTraj consumes `map_polylines`, `map_polylines_mask`, centers, direction, previous point, and one-hot type. It crops per target using the configured map range and top-k road selection. This finite run did not establish complete semantic/topological equivalence; only the model-consumed contract and the need for per-target containment were verified at source level.
- The current 15-recording trial cannot estimate the registered full-dev prevalence of stationary ego windows. Also, the filter's `<2 m` full-window displacement rule is not equivalent to zero speed. Full-dev source-side counting and a decision to stratify/report versus register an eligibility rule remain a scientific decision; no population rule was frozen here.

## Remaining acceptance gaps

1. A real end-to-end UniTraj tensor perturbation regression should confirm that changing positions strictly after the anchor cannot alter the model history tensor or selector history features; the finite unit test proves this for the adapter's backward-velocity calculation, not every downstream feature constructor.
2. Per-target map containment and a small source-ID semantic/topology trace are still pending; comprehensive map auditing is explicitly out of scope.
3. Other derived quantities were source-audited only to the extent visible in UniTraj. Velocity is rotated into target coordinates and acceleration channels may be masked/configured; no unverified claim is made that every external feature pipeline is free of forward-looking smoothing.
4. This is an isolated adapter candidate. No full conversion, model cache generation, training, or registered-population change was run.

## Integrity

- `anchor_backward_velocity_adapter.py`: `dfd4b3b66977fbf01f4f640022651c99953d610c52a5370023d7eccd510f4f25`
- `run_anchor_81_backward_trial.py`: `f01d3981c10bcb987f858ab3962ad0a94160886f6d9fe8f0292ab65d8f56f1e9`
- `test_anchor_backward_velocity_adapter.py`: `cf427becd0763223cca108864154add1f72b11128ce8c5397886bf29794c869c`
- `trial_result.json`: `954de050daf9d2cb11ed05e89e553610461ae14228e30506630294766a4600c8`
