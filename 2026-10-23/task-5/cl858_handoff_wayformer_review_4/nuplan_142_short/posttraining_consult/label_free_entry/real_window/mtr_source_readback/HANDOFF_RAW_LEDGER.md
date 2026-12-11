# Real nuPlan source to MTR-format prediction-ledger readback
Tier 1 - A source-to-slot or action-to-prediction mismatch would invalidate the named counterfactual; recover by correcting this local entry before scientific inference.
Action: none

**The requested checkpoint-independent linkage is complete for the fixed real window.** Original ordered historical rows and the recovered full scene map pass through the bound MTR preprocessing, accepted editor and adapter, CPU stand-in decoder, same-call NMS, saved prediction shard and action-key readback. Native membership agrees with the prior fixed window. This establishes local input/output association; it is not a trained-MTR effect result. [C01][C02][C03][N01]

The earlier partial deliveries and source packets remain preserved. This handoff supersedes their open input/ledger status for this local execution; their scientific and original-process provenance limitations remain in force. [C01][C04][N01]

## Reproducible entry and artifacts

From the task-5 workspace, the executed invocation was: [C01][C05]

```powershell
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/run_raw_window.py --out cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01
```

For a repeat, choose a fresh output directory; the entry refuses an existing directory. The accepted earlier editor, writer, reader and adapter remain unchanged. [C05][C06][N01]

| Artifact | Evidence |
|---|---|
| `raw_run_01/MEMBERSHIP.json` | Original source IDs, history-valid source indices, native top-k indices, anchor distances, native and candidate rosters, and equality to the prior fixed membership. [C02] |
| `raw_run_01/input/INPUT.json` and its bound history shard | Native MTR input: 32×21×39 native history, 104×21×39 outside history and 768×20×29 map. Source anchor/frame metadata accompanies the manifest. [C03] |
| `raw_run_01/boundary_0.npz`, `boundary_1.npz`, `boundary_32.npz` | Actual context-encoder entry tensors for native, named deletion and named replacement, plus the actual model map tensors. [C01][C05] |
| `raw_run_01/prediction/HEADER.json`, `LEDGER.jsonl`, `w/…npz` | Existing prediction writer output, binding the input manifest, decoder/NMS provenance, post-action identities and agent tensor digests. [C06][C07] |
| `raw_run_01/READBACK.json` | Named action joins, four-field comparisons, tensor digests, raw/returned shapes, actual NMS IDs, and explicit stand-in execution boundary. [C01] |

The unchanged writer emits the full menu for this one window: 3,256 actions, packed as 25 batches of 128 and one batch of 56. Raw trajectories have shape 3,256×64×30×2; probabilities 3,256×64; the actual returned six trajectories 3,256×6×30×2. No additional window, scoring call or test suite was added. [C01][N01]

## Source, configuration and frame

The received incremental handoff supplies 207 ordered source IDs, historical observations through anchor **1620928605001142**, 21 actual timestamps, absolute ego pose and the complete 608-feature scene-map extraction. It uses the independent original conversion metadata order. Native filtering retains 136 history-valid rows, including ego; 71 history-unobserved rows are retained in the source roster and removed by the native history-valid filter. [C02][C04]

The designated formal MTR configuration and exact preprocessing source bytes are the prior `CONFIG_BINDING.json`. The runner verifies those bytes and executes unchanged native method definitions from the bound files in a minimal local namespace. Dataset constructors, file loaders, visualization and future-dependent postprocessing are not invoked. The six map-type strings present in the packet are mapped through the numerical values of the bound type table; the two emitted ROAD_LINE aliases follow the inspected converter. [C05][C08][N01]

The fixed ego is selected explicitly as the prediction center, so future-derived target discovery is unnecessary. Other historical objects remain in the original source order. Future arguments required by the native method signature are locally constructed zero-invalid placeholders. They are not read observations and are discarded from the input manifest. [C05][N01]

Actual timestamps establish the historical sampling phase and causal ego velocity. Model time embedding preserves the converter's nominal `i × 0.1` metadata convention. Scene xy subtracts the frame-zero ego waypoint; native target-centered preprocessing then subtracts the target pose and rotates by negative target heading. The original converter does not supply metadata.map_center; the native default remains zero, while the real absolute scene center and anchor pose are retained separately in the manifest. This zero is the traced producer convention, not a fabricated substitute for missing coordinates. [C03][C05][C09][C10]

The full map is processed with MTR's manual splitting, 768 polylines, 20 points, offset [30, 0] and the remaining bound settings. The source feature order is preserved. The earlier 384×30 cached map is not used to construct this input. [C03][C05][C08][N01]

## Same named replacement through actual model input

| Identity | Original source row | Native/candidate role | Post-replacement slot |
|---|---:|---|---:|
| ego | 121 | Native target, slot 0 | 0 |
| 351ca0a1b36c533a | 57 | Removed native slot 1 | Removed |
| 02f8f8a4aaf75bcb | 200 | Outside candidate row 0 | 31 |

The source row indices and same cached action are established by the source packet and receiver evidence. Native slots 2–31 compact to slots 1–30. Candidate rows are recovered from the complete native-transformed history-valid pool and indexed by object ID; outside enumeration follows the existing UTF-8 convention. Both ordered rosters match the prior fixed window. [C01][C02][C04][C05]

The prediction reader locates the replacement using the persisted key **(window, 2, 1, removed ID, inserted ID)**, at ledger row 32. A forward pre-hook captured the real tensors entering the stand-in's context encoder. The stored boundary tensors are reopened and compared with the corresponding source-derived construction for history features, validity masks, per-frame positions and last positions. Their agent tensor digest agrees with the persisted prediction record. S0 and compact deletion have the same linked readback. [C01][C05]

The replacement's observed agent digest equals the prior accepted cached-row replacement digest. That continuity is useful evidence, but the new claim rests on the recovered source row, actual model boundary and saved prediction action. Agent digests cover the four coupled history fields; fixed map identity is checked separately against the actual model tensors. The existing writer checks the target row across actions. [C01][C05][C06][C11]

For the three named captures, raw-query Top-1 is 0 and the actual NMS-returned IDs are [0, 1, 2, 3, 4, 5]. These are observed stand-in outputs, not a forced NMS ordering or learned-model finding. The accepted adapter captures the same NMS invocation used by the decoder and the reader verifies its returned-six mapping. [C01][C06]

## What depended on order

Original source order is now independently supplied and used. The saved native distances have distinct values within the selected 32; the rank-32 distance is approximately 36.1082 m and rank 33 approximately 36.6460 m. Thus this observed selection has neither an internal selected-distance tie nor a boundary tie. Its selected ID order is determined by these distances, even though general native NumPy tie behavior depends on the original row order. No tie rule was changed. [C02][C12]

A named object's center-frame history transformation and fixed-roster compact replacement do not require recovering an unrelated object's original rank. Reproducing the native pre-filter roster and a potentially tied admission/sort does require source-order evidence. Map processing has its own feature iteration and polyline sequence, which this execution preserves independently of track order. These distinct dependencies explain why the earlier cached-row evidence remained useful while the full-source step was open. [C05][C12][N01]

## Execution boundary, provenance limits and reading record

This execution used PyTorch 2.8.0+cpu, the existing synthetic decoder, actual bound NMS and formal packing. No checkpoint, GPU, label access or learned-model inference was used. The source is real history; the generated trajectories are explicitly a stand-in. No paper conclusion about MTR accuracy, opportunity or selector performance follows. [C01][N01]

The source handoff still lacks the original conversion process's loaded-code receipt and did not compare against the unopened mixed scene. We retain that historical provenance limitation. Current input publication, original metadata order, current bound preprocessing and saved local execution are identified independently. This delivery closes the authorized local linkage; it does not claim complete historical process replay or CUDA/final-checkpoint equivalence. [C01][C04][N01]

Premises closed: supplement and PASS; incremental handoff/receipt/manifest and listed file identities; original source order, ordered history, type metadata, source binding and full map; original converter's frame/time conventions; prior MTR configuration/source binding; unchanged entry/editor/adapter/reader; generated native membership, actual boundary tensors and prediction readback. The execution plan's digest was recorded before the first run. Earlier successful edit comparisons were credited rather than rerun as a separate suite. [C01][C02][C03][C04][C05][C13][N01]

Still unread/unexecuted: mixed scene, post-anchor observations, evaluation labels, checkpoint and real MTR CUDA forward. No server operation was issued by this receiver. Data-executor access remains documented in its own handoff. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01/READBACK.json | 9ad0fcff2e0e7ae02fec9ac54d40747a5b4b916831431e4685ee5210b616f92f
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01/MEMBERSHIP.json | 87fad3a2c3fc9ef8df4d54d755ef701f8ceb8605394c07f2c9e857131f39d829
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01/input/INPUT.json | 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/HANDOFF.md | a4eac391cf374b2cf6763ff2e56365e9ad29e1da44f27240bcaa64ea2ac4da5b
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/run_raw_window.py | b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01/prediction/HEADER.json | acc226b48e8c7254157b2f409577fcb26af22a9c9285bbfafa4c1a1e4b444b37
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/raw_run_01/prediction/LEDGER.jsonl | 9de1cb141a3013f0609a07e8714b87689eaa7862eebef1944898b978d5006e52
C08 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/CONFIG_BINDING.json | 89123c5b34de0799d948b47eff3685bde500197f4c1e97e1db7d22726c739ebd
C09 | line | cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py | 507 | contains "i * scenario_log_interval"
C10 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py | 345 | contains "get('map_center', np.zeros(3))"
C11 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/run_01/READBACK.json | 83f1e26126be64fffa55daa9508ba97a6cbc9e64f3941035f2bc63c78c095d61
C12 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py | 624 | contains "np.argsort(object_dist_to_center"
C13 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/RAW_ACCEPTANCE_PLAN.md | 1d9a280e3e21887a2bf0a639121794dfd8a055201764f04e475de1f9d0748dd4
N01 | nocode | Scoped local linkage conclusion, scientific limits, explicit provenance limitations and reading/execution record.
```
