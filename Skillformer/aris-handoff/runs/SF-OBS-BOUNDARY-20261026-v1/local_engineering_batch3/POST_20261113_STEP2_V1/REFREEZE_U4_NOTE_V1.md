# Re-freeze after compute_u_v4 (2026-11-14): review note

中文摘要：compute_u_v4 复审通过（CODEX_REVIEW_ATTEMPT11，870acd65…）后，把它的 SHA 写入 u_approval_check_v2 的 COMPUTE_U_V4_SHA256；同时按第 1 包复审第 3 轮的非阻断意见修正 run v17 中 soft_limits 的说明文字（预留只给出写完证据的机会，不保证）；stage v19 的 REVIEWED 中这两个文件的钉住随之更新。三处改动都只有本文列出的几行，没有其他逻辑变化。受影响的套件在 241 上重跑全部通过（第 4 节）。

## 1. Why
- compute_u_v4 passed review (CODEX_REVIEW_ATTEMPT11, tool 870acd65aa98752813c3b0b0550e2e93f95e7a08c201da53f3fd276d11a24e83). u_approval_check_v2 accepts U outputs only from the pinned tool, so the pin must be set (it was the fail-closed placeholder).
- Package-1 round-3 review (CODEX_REVIEW_ATTEMPT9) non-blocking 2: soft_limits' docstring promised durability "before any kill", and the self-check's finding-5 row was unconditional. Both were deferred to this re-freeze (P1_CARRY_FORWARD_V1.md).

## 2. Changes (complete; everything else byte-identical)
| file | was (approved) | now | change |
|---|---|---|---|
| u_approval_check_v2.py | aedd54ac... | 2a8701cd... | `COMPUTE_U_V4_SHA256 = "PIN_AFTER_FREEZE"` -> the reviewed compute_u_v4 SHA; the docstring sentence about the placeholder now states the freeze (the placeholder value is still refused by the unchanged check) |
| formal_training_run_v17.py | 1892de1e... | dc5048d2... | soft_limits docstring only: "so a failure record or a latched numerical observation is durable before any kill" -> "gives the worker an opportunity to finish writing ... before any kill; it is not a guarantee under arbitrary stalls or I/O failures (WORKER_RESERVE_DERIVATION_V2)" |
| a4_remote_stage_v19.py | 07d96bb1... | 6d04f344... | REVIEWED pins of the two files above only |
| test_lock_u_v2.py (test) | f10c5b45... | 6caba4ae... | test_placeholder_refuses now asserts the frozen pin, refuses an output of another tool, and still refuses the placeholder value |

## 3. Carry-forward items closed
1. soft_limits docstring: done (above).
2. Self-check, finding-5 general-rule row: read it with this qualification. The reserve gives the worker an opportunity to complete its evidence before the hard deadline; it does not guarantee durable evidence under arbitrary stalls or I/O failures. Missing evidence fails closed (stop and report). This note is the correction of record; the self-check v2 file itself is left as reviewed.
3. ENGINEERING_DECISIONS_V1 decision 2 is read together with WORKER_RESERVE_DERIVATION_V2: 600 s is an engineering allowance, not a completed measurement.

## 4. Verification (241, CPU only)
t241rf1 on the final bytes (u_approval_check_v2 2a8701cd..., run v17 dc5048d2..., stage v19 6d04f344...), all OK, outputs fetched (P1/SERVER_TESTS/t241rf1/FETCHED): eroster 18, eattempt 6, tierb 4, locku2 6 (incl. the frozen-pin test), stage19 14, stage19b 3, stage19c 2, entry2run17 9, rules2 25 (1 skipped: preregistration file not in the test copy), artifacts8 17, edet2 4, computeu4 5, run17fin 6 (2,587 s). Trainer suites not rerun: trainer v8 and its tests are unchanged and do not import the changed files.

## 5. Scope
This re-freeze does not change any logic, and authorizes nothing. The calibration batch still needs package 2 and its own approvals.
