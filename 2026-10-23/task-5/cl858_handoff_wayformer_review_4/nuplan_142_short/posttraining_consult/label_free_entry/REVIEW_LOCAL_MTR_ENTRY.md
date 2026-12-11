# MTR label-free entry | local delivery review
Tier 1 - Incorrect action identity would undermine paired gains. The local demonstration is reproducible from its stored synthetic shards.
Action: none

**Decision.** Accept the PC preparation deliverable against the dispatch, including its explicitly permitted synthetic-record route. The acceptance covers the path from supplied transformed rows through action edits and decoder capture to persisted predictions and label-free readback. Scientific ledgers, S4 and checkpoint inference require their respective later release and evidence. [C01][C02][N01]

**Independent readback.** Opened both saved window shards, matched SHA-256 to their respective ledger indices, compared ordered action keys, post-edit identity lists and edited-input digests across packings for every action. Each contained one native input, 31 deletions and 124 replacements. Formal chunk sizes were 128 and 28. Certificate packing used 156 single-action calls. Across every row, indexing the stored 64 by the returned six IDs reproduced the saved six xy trajectories exactly [C03][C04][N01]. The stored Top-1 matched the first maximum of the 64 probabilities. Shapes were 156 by 64 by 30 by 2 for raw xy and 156 by 6 for retained IDs. These are independent checks on delivery artifacts, with no new test code retained. [C03][C04][N01]

**Mechanism.** The editor copies the retained rows, shifts the later rows and pads the tail for a deletion. A replacement fills that tail from the named outside candidate. The adapter captures the input and output of the actual NMS invocation used by the decoder. The CPU example used the synthetic decoder plus existing NMS. It demonstrates the format and pairing, including six-mode readback. Its outputs give no evidence about prediction accuracy, trained-model numerical sensitivity or future-field independence. [C04][C05][C06][N01]

**Next dependency.** Bind a fixed nuPlan window, target, native-slot IDs and ordered outside IDs to transformed histories/masks/positions produced in the same target frame. Identify the producer upstream of the 32-slot truncation. The CL722 WOMD history/map example cited by the delivery retains native model fields and cannot by itself supply those outside rows. This preparation can proceed independently of final weights. After the designated checkpoint and target release, exercise the real model with the bound config, source and numerical settings. The local review did not access evaluation labels, servers or checkpoint payloads. [C02][C03][C07][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/DISPATCH_MTR_LABEL_FREE_ENTRY.md | 6f5678bc1af0d8efd47225bc80c638b8748852492de1a3152d2ff620b44d388e
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/HANDOFF_MTR_LABEL_FREE_ENTRY.md | d6d7155526038a17f8b3a94b83b71522c9573af4f70f053a511b189f114c0d24
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/demo_run_01/READBACK.json | 61eff547da69d8fe931116f72e59f0aa8d351e0ac92881c22982c2bb6d34e426
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C07 | line | cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py | 94 | contains "shape[:2] != (32, 21)"
N01 | nocode | Scope of documentary review and independent readback.
```
