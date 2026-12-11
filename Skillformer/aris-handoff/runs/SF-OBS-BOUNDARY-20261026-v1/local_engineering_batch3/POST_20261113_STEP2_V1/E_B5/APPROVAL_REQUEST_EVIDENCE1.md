# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b5_e1
- action: task-evidence-readback
- plan SHA-256: a98e370a61e3e59a8d8a2096853dd2f1db1d992f9a53d549c87d9918747bdafc
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Context (b5, the E-det solo, chain s2ei):
- Stage 1: readback r1 (executor v16i, delegated approval under CODEX_REVIEW_ATTEMPT67) returned COMPLETE; batch ALL_RUNS_ENDED with no pause, 2026-11-20T03:08:04Z-03:32:52Z; edqa_so CHILD_EXIT0 after 1,487 s wall (one admission); gate reconcile released b5 and wrote the stage-1 entry a4_s2e_b99548f5_b5_r1. The solo window is disjoint from the pair window (b4: 2026-11-19T15:27:35Z-16:33:39Z).
- The stage-1 summary pins edqa_so COMPLETE with a checkpoint present whose SHA-256 equals the two pair checkpoints recorded at b4 stage 1 (1cfb5d48...). This is a stage-1 observation only; determinism and the lane release are decided by edet_report_v3 on the accepted evidence of all three rows.
- Order (CODEX_REVIEW_ATTEMPT67 non-blocking item 1): b5 ran and its r1 settled before the b4 C7 e1 (READBACK_PASS, stage 2 recorded for both pair rows); this action is the last C7 of the triple.
- This action reads the pinned RETURNED_PATHS evidence of the solo row (4 files, 10,345,608 raw bytes: provenance, prefix curve, steps and diagnostics). It decides nothing: the stage-2 class comes from the frozen evidence acceptor at record-result. After it, the E-det triple state and edet_report_v3 are computed locally from the ledger and the evidence; Q2 needs COMPLETE_VALID.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Executor: CHAIN_S2EI/execute_delegated_action_v16i.py (chain s2ei, frozen P2I_FROZEN_SHAS_20261117.txt).
- Local path length: the longest record path is 223 characters (Windows limit 260).
- Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843; reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT69，PASS）
REVIEW_RESPONSE_SHA256: 96a4b5bb51717bd55bf162d0a4a5824c4c4775b09e2cdfbefe98521539337c52
REVIEW_REQUEST_SHA256: 4f7e69148f6b7361eefd4c1736b2ebeaca03b115c20eefff69cebcce9593b6ac
PLAN_SHA256: a98e370a61e3e59a8d8a2096853dd2f1db1d992f9a53d549c87d9918747bdafc

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 c8e5b669a1cd
