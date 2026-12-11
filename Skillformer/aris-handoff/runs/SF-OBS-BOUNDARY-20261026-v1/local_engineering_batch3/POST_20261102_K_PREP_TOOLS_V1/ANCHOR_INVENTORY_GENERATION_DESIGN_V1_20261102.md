# D0/V0 anchor inventory generation design v1

Date: 2026-11-02 (Asia/Shanghai)  
Contract: `SF-OBS-BOUNDARY-20261026-v1`  
Consumer: `formal_anchor_rule_compare_v2.py`

## Objective and fixed boundary

Produce two `skillformer_anchor_rule_inventory_v2` files for every frozen D0/V0 parent:

1. `LIDAR_PROXY`: the saved lidar-timeline rule;
2. `FULL_TIME_RULE`: the actual D0/V0 extraction rule, including pose timing, future timing, non-overlap, and target-finiteness effects already applied by the reviewed extractor.

This design does not change either rule, define whether a difference is “material,” authorize K, or authorize reading server output. It separates local timeline/completeness logic from a future source adapter that would need explicit user approval.

## Source mapping

### Local fixed timeline source — no new server read required

Input files:

- the four fixed `preflight/timeline_full_run01_b1of4` through `b4of4` `stdout.json` files;
- the frozen run03 role record and `role_allocation_run03/parents.csv`, used only to select the frozen D0/V0 parent scope.

For each declared parent, the timeline validator recomputes:

- `origin_us`;
- `extractor_grid_points`;
- the complete ordered grid `origin_us + k * 5,000,000`;
- lidar-only eligibility/reason from the saved segment bounds.

The proposed timeline certificate stores counts and hashes of the complete grid and lidar decisions, not parent-row contents from server outputs. This is enough to prove later that an inventory contains exactly one row for every fixed-timeline grid point.

### FULL_TIME_RULE source — requires a separate user decision

The reviewed v5 extractor writes successful rows to per-parent input arrays and failed rows to per-parent exclusion JSON:

- `inputs_manifest.json`, to authenticate the parent scope, array paths/hashes, exclusion paths/hashes, sampling rule, freeze and code provenance;
- `inputs/<parent>/record_id.npy`;
- `inputs/<parent>/anchor_timestamp_us.npy`;
- `exclusions/<parent>.json`, containing `grid_timestamp_us` and the full-rule exclusion reason.

The two identity arrays are needed for successful rows. The exclusion file is needed for failed rows and for proving that `accepted ∪ excluded` covers the extractor grid. Targets, feature arrays, map arrays, agent arrays, poses, and target coordinates are not needed by the inventory generator.

Reading these server files is not authorized by this task. No adapter for these paths is implemented in v1.

### LIDAR_PROXY actual-anchor source — requires a separate user decision

The fixed timeline contains segment bounds and grid aggregates, not the selected actual lidar timestamp for every grid. Successful full-rule records provide actual anchor timestamps through `anchor_timestamp_us.npy`, but full-rule exclusions do not: the exclusion JSON records only parent, desired grid timestamp, and reason.

Therefore a complete proxy inventory cannot fill `anchor_timestamp_us` for every grid from currently approved local sources alone. The user must choose one of the following before a real adapter is written:

1. **Metadata-only server reconstruction:** approve a bounded action that reads the registered lidar timestamp timeline, applies the already-fixed nearest-grid rule, and emits only `(parent, grid_timestamp_us, anchor_timestamp_us-or-null)`. This is the most direct per-anchor comparison but is a new server/data read.
2. **Re-extraction/schema change:** add selected anchor timestamp to each future exclusion row and regenerate D0/V0 outputs. This affects the extraction/mainline workflow and is outside this task.
3. **Null-on-full-exclusion convention:** set `anchor_timestamp_us=null` whenever no accepted input record exists, comparing eligibility/reason but not actual selected-anchor time for those grids. This is a protocol interpretation and must be explicitly accepted by the user; the executor must not choose it.

No code for any of these three choices is included in v1.

## Completeness proof

For each frozen D0/V0 parent:

1. Validate the saved timeline envelope and parent metadata using the reviewed timeline logic.
   Before invoking that validator, reject cross-role parent reuse and preflight
   declared record, segment, and derived extractor-grid counts against compiled
   limits, so a claimed span cannot expand work ahead of its row limit.
2. Recompute `origin_us`, `extractor_grid_points`, and every 5-second grid timestamp.
3. Write a certificate entry containing role, parent, origin, count, grid-list SHA, and lidar-decision SHA.
4. Require a normalized source to contain exactly one unique row for every certified grid timestamp—no missing row, extra row, duplicate row, or parent outside scope.
5. For `LIDAR_PROXY`, require the normalized row eligibility/reason digest to equal the certificate’s lidar-decision digest.
6. For `FULL_TIME_RULE`, require exact grid coverage; eligibility/reason comes from the future approved accepted-array plus exclusion adapter.
7. Emit `parents` and `rows` in the exact deterministic order required by `formal_anchor_rule_compare_v2`.

This proves inventory row completeness relative to the fixed timeline. It does not prove that the fixed timeline itself is the final scientific source, and it does not authenticate future server arrays/exclusions until the separately approved adapter binds their manifests and hashes.

## Code authorized in this task

The following source-independent pieces do not need a decision about real server files:

- a timeline-grid certificate tool that reads canonical timeline JSON supplied by a spec and emits only bounded metadata certificates;
- an inventory assembler that reads an already-normalized metadata source plus the certificate, enforces exact coverage and rule-specific constraints, and emits comparator inventory v2;
- synthetic fixtures written with the real `formal_data_boundary_v3.canonical` timeline format;
- real-entry positive and fault-injection tests.

Each action wrapper verifies the spec digest before deriving its wall-time cap
from the bounded `limits.max_seconds` field; memory and CPU ceilings remain
compiled wrapper limits. The Python entries also retain internal deadline checks
so a successful report cannot be emitted after the declared deadline.

The assembler deliberately rejects any path ending in `.npy`, any path under an `exclusions` directory, and any source schema other than its normalized metadata schema. It is not a disguised server-array reader.

## User decisions required before real inventory generation

1. Approve or reject reading D0/V0 server `inputs_manifest.json` and only the `record_id.npy` and `anchor_timestamp_us.npy` identity arrays.
2. Approve or reject reading every D0/V0 per-parent exclusion JSON.
3. Choose how actual anchor timestamps are obtained for full-rule-excluded grids: metadata-only server reconstruction, re-extraction/schema change, or explicit null convention.
4. Approve the exact server path set, SHA binding, D0/V0 parent scope, byte/row/time limits, and output destination for the future adapter.

Until these decisions are made, the v1 code can validate timeline completeness and assemble synthetic/already-normalized metadata only. It cannot generate the real D0/V0 inventories and must not be presented as doing so.
