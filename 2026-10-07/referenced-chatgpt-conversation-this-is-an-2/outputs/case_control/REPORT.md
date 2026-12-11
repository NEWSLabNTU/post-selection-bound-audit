# 1 case+5 matched controls：病例—对照结果

已严格执行三层离线比较；不训练模型、不拟合或验证gate。每scene使用5个固定seeds的BASE/COVERAGE原始记录，共60个实际决策。

## 六场景关键表

|对象 / scene|J0 (m)|G1 (m)|actions|BASE U均值|COVERAGE U均值|ΔU均值±SD (m)|B/C名次中位数|
|---|---:|---:|---:|---:|---:|---:|---:|
|CASE / 0473517ac5465df7__0|3.240|0.679|486|+0.006564|+0.672706|+0.666142±0.014358|87/13|
|C1 / 04fb968f062c5d8e__0|1.463|1.251|198|+0.079103|+0.077691|−0.001412±0.095532|103/103|
|C2 / a33b0f107ce65e8e__0|0.669|0.433|450|−0.000300|−0.000402|−0.000102±0.000160|278/318|
|C3 / 1111af92039254cb__0|0.784|0.332|1188|+0.121707|+0.001581|−0.120126±0.124326|72/208|
|C4 / 2d750fb5df5a5680__0|0.820|0.250|288|+0.007979|+0.007459|−0.000520±0.005748|83/75|
|C5 / 281050018a6a59c3__0|0.405|0.228|756|+0.095146|+0.062756|−0.032390±0.031007|20/30|

SD是跨seed样本标准差；名次按真实gain排序，包括no-op、tie共享competition rank。C1两arm各有1/5 no-op，其余均swap。case为5/5正；C1正/负/平=2/2/1、C2=1/3/1、C3=2/3/0、C4=4/1/0、C5=0/4/1。这里“未获益”按跨seed均值定义，不伪称controls每个seed均负。

匹配预定义为高G1（其余99 scenes上四分位≥0.088469m）、meanΔ≤0或abs(meanΔ)≤0.001m；11个合格候选中按log(J0,G1,actions)的IQR标准化欧氏距离选最近5个。**共同支持不足：case J0高于全部合格对照，5controls仅0.405–1.463m。**action数亦相差0.41–2.44倍；这里只能做最近可用的探索性对照，不能排除J0/规模/fold差异的混杂。

## Scene/action层：可兑现headroom的形状不同

case全部actions的gain中位数−0.006424m、90分位+0.006889m，只有25.9%为正；但移除slot1形成一整组高gain plateau。该slot对应27个incoming的gain均值+0.672596m、SD0.004307m；其他outgoing的最优gain最高仅+0.027323m。Coverage在5/5 seeds都选择slot1，BASE选slot3或13。因此这里成功主要是识别outgoing，incoming选择差异较小。

controls揭示不同失败形状：

- C1的G1更高，但Coverage仍在约第103名附近；最优outgoing为slot6，算法没有选到。其最优outgoing的incoming-gain SD=0.217147m，比case大，动作效用并非对incoming近乎不变。
- C2的高oracle集中于稀少动作：90分位gain仅+0.000598m，最佳outgoing的平均gain仅+0.023292m却有最大+0.433199m；两selector选中的动作位于排序后段。高oracle不等于高gain动作容易被发现。
- C3中Coverage由BASE较高gain选择转向近零gain，平均损失0.120126m。
- C4同样有outgoing驱动plateau：最优slot5跨incoming均值+0.242608m、SD0.002912m；Coverage却在5/5 seeds移除slot0，未兑现headroom。
- C5的可获益空间较分散，BASE在5/5 seeds都选slot4；Coverage有两次移至13/15，整体变差。

所以“oracle大”甚至“存在outgoing plateau”都不足以解释Coverage成功。gain plateau、oracle best outgoing/gap是离线标签，不得作为online gate输入。

![动作与真实gain排名](action_gain_rankings.png)

## Set-interaction层：大而持续的removal gap是本病例的突出可观测信号

|对象|最大distance removal loss (m)|最大六时刻平均loss (m)|同一selected最接近ego的时刻数 /6|Coverage所选swap平均removal loss (m)|所选coverage最大abs(z)|
|---|---:|---:|---:|---:|---:|
|CASE|16.299|13.995|6|13.995|20.511|
|C1|6.654|5.470|6|0|0.276|
|C2|0.843|0.320|3|0|2.240|
|C3|2.901|0.641|2|0|1.243|
|C4|3.672|2.948|6|2.948|3.761|
|C5|2.569|1.345|5|0|0.276|

z使用各fold原outer-train action分布的mean/std；未重新归一化。case的remove-distance-loss六维为9.965、12.558、14.548、15.736、16.299、14.864m，对应z约12.6–20.5；net-distance为相反方向的大值。BASE所选swap这些raw值均0。case两arm所选incoming的add-distance/add-reduction均0，故不是“incoming新增coverage更多”。突出差异集中在36D的d6–d17（removal loss与net distance），不是12个独立新信号。

C4也移除了一个持续最接近ego的selected agent，却没有增加真实gain；其removal gap较小且真正oracle最佳outgoing不同。C1也有6/6时刻的单agent几何dominance，因此单看持续性也不足以区分。

incoming/selected距离profile相似度、distance-reduction removal loss没有在六场景中呈现case独有的优势。profile RMS仅是既有六点ego-distance曲线相似度，不是2D轨迹重叠或碰撞；没有杜撰interaction类别或真实轨迹字段。

![36D所选swap差异](coverage_36d_contrasts.png)

## Gate候选与本轮边界

本病例提供的候选信号是**预测future中的selected agent覆盖唯一性：大removal-gap幅度及其跨时刻持续性**。这些可由已有online history/predicted future/set描述计算；无需把G1/J0/真实D接入gate。已有5seed病例重复表现说明该病例内行为稳定，不能替代更多独立病例。

目前只有1个正case，且baseline error无法充分匹配。不能拟合阈值、声称区分成立或报告gate收益；更不能据此直接激活“激进selector”。这一步的结论是得到可观测候选量，并明确它与真实下游relevance的对齐只在本病例成立；**gate验证尚未执行**。

全部原始决策、gain分布、36D raw/z值、候选池、匹配距离与SHA256见配套CSV/JSON和README。服务器离线分析输出：`/root/autodl-tmp/coverage_diagnostics_v1/case_control_v1/`；图和本报告包含在交付包中。
