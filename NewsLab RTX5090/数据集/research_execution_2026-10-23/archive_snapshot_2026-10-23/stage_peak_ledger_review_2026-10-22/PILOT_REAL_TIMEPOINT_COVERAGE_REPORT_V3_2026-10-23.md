# Fixed-15 pilot real-timepoint coverage V3 — 2026-10-23

Status: **timestamp-level necessary-condition audit completed. Not Gate C.** Decision rules were recorded before this result in `COVERAGE_RECOMPUTATION_DECISION_RULES_V2_2026-10-23.md` (SHA-256 `a4f2a28f54664b38c0f15e7a9210521b4a38170611904006505e901da8f6224b`). The rules were written after the earlier provisional 39–44% result had been seen and are not a frozen-protocol amendment.

The running full conversion was not paused, signalled, restarted, reprioritized, or modified.

## Exact reconstruction checks

- Rebuilt scenarios with the actual installed `get_nuplan_scenarios`, the same logs and filter, and read every frame timestamp through `NuPlanScenario.get_time_point(i)`.
- All **3,089 / 3,089** published summaries matched one reconstructed scenario and had identical API-token, API-timepoint, and summary lengths. Unresolved scenarios: **0**.
- Every reconstructed sequence was strictly increasing. Adjacent 10 Hz gaps all satisfied the declared half-native deviation rule; rejected gaps: **0**.
- Summary `ts=i*0.1` is synthetic: its maximum absolute deviation from the true relative timestamp was **7,825 us**. It was not used as the main coverage timeline.
- Actual first frame occurred 0–50,033 us after the requested `event_timestamp + extraction_offset`; actual last frame preceded the requested inclusive end by 0–100,080 us.
- Source anchor mapping used fixed `native_interval_us=50,000` and inclusive `2*abs(delta)<=50,000`, i.e. **25,000 us**. It was not changed to a 10 Hz tolerance or estimated from observed jitter.
- Main `C` requires the source-mapped `actual_anchor_timestamp_us` to be an **exact integer timestamp member** of one real scenario sequence and that the full window lies within that same sequence with valid adjacent 10 Hz timing. No shard/scenario/gap stitching.

Runtime cost: 107.1 s, process `read_bytes` 92,512,256. I/O pressure ten-second averages fell during the bounded pass. The first attempt failed before scenario access because two launcher environment variables were absent; the successful pass used exactly the launcher’s existing `NUPLAN_DATA_ROOT` and `NUPLAN_MAPS_ROOT` values.

## Split-level main result

`T` is the raw 20 Hz timestamp-qualified diagnostic reference set. It is not promoted to the formal target/source-eligible population. `C` is its exact-anchor, one-real-scenario complete subset.

| Split | Window | `|T|` | `|C|` | `C/T` | Exact anchor absent | Exact anchor present but window incomplete |
|---|---|---:|---:|---:|---:|---:|
| Train, 2 s grid | `[-2,+3]` | 9,841 | 3,378 | 34.33% | 5,915 | 548 |
| Train, 2 s grid | `[-2,+6]` | 9,723 | 2,790 | 28.69% | 5,797 | 1,136 |
| Development, 15 s grid | `[-2,+3]` | 941 | 236 | 25.08% | 665 | 40 |
| Development, 15 s grid | `[-2,+6]` | 930 | 196 | 21.08% | 654 | 80 |

The train and development percentages must remain separate because they use different grids. Across both, only as a descriptive checksum, `[-2,+3]` is 3,614/10,782 and `[-2,+6]` is 2,986/10,653.

The exact-anchor result is lower than the superseded provisional interval-containment estimate. The diagnostic-only interval counts were 4,860 (`[-2,+3]`) and 4,314 (`[-2,+6]`); ±50 ms nearest-anchor diagnostics were 4,296 and 3,708. Neither is the main result.

## Per-recording main result

| Grid | Vehicle-day | Recording | Theory | Physical | T +3 | C +3 | Anchor absent +3 | Window short +3 | T +6 | C +6 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev15 | 2021.05.25_veh-47 | 2021.05.25.16.54.14_veh-47 | 367 | 320 | 311 | 45 | 252 | 14 | 309 | 40 |
| dev15 | 2021.05.28_veh-12 | 2021.05.28.12.36.49_veh-12 | 415 | 362 | 360 | 117 | 227 | 16 | 355 | 92 |
| train2 | 2021.06.09_veh-35 | 2021.06.09.12.06.35_veh-35 | 672 | 629 | 621 | 267 | 310 | 44 | 613 | 221 |
| train2 | 2021.06.09_veh-12 | 2021.06.09.19.40.26_veh-12 | 1,047 | 1,012 | 1,002 | 355 | 580 | 67 | 992 | 292 |
| train2 | 2021.06.28_veh-26 | 2021.06.28.16.57.59_veh-26 | 3,122 | 3,061 | 3,045 | 1,711 | 1,042 | 292 | 3,033 | 1,396 |
| dev15 | 2021.08.19_veh-45 | 2021.08.19.15.03.05_veh-45 | 155 | 125 | 125 | 32 | 90 | 3 | 122 | 26 |
| train2 | 2021.08.30_veh-40 | 2021.08.30.16.16.44_veh-40 | 822 | 602 | 589 | 208 | 347 | 34 | 582 | 178 |
| train2 | 2021.08.31_veh-08 | 2021.08.31.14.55.32_veh-08 | 831 | 747 | 731 | 252 | 449 | 30 | 719 | 218 |
| train2 | 2021.09.13_veh-45 | 2021.09.13.13.20.43_veh-45 | 1,709 | 1,350 | 1,322 | 149 | 1,150 | 23 | 1,302 | 125 |
| train2 | 2021.09.23_veh-53 | **2021.09.23.06.04.24_veh-53** | 881 | 737 | 717 | **14** | 701 | 2 | 701 | **12** |
| train2 | 2021.09.28_veh-28 | 2021.09.28.17.23.06_veh-28 | 557 | 468 | 450 | 37 | 409 | 4 | 440 | 32 |
| dev15 | 2021.09.30_veh-50 | 2021.09.30.07.54.03_veh-50 | 52 | 50 | 50 | 25 | 20 | 5 | 50 | 22 |
| train2 | 2021.09.30_veh-28 | 2021.09.30.19.04.00_veh-28 | 871 | 708 | 687 | 138 | 530 | 19 | 672 | 109 |
| train2 | 2021.10.05_veh-53 | 2021.10.05.07.31.14_veh-53 | 857 | 693 | 677 | 247 | 397 | 33 | 669 | 207 |
| dev15 | 2021.10.05_veh-28 | 2021.10.05.13.49.59_veh-28 | 168 | 101 | 95 | 17 | 76 | 2 | 94 | 16 |

These loss reasons are mutually exclusive after membership in `T`: exact anchor absent; exact anchor present but insufficient same-scenario window; covered. There were no unresolved-sequence anchors. Exact-anchor overlap across multiple scenarios occurred for 2,485 physical anchors and was deduplicated by physical anchor key.

## Type/length and coordinate checks

- The actual type × length cross-tab confirms: all **692** `unknown` scenarios are length 200/201 (324/368), and every length-200/201 scenario is `unknown`. This is a direct cross-tab, not an inference from equal marginal totals.
- One existing published scenario per recording (15 total) was checked against `parse_ego_vehicle_state_trajectory` using the actual iteration-0 ego center. Stored position and heading arrays were `float64`; all 15 were bitwise `array_equal`, with maximum absolute error 0.0. This is a bounded sample check, not all 3,089 scenarios.
- Actual converter source centers positions at `scenario.get_ego_state_at_iteration(0)`, calls `extract_traffic`, obtains route roadblock IDs with optional correction, and queries map objects within radius 500 m. It does not directly call `get_mission_goal`; invalid-goal removal occurs upstream in scenario filtering.

## Scientific interpretation and remaining boundary

The current event-centered ScenarioNet inventory has substantial additional timestamp-level loss relative to the raw diagnostic grid. This result does **not** by itself prove which filter caused each absent anchor. First/last-scene removal, invalid-goal filtering, same-type 10 s filtering, phase mapping, and event candidate construction must be attributed from their actual stages, with overlap reported; they are not inferred from the final deficit.

No automatic pause, slicing change, or new population follows. Training is reported before Cap500 because this pilot contains partial vehicle-days. Development max-20 retained IDs cannot be signed until the formal source-eligible set and ordering are available. Target validity, object masks, map coverage, model-cache preprocessing, and formal source population remain unverified, so Gate C is not passed.
