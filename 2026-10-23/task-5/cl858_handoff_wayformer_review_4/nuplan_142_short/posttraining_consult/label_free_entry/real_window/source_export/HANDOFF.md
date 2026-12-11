# Single-window source export: recoverable history packet
Tier 1 - Treating cached selection order or a clipped map as original source input would invalidate the downstream comparison. Preserve this boundary until the missing source projection is supplied.
Action: none

Delivered for the first stage of the bound dispatch. **PARTIAL: recoverable cached history is ready for the MTR executor; original source order, absolute anchor pose, actual history timestamps and the complete static map remain open.** The dispatch expressly permits a partial packet with precise missing evidence. This handoff grants no additional access or execution authority. [C01][C03][C04][N01]

The fixed window is recording **2021.05.13.17.53.42_veh-35**, anchor **1620928605001142 microseconds**, target **ego**, scenario **d82968fd52805109**. Remove **351ca0a1b36c533a** and insert **02f8f8a4aaf75bcb** using the existing compact-replacement action **[2, 1, 0]**: remove native cache row **1**, shift subsequent rows and append outside candidate row **0** to slot **31**. These cache identities are preserved, rather than converted into a claim about native MTR membership. [C02][C04][N01]

## Ready to consume

All paths below are relative to this handoff. The packet manifest binds the files, extraction scripts and archived metadata receipts; the handoff, gate receipt and publication record are bound separately to avoid circular hashes. [C03]

| Artifact | Meaning and acceptance boundary |
|---|---|
| `CACHED_HISTORY_INPUTS.npz` | Authenticated existing history member, byte-for-byte unchanged. It contains the four agent fields for native cache and outside candidates, plus the existing map polylines, mask and target index. All eleven arrays were reopened without pickle and compared by dtype, shape and value bytes. [C03][C04] |
| `CACHE_INDEX_SELECTED.json`, `ROW_ROSTERS.json` | This window's two separate post-selection rosters: 32 native cache rows and 104 outside rows, with source object IDs and valid frame indices. Neither roster nor their concatenation establishes original pre-filter order. [C03][C04][C05][N01] |
| `WINDOW.json` | Bound action, target identity, anchor time, array interpretation and explicit absent metadata. Historical arrays have 21 frames and 39 feature channels; actual per-frame timestamps and absolute anchor pose are absent. No uniform timestamp grid or world pose was manufactured. [C03][C04][N01] |
| `NATIVE_SLOT_PROVENANCE.json` | Remote selected ego provenance, line 5, group `dev-v1_sample-0-0-4`. Its ordered native slot IDs match the cached native roster. It provides a deployed Wayformer selection link, not the original roster or native MTR selection. [C04][C05][N01] |
| `SOURCE_LOCATOR.json` | The manifest-selected scene, declared digest, production metadata and physical relocation observed by file stat. The scene digest was read from the manifest; scene bytes were not opened or independently hashed. [C03][N01] |
| `wayformer_producer_snapshot.py`, `PRODUCER_CONFIG_READBACK.json` | Inspected deployed producer code and parsed configuration readback. Their remote digests match the existing production binding. This is Wayformer producer provenance; it does not certify the active MTR configuration. [C03][C06][C07][C10][N01] |
| `MISSING_SOURCE_EVIDENCE.json`, `READBACK.json` | Precise upstream gaps and the successful partial-packet preservation checks. Full source export and end-to-end MTR acceptance remain open. [C04][C08][N01] |

The map in this packet has shape **384 × 30 × 29** and is the existing preprocessed, clipped Wayformer map. It is not the complete static map before preprocessing and cannot be used to invent the missing MTR map centers or world frame. Cached histories are producer-derived target-centric values. The inspected transform subtracts target position, rotates positions and velocity by negative target heading, and subtracts target heading from agent headings. This identifies the inspected producer convention; recovering absolute anchor pose from those normalized arrays is unsupported. [C04][C06][N01]

## Source trace and unresolved dependency

The approved manifest lookup resolves this window to `sd_nuplan_v1.1_d82968fd52805109.pkl`. The current source-root alias resolves the selected scene under `/home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios/`. The manifest declares an 81-frame production format with anchor frame 20. The packet archives three successful read-only metadata requests through the established access wrapper. They read the locator, source catalogue names, producer/configuration and selected slot metadata, without loading the mixed scene or H5 arrays. [C03][C08][N01]

The inspected catalogue exposes mixed scene pickles and dataset metadata. No existing source-selective history plus complete-static-map projection was identified in that inspected route. This bounded finding does not assert that such an export is absent elsewhere. The deployed producer calls `read_scenario` before preprocessing; local `cache_build.py` similarly calls `unpickle_scene` before `history_only`. Executing either route on the mixed source would exceed the dispatch, so neither was executed here. [C03][C06][C08][C09][N01]

The inspected producer iterates `tracks.items()`, then filters history-invalid rows, distance-sorts and truncates. Its saved provenance translates selected indices back to IDs but does not save the full original roster or discarded rows. Thus the matched native provenance closes a cache-slot identity link while leaving the requested original source ordering unresolved. The earlier source-to-cache binding digests are retained verbatim and were not regenerated. [C03][C05][C06][N01]

Required upstream evidence is a source-selective export for this fixed window containing original ordered track IDs and rows, including history-invalid rows; historical observations with actual timestamps; target anchor pose and coordinate metadata; complete static map geometry and attributes; and producer/order evidence. A full mixed-scene load followed by future removal is outside this assignment. [C01][C08][N01]

## Reproduction and receiver boundary

From the workspace root, verify the delivered packet with:

```powershell
python -B cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/export_packet.py --verify
```

The default invocation builds the packet from the existing authenticated PC history member and archived metadata receipts. It performs no remote access. The three archived extraction requests, their exact command bodies, return codes, stream digests and original wrapper sequence numbers are under `receipts/`; the corresponding named request scripts are alongside this document. [C03][C11]

The MTR executor can receive the preserved histories, identity rosters, validity observations, cached map and deployed slot provenance now. It must retain the partial status when reporting acceptance and bind actual MTR preprocessing, configuration and ledger separately. Do not substitute the cache rosters for original source order or the clipped map for complete map input. No development labels, future-state arrays, model outputs, checkpoint inference, GPU work or changes to other jobs were performed in this task. [C01][C04][C08][N01]

Reading record: dispatch and matching adjacent PASS, its bound prior review/handoff, existing single-window history inputs/readback, relevant cache producer tools, production binding, named remote source metadata and deployed producer/configuration/selected provenance. The acceptance plan was recorded after the initial locator lookup and before packet extraction. Original mixed scene contents, raw future observations and complete map contents remain unread. This delivery credits the available fields and stops at the concrete upstream projection dependency allowed by the dispatch. [C01][C03][C08][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/DISPATCH_SOURCE_AND_LEDGER.md | b0f224f37ce8e9ddad324650e31153363326f96aab8f6a9f273f427fdf67f2b3
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/HANDOFF_REAL_WINDOW.md | 87e20198421e5286fedd696d7ed79386836b4802b26fd06019d95b54f2bde859
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/PACKET_MANIFEST.json | db8b06187d9e2c40dea87e0d45e8cb044f6c776467561a2b3148c34b8118fbef
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/READBACK.json | a7f1210aff9c09fe3fd69a7d18dcfa6f44b768c1b0c4ec45fd1fa4e922aa5572
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/NATIVE_SLOT_PROVENANCE.json | 964f72de6a57bf1a02990f2f9ffdf1f2374643d27382d45fbe9bf2e014f897db
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/wayformer_producer_snapshot.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/PRODUCER_CONFIG_READBACK.json | a8f80117cd29b3fa8b47907bb588fccfaeeb5513d83daf27cdc704a4c808e33a
C08 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/MISSING_SOURCE_EVIDENCE.json | 049a1d01a26db2160913629810ba535a9a038378ecb819ffc72de8135f3b631c
C09 | sha | cl131_post_seed2_tools/tools/cl131/cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C10 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C11 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/export_packet.py | c53c304ada1f3158e857304852e17270c1d895ad9d3749647910d949f299bcc3
N01 | nocode | User-authorized first-stage source export, partial-delivery boundary, inspected scope, operational read boundaries and limits of inference; no additional authorization or scientific acceptance.
```
