# Fixed-15 pilot grid-coverage diagnostic (2026-10-23)

Status: **read-only diagnostic completed; not a Gate C eligibility result.** The running full conversion was not stopped, restarted, reprioritized, or modified. The converted-interval counts below are **provisional boundary estimates**, because the summary stores synthetic relative `ts`, not the absolute timestamp returned by `get_time_point(0)`.

## Access-cost check

The largest fixed-pilot shard tested was `2021.06.28.16.57.59_veh-26_04745_06261.db` (1,027,338,240 file bytes). A read-only SQLite scan of only `lidar_pc(token,timestamp,prev_token,next_token)` returned 30,320 rows in 0.090 s and caused 5,263,360 process `read_bytes`; it did not read the whole DB. The complete 134-shard audit subsequently read only `lidar_pc(token,timestamp)`, in `mode=ro`, `immutable=1`, `query_only=ON`, one process at `nice 19` / idle I/O. It took 3.432 s of query time and 131,686,400 process read bytes. The shared machine already had high `/proc/pressure/io` at the start; its ten-second averages fell during the bounded run (`some` 24.93 to 11.25, `full` 22.94 to 10.34). This does not prove zero interference, but the audit did not coincide with worsening pressure and was stopped after the bounded pass.

## Method and boundaries

- Nominal anchors use the frozen Unix-epoch phase: 2 s for the ten train-pool recordings and 15 s for the five development recordings.
- A nominal anchor maps to the nearest source observation, ties earlier, with `2*abs(delta_us) <= 50,000`.
- No source timestamps or converted intervals are joined across DB shards.
- `raw timestamp complete` requires every 0.1 s point in the requested window to be present in one shard.
- `converted interval upper bound` uses every published ScenarioNet summary's source token, `log_name`, its actual per-scenario extraction offset, and observed `ts` span; it is an upper bound, not a check of target/object/map validity. It did **not** assume every offset was zero.
- `converted + timestamp complete` requires both conditions in the same shard. It still does **not** establish target validity, object-valid masks, map validity, or final model-specific eligibility.
- The cap figure is only `min(cap, complete-count)`. It is a count ceiling, not a selected manifest: development selection/tie ordering and target validity remain unresolved; each train pilot recording is only a partial vehicle-day, whereas Cap500 is defined after merging every recording in that vehicle-day.

## Provisional aggregate result before cap

| Scope | Phase-mapped physical anchors | Raw complete `[-2,+3]` | Converted + raw complete `[-2,+3]` | Raw complete `[-2,+6]` | Converted + raw complete `[-2,+6]` |
|---|---:|---:|---:|---:|---:|
| Development, 5 recordings | 958 | 941 (98.2%) | 313 (32.7%) | 930 (97.1%) | 278 (29.0%) |
| Train, 10 recordings | 10,007 | 9,841 (98.3%) | 4,545 (45.4%) | 9,723 (97.2%) | 4,035 (40.3%) |
| Total | 10,965 | 10,782 (98.3%) | 4,858 (44.3%) | 10,653 (97.2%) | 4,313 (39.3%) |

The 15 envelopes generated 12,526 nominal grid points; 1,561 failed the nearest-source half-interval rule, leaving 10,965 deduplicated physical anchors. The raw source supports almost all requested windows after that mapping. The major loss is therefore the union of published ScenarioNet scenario intervals, not missing 0.1 s source timestamps.

## Per-recording result before cap

`phase` is the theoretical-grid count rejected by the half-interval nearest-source rule. `raw3/raw6` are physical anchors lacking a complete same-shard raw timestamp window. `scen3/scen6` are raw-complete anchors not contained by a published ScenarioNet interval under the provisional boundary reconstruction.

| Grid | Vehicle-day | Recording | Theory | Physical | Raw +3 | Scenario +3 | Raw +6 | Scenario +6 | Exclusions |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| dev15 | 2021.05.25_veh-47 | 2021.05.25.16.54.14_veh-47 | 367 | 320 | 311 | 67 | 309 | 62 | phase 47; raw3 9; scen3 244; raw6 11; scen6 247 |
| dev15 | 2021.05.28_veh-12 | 2021.05.28.12.36.49_veh-12 | 415 | 362 | 360 | 151 | 355 | 126 | phase 53; raw3 2; scen3 209; raw6 7; scen6 229 |
| train2 | 2021.06.09_veh-35 | 2021.06.09.12.06.35_veh-35 | 672 | 629 | 621 | 340 | 613 | 306 | phase 43; raw3 8; scen3 281; raw6 16; scen6 307 |
| train2 | 2021.06.09_veh-12 | 2021.06.09.19.40.26_veh-12 | 1,047 | 1,012 | 1,002 | 515 | 992 | 454 | phase 35; raw3 10; scen3 487; raw6 20; scen6 538 |
| train2 | 2021.06.28_veh-26 | 2021.06.28.16.57.59_veh-26 | 3,122 | 3,061 | 3,045 | 2,379 | 3,033 | 2,088 | phase 61; raw3 16; scen3 666; raw6 28; scen6 945 |
| dev15 | 2021.08.19_veh-45 | 2021.08.19.15.03.05_veh-45 | 155 | 125 | 125 | 43 | 122 | 40 | phase 30; raw3 0; scen3 82; raw6 3; scen6 82 |
| train2 | 2021.08.30_veh-40 | 2021.08.30.16.16.44_veh-40 | 822 | 602 | 589 | 282 | 582 | 253 | phase 220; raw3 13; scen3 307; raw6 20; scen6 329 |
| train2 | 2021.08.31_veh-08 | 2021.08.31.14.55.32_veh-08 | 831 | 747 | 731 | 287 | 719 | 272 | phase 84; raw3 16; scen3 444; raw6 28; scen6 447 |
| train2 | 2021.09.13_veh-45 | 2021.09.13.13.20.43_veh-45 | 1,709 | 1,350 | 1,322 | 184 | 1,302 | 159 | phase 359; raw3 28; scen3 1,138; raw6 48; scen6 1,143 |
| train2 | 2021.09.23_veh-53 | **2021.09.23.06.04.24_veh-53** | 881 | 737 | 717 | **18** | 701 | **16** | phase 144; raw3 20; scen3 699; raw6 36; scen6 685 |
| train2 | 2021.09.28_veh-28 | 2021.09.28.17.23.06_veh-28 | 557 | 468 | 450 | 42 | 440 | 38 | phase 89; raw3 18; scen3 408; raw6 28; scen6 402 |
| dev15 | 2021.09.30_veh-50 | 2021.09.30.07.54.03_veh-50 | 52 | 50 | 50 | 31 | 50 | 31 | phase 2; raw3 0; scen3 19; raw6 0; scen6 19 |
| train2 | 2021.09.30_veh-28 | 2021.09.30.19.04.00_veh-28 | 871 | 708 | 687 | 184 | 672 | 165 | phase 163; raw3 21; scen3 503; raw6 36; scen6 507 |
| train2 | 2021.10.05_veh-53 | 2021.10.05.07.31.14_veh-53 | 857 | 693 | 677 | 314 | 669 | 284 | phase 164; raw3 16; scen3 363; raw6 24; scen6 385 |
| dev15 | 2021.10.05_veh-28 | 2021.10.05.13.49.59_veh-28 | 168 | 101 | 95 | 21 | 94 | 19 | phase 67; raw3 6; scen3 74; raw6 7; scen6 75 |

The combined 44.3% is only a descriptive total over two different registered grids. It must not be interpreted as one common-stride population estimate: train uses 2 s and contributes 10,007 physical anchors; development uses 15 s and contributes 958.

## Source audit of the interval reconstruction

- `NuPlanScenario.scenario_name` is the initial lidar token. `get_scenarios_from_log_file` passes the queried token and timestamp as `initial_lidar_token` and `initial_lidar_timestamp`.
- The initial token is the event anchor, **not necessarily converted frame zero**. `extract_sensor_tokens_as_scenario` queries `[anchor_timestamp + extraction_offset, start + duration]`.
- The audit used each of the 3,089 summary entries' actual `scenario_extraction_info.extraction_offset`; it did not impose zero. In the observed configuration, named mapped scenarios commonly report `-3.0 s`, while the default/unknown mapping reports `0.0 s`.
- With `subsample_ratio=0.5`, the 20 Hz DB rows are queried inclusively and every second row in the selected window is retained. This produces nominal 10 Hz sequences.
- ScenarioNet writes `ts = i * scenario.database_interval`, so summary `ts` is a synthetic relative sequence. It does not store the absolute first/last frame timestamps. The present interval estimate uses requested start `anchor+offset`; the true first row is the earliest timestamp at or after that boundary and may differ by up to one native interval. Therefore the scenario counts and 39–44% rates are provisional near interval boundaries.
- `native_interval_us=50,000` follows the actual nuPlan implementation's `_database_row_interval=0.05 s`; the grid matcher used the frozen integer half-interval rule and earlier-timestamp tie break.
- Every raw-window and scenario-window test was constrained to one DB shard. No timestamps were joined across shards and no two scenario intervals were stitched to satisfy one window.

Actual source evidence is saved in `ANCHOR_TIME_SEMANTICS_SOURCE_2026-10-23.json`; the complete executable audit is `audit_pilot_grid_coverage.py`.

## Interpretation

Subject to the small boundary uncertainty above, this strongly rejects the informal assumption that the current event-centered ScenarioNet output gives near-complete coverage of the frozen time-grid anchors. Even though the raw lidar timeline supports about 97–98% of mapped diagnostic windows, the provisional published-interval coverage is 44.3% (`[-2,+3]`) or 39.3% (`[-2,+6]`). This is a coverage finding, not a claim that excluded anchors have zero scientific benefit.

For the development pilot, every recording has at least 20 interval-and-timestamp-complete anchors for `[-2,+3]`; for `[-2,+6]`, one recording has only 19. That does not establish the final max-20 list because target validity and the exact post-eligibility selection have not been checked. For training, the pilot cannot establish full vehicle-day Cap500 because it contains only one partial recording per sampled vehicle-day.

The next scientific decision is therefore not to reinterpret the existing 3,089 event scenarios as the registered grid. A downstream cache/anchor-manifest step must explicitly enumerate the frozen nominal grid, preserve rejection reasons, map physical anchors without cross-shard stitching, and only then apply target validity and caps. No such manifest was generated by this diagnostic.
