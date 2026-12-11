# Implement the MTR label-free prediction entry on the PC
Tier 1 - Incorrect edit identity would invalidate paired gains. Recover by correcting the local implementation before a scientific ledger is produced.
Action: none

**Assignment to the MTR evaluation executor.** Deliver working local code and a short handoff under cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work. Connect the fixed window and membership input to MTR evaluation, the prediction writer, and a label-free readback through the intended consumer interface. Prepare the nuPlan main ego path first and preserve the shared prediction contract for WOMD. This is local implementation work under CL635 and the signed v2 clauses, with no server, evaluation-label, scientific-ledger or training release. [C01][C02][C03][N01]

**Input and edits.** Reuse the existing editor and ledger operations where they fit. Trace C04/C05 and C10 before adapting any hardcoded AutoBot dimensions. Start from the established history/map producer and ordered slot and candidate identities, or an equivalent synthetic record through the same entry for local demonstration. Preserve window, target, frame convention, object identities and action order. Emit native, compact deletion without refill, and compact replacement with the named candidate at the tail. Move every coupled history, validity and position field together. Keep target and map fixed. No scene reranking after an edit. Carry seed/checkpoint and packing identity. [C01][C04][C05][C09][C10]

**Forward and outputs.** Reuse the MTR evaluation entry, with synthetic or zero placeholders for required future fields. C08 exposes the conventional prediction return. Bind the raw final decoder output and the indices from the same actual NMS invocation (C06/C07). Record for every action the 64 post-softmax probabilities, raw-query xy trajectories on the registered 30 scoring frames, the actual returned six raw IDs and their order, and their corresponding six trajectories directly or by lossless indexed readback. Preserve the independent full-64 Top-1 tie rule. Respect the registered coordinates, time origin and units at the scorer boundary. Support within-window formal batches of 128 with the actual tail and separate single-action certificate packing. Separate artifacts for each packing, aligned by action identity. Match the installed/deployed interface in the later target handoff where it differs from the PC source snapshot. [C01][C06][C07][C08][N01]

**Delivery.** Use the normal entry, writer and label-free readback for one minimal local example with a named outside candidate. Show the three action types, resulting identities and returned query dimensions from the saved ledger. Record the exact invocation, paths, reused entry points and what actually ran. Credit existing checks and use existing fixtures/dependencies when available. If native CUDA extensions or a final checkpoint are unavailable locally, deliver the runnable target path and identify precisely what was exercised with a stand-in and what requires a later released target forward. No new test suite or generic validation framework. No training checkpoint selection, real development/held-out labels, policy gains, production GPU run or server changes in this assignment. [C01][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md
READ | pc | T5\cl131_post_seed2_tools\tools\cl131\semantics.py
READ | pc | T5\cl131_post_seed2_tools\tools\cl131\ledger.py
READ | pc | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py
READ | pc | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py
READ | pc | T5\cl722_mtr_trial_dispatch\trial_eval.py
READ | pc | T5\cl722_mtr_trial_dispatch\supp06_womd_eval_history_241.py
READ | pc | T5\cl131_post_seed2_tools\tools\cl131\common.py
READ | pc | T5\cl131_post_seed2_tools\tools\cl131
READ | pc | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj
READ | pc | T5\cl722_mtr_trial_dispatch
WRITE | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work
```

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C04 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C05 | sha | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C06 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
C07 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py | bc09a049815e5338744104186412a762ae0ec7b40c78dda4d19b9d8d46eba575
C08 | sha | cl722_mtr_trial_dispatch/trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C09 | sha | cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py | 24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486
C10 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
N01 | nocode | Local implementation assignment and intended scientific contract.
```
