# Removal fragility机制验证：未达到进入两阶段selector的判据

2026-10-07，严格执行J0优先匹配与完整100scenes统计。使用已有5seeds结果，不训练selector、不改模型、不增加feature。

## 第一部分：严格matched-control无法成立

将搜索从此前11个高G1候选扩大到其余全部99scenes，先匹配J0、再考虑G1/action-space。case J0=3.240335m；其他99scenes最大J0只有1.582238m（case的48.8%）。无论允许1.5×还是2×J0比例范围，都没有一个接近case的场景；严格1.5×范围内匹配数=0。

因此不能声称排除了“case异常困难”的解释。以下5个是J0最近的未获益/近零场景，**不是严格匹配的controls**；取消了旧高G1过滤以扩大范围，未将低G1伪称匹配。

|角色 / scene|J0 (m)|G1 (m)|actions|meanΔU (m)|
|---|---:|---:|---:|---:|
|CASE / 0473517ac5465df7__0|3.240|0.679|486|+0.666142|
|U1 / 0ed5345734405b1e__0|1.582|0.075|324|−0.035107|
|U2 / 04fb968f062c5d8e__0|1.463|1.251|198|−0.001412|
|U3 / 8647cf13e1ef514c__0|1.071|0.072|108|−0.063942|
|U4 / 6bb4efb0dceb5465__0|0.897|0.075|378|−0.067976|
|U5 / 2d750fb5df5a5680__0|0.820|0.250|288|−0.000520|

对应60个实际决策的outgoing removal loss、incoming added coverage、net coverage change与真实gain均已输出至`nearest_J0_selected_actions.csv`；六场景聚合对比见`nearest_J0_scene_comparison.csv`。不使用这5个不匹配的例子作机制确认。

## 第二部分：全100scenes的关联弱，控制后亦不稳定

主F=`max_o mean_t Gap(o,t)`，`Gap(o,t)=min_distance(S0 without o,t)−min_distance(S0,t)`；六个预测future时刻等权。ΔU按scene跨5seeds平均。

|统计 / 样本|估计|5000次scene-bootstrap95% CI|
|---|---:|---|
|Spearman / 全100|+0.0314|[−0.1616,+0.2186]|
|Partial Spearman / 控制rank(J0,G1,actions)|+0.0174|[−0.1862,+0.2100]|
|标准化rank-regression βF / 全100|+0.0179|[−0.1953,+0.2164]|
|Partial Spearman / 去case|−0.0197|[−0.2074,+0.1728]|
|标准化rank-regression βF / 去case|−0.0203|[−0.2181,+0.1806]|
|Partial Spearman / 加fold fixed effects|+0.0126|[−0.1880,+0.2094]|

rank-regression：`rank_z(ΔU)~1+rank_z(F)+rank_z(J0)+rank_z(G1)+rank_z(actions)`。β是标准化rank单位，不是m。所有bootstrap联合重抽scene，重新rank与回归，保持对应F/ΔU/controls配对。

主模型condition number=2.159、F rank VIF=1.103；HC3 normal CI同样跨0，未见明显rank deficiency。没有靠选替代定义挽救主假说：top3-mean-gap与max-horizon-gap控制相关分别−0.0098、+0.0207，CI亦跨0；去case与加fold的替代检验仍不支持稳定关系。

逐seed控制相关为−0.172、+0.207、−0.049、+0.139、+0.017；去case后−0.218、+0.175、−0.080、+0.104、−0.011。只有3/5、2/5同向为正；LOFO也仅3/5为正。不是跨随机性/折分稳定的信号。

![Fragility关联与控制统计](fragility_association.png)

## 高/低fragility分组：高组正均值仍由case驱动

主F的Q25=0.834752m，Q75=3.298127m；low≤Q25、high≥Q75。去case保留原门槛。

|样本|low组meanΔU|high组meanΔU|high−low (m)|差值95% CI|
|---|---:|---:|---:|---|
|全100：25/25scenes|−0.003136|+0.022504|+0.025640|[−0.015275,+0.089487]|
|去case：25/24scenes|−0.003136|−0.004314|−0.001178|[−0.020285,+0.018473]|

全100时高低两组scene win rate均48%；高组medianΔ≈0。高/低组协变量有差异（例如平均action数277/431），这些组均值是未调整的描述；不能把它当控制后的因果差异或gate性能。控制关系由上面的rank regression检验。

![高低组与去case敏感性](fragility_high_low.png)

## 机制解释与决定

**当前几何removal-gap代理未显示控制J0/G1/action-size后的稳定关联，不满足进入两阶段selector的判据。**这是“现有证据未支持该代理机制”，不等于证明outgoing importance不存在。

case之前的exact D核查表明：Coverage在5/5seeds主动移除slot1后获得大收益。它是识别正确outgoing的成功例，不能直接解释为“保护一个高removal-gap agent不被删除”。几何coverage损失不等于真实下游移除伤害；直接把高gap agent列为禁止删除，反而会挡住这个case的成功动作。

本轮到此结束机制检验，没有设计/训练“两阶段安全outgoing筛选→incoming ranking”，也没有用oracle G1/J0作online gate输入。严格匹配共同支持不足、rank控制只处理所设rank-linear关联、数据已反复观察、bootstrap固定已训练的5seeds，这些限制均保留。

可复现代码、6项数值/完整性测试、全100scene统计表及60个最近邻实际决策随包交付；服务器输出为`/root/autodl-tmp/coverage_diagnostics_v1/removal_fragility_v1/`。
