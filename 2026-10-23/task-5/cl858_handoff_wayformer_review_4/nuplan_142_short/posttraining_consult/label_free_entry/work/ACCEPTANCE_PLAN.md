# MTR local prediction-entry acceptance plan
Tier 1 - Incorrect action identity invalidates paired analysis; recover locally before scientific execution.
Action: none

Inputs: synthetic fixed-membership history/map rows. Output: local demonstration ledgers and readback evidence. No real input, checkpoint, future label or server is used. This plan precedes the first demonstration execution. CL635 research-core and reviewer tools v5 apply. [N01]

| Property | Entry / evidence | Passing case and origin | Single-field failure case |
|---|---|---|---|
| Fixed identities and coupled edits | entry.run_window and adapted editor | S0, compact deletion without refill, named-candidate tail replacement; restore deleted row to reproduce native tensors. Contract: dispatch and CL131 editor. | Duplicate outside candidate identity is rejected by input validation. |
| No future input member | entry.load_input | Numeric history/map allow-list [C01]; placeholders are created in the adapter, not loaded. | Extra center_gt_trajs member is rejected before array retrieval. |
| Same-call raw/NMS output | Adapter.forward | Raw final decoder values and the six actual NMS IDs/trajectories agree with the conventional return; full-64 argmax uses lowest ID on ties. | Change a stored kept ID; indexed readback disagrees with stored six trajectories. |
| Packing and consumer linkage | demo / cl131.ledger.load_shard, action_table, align / prediction_view | One 32-slot synthetic window with four outside objects gives 1+31+31*4=156 actions, formal chunks 128/28 and 156 certificate chunks of one; lossless readback, identical action keys. Counts derive from the declared fixture and full menu. | Input manifest digest mismatch rejects the input. |

The CPU example uses a synthetic decoder and the bound real NMS utility through the same no-loss entry, adapter, writer and reader. It cannot establish MTR checkpoint correctness, native CUDA behavior, future-independence of real MTR or numerical packing invariance. The real CUDA/config/checkpoint CLI remains a later released target path. The bounded negative examples exercise the listed failure cases without a new test framework. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
N01 | nocode | Prospective local acceptance properties, fixture arithmetic and execution boundaries, not empirical results.
```
