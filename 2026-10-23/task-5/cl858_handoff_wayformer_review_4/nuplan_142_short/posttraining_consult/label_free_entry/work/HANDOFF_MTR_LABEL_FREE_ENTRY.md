# MTR label-free entry — local implementation handoff
Tier 1 - Incorrect input/action binding would invalidate paired gains; recover locally before a scientific ledger is released.
Action: none

Delivered under the assigned work directory: runnable entry, scoped editor adaptation, MTR adapter, synthetic input and separate formal/certificate prediction ledgers with label-free readback. CL635 research-core and reviewer tools v5 apply. This delivery is local preparation, not a scientific-ledger, training, server or label-access release. [C01][C02][C03][C04][N01]

## Implementation and reuse

| File / interface | What is implemented and reused |
|---|---|
| entry.py | Fixed ordered window/membership manifest and history/map NPZ input; full S0/deletion/replacement menu; separate packing directories; keyed prediction writer and readback. Imports CL131 atomic writers, hashing, ledger.load_shard, action_table and align directly. [C01] |
| editor.py | CL131 semantics.py copied with its import redirected to cl131.common and its local capacity set to 32. Function bodies retain the existing compact edit, identity, restoration and tensor-digest operations; upstream AutoBot dimensions are unchanged. [C02][C08] |
| mtr_adapter.py | Reuses trial_eval.mtr_predictions (context encoder then decoder, without model.get_loss). A scoped wrapper records the single actual batch_nms invocation and restores it in finally; it retains the same returned raw IDs/order and checks correspondence to raw final decoder output and conventional returned predictions. This adapter is serialized within this entry process, not offered as a concurrent shared-model service. [C03][C09][C10][C11] |
| prediction_view | Label-free scorer boundary: raw 64 xy/probabilities, independent Top-1 xy, actual kept-six xy and action keys. It is intentionally not the unchanged AutoBot score_window, whose generic minADE would minimize over 64 if fed the raw tensor. No ADE or policy score is computed here. [C01][C12][N01] |

Output trajectories are native center-local xy in metres, first 30 future frames at +0.1 through +3.0 seconds. Frame metadata, target identity, native slot IDs, ordered candidate IDs, post-action IDs, input tensor digests, seed, checkpoint identity and packing are retained. Map/target inputs stay fixed for edits. The eventual scorer must supply authorized targets in that same local frame, with its registered validity and millimetre conversion; this entry does not rotate unknown labels or read them. [C01][C02][N01]

## Input producer boundary

The normal entry consumes INPUT.json with a fixed ordered windows list. Each row binds one NPZ digest and metadata (window_id, target_id, 32 slot_ids, cand_ids, integer center_objects_type, dataset_name and frame). The NPZ contract is the four coupled CL131 agent fields under s0_ and cand_, plus the six fixed w_ fields listed in entry.py. Unknown fields are rejected before array retrieval. Object identities must be supplied from the established native history/map producer; they are not inferred from positions or reranked here. [C01]

The inspected CL722 history/map producer supplies native MTR history/map fields but does not itself establish a complete ordered outside-candidate cache for this entry. A real handoff must bind those already-transformed candidate rows and their provenance with the fixed window/slot list. This delivery demonstrates the explicitly permitted equivalent synthetic record through the same entry; it does not claim that real nuPlan cache extraction or candidate reconstruction has run. No raw-scene deserialization or evaluation H5 read was performed. [C13][N01]

## Executed local example

Working directory: this work directory. Actual commands used:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
python entry.py demo --out demo_run_01 > demo_run_01_stdout.json
python entry.py readback --ledger demo_run_01/formal > formal_readback_cli.json
```

Both commands returned exit code zero. The machine has PyTorch 2.8.0+cpu and no available CUDA device. The example executes a synthetic context encoder/decoder, the existing trial_eval prediction entry, the bound actual motion_utils.batch_nms, this adapter, writer and CL131-based reader. It loads no trained checkpoint; checkpoint identity is explicitly NONE/synthetic. Synthetic maps use two polylines and are not a 768-polyline production-input validation. [C04][C06][C07][N01]

| Saved result | Observed readback |
|---|---|
| One full 32-slot window, four named outside candidates | 156 actions: 1 native, 31 deletions, 124 replacements. [C04] |
| Formal / certificate | Formal batches 128 and 28; certificate 156 batches of one. Both have identical ordered action identities. [C04][C05] |
| Full queries / probabilities / returned six | Shapes [156,64,30,2], [156,64], [156,6,30,2]. Actual returned IDs are preserved and indexed reconstruction equals saved returned trajectories. [C04] |
| First deletion | native-01 removed, native-31 moves left, tail is null/false padded; target remains ego. [C04] |
| First replacement | native-01 replaced by outside-A at the tail after compaction; no reranking. [C04] |
| Exact probability tie | Synthetic queries 0 and 1 tie at the maximum; independent stored Top-1 is raw ID 0. The observed NMS return begins 0,1; this fixture does not demonstrate a baseline-outside-six case. [C04][C03] |

Evidence paths: demo_run_01/input/INPUT.json; demo_run_01/formal and demo_run_01/certificate (HEADER.json, LEDGER.jsonl and w/*.npz); demo_run_01/READBACK.json. Each ledger row binds its shard digest, and each header binds input/model/packing and the implementation files. The normal reader verifies shard bytes before reconstructing the scorer-facing view. [C01][C04][C06][C07][C12]

The acceptance plan was hashed and passed its document gate before the example. Its four bounded negative cases were exercised in a local Python invocation using load_input, validate_window and prediction_view: duplicated candidate identity, incorrect manifest digest, an added center_gt_trajs NPZ member, and a changed returned raw ID. Each was rejected; reasons and normal-entry restoration/alignment evidence are saved in demo_run_01/NEGATIVE_AND_READBACK.json. The extra future-named member contained synthetic zeros. This is bounded acceptance evidence, not a new generic validation framework. [C05][C14]

## Runnable real-model path and unexecuted boundary

The predict subcommand constructs MotionTransformer from a resolved JSON configuration, checks configuration/checkpoint digests, strictly loads state_dict, uses the configured intention-point file, and executes the same no-loss adapter [C03]. It records model/NMS source and intention-point digests. It requires the native UniTraj dependencies and CUDA extensions in the later released environment; the PC snapshot is not asserted identical to deployment. [C03]

Illustrative later command, not executed or authorized by this delivery (replace named values with the designated delivery bindings):

```text
python entry.py predict --input INPUT.json --input-sha256 INPUT_SHA --out NEW_FORMAL_DIR --packing formal --seed 20261007 --unitraj-root UNITRAJ_ROOT --config RESOLVED_CONFIG.json --config-sha256 CONFIG_SHA --checkpoint DESIGNATED_FINAL.ckpt --checkpoint-sha256 CHECKPOINT_SHA --device cuda:0 --matmul-precision highest
```

Run certificate packing through the same CLI with its separate fresh output directory and packing=certificate under the later release. The CLI refuses an existing output directory rather than mixing checkpoint/input/packing bindings. It marks outputs as local preparation, not scientific ledgers. [C01][N01]

Not established here: actual checkpoint receipts/selection, real MTR forward, real future-placeholder independence, deployment-source compatibility, full native input construction, real formal/certificate numerical differences or production resource behavior. Required decoder future keys are generated as zeros inside the adapter, and losses are not invoked; this static construction is not a replacement for the registered real-entry future-independence evidence. Before a released target forward, bind the actual deployed source/configuration, candidate-cache provenance, designated checkpoint/seed and registered numerical settings. This is the remaining execution boundary, not a request for a new scientific choice. [C03][C09][N01]

## Reading record

Premises: dispatch and matching PASS; signed v2 context and A/B signature records; CL131 common/editor/ledger and scoring interface; CL722 prediction entry and history/map producer; relevant MTR encoder/decoder/NMS and native input-type/configuration clauses. Source-to-consumer mapping is explicit above. The original files were not patched. Unread: evaluation labels, protected data, real checkpoint contents and live server state. No server connection, training action, policy gain or scientific label read occurred. [C08][C09][C13][C15][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/demo_run_01/READBACK.json | 61eff547da69d8fe931116f72e59f0aa8d351e0ac92881c22982c2bb6d34e426
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/demo_run_01/NEGATIVE_AND_READBACK.json | 2dcbed560d4fbc47a1efeca6b5f50c048ed0c8cf9e0c134979659f75da04066f
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/demo_run_01/formal/HEADER.json | 3b8a7994863230ea21b28b85413a2ba63824392e5471a60f65933c395031c92a
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/demo_run_01/certificate/HEADER.json | 34a023863d40976594fc681346b0ddd438437c7b6563fb8e3f7106ba66b53202
C08 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C09 | sha | cl722_mtr_trial_dispatch/trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C10 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 61 | contains "self.nms.batch_nms = record"
C11 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 63 | contains "output = self.entry(self.model, batch)"
C12 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 190 | contains "upstream_ledger.load_shard"
C13 | sha | cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py | 24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486
C14 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/ACCEPTANCE_PLAN.md | 3121c87bf2a1b4a7f44ddc22f9cb4f747ab3254cba3288419ffdda33bf730de1
C15 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/DISPATCH_MTR_LABEL_FREE_ENTRY.md | 6f5678bc1af0d8efd47225bc80c638b8748852492de1a3152d2ff620b44d388e
N01 | nocode | Scope, local execution account, future handoff requirements and limitations; no empirical scientific or remote-status claims.
```
