# 偏离登记：训练样本顺序 A（固定、按根分块、每个 epoch 相同）（草稿，2026-11-08）

**状态：** 训练前登记的草稿，待门 3 一并签结。第 4 节的两项定义已由用户选定（2026-11-08：日期分段 D-b，诊断总体 P-a）。

**依据：**
- 用户裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-08_1100_order_D1.md`（`a808ae189617fa7602243e065a4fb72665aa140fcc7b36ceee7a32b91fac9061`）：三个预测器种子统一采用 A。
- 措辞底稿：跨家族咨询 CL110 `cl110_order_review/response_01/response.md`（`4a8520a51e534dbe4ec3744d33380c14d3e871298d1db391f64e8e3c3c0fe0a7`）Q4 的「Suggested deviation-registration wording」，在原文第 146–150 行。PROMPT 写的是第 260–268 行，但这份文件只有 210 行，Q4 的建议措辞就在第 140–207 行；文件 SHA 与 1100 裁定引用的一致，所以按内容取用。

## 1. 登记正文（CL110 Q4 措辞，方括号处已按本项目事实填写）

> **CL110-A: fixed, root-blocked training order.** Training traverses the 20 declared roots in their manifest order, including the designated `-r2` replacements. Within each root, the training index order is generated once by **the `np.random.shuffle` call in `unitraj/datasets/base_dataset.py:528` (`c190bd89…`), run once per root path while the dataset is built, after `entry_determinism.seed_all` with seed 20261006 at `train_entry.py:665` (rev10, `4cb72ba6…`)** and frozen in **the sample manifest `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e` (705,832 rows; identical in prerun s01 and s02)**. The same concatenated order is used every epoch, with no epoch-wise sampler reshuffling. The effective training loader uses **`torch.utils.data.sampler.SequentialSampler` with `BatchSampler`, `in_order=True`, `train_shuffle=False`, no `worker_init_fn`, torch 2.11.0+cu128 (recorded and judged by both preruns)**, batch size 128, `drop_last=False`, and ordered delivery. H5 repacking changes physical layout only; identity and content equivalence are documented separately.
>
> This differs from a single-path construction-time global permutation because minibatches and long update sequences remain restricted to one root. It also differs from upstream DDP if the verified upstream Lightning configuration applies epoch-wise distributed shuffling. The attached root-composition table documents city, recording, and date composition, but does not establish equality of all relevant distributions.
>
> This choice preserves measured sequential-read performance. It may affect optimization, checkpoint quality, oracle headroom, and policy gains. All confirmatory policy comparisons remain conditional on the same frozen predictor and common evaluation population. Passing the minimum usability gate is not claimed to establish training optimality or generality to stronger predictors.

**说明（中文）：** 训练按 manifest 中 20 个根的顺序依次遍历（0003 和 0006 用的是 `-r2` 根）。每个根内部的样本顺序只生成一次：在种子 20261006 下，由构建数据集时每个根路径各执行一次的 `np.random.shuffle` 生成，并冻结在 manifest `3ffda6be…` 中。每个 epoch 都使用同一个拼接顺序，不在 epoch 之间重新打乱。

## 2. 同时绑定的事实

| 项 | 事实 | 出处 |
|---|---|---|
| 身份与顺序 manifest | `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`，705,832 行，与旧运行的 manifest `a5a28b88…` 逐行相同 | 预跑 s01 的 `identity.json` `c118f8a7…`，s02 的 `identity.json` `e579f47d…` |
| 代码与软件 | rev10 入口（`entry_code_sha256` 共 13 项，与 application v2 相同），torch 2.11.0+cu128，PL 2.6.6 | 申请 v3 a2 表；预跑 `loader_record`；CL92 环境读取 |
| 逐根构成 | `cl110_order_review/ROOT_COMPOSITION.md`（`cfbc99b47b89b9b2aa724a4779bedc9e70771adb2397031ebdac369f3162aa7c`）：每根的 recording 数、锚点、目标、城市份额、日期范围 | 附表 |
| 学习率 | `MultiStepLR`，gamma 0.5，按 epoch 步进；milestones `[10, 20, 30, 40, 50]`；初始 lr 0.00075，不随 batch 缩放。各 epoch 的学习率依次为：1–10 为 0.00075，11–20 为 0.000375，21–30 为 0.0001875，31–40 为 0.00009375，41–50 为 0.000046875，51–100 为 0.0000234375 | `unitraj/models/autobot/autobot.py:388`（`ab3e1f1e…`）；`unitraj/configs/method/autobot.yaml:17`（`df0d98e9…`）；入口 `multistep_lr_adapter=drop_verbose_keyword_v1` |
| 主检查点 | 最后一个 epoch（第 100 个）；保存全部 100 个 checkpoint | `cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md`（`23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10`）第 11 行；同文件第 14 行（每个 epoch 都保存） |
| 种子之间的顺序政策 | 三个预测器种子统一采用 A；D2（另外两个种子是否共用数据顺序种子）**尚未裁定**，须在第二个种子开训前裁定 | 1100 裁定 |
| 恢复 | 本次从头运行，不设 parent；恢复必须指定路径、SHA 和运行身份，不按 mtime 自动续训 | 申请 v3；1357 裁定第 15 行 |
| 705,832 与 705,826 | 两者不能当成同一个数：`sum_S` = 705,832（20 根 H5 的键总数，即训练样本数）；`sum_A` = 705,826（批次计划中的目标总数，即 `ROOT_COMPOSITION` 的合计）；差额 6 来自 6 个 class I 条目，分别在批次 0002、0003、0005、0008、0013、0019，每批 1 个；`N_match` = true（`N_claim` = 705,832） | `plan_2026-10-31_first_training/count_audit/batch_count_audit.json`（`41e6d0892b326b9f1aa574aaf703845dae9ff444d0786638e9a3694515ae2a18`） |

## 3. 明确写出的限定

1. **上游在 DDP 下是否每个 epoch 重新打乱，未核实。** 本次是单卡运行，`strategy=auto`、`devices=[0]`，实际 sampler 已由两次预跑记录为 `SequentialSampler`。
2. **D2 尚未裁定：** 另外两个种子的数据顺序是否与本种子相同，未定。
3. **研究结论限定于所用的冻结预测器。** 通过最低可用性门不代表训练已最优，也不代表结论能推广到更强的预测器。

## 4. 预先写定的诊断（训练前冻结；结果出来后不得增删，也不得挑选）

1. **顺序与 sampler 核对：** 跑完第 1、2 个 epoch 后，用入口写出的曝光表（`exposure_rank0.jsonl`，由 `entry_samples.py:155–165` 的 `ExposureRecorder` 写出，每步一行，记录样本索引）核对：
   - 实际取样顺序与 manifest `3ffda6be…` 逐项一致；
   - 两个 epoch 的顺序相同；
   - 同时记录 Trainer 实际使用的 sampler 类名。
2. **主检查点的最低可用性与分层质量：** 训练结束后，主检查点（第 100 个 epoch）按 V1_2 §3.3（`EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` 第 141–150 行，`9e69eb48…`）的最低可用性门判定，参照和阈值都不改。同时报告 Top-1 ADE 与 minADE@6，按城市分层，并按**预先定好的日期分段**（D-b，见下方「用户选定」）分层，附样本数和 vehicle-day 数；不确定性估计保留 vehicle-day 聚类。
3. **固定检查点面板：** 在第 10、50、100 个 epoch 的 checkpoint 上，用**同一个诊断总体**（P-a，见下方「用户选定」）报告质量。三者全部报告，不拿表现最好的替代主检查点。
4. **失败时照实报告：** 主检查点未通过最低门时，照实报告为失败或弱模型，不用其他 checkpoint 顶替。

**执行时点：** 诊断 2、3 在评估侧方法冻结之后、首次查看 dev 结果时执行。

### 用户选定（2026-11-08）

- **日期分段（诊断 2）：D-b。** 诊断总体中的 vehicle-day 按日期排序，等数量分成三段；同一日期内按 vehicle_day 字符串排序。
- **诊断总体（诊断 2、3）：P-a。** 即 V1_2 §3.3 最低可用性门所用的「开发 matched」总体，与最低门共用同一批预测。
- **不取 D-c 的理由（审查方给出，用户采纳）：** 开发 matched 与 full 的日期全部落在训练日期范围内，按 D-c 分段时会有一段为空。

以下为当时列出的候选，保留作记录。

**D. 日期分段（诊断 2）的候选：**
- D-a：按诊断总体中各 vehicle-day 的日历月份分段；
- D-b：按诊断总体中 vehicle-day 的日期排序，等数量分成三段（同日期按 vehicle_day 字符串排序）；
- D-c：按日期是否落在训练数据的日期范围内（2021.05.12–2021.10.18，见 `ROOT_COMPOSITION.md` 合计行）分成两段。

**P. 诊断总体（诊断 2、3）的候选：**
- P-a：V1_2 §3.3 最低可用性门所用的「开发 matched」总体（与门判定共用同一批预测）；
- P-b：`development_v2_full` 中 2,915 个登记锚点的 ego 记录（v0.70 §1 的 dev 窗口总体）；
- P-c：事先哈希固定的小样本，例如 V1_2 §4.3 第 182 行规定的 7a 吞吐抽样名单（每模型至多 100 窗）。

两项已选定，本节诊断 2、3 的口径随本登记一并冻结。
