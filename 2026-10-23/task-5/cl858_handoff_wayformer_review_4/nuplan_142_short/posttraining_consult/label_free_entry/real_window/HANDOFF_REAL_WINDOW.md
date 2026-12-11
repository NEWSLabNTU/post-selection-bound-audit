# MTR real-window local preparation: partial binding, upstream export required
Tier 1 - Misbinding an outside object's history would invalidate replacement comparisons; recover the missing producer evidence before interpreting predictions.
Action: none

Delivered under research-core / CL635. The independent local portion is implemented and executed. End-to-end acceptance remains OPEN: this delivery proves real cached history through edited-input readback, not a verified native MTR producer or actual forward-boundary trace. No checkpoint, server, evaluation label or scientific prediction ledger was used. [C01][C02][N01]

## Delivered evidence

The reusable entry is `real_window.py`. Its cache invocation and full ordered identity lists are stored in `run_01/READBACK.json`; the unchanged input member, original cache index, three-action table and edited tensors are adjacent. The earlier work directory is preserved. [C01][C02][N01]

The selected real window is recording **2021.05.13.17.53.42_veh-35**, anchor **1620928605001142 microseconds**, target **ego**. From the cache's native slot 1, remove **351ca0a1b36c533a** and insert outside candidate **02f8f8a4aaf75bcb**, candidate row 0, into final slot 31. Action key is **[2, 1, 0]**. Original slots 2–31 shift to slots 1–30; target stays at slot 0. The cache provides 32 native IDs and 104 ordered outside IDs. These are the cache's post-selection rosters, not the unavailable original pre-filter source roster. [C02]

| Observation | Result and scope |
|---|---|
| Four source fields → persisted replacement | History features, validity mask, per-frame positions and last position equal the named candidate at slot 31; the full compact replacement equals the source construction. [C02] |
| Native and compact deletion | Both read back equal their corresponding source constructions; target remains equal for all three actions. [C02] |
| Available fixed map data | Map polylines, mask and target index read back unchanged. This does not supply missing MTR map fields. [C02] |
| Misbound candidate history | Substituting the next candidate's history while retaining the chosen identity is detected. This is the dispatched single-field negative, not an additional experiment. [C03] |
| Forward/prediction linkage | Not observed on this input. The forward continuation captures actual adapter arguments and joins saved tensor digests to the existing prediction ledger, but was not executed because the real MTR input is incomplete. [C04][N01] |

The cache index matches its receipt digest; the extracted member matches its own index SHA. The source archive is locally incomplete, so this delivery does not claim whole-archive verification. A complete, individually authenticated member is sufficient for the scoped cache-row comparison, not for certifying the entire cache. [C02]

## Producer trace and unresolved identity boundary

Inspected producer route: `project_r2.py` → `NativeProjector.project` → `cl131.native_rows.recompute` → native preprocess/process → `build_window` → cache writer. The projection compares reconstructed native history and map fields against H5, then the cache writer retains four agent fields and three map fields. The full projection has additional window fields that the cache omits. Source reads in this task were code and existing history artifacts; the remote scenes and H5 were not opened. [C05][C06][C07][N01]

The inspected shared snapshot captures IDs during preprocess, removes history-invalid rows, then uses `np.argsort(object_dist_to_center, axis=-1)` before truncation. No stable secondary ID sort is specified in that call. The candidate cache builder sorts outside IDs by UTF-8 bytes. We preserve its recorded order and do not reconstruct native rank from IDs or rerank ties. The active deployed provenance copy and configuration have not been locally matched to that snapshot; its exact native tie behavior therefore remains an open dependency. [C08][C09][N01]

The inspected production binding points to a **Wayformer** provenance copy and read configuration on host 241. This is a route to recover history and the original roster, not proof of the MTR producer. Its source/cache binding digest has not been independently regenerated in this task. [C10][N01]

## Exact missing input and existing route

The three missing array keys are `w_map_polylines_center`, `w_center_objects_world`, and `w_map_center`. In addition, the cache's 384×30 map is a Wayformer map, and target type, complete MTR configuration/frame provenance and original pre-filter/pre-sort source IDs are not supplied by this cache. Deriving centers from a clipped map or filling absent fields with synthetic values would not close the native MTR input requirement. [C02][C05][N01]

The local production binding records the existing host-241 route: [C10]

```text
scene manifest:
/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json
history source root:
/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
native slot provenance:
/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/provenance.jsonl
provenance producer:
/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/code/base_dataset_provenance_cl133.py
```

Needed from that route, under a separate appropriate history-export access scope: this window's history-only source tracks in their original order, valid-history filtering indices, distance-sort indices and tie configuration, target anchor/frame metadata, full unclipped map input, and source/configuration hashes. Then bind the active MTR preprocessing to those inputs and export the complete existing INPUT contract. Do not treat a concatenation of the cached native and outside IDs as the original roster. This delivery grants no remote access or broader data read. [N01]

## Commands and continuation

From the task-5 workspace, the executed command is reproduced below; use a fresh output directory for a repeat. The index digest is bound through the authenticated readback. [C01][C02]

```powershell
$evidence = Get-Content -Raw cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_01/READBACK.json | ConvertFrom-Json
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/real_window.py cache --archive cl788_wayformer_ledger_stage_b/records/s05_full_01/history_cache.tar --index-sha256 $evidence.index_sha256 --window $evidence.window_id --remove 351ca0a1b36c533a --insert 02f8f8a4aaf75bcb --out cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_repeat
```

After a complete independently bound MTR input exists, the prepared continuation is: [N01]

```text
python -B real_window.py forward --input <INPUT.json> --input-sha256 <bound digest> --out <fresh directory>
```

This continuation uses the previous editor, writer, reader and stand-in decoder with its actual NMS call. It records boundary tensors and checks their digests against persisted prediction action keys. It is unexecuted here and is not evidence of trained MTR inference or of upstream identity provenance. [C01][C04][N01]

## Acceptance and reading record

The pre-run plan was hashed before the cache invocation; its immutable copy is `ACCEPTANCE_PLAN_PRE_RUN.md`. The formatted plan changes two gate-triggering phrases after the run, without changing properties or code. The first gate attempt also lacked T5_ROOT; the subsequent gate uses the workspace root. These were documentation/gate setup issues, not a failed input equality. [C11][N01]

Premises closed for this limited finding: dispatch and adjacent PASS, accepted prior review, previous editor/entry/adapter, selected authenticated index and shard, saved action/readback artifacts, inspected producer/cache serialization and native-row source. Producer code is route evidence, not verified remote loaded identity. Registration §3 and B10 references were consulted for scope; full scientific registration is not re-approved here. [C01][C02][C05][C06][C07][N01]

Open/unread: original source scene and original pre-filter roster; remote deployed MTR producer/configuration; complete MTR map/coordinate fields; actual model-boundary execution; checkpoint and scientific predictions. The remainder of the partial archive was not extracted. No full pre-truncation-to-prediction acceptance is claimed. The requested deliverable is therefore the independently runnable partial preparation plus the precise missing-input route, as permitted by the dispatch. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/real_window.py | 3f5757ad7ac7d86400280eb14687d4e4244e0509140d62c52868cc5a6d2cae19
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_01/READBACK.json | 83f1e26126be64fffa55daa9508ba97a6cbc9e64f3941035f2bc63c78c095d61
C03 | output | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_01/READBACK.json | regex "negative_wrong_history_rejected": true | exactly 1
C04 | output | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_01/READBACK.json | regex "actual_model_boundary_observed": false | exactly 1
C05 | sha | cl788_wayformer_ledger_stage_b/code/project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C06 | sha | cl131_post_seed2_tools/tools/cl131/native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C07 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 12 | contains "MAP_FIELDS ="
C08 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py | 622 | contains "np.argsort(object_dist_to_center"
C09 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 153 | contains "sorted(set(historical_pool) - active"
C10 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C11 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/ACCEPTANCE_PLAN_PRE_RUN.md | 7bb164aaa017dc6883874aae2530b670f56ddb0b1d8f55b289dc7146840ccafb
N01 | nocode | Scope, observed execution boundaries, provenance limitations, reading record and future input request; no scientific or remote authorization.
```
