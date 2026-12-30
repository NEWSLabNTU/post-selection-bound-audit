# 给 Jerry 的答复与 AutoBot 开发集三项对照

Tier 1 - 误把数值误差当成策略提升，或混用开发与留出分母，会改变论文结论。可由原设计和旧汇总复核。[C01][C02][C03][C04]
Action: none

科学讨论稿，供本机内部使用。建议分别放在第七版 §4.5 的讲解与 §6 的开发集旁注。唯一总表仍为 r7_4，不改登记、签署、原表或程序。[C01][C09]

## 一　会场上怎样回答

> We freeze the predictor. The slide bounds the gain over a specified family of direct corrections. We can also bound that gain from below. We tighten the numerical bounds to check how well we solved the comparison problem. Even an exact solution can leave a large gap between what the corrections cannot imitate and what actually reduces error. [C01][C02][C06]

换对象能产生多大的不同，和这种不同能降多少误差，是两件事。优化器负责找到规定范围内的最佳对手。即使优化器给出精确答案，下面的几何差额依然可能很大。[C01][C02]

### 讲解页可以画成一条横轴

令 $L$ 为原权重下逐帧二维距离的均值，$u$ 为相对校准的目标残差，$v$ 为“底加本窗”的实际位移。$K$ 是指定分组和系数约束下的修正锥，$d_K(u)=\min_{k\in K}L(u-k)$。写 $R=d_K(u)-L(u-v)$，保留负值。这里检验的是给定组合相对这族对手的增量，不是单独的 S 对固定 CG。[C01][C02][C08]

取最优修正 $k^*$ 和与之相容的最优对偶方向 $z$，记 $e=u-k^*$、$h=v-k^*$、$A=\langle z,v\rangle$、$M=d_K(v)$。对偶方向每帧长度至多为一，与锥中每个动作的加权内积非正。最优性给出 $\langle z,k^*\rangle=0$ 和 $\langle z,e\rangle=L(e)$。非零残差帧上 $z_t=e_t/\|e_t\|$。恰好命中的帧要保留满足整组约束的方向，不可逐帧擅自置零。[C01][C02]

$$
\underbrace{A-B}_{\text{几何下界}}\ \le\
\underbrace{R}_{\text{实际增量}}\ \le\
\underbrace{A}_{\text{瞄准}}\ \le\
\underbrace{M}_{\text{最小模仿距离}} .
$$

令 $r_t=\|e_t\|,\ \rho_t=\|h_t\|$。$B$ 是 $\min(\rho_t^2/(2r_t),2\rho_t)$ 的加权均值，$r_t=0$ 时取 $2\rho_t$。推导如下。[C01][C02]

- $R=L(e)-L(e-h)$，$A=\langle z,h\rangle$。故 $A-R=L(e-h)-\langle z,e-h\rangle\ge0$。[C01][C02]
- 对 $r>0$，以 $s=\|e-h\|$ 记单帧长度，直接展开平方得到 $z\cdot h-r+s=(\rho^2-(s-r)^2)/(2r)$。它至多为 $\rho^2/(2r)$。三角不等式另给 $2\rho$，零残差帧也适用。平均后得 $0\le A-R\le B$。[C01][C02]
- 对任意 $k\in K$，$A\le\langle z,v-k\rangle\le L(v-k)$。最小化得到 $A\le M$。最合目标的 $k^*$ 和最会模仿 $v$ 的修正一般不同，不能用 $M$ 替代逐帧 $\rho_t$。[C01][C02]

若瞄准量存在多解，$M-R=(M-A)+(A-R)$ 的总额不随方向改变，两部分却可以互相移动。若已登记的宽度允许解释反转，就保留总额，不作单因归类。$R$ 很小时也可能几个因素同时存在。[C02][C08]

### 下界能否算准

若 $P=L(u-\hat k)$ 来自一套可行权重，$D_{\rm cert}$ 是已扣数值余量的对手误差下界，$V=L(u-v)$，则 [C02]

$$
 D_{\rm cert}-V\le R\le P-V .
$$

两端相差 $P-D_{\rm cert}$。它控制的是本批计算误差。有限精度时，近似方向的投影与 $R$ 的差不自动等于精确几何余项，按原法报告求解缺口、余量和方向宽度。固定本批对手权重所得的分位数与允许每抽重配所得的分位数也有区别，仍按补充 03 第十六版读数。[C02][C08]

复算登记性质 25 和 29 的两窗手例，依次为 $0.26517\le0.29618\le0.35355\le0.50000$。可行权重与对偶给出的实际增量同为约 0.29618。几何下界仍低约 0.031。这是旧手例的算术，不是模型读数。[C02][C05][C06]

无目标时，若允许 $u=v$，则 $R=M$。若 $u$ 落在修正锥内，$R=-L(u-v)\le0$。单凭现有输出不保证正增量。另一问题是菜单内的最佳可部署策略，它至少可以不动，也可采用任一合法的现有选择规则。两种问题不能共用下界。[C01][C02]

## 二　可放入 §6 的旁注

**AutoBot nuPlan 开发集，探索性折外比较。** 三颗平均，2,915 个窗按录制段、车日逐级聚合，40 个车日等权。改善为正表示左侧误差更低，单位 mm。三条带均来自对应的直接配对差。[C03][C04]

| 比较 | 平均改善 | 名义 98.75% 日级带 |
|---|---:|---:|
| S(F0) − CG(F0) | 5.916 | [3.452, 8.381] |
| N6(F0) − CG(F0) | 3.415 | [1.486, 5.344] |
| S(F0) − N6(F0) | 2.501 | [0.630, 4.373] |

相对 CG 的点差中，3.415 mm 也可由改用 N6 取得。在同一批数据上 N6 是看过各固定对照的结果后选出的较强对手。表中三行满足加法恒等式，不能视为三份独立证据，也不能把不同区间端点相减。[C03][C06]

**集中度限车日层。** S−N6 在 27 天为正。剔除日均改善最大的两天，38 日均值为 1.935 mm，保留原均值的 77.35%，对应原总和的 73.49%。按贡献从大到小依次把车日贡献置零，保留原分母与所有拟合，至第 13 天净均值仍为 +0.092 mm，第 14 天变为 −0.010 mm。这是对既有日均值的事后敏感性说明，不设新判线。它不判定窗口层集中度，也不适用于 S−CG。[C04][C05][C06][C07]

**另列留出。** 243 个车日的 S−N6 为 +3.794 mm，名义 98.75% 日带 [1.981, 5.608]，双向聚类带 [1.755, 5.834]。方向一致。该格不能据此补出 S−CG。开发集不与留出合并。[C01][C03]

## 三　放回论文主线

把原生单换事后上界用作量尺时，含校准的总改善与原生上界之比不能称为菜单兑现比例。若问校准之后从同一菜单兑现多少，取同一支持上的 W1 除以校准菜单的平均上界。若问前向查询相对直接修正多给多少，单列 S−CG、内折选臂和固定族同时带。内折选臂限八条，不能称为所有直接修正中的最优者。[C01][C09]

这三组比较分别量出菜单空间、策略之间的实得差和指定修正族的可解释范围。仅凭这些量不能把完整的事后落差归因于缺失未来信息，也不能证明查询揭示了先验之外的信息。[C01][C02][C08]

### 复算范围

原输入为报告、签定设计和日汇总。复算程序及原输出见同目录。未打开逐窗文件、真实标签或留出原件，未改任何登记或执行任务。[C03][C04][C05][C06][C07]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C03 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C04 | sha | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | ab280feb7b33d7e7ea4dc9cd8fcf64e3814ab03b997899ff6f6372746a20cefa
C05 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_bounds_jerry_30_01\bounds_dev.py | 760ba59765c6fd0421c9905c45f87a6fc59ca341fbf1a823a7e0aa65a9e0b998
C06 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_bounds_jerry_30_01\records\bounds_dev.txt | 464bc535869b97729220160fb0f25356fcb9113cc51aa3ac22e3a85482455638
C07 | sha | T5\cl290_own_swap_override\part0\PART0_SUMMARY.json | f24a1bfdc7b74146d27700b61cdb9e84b74ff947539396e9e3db071768a53831
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C09 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 73 | contains "属于事后描述"
```
