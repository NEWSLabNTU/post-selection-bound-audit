# CL878 r2 · 逐动作末帧误差的写盘边界

Tier 1 - 读取前可改选聚合口径。将可还原标签的量写盘会改变正式访问的披露边界。
Action: none

裁定第 1、3 节分别点名 W4 和 W2；第 2 节概括排除其他版本时，W2 的这一个三秒 Top-1 FDE 配对均值按明确的负责人原话保留。W4 对应补充说明 04 第 429 行和读取器规格第 393 行；W2 对应第 430 行和第 394 行。[C01][C02][C03][C04]

**触发第 6 节的停报条件。** 原账本保存动作轨迹及 Top-1 模态身份；打分器返回已选轨迹最后有效帧相对真值的欧氏距离，单位 mm。拟议列把这个距离逐动作与原账本对齐。规格第 439 行禁止写入可还原的标签数组；第 450 行原有许可是逐动作 ADE 投影。[C01][C05][C06][C07][C08]

同一场景的动作共享未知末帧位置 y。将动作的已知预测末点记为 p，距离换回米即为 d。每行给出一个圆，圆心为 p、半径为 d。取三个不共线的预测末点，三个平方距离方程两两相减给出两个独立线性方程，确定 y 的两个坐标，精度受数值舍入和几何条件影响。这是一条由拟议格式直接导致的恢复路径。未查询真实场景是否满足该条件；B 已核的是轨迹并列暴露，不能判定末点共线性。文件只留在 241 仍属于写盘。[C01][C05][C06][C07]

**建议负责人准许改为种子内存计算、仅留聚合。** W4 取 FDE(C-eval) 减 FDE(N6)，W2 取 FDE(N6) 减 FDE(S(F0))。沿用各自场景、已有选轨迹、折、过闸种子和场景配对权重，报告点值、mm 和支持数，小格照旧。若要同时回答事后收益空间，趁该颗读取时在 RAM 内以 FDE 重选合法赢家，按约定的全体最终场景分别聚合原生 E、合法替换 H 和合法删除 Hdel；零机会场景沿用原定义。代价是事后不能再任意划组、逐动作复算。上述三个附加聚合须负责人明确同意。[C01][C02][C03][C06]

现有臂文件按场景留存 N6 与选择策略的完整 ADE 总收益及增量，joint 按场景复核顺序后取列。用可由原账本界定的翻模态分组可以汇总已有增益；若问题要求修正后每个候选动作、每个模态的反事实误差，单凭两条臂的逐场景收益不足以重建。[C09][C10][C11]

本次只读既有规格和候选源码，停止在负责人裁定前。解决写盘边界后，把选定表述并入 D 与存在检查的同轮草案，经负责人转另一家族终审；新候选重建一次，合成验收放到另行放行的 241 演练 A。[C01]

```claims
C01 | sha | cl878_keyan2_ruling_womd_endpoint_outputs/RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
C02 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 393 | contains "Signed N6−C-eval"
C03 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 394 | contains "Signed S(F0)−N6"
C04 | line | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "S(F0) − N6"
C05 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/scorer/ego_scorer.py | 103 | contains "np.linalg.norm"
C06 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 439 | contains "reconstructable label arrays"
C07 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/inputs.py | 14 | contains "'traj', 'probs', 'top1'"
C08 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 450 | contains "action top1_ade, pw_ade, min_ade"
C09 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/arms.py | 133 | contains "ARM_GAINS.csv"
C10 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/readings.py | 177 | contains "S_F0_total_mm"
C11 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/frozen/cl172_analysis.py | 171 | contains "mode[0]"
```
