# Package 1: carry-forward items after the code-review PASS (2026-11-14)

中文摘要：第 1 包代码复审第 3 轮 PASS（CODEX_REVIEW_ATTEMPT9，回复 70554b7b…，输入 837c9b43…）。复审通过的是当前字节；以下只涉及文字的清理不现在改动已通过的文件，留到下一次必须改这些文件时一并处理（compute_u_v4 冻结后需要重新冻结 u_approval_check_v2 与 stage v19），并在那次复审中披露。

## Approved bytes (do not edit without a new review)
- stage v19 07d96bb1...; run v17 1892de1e...; the other 11 modules as in CODEX_REVIEW_ATTEMPT8's REQUEST_RECORD.json.
- Full list: P1_ROUND2_FROZEN_SHAS_20261114.txt.

## Carry-forward (documentation only; Codex round-3 non-blocking 2)
1. formal_training_run_v17.soft_limits docstring: replace "durable before any kill" with wording that the reserve gives the worker an opportunity to finish writing evidence, subject to the stall and I/O limits in WORKER_RESERVE_DERIVATION_V2.
2. Self-check, finding-5 general-rule row: same qualification.
3. ENGINEERING_DECISIONS_V1 decision 2 is read together with WORKER_RESERVE_DERIVATION_V2 (an allowance, not a completed measurement).

## Next re-freeze trigger
compute_u_v4 frozen -> u_approval_check_v2 gets its real COMPUTE_U_V4_SHA256 -> stage v19 REVIEWED re-pinned. Fold items 1-3 into that revision, rerun the affected suites on 241, and disclose them in that review.
