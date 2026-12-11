# Code review request: batch approval (amendment v5.2, design v4), round 2

> 中文摘要：
> - 第 1 轮代码复审有 2 项阻断，都已修复：
>   1. 动作到期须在批次有效期之内。`validate_approval` 和执行器都检查，回归由真实执行器、gate、runner 跑出；
>   2. readback 的探针和时钟、以及批次成员的监控，都须 amended_state 正在等待对应的 readback，所以 REPORT_USER 之后不再有远程调用。
> - 两条非阻断意见也已处理：清单补上原站点进程的命名空间；设计版本注释改为 v4。
> - 测试结果：
>   - 截止时间回归 4 种情况，动作 SSH 都是 0 次；
>   - 顺序回归 5 种情况，都符合预期；
>   - 本地 approval 6/6，calls 13/13；
>   - 243 回归 75/75，241 回归 62/62。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only code review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. `…/` is `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/`; `F/` is `…/POST_20261110_FORMAL_CHAIN_V1/`; `S/` is `…/POST_20261110_SITE241_V1/`.

**Inputs.**
- Your round-1 response, archived verbatim: `F/CODEX_REVIEW_BATCH_APPROVAL_CODE_ATTEMPT1/RESPONSE_TEXT.md` (`36d1939ad5465185f402caf697f5ba74e61dab7ef17d6a6dd6a5312079e8ac51`).
- **Self-check for this round (start here):** `F/SELF_CHECK_BATCH_APPROVAL_CODE_V2.md` (`142a84d47c879689d8977db8a0fcbfc3cef64190e2f91d9bd8c426fdf0dfcb7b`). V1 (`f3a28cd0…b35f`) still describes everything that did not change.
- The approved design is unchanged: `F/RERUN_BATCH_APPROVAL_DESIGN_V4.md` (`237cd367…4121`).

**Under review** (✱ changed since round 1):

| File | SHA-256 |
|---|---|
| ✱ `F/RERUN_V1/a4_action_common_v24.py` | `cd6f8b99c4e197fdb45a23ac38e8ac60433b7356de2be1f5310a18d400262ea3` |
| `F/RERUN_V1/prepare_rerun_v1.py` | `62f27ec2f458bb1ed9e7fbf4698bf64b90f04f39a6764d8c71adaff01f49cc7e` |
| ✱ `F/RERUN_BUILD_PARTS/derive_executor_v14.py` | `1d908f6e9c7c7ae9095383a18176b65c7dd34ab7a94c532b5b679af4823bd42a` |
| ✱ `F/RERUN_V1/execute_delegated_action_v14.py` (derived) | `827b10188d0289e2eb6da2fcc8d6c1ffd1894b7203299f3d66427bd09ac99928` |
| ✱ `F/RERUN_V1/monitor_rerun_v1.py` | `5a0ff1c233102bf50d510b70539d2b01f77e2d71893d72a73c6a15cadb062453` |
| `F/RERUN_V1/test_batch_approval_v1.py` | `8ac65540379457c97e6570c9b7c9c6053b40ef252f9abb99f5beb29c72a037ab` |
| ✱ `F/RERUN_V1/test_batch_calls_v1.py` | `ec01bc0a298c93fcb0de8909a27cc419844ac778d405484f5ad8ced987d22823` |
| ✱ `S/batch_call_v1.py` | `3976a6cf2d2dd323f27b93ebb176bc00da183f1d9dc892a3cc8affe1aba9b156` |
| ✱ `S/walk_batch241_v1.py` (test only) | `d237bd3e898bf01035fffc6b19b1182ffd103f962a865c2d579cae1f702ed7fb` |
| `S/derive_site241_v1.py` | `cd6eb3d3d64ad58dcbab0c45543c2ad3fc3adae2a005480f12d803badcb3371f` |

Derived 241 profile `F/RERUN_V1_241/`:

| File | SHA-256 |
|---|---|
| `a4_action_common_v24.py` | `95969a5dc52ff80b73696fedb137b3fdce1c3b614184de496c539ffc3f0f85fe` |
| `execute_delegated_action_v14.py` | `7844262b48bf724bf80c3be448081e2621fe85b122611c635d5c578cf8bf1097` |
| `prepare_rerun_v1.py` | `3abd6a27ce715a78fbb723ae2417e676c562332671c81da54ace42b7a13871f6` |
| `monitor_rerun_v1.py` | `5a0ff1c233102bf50d510b70539d2b01f77e2d71893d72a73c6a15cadb062453` |
| `batch_call_v1.py` | `3976a6cf2d2dd323f27b93ebb176bc00da183f1d9dc892a3cc8affe1aba9b156` |

**Evidence** (in `F/RERUN_V1_241/test-evidence/`):

| File | SHA-256 |
|---|---|
| `wb_wb3/DEADLINE_L_E.json` | `af31c9d1b5d4d196f5cab560b04e52aa86c44cd2be0d98b7e523205c1bb47d75` |
| `wb_wb3/DEADLINE_L_R.json` | `66734a58f5a385d70d0ffbb30d112ba4b502dee73e18ad1569b6832a61baadc3` |
| `wb_wb4/DEADLINE_R1_E.json` | `6e77bd77d0f9404e2caa673c70eb8616a5089bee261c4c00b18ace63581fc3ae` |
| `wb_wb4/DEADLINE_R1_R.json` | `acce90b23c53386ee2c9ac5ccb69fb61a7275fc303079b277573ba51de450a4c` |
| `wb_wb5/SEQ.json` | `6c61d71e36a381ee87ab453ba65afda492eb37ff4e0f5a17cb5b463937c15cd7` |
| `wb_wb5/PREPARE.json` | `a68728f8c2e6afe23ab3db4006acde0f31368c97fd4f0f0793fd702486db6d69` |
| `wb_wb5/LAUNCH2.json` | `34fc9d5c957ab143bc0f2bac39e0d13d406740c292d7ea908406d0f9bd03f438` |
| `wb_wb5/LFAIL.json` | `344f568ad88c98613192fcd2a27f2ef4f84cca9e702f347699713f4baef87089` |

The executor step records are in each walk's `EXECUTION*` folders.

Server logs:
- `F/SERVER_TESTS_b3reg.log` (243, 75/75): `f4d4d89797af325957036b474a784b3859995389f5ab5cedfaac1379d0fc8f5f`
- `F/SERVER_TESTS_t241b3.log` (241, 62/62): `ac5448b2b8fb057d9b503fac5eea020e9091bbdd8d0668c0e9fb51f47055edb4`

**Disclosures.**
- In the R cases of `deadline`, a declared test patch lifts the batch bound for the executor and the gate (the gate runs in-process for that reason). The runner's real `validate_approval` is the check that refuses.
- The readback cases use a synthetic launch registration, as in walk_rerun_v3.
- The other walk fixtures are listed in the walk header.
- Unchanged:
  - the turn check goes beyond the design text;
  - the batch suites run locally;
  - the real mixed-site verification is still required before the first preparation;
  - a concrete batch needs its own review and the user's reply.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
