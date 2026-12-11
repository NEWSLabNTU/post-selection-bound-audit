# 81-frame anchor-scene trial design v0.1

Date: 2026-10-23 UTC  
Status: read-only design candidate; **not** a frozen protocol, conversion manifest, or execution authorization. No server connection or conversion was made while preparing this document.

## 1. Purpose and fixed scope

Use only the fixed 15 Gate-S pilot recordings to test whether an anchor-centered, 81-frame (10 Hz) `NuPlanScenario` can be constructed without the old builder/filter imposing additional time coverage loss. The intended engineering sample is at most two anchors per recording:

1. one **overlap** anchor already in V4 set `C` for `[-2,+6]`, so the old and new construction can be compared at the same source anchor;
2. one **stress** anchor, if present, carrying one or more of: missing mission goal, membership in the first/last two DB scenes excluded by the old filter, or empty route.

Absence of a stress candidate is a result (`NO_STRESS_CANDIDATE`), not permission to substitute a convenient anchor. This is a targeted engineering sample, not a representative scientific population and not a replacement for the registered anchor grid.

## 2. Facts already established locally

The V4 reconstruction used the native 20 Hz `MergedPointCloud` time line, the registered nearest-source rule with inclusive 25,000 us tolerance, and real `NuPlanScenario.get_time_point(i)` sequences. The V4 file stores only per-recording aggregates, not the anchor identities. Every recording nevertheless has at least one `[-2,+6]` old-`C` candidate:

| Split | Recording | V4 old-C count (`[-2,+6]`) | Raw-time-qualified `T` | Old scenarios | Overlap slot | Stress slot |
|---|---|---:|---:|---:|---|---|
| dev | `2021.05.25.16.54.14_veh-47` | 40 | 309 | 237 | candidate existence proven; identity pending | pending read-only enumeration |
| dev | `2021.05.28.12.36.49_veh-12` | 92 | 355 | 466 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.06.09.12.06.35_veh-35` | 221 | 613 | 137 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.06.09.19.40.26_veh-12` | 292 | 992 | 211 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.06.28.16.57.59_veh-26` | 1,396 | 3,033 | 969 | candidate existence proven; identity pending | pending read-only enumeration |
| dev | `2021.08.19.15.03.05_veh-45` | 26 | 122 | 151 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.08.30.16.16.44_veh-40` | 178 | 582 | 145 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.08.31.14.55.32_veh-08` | 218 | 719 | 176 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.09.13.13.20.43_veh-45` | 125 | 1,302 | 74 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.09.23.06.04.24_veh-53` | 12 | 701 | 7 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.09.28.17.23.06_veh-28` | 32 | 440 | 22 | candidate existence proven; identity pending | pending read-only enumeration |
| dev | `2021.09.30.07.54.03_veh-50` | 22 | 50 | 127 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.09.30.19.04.00_veh-28` | 109 | 672 | 92 | candidate existence proven; identity pending | pending read-only enumeration |
| train | `2021.10.05.07.31.14_veh-53` | 207 | 669 | 170 | candidate existence proven; identity pending | pending read-only enumeration |
| dev | `2021.10.05.13.49.59_veh-28` | 16 | 94 | 105 | candidate existence proven; identity pending | pending read-only enumeration |

Therefore exactly 15 overlap slots are feasible. Exact overlap token/timestamp identities and all stress slots remain **unresolved** because the existing V4 artifact did not persist anchor-level rows.

The deployed API/source evidence also establishes:

- `NuPlanScenario` accepts an explicit `ScenarioExtractionInfo` and builds `_lidarpc_tokens` through `extract_sensor_tokens_as_scenario`.
- `subsample_ratio=.5` implies `database_interval=.1` seconds and an every-second-row query.
- The token query is restricted to one sensor/channel and a closed timestamp interval, ordered by timestamp, then takes row numbers 1, 3, 5, ... .
- `get_time_point(i)` resolves the actual DB timestamp of the selected token.
- ScenarioNet `convert_nuplan_scenario` does **not** call `get_mission_goal()`. It does call `get_route_roadblock_ids()` for the scenario's initial token, catches route-correction exceptions, and uses the route list to label map elements. A route result of `None` fails the API assertion; an empty list is distinct and should be exercised as an engineering case.
- The converter centers output at iteration-0 ego position and clips/query-maps within radius 500. Thus raw old/new ScenarioNet coordinates are not a valid equality comparison when their iteration-0 frames differ.

## 3. Candidate universe and deterministic selection

### 3.1 Eligible raw anchor

For each registered grid anchor, use the already registered source-side mapping:

1. choose the nearest native 20 Hz observation with earlier-timestamp tie break;
2. require `2 * abs(observation_us - grid_us) <= 50,000`;
3. deduplicate by `(recording_id, actual_anchor_timestamp_us)`;
4. within a single DB shard and the same `MergedPointCloud` sensor, require raw ordered rows `i-40 ... i+120` (161 rows) with the already used native-gap rule;
5. never stitch across DB shards or synthesize/pad a missing row.

This raw window is `[-2,+6]` about the 20 Hz anchor. Sampling rows `0,2,...,160` produces 81 nominal 10 Hz frames, and sampled frame 20 is raw row 40, the original anchor.

### 3.2 Overlap slot

Within each recording, define `old_C6(anchor)` exactly as V4: the actual anchor is an exact frame of at least one reconstructed old scenario and the same old scenario contains the full real-time `[-2,+6]` sequence. Select the lexicographically first tuple

```text
(actual_anchor_timestamp_us, anchor_token_hex, old_log_name, old_scenario_token)
```

among `old_C6` anchors. If more than one old scenario contains the same anchor, the last two fields choose the comparison scenario deterministically; retain all overlap identities in an audit field. Current aggregates prove this slot exists in all 15 recordings but do not identify it.

### 3.3 Stress slot

For every raw-eligible anchor other than the overlap selection, record these independent labels:

- `missing_goal_at_anchor`: mission goal query for the original anchor token is `None`;
- `missing_goal_at_start`: mission goal query for raw row `i-40`, the new scenario's initial token, is `None`;
- `edge_scene`: the anchor belongs to scene rank 1, 2, `n-1`, or `n` within its DB shard (the four ranks excluded by the old query);
- `empty_route_at_start`: route query for the initial token returns `[]`;
- `route_none_at_start`: route query returns `None`; keep as a separate expected-construction-failure class, never merge it with empty route.

Freeze the following targeted selection rule **before** looking at conversion outcomes:

1. process recordings by UTF-8 byte order of `recording_id`;
2. among candidates having at least one stress label, rank by: number of stress labels not yet represented anywhere in the selected set (descending), total stress labels (descending), `actual_anchor_timestamp_us` (ascending), `anchor_token_hex` (ascending);
3. choose the first candidate; after selection mark its labels represented;
4. if none exists, write `NO_STRESS_CANDIDATE` plus per-label candidate counts of zero/nonzero; do not replace it with an unlabeled anchor.

This is deliberately a coverage-oriented engineering choice, not an effect estimate. Persist the full eligible-candidate count and each label count per recording so the final approximately-30-case manifest is auditable. A candidate may satisfy multiple labels; do not duplicate it.

## 4. Direct API construction

For raw source rows `r[0:161] = lidar_pc[i-40:i+121]`, construct one object directly rather than using the builder's scenario-token filter:

```python
start = raw_rows[i - 40]
end = raw_rows[i + 120]

info = ScenarioExtractionInfo(
    scenario_name="anchor_window_81_trial",  # diagnostic metadata only
    scenario_duration=(end.timestamp_us - start.timestamp_us + 1) / 1e6,
    extraction_offset=0.0,
    subsample_ratio=0.5,
)

scenario = NuPlanScenario(
    data_root=approved_project_data_root,
    log_file_load_path=exact_db_shard,
    initial_lidar_token=start.token_hex,
    initial_lidar_timestamp=start.timestamp_us,
    scenario_type="anchor_window_81_trial",
    map_root=approved_maps_root,
    map_version=source_map_version,
    map_name=source_map_name,
    scenario_extraction_info=info,
    ego_vehicle_parameters=get_pacifica_parameters(),
    sensor_root=None,
)
```

The `+1 us` is only an endpoint-inclusion guard for the API's `int(start + duration * 1e6)` closed interval. It must not be treated as a new timestamp, resampling tolerance, or shifted anchor.

Before conversion, fail the whole selected case unless all checks pass:

```text
scenario.get_number_of_iterations() == 81
scenario.get_scenario_tokens() == [r[0], r[2], ..., r[160]]
[scenario.get_time_point(k).time_us] == [r[0].ts, r[2].ts, ..., r[160].ts]
scenario.get_scenario_tokens()[20] == original_anchor_token
scenario.get_time_point(20).time_us == actual_anchor_timestamp_us
all 161 raw rows are same shard and same MergedPointCloud sensor
no registered native-gap violation exists in the 161-row interval
```

Do not truncate, pad, move the anchor, change subsampling phase, or retry with a different candidate when any check fails. Direct construction avoids the old filter, but it does not waive data validity, route/map, or converter checks.

## 5. Minimal read-only enumeration needed to freeze the manifest

One bounded metadata pass over only the fixed 15-pilot 134 DB shards is sufficient. Open SQLite with `mode=ro`, `immutable=1`, and `PRAGMA query_only=ON`; do not select blobs, tracked-object states, camera/lidar payloads, confirmation, or sealed data.

Required information:

1. `lidar` identity for channel `MergedPointCloud`;
2. ordered `lidar_pc(token,timestamp,scene_token,lidar_token)` for that sensor;
3. scene identity plus deterministic rank/count within each shard;
4. map name/version needed by the constructor;
5. mission-goal existence for the anchor and new start tokens;
6. route result state for the start token: `None`, empty list, or nonempty list;
7. the same old-scenario reconstruction already used by V4, retaining `(log_name, scenario_token, real get_time_point sequence)` so exact `old_C6` anchor identities can be emitted.

The pass should write only a compact candidate JSON/CSV under the new trial's own runtime root during actual execution. Before any conversion, freeze and hash a manifest containing at least:

```text
recording_id, split, vehicle_day
DB member_path, DB size/hash identity from the fixed allowlist
registered grid index and nominal_grid_timestamp_us
actual_anchor_token, actual_anchor_timestamp_us, source row index
start/end token and timestamp, raw-row count, expected API token hash
map_name, map_version
slot (overlap/stress), all stress labels and per-label candidate counts
canonical old scenario identity and all overlapping old scenario identities
selection-rule version and hashes of evidence/source/config
```

No exact 30-anchor manifest can be reconstructed from the current local aggregate JSON alone. Creating exact token values now would be fabrication; the bounded pass above is the minimal remaining input.

## 6. Trial acceptance and old/new comparison

The finite trial is engineering validation only. Per case record constructor status, frame/token/timestamp invariants, route state, conversion status, output bytes, and exception. A stress case failure remains in the result; it is not replaced.

For overlap anchors, raw ScenarioNet equality is not meaningful because the old scenario and new 81-frame scenario may use different iteration-0 centers. Compare after the actual UniTraj preprocessing with the same target-agent identity and same downstream configuration:

- target-centered target and agent trajectories;
- validity masks;
- target/agent identity and ordering, including agents present on only one side;
- temporal sampling and truncation;
- map polylines and map masks after target centering/cropping;
- route-dependent map flags separately from geometry.

Redirect every preprocessing cache/temp/output to the new trial root. Do not load a model checkpoint or run forward/training. Differences must be reported, not normalized away post hoc.

## 7. Evidence binding

- `COVERAGE_RECOMPUTATION_DECISION_RULES_V2_2026-10-23.md` SHA-256 `a4f2a28f54664b38c0f15e7a9210521b4a38170611904006505e901da8f6224b`
- `SCENARIO_COVERAGE_SOURCE_AUDIT_2026-10-23.md` SHA-256 `7dfa5a6b51b5458bd8ea08a55e41f19ee1fbc451949edf326f8d833118ae7b2a`
- `ANCHOR_TIME_SEMANTICS_SOURCE_2026-10-23.json` SHA-256 `df1cd2996fda2c2becaf108975e28b4778c9f0a09b454c22f40d331cf8ef2d58`
- `CONVERTER_SPATIAL_SOURCE_2026-10-23.json` SHA-256 `d85e8619953eee0399ad93f35acd0bb46df5b9335bc156d8795752d10c3b4b06`
- `PILOT_REAL_TIMEPOINT_COVERAGE_V4_CAUSE_DECOMPOSITION_2026-10-23.json` SHA-256 `7b74be0fc54e877de7ff116d3693cd22e9194b9fb93535927decb21ce588b5a3`
- Deployed nuPlan `nuplan_scenario.py` SHA-256 `28cb9004ab629bc89e8b33c9cdd5ea3d8e437cc3687fdc9a181909797a64eb7a`
- Deployed nuPlan `nuplan_scenario_utils.py` SHA-256 `857b59554dc4087eac45f0a808c19468c799b93cdd25a000a61fdf0973ac5853`
- Deployed nuPlan query source SHA-256 `f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71`
- Deployed ScenarioNet `scenarionet/converter/nuplan/utils.py` SHA-256 `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`

## 8. Current verdict

**Design-ready; manifest-not-yet-frozen; no conversion started.** The direct 81-frame construction is API-feasible subject to the exact token-sequence assertions above. Fifteen overlap slots are proven to exist. Stress-case identities and exact overlap identities require the single bounded read-only metadata/API enumeration described in section 5. Mission-goal absence must not be advertised as a converter failure condition; route `None`, empty route, edge-scene construction, and downstream preprocessed equivalence are the substantive trial checks.
