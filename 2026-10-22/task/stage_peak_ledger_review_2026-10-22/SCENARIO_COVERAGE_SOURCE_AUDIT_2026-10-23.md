# Scenario coverage source audit

Status: source/config and existing-pilot-summary audit complete. Anchor-level coverage is **not yet established**; no frozen anchor manifest exists locally, and deriving its denominator would require metadata queries over the 134 pilot DB shards while the full conversion is reading the same disk. Per the low-I/O instruction, that scan was not started.

## Actual running code

ScenarioNet file:
`/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/converter/nuplan/utils.py`

SHA-256: `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`

`get_nuplan_scenarios` supplies these effective Hydra overrides:

```text
scenario_builder=nuplan_mini
scenario_builder.scenario_mapping.subsample_ratio_override=0.5
scenario_filter=all_scenarios
scenario_filter.remove_invalid_goals=true
scenario_filter.expand_scenarios=false
scenario_filter.shuffle=false
scenario_filter.log_names=[the registered DB stems for one recording]
scenario_filter.timestamp_threshold_s=10
worker=sequential
```

The running launcher calls it as:

```python
get_nuplan_scenarios(
    str(shards[0].parent),
    str(maps_root),
    logs=[p.stem for p in shards],
)
```

Thus the default builder is `nuplan_mini`; only the registered shards for the current recording are passed; execution is sequential.

nuPlan configuration file:
`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/script/config/common/scenario_filter/all_scenarios.yaml`

SHA-256: `1c888193b54bfdee0724baf039b99f8fcce308fd5f9da5b6fbd79fad8d111439`

Its defaults are `scenario_types: null`, `scenario_tokens: null`, all limits null, `timestamp_threshold_s: null`, `expand_scenarios: false`, `remove_invalid_goals: false`, and `shuffle: false`. The ScenarioNet function overrides the threshold and invalid-goal settings shown above.

nuPlan function file:
`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_filter_utils.py`

`get_scenarios_from_db` uses a `LEFT OUTER JOIN scenario_tag`, so untagged rows can survive with `scenario_type=None` when no type filter is supplied. It groups by token/timestamp/map and selects `MAX(st.type)` where multiple tags exist. Its `valid_scenes` CTE numbers scenes by name and retains `row_num >= 3 AND row_num < n.cnt - 1`: this excludes the first two and last two DB scenes. With `remove_invalid_goals=true`, the caller passes `include_invalid_mission_goals=false`, activating the inner joins that reject invalid mission goals.

## Corrections to remembered settings

- `timestamp_threshold_s` is **10**, not 20, in the running ScenarioNet code.
- `remove_invalid_goals=true` is correct as an explicit runtime override; the YAML default itself is false.
- First two and last two DB scenes are excluded by `get_scenarios_from_db`.
- `all_scenarios` does not mean “tagged labels only”: no scenario-type filter is applied, and untagged rows may become `unknown` downstream.
- The earlier blanket description “all scenarios are 150 frames” was wrong.

## Existing 15-pilot evidence

Final validation: 15 recordings, 134 DB shards and 3,089 published scenarios. Per-recording scenario counts are:

```text
92, 22, 137, 211, 74, 176, 7, 170, 145, 969, 105, 466, 151, 127, 237
```

Reading only the 15 `dataset_summary.pkl` files gives the complete pilot length distribution:

| Frames | Time span | Scenarios |
|---:|---:|---:|
| 150 | 14.9 s | 1,968 |
| 151 | 15.0 s | 429 |
| 200 | 19.9 s | 324 |
| 201 | 20.0 s | 368 |

All 3,089 summaries have a 0.1 s timestep grid; none failed the summary-level `diff(ts)==0.1` check. There are 692 scenarios labeled `unknown`, confirming that the actual output is not limited to named tags.

The earlier one-per-recording MetaDrive validation contained 8 samples of 150 frames, 2 of 151, 3 of 200 and 2 of 201. Hence the user's observation of seven non-150 samples and five approximately-20-second samples is correct.

## What these checks do and do not prove

The summary audit proves the converted scenario time-grid lengths and label distribution. It does not prove coverage of the frozen `(recording_id, actual_anchor_timestamp_us)` grid. Scenario-local `ts` starts at zero and cannot by itself recover the original recording timestamp or show that every required history/future instant and target-valid mask exists.

Protocol v1.2 defines candidate anchors on the global integer grid `t = j * stride_us`, maps them to the nearest source observation with a half-interval tolerance and earlier-timestamp tie break, and deduplicates `(recording_id, actual_anchor_timestamp_us)` across DB/scenario overlap. Training uses a 2-second candidate grid; development/confirmation uses 15 seconds. The registered common evaluation future is anchor `+0.1` through `+3.0` seconds. The protocol text inspected here does not independently freeze a universal `[-2,+6]` window; that requirement must be bound to the later model/cache configuration rather than inferred from the current scenario lengths.

An anchor-level audit requires, per pilot recording: the raw source-observation time range and phase, scenario-token-to-original-timestamp mapping, union coverage with overlaps deduplicated, and target/ego valid masks. Counting anchors outside converted scenarios as zero scientific benefit would be wrong; they are qualification exclusions and must retain an explicit reason. A coarse interval-union audit can be done from DB metadata, but it cannot be promoted to full supervision eligibility without validity checks.

## Concurrent run and GPU snapshot

The full conversion was left unchanged. At the source audit snapshot it had completed recording 108 and started 109. GPU 0 showed 31% utilization and 14,300 MiB used by two visible processes owned by another account. Their visible ages at the single snapshot were about 2 h 7 min and 41 min. This establishes current/intermittent occupancy only; it does not support a claim about that user's long-term habits.

## Actual Wayformer agent-slot constraint

Server file: `/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj/unitraj/models/wayformer/wayformer.py`; SHA-256 `98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873`.

The deployed source sets `self._M = config['max_num_agents']` and allocates a learned parameter of shape `(1, 1, self._M + 1, hidden_size)`. Forward computes `num_agents = agents_in.shape[2] + 1` and adds `agents_positional_embedding[:, :, :num_agents]` to the ego-plus-agent tensor. Therefore an input with more than `max_num_agents` non-ego slots cannot be expanded merely by passing a larger tensor: the positional-embedding slice has only `self._M + 1` rows and becomes shape-incompatible. A K-prime change is direct only while it remains within the existing configured slot ceiling; expansion beyond that ceiling requires an explicit parameter-resize/initialization and checkpoint-compatibility decision. This is a source constraint, not a recommendation to develop a new selector.
