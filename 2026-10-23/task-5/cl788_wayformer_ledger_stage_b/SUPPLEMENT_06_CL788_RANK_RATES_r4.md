# CL788 补充 06：噪声对照输入的名次违反比例（无标签，本机 CPU），以及训练写入器基底摘要

Tier 1 - 写错的代价是修订 04 的读法建在错的比例上，签字前可重算；不读标签，不开 H5，不连服务器，不用 GPU。
Action: run [cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py]
写于 2026-11-30 14:55，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：CL471 训练执行方，即交付 `REPORT_CL788_SUPPLEMENT_05_RELAY_STOP_20261130.md` 的会话 [C02]。

## 0 为什么做

修订 04 要为 Wayformer 定置换对照的门和名次检查，并对违反名次的噪声抽样预登记一项“槽内重排后重算”的敏感性分析，与原登记版并列。负责人要求在签字前实测：已登记的噪声对照 N1/N1b/N2 平移对象后不重排 [C03]，Wayformer 的槽号又代表距离名次，因此部分噪声输入的名次会被打乱。这个比例不读标签就能算，要先测出来，再据此写读法。

## 1 排期

这项工作不挡补充 05：142 接收、全量输入验收、4/8 进程比对照常推进。它只用中继到本机的全量缓存，在本机 CPU 上算，可以和补充 05 的 GPU 步骤并行。

## 2 要测的量（性质；脚本与验收计划由你写）

1. **随机流照登记。** PCG64/SeedSequence[20261117, 实验号, 幅度序号, 窗序号]，N1/N1b/N2 的实验号为 1/3/2；窗序号按全部评估 window_id 的 UTF-8 字节序从零编号；N1 每占用非 ego 槽 L 次，N1b 每窗 31L 次，N2 每对象每窗一个向量 [C04][C05][C06]。
   - 优先原样调用 CL286 冻结的生成函数，换成 Wayformer 的常数（K=31、31L、√31）。在 CL286 的冻结清单里找它，列出路径与 SHA-256。
   - 若冻结函数不改代码就不能接受 K=31，可以按登记规格写一个最小包装，写明差别。这次测得的比例用于起草；正式生产时用绑定版本在实际输入上重算并披露。
2. **平移规则照登记。** 只改指定对象有效历史 xy、`obj_trajs_pos` xy、`obj_trajs_last_pos` xy，用 float64 计算再转回原 dtype；掩码、地图、目标索引、ego 与其余字段不变；平移后不重排 [C03]。
3. **名次的判定。**
   - 距离：用原生写入器的同一个函数 `np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)`，在存储的 dtype 上计算 [C07]。
   - 锚帧无效的对象记 1e10，排在有效对象之后；空槽排最后。
   - 有效对象之间距离精确相等不算违反；1e10 对象彼此之间的次序不算违反。
   - 判定对象是非目标槽 1–31。
   - 正例：4 个演练窗的原始输入 0 处违反，应与 I3 一致 [C08]。
   - 反例：把一个演练窗的两个有效槽对调，必须判为违反。
4. **覆盖范围。**
   - N1、N1b：δ = 0.1/0.3/1.0/3.0 m，对每窗原生输入 S0 的每次抽样 [C05]。
   - N2：ε = 0.01/0.1 m，对原生、删除、替换全部动作的扰动输入 [C06]。
5. **报告内容。** 每个实验×幅度：输入总数、违反名次的输入数与份额；按窗的违反份额的中位数、90 分位与最大值；L=0 窗另列（按登记，N1/N1b 每槽 L 次，这些窗没有抽样）[C05]。N1 另报被移动对象名次变化的分布。
6. **越过 31 槽边界的份额（负责人 14:54 补充）。** 重排版敏感性分析只在 31 槽内重排；若扰动让槽内对象比最近的槽外候选更远，原生预处理会把它挤出前 31 名 [C13]，重排版就不等于原生输入。在 L > 0 的窗里，每个实验×幅度另报：
   - 至少一个槽内对象的新距离大于最近有效槽外候选距离的输入，占多少；
   - 对 N2 还要报反方向：至少一个槽外候选（同样被扰动）的新距离小于最远有效槽内对象距离的输入，占多少。
   距离与并列规则同第 3 条；锚帧无效的候选（1e10）不算“最近有效候选”；精确等距不算越过。原始逐窗表写成 CSV，并附脚本 SHA-256。
7. **训练写入器基底。** 在本机读 CL447 训练写入入口所绑定计划里的 `provenance_base_dataset` 摘要，报告是否等于开发集写入器基底的摘要 [C09][C10]。只读文件，不运行写入器。

## 3 约束

- 不读标签与任何未来字段，不打开 H5，不连服务器，不用 GPU。
- 不改任何冻结的 CL286 文件；包装写在你的任务目录。
- 只用缓存的历史字段。
- 工程问题照补充 01 与 13:56 裁定自修 [C11]；入口代码基线见 [C12]。

## 4 交付

`REPORT_CL788_SUPP06_RANK_RATES_<日期>.md`、逐窗 CSV、脚本与 SHA-256 清单、验收计划及其原始输出，都过提交检查。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPPLEMENT_05_RELAY_STOP_20261130.md | 9e13b1e2aabeea007a603c75d017ed191f8fcbb15a808e355a5bc41ce91e488d
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "PCG64/SeedSequence [20261117,实验号,幅度序号,窗序号]"
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 261 | contains "每窗 31L 次；δ=0.1/0.3/1.0/3.0 m"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 265 | contains "重走全部原生、删除、替换"
C07 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 627 | contains "object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)"
C08 | sha | T5\cl788_wayformer_ledger_stage_b\records\I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C09 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_14.md | 60 | contains "base_dataset_provenance_cl133.py"
C10 | line | T5\cl447_wayformer_train_h5_build\code\run_full_wayformer_h5.py | 91 | contains "provenance base_dataset SHA mismatch"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\RULING_CL788_RELAY_LOCAL_SCP_r2.md | 249b9387b200ad23aa02fdf81af74d3ec7e124c1b85736a01379b4198e68b28c
C12 | exec | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r5.py | 7b94d4234be7c28157375127fd7cfdd572abbfa7cbdbc5a1351979d6d2fca902
C13 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 630 | contains "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
```
