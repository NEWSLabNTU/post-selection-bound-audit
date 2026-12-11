# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b3_e1
- action: task-evidence-readback
- plan SHA-256: bb8671ea25f4654ef6126ed9cda094c77b49376132dcfda0b2e590b2b4cb71e1
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Context (b3, chain s2ei):
- Stage 1: readback r1 (executor v16i, delegated approval under CODEX_REVIEW_ATTEMPT59) returned COMPLETE with the watchdog proof published by supervisor v17i (no local recovery needed); gate reconcile released b3 and wrote the stage-1 entry a4_s2e_b99548f5_b3_r1. Five Q1c runs COMPLETE; q1c_r_f_1e4_1003 FAILED (batch PAUSED_AFTER_FAILURE): the child exited with code 2 after 9 h 50 min, not terminated by the supervisor, stderr "training time budget exceeded (gradient_norm_rescaled_count=0)"; prefix best checkpoint at update 24,960.
- This action reads the pinned RETURNED_PATHS evidence of all six rows (24 files, 333,263,783 raw bytes; for the failed row: failure_record, prefix_curve, steps and diagnostics). It decides nothing: stage-2 classes come from the frozen evidence acceptor at record-result. A time-limit stop requires the user's own decision afterwards (delegation item 6; amendment v6.3); no rerun, cap change or proceed record is part of this action.
- Executor: CHAIN_S2EI/execute_delegated_action_v16i.py (chain s2ei, frozen P2I_FROZEN_SHAS_20261117.txt); it refuses while an s2ef batch tree carries our marker (none expected).
- Local path length: the longest record path is 232 characters (Windows limit 260).

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT60，PASS）
REVIEW_RESPONSE_SHA256: efb45106aaa90951b681e26182acc58d948aac1ed96dac18d59b760baadcf92d
REVIEW_REQUEST_SHA256: 9b4303790ebe24e396d3b84a1ce7edd0de68617451cc10c6bc92447c7986a2df
PLAN_SHA256: bb8671ea25f4654ef6126ed9cda094c77b49376132dcfda0b2e590b2b4cb71e1

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 e80c1194550e
