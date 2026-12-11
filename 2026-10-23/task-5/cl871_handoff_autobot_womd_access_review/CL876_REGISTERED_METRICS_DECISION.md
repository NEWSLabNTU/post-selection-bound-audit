# WOMD 读取前的指标选择

Tier 1 - 在读取之前决定论文要回答的指标问题。漏掉不可重建量会永久限制本次数据支持的结论。
Action: read-only

**建议维持 dev34 的登记输出。** W4 检验 N6 相对 C-eval 的收益，W2 检验选择策略相对 N6 的增量。两者评价实际选出的轨迹在三秒全程的误差。minADE@6 衡量六条中事后最接近的一条，概率加权 ADE 衡量整组假设，末帧 FDE 衡量终点。这些问题都有科学意义；当前设计足以支持限定于 Top-1 ADE 的结论。若论文需要“修正也改善三秒终点”的判断，必须在读取前决定。[C01][C02][C03][C04]

## 登记、落盘和可重建性

表中“留存”指 241 上已有受限标量；“可重建”指在获准的后续聚合中可用已存量算出。两者均不自动授权向论文增加登记读法。“缺”表示既无该指标的登记端点，也无法用允许保留的产物重建完整版本。[C04][C05][C06][C07]

| 量 | minADE@6 | 概率加权 ADE | Top-1 FDE | minFDE@6 |
|---|---|---|---|---|
| 原生 E | S0 留存，可聚合 | S0 留存，可聚合 | 缺 | 缺 |
| 合法替换 H | 窗内已算，可重建 | 窗内已算，可重建 | 缺 | 缺 |
| 合法删除 Hdel | 窗内已算，可重建 | 窗内已算，可重建 | 缺 | 缺 |
| W1，选择策略对 C-eval | 缺 | 缺 | 缺 | 缺 |
| W2，选择策略对 N6 | 缺 | 缺 | 缺 | 缺 |
| W3，C-train 对 S0 | 缺 | 缺 | 缺 | 缺 |
| W4，N6 对 C-eval | 缺 | 缺 | 缺 | 缺 |
| 第 9 项 N1、N1b 搜索 | 缺 | 缺 | 缺 | 缺 |
| 第 10 项 N2 及依赖它的转移量 | 缺 | 缺 | 缺 | 缺 |
| 第 12a 项替换及原生菜单安慰剂比值 | 缺 | 缺 | 缺 | 缺 |

原始逐动作存储按场景和动作留有 Top-1、min、加权 ADE；S0 另有窗表列。对 H、Hdel，应在相同指标下重新算 S0 减动作误差，再在登记的合法动作集合中取非负最大值；沿用 Top-1 的赢家会改变问题。删除的合法域仍是 L≥1。数量表原生 E、H、Hdel 的主行用 Top-1；逐动作辅助投影有指定的包装器用途。nuPlan 的 B4 提供写作先例，不能替 WOMD 增加发布权限。[C05][C06][C07][C08][C09]

修正臂保存已选轨迹的收益；给六模态定义修正后的 min 或加权版本还涉及修正如何施于其余模态。噪声波含六模态预测，但预测本身没有到标签的距离；第 9 项逐次得分和第 10 项扰动账本投影留下 Top-1。第 12a 项的符号、旋转和供体分子依赖场景误差场；即使可从原始标量得到某些分母，完整新比值仍不可重建。原生菜单在同一真值下挑六条中的最佳模态，和用 minADE 重新定义安慰剂协议也是两件事。[C03][C10][C11][C12]

## 内存与披露

原始动作评分时六个模态的 ADE 在内存中可用，落盘的是指定投影。底层打分器也算了所选模态在最后有效帧的欧氏误差；正式有效窗要求三十帧有效，此处对应三秒末。当前消费者没有留这个返回字段，也没有留六个末帧距离或 minFDE。12b 的末帧纵向有符号误差属于分组汇总，概率混合轨迹也是先混坐标再算误差，二者均不能换算成所问 FDE 或概率加权 ADE。允许的 J/G/D 输出受封闭字段表约束；任何新增量须先明确聚合单位、支持数及可写范围。补充说明小格按不同场景/记录计数，≤4 只留计数与抑制信息；逐帧残差、逐场景有符号剖面、可还原标签的数组不落盘，细粒度不离 241。[C04][C05][C13][C14][C15]

## 一个可选的最小修订

若负责人需要终点稳健性，我建议只加 W4 的三秒 Top-1 FDE 描述性配对均值。固定现有 N6、C-eval、折与过闸种子；在同一场景取两臂末帧欧氏距离之差，正号沿用 W4。事先规定仅报过闸种子的聚合点值、单位和支持，不沿用 ADE 的阈值、预测或甲至戊判断。它能区分平均路径改善是否伴随终点改善；它不能证明六模态分布改善。我的首选仍是保持现有登记，因为论文主问题已有对应终点。[C01][C03][C04]

若采纳，须以前置补充条文增列补充说明 04 终点表（429 行附近）与区间/状态适用范围，并在规格 v0.3 的 W4 数量行（393 行附近）和封闭写出表（436–456 行）列出聚合字段。跨家族终审可同 D、存在检查修订合并，修改留在 RAM 的臂评分及聚合写出，绑定新候选，再在 241 的一次 A 中核对该列。已核 B 和无关的本机夹具保持原证据范围。若只想将既有 S0、H、Hdel 的两种 ADE 辅助量用作后续描述，只需先明确允许的聚合与披露；已有逐动作数支持它们，无须为此再开标签。[C03][C04][C05][C06][C07]

## 次序

先裁定指标，再确定 A 使用的候选。r3 的原始合成输出已经回答此前两项问题。文档 REFUSE 由执行方在新报告中补两个证据标签一次。本机技术审查到此结束。下一包面向 241，汇齐真实输入绑定、固定启动命令及经授权取得的现场内存、磁盘、CL417 第二对与 MTR WOMD 占用；Linux 导入、RSS、实际覆盖在 A 中测。现阶段原生现场数仍未知。A 与正式访问分别放行。纯工程停步保留原始回执，在批准的演练范围内由执行方解决。放行材料应明确可恢复的范围，正式访问的 D/F 规则继续适用。[C01][C02][C16][C17]

本轮读取的是登记、候选代码和本机既有回执。真实输入、噪声波封存物、标签、共享访问日志和 241 现场均未打开。对噪声分片内容的判断来自被绑定的读取器字段协议，未声称实测封存物。[C10][C16]

```claims
C01 | sha | cl876_keyan2_note_womd_output_metrics/NOTE_CL876_WOMD_REGISTERED_OUTPUT_METRICS_CHECK_r2.md | ca46e7a15b9da8555400bd7cbb13e0b0dcb0ecfbe01349aff0560d727225e2a0
C02 | sha | cl877_keyan2_note_stop_local_rounds_a/NOTE_CL877_STOP_LOCAL_ROUNDS_MOVE_A_TO_241.md | 2d5928362586a71ce0ef1d5d721e4b1e6df2c18caa87b38d8fa5960c62c59eee
C03 | line | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "N6 − C-eval"
C04 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C05 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 450 | contains "pw_ade"
C06 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/seed_main.py | 326 | contains "min_ade"
C07 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/items18.py | 42 | contains "legal_del"
C08 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/scoring.py | 116 | contains "cl152_quantities"
C09 | line | cl172_additivity_and_cheap_estimators/REPORT_CL172.md | 7 | contains "B4"
C10 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/noise.py | 394 | contains "score_ledger_window"
C11 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/item12.py | 104 | contains "hnat_placebo"
C12 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/readings.py | 177 | contains "N6_F0_total_mm"
C13 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/scorer/ego_scorer.py | 120 | contains "fde_top1_last_valid"
C14 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/scoring.py | 59 | contains "per_mode"
C15 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/item12.py | 143 | contains "y_mix"
C16 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C17 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 20 | contains "unchanged"
```
