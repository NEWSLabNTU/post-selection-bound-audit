# Coverage：原实验复跑后的完整结论

2026-10-07，bjb2:52950。原 BASE/COVERAGE × 5 seeds × 5 folds 已完成；50/50 fold 复现检查通过，原 summary 的点估计以及 bootstrap CI 均复现。保存1000条原始 U记录、500条 scene×seed 配对、50个checkpoint与1000份分数文件。checkpoint重放的最大分数差为0。记录来源是**原配置复跑**，不是找回历史内存 rows。

**总体正均值主要由少数 scenes 拉高，尤其是 fold2 中的一个场景；尚不能宣称普遍、稳健改善。**

## 收益集中度与稳健性

|分析|paired ΔU (m)|补充|
|---|---:|---|
|全部100 scenes|+0.006870|5/5 seeds正；median −0.000020；win48%；95% CI [−0.004369,+0.023633]|
|去掉fold2|−0.001258|仅1/5 seeds正；95% CI [−0.007652,+0.004925]|
|去掉top-1绝对ΔU scene|+0.000211|均值下降96.9%；仅3/5 seeds正|
|去掉top-5绝对ΔU scenes|−0.001544|0/5 seeds正|
|每尾10% trimmed mean|+0.000919|95% CI [−0.003066,+0.004571]|
|每尾20% trimmed mean|+0.001052|95% CI [−0.001633,+0.003653]|
|每尾10% winsorized mean|+0.000229|95% CI [−0.005256,+0.006880]|
|每尾20% winsorized mean|+0.001133|95% CI [−0.002645,+0.004686]|

trim/winsor 仍有微小正向趋势，但全部CI跨0；不能说移除尾部后完全没有收益，也不能说已经证明稳健改善。top-k sensitivity非单调：去掉绝对top-10后均值又为+0.000604，因此应看完整曲线，不能只挑top-5的负值下结论。删除已观察top-k后的CI只描述剩余样本。

fold2贡献总体净收益的114.7%。其最大获益scene `0473517ac5465df7__0` 的跨seed ΔU=**+0.666142±0.014358m**（样本标准差），5/5 seeds正；贡献fold2净收益84.6%、全体净收益97.0%。第二个fold2获益scene `311393c245f35d9d__0` 为+0.108756±0.007764m，亦5/5正。fold2前三个正收益scene占其gross positive收益88.5%。

全100 scenes中，12个在5/5 seeds稳定获益、8个稳定受损。稳定受损例：`743bb705d086554c__0`（fold3，−0.083650m）、`688d2ed8f2a6558e__0`（fold2，−0.073714m）、`8647cf13e1ef514c__0`（fold0，−0.063942m）。全部排名、方差与逐seed值见CSV。

## fold2 为什么强：高 headroom 只是机会，关键是选对 outgoing

fold2/其他folds的 baseline ADE均值为0.573736/0.433083m、G1均值0.179372/0.081022m、action数均值414/316.8。但G1中位数分别0.049897/0.051869m，并非fold2普遍拥有更高headroom。

最高oracle scene `04fb968f062c5d8e__0`（G1=1.251014m）实际 ΔU=−0.001412m，只有2/5 seeds正。全体G1与ΔU的Spearmanρ仅0.105；fold2内0.355，其他folds0.036。**高oracle不自动等于高Coverage收益。**

最大收益scene `0473517ac5465df7__0`（真实类别high_magnitude_speed）中，BASE平均U=0.006564m，Coverage=0.672706m，G1=0.679274m。Coverage在5个seeds都移除0-based outgoing slot1，BASE移除slot3或13。固定incoming pool slot34时：

|移除slot|exact U (m)|
|---|---:|
|1|+0.673440|
|3|+0.002941|
|13|+0.000537|

slot1对应27种incoming的平均U=+0.672596m；其他outgoing的最佳U最高只有+0.027323m。因此这个大收益主要体现**识别应该移除谁**，incoming差异是次要因素。所有动作仍满足固定18-agent预算；未将非法“只删不补”动作当作对照。

所选36D coverage记录进一步显示：这个scene中，BASE和Coverage的add-distance/add-reduction均为0。Coverage反而有9.96–16.30m的remove-distance-loss，net-distance为负；BASE这些量全为0。这说明 learned Coverage branch使用了set变化描述，并不等于单调最大化几何覆盖。不能把这次成功解释为“incoming新增覆盖更多”。

## 同一checkpoint的branch干预核查（仅推理）

在5个重点scene上，将已训练Coverage模型的36D branch输入置零，保留全部权重及原no-op规则，不重新训练。该干预不是新的BASE训练对照，也不验证泛化策略。

- 大收益scene：完整branch平均U=0.672706m，置零后=0.010104m；outgoing从5/5的slot1变为3/3/3/13/13。直接branch输入确实改变了关键决策。
- 稳定受损scene `688d2ed8f2a6558e__0`：完整branch平均U=−0.041390m，置零后=+0.031060m。这里完整branch同样在5/5 seeds选择slot1，却导致损失。
- 最高oracle scene：完整branch平均U=+0.077691m，置零后=+0.224545m。

因此branch有明确的成功与失败案例；不能把“高headroom”或“移除slot1”当作普适规则。几何覆盖变化如何映射为冻结下游的实际relevance，仍是要解释的机制。

## swap/no-op 与真实组别

fold2的所选swap beneficial rate：BASE56.1%、Coverage56.6%；no-op率2%/1%。差距很小，巨大均值改善主要来自个别正确swap的**收益幅度**。全体beneficial rate59.9%/62.1%，no-op2.2%/1.2%；不是靠普遍增加abstention获得收益。

原protocol真实存在group/location/scenario_type。100 scenes对应100个不同group，不能估计组内稳定性。location层CI全部跨0。high_magnitude_speed有28 scenes：mean +0.019541m但median −0.001488m，受大收益scene影响，不能对整个类别下正收益结论。stationary_in_traffic（17 scenes）与starting_right_turn（5 scenes）有正向探索性子组信号；这是多组事后分析、小样本，需独立验证，不能据此制定在线gate。

## 下一步判断

**先深挖成功与失败scene的outgoing角色及下游响应，再判断是否设计gated selector；当前不支持直接按oracle headroom上线gate。**G1和J0依赖目标/下游真实误差，是离线诊断量，不能直接作为在线可用输入。任何后续gate都应基于已有、推理时可用的量，并在独立数据上验证，不应继续在Val100挑阈值证明提升。

本轮已完成所要求的9类分析。scene bootstrap固定这5个已训练seeds，未包含重新训练不确定性；当前面板已反复观察，结论仍是探索性。

原始数据：`recovery/rows.json`；直接配对表：`scene_seed_pairs.csv`。服务器保存位置：`/root/autodl-tmp/coverage_multiseed_v3_recovery_v1`；完整分析：`/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1`。
