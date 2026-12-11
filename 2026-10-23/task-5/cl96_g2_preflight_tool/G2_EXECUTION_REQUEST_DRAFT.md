# G2 执行申请（草稿，待用户批准）：第 0001 批残留验收只读预检，一次 SSH

状态：DRAFT_FOR_APPROVAL。审查方起草。本申请批准前不得运行带 `--confirmed` 的 runner。

## 1. 依据（执行方先核完整 SHA，不符即停）

`D:\Codex\2026-10-23\task-5\cl96_g2_preflight_tool\` 下，优先级从高到低：
1. 本申请的批准附言（批准时存档，SHA 届时填）。
2. `APPROVAL_NOTE_0001_external_unknown_exception.md` bb5724233a425459d8f19bfff8545afa8646b8a088f90f43c4b67f43d91f37d9（external 未知一次性例外；范围只限 token 675f6a5dba724b13a7c382cb01884083 的一次 accept_residual）。
3. `RULINGS_2026-10-31_1316_external_unknown.md` cf0e29b83ac5745de632ccb7a43ff14be3c3927c97604dfeef663c161f86fcf3。
4. `APPROVAL_NOTE_CL_v0_96_wal_proto.md` aef3025738d8156e1c61c7b925b0b3c69f238ff80e664d961ef1609bea810c95（原型已归档，不接入）。
5. `APPROVAL_NOTE_CL_v0_96_fix1.md` bdd6a1dc59e4757a081b88c6758c2cbf05dfe1f9c098f5882ccd3eef2b0ca562、`APPROVAL_NOTE_CL_v0_96.md` bd0aa8533ba7dd08d455e4ea853ae3340b392bb4131ed0ee41037dd443355b60、`RULINGS_2026-10-31_1110_g2_tool_prep.md` aa8252f26db88e660926895ec1ee7fc3abd92134253500e2e68252cda733d44f、`PROMPT_CL_v0_96_g2_preflight_tool_local.md` 872701c07c2c1e41d05091077fa0bf0288abae46c3ad580def09509a1e417ca0。

**工具（只此一版，旧版 runner 不授权）：**
- runner `run_g2_preflight_fix1.py` 8d84a1a926907795afe0db818e82fb4ec5b0af06fe194f4df71bcd00307c50d7（启动行写死为「批准 CL v0.96：G2 只读预检」，SSH 等待上限写死 7,200 s）
- stdin 45fa09242f6bbe5474ad43926894e1d36044143e70b22212cc2d577c163496f1（runner 内 `EXPECTED_STDIN_SHA`，由候选配置自动生成）
- `remote_g2_preflight_fix1.py` a8766aa49d3c686924031c5c201b89f8ee176f031f1ebfe7515a26c5e0e4c537
- `DELIVERY_MANIFEST_fix1.sha256` ce0c62a416ccc0cf93a67253ac304b974827ee1b76c2518d678938e1d591feb4

## 2. 执行步骤

1. **新开执行会话。** 核对 §1 全部完整 SHA；确认 `evidence\g2\` 下没有 `attempt_*`（有则 runner 退出 4，停，不清理）。
2. **本地预检：** 不带 `--confirmed` 运行一次，预期退出 5、不建 attempt 目录。结果交用户本人看。
3. **用户确认：** 用户看过结果后，用自己的话确认 VPN、其他设备与会话、闲置终端已处理，且本次 SSH 期间不发起其他 SSH；执行方把原文原样传给 `--confirmed`。本批准不代替会前确认。
4. **一次 SSH：** 带 `--confirmed` 运行一次。远端顺序与读取范围按 `READ_LIST_CL96_fix1.md`（先 `nvidia-smi`；含 10,791,865,942 B 的 `0.h5` 全读与约 588 MB 参照 H5 全读，长读前后各算一次完整树）。

## 3. 退出码与处置（一次尝试，均不重试）

| 退出码 | 含义 | 处置 |
|---|---|---|
| 3 / 4 / 5 | SSH 前停止（绑定不符 / 已有 attempt / 本地状态不符） | 报告后停；未发起 SSH |
| 0 | SSH 与 done 正常，全部判据为 True | 写 P3 报告后停 |
| 6 | SSH 与 done 正常，但有判据为 False 或 None（`UNKNOWN_PRESENT` / `STOP`） | 预检已完成但未全通过；写 P3 报告，按 §4 评估例外条件后停；不为取得 0 再跑 |
| 1 / 超时 / 255 / 结果不明 | SSH 本身不正常 | 保存证据、报告后停；超时记 `remote_completion_unknown`，不推定远端已退出；不新增 kill、清理或重连 |

## 4. P3 报告中的例外条件评估（逐项，按例外附言第 2、3 点）

1. SSH rc 0、done 行正常、远端完成状态明确。
2. `G2_JUDGEMENT.false` 为空。
3. `G2_JUDGEMENT.unknown` ⊆ {`isolation_read_view_confirmed`, `gate_realtime`, `gate_completion`, `four_gates_passed`}；`load_config_candidate` 为 `not_executed`（G1 未做），不计入 unknown 也不计通过。
4. `four_gates.missing_inputs` 只来自隔离账本读取视图未确认；`isolation_ledgers_all_read` 必须为 True（枚举 / 读取失败不在例外内）。
5. 可用空间、生产账本 inflight、各阶段 committed / reserved / fixed / cap 均取得且一致性核对通过；`gate_stage_next`、`gate_stage_completion` 为 True。
6. **未扣除未知 external 的部分余量检查：** 由报告从原始读数计算 free（`statvfs`）− 生产账本 inflight（`status.inflight_unwritten_bytes`，不含 external）≥ 4,000,000,000,000 B，写明两个原始数与差值。只能用这个名称，不得称为磁盘闸通过。
7. 其余判据（产品、代码绑定、树前后一致、`0.h5` 完整 SHA 等于绑定值、参照文件、退出证明、进程引用、验收目录四条路径）照工具原判，不放宽。

任一项不满足即「例外条件不满足」，报告后停，后续处置另裁定。全部满足也只说明可以提出 G3 申请，不启动 G1 或 G3。

**已知风险，预先披露：** 服务器进程多，若扫描途中有 PID 消失，`process_reference_driver_rule` 会记 None，它不在允许的 unknown 内，例外条件即不满足。这是工具既定口径，不现场放宽。

## 5. 不授权

G1 部署、G3 验收、任何重试或第二次 SSH、写服务器文件、改账本或配置、CL94 的 D0 与测试组。
