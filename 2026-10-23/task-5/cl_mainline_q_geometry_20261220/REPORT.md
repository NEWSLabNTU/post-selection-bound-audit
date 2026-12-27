# 轨迹选择审计复核　同一校准下的改善份额与两臂直接分歧

Tier 1 - 若结论有误会改变稿件解释，可用下列汇总与算式复核。
Action: none

**结论**　我接受对跨域表述的纠正。两域里原 N6 在 S 大位移组内收益都最高，改变符号的是删掉组外动作的效果。建议把跨架构描述放在 AutoBot 个案之前。第一张表仍给登记的绝对配对差及区间。第二张先给 S 和 N6 直接比较的正反向贡献，再给两臂相对共同校准的改善份额。它们回答两个不同的问题。论文按审计型定位，保持 DenseTNT 首读原范围。[C08][C09][C29][C37]

**直接可用于讨论的结果**

- 现有三格的九个种子行，相对共同校准，S 的改善份额均高于 N6。AutoBot WOMD 07 的 S 仍少改善 0.070 mm，说明这个份额无法单独给策略排序。两格 AutoBot 在 S 出手窗内，两臂对校准的绝对 ADE 改变量合计非常接近。留出差 0.180 mm，WOMD 差 0.064 mm。两域的余额都掩盖了种子间的抵消。[C01] 第 12–36、76–84 行。
- 超出 N6 的部分，AutoBot WOMD 朝两个方向的贡献合计 54.430 mm，Wayformer WOMD 是 11.236 mm，净增却分别是 1.209 和 1.445 mm。若只拿这两臂已有输出逐窗事后择优，较固定使用 S 还可多得 26.611 与 4.895 mm。可事后选择的余量与实际策略差异在这两个模型上排序相反。这是两个点估计的描述，没有检验跨架构差异。[C01][C15][C17][C19]
- 仅用输出能给拟议对照与原 S 之间的最大收益差。更有价值的是反向使用这个界。在相同支持和权重上，若开发集逐帧等长径向对照与 S 的平均距离至多 1.25 mm，该对照相对 N6 至少可保留原 W2 的一半。距离尚未实测，结论是条件式。[C51][C52]

![两臂改善份额差和直接配对贡献](paired.png)

图左标种子，右为等权合并。均为三秒首选 ADE。正负贡献是全体分母上的量，图中没有置信区间。[C01][C03][C04]

## 1　三种分母，三个问题

令 $J$ 为 ADE，$C$ 为本格共同校准，留出取 C-med，WOMD 取 C-eval。$X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$D=X-Y$。改善为正，单位 mm。以下的 $E$ 表示原窗口权重和通过种子的等权平均。各臂原有弃权逻辑保留，$D$ 在 S 弃权时仍可能非零。先在每个种子每个窗取正部或绝对值，再聚合。[C11][C13][C14][C15][C17][C19][C28][C31]

对任意一个增量 $Z$，定义

$$
V_Z=E Z,\quad L_Z=E|Z|,\quad h_Z=E[(-Z)_+],\quad
Q_Z=\frac{E Z_+}{L_Z}=\frac{V_Z+h_Z}{V_Z+2h_Z},\quad b_Z=2Q_Z-1.
$$

改善份额写成大写 $Q$，避免与原表中名为 q_mm 的有量纲分量混淆。$L=0$ 不定义份额。$Q$ 是按绝对改变量加权的正收益份额。把它解释成改善的窗口比例、预测正确概率或场景命中率都不成立。对 $L>0$，允许回退的事后择优相对其回退基线有 $Q=1$。对以条件对称中心为基线的固定事前规则，总体 $Q\le 1/2$。若另换基准或两项动作相互比较，须另证条件。样本份额不直接证明总体条件分布。[C05][C31][C33]

### 1.1　相对共同校准，各自改善了多少

| 评估格 | $V_S$ | $V_N$ | $L_S$ | $L_N$ | $Q_S$ | $Q_N$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 2.530 | 36.107 | 38.830 | 58.76% | 53.26% | −0.327 | +4.121 |
| AutoBot WOMD | 16.615 | 15.406 | 53.374 | 54.187 | 65.56% | 64.22% | −0.242 | +1.451 |
| Wayformer WOMD | 2.033 | 0.588 | 12.173 | 7.769 | 58.35% | 53.78% | +0.534 | +0.911 |

上述表采用先汇总 $V,h$ 再求比的口径，恰与合并 W2 对账。若先算每颗份额再等权平均，会得到另一个量。以留出为例，N6 后一口径为 53.38%。两项对称分账为 $A_L=(L_S-L_N)(b_S+b_N)/2$ 和 $A_b=(b_S-b_N)(L_S+L_N)/2$，和为 W2。它们等价于原有正负部的另一种展示。不得把净比例项写成信息的因果效应。[C01] 第 12–36 行。[C02][C05][C14][C15][C19]

| 逐颗 $Q_S-Q_N$，百分点 | 06 | 07 | 08 |
|---|---:|---:|---:|
| AutoBot nuPlan 留出 | +6.690 | +7.297 | +2.078 |
| AutoBot WOMD | +2.561 | +0.909 | +0.819 |
| Wayformer WOMD | +3.645 | +3.816 | +5.904 |

九行同号值得披露，但同一模型训练颗共享测试场景，两架构的 WOMD 场景也有重叠，不能当作九次独立成功。AutoBot WOMD 07 的改变量项为 −0.953，净比例项为 +0.884，合成 −0.070。包含基准的差还可能受基准选择影响。[C01][C15][C17][C19]

**一个反例。** 两个等权场景的 S 损失为 (3,7)，N6 为 (5,6)。共同校准由 (4,9) 换成 (8,5)，两种校准均值相同。两臂实际损失、相对校准的平均收益与 W2 一字不动。$Q_S$ 却从 100% 变为 71.43%，$Q_N$ 始终为 75%。净比例项从 +0.875 变为 −0.196 mm。这是重选记账原点的例子，不涉及重拟合策略。[C01] 第 137–139 行。

### 1.2　直接比较 S 和 N6，能把事后与实得放在同一把尺上

建议正文先给直接配对的量。$L_D=E|X-Y|$，$Q_D=E[D_+]/L_D$。因为同一窗的两项共用校准，固定两臂输出后，这里共同原点已完全抵消。$Q_D$ 高于一半与 W2 为正等价。它增加的是比较尺度，不是第二次方向检验。[C01][C31][C34]

| 评估格 | S 胜出的正贡献 | N6 胜出的正贡献 | $L_D$ | $Q_D$ | W2 | 原带 mm |
|---|---:|---:|---:|---:|---:|---|
| AutoBot nuPlan 留出 | 20.112 | 16.318 | 36.429 | 55.21% | +3.794 | 日 [1.981,5.607]，聚类 [1.755,5.833] |
| AutoBot WOMD | 27.819 | 26.611 | 54.430 | 51.11% | +1.209 | [−0.573,3.070]，另一带 [−0.986,3.466] |
| Wayformer WOMD | 6.340 | 4.895 | 11.236 | 56.43% | +1.445 | [0.829,2.086] |

保留原登记判读。留出两条名义带均高于零且包含操作参照 3.185 mm。AutoBot WOMD 方向未定，两带上端均低于 3.789 mm。Wayformer WOMD 区间为正，上端低于 2.702 mm。这里的带只属于 W2。新增量是描述性重算，未增加置信度。所有差额用未舍入值计算。[C05][C13][C15][C17][C19][C37]

**为什么值得两张表。** 两窗等权，令 $X=(4,-2)$，$Y=(3,-2)$，另一个世界把 $Y$ 对调为 $(-2,3)$。两臂各自的 $L,Q$ 和 W2 完全相同，$L_D$ 却从 0.5 变成 5.5，$Q_D$ 从 100% 变成 54.55%。两张边际表不会告诉我们两条策略是否在同一批窗上赚亏。现有四项配对分量已经保留了这个有用差异。[C01] 第 98–100 行。[C31][C34]


### 1.3　一个不用重访真值的事后对照

在每个窗口只允许从两臂**已经实际给出的输出**中择一。两臂都保留各自的门、回退和步长。取公平硬币选臂、固定用 S、知道未来后选较好的输出，三者相对共同校准的平均收益分别是

$$
V_{\rm mix}=\tfrac12(V_S+V_N),\qquad V_S,\qquad
U_{SN}=E\max(X,Y)=V_{\rm mix}+\tfrac12L_D .
$$

于是 $U_{SN}-V_S=E[(-D)_+]$。固定 S 相对公平随机选臂的优势，占事后择优相对同一随机规则优势的比例正好是 $W2/L_D=2Q_D-1$。对照不需要两种策略的成本相同才在损失上成立，但不能从中推出同成本部署效率。[C01] 第 123–136 行。

| 评估格 | 固定 S | 公平随机选臂 | 事后择 S 或 N6 | 比固定 S 多得 | 再允许回到 C 时的事后值 | $2Q_D-1$ |
|---|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 4.427 | 22.641 | 16.318 | 30.263 | 10.42% |
| AutoBot WOMD | 16.615 | 16.010 | 43.225 | 26.611 | 50.854 | 2.22% |
| Wayformer WOMD | 2.033 | 1.310 | 6.928 | 4.895 | 8.708 | 12.86% |

三选一可由原表算得 $U_{CSN}=E\max(0,X,Y)=V_N+h_N+p_{\rm old}$。它比二选一多出的恰是两臂同时受损时，回到 C 所避免的较小损失。注意原表 R 比较的是 S 与逐窗较好的 C、N6，参照不同。这两个事后量也都不同于替换菜单 H。不能把它们的余量归给可识别的场景，不能把 $2Q_D-1$ 称为最优选择能力的兑现率。[C01][C31][C33][C34]

我认为这比写“事后策略的份额必为满分”更有内容。AutoBot WOMD 在 S 与 N6 之间逐窗改选的余量很大，但固定选择 S 的增量方向尚未确立。Wayformer 的逐窗改选余量小得多，固定 S 的净增反而有正区间。这是同一批已给出的预测上做的比较，不能证明两个架构在总体上存在显著差异。[C01][C05][C17][C19]

### 1.4　把 S 弃权处的两臂都置零，会怎样

记 $A$ 为 S 实际出手，$D_A=E[AD]$，$T_{\rm off}=E[(1-A)|D|]$。S 弃权时 $X=0$。由此 $E[AY]=V_S-D_A$，$E[A|Y|]=L_N-T_{\rm off}$。这保留了 N6 原门，不是强制 N6 每窗出手。[C14][C16][C28][C35]

| 对全体的贡献 | $L_S$ | $L_{N,A}$ | $Q_S$ | $Q_{N,A}$ | $D_A$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 留出 | 36.107 | 35.927 | 58.76% | 53.98% | 3.465 | 0.023 | 3.442 |
| WOMD | 53.374 | 53.309 | 65.56% | 64.51% | 1.141 | 0.019 | 1.121 |

**有意思的是两域的合并绝对改变量都已近乎配平。** 逐颗看，留出两臂差依次为 +4.722、−8.287、+4.105 mm，WOMD 为 −1.157、−2.771、+4.122 mm。所以不能解释为每颗、每窗都已经配平。两域六行仍全部有 $Q_S>Q_{N,A}$。这些量只说明损益如何相抵，不能证明物理位移、出手次数或方向相同。AutoBot WOMD 按原规则仍须写“出手场景的超出修正净贡献尚未确立为正”。[C01] 第 76–84 行。[C05][C16][C18][C26][C27]

## 2　更正跨域表述，定位到哪一批窗

**上一轮的“反转”应限定在截断操作。** 对每颗，$G$ 为 S 出手且相对 C 的输出位移严格超过该颗出手窗第 80 百分位，$R_0=A\setminus G$，$O=A^c$。只保留 G 内原 N6 的改变量为 $-E[1_{R_0}Y]-E[1_O Y]$。它不能单独说明大位移对收益的排序方向反转。[C20][C21][C25][C26]

留出大组的原权重可精确恢复。原程序中的 pi 是组内权重与出手权重之比，故逐颗取 $P_w(G)=\mathrm{pi}\cdot P_w(A)$，第二项取 action_rates 的 day_equal_rate。权重依次是车日等权、该车日内录制等权、该录制内窗口等权。分点本身按原脚本未加权取。WOMD 每颗用实际组数除以 5,858，三颗大组为 846、747、703 个场景。[C11][C12][C18][C20] 第 35–41 行。[C21] 第 65–79 行。[C22] 第 104–123 行。[C23] 第 233–251 行。[C24][C25]

表中组内均值为三颗先分别给每个种子与窗原权重、再合计组贡献除以合计组权重。它是原权重条件均值，不能换成组内重新给录制和车日等权。与三颗各自条件均值再算术平均也有区别，后者另见复算。标为 S 其余出手的一组含最低到第八十分位，不能直接叫中等误差或中速窗。[C01] 第 37–67 行。[C20][C26]

| AutoBot | 组别 | 原权重占比 | S 组内收益 | N6 组内收益 | 组内 W2 | 对全体 W2 的贡献 |
|---|---|---:|---:|---:|---:|---:|
| 留出 | 大位移 | 11.43% | 41.678 | 29.542 | 12.135 | +1.387 |
| 留出 | 其余出手 | 45.85% | 3.403 | −1.129 | 4.532 | +2.078 |
| 留出 | S 弃权 | 42.72% | 0 | −0.770 | 0.770 | +0.329 |
| WOMD | 大位移 | 13.06% | 88.401 | 75.006 | 13.395 | +1.750 |
| WOMD | 其余出手 | 52.24% | 9.697 | 10.864 | −1.166 | −0.609 |
| WOMD | S 弃权 | 34.70% | 0 | −0.196 | 0.196 | +0.068 |

两域每颗都是大位移组的 N6 组内均值最高。只保留该组对 N6 的效果在留出为 +0.847，在 WOMD 为 −5.607。这里 S 与 N6 的组内均值都把本组内 N6 的弃权保留在分母中。留出 08 的其余出手组 N6 仍有 +0.030 mm，不能说三颗都亏。[C01][C05]

### 2.1　差别是否主要来自 N6

留出减 WOMD 的 W2 差为 **+2.586 mm**，由大组 −0.363、其余出手 **+2.687**、弃权 +0.261 组成。只看其余出手，S 的全体贡献低了 3.505，N6 低了 6.193。该块是两臂同时下降，N6 下降更多。对称拆分组质量与条件均值变化，合计 +2.687 中有 −0.107 来自权重变化，+2.795 来自组内差值变化。后一项又分成 S 的 −3.087 和减去 N6 的 +5.882。各项独立四舍五入。[C01] 第 68–75 行。

跨域没有将同一批窗口随机分配，数据和权重、拟合、菜单、分点都可能不同。前述分解定位到了描述性差额，无法单独把差额归于 N6 的设计缺陷。即使 S 位移只是速度代理，也可能出现上述结果。开发集已有最高四个速度十分位的 N6 贡献约 3.996 mm，原总量约 5.118 mm。要写菜单位移有超出速度的择窗价值，至少要固定 N6 的拟议动作和资格，再在同折、同速度层配平原加权配额，比较位移排序与同信息残差模长或组内随机排序的净差。仅比较全体速度排序可能还混入层内差异。若稿件只描述上表，暂不增加这一实验。[C50][C51][C52]

留出和 WOMD 原位移表的超比例量仍按各自登记。这里不把大组每窗收益较高写成“每毫米必然更有价值”。留出原 S 对 C 的超比例量日带排零而聚类带含零，原双带判断保持。[C05][C12][C20][C26][C27]


## 3　改善份额能否量出信息

我同意把 $L,Q$ 放到跨模型解释的前排。它们能从已有正负部统一派生，对于主表所用的每个共同校准便于比较。**但要保留位移 $M$，尤其不能让 $Q$ 单独承担关于信息或几何的结论。**

### 3.1　两种效率分开讨论

在输出位移 $M=E\rho(a)>0$ 时，令 $u=L/M$。每窗反三角不等式保证 $0\le u\le1$。所以

$$
\eta=V/M=(2Q-1)u,\qquad
\eta_S/\eta_N=(b_S/b_N)\,u_S/u_N .
$$

留出 S 的 $u_S=0.786696$，AutoBot WOMD 为 0.785165。两域相对差约千分之二，合并 S 位移效率差异几乎全随净比例变化。留出 $b_S/b_N=2.6884$，乘 $u_S$ 后得到 2.11495，这是用 $u_N\le1$ 得到的**下界**。真实比值还要除以未知的 $u_N$。不应从下界倒推真正效率差异的来源。WOMD 同法下界为 0.860，不能定效率赢家。Wayformer 缺原位移，不外推。[C01][C05][C06]

同意随机保留与配平频率应作为现有数据的变换。对 $V_S,V_N,M_S,M_N>0$ 及 $0<t\le1$，存在 $tV_S>V_N,\ tM_S<M_N$，恰需 **$V_S>V_N$ 且 $\eta_S>\eta_N$**。若 S 收益只有 1、位移 1，N6 收益 2、位移 4，S 效率更高却不能靠少出手赢过 N6。原留出三颗均满足第一个条件，逐颗等价的简写在那里成立。一个共同的 t 还需多个可行区间相交。原共同例子可作直观说明，宜移附录。频率配平后的条件均值差仍涉及不同窗口。[C01] 第 145–147 行。[C05][C06]

### 3.2　为什么同样的改善份额可以对应相差很大的不对称程度

取 $P_I$ 为给定事前信息的残差分布，$P_I^-$ 为其镜像。把策略使用的独立随机数纳入信息，给定信息后动作固定。对条件对称部分，固定动作平均收益非正。对其余部分，每次至多赚取动作位移。由此得到总体上界

$$
V\le E\big[\rho(a)\,\mathrm{TV}(P_I,P_I^-)\big].
$$

证明用两分布的共同子测度，其关于反号对称，剩余质量正好是总变差距离。除以 $M$ 得到的是位移加权的不对称程度下界。对 ADE 可逐帧用同一证明，再以帧位移加权。此界不能由观测的反号事后比代入，也不能把样本效率直接当成总体分布距离的置信下限。这是沿用上轮外审共同部分论证后的推导。[C05][C07] 第 733–743 行。

一个专门检验 $Q$ 的反例。取两帧一维，固定动作 $(-d,-d)$，残差 $(d,d)$ 与 $(-d,-d)$ 的概率为 $0.6/d$、$0.4/d$，剩余概率均分给 $(d,-d)$ 和 $(-d,d)$，其中 $d\ge1$。前两类分别得 $d,-d$，后两类逐帧抵消后收益为零。每个世界都满足 $V=0.2,L=1,Q=60\%$。但 $M=d$，效率与总变差距离都等于 $0.2/d$，可任意小。可把两帧重复十五次得到三十帧的例子。这个构造不拟合交通样本。[C01] 第 140–142 行。

因此 $Q$ 能讲清损益平衡，不能量出信息有多少。原生或校准输出分别是哪一个对称中心必须写明。非识别构造继续保留。共同历史经额外前向可以产生原特征没有直接提供的决策输入；是否有超出可部署修正的价值，仍要做相应的同信息比较。[C05][C08]

## 4　DenseTNT 首读不变，如何兑现两条预测

以本轮用户提供的两条读前预测为准。两项主观概率均为 0.7，第二项附带 W2 为正的条件。我没有把本机较早台账快照当作今天 19:27 的时间戳，也不以此次复算改动预测口径。建议主看原合同允许的联合行，同时列每颗和实际通过数。若原台账明确为逐颗事件，应照原文计，不能见结果后更换。[C09][C29][C30][C32]

1. **两个改善份额均在 50%–70% 之间。** 对每臂 $L>0$，等价于 $V\ge0$ 且 $h\ge0.75V$。下端检验净收益方向，上端检验有无足量反向损失。若 $L=0$，份额缺失，不能填入 50%。[C01][C02]
2. **若 W2 为正，净比例项至少占一半。** 对 $L_S,L_N>0$，无需除以小 W2。直接检验 $V_SL_N^2\ge V_NL_S^2$，因为 $A_b-A_L=V_SL_N/L_S-V_NL_S/L_N$。当 $V_S>V_N\ge0$ 且 $L_S\le L_N$，此项必成立。若 $V_S>0>V_N$ 也必成立。最有辨识力的是两臂为正且 $L_S>L_N$ 的情形。若 W2 非正，按条件不触发。联合行出现较大变化时，保留逐颗的抵消情况。[C01][C02]

历史三格的联合点值都满足两个条件。AutoBot 两格在第二项的自动成立区，Wayformer 才是上述需要辨别的情形。不能把这三格当成事先预测的独立验证，或把预测二和 W2 的方向算作两份独立成果。[C01] 第 85–97 行。

**逐列核对后的最短做法。** 取原主表相同成员的 W1、W4、W2。按 $L_S=W1+2h_S$、$L_N=W4+2h_N$ 和 $L_D=2(p_{\rm old}+q_{\rm old})-W2$ 计算。原补表 p_mm、q_mm 均是以 mm 计的成分。尤其注意，原代码 paper24 里的 N6_abs_mm 按 $2(p_{\rm old}+q_{\rm old})-W2$ 生成，实际是 **S 相对 N6** 的绝对改变量 $L_D$，不能拿来当 N6 相对 C 的 $L_N$。同理 N6_positive_mm 为 $E[D_+]$。这在导出后的论文制表说明里明确即可。[C29] 第 7 项。[C30] 第 6–14 行。[C31][C32][C33][C34] 第 7–29 行。

我核了逐窗量进入 T1 汇总的代码、按门合并、制表和最终投影。补表若缺或未获准提取，对应派生项留空。主表按原规则交付，保留原通过种子和区间。**不改首读、不增加列、不要求额外真值，不将新分析变成开跑条件。** MTR 和 NDPNet 等其余模型仅在有同义字段和合格输出来时纳入，这次未核准其生产链。[C29][C30][C31][C32][C33][C34][C35][C36][C37]


## 5　开发集先看动作距离，有些问题可以直接得到界

### 5.1　先决定要回答的差值

对两个在同一支持上定义的动作 $a,a'$，记 $\rho$ 为逐帧欧氏距离的平均。两臂在 A 外相同，则

$$
|V(a)-V(a')|\le C(a,a')=E[1_A\rho(a-a')].
$$

界来自反三角不等式。在不约束未来轨迹的情形，令每窗未来恰落在其中一臂上便能取到任一端点。界小可以排除大的净差；界大不能证明有用。把它叫作收益差上界比叫容量更准确，避免与事后菜单空间混淆。

**可以在不接新真值前回答一部分问题。** 开发集 CL259 的 $W2=2.501494$ mm。只要逐帧同长径向对照 $f$ 的距离界 $C_f$ 可按同一基底和支持得到，就有
$V_f-V_N\in[W2-C_f,W2+C_f]$。若 $C_f\le1.25$ mm，$V_f-V_N\ge1.251494$ mm，超过该样本原 W2 的一半。这里的 1.25 只沿用讨论中的关心量级，精确半值约为 1.250747。它既非登记 Δ，也不替代等效检验。若换支持、回退或配额，要重做同口径的锚点，不能沿用这个差。[C51][C52]

### 5.2　横向符号、横向成本和径向差可以联合约束

固定实际 S 门和逐帧步长。令 $s=\ell+b$，其中 $\ell$ 是向预测残差轴的投影，$b$ 垂直于它。反射动作 $s^R=\ell-b$。$f$ 在原长度下指向负预测残差。记 $\theta$ 为 $s$ 与该径向的夹角。所有界在原全体分母上求，先逐帧算几何再平均。[C05][C07]

- $B=E[1_A\rho(b)]$。比较 S 与反射本身的收益差要用 $2B$。比较其半差 $T=(V_s-V_{s^R})/2$ 或 S 与去横向投影的差才用 $B$。
- $C_f=E[1_A\rho(s-f)]$。单帧距离为 $2d\sin(\theta/2)$，$d$ 为 S 当帧步长。
- $U=E[1_A\rho(\ell-f)]$。单帧距离为 $d(1-\cos\theta)$。对应的横向距离是 $d\sin\theta$。

令 $K=V_\ell-(V_s+V_{s^R})/2\ge0$。一个可额外利用的约束为

$$
|T|+K\le B,\qquad
\left|(V_s-V_f)-(T-K)\right|\le U .
$$

第一式因为 $K+|T|=V_\ell-\min(V_s,V_{s^R})$，两个端点距投影都只有 $B$ 的平均距离。第二式因为 $T-K=V_s-V_\ell$。**如果将来 S 胜过逐帧同长径向的数值超过 $U$，便能断定横向符号的净价值在这个样本上足以抵偿横向损失。** 只看一个正差没有这个保证。反过来，若横向上界很小，径向上界仍可很大，例如动作恰好沿反方向。不能仅因反射无法拉开就删掉径向问题。27,225 个二维合成组合核对成立，证明如上。[C01] 第 143–144 行。[C02]

当预测向量恰为零时，各对照保留原 S 当帧动作，相互差为零。若把小向量也判为不可用，须提前按量纲和数值分辨率定规则，不能看收益选阈值。令 $M_\epsilon$ 为这些帧原 S 步长对全体的贡献。只在这些帧改变方向且不伸长，任何一个对照相对 S 的差值偏移至多 $2M_\epsilon$。先看这项上限，再决定是否需要设额外阈值。旋转的是评估残差，反射用的是事前预测轴。前者的事后比例不能给出后者的上限。[C05][C07]

### 5.3　对实验顺序的意见

1. 维持 DenseTNT 主线和留出关闭。把本报告的直接配对和共同校准两张表用已有汇总离线生成即可。[C09][C29][C37]
2. 若获准做开发集新用途，先核 CL259 旧表可用性。代码保存了每臂总收益和出手位，旧汇总只见胜率等，不足以恢复收益正负金额。以前生成的逐窗收益属于含真值信息的派生量，仍须保留用途边界。可优先做双方同时出手、仅 S、仅 N6 的贡献。当前没有打开这些文件。[C09][C53] 第 532–536、645–656 行。[C54]
3. 若能恢复原动作、同折预测残差与合法支持，再算 $B,C_f,U$。仅有收益和出手位无法生成这三个界。重建时如需标签或重新拟合，明确更改成本口径。若只问能否保留原增量的一半且界已回答，就停止这一问题。若仍要区分符号、代价或真实方向，才考虑原开发集同次评分例外。正式留出不重开。[C05][C09][C52][C53]
4. 只有要主张菜单提供额外择窗信息时，再加入同速度层、同配额的廉价对照。该问题不能由反射或 $Q$ 替代。没有把它列为全模型准入条件。[C05][C50]

## 6　执行衔接

**MTR WOMD。** 本机复核三颗的三份预测和三份配对回执，均见 CLOSED，父子退出均为 0。最后一段于台北时间 19:25:04 完成。36,854 是每颗原名单行数。训练校正已验收，未据此推定等量有效拟合样本。19:25:37 扣除 K6 未体现部分后净余约 24.71 GiB，GPU0 可用 32,132 MiB。训练校正的 8 GiB 承诺随任务交还，无须继续单扣。资源仅指观察时点。[C01] 第 104–117 行。[C38][C40][C41][C42][C43][C44][C45][C47][C48][C49]

06 三个选例固定首次有效候选分岔后，峰值分别从 538.647、25.188、353.660 mm 降到 0.041、0.042、0.061 mm。这支持这些样本有后续放大，不能推出所有超线同因，也不能补齐 07 原末态。正式科学读取的限制独立保留。原 08 F 已全量回读，C 在所核交付中有启动证据，未据此判断此刻进度。[C01] 第 118–121 行。[C37][C38][C39][C46]

**Wayformer nuPlan。** 本报告讨论的是开发集拟合与主线的关系，不作为签发依据。两次替身 CUDA 交接物逐字节一致，对 CPU 的第二节 56 项一致，第四节权重最大差约 0.0000973，替身分组未变。不能称为 CPU 与 GPU 全数值等同，也不能用真实标签双跑。B 包三颗各 2,915 个 dev 窗，仅 P_diff 切换设备。一次性合并裁定、分颗核验顺序、保留桌面保管和服务器执行的分工合理。主线另行对最终派生字节与接线作独审。第 13 项、142 前向和留出不在本次范围。部署、发令和实际读取不由本报告执行。[C55][C56][C57][C58][C59][C60][C61][C62][C63][C64][C65][C66][C67]

## 7　核查说明

本次为 Tier 1 结果解释。按 research-core、research-analysis 顺序使用，技能摘要同现行本机版本。[C10] 论文方向参见 12 月 11 日裁定，开发集新用途边界参见旧台账。未改动任何实验或共享台账。[C08][C09]

- **原结果与复算。** 使用本机留出 R1 与 Q6、AutoBot WOMD 原读和补表、Wayformer 已交汇总，核成员、单位、原支持和四项配对分量。没有把同一批数据的多种写法算成相互独立的证据。此前初稿已被上一轮 r2 取代，本轮沿用其有效版的结论边界。[C01][C02][C05][C06][C11][C12][C13][C14][C15][C16][C17][C18][C19]
- **实现与状态。** 核了分组脚本和 DenseTNT 候选主表、补表的生产和消费位置，原报告和本机行政证据按上节范围核查。未登入服务器、未打开逐窗结果件、标签、私表或模型封存，未另起付费咨询。对上轮外审只复核相关推导。对用户本轮预测以贴文为依据，未独立证明最新台账的外部时间。[C07][C20][C21][C22][C23][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38]
- **复现。** 本地 CPython 3.9.13，数值复算用标准库，无抽样。绘图单独用 matplotlib 3.9.4。自项目根目录执行下列两条，第一条的标准输出按 UTF-8 保存为 STATS.txt，第二条从它制图。原件清单和计算脚本摘要在输出内。本文改进了对分组权重、案例登记和比较对象的表述，无新实验。[C01][C02][C03][C04]

~~~text
python -I -B cl_mainline_q_geometry_20261220/recompute.py
python -I -B cl_mainline_q_geometry_20261220/figure.py
~~~

```claims
C01 | sha | T5\cl_mainline_q_geometry_20261220\STATS.txt | 54320ebbf7c51239316372d2ac3b7b4a68d0c5ad2782e5c439424aaea88047ce
C02 | sha | T5\cl_mainline_q_geometry_20261220\recompute.py | 96d0ca1e39a5dd0ed9d9c4278ec06a3d2f7234ed873371da65820b11567b0d00
C03 | sha | T5\cl_mainline_q_geometry_20261220\figure.py | 23f054327d61135babdf9cb5cd4a34a4af5faa89a91335be3851a4e887f81fda
C04 | sha | T5\cl_mainline_q_geometry_20261220\paired.png | d192f702dd22522999f792860f069607b0497ae462e50fc486f886154e30dc6c
C05 | sha | T5\cl_mainline_geometry_audit_20261220\REVIEW_r2.md | 6587efd24394db036610dd7af0d06733b681954b6d558fb5e7ab0fdf4f38e72d
C06 | sha | T5\cl_mainline_geometry_audit_20261220\VERIFIED.txt | 31604e688e5aa3d06d8fadcaffe7ca8e3ad428e2f015c6fd4e7e30af14e4402c
C07 | sha | T5\cl_mainline_geometry_audit_20261220\ANSWER.md | f8dbe74f4d1413a507fe600128371936e94c3a7fa50170155cd03642f13fb0d5
C08 | sha | T5\cl1303_keyan10_mainlines\work\MEMO.md | 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C09 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_SNAPSHOT_AFTER_20261219.txt | 3d59cc4cd449d9821566af32f3b065f4b3bf18722a1490efcb89fdbdc647e685
C10 | sha | T5\cl_mainline_restart_20261220\READ_SKILLS.txt | 718088c24579283b805ec16692764410b135612dc6787097ecd0837c0ad9f507
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C15 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C16 | sha | T5\cl1329_keyan11\arm_toff\RECEIPT_TOFF_9813.json | 1124d9f0801b6e25e51dbff88d839dd6416a378b5477e18c54d61c520c9dc20d
C17 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C18 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
C19 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C20 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C21 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C25 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C26 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C27 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C28 | sha | T5\cl1330_hp_origin\ac2\supplement30.py | a0d89c7e637c78323d70e2da632065b1ed6b242aa005a9059b26f000ee873e0c
C29 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\tables21.py | 385bcae506d5f0a514497d125aa2468da15040a17acbd6963615f1a7209c40b0
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C37 | sha | T5\cl1330_keyan10\REPORT_CL1330_r5.md | 70701c301a9fe94ac3a9972fcf486f6ba1c0fb281db979ed7174850e7734062c
C38 | sha | T5\cl1330_keyan10\mt\CLOSED_241_MT_CL1308_a02.md | c47448c2ca4428649eae307738f921503b080d92d7d7f5f1e115765a536da4b4
C39 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10159_10.4.42.241\stdout.txt | 44082f6da066958cc9a5c5e0d8e27c35b964b0fb3a64de6b0d07828e449293df
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10175_10.4.42.241\stdout.txt | 291782393f5e7a75c3456b6b20c2c653983fc3eb53e5b431642a7e22ee174f77
C42 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10214_10.4.42.241\stdout.txt | 21678a6b09bd6055eb708be5e1afe6d4fc1051c51eb3f23ea09604360e5532a3
C43 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10225_10.4.42.241\stdout.txt | ca979cbf294a9203af156f0c912e88b68c2395b8ba6efcd2e9f7b88f1f863e10
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10238_10.4.42.241\stdout.txt | b1a96dd6296962b24acbe59f582f286b57ae709b333c860d1358f19963291c09
C45 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10243_10.4.42.241\stdout.txt | 01f48ca257333706a5d88d1cb8df4bec05fff1b6e78aa089dc2bf00a4a397bf8
C46 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10235_10.4.42.241\stdout.txt | 19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\receipt_stage.py | 5ea1bedff3a8d7875c2836ee766dda5911f8881034e30b034ecb0332e1c37006
C50 | sha | T5\cl_mainline_speed_menu_20261220\REVIEW_r2.md | 3f480816c654a8f863412c41bb45d88e41f2b5e8bc272897ce502278df65d4a1
C51 | sha | T5\cl290_own_swap_override\part0\PART0_SUMMARY.json | f24a1bfdc7b74146d27700b61cdb9e84b74ff947539396e9e3db071768a53831
C52 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C53 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C54 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C55 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C56 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | e4c82227e6d73d0d56110c632431a171a8162e089cbab0a7e7ddae2fd1fdd63b
C57 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C58 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 0ea7fac3d22731ca3dfdbd03e5ba39bce5095a68199f30c4202327dfe1c6b504
C59 | sha | T5\cl_mainline_review_handback_20261220\ADMIN_241.txt | 1a9ceef98db27873d2d1d14e4398c52adc141fe44213678986b9abcc0f32ea7e
C60 | sha | T5\cl1330_keyan10\wf\verify_proposal.py | b59b961457bc4539130a5128f3ae89345f1e570acdb23ecb9dcc65112706ab0d
C61 | sha | T5\cl1330_keyan10\records\wf_verify01.txt | e2b5968937b71fea3197141fac6ca3acca843d426bae3ada172f30aac13c3e9f
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\WF241_B_REVIEW.zip | c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\tail.py | e6f42eb4ccc4db16576712164288b7769128f0fcc7e3a5b3eaf2ec2d12522ddf
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1308_local\REQUEST_CL1308.md | 109f2a60a990f8cfb6ea98c1046e1f7482200983e440cb1b9ba7bd507af15860
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\REPORT_CL1330_WF.md | 6524905b1b3f1632fab3f44c9e3cdaca817c10beb0e400267ab58f8c6f97aee4
C67 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10246_10.4.42.241\stdout.txt | 1dc0b3d06aac2fde6039b94ad04f5ca977abd216c67f1da5fbd553031ea2289e
```
