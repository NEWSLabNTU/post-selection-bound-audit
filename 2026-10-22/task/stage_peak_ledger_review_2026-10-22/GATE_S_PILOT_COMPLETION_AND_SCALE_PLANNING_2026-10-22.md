# Gate S pilot completion and scale-planning note

Status: **pilot engineering acceptance passed, with scientific/downstream scope limitations**. This note does not authorize full conversion, model-cache generation, Gate C, GPU work, training, or access to confirmation/sealed data.

## What is verified

- The fixed 15-recording pilot completed in its registered order: 15 starts, 15 completes, no skip or replacement.
- The 134 registered input shards total 14,833,389,568 bytes and match the logged per-recording inputs.
- The published recording identities exactly match the fixed list; the budget ledger has 15 published entries, zero reservations, and an empty staging directory.
- All 15 recording manifests reference present regular files with matching sizes. Summary, mapping, and scenario-file counts close for every recording.
- Total: 3,089 scenarios; 15,586,987,366 logged output bytes; 15,586,991,142 writer-tree logical bytes; 15,593,435,136 allocated file bytes.
- Recorded conversion time sums to 7,363.653 s; approximate start-to-final-log wall time is 7,472.732 s. The original background launcher did not persist the shell exit code.
- A deterministic sample of one scenario from each recording was loaded through MetaDrive's `read_dataset_summary` and `read_scenario_data(centralize=True)`, not merely `pickle.load`. All 15 passed `ScenarioDescription.sanity_check(..., valid_check=True)`.
- For those 15 samples, summary/mapping paths resolved inside the corresponding recording, timestep and scenario lengths matched, track `valid` arrays matched the scenario length, and all timestep deltas were positive with median approximately 0.1. Coordinate metadata was `right-handed`.

## What is not verified

- The MetaDrive/schema check covers 15 deterministic samples, not all 3,089 scenarios. It does not prove map semantics, coordinate correctness, agent identity, or numerical trajectory correctness for every scenario.
- The official MetaDrive sample report recorded `dataset=None` because that report queried the wrong return layer. A direct read through the exact ScenarioNet functions imported by UniTraj (`read_dataset_summary` and `read_scenario`) shows that the loaded scenario metadata contains `dataset="nuplan"` and `metadrive_processed=False`; the summary entry contains the same values. UniTraj copies `scenario['metadata']` into its internal record and later requires `info['dataset']` to construct `dataset_name`, so the required field is present at the correct schema location. `metadrive_processed` is not referenced anywhere in the inspected UniTraj repository and `False` is therefore not a compatibility failure for this entry point.
- The exact ScenarioNet read path used by UniTraj is read-only: it resolves the summary mapping and calls `read_scenario_data` on the mapped pickle. In contrast, instantiating UniTraj `BaseDataset` with `use_cache: false` is **not** a read-only smoke test: it creates `cache_path`, a working-directory `tmp`, multiprocessing workers, HDF5 files and `file_list.pkl`. No BaseDataset/cache build was run in this review.
- The loaded sample has 150 timestamps, `sample_rate=0.1`, and first timestamps `0.0, 0.1, 0.2`. UniTraj's repository default is `past_len=21`, `future_len=60`, `trajectory_sample_interval=1`, documented as 2.1 s history and 6 s future. Thus the repository default is internally consistent with 10 Hz input and performs no resampling. This is a compatibility finding, **not** a lock on the frozen experiment configuration: the eventual history/future horizon and any resampling rule still need to be bound by the approved scientific configuration hash.
- No end-to-end UniTraj model-cache build, Gate C check, frozen-predictor inference, scientific estimand calculation, GPU run, or training has been performed.
- No exhaustive re-hash of the 15.6 GB output was performed. Confirmation and sealed data were not opened.
- Passing these checks does not prove the scientific protocol is correct and does not turn the old strict-physical Gate F interpretation into PASS.

## Ten split-by-city pilot layers and mechanical ratio planning

The full registered train/development boundary contains 710 recordings, 6,887 shards, and 784,557,981,696 input bytes. The table applies each layer's pilot aggregate output/input, scenario/input, and elapsed/input ratios to that layer's **known registered input bytes**. These are scheduling point estimates, not confidence intervals or hard limits.

| Layer | Full recordings | Full input GB | Pilot n | Point output GB | Point scenarios | Point hours |
|---|---:|---:|---:|---:|---:|---:|
| development / Boston | 18 | 5.09 | 1 | 6.02 | 1,589 | 0.25 |
| development / Las Vegas | 71 | 195.09 | 1 | 171.90 | 30,072 | 10.28 |
| development / Pittsburgh | 21 | 5.72 | 1 | 6.59 | 3,148 | 0.37 |
| development / Singapore | 23 | 3.89 | 1 | 30.77 | 5,525 | 1.14 |
| development / city unverified | 13 | 30.23 | 1 | 12.48 | 2,032 | 0.80 |
| train / Boston | 117 | 32.84 | 2 | 26.08 | 5,294 | 1.32 |
| train / Las Vegas | 161 | 414.50 | 2 | 445.55 | 74,190 | 28.32 |
| train / Pittsburgh | 119 | 30.85 | 2 | 36.30 | 14,140 | 1.62 |
| train / Singapore | 134 | 24.39 | 2 | 53.60 | 13,430 | 2.19 |
| train / city unverified | 33 | 41.95 | 2 | 62.40 | 11,496 | 15.62 |
| **Total point estimate** | **710** | **784.56** | **15** | **851.68** | **160,916** | **61.91** |

The point estimator is mechanical: within each of the ten split-by-city layers, compute `sum(pilot output) / sum(pilot input)` (and the analogous scenario/input and elapsed/input ratios), multiply by that layer's exact registered input bytes, then sum the ten layer contributions. Sampling is only 1 recording in each development layer and 2 in each train layer. The largest output contributions are train/Las Vegas (445.55 GB), development/Las Vegas (171.90 GB), train/city-unverified (62.40 GB), and train/Singapore (53.60 GB).

The pilot is extremely heterogeneous: individual output/input and elapsed/input ratios vary sharply, and each development layer has only one pilot recording. As a non-probabilistic sensitivity calculation, applying global per-recording 10th/50th/90th percentile ratios to all registered input yields roughly:

- output: 321 GB / 853 GB / 2.70 TB;
- conversion time under the observed shared-server conditions: 16.1 h / 51.4 h / 188.6 h;
- scenarios: 58 thousand / 172 thousand / 769 thousand.

These ranges are not uncertainty intervals, capacity guarantees, or protocol bounds. In particular, the 15-recording maximum must not be promoted to a full-conversion hard upper bound.

The ~61.91 h estimate is for processing the entire registered 710-recording train/development boundary, so it includes the 15 pilot recordings; it excludes UniTraj cache generation, model inference/training, oracle calculations and later scientific analysis. It is not a remaining-time estimate or a guaranteed duration. Reusing the 15 existing outputs instead of reprocessing them is permissible only after the full-run plan mechanically verifies the same converter source/config hashes, mapping/layout semantics, registered identity and artifact manifests; this review did not establish that equivalence, so the planning number conservatively treats the full pool as a fresh conversion.

At the last preflight the project filesystem had about 8.65 TB available. Both the 851.68 GB point estimate and even the 2.70 TB empirical sensitivity value would arithmetically leave more than 4 TB at that snapshot, but neither is a hard upper bound, other users can consume the shared disk concurrently, and downstream caches are excluded. Therefore this is **not** a full-budget PASS. A full run must retain the 4 TB available-space checkpoint as a live admission/stop condition before each recording, with a separately approved full-run output envelope; it must stop the whole run rather than skip or substitute a recording.

## Minimum decision package before full train/development conversion

1. Bind the approved scientific history/future horizon and sampling interval to a configuration hash. The ScenarioNet read layer and required `dataset` metadata are compatible, but an end-to-end UniTraj BaseDataset run necessarily writes HDF5/cache products and belongs to the separately budgeted cache stage; do not disguise it as a read-only smoke test.
2. Approve a **new full-conversion** output root and budget. The pilot-only 120 GB logical limit does not authorize or fit full conversion. Use the exact registered 784.56 GB input plus an explicitly approved planning envelope informed by the stratified point estimate and sensitivity analysis; retain the 4 TB checkpoint rule and live free-space stop.
3. Approve a scheduling envelope for a shared server. The pilot's ~2.08 h wall time included severe shared-disk contention; the full run point estimate is ~62 h with a very broad empirical sensitivity range. Continue single-process, CPU-only, nice 19/idle I/O unless separately changed with an explicit reversible trial.
4. Preserve the 710-recording registered identities and stage-by-stage accounting. Any failure stops the run; do not skip or substitute a recording.
5. Treat model-cache production, Gate C, and later scientific analysis as separate stages with their own configuration hashes, storage budgets, and acceptance checks.

Evidence:

- `GATE_S_PILOT_FINAL_VALIDATION_REPORT_V0_1.json`, SHA-256 `fa141a45c36ded8be7f3191b35010d5d2cdfde9c3a10712d89d8716b0e9f5a7b`.
- `GATE_S_METADRIVE_SAMPLE_VALIDATION_V0_1.json`, SHA-256 `508836d78bdaed7f58b630e424021e85a324496acd8ea57ac841ae5e826aab31`.
- UniTraj source inspected at Git `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`: `unitraj/datasets/base_dataset.py` and `unitraj/configs/config.yaml`; ScenarioNet loader module `/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/common_utils.py`.
