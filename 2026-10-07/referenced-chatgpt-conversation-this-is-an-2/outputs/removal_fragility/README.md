# Removal fragility：J0优先匹配 +100-scene控制统计

本轮严格执行机制验证，不追求更高ADE、不训练selector、不增加输入feature，不实现两阶段selector。

## 指标与对照口径

使用既有held-out184D中预测future的六点ego-distance，当前selected set为18个agents。定义：

```text
Gap(o,t)=min_distance(S0 without o,t)−min_distance(S0,t)
RemovalGap(o)=mean_t Gap(o,t)
主检验 F_max_mean_gap=max_o RemovalGap(o)
敏感性 F_top3_mean_gap=最大三个RemovalGap(o)的均值
敏感性 F_max_horizon_gap=max_{o,t} Gap(o,t)
```

这些是几何coverage loss代理，不是真实下游移除伤害；也不是三个独立新增feature。没有引入新预测或下游推理。已有case的真实成功是移除slot1，因此不能先验将“大gap”标记为“禁止删除”。

对照搜索扩大到完整面板的其余99scenes，取消上一轮高G1过滤，优先按`abs(log(J0/J0_case))`排序；G1与action-space的log-ratio联合距离仅作第二优先级。沿用未改善/近零定义：meanΔ≤0或abs(meanΔ)≤0.001m。

严格J0 caliper为multiplicative1.5×（J0_case/1.5≤J0_control≤J0_case×1.5）。caliper内不足5个时明确失败，不静默放宽。另报1.25/1.5/2/2.5/3/4×的支持范围与5个最近但不匹配的对照；它们不能用于声称排除了case难度。

## 全100scenes统计

目标ΔU先按scene跨固定5seeds平均。每scene等权，不将500个scene×seed当独立观测。

- Spearman：平均rank（tie共享平均名次）的Pearson相关。
- Rank-controlled regression：对F、ΔU、J0、G1、actions取平均rank并标准化为均值0/std1，OLS `rank_z(ΔU)~1+rank_z(F)+rank_z(J0)+rank_z(G1)+rank_z(actions)`。报告F的标准化rank系数、HC3 robust SE/近似normal CI、condition number、F的rank VIF与最大leverage。遇rank-deficient设计显式报错。
- Partial Spearman：rank_z(F)与rank_z(ΔU)分别回归同一rank controls，相关其残差。系数和相关都只是统计关联，非因果。
- CI：5000次scene-level paired bootstrap，seed20261027；联合抽F/ΔU/controls，每次重新rank/标准化/回归。CI反映该面板scene uncertainty，固定已有5seeds，不含重新训练不确定性。
- 稳健性：主结果/去case/额外fold fixed effects；每seed单独检查，leave-one-fold-out检查。不重新训练任何模型。
- 高/低fragility：F≤全100的Q25、F≥Q75，tie全部保留；报两组ΔU、median、win、bootstrap CI与high−low；附J0/G1/action平均值。去case时保留原quartile门槛。组均值为未调整的描述，控制关联由前述regression/partial correlation检验；不把分组差异当因果或gate收益。

进入下一阶段的操作判据事前固定为：**主F的partial Spearman在全100与去case两者CI均不跨0且同向；两者各≥4/5seed同向、5/5LOFO同向。**不以敏感性定义中最显著者替代主检验。该判据只决定是否有足够关联线索；即使通过也不证明“哪些agent不能删”。

## 结果文件

`REPORT.md`为填好的结论。`scene_fragility.csv`含全部100scene代理指标、J0/G1/action数、逐seedΔ及实际所选coverage变化；`selected_actions_all100.csv`为1000条原始决策对应gap/added/net分量。

`matching_summary.json`、`J0_priority_pool_all99.csv`、`J0_caliper_sensitivity.csv`记录严格匹配结果和完整范围；`strict_matched_controls.csv`为空表即表示零个严格匹配；`nearest_J0_unmatched_controls.csv`、`nearest_J0_scene_comparison.csv`、`nearest_J0_selected_actions.csv`是最近5个**不匹配**对照的完整比较，包含60个实际gain/coverage变化决策。

`association_statistics.csv`、`rank_regression_diagnostics.csv`、`seed_fold_stability.csv`、`high_low_fragility.csv`为统计输出；`summary.json`给出主判据结果；`provenance.json`含脚本/缓存/原始数据SHA256。两个PNG分别显示原始/控制/稳健关联和高低组比较。

G1/J0/D/U/真实动作rank只用于匹配或分析，禁止将它们作为未来online gate输入；本轮只构造已有预测距离的离线摘要，没有改selector。

## 直接复现

服务器分析和六项数值/完整性测试：

```bash
cd /root/autodl-tmp/coverage_diagnostics_v1
/root/autodl-tmp/envs/confirmation/bin/python test_fragility.py
/root/autodl-tmp/envs/confirmation/bin/python analyze_removal_fragility.py
```

只需NumPy；原训练runtime已经满足。真实输出保存在`/root/autodl-tmp/coverage_diagnostics_v1/removal_fragility_v1/`。

在有matplotlib的机器上绘图：

```bash
python plot_fragility.py --dir /path/to/removal_fragility_v1
```

统计参考：[SciPy Spearman](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html)、[statsmodels关于rank deficiency与multicollinearity的说明](https://www.statsmodels.org/v0.13.5/pitfalls.html)。代码不用SciPy或statsmodels，也不依赖其默认渐近p-value；以显式scene bootstrap为主。
