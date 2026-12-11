# Review request: rerun chain code, package R1 (code review, round 1)

> 中文摘要：16 h 重跑链的代码复审，第 1 轮。实现依据是已通过设计复审的 v10.1。服务器测试共 40 项全部通过：调度器 13、supervisor/remote 5、v24 逻辑 7、认定与选择 15。用真实原批次计划做的本地干跑准备也已通过。本地真实入口演练（到 SSH 边界）正在做，结果会补交。请一次列出全部阻断项。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only code review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy.

**Design.** `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`) is v10 (your round-10 PASS) plus your one wording fix. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`.

**Code** (`…/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/`):

| File | SHA-256 | Origin |
|---|---|---|
| `a4_remote_stage_v17r.py` | `76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae` | v17's closure, controls, codec and admission code unchanged; new `check_batch`, `run_one` entry check, `evaluate_guard`, `schedule`, `main`, `rerun_identity` |
| `a4_detached_supervisor_v15.py` | `931051fd16e5e6b273c13ffae5a1ddc685f281211de3373ef60089cc1da19760` | v14 + asserted replacements (`RERUN_BUILD_PARTS/derive_supervisor_v15.py`) |
| `a4_detached_remote_v16.py` | `ffb48c40fc2bfeec0b66b27958307f07048a330e07b9add51e64251d97ec8021` | v15 + asserted replacements (`derive_remote_v16.py`) |
| `a4_detached_accept_v15.py` | `613c428753496ed3ea845f29b916ae6d5901f99a1abb6acf95591e8fdeeecb4a` | v14 + asserted replacements (`derive_accept_v15.py`) |
| `a4_action_common_v24.py` | `cbd9e53ed8b256eb7b31df2b2681b58219e0e3345cff47704c17d35230cc2ce3` | new; imports v23 for batch-independent helpers |
| `a4_action_gate_v24.py` | `fb4af36a22fde0a9969fea12373fcb11b29ed9ba44aeea6bc7b5ee65eee2b369` | v23 + asserted replacements (`derive_gate_runner_v24.py`) |
| `a4_action_runner_v24.py` | `1142db5a8f3bce36b23fc75af3d2d11d84d1f9e6740edfc85a2dffdbeeb7db3d` | v23 + asserted replacements (same script) |
| `coexistence_evidence_v2.py` | `040d557f6ec9f0a735c31ab345d514a82b82c2e850df251c83f222f3019d8cff` | new |
| `classify_attempt_v1.py` | `fd2693bcaa2a35283750cea200328fd05952a3dc622cffc2b2adc6a10b8aff0d` | new |
| `amended_state_v1.py` | `cf11841ea21ab9ad8edebf6f7cb15704d1416ab2d6d3dcf87e9caa2d1738e170` | new |
| `execute_delegated_action_v14.py` | `ee0081158575f9ada19b275213c3c12daf151d269e8c0f206b22b49ef6e22a2e` | v13 + new `prepare()` (`derive_executor_v14.py`, `executor_v14_prepare.py`) |
| `prepare_rerun_v1.py` | `af7137302b32c79628caaf7bd75ed2001d70febaa7e3069a7bed2c9a69d2590f` | new |

The derivation scripts in `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_BUILD_PARTS/` assert every replacement exactly once, so the diff to each parent is reproducible.

**Tests** (server, CPU only; runner `run_server_tests_v3.py` `0525c36a…c00c`; records under `…/POST_20261110_FORMAL_CHAIN_V1/SERVER_TESTS/`):

| Suite | Result | Record | Covers |
|---|---|---|---|
| `stage17r` (`test_stage17r_v1.py`) | 13/13 | `s17r1250` | identity; guard precedence; stamp records; readmission and exhaustion (five exit 3, five exit 5, mixed); late spawns then guard refusal; clock stop before admissions 1 and 2; overdue flag per admission; run-one entry check (late child, wall-clock expiry with monotonic values passing) and its exit 5. An earlier run of this suite caught a real bug: the pending flag was not cleared at admission; fixed. |
| `sup15` (`test_supervisor15_remote16_v1.py`) | 5/5 | `sup1350` | D_utc formula; classify v15; real remote v16 `launch` → watchdog → supervisor → v17r stub from a test copy of the original bundle (processes read from /proc; the stage receives the receipt-derived D_utc; monotonic fields ordered; watchdog `NOT_NEEDED`); old bundle and one changed byte refused before any task-root write or spawn |
| `chain24` (`test_chain24_logic_v1.py`) | 7/7 | `c24b1450` | chain imports; `rerun_identity` source-identical in stage and common; failure phase (12 cases); ledger states; reservation rules by phase; readback sequence with raw-record re-derivation; ledger view; coexistence coverage |
| `classify` (`test_classify_state_v1.py`) | 15/15 | `cls1520` | (一) by failure record; end window; margin unproved and proved short (report_user); D1–D4 incl. the alarm; G; (二) with a zero-byte diagnostics file; (三) never admitted and NOT_STARTED_GPU; bad linkage; H reached pass/fail; F unprovable; rerun clock stop and substituted deadline; five late spawns; rerun (一) with a wall step during training; amended_state selection, exhaustion, AWAIT_READBACK, next k, certified terminal |

**Local dry preparation.** `prepare_rerun_v1.py` was run on a synthetic NEXT_ATTEMPT(lraw1001, 1) into `RERUN_V1/test-evidence/dry_bindings_lraw1001/`, from the real original launch and upload plans. The launch, three readback and upload plans pass common v24's `validate_plan`, including the exact request/policy/spec diff in `task_config`. The plan SHAs are printed in the work log.

**Not yet done (disclosed).**
- The local real-entry walk of gate v24 and executor v14 on a policy copy up to the SSH boundary. It is in progress; results will be added.
- `compute_u_v3` and `estimate_budget_v3` (amendment §5) follow as package R2. They are needed only after a SELECT outcome.

## Please review

1. Does the code implement design v10.1? In particular check:
   - §6 guard and entry check;
   - §4 evidence contract (`classify_attempt_v1`);
   - §3 ledger, reservations and amended_state;
   - §5.2 readback sequence and failure phase;
   - §5.3 coexistence;
   - §2.2 bundle and execution path.
2. Are the derived files' replacements correct and complete against their parents?
3. Do the tests cover what they claim?
4. **Please list every blocking issue in this one pass.**

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the file, the line, the reason and the fix.
