# Coverage 离线诊断

数据状态：scene_paired。
平均 paired ΔU=+0.006870 m；fold2 平均 ΔU=+0.039385 m；
去掉 fold2 后 ΔU=-0.001258 m。
fold2 的净贡献为总净收益的 114.6%（超过 100% 表示其余 folds 合计抵消收益）。
当前样本的正均值依赖 fold2；这尚不能判定依赖该 fold 内少数 scene。

|估计量|ΔU (m)|scene bootstrap 95% CI|
|---|---:|---|
|mean|+0.006870|[-0.004369, +0.023633]|
|median|-0.000020|[-0.001308, +0.002683]|
|trim_10|+0.000919|[-0.003066, +0.004571]|
|trim_20|+0.001052|[-0.001633, +0.003653]|
|winsor_10|+0.000229|[-0.005256, +0.006880]|
|winsor_20|+0.001133|[-0.002645, +0.004686]|

trim/winsor 每尾 10%/20%；bootstrap 内重新计算截尾边界。top-k 删除集固定，CI 仅描述剩余场景，不能用于选择 k 后的显著性宣称。

fold2 与其他 folds 的缓存差异（每个 scene 等权）：

|指标|fold 均值|其他均值|
|---|---:|---:|
|baseline_ADE_J0|0.573736|0.433083|
|oracle_G1|0.179372|0.081022|
|action_space_size|414.000000|316.800000|
|all_action_beneficial_rate_eps|0.485559|0.483279|

fold2 的 oracle_G1 中位数 0.049897 m；其他 folds 0.051869 m。
前三个 oracle 场景占该 fold oracle 总量 63.3%。这是 headroom 集中度，不能替代 ΔU 集中度。
优先核查场景：04fb968f062c5d8e__0、0473517ac5465df7__0、039381c771f1590a__0（按 oracle 排序，不是按 Coverage 收益排序）。
真实 group 字段有 100 个不同值；单场景 group 无法估计组内稳定性。

缺失项：无核心结果缺失。

结论模板：
1. 总均值 [ ]、去掉 fold2 [ ]；top-1/3/5/10 删除后 [ ]；10%/20% trim [ ]、winsor [ ]。判为 [依赖 fold2 / 依赖少数 scene / 对这些删除稳健]，CI [跨零/不跨零]。
2. fold2 内 top positive/negative scenes [ ]；跨 seed 方差与正向次数 [ ]；按真实 group/category 的贡献 [ ]。
3. fold2 的 J0/G1/action-space [ ]，Coverage 相对 BASE 的 no-op/beneficial rate [ ]；现有 coverage 分量差异 [ ]。这些是描述关联，机制仍需逐场景选择记录支持。
4. fold2 教会我们 [高 headroom / 特定场景组成 / 更少有害 swap / 更好利用 coverage]，仅填写数据支持的内容；不增加 feature，不据探索性分析宣称因果。

scene bootstrap 固定已训练的 5 seeds；不包含重新训练不确定性。同 group scene 可能相关，另报 group cluster bootstrap；本轮仍是已观察 Val100 的探索性诊断。
