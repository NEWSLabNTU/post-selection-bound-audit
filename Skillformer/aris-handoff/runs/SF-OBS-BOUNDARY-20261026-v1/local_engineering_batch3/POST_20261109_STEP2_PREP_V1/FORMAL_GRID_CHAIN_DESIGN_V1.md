# 正式网格执行链：缺口调研与设计（v1，待复审）

**状态：** 设计草案。不授权实现之外的任何动作，也不修改合同或预注册。实现完成后还要经过服务器测试，以及用户转发的 Codex 复审；每个服务器动作仍须单独批准（`formal_compute_job_time_storage_retry_limits.decision.stage_2_rule`："Every batch and every server operation still requires separate explicit approval"）。

- 作者：Claude Opus 5.5，2026-11-09。
- 相关文件：第 2 步修订草案 `STEP2_AMENDMENT_DRAFT_V1.md`（同一目录）。
- **以下凡涉及登记值，以预注册原文（`0fa06289…`）为准。**

## 一、目标

在第 2 步修订和 S6 冻结获批之后，按 72 条 S6 run 的登记网格加 codec-2 训练，在共享的 RTX 5090 上执行。执行规则沿用已经审过的诊断链：

- 逐条按显存准入，"上限 + 2,048 MiB"；
- 绝不向另一主线发信号；
- 每条 6 h 时限；
- 失败如实记录；
- readback 机械验收。

## 二、可直接复用的部分

| 部件 | 现有版本 | 复用方式 |
|---|---|---|
| 本地执行驱动 / gate / runner | executor v13、gate v23、runner v23 | 结构不变；action 绑定新的 bundle 和 spec |
| 远端 detached / watchdog / supervisor | remote v15、supervisor v14 | 不变或只做小改；终态信封按 run 数参数化 |
| 调度核心 | stage v17 的 `admission_check`、`end_groups`、`BoundedLogs`、重新准入 | 原样搬到 stage v18 |
| 单条 run 路径 | run v15 rev2（显存锁、post_load 等待、预留） | 不变 |
| native 模型 | v4（含 qk_rms，可选） | 不变 |
| 训练器 | v6（诊断记录器不消耗随机流） | 只改白名单，见下面的缺口 C2 |
| 验收 | accept v14 的 COMPLETE/FAILED/NOT_STARTED 分类 | 参数化 run 集合，按 head 扩展 |
| 页缓存预热 | d0/v0 warmers | 照旧 |

## 三、缺口（需要实现的部分）

**C1 正式入口（formal entry）。**
- boundary v15 的 `formal_gate` 已经要求 10 个 S6 项 FROZEN、frozen U、`purpose formal_D0_V0_training`。但它：
  - 只接受旧网格白名单（第 234–237 行）；
  - 只实现 codec-1（"this batch implements codec-1 only"）；
  - 没有 attention 键。
- 需要 boundary v16：
  - 白名单改为读取冻结网格，并按修订后的登记值校验；
  - 接受 codec-2；
  - Q 分支要求 attention 与冻结值一致。
- codec 引用检查（stage v17 `check_codec`）目前要求 codec-1 的 provenance 是 calibration_pilot 且 prereg 为 OLD_PREREG。正式路径要改为按已登记的 codec-1 复用决定（五个条件）认可 A4 codec-1，并新增 codec-2 的检查（seed 2，正式 provenance）。

**C2 训练器白名单。**
- trainer v6 第 476 行把 LR 写死为 `[3e-4] if joint else [1e-4, 3e-4, 1e-3]`。新网格需要 trainer v7。
- trainer v7 只把这一行改为"冻结网格中的值"，由 gate 传入，训练数学不变。
- 证明方法：在服务器上用同一 seed、短步数对比 v6 与 v7，要求轨迹逐位一致。
- 诊断变体（B/L/Q）只保留给诊断批次；正式 run 用 `attention` 字段。

**C3 joint_original 的端到端支持。**
- native v3/v4 的 `SceneModel.loss` 已实现 joint 的损失：`MSE(latent, posterior) + 2.0 × trajectory`。
- 但 joint 从没在服务器上跑过。产物校验器（artifacts v6 的 `HEADS`）只认 raw 和 output_only，验收也是。
- 需要：
  - artifacts v7 加入 joint；
  - 一次服务器自测，合成数据加真实短跑；
  - 先由 codec-1 做 encode，确认 codec 冻结且没有梯度。

**C4 调度器 stage v18（formal_grid）。**
- 由 stage v17 改名参数化：run 集合来自冻结网格清单，不再是写死的 18 条。
- `check_batch` 在开跑前对每条做 formal gate，任何一条不过就整批不开。
- 顺序：按清单顺序，见第四节。

**C5 分批（受现有上限约束）。**
- 每批窗口上限 72 h（`MAX_BATCH_SECONDS`，用户 11-09 决定）。
- 每批存储上限 10 GiB（`MAX_BATCH_OUTPUT_BYTES`）。
- 每条约 480 MiB，所以每批最多 21 条。
- 建议按 q 分为 3 批，每批 21 条：主两臂 18 条加 joint 3 条。LR 选择本来就在 (q, head, codec) 内进行，按 q 分批不跨批依赖。

**C6 codec-2。**
- 先训练 codec-2（seed 2，规格与 codec-1 相同，最多 400 epoch，V0 重建 ADE 选模）。这是独立的 action，需要单独批准；可以与 q 批次并行，按显存准入。
- codec-2 的 output_only 共 9 条（3 q × 3 seed），使用 codec-1 在该 q 上选出的 LR，因此必须等该 q 批次 readback、并完成 LR 选择之后才能开始。
- 建议作为第 4 批：9 条，或者按 q 分 3 小批。

**C7 回传。**
- 正式 run 的 checkpoint 留在服务器上，B 评分时才用。
- readback 只回传：completion、provenance 摘要、V0 曲线、失败记录、重缩放日志。
- 诊断记录（steps/diagnostics，单个文件上限 320 MiB）留在服务器上，readback 只回传它们的 SHA 和大小。这需要用户决定，见第五节第 3 项。
- 21 条的回传量远小于 512 MiB。

**C8 LR 选择工具。**
- 按登记规则："for each (q, head, codec) choose the learning rate with the lowest mean V0 record-weighted ADE over the three seeds"。
- 需要明确：某个 LR 有种子失败时怎么办。见第五节第 1 项。

**C9 S6 冻结写入包。**
- 10 个 S6 项的 value 写入，加上第 2 步修订：diff、写入审计、独立 verify，沿用 2026-11-07 写入流程（prepared → committed → verify）。

## 四、执行顺序（建议）

1. readback 诊断批次，按第 3.4 节选择，用 `compute_u_v1.py` 计算 U。
2. 用户决定第 2 步（网格、检查），确认规模估算。
3. 预注册写入：第 2 步修订加 S6 冻结。
4. （可选，按用户决定）未覆盖的检查（joint、ego_only），作为单独的小批次。
5. codec-2 训练（独立 action）。
6. q 批次：full → ego_map → ego_only，每批 21 条，按显存逐条准入。
7. 每个 q 批次 readback 后做 LR 选择；该 q 的 codec-2 output_only 3 条随即排入。
8. 全部完成后，再进入 G1 冻结记录与 B 评分（不在本设计范围内）。

## 五、需要用户决定的协议问题（实现前确认）

1. **有种子失败时的 LR 选择。** 登记规则写的是"三个种子的 V0 平均"，同时写明失败 run 的前缀"never enters formal learning-rate selection"。某个 LR 只要有一个种子失败，平均值就无法计算。可选：
   - (a) 该 LR 不参加选择（最保守，也与"失败前缀不进入选择"一致）；
   - (b) 用其余种子平均。这会改变规则，**不推荐**。

   无论哪种，失败的 trial 都计入预算并披露。
2. **joint 的选择。** joint_original 只有一个 LR，不需要选择；它的失败按失败记账。这只是确认，不改规则。
3. **诊断记录的去留。** 正式 run 继续用 v6 的记录器（与 A4 一致），文件留在服务器上，readback 只回 SHA。或者正式 run 关掉记录器：这会改变运行定义，与 A4 不一致，**不推荐**。
4. **分批与窗口。** 按 q 分 3 批，每批 ≤ 21 条、≤ 72 h、≤ 10 GiB。如果希望减少批次数，需要放宽窗口和存储上限，这属于用户决定。

## 六、测试计划（全部在服务器上）

- trainer v7 与 v6 同 seed 短跑逐位一致（raw、output_only）；joint 短跑能完成并通过 artifacts v7 校验。
- stage v18：沿用 stage v17 的 9 项调度测试，并改为参数化的 run 集合；新增"任何一条 gate 不过则整批不开"和"21 条上限"。
- boundary v16：新网格的接受与拒绝；codec-2 检查；attention 一致性。
- accept v15：joint 的 COMPLETE 验收；按 head 的 run 集合；回传不含诊断记录时的 SHA 绑定。
- 用真实入口和策略副本走到 SSH 边界（walk），沿用 `review-walk-real-entry` 的做法。

## 七、预计工作量

- 实现：C1–C4、C7–C8 约 1 天。
- 服务器测试：约半天。
- 复审：轮数取决于 Codex。
- C6 codec-2 训练入口可以复用 `formal_codec_train_v2`，只需要正式 gate 和 seed 2。

这些都可以与诊断批次的剩余运行并行，但在第五节的问题有答案之前，C8 和 C1 的 LR 白名单只能写成参数化形式。
