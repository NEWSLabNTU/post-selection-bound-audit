# CL110：训练样本顺序问题的跨家族咨询（组包 + 一次 API 调用）

工作目录：`D:\Codex\2026-10-23\task-5\`。新建 `cl110_order_review\`，所有新文件只放在这里。
范围：只做本地工作，外加一次 OpenAI API 调用。不连服务器，不修改任何现有文件。

## 1. 组包 `ORDER_REVIEW_PACKET_v1.md`（英文）
凡是附件，标题行都写文件路径和 SHA-256。摘录加 `NNNNN| ` 行号前缀，并在包内说明这是唯一的改动。

**A. 背景（自写，只陈述事实，每条标出处）**
- 研究问题：在固定 agent 输入预算 K 下，审计事后 oracle headroom 能否被只用历史信息的选择策略兑现。预测器（AutoBot，UniTraj 实现，K=14，`max_num_agents` 15）先训练、再冻结；所有策略都在**同一个冻结预测器**上比较。预测器只需通过最低可用性门（协议 §3.3，优于常速度等参考），不追求 SOTA。出处：冻结协议 V1_2 第 10–18 行、第 143–150 行。
- 训练配置：单卡，`strategy=auto`，100 epoch，batch 128，lr 0.00075，accumulate 1，32-true，matmul medium，严格确定性，**不做验证**，以最后一个 epoch 为主，保存全部 100 个 checkpoint，seed 20261006（另外两个种子 20261007/8 之后必做）。出处：`cl107_formal_v3\FORMAL_CONFIG_v3_DRAFT.json` 对应字段。学习率调度器的类型和 milestones 从上游 `configs/method/autobot.yaml` 摘录；摘不到就写「未附」。
- 数据：705,832 个训练样本，分在 20 个根里（`train-s02-batch-0001` 到 `0020`）。每个根是若干条完整 recording，按固定的 recording 顺序累加，满约 3,500 个 anchor 就切一批。出处：`task_D_v0_5_batch_plan\REPORT_V0_5.md` 第 8–9 行。
- 样本顺序：
  - 上游 `train.py` 第 42–44 行，训练 DataLoader 没有传 `shuffle`；
  - 上游 `base_dataset.py` 在加载时对每个数据路径各打乱一次（第 528 行，numpy 种子），再按路径顺序拼接；
  - 我们 `train_shuffle=false`，预跑实测为 `SequentialSampler`、`in_order=True`、torch 2.11。

  所以每个 epoch 的顺序都是「根 0001 内部打乱后的全部样本 → 根 0002 → … → 根 0020」，每个 epoch 相同。上游一般只有一个 nuPlan 路径，效果是全局打乱一次。
- 与 I/O 的关系：数据盘是机械硬盘。为了提速，已按这个确定的顺序重写了 20 个根的 H5（读取吞吐从 37 样本/s 提到 146–278 样本/s）。如果改变训练顺序，新文件的物理顺序就和读取顺序对不上，提速随之失效。

**B. 附件**
1. 上游 `train.py` 第 1–80 行。路径：`readonly_consumer_binding_20261026\originals\project\unitraj\train.py`，附 SHA。
2. 上游 `base_dataset.py` 第 30–60 行、第 515–535 行。同一目录，SHA 应为 `c190bd89…`。
3. 上游 `configs/method/autobot.yaml` 全文。
4. 用 `task_D_v0_5_batch_plan\outputs\batch_index.csv`（附 SHA）现算一张逐根构成表，算的脚本也全文附上。每根一行：
   - recording 数；
   - target 总数；
   - 四个城市的 target 占比；
   - recording 日期的最小值、最大值和不同日期数；

   表末再附总体的城市占比。
5. 正式运行 v2 第 1 个 epoch 的事实（来自 `plan_2026-10-31_first_training\HANDOFF_TO_REVIEWER_2026-11-06.md` 或运行报告，附行号）：用时 5 h 03 min；等数据的时间占 90.9%。

**C. 问题（原样写入包中）**
> You are an independent reviewer from a different model family. We may be missing considerations; be concrete and cite the attached material.
> Q1. Is the root-blocked, fixed-per-epoch sample order a material risk to (a) the predictor passing a minimum usability gate, and (b) the validity of the research claims, given that all policies are compared on the same frozen predictor? Distinguish effects on predictor quality from effects on policy comparisons. Consider recency effects at epoch ends under the learning-rate schedule, within-batch correlation (each batch drawn from ~30 recordings of one root), the mild date drift across roots, and the last-epoch-primary checkpoint rule.
> Q2. Compare: (A) keep the order and register it as a deviation from upstream single-path global shuffling, with the composition table; (B) change to global shuffling (requires an entry-code change and loses the I/O speed-up; estimated +1–2 days per training run, three seeds). Is there a middle option we have not considered that keeps sequential reads (e.g. any way to reduce blocking without random access)? State costs and residual risks for each.
> Q3. Is our reading of upstream behaviour correct: upstream with a single data path ⇒ one global shuffle, then a fixed order every epoch; upstream under DDP in Lightning ⇒ is the training sampler reshuffled per epoch or not? If uncertain, say what must be checked in which file.
> Q4. If we choose A, what exactly should the deviation registration say, and what cheap post-hoc diagnostics (if any) should be pre-specified now, before training, so they cannot be chosen after seeing results?
> End with a recommendation (A / B / other) and one paragraph of reasons.

## 2. 发送和存档
- 方式与 `cl108_cross_review\cross_review_06\request_meta.json` 相同：模型 `gpt-6-astra`，Responses API，`reasoning.effort = xhigh`；只发一条 user 消息，内容就是包的全文；API key 只从环境变量读取，不打印，也不写入任何文件。只调用一次；失败就停下，不要重试。
- 存档放在 `cl110_order_review\response_01\`，文件为：`request_meta.json`、`response_raw.json`、`response.md`、`SHA.txt`。

## 3. 交回
- 包的 SHA 和附件清单（含逐根构成表）；
- `request_meta.json` 原文；
- `response.md` 原文，不总结、不筛选。

如果有找不到的出处，照实写「未附」，不要自行补写。
