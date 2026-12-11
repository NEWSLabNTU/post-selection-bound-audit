# CL666 把关记录：新审查会话的交付 CL665（142 只读核对派发 [C01]、NDPNet 朝向损失决定 [C02]）

级别 1 - 写错的代价是带着缺陷的派发发到 142，或按说过头的理由定 NDPNet 配置与披露；恢复途径是派发改一稿再发，NDPNet 配置在训练启动前的放行检查再核一次。
Action: none
写于 2026-11-27 21:09，主审查会话。本文件取代同目录未带 r2 的草稿（被 commit_gate 拒收，没有交给任何人）。输入：派发 [C01]、决定 [C02]、计数输出 [C03] 与脚本、逐窗表 [C04]、论文提取文本 [C05]、损失文件 [C06]、仓库说明文件 [C07]、CL250 输入汇总 [C08]。写入目标：本目录。下游：负责人决定四件事；CL665 的会话照第 3 节改一稿。可能的花费：无。

## 1 结论

- 开发集计数：我用自己的脚本从逐窗表 [C04] 重算，三档槽数的六组数与交付逐一相同。成立。
- NDPNet 决定（维持说明文件里的命令、冻结前读检查点超参数）：我同意。其中两句理由说过头，披露现在不定（核对表第 6、7 项）。
- 派发 [C01]：先不发，有一处自相矛盾要改（核对表第 3 项），改完再发。
- 计数不派的决定：训练集不数，我同意；但 WOMD 评估窗口在 63 槽下的计数是缺的，而且比 nuPlan 更要紧（核对表第 2 项）。

## 2 核对表

| # | 项 | 我核对的源 | 结果 |
|---|---|---|---|
| 1 | 开发集 2,915 窗、40 车日；槽数 14、31、63 时 N 大于槽数的窗口数、占比、L 中位数、空车日数 | 逐窗表 [C04]，自写脚本重算；N 的定义读 `T5\cl80_local_prep\cl78_window_counts.py` 文件头 | 相同。注意：本机这份计数脚本是草稿第 1 版，产出逐窗表的是第 2 版，第 2 版本机没有；定义一句取自第 1 版文件头，两版定义是否逐字相同未核 |
| 2 | “开发集的数已经答了 nuPlan 这一半”，WOMD 等 142 回报后再定 | CL250 输入汇总 [C08]：5,858 窗，14 槽下替换动作 2,344,300 个 | 不完整。按 14 槽折算，WOMD 每窗平均 L 约 28.6（推断：替换动作数除以 14 再除以窗口数），明显低于 nuPlan 开发集；63 槽下 WOMD 还剩多少窗口有对象可换，本机没有逐窗数，是未知。MTR 两个数据集都训，槽数不能只凭 nuPlan 定。这个数不需要读场景、也不需要等 142：CL250 的逐窗 N 在 241 的缓存索引里，读索引即可 |
| 3 | 派发甲 0 第 3 条说 `/tmp3/thsxw_wf` 只列这一层的名字、不递归；甲 1 又要报场景库的 `du` 大小 | 派发 [C01] 两处 | 自相矛盾。`du` 要遍历整棵目录；那块盘正被在跑的 Wayformer 训练读（本机记录 [C09]），11-20 有过同盘读数据拖慢训练的先例。应删去 `du`，只报目录名与 `df` 一行 |
| 4 | 派发甲 1 要“训练用解释器解析 unitraj 得到的正是这棵树” | 派发 [C01] | 性质对。提醒一句即可：用不导入包的方式解析（查找模块规格），免得在共用的卡上初始化别的东西；怎么做由执行方定 |
| 5 | 论文式 (6) 是朝向对朝向；不开朝向头的分支右边取的是 x 方向尺度参数；开关缺省为假 | 提取文本里式 (6) 的原式 [C10]；损失文件 [C11][C12] | 成立 |
| 6 | 真值朝向增量是前一步减后一步，与式 (6) 符号相反 | 损失文件 [C13] | 读法成立，但前提（真值张量最后一维是朝向）交付自己写明没核；数据集类就在本机，属于当场能核而没核 |
| 7 | “发布的代码晚于论文版本，论文里的数出自更早的版本” | 提取文本 [C14]；说明文件 [C15] | 说过头。已核实的只有：两组数不同；说明文件写它的成绩是答辩期间修正后第 31 轮的结果。但论文正文已经写了只对车辆生效的类型掩码 [C14]，正是说明文件说的那处修正；论文那组数是测试集榜单的官方平均，说明文件没写它是哪个划分；一个叫 mAP、一个叫 soft-mAP。所以“论文的数出自更早的代码”只是几种解释之一。它不改变决定，但不能照这句进披露 |
| 8 | 读检查点超参数：不加载、只反汇编 | 决定 [C02] 第 4 节 | 同意。131 MB 是交付从网页读到的，我没核 |

## 3 请 CL665 的会话改的

1. 派发出新一稿：删去 `du`；甲 1 的场景库只报目录名与 `df`；其余不动。
2. 另写一份给 241 上 CL250 所属会话的只读小派发：从已有的缓存索引读 WOMD 评估窗口的逐窗 N，照开发集同一脚本的口径报 14、31、63 三档。不读场景、不读标签；动笔前先在本机读 CL250 报告，确认索引里存了逐窗 N 以及它在哪个文件。
3. 决定出新一稿：核对表第 7 项改成只写已核实的三点；核对表第 6 项先去数据集类里核真值张量的最后一维，再写。
4. 披露两条现在不定，等 NDPNet 真要训时连同检查点读出的超参数一起定。

## 4 读了什么、没读什么

读了全文：派发 [C01]、决定 [C02]、计数脚本与两份输出（逐字节相同）。读了一部分：损失文件的朝向损失函数一段；预测器里拼接输出的一段；提取文本里式 (6) 前后、类型掩码一句、成绩一句与各表标题；说明文件的成绩与训练命令两段；CL250 输入汇总。没读：交付列为前提的 Wayformer 计划各行、CL471 与 cl491 的记录（派发里的位置由回执里的行标记核过，我没有另读上下文）；CL250 报告；两个封存目录。

```claims
C01 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DISPATCH_CL665_142_READONLY_CHECKS_AND_SCOPE_RECORD_r2.md | ac2e9aebd5152460e90b24b6f6c65ccd4b840f2e54abfcb0b55521c529103fb5
C02 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DECISION_CL665_NDPNET_HEADING_LOSS_r2.md | a64d41eb766feae6112ae604d5c1288bae38f5b32a33af1ca6dc0c55b743c122
C03 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | 1f4cb639cdc6a4e2cc948fdde6f6e23ad1c775bbae02324312e1e16d3bd8f3e2
C04 | sha | T5\cl135_seed2_formal_labelfree\results\sevena\out\window_details_dev_all_scoring_ego.csv | 46241fb10578f1acacb24d0e14b6461ae1bd2f30ad8e78e07aeef648264ad1f6
C05 | sha | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 4f35117d99f76c9e5fba2b4fd2880932f2c710ab8fa3637eeb9e7f795ed186d5
C06 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | dfdc10fefd3ff6bca1ccbfd8ad32dedc0ff9c368d31ae22d169d51d698ab4de4
C07 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
C08 | output | T5\cl250_womd_eval_ledger_forward\INPUT_SUMMARY.json | regex "replacement": 2344300 | exactly 1
C09 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 52 | contains "/tmp3/thsxw_wf/repack/lzf/"
C10 | line | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 313 | contains "\dot {\theta }^{gt}_{0\rightarrow T_s-1} \cdot \Delta T"
C11 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 87 | contains "head_target = traj_refine_best[:, :loss_steps, output_dim + output_head]"
C12 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 542 | contains "'--output_head', action='store_true'"
C13 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 65 | contains "dt_theta = gt_head[:, :-1] - gt_head[:, 1:]"
C14 | line | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 310 | contains "we introduce an agent-type mas"
C15 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 41 | contains "fixed WOMD outcomes at epoch 31"
```
