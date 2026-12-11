# 执行任务 CL v0.67：训练前门槛盘点（纯本地文档核查）

你是一个新会话。本任务**只读本地文件**：不写代码、不改任何文件、不连服务器。输出只有一份报告。

## 1. 依据
`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（SHA `9e69eb48…`）第 8 节第 4 条：“完成 7a 数据计数与共同步长登记、候选历史信息审计、训练配置和 STAT-INFERENCE。任一未通过不得训练。” 以及同目录 `STAT_INFERENCE_REGISTRATION_V1.md`（SHA `a7cbd822…`）和 `数据集\research_execution_2026-10-23\` 下的 policy_design、task_A/B/C/D/E 各目录。

先通读协议第 2.2、2.3、3.3、4.1、6、7、8 节，再按下面四项逐项在本地找登记文件。每项的每个子问题标“已核 / 未找到 / 无法判断”，引用文件路径、行号或字段；**不提方案、不下“可以训练”或“不能训练”的结论**。

## 2. 四项门槛

### 2.1 7a 数据计数与共同步长登记（协议第 117、181 行）
- 逐窗 N、L=max(N−K,0)、A=K×L、有效 recording/day 与分位数：登记文件在哪、覆盖 train 和 development 哪些集合、是否带哈希；若只有部分（例如只有锚点数、没有逐窗 N），写明缺哪一列。
- 共同训练步长：现用 2 s（`train_anchors_stride_02s_cap500.csv.gz`）。协议要求从 {2,4,6,8,10,12,16,20} 按升序逐个独立计算是否同时满足两模型缓存上限、阶段峰值与 4 TB 余量，取第一个合格者。找这次选择的计算记录；若只有 2 s 一个候选的计算，写明。
- K 的登记值（每模型的 max_num_agents 减一？按登记文件原文写，不推断）。

### 2.2 候选历史信息审计（协议第 160 行）
- 冻结 UniTraj `trajectory_filter`（绑定的 `base_dataset.py` c190bd89… 约 1000–1041 行）对**目标**的保留条件：逐条列出用到的量，标明哪些来自未来帧（例如未来有效长度、未来位移）。只引用源码。
- 转换器对**非目标 track** 的保留：ScenarioNet nuPlan 转换器与 Task C 适配器（anchor_81_adapter.py `96e58bc6…`、anchor_backward_velocity_adapter.py `d1f1f2fb…`）在写出场景时是否按未来信息丢弃 track；引用源码行。
- 原生 agent 选择（base_dataset.py 约 620–647 行 topk）是否只用历史帧；引用源码行。
- 是否已有登记文件记录了这项审计的结论；没有就写未找到。

### 2.3 训练配置冻结（协议第 152 行）
对下列每项：有登记文件就给路径与 SHA；没有就写未找到。
- AutoBot 训练超参数（epoch/步数、batch、学习率与调度、早停或固定步数规则、梯度裁剪等）；
- 常速度参照的精确定义；简单多模态参照的精确定义；
- 模型导入策略（占位模块脚本或按需导入）；
- checkpoint 恢复与输出目录规则；
- 代码 commit 与本地 patch 清单（UniTraj_dea7c744_worker_patch 的 patch 内容是否登记）；
- 评估链路：dev 评估窗口（15 s 网格、每 recording ≤20）、ego 目标、+0.1 至 +3.0 s 评分窗口的实现是否存在。

### 2.4 STAT-INFERENCE（协议第 281 行）
- 统计实现代码、2000 次外层压力模拟、覆盖偏差复核线、元数据/开发侧跨日依赖审查：各自的完成记录与哈希在哪；没有就写未找到。
- 协议第 283 行“7a 放行训练前须完成该阶段要求”所指的“该阶段要求”具体是哪些条目，按原文列出。

## 3. 交付
`D:\Codex\2026-10-23\task-5\cl67_training_gate_inventory\INVENTORY.md`（中文）与 `INVENTORY.json`。报告开头用一张四行表汇总每项的状态（已核 / 部分 / 未找到），正文逐项展开。
