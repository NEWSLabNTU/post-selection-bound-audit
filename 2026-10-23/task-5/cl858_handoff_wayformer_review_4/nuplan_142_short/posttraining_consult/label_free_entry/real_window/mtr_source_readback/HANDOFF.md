# MTR source reception and formal preprocessing binding
Tier 1 - Claiming native MTR membership from a partial Wayformer cache would invalidate the paired replacement; recover the source projection before forward execution.
Action: none

**PARTIAL: the designated nuPlan MTR configuration and exact preprocessing source bytes are now bound; the delivered source packet is received and authenticated. Original source-to-MTR arrays and prediction-ledger readback remain OPEN.** This is the partial-packet branch expressly permitted by the dispatch, not completed prediction acceptance. [C01][C02][C03][N01]

## What changed

| New link | Evidence | Consequence |
|---|---|---|
| Designated formal attempt → preprocessing configuration | `CONFIG_BINDING.json` binds the actual a0002 nuPlan formal configuration, the base/configuration files and resolved read settings. [C01] | The earlier hypothetical producer/configuration dependency is narrowed to concrete source input and runtime use. |
| Data-executor publication → local receiver | `SOURCE_RECEIPT.json` checks the published handoff digest, adjacent exact-text PASS, manifest binding and listed file bytes. [C02][C04] | The receiver consumed the completed partial packet directly from the shared directory. |
| Deployed Wayformer slots → cached native roster | The selected deployed slot list matches the packet's native roster. The historical member is byte-identical to the previously accepted source. [C02] | Credit the previous four-field edit/readback without rerunning it. This does not establish native MTR selection. |
| Available arrays → existing MTR entry | The existing validator rejects the missing coordinate/map fields before model creation. [C02][C05] | No stand-in forward or prediction shard was generated from the partial source. |

## Actual MTR configuration

The designated configuration is the local recorded **cl829-mtr-nuplan-s20261006-a0002** configuration under `formal_06/recovery_a0002`, rather than the earlier formal draft. Its digest agrees with the recorded attempt binding. The binder checks that digest and each required source against the formal source map. [C01][C06][C07]

Resolved input settings are 21 historical frames, 60 future output frames, 32 agent slots, 768 map polylines with 20 points, map range 100, center offset [30, 0], manual lane splitting, point interval 1 and break threshold 1.0. The masked attributes are z-axis and size; outlier removal is disabled. The formal center policy remains `only_train_on_ego=false`; the task's target is the named ego window. No different center policy was silently substituted. [C01][N01]

The bound MTR dataset is the BaseDataset subclass. The local exact base source was recovered from the archived source readback; the remaining selected sources match after recorded CRLF-to-LF conversion. Copies and both original and normalized digests are under `bound_source` and `CONFIG_BINDING.json`; upstream files were preserved. [C01][C06][N01]

The inspected native path preserves track iteration order in preprocessing, filters zero-valid-history rows, then uses NumPy distance sorting before truncation. Exact ties use that native call and runtime behavior, not a replacement ID sort. Candidate enumeration in the earlier cache is separately UTF-8 ordered. The exported packet supplies neither the original source roster nor the actual history timestamps, so these ordering and temporal links cannot yet be executed. Native MTR membership may equal or differ from the cached membership; neither conclusion is supported by this packet. [C02][C08][C09][N01]

## Same named action and credited evidence

The received key remains recording **2021.05.13.17.53.42_veh-35**, anchor **1620928605001142 microseconds**, target **ego**. Remove **351ca0a1b36c533a**, insert **02f8f8a4aaf75bcb**, cached action **[2, 1, 0]**, final slot 31. The source member is unchanged, and the receiver verifies those identities against the selected cache record and deployed native slot list. [C02]

The previous accepted evidence remains valid for cache-native, compact deletion and compact replacement: the inserted history features, mask, per-frame positions and last position match the named cached candidate; target and available map arrays are fixed. The receiver credits those saved comparisons at the same member digest. It does not relabel them as fresh native-MTR construction or a model-boundary observation. [C02][C10]

## Remaining upstream input

The source executor delivered a partial packet after inspecting the permitted selective route. Its handoff identifies the relocated mixed scene and source metadata. It did not load that mixed scene or identify an existing history-selective reader in the inspected route. This is a bounded route finding, not proof that no suitable source exists elsewhere. [C04][N01]

Still required for this same window: original ordered track rows including history-invalid rows; actual historical timestamps; absolute target anchor pose and coordinate metadata; complete pre-model static-map geometry and attributes; and the source-to-producer ordering evidence. The cached map is 384×30 Wayformer output, whereas the bound MTR configuration uses 768×20. Native MTR map arrays must be constructed from the full source, not padded or rechunked from that clipped output. [C01][C02][C04][N01]

The existing entry explicitly lacks these keys: `w_center_objects_world`, `w_map_center`, `w_map_polylines_center`. Supplying these three keys alone would still not repair the original-order, timestamp and full-map provenance gaps. The source packet's missing-evidence record and physical locator remain the upstream route reference. No new access is authorized by this handoff. [C02][C04][N01]

## Execution boundary and reproduction

Executed locally from the workspace root: [C06][C07]

```powershell
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/bind_config.py
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/receive_source.py
```

The prior reusable `real_window.py forward` continuation remains available for a complete independently bound MTR INPUT manifest. It reuses the existing CPU stand-in decoder and actual NMS, writer and reader; its capture wrapper joins adapter-input digests to persisted action keys. This task did not invoke it, so there are no new 64-query or six-return predictions and no actual adapter-input digest for this source packet. Previous synthetic predictions are not substituted for the requested real-source result. [C02][C11][N01]

No checkpoint, GPU, scoring or evaluation-label access occurred in this second stage. No remote operation was issued by this executor; the source-export handoff describes its own scope. Earlier artifacts remain preserved. [N01]

## Acceptance and reading record

The configuration plan and reception plan were hashed before their respective executions. The source packet arrived through `wait_threads` from the assigned data chat and was consumed after its completed publication. No user relay was needed. [C12][C13][N01]

Premise files closed: dispatch and matching PASS; previous review/handoff; actual formal configuration and archived attempt binding; exact bound BaseDataset/MTRDataset, map/history helpers and configuration files; source handoff/receipt/manifest, window, selected index, deployed slot record and missing-evidence record; generated configuration binding and reception receipt. Manifest verification authenticated the remaining packet files; it does not imply every context file was semantically reviewed. [C01][C02][C03][C04][N01]

Open/unread: mixed source scene, original raw roster, real timestamps, absolute anchor pose, complete static map, native MTR execution on this window and resulting prediction shard. The next useful input is the permitted selective source projection, not a checkpoint or repeated cached-row checks. No scientific model-effect conclusion follows from this local preparation. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/CONFIG_BINDING.json | 89123c5b34de0799d948b47eff3685bde500197f4c1e97e1db7d22726c739ebd
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/SOURCE_RECEIPT.json | 03e5973c7276750e52741cfdba400f01848743d67817ecef5388fd627812137a
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/DISPATCH_SOURCE_AND_LEDGER.md | b0f224f37ce8e9ddad324650e31153363326f96aab8f6a9f273f427fdf67f2b3
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/HANDOFF.md | 4d1864ea47de9a5adb626e02e1109317e3edc1ab259152087b442f166198cfc1
C05 | output | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/SOURCE_RECEIPT.json | regex "predictions_written": false | exactly 1
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/bind_config.py | 18dafd55055fb02e313da5753b0975977d17710695696df9c1c5e639682f266d
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/receive_source.py | bfcc28d56e79fcc6f2ee3c26a74c11c942a5925e96dacbf8f50f96b3aafc0364
C08 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py | 624 | contains "np.argsort(object_dist_to_center"
C09 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 153 | contains "sorted(set(historical_pool) - active"
C10 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/REVIEW_REAL_WINDOW.md | f88ca4e512f39eb0d074be7c23fc7a3bd215349fb68415c62323e77f09a19165
C11 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/real_window.py | 3f5757ad7ac7d86400280eb14687d4e4244e0509140d62c52868cc5a6d2cae19
C12 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/CONFIG_PLAN.md | 8e1ec3f62b4c47059b0a5aac957531e8efffbc20ba94b085f46bcc2b40bee053
C13 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/RECEIVE_PLAN.md | 6e92efa0d32787b2670acbc55f56847d8cf34fe015bdcda570165964c6474a97
N01 | nocode | Execution scope, provenance limits, reading record and future input requirement; no new scientific decision, remote access or end-to-end acceptance.
```
