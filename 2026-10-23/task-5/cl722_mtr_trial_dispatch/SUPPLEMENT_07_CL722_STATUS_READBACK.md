# CL722 补充 07：MTR 两路输入构建与中转的只读现状读回（MTR 线换审查会话）

Tier 1 - 写错的代价是新审查会话按过期的进度排 MTR 的搬运与验收；恢复途径是本补充只读，不启动、不停止、不改任何东西。
Action: read-only
写于 2026-12-01 10:19，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md` 的执行会话 [C02]。

## 0 说明

- 负责人已把 MTR 线交给本审查会话。MTR 的卡型与日程按 CL824 r2 [C03] 排：
  - WOMD 三颗种子在 118 的 4090 上训练，用 lab drive 上的数据，一次一颗；
  - nuPlan 三颗种子在 142 上训练。
- 你那边最近的交付停在 11-30 凌晨 [C02]。本机中转事件记录最后一条是 nuPlan 第 0009 批 [C04]，之后的进度我没有记录。

## 1 只读读回（一次做完，各带观察时间）

1. **nuPlan 一路：**
   - 243 上 20 批各自的构建状态；
   - 142 上已落地并通过整文件核对的批次；
   - 本机中转现在是否还在运行。若已停，写明停在哪批、停止原因与最后一条事件。
2. **WOMD 一路：**
   - 241 上 100 个训练分片已认证几个；
   - 构建进程是否还在；
   - 已认证分片的总字节数；
   - 241 数据盘的可用空间。
3. **相关进程：** 与这两路有关的进程（构建、中转、守护）各自的进程号与状态，只读列出本账户的进程。
4. **两点说明：**
   - 第 0002–0020 批搬到 142 还需要多久，按已测速度估算，注明是估算；
   - 142 的第三颗 Wayformer 训练结束前，中转是否受训练护栏约束、约束的读数。

## 2 不做的事

- 不启动、不恢复、不停止任何构建或中转，不发信号，不删除，不写本任务目录之外。
- 不碰 142 上的训练、CL807 与 CL788 的作业。
- 包装器：
  - 241 用 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C05]；
  - 142 用 `T5\cl471_wayformer_training\remote\ssh142.py` [C06]；
  - 243 用补充 06 里你已用过的那一个，报告里写明路径与摘要。
- 检索只在本任务目录、补充 06 的记录目录和上述包装器的日志目录内。
- 补充 06（CL812）第 1 节列的工程情形按纪律 E 自行处理 [C07]。

## 3 交付

一页读回报告，含前提段；原始输出留在 records。交付后停步。下一步的搬运与 118 验收派发，由我按读回写。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md | 8e9d8e961054a9cbf6bf850945c61a3abaf64292d00f315049b1245f7612a91a
C03 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C04 | output | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\relay_events.jsonl | regex "batch": "train-s02-batch-0009" | exactly 8
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C07 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES.md | 9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b
```
