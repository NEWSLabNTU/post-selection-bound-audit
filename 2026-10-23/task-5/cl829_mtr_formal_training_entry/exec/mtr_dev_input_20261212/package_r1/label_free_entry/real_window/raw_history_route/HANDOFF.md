# Registered single-window raw history, static map and original order
Tier 1 - A wrong temporal phase, scene center or roster order would invalidate native preprocessing. Recover these from registered source records and preserve their distinct provenance.
Action: none

**The incremental source packet now recovers the actual historical observations, absolute ego pose, complete pre-model static map extraction and an independently recorded original source order.** It supplements the preserved first packet. Native MTR preprocessing, membership comparison and prediction-ledger readback remain the receiving executor's assignment. This handoff does not claim that those downstream steps have run. [C01][C02][C03][C04][N01]

## Delivered source input

The registered identity remains recording **2021.05.13.17.53.42_veh-35**, actual anchor **1620928605001142 microseconds**, start token / scenario **d82968fd52805109**, target **ego**. The original input list digest matches the converted-scene manifest's registered list binding. The list resolves the DB member on the original Task D host, 243, rather than the converted-data replica on 241. Source paths, requests, stream hashes and successful return codes are archived in this packet. [C03][C04][C05][N01]

| Artifact | Recoverable evidence |
|---|---|
| `REGISTERED_ROW.json` | Exact registered row, raw DB member, start/anchor tokens and times, map location and original full-episode sequence digests. Full-episode digests are retained declarations; they were not recomputed using future records. [C03][C05][N01] |
| `HISTORY_FRAMES.json` | 21 actual frames from registered start **1620928603000392** through the anchor, with actual timestamps, lidar tokens, ego waypoint and rear-axle poses, per-frame object IDs, observations and SDK enumeration indices. SDK enumeration is not used as source order. [C04][C05] |
| `ORIGINAL_SOURCE_ORDER.json` | 207 original ordered object IDs from this scene's saved `metadata.object_summary` key iteration. This is an original conversion metadata record, not a recreated Python set or a combined cache roster. [C04][C06][C08][C09] |
| `SCENE_HISTORY.npz`, `TRACK_METADATA.json` | Historical state arrays in that recorded source order: position, heading, velocity, dimensions, validity, timestamps and IDs. There are 136 history-observed source rows, including ego, and 71 rows without history observations. Unobserved rows retain zero validity and zero historical arrays; their types remain unknown. [C03][C04][C10][N01] |
| `STATIC_MAP.json` | 608 map features from the original converter's complete static-map operation, before model clipping or polyline selection, including geometry, connectivity, route flags and speed attributes. Route correction succeeded. [C04][C07][C08] |
| `SOURCE_BINDING.json`, `CONVERSION_METADATA.json` | Loaded code identities, static-map file identity, original reconciliation and the summary-reader function. The original process's loaded-code receipt was not found in the inspected logs; this limitation is retained explicitly. [C03][C11][N01] |
| `READBACK.json`, `PACKET_MANIFEST.json` | Assertions on temporal bounds, ordering, historical assembly and saved outputs, and packet file digests [C03][C04][C10]. The manifest, handoff, claims receipt and publication record are bound separately to avoid circular hashing. [C03] |

## Original phase and frame

The existing SDK sampler uses a bounded timestamp query and every second raw row, starting at the registered start. Ending that query at the actual anchor preserves the original sampling phase without reading post-anchor states. The resulting final token is **790643e089b45a2b**, matching the registered anchor. Token-selective ego/object queries provide the historical observations; future-waypoint sampling was not requested. Actual gaps are retained instead of replacing them with a nominal time grid. [C04][C05][C08][C10]

The scene center is the **frame-zero ego waypoint**, **[664432.2168294801, 3998563.8493629307]** in the raw map coordinate system. The absolute anchor waypoint pose is **[664431.6596387373, 3998544.3633401473, -1.5963967294728372]**, with heading in radians. Scene coordinates subtract the frame-zero center without rotating axes; converted track z is zero. Rear-axle poses are also retained to distinguish the SDK ego reference points. Ego velocity follows the registered V3 causal backward difference using actual timestamps, with the first frame copying the next backward velocity. No post-anchor position is needed for this convention. [C04][C05][C08][C10]

The selected map is **nuplan-maps-v1.0 / us-nv-las-vegas-strip / 9.15.1915**. The recovered map uses the original **500 m** static extraction radius and frame-zero center. It is the complete scene map input produced by that function, not the whole-city map and not the earlier clipped Wayformer cache. The current selected-city GPKG digest matches the archived Task D map baseline. [C04][C07][C11][C12]

The extraction initializes a process-local existing GPKG map-store object with its already-present local files. This skips the SDK constructor's eager all-city loading and directory ensure; existing vector-layer, NuPlanMap, route-correction and converter map operations are unchanged. No SDK file, SSH setting, source map or other job was modified. [C08][C11][N01]

## Independent original-order evidence

The original conversion's `dataset_summary.pkl` digest matches `dev_final_reconciliation.json`. Its selected scene metadata contains the ordered object-summary keys. The inspected `SD.update_summaries` producer copies `tracks.items()` order into that dictionary; the Task D writer saves the same metadata into the separate summary without sorting keys. The existing metadata reader reads that separate summary and mapping, with scene existence checks disabled; it does not open scene files. The output projects this scene's IDs and identity fields, without projecting numerical movement/length summary values. This metadata operation is distinct from loading a mixed scene and removing future states. [C03][C06][C08][C09][C13][N01]

Within the recorded source roster, ego is row **121**, the removed object **351ca0a1b36c533a** is row **57**, and the inserted object **02f8f8a4aaf75bcb** is row **200**. Those source indices are distinct from cached slots. Historical raw observations include 230 non-ego IDs; 95 have types excluded by the converter, leaving 135 observed converted objects plus ego. The source roster also contains 71 history-unobserved rows, which can retain their original positions with invalid history without querying later states. [C04][C05][C06][C10]

The source-order gap from the first packet is therefore closed by a stored original metadata record. The current loaded converter digest also matches the archived converter copy named by the supplement, and its map-center semantics agree. Byte equality between the recovered fields and the unopened mixed scene was not tested, and a historical process-loaded-code receipt remains unavailable in the inspected original logs. These limits do not turn DB enumeration into order evidence or claim downstream MTR acceptance. [C01][C04][C06][C08][C11][C14][N01]

## Receiver use and reproduction

Consume the full map and historical source rows from this directory. Preserve the original ordered IDs and history masks; types for history-unobserved rows are deliberately unknown. The receiver can now bind the native historical filtering, sorting and MTR map preprocessing to these actual inputs, then assess the registered removal/replacement. The earlier cached action remains **[2, 1, 0]**; native slot membership and its exact relation to that action must be established by the existing MTR pipeline. No new cache comparisons or model tests were run here. [C01][C02][C04][N01]

Verify the packet locally from the workspace root:

```powershell
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/package_increment.py --verify
```

The default packaging invocation rebuilds the local files from archived readbacks. Remote read commands are preserved verbatim beside this handoff and under `receipts/`; packaging does not reconnect or rerun the conversion. The first packet remains unchanged. [C03][C10][N01]

Premises closed: supplement and exact adjacent PASS; its original dispatch and two bound handoffs; Task D adapter, velocity adapter, writer and map baseline; archived converter and current inspected SDK selectors/map methods; registered row/list, original summary identity, original reconciliation, selected static-map identity and the generated packet. No contradiction to the supplement's center or set-order warning was found; its raw route was available on the archived Task D host. Open/unread: mixed scene contents, post-anchor states, original process-loaded-code receipt, and native MTR/prediction execution. The separate summary metadata was read through its existing reader, but numerical future-derived summary values were not exported or used to construct historical inputs. No evaluation target labels, model outputs or GPU work were accessed. [C01][C02][C03][C04][C08][C11][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/SUPPLEMENT_RAW_HISTORY_ROUTE.md | b468bb353b990899fe7f3835951c34c72f0a3b9284e51ed5457e8c22efd90047
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/HANDOFF.md | 0c8e0953f4942fceb8faac1f48e0cff5277221482f635cbc8042f7934c348726
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/PACKET_MANIFEST.json | 05b7773f12232f1a812192c49a66067ed27f913c7a568cb42d0b126111d2f078
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/READBACK.json | 1ec9ef20d7f0850a9d3e669ded766c2106f7b965b6f7193f04e471a7274a400f
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/HISTORY_FRAMES.json | de82a81ae23fbd08561ab8f2a72ad27589dafa597f74453a7b0c21b70e51b314
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/ORIGINAL_SOURCE_ORDER.json | ee4548ad60c9873ee6b4b6d22d77d08d4168a63c713a00757bfe2f7db337a87b
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/STATIC_MAP.json | a9d6dc7b71a942ce0d020499eabfb93f773ea36a97d654d848b3ae5f8b774f25
C08 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/extract_fixed_history_map_243.sh | b15bb06baaaee0dde689ffcddee25f08ba469056da797df2e432c2a0beb9c2e5
C09 | line | task_D_v0_46_c1103_final_isolated_acceptance/package/code/production_entry.py | 125 | contains "summary[export_name] = materialized.get"
C10 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/package_increment.py | 98ec76440929a1b81f539cdde46a0b60f90ac049819e632dd1e4e6396450702d
C11 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/SOURCE_BINDING.json | e27bcf7f48e92dd1c517ad97b4aece77e46b4ff05f2d117402da4772b9a6c58a
C12 | output | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/READBACK.json | regex "map_matches_archived_gpkg_digest": true | exactly 1
C13 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/read_original_order_metadata_243.sh | aeb954c64ed28986775341a10d9bf152eb189f9e773e7972964e5a74087d9b84
C14 | sha | cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py | 70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e
N01 | nocode | Scope, source reconstruction limits, original-process provenance limitation, reading record and receiver responsibilities; no new scientific acceptance or execution authority.
```
