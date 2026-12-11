【请发到前两轮复审（gpt-6.1-sol）的同一个 Codex 会话中，作为第 3 轮复审】

# 第 3 轮复审：第 2 轮 6 个阻断项的修复（v3）

合同 `SF-OBS-BOUNDARY-20261026-v1`。作者：Claude Opus 5.5（Anthropic），2026-11-09 晚。由用户转交。请在回复开头写明你的模型名称和推理强度。

- **范围：** 只读。不运行训练，不连接服务器，不修改文件，不修改合同、预注册或 policy。
- **第 2 轮回复：** 原样存档于 `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`（`b1c29165…7c369`），VERDICT: BLOCK，共 6 项。
- **新版本与旧版本：** 所有修复都写成新版本文件；旧版本（v1、v2）保留，作为历史。

## 修复对照

| 第 2 轮阻断项 | 修复 | 文件（路径相对于 `.../local_engineering_batch3/`） |
|---|---|---|
| 1 清单仍调用 compute_u_v1 | 清单 v3：改为 `compute_u_v2.py` 的完整命令。状态为 `PENDING_RULING_ON_UNDEFINED_RATIO` 或 `U_UNDETERMINED` 时不冻结 U，向用户报告；规模情景仍可照报。保留对 `verified.outcome`、reconcile、final check 的区分 | `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V3.md` |
| 2 估算：Q 路线的 E、样本混合、并发口径 | 估算 v3：<br>• 分支必须等于 readback 的选择；<br>• E 按分支分段计算：L 为 9+9+5=23；Q 第一段 3+3，第二段 Q-a 为 6+6+3、Q-b 为 9+9+3，两种情形都报告；<br>• 主情景只用所选候选已验收的 COMPLETE run，跨候选的 run 单列为敏感性情景；<br>• 指标改名为 `no_admission_share` 和 `admission_occupancy_concurrency`，明确它们不是训练并发；<br>• 未建模的动作与审批时间单列 | `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v3.py`、`test_estimate_grid_budget_v3.py` |
| 3 D4 覆盖反证 | 决定记录 v2 的 D4、草案 v3 第五节第 1 条、设计 v3 的 C8：<br>• `MISSING_REQUIRED_JOBS` 单独列为完整性状态，只阻止 limited_support；<br>• 判定所需的对象依法取得、并满足原文的 not_supported 条件时，仍判 not_supported；其余情形判 indeterminate；<br>• D2 分成四种情况：缺证据、2a 点估计、2a 区间、2b 要求同一数值的学习率；<br>• 训练结果性质的失败不重跑，已登记的基础设施重试照旧适用；<br>• C8 只输出完整性状态，不直接判 C1 | `DELEGATED_DECISIONS_V2.md`、`STEP2_AMENDMENT_DRAFT_V3.md`、`FORMAL_GRID_CHAIN_DESIGN_V3.md` |
| 4 E 的循环依赖与口径 | D3（决定记录 v2）和设计 v3 第二节：<br>• E 走专用工程入口，不要求 S6 冻结；计划登记并批准，计划包含 U（compute_u_v2 输出的 SHA）和 Q-a、Q-b 两条条件路径；<br>• `lock_q_grid_v1` 按机械规则锁定网格；<br>• E 专用口径：跑满 U 步，V0 每 U/20 评估一次，第 U/5 步起启用恶化警报，低端检查不超过参照 run 的 1.5 倍；参照为同 q、同 head、同种子、同时程，L 路线因此加 2 条参照，共 23 条；<br>• 结果分为经验收的失败与非稳定性结果，后者走已登记的基础设施重试；<br>• 第二段作为单独批准的动作；<br>• 确定性探针（3 条 960 步短跑，2 条并行、1 条单独，比较逐位一致，产物和预算都已写明）；<br>• 非有限预测检查（C10 只读评估入口，产物和预算都已写明）；两者都已列入测试 | `DELEGATED_DECISIONS_V2.md`、`FORMAL_GRID_CHAIN_DESIGN_V3.md` |
| 5 worker、失败验收与暂停 | 设计 v3：<br>• run v16 允许没有诊断 variant 时开记录器，attention 显式传入；<br>• artifacts v7 写明成功与失败契约：重缩放日志与条数、无 TRUNCATED、`failure_class` 分为 NUMERIC 和 OTHER；<br>• stage v18 按经核验的失败类型暂停，不再看退出码 2；<br>• `PAUSED_AFTER_FAILURE` 从 supervisor v15、accept v15、reconcile 一路走到释放占用，再到续排，全程端到端测试；<br>• 记录器文件单独回传，有独立的验收；<br>• 320 MiB 是记录器的整体峰值配额 | `FORMAL_GRID_CHAIN_DESIGN_V3.md` |
| 6 停止工具的取证与 KILL | `warm_stop_v3.py`：<br>• 探测必须新鲜（≤15 分钟）：PROBE.json 为 COMPLETED、只读、退出码 0，SHA 三方一致，CLEAR，标签与目录相同，并且能看到该预热进程的 PID；<br>• 记录目录在 SSH 之前独占创建，写下 ATTEMPT.json，超时时也有记录（UNCERTAIN）；同一个探测不能重复使用；<br>• 扫描必须包含扫描者自己，否则 SCAN_FAILED，不发信号；<br>• KILL 之前逐个复核成员的进程组、会话和 uid，只 KILL 明确列出的 PID；<br>• 成功的条件：退出码 0、STOPPED，并且第二次 SSH 独立复扫为空 | `POST_20261108_DIAG_BATCH_V1/warm_stop_v3.py`、`test_warm_stop_v3.py` |

**非阻断意见：**
- fable 回复 SHA 的笔误已更正（`…1bcb`）；
- Q 备用网格的出处已改为"来自 fable，由 Claude 综合后采纳"；
- L 分支 joint 的单点改变，已列入披露（草案 v3 第六节）；
- D7 的范围已收窄：读取快照、原始 D0，或在服务器上重放、计算，都需要另行批准。

## 文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V2.md` | `bdd98c98680516387b8766afeac664317b139011b5f36960a23b52472fa97c5b` |
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V3.md` | `9da98170602230eb2ebc0ed9cfefcb65b69fce0d2597038946750ff6e5de388a` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V3.md` | `d88844e31c59605ef459a0c113d7ed23ab41e40701f9f390596918733b9e5b39` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V3.md` | `fa2832dfa63b5e46e6a63b13804c23e3be5257ad62a46d1418c45ae51df3d32b` |
| `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v3.py` | `7c698f00e6b4b788ca3bccb00ca1857a28ac5ed1bcfa3021259ce9c8893836c3` |
| `POST_20261109_STEP2_PREP_V1/test_estimate_grid_budget_v3.py` | `f9f5062438b253ea9facf07251a467558b46976e079b188a9778c656f3a4794e` |
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v3.py` | `06f37fa1e1603ebf9bce55bcac3d436df56aa7504d267475794db5b2dd71f416` |
| `POST_20261108_DIAG_BATCH_V1/test_warm_stop_v3.py` | `676bd19f1cb610c4de42416c8dfc66ff9d68dc36512a3dcb11e1b83c1edf1173` |
| 服务器测试 warmstop3（6 项）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/w2023/METHOD_RECORD.json` | `8374487713c68a8efe19bf21c10cd45a4b1a78e7d37f1e64a78a1b037cc82b20` |
| 服务器测试 estimate3（4 项）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/x2028/METHOD_RECORD.json` | `14c55e4db0fd259489df7f31d8a8dc297f5aa13fe012cc5a20c5d9ade131b2f8` |
| stop v3 服务器自测（8 项全部符合预期：起始时间不符、PID 不符、扫描失败、只核对、TERM 停止加复扫、再次停止、不理 TERM 的进程组经成员复核后 KILL 加复扫、确认走了 KILL 路径）：`POST_20261108_DIAG_BATCH_V1/SERVER_SANITY/warmstop3_selftest_t2023_warmstop_20261109T202333/METHOD_RECORD.json` | `18ffbe1d5e5d7e9cd12fb9fb9e9e80158da20c12c0ee4257171f75c714e27d80` |
| 真实预热进程的只读核对：`.../warmstop3_check_w0658_warmstop_20261109T202333/METHOD_RECORD.json` | `bf507c21680139353f8f3d1e5e4c487e02470a410d094de1582a59bef64e6dd5` |
| 同上：`.../warmstop3_check_w0728_warmstop_20261109T202333/METHOD_RECORD.json` | `ee6862b2d18e046e882aa97244d4630f8374f5569d3c4a9c856d2b696ec905f3` |
| 参考：`aris-handoff/AMENDMENT_REQUEST.md`（新增了决定记录 v2 的指针） | `948027704dafe81ecac1ba519612357efd9e842f7088fedea0feb9daa91d60ac` |
| 参考：`aris-handoff/config/preregistration.json`（未改） | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

## 请复审

1. 第 2 轮的 6 项是否都已修好？修复有没有引入新的问题？
2. D3 的 E 专用口径和 D4 的判定优先关系，是否与登记原文（特别是预注册第 552–555 行）一致？有没有减少既有义务？
3. 设计 v3 是否还有会让批次 E 或正式网格在实现之后跑不起来的遗漏？
4. `warm_stop_v3.py` 在真实预热进程上使用，是否已经安全？

请在回复末尾给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`；如有阻断项，逐条写明文件、行号或章节、原因和修正方法。
