# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b4_e1
- action: task-evidence-readback
- plan SHA-256: 29d58811feb1ac53d7bece54415992b6e0cecc282a79c9f5b7334837e666dfaf
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Context (b4, the E-det pair, chain s2ei):
- Stage 1: readback r1 (executor v16i, delegated approval under CODEX_REVIEW_ATTEMPT66) returned COMPLETE; batch ALL_RUNS_ENDED with no pause, 2026-11-19T15:27:35Z-16:33:39Z. edqa_pa and edqa_pb were admitted one second apart (both admission 1) and ended together, each CHILD_EXIT0 after 3,963 s wall; gate reconcile released b4 and wrote the stage-1 entry a4_s2e_b99548f5_b4_r1.
- The stage-1 summary pins both runs COMPLETE with a checkpoint present; the two final checkpoint SHA-256 values recorded there are equal (1cfb5d48...). This is a stage-1 observation only: determinism is decided later by edet_report_v3 on the accepted evidence, together with the solo run.
- This action reads the pinned RETURNED_PATHS evidence of both rows (8 files, 20,691,212 raw bytes: provenance, prefix curve, steps and diagnostics per row). It decides nothing: stage-2 classes come from the frozen evidence acceptor at record-result; the E-det triple state needs the solo batch b5 and its C7 as well.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Executor: CHAIN_S2EI/execute_delegated_action_v16i.py (chain s2ei, frozen P2I_FROZEN_SHAS_20261117.txt).
- Local path length: the longest record path is 223 characters (Windows limit 260).
- Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843; reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT67，PASS）
REVIEW_RESPONSE_SHA256: 9cef80c7c716772f027d471fdb61f3c7306ba099dcef0a575e42dfc0a501c603
REVIEW_REQUEST_SHA256: c15f4c344ef002d1b5681e13cbef4cd71e567ed982798b4a53270f31005c18a0
PLAN_SHA256: 29d58811feb1ac53d7bece54415992b6e0cecc282a79c9f5b7334837e666dfaf

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 f420257e1319
