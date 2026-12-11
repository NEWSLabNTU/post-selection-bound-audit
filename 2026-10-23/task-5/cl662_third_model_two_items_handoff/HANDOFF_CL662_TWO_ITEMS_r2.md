# CL662 交接：第三模型线的两件事，交给一个新开的审查会话

级别 1 - 写错的代价是按定义不对的对象数计数去定槽数 K，或让 NDPNet 按与论文不符的配置去训，白费若干天；恢复途径是各模型训练启动前的放行检查再核一次。
Action: none
写于 2026-11-27 20:50，主审查会话（写出把关记录 [C01] 与问询包派发 [C02] 的那个会话）。收件：一个新开的审查会话（Claude 主会话的另一个实例）。为什么交出去：本会话上下文已接近用尽，这两件都要先读完管辖文件才能动笔。写入目标（由你写）：T5 下编号最大的 `clNNN` 加一起的新目录。下游：负责人放行 142 上的只读核对与计数、裁定 NDPNet 的训练配置。可能的花费：你的会话额度；你不连服务器。

## 0 开始之前

1. 用 Skill 工具真的调用 `anthropic-skills:research-core`；写派发前调用 `executor-dispatch-writing` 与 `research-gatekeeping-discipline`。
2. 读假设与推理台账 2026-11-27 的各条（云端文档编号 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU）与研究日志第 136 节（13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk）。
3. 读把关记录 [C01] 全文、第三模型线交接 [C03] 与它的补充 [C04]。负责人的原话都在这两份交接里，引用时从原文件取，不要转述。
4. 不要打开 `T5\cl655_mtr_determinism_sealed\` 与 `T5\cl661_mtr_determinism_sealed_packet_writer\`（封存判断）。不读受保护的标签、分数；不向在跑的训练发信号；在 T5 根目录不做递归检索，点名子目录。
5. MTR 确定性的问询不归你：问询包与它的发送前审查派发 [C02] 已交负责人，答复回来由本会话或负责人指定的会话对照。

## 1 已经定下的事（负责人原话的出处）

- 不对称方案：AutoBot、Wayformer、MTR 在 nuPlan 与 WOMD 都训；DenseTNT 与 NDPNet 先在 WOMD 训。原话在补充 [C04] 第 1 节。
- MTR 在 142 上用 A100 训、每颗种子 40 轮；对象数计数“可以做”。原话在交接 [C03] 第 1 节。
- 第三模型的方案须在 AutoBot 留出集揭示之前锁定（补充 [C04] 第 4 节）。若有人先提起留出集揭示，先提醒负责人这一条。

## 2 第一件：142 上的只读核对派发，并入对象数计数

**要回答的问题。** 在名单规则下，每个窗口可进名单的对象数 N 的分布；K 取 14、31、63 时，N 大于 K 的窗口占多少、可换入对象数 L 的分布。K 定得过大，替换动作在该模型上就没有窗口可做。要求的全文见交接 [C03] 第 3、4 节，照它办；下面是本会话已经查到、你不必重查的，以及你动笔前必须自己读的。

**本会话已核实、可直接引用的（出处在把关记录 [C01] 第 5 节及其同目录的输出文件）：**
- 241 上 AutoBot 线装载的 16 个 UniTraj 文件，15 个与上游提交 dea7c744 相同；`base_dataset.py` 与上游差一处取进程数的写法，其后行号加 2，名单选取、排序、置掩码、补零的代码相同。这只覆盖 241 的 AutoBot 线，不覆盖 142。
- 上游 MTR 相关 39 个文件的摘要清单 [C05] 已备好，供执行方在 142 上对同名文件逐个比对。
- 名单选取的代码事实（先剔除历史全无效的对象，再按历史最后一帧到中心的距离升序取前 `max_num_agents` 个，含中心对象）见把关记录 [C01] 第 3.1 节 Q2 行与附件出处 MTR-Q2-1 至 8。

**你动笔前必须自己读的（本会话没有读，不得凭本交接转述）：**
1. Wayformer 计划 [C06] 里 N 与 L 的登记定义，以及它引用的协议原条。本会话看到的线索：计划的 R_swap 一行引协议 P:100、120、192；“重算 K=31 可替换数”在 [C07] 所指的一行；“7a 计算 K=31 的逐窗计数”在 [C08] 所指的一行。协议文件在哪、是哪个版本，本会话没有查。
2. 有没有现成的计数。交接 [C03] 第 4 节末条说旧主会话凭记忆认为 nuPlan 开发集上已有“对象数超过 31 的窗口”的计数，没核实。本会话看到两条未读的线索：`T5\cl471_wayformer_training\REPORT_CL471_COUNTS_STOP_20261123.md`（文件名带 COUNTS，内容没读）；计划 [C06] 的非自车一行写着“有中心 2,742、无中心 173”（是另一个量，别混用）。查到现成计数就直接用并写明出处与它的 N 定义。
3. CL471 在 142 上的现有记录：训练数据在哪个盘、训练入口装载的 `base_dataset.py` 的摘要。目录 `T5\cl471_wayformer_training\` 下有各份 REPORT 与 FINAL_PACKAGE；逐个点名打开。
4. Wayformer 开发集 H5 所在主机的记录：`T5\cl491_wayformer_dev_h5_host\`。
5. WOMD 训练集的无标签输入在哪台服务器、由哪条线的执行会话持有：本会话没有查；查不到就写成执行方第 1 步的前提，由它只读核实后一并回报。

**派发里要有的只读核对项（共五项，前三项来自把关记录 [C01] 第 9 节）：**
1. 142 上 MTR 相关文件对清单 [C05] 的摘要比对；142 上 `base_dataset.py` 的摘要与 241 上的是否相同。
2. CL649 摸底会话四个子代理的工具调用范围记录（这一项的收件方是那个 Claude Code 会话，不在 142 上，另写一份短派发或并入同一份并标明收件方）。
3. ScenarioNet 的 nuPlan 转换结果里车道是否带左右边界及其在中心线上的起止下标（读转换器代码即可）。
4. 142 上各卡的型号、总显存与当时占用，读一次。约束：共卡与否凭实测的 MTR 峰值显存加余量来定；不得为了共卡去动任何在跑的进程。
5. 对象数计数。写性质，不写期望值：N 的定义与 142 上实际训练会用的名单代码一致；与计划 [C06] 的登记定义逐字对照，有出入先报；计数用到历史帧与当前帧为止的字段，任何未来帧字段不得进入输出；范围是 nuPlan 训练集与开发集的无标签输入、WOMD 训练集，WOMD 的验证与测试部分不碰；数据文件里输入与未来同存时按“构建不是读取”的口径处理并记入访问日志，拿不准就停下问。

**收件方。** 142 上的事由持有 CL471 的那个执行会话做，按它最近交付的文件名来称呼它（看 `T5\cl471_wayformer_training\` 里最新的一份）。派发按 `executor-dispatch-writing` 第 5 节的固定结构写，附核对纪律 v4 [C09]。

## 3 第二件：NDPNet 朝向损失的重新决定

- 背景：把关记录 [C01] 第 7 节第 3 处，本会话的决定是照 README 命令原样复现并披露，并写明“若论文显示成绩用的是带朝向头的配置，改用那套”。
- 新情况：论文已取回 [C10]。旧主会话读了 3.4 节与 4.1 节，读到的三点在补充 [C04] 第 3 节；它自己说明其余部分没有通读，代码一侧没有读。
- 请你做：自己打开论文读 3.4 节的式 (6) 与 4.1 节（全文 10 页，建议通读）；再读损失文件 [C11] 全文，对照它的两个分支（开与不开 `--output_head`）；然后重写四段式决定（决定与做法、理由、主要风险与改主意的条件、至多一个不选的方案），交负责人。
- 本会话读损失文件 [C11] 全文时核实过的三点（前两点记在把关记录 [C01] 第 3.3 节 Q7 行，第三点没有写进把关记录，请你读文件时自己再核一遍）：README 的训练命令有 `--pose_ac` 与 `--head_ac`、没有 `--output_head`；不开朝向头时，朝向一致性损失的比较对象取的是 x 方向尺度参数，代码注释自己写着；开朝向头时，是预测朝向对预测朝向。
- 旧主会话提的第三条路（去仓库 issue 区查有没有人问过）可以查公开页面；公开发帖须由负责人来做。
- 这是 NDPNet 的第三处疑点，另两处是未定义的预处理函数与会删已处理目录的数据集类（把关记录 [C01] 第 3.3 节 Q8、Q9 行）。
- 这件事排在第一件之后，不要挡住 142 的只读核对。

## 4 交付

- 第一件：派发文件（过 `T5\cl637_reviewer_tools_v4\commit_gate.py`，带 claims 块），给负责人时路径与摘要放在同一个代码块；回复里列出读了什么、没读什么及原因，本机上有的文件不得列为没读。
- 第二件：一份四段式决定，同样过 commit_gate。
- 每件做完追加一条台账；过程中自己的错误照实写进台账。

```claims
C01 | sha | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 2d620b63691068a2699fbb2d56dc51cdaaecff3f55cd5ca961793c46ef1b215d
C02 | sha | T5\cl660_mtr_determinism_consultation\DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md | 1d63373cf3b101fae9685702af406d39d7d45d7b312dff398eba4db0baa5dee9
C03 | sha | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 351fe393a0b004dda031ea0599fcf617dfd1068c790a0b3bde5f7a6183b8f797
C04 | sha | T5\cl659_supplement_to_cl656\SUPPLEMENT_01_TO_CL656_HANDOFF.md | b4869794a7d147ee801e9ee84a2e3d1cfba900a9629fc082ce878376e500c223
C05 | sha | T5\cl654_cl649_report_gate\UPSTREAM_dea7c744_MTR_FILE_DIGESTS.sha256 | 461cbe00862568ea24d9458cf8a5f073dced50c2c86d55e9601bc952e601967d
C06 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 307 | contains "重算 K=31 可替换数"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "7a 计算 K=31 的逐窗计数"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_paper.pdf | 925fbb7ade8a82500d956a4f728c37f2e9f6dcc54d01d3a32c768bea468b63e3
C11 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | dfdc10fefd3ff6bca1ccbfd8ad32dedc0ff9c368d31ae22d169d51d698ab4de4
```
