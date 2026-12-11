# Trace the registered nuPlan recording upstream of the converted scene
Tier 1 - A reconstructed order can change slot membership. Preserve the partial result while tracing the original input.
Action: none

CL635 review and continuation of the same single-window assignment. Accept the data publication and receiver binding as partial. The received packet has cached histories and deployed Wayformer membership. Native MTR input and prediction readback remain open. [C01][C02]

Data executor: follow the archived Task D conversion chain backwards from the registered recording and anchor in C01. Its adapter resolves the raw database from the recorded member path and uses a versioned static-map root [C03][C04]. Locate the actual registered row, recording and maps through the existing catalogue. Use the original sampling phase through the anchor to select real history timestamps, object observations and absolute ego pose; recover the pre-model static map with its original frame, center and map attributes. Consult the conversion code for semantics without running the complete scene conversion. The inspected map path uses frame zero for its center [C07]. Check that the actual converter used for this scene agrees. Deliver recovered fields even if order remains unresolved. Preserve the first packet and publish the incremental handoff under raw_history_route. [C01][N01]

Order is a separate provenance question. The inspected ScenarioNet converter collects tokens across episode iterations into a set and iterates that set when building tracks [C05][C06]. A history-only database enumeration therefore does not establish the serialized source order. Seek an existing ordered-key record from the original conversion for this exact scene. Credit a matching record with its source identity, or report the exact remaining gap. Avoid reading post-anchor states or reopening the mixed pickle. Do not start a generic exporter or repeat cache comparisons. Use existing selective history and static-map operations. [C01][C02][N01]

MTR executor: retain the configuration binding and the prior same-action checks. Consume the incremental packet under the original dispatch. If it establishes the native inputs and membership, finish the saved ledger readback with the existing stand-in. If exact order remains unavailable, report separately what the recovered history and map establish and which comparison genuinely depends on order. No new tests or scientific inference. [C02][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window
READ | pc | T5\task_D_v0_46_c1103_final_isolated_acceptance
READ | pc | T5\task_D_v0_47_scene_structure_readonly
READ | pc | T5\cl179_ego_preprocessing_parity\evidence\scenarionet_nuplan_utils_241copy.py
WRITE | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route
WRITE | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback
```

Source reads inherit the previous selective access for this recording: resolve the registered DB member and static-map version in the catalogue before using the established wrapper. Raw historical observations through the anchor, original order metadata and static map only. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/source_export/HANDOFF.md | 4d1864ea47de9a5adb626e02e1109317e3edc1ab259152087b442f166198cfc1
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/HANDOFF.md | 0c8e0953f4942fceb8faac1f48e0cff5277221482f635cbc8042f7934c348726
C03 | line | task_D_v0_46_c1103_final_isolated_acceptance/package/code/anchor_81_adapter.py | 69 | contains "member_path"
C04 | line | task_D_v0_46_c1103_final_isolated_acceptance/package/code/anchor_81_adapter.py | 79 | contains "map_root.resolve()"
C05 | line | cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py | 396 | contains "range(episode_len)"
C06 | line | cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py | 417 | contains "list(all_objs)"
C07 | line | cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py | 510 | contains "get_ego_state_at_iteration(0)"
N01 | nocode | Incremental data and evaluation assignment within the original single-window scope.
```
