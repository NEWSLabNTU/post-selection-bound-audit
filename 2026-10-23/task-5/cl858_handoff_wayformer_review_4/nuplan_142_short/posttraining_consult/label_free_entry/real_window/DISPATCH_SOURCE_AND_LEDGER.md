# Single-window nuPlan source export and MTR prediction-ledger handoff
Tier 1 - An incorrect source order or frame would undermine the paired replacement. Recover by tracing the same window before any scientific inference.
Action: none

CL635 assignment in two stages. The CL722 data executor owns the source export. The original MTR evaluation executor owns preprocessing and ledger readback. Use the window and action already bound in C01/C02: recording 2021.05.13.17.53.42_veh-35, anchor 1620928605001142 microseconds, target ego, remove 351ca0a1b36c533a and insert 02f8f8a4aaf75bcb. [C01][C02]

Data executor: use an existing history-only export, or an existing selective reader restricted at source to observations through the anchor and static map geometry/attributes. Use the established data access wrapper and input catalogue to resolve the source for this recording. Export the original ordered history rows with source IDs before history filtering, sorting or 32-slot truncation; include timestamps, valid observations, target identity, anchor pose, frame convention and the complete static map used as input for this scene before model preprocessing. Preserve ordering evidence from the source/producer. A sorted ID list or concatenated cache roster cannot recover it. Bind the source locator, extraction command, relevant code/config identities and output digests. Select the window identified in the bound handoff [C02]. Reading a mixed scene with a generic pickle loader and discarding future states afterwards is outside scope. If a selective source cannot supply the historical source order, report the precise missing evidence and deliver the recoverable fields. [C01][C02][N01]

Write the local packet and English HANDOFF.md under real_window/source_export. Publish the handoff with its digest and receipt after the packet is complete. Remote input access is read-only; use existing routes for this window only. No development labels, future states, model outputs, GPU time or changes to other jobs. [N01]

MTR executor: receive the packet from that directory after delivery. Reuse the earlier editor, writer, reader and adapter. Bind the actual nuPlan MTR config and producer, including the target frame, history filtering, native slots and outside-candidate identity. Preserve the experiment's registered edit order. If native MTR selection differs from the cached membership, document the precise difference before claiming this same replacement. Reuse accepted local comparisons; focus on the new links from the original roster to MTR arrays, then from the actual adapter input to the saved prediction shard. By the named replacement action, match object ID, history features, validity mask, per-frame and last positions, and input digest. Keep the same target and map across native, deletion and replacement. Use the existing checkpoint-independent stand-in decoder and NMS; report its provenance alongside the saved 64-query and six-return readback. Deliver reproducible invocation, evidence and conclusion under real_window/mtr_source_readback. No scoring, added test suite or checkpoint dependency. If the data producer reports a partial packet, credit usable fields and identify any remaining upstream dependency. [C01][C02][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json
READ | pc | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj
READ | pc | T5\cl131_post_seed2_tools\tools\cl131
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json
WRITE | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\source_export
WRITE | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback
```

The manifest is a locator. Existing approved selective routes may resolve their physical past-record and static-map sources from the data executor's catalogue. The remote read scope follows those two projections for this window only. The evaluation executor consumes the exported packet on the PC. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/REVIEW_REAL_WINDOW.md | f88ca4e512f39eb0d074be7c23fc7a3bd215349fb68415c62323e77f09a19165
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/HANDOFF_REAL_WINDOW.md | 87e20198421e5286fedd696d7ed79386836b4802b26fd06019d95b54f2bde859
N01 | nocode | User-authorized data and evaluation assignments and handoff conditions.
```
