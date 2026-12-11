# CL824 r2 审查方决定：MTR 的确定性验收、两种卡分训与披露，及按 12-01 裁定排的 MTR 日程

Tier 1 - 写错的代价是 MTR 的某个数据集在没验收过的卡上开训，或同一数据集的种子跨卡型，使跨种子读数混进硬件差别；恢复途径是本决定在任何 MTR 正式训练之前生效，绑进各数据集的正式训练派发，并随派发进入跨模型族终审。本文件不放行任何运行。
Action: none
写于 2026-12-01 10:09，审查会话“Wayformer装批修订审查(2)”（管 MTR 的审查会话；skills 发布 `T5\cl635_skills_release_active`）。本文件取代 r1 [C01]：r1 的两条决定不变，r2 按负责人 12-01 09:57 与 10:02 的裁定 [C02][C03] 和 CL823 的读数 [C04] 补写落点与日程。来件：会话“118与labdrive普查审查”交来的说明与把关记录 [C05][C04]。

## 0 负责人已定的（原话见所引记录）

- WOMD 的三颗种子在 118 上用 lab drive 的数据训，一次一颗 [C03]。
- nuPlan 的三颗留在 142 [C02]。
- 不采用“第三颗回 142”的让卡方式 [C02]。
- 确定性验收的要求与是否这样排由本会话定 [C02]。

## 1 决定一：确定性验收按卡型做（r1 第 1 节，补两处）

整套验收与 r1 第 1 节相同 [C01]：
- 环境记录；
- S6：断言注意力版本；
- S1：确定反向参考实现与双精度对照，以原核误差为标尺；
- 验收配置上两次独立启动，逐步损失与逐张量状态一致；
- S3 恢复测试；
- S2 正式配置上的归因测试；
- 正式配置上的样本身份、次序与初始状态；
- S5 描述。

依据是 MTR 的确定性偏离 [C06] 与 10-30 裁定原文“几个开关并不是跨环境保证” [C07]。

**补一：卡型的含义。**
- 卡型指 GPU 型号加分区方式。A100 的 MIG 实例与整张 A100 算作两种卡型，因为可用的计算单元数会影响算子的选择。
- nuPlan 三颗种子都在 142 的同一种 MIG 分区上训练，验收也在这种分区上做。
- WOMD 三颗种子都在 118 的 4090 上训练，验收在 4090 上做。

**补二：批量的落点。**
- 正式训练是微批 64、梯度累积 4 步 [C08]。验收用同样的微批与累积。
- CL823 在 4090 上测到微批 64 的显存峰值保留 19.725 GiB，放得下 [C04]。那次用的是 nuPlan 子集；WOMD 是推断为相近 [C02]。
- WOMD 上 4090 的峰值，以验收第一步的实测为准。
- 参考实现的反向若在微批 64 上放不下，按 S2 缩短段长，不缩批 [C06]。仍放不下就停下报告：改批或改累积是改训练本身，须负责人裁定。

## 2 决定二：两种卡分训允许，按数据集分（r1 第 2 节，按裁定落点）

- **允许：** nuPlan 三颗在 142 的 A100 MIG 上训，WOMD 三颗在 118 的 4090 上训。同一数据集三颗种子同卡型、同一份环境记录。负责人的安排正好满足这一条。
- **不允许：** 同一数据集内混卡型，包括中途把一颗种子迁到别的卡型。
- **续训：** WOMD 种子中断后只在 4090 上续，沿用同一运行身份，重启理由在重启前写进运行记录 [C06]。
- **一次一颗 [C03]：** 118 的另一张卡留给实验室其他人，以及就绪后的 DenseTNT、NDPNet。MTR 不需要中途让卡。
- **评估前向：** 同一数据集三颗种子在同一卡型、同一软件栈上做，换批与装批检查在做评估前向的那一卡型上做。WOMD 的评估输入不离开 241 [C09]，所以 WOMD 的评估前向在 241 的卡上做。
- **披露：**
  - 论文方法与附录按“模型 × 数据集”各一行，写训练卡型（含分区）、评估卡型、软件栈与精度设置；
  - 写明同一数据集的三次独立训练在同一硬件与软件栈上进行，MTR 训练不可逐位复现，被评分的运行在启动前指定；
  - 写明 MTR 两个数据集之间的差别里含训练硬件与软件栈的差别，数值噪声的大小以评估卡型上的换批检查实测报告。
- **理由不变（r1 第 2 节）：** “跨种子不迁移”与三种子区间这些读数，硬件差别会混进去，事后拆不开 [C10][C11]。

## 3 MTR 日程（按 12-01 的安排重排；数字是估算，不是整轮实测）

已知的最近状态都取自 11-30 凌晨的交付，之后的进度我没有记录。

**WOMD 一路（241 建，lab drive 放，118 训）：**
1. 训练输入在 241 上构建：11-30 00:29 已认证 100 个分片中的 17 个 [C12]。前 7 个分片 LZF 后共 14,266,676,091 字节 [C13]，照此推断 100 个分片约 204 GB（推断）。
2. 把认证过的分片搬到 lab drive：路线与速度未测。我在派发里把它列为第一步只读前置与短测，不在本文件估。
3. 118 上的确定性验收（第 1 节），用 WOMD 的真实分片。
4. 三颗种子依次训练：每颗约 33–47 h，三颗约 4.2–5.9 天，供数受 lab drive 限制（推断）[C03]。
5. 评估前向在 241 的卡上做。它与 241 上 AutoBot 的队列怎么排，等训练快结束时按当时的队列定。

**nuPlan 一路（243 建，中转到 142，142 MIG 训）：**
1. 243 上按批构建，经本机中转到 142：11-30 第 1 批已落地并核过 [C14]，其余批次的进度未记录。
2. 142 MIG 上的确定性验收（第 1 节）。
3. 三颗种子依次训练：方案乙在一块盘上串行约 278 h（11.6 天）[C15]。这是 11-29 的估算，当时 WOMD 也排在 142；现在 WOMD 移到 118，这一项不变，但 142 的盘少了一路竞争。
4. 142 的 GPU 1 上还有 Wayformer 的评估，两者共用 `/tmp3` [C15]。排期时按训练护栏的规则互相约束。

**关键路径：** nuPlan 一路长于 WOMD 一路。WOMD 一路的主要不确定在第 2 步搬运。

**下一步（我来写）：** WOMD 的两份派发，即搬运到 lab drive 与 118 上的确定性验收，在 241 的训练输入全部认证后发出。发出前我按“执行方所需清单”逐行列出输入、主机与包装器、数据性质和可预见的失败归类。

```claims
C01 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_4090_DETERMINISM_AND_CROSS_HARDWARE.md | d436c52f43ca36633bbbaade3e37b7cece69ad811317a40a2f515654e2ebe77f
C02 | sha | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_0957_118_close.md | 0d88b3d04f8f5c7d12d0c5ca1fd8f6437236f03fdd9d91463316158edbf5c5f8
C03 | sha | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_1002_118_one_seed.md | 67b2d9c9df1095f63eb8941dfb38cba36d7f0e6e836db7eeab60b784491daaa3
C04 | sha | T5\cl823_118_mtr_short_test\GATE_CL823_118_MTR_STEP_TIME_r2.md | 7f8c1189fd124ef397fd23957de2992122b2c611291b340c10b63f112bd7aa57
C05 | sha | T5\cl823_118_mtr_short_test\NOTE_CL823_TO_MTR_REVIEWER.md | efd9c9318287998d52ff58ff6bd4a6b5c127a5484d7d4d3522e258f6e7a3ac1c
C06 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C07 | line | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 9 | contains "几个开关并不是跨环境保证"
C08 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 306 | contains "微批 64、梯度累积 4 步"
C09 | line | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 6 | contains "评估分片不离开 241"
C10 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 157 | contains "“跨种子不迁移”里含同种子重训也会有的波动"
C11 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 236 | contains "θ1 三颗种子之间折成平均的标准误约 0.67 mm，大于车日重抽的 0.42 mm"
C12 | output | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | regex 17 of 100 WOMD training shards were certified | exactly 1
C13 | output | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md | regex 14,266,676,091 B after LZF | exactly 1
C14 | output | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md | regex Batch 0001 landed on 142 and passed whole-file verification | exactly 1
C15 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
```
