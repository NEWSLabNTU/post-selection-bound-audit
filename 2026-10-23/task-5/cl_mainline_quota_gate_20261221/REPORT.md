# 论文主线补记｜难度挑窗、动作排序与 NDPNet 正控范围

Tier 1 - 将挑窗对照误写成同窗动作效应，或把合成正控当作正式资格，都会改变论文判断。本文可从已交付的汇总和候选程序复核。
Action: none

2026-12-21，台北。采用 cl635_skills_release_active，依次使用 research-core 与 research-analysis。下列推导没有新增评估读取或登记变更。第 1–5 节是 AutoBot nuPlan 留出个案，第 6 节是 NDPNet 审核，第 7 节记录接续状态。〔[C01][C02][C10][C11]〕

> **建议写入第三问**　在 AutoBot 留出集上，保持每段录制各策略原有的出手次数，改按预先拟合的难度分选窗后，S 对校准的点估计仍为 +4.716 mm，N6 为 −1.337 mm。恢复各自的选窗规则后，两者分别再改善 1.608 和 3.867 mm。固定 S 自选的窗口，把动作改成均匀替换，损失 7.076 mm。这三个登记对照分别支持候选排序和选窗有用，仍未拆出同一批窗口上换对象相对直接修正的独立增量。〔[C02] 30–37，[C04] 135–147〕

## 1　复算与证据层级

全体 4,817 窗，243 个车日，每个车日一个录制。日内等权、车日等权，再等权平均三颗。未出手相对 C-med 为 0。正号表示 ADE 减小，单位 mm。用 V 表示相对 C-med 的改善，用 D 表示按难度挑窗后的改善，G=V−D 为恢复本策略门的净改善。D 对应来稿的 A，避开与均匀替换臂 A-S 重名。〔[C02] 1–5、38–47，[C04] 19–21、135–147，[C05] 65–83、212，[C06] 186–225〕

| 录制内匹配 | G_S | D_S | G_N | D_N | D_S−D_N | G_N−G_S | W2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 06 | 1.607 | 4.981 | 5.600 | −4.013 | 8.994 | 3.993 | 5.001 |
| 07 | 2.473 | 4.937 | 4.490 | −1.624 | 6.562 | 2.017 | 4.545 |
| 08 | 0.743 | 4.230 | 1.510 | 1.626 | 2.604 | 0.767 | 1.837 |
| 合并 | 1.608 | 4.716 | 3.867 | −1.337 | 6.053 | 2.259 | 3.794 |

按未舍入值复算，W2=(D_S−D_N)−(G_N−G_S)。两种难度策略能相减，所比是两个完整方案，仍各用自己的录制配额。恢复各自的门后，S 的领先缩小 2.259 mm。登记把整批匹配列为标题对照，录制内匹配用于分解。整批口径同向，D_S=4.335、D_N=−1.071、两臂差 5.405，恢复门后缩小 1.611。两种口径下三颗 G_N 都大于 G_S。〔[C02] 6–37，[C04] 139–147〕

**带的归属要纠正。** G_S、G_N、S−A-S 有登记配对带。合并录制内 G_S 的日带 [0.693, 2.523]、聚类带 [0.547, 2.669]，G_N 的日带 [2.379, 5.354]、聚类带 [2.040, 5.693]。均为看过开发集收益后设计的次要描述，名义 98.75%，未对这些对比验证，向外取整。08 的 G_S 两带含零，G_N 聚类带含零。D_S、D_N 和 G_N−G_S 在所核表中没有直接配对带。〔[C02] 9–10、17–18、25–26、33–34，[C04] 147〕

若构成式中各量同时落在各自的带内，按端点保守计算，合并 D_S 的日、聚类下端分别至少 1.450、0.618，D_N 的两个外包范围都含零。这只说明对已给端点的敏感性，不能当作新登记区间，也没有假设两向聚类标准误满足三角不等式。〔[C01][C02] 36–37〕

## 2　新推导之一　恢复策略门究竟换了多少窗，每换一对窗改善多少

在同一策略内，匹配保持每段录制的出手数。双方共同选中的窗执行相同动作，双方均未选中时均用 C-med。因此 G 是“只被原门选中”的收益减去“只被难度门选中”的收益，均折到全体。两边在每个车日数量相等、权重也相等。令单边权重为 t，m=G/t 是替换一个出手名额的平均净改善，即两组条件均值之差。无须给两边逐窗配对，也没有把 m 解释为原门单次收益。〔[C04] 19–21、135–143，[C05] 65–83、146–157、184–212，[C06] 206–225，[C07] 262–275〕

**从登记数约束 t。** 生产取样每段至多 20 窗，记 n_d 为当天窗数，将日等权乘 4,860=243×20 后，每窗权重 20/n_d≥1。全体在单位权重外共多出 4,860−4,817=43。原门出手 n 窗，日等权出手率 r，出手一侧多出的权重为 e=4,860r−n，弃权一侧多出 43−e。令 h 为原门选中而难度门未选中的原始窗数。两边各换 h 窗且权重相等，故它们多出的权重相同，不能超过两侧较小者。〔[C04] 19–21、141–143，[C07] 265–275，[C08] 28、202–208、398–409，[C02] 38–47〕

$$
\frac{h}{4860}\le t\le\frac{h+\min(e,43-e)}{4860}.
$$

| 种子 | S 换出窗数 | N6 换出窗数 | S 每换一对窗，mm | N6 每换一对窗，mm |
|---|---:|---:|---:|---:|
| 06 | 562 | 825 | 13.71–13.90 | 32.62–33.00 |
| 07 | 735 | 746 | 15.91–16.36 | 28.59–29.26 |
| 08 | 561 | 757 | 6.34–6.44 | 9.43–9.70 |

这些是已观测汇总的算术界，向外取整。**每换一个名额，N6 由难度门恢复原门的净改善三颗均较大。** 07 两臂换出的原始窗数仅差 11 个，仍有明显的点值差距。N6 可能在自己选中的窗更有用，也可能在难度门引入的窗格外不适合。这个比较区分不了两条路径。〔[C01][C02] 38–47〕

进一步把 G_N−G_S 对称地拆为换窗数量项和每对净改善项。令 u=t_N/t_S，则前一项为

$$
C_t=(t_N-t_S)(m_N+m_S)/2
=\{(1-1/u)G_N+(u-1)G_S\}/2.
$$

后一项为 $(m_N-m_S)(t_N+t_S)/2$。这些样本中两个 G 都为正，前一项随 u 递增。逐颗取上述边界再平均，2.259 mm 里数量项在 [0.498, 0.596]，每对净改善项在 [1.663, 1.761]，后者至少占 73.6%。分母是**两种门相对各自难度对照的改善之差**，不是 W2。这是指定对称记账下的样本描述，不测量哪种门拥有更多信息。〔[C01][C02] 38–47〕

## 3　新推导之二　缺一格时能否比较挑窗和选动作

用 S 的录制配额搭一个二乘二表，比较基准始终为 C-med。均匀列代表对所有合法动作的精确平均，q 是缺失格。P_diff 门仍用 S 的原配额，保留了原门在录制之间分配动作的结果。〔[C02] 30–37，[C04] 135–147〕

| 挑窗规则 | S 排序选动作 | 均匀换动作 |
|---|---:|---:|
| S 自己挑 | x=6.324 | u=−0.752 |
| 录制内难度挑 | d=4.716 | q 未知 |

从右下到左上有两种改动顺序。若以两种顺序等权作描述性分摊，排序和挑窗的平均边际贡献分别是

$$
R=\tfrac12[(x-u)+(d-q)],\qquad
F=\tfrac12[(x-d)+(u-q)].
$$

**两项之差 R−F=d−u=5.468 mm，不依赖 q。** 逐颗为 5.413、5.680、5.312。换用整批难度门，合并差为 5.087 mm。这给“排序相对更重要”一个明确的限定版本。用的是同一批汇总的代数，没有增加一次独立验证。这种分摊从 q 起算，R+F=x−q，并非 S 对 C 的 6.324，更不是 S 对 N6 的 3.794。〔[C01][C02] 6–37〕

交互为 $(x-u)-(d-q)=2.359874+q$，符号未定。若要求在两种改动顺序下排序贡献都较大，需要 $2u-x<q<2d-x$，约为 −7.8281 至 +3.1084。现有三格不能确定这个条件。不能将 7.076 和 1.608 相加，也不能据此声称同窗换对象优于同信息修正。〔[C01][C02] 35–37〕

## 4　W2 的颗间变化在哪里

固定 C-med，用 V_S 和 V_N 的差复核。三颗 V_S=6.588、7.411、4.973，V_N=1.587、2.866、3.136。D_S 接近并不意味着加回 G_S 之后仍然接近。〔[C02] 6–29、48–51〕

| 前颗减后颗 | ΔV_S | −ΔV_N | ΔW2 |
|---|---:|---:|---:|
| 06−07 | −0.823 | +1.278 | +0.456 |
| 06−08 | +1.615 | +1.548 | +3.163 |
| 07−08 | +2.438 | +0.270 | +2.708 |

07 对 08，N6 的 D_N 低 3.250，G_N 却高 2.980，结果只低 0.270。S 的 D_S 高 0.707，G_S 高 1.731，二者同向。08 上 W2 较低，和 S 自身收益较低密切相关。若用三颗点值作对称方差分摊，Var(W2)=Cov(V_S,W2)+Cov(−V_N,W2)，分别为 64.6% 和 35.4%。等价于把共同变化在两边平分。这三个共用窗口的训练实例不能估算架构或总体因果份额。〔[C01][C02] 48–51〕

06 的原 N6 在 27.95% 的日等权支持上出手。把相同数量换到其他窗时表现更差，这没有估计降低门槛后新增窗口的净贡献。固定层内步长也推不出“小投影必亏”。〔[C02] 6–13、39，[C05] 135–157〕

## 5　07 的排序配平能否把点值压到 Δ 以下

这里保持较严的 N6-1se 全部出手。在两道门之间，改按候选规则保留部分动作，使出手总权重与 S 相等。沿用原步长和方向，必要时在边界随机化。令 z、x、y 分别为严门、S、原 N6 出手率，a=x−z，b=y−x，m_留、m_弃 为中间带保留和舍去两部分的条件平均改善。以下给定全局配额，另加层内配额时可行集合可能更窄。〔[C02] 52–56，[C05] 135–157，[C09]〕

严门贡献 +3.848067，中间带贡献 −0.982212，后者条件均值 −2.233878。中间带保留权重比例为 56.93%。由加权平均可得下面的式子。〔[C01][C02] 52–56〕

$$
W2_{\mathrm{排序配平}}=4.121914615-\frac{ab}{a+b}(m_{\mathrm{留}}-m_{\mathrm{弃}})
=4.121914615-0.107809961(m_{\mathrm{留}}-m_{\mathrm{弃}}).
$$

- 只要保留组均值更高，W2 就低于前轮那族随机规则的下端。旧范围 [4.1219, 5.4251] 是两段内等概率、较严一层保留概率不低于外层时的结果范围，没有覆盖任意排序。〔[C02] 52–53，[C09]〕
- 若要降至 Δ=3.185225 mm 以下，保留组需比舍去组高约 8.688 mm，即保留组自身平均要超过 +1.508 mm。例示保留组 +2 或 −8 时，维持中间带总额不变，W2 可为 3.062 或 5.565。例子只固定这些聚合约束，不声称复原真实分数排序或全部登记分层。〔[C01][C02] 52–56，[C09]〕
- G_N=4.490 比较的是原门与另一套难度排序选出的窗，不能判定两道投影门之间的内部排序。你提出的方向有实质内容，现有数据没有给出这两组均值。〔[C02] 14–21、52–56〕

**跨模型检验。** Wayformer 的计划已列 S、N6 对 C-med，以及两种难度匹配和均匀替换。可沿用来稿的 D_S>0、D_N<D_S 两条录制内合并点值预测，分开看，后一条还容许两者均为负。更直接检验“恢复原门对 N6 的帮助更大”的量是 G_N−G_S，建议并列披露符号和分颗一致性，不改已报概率。现有拟补的共同窗口比较针对整批门，不能冒充录制内同窗对照。计划、拟补和实际收货要分开。〔[C39] 156–173，[C31] 19–22，[C32] 1–14〕

## 6　NDPNet S5 正控逐项核对

**结论**　精简七项可保留作正控的附加输出。实际检验 W4、W2 的主链在七项之前已经产生，两视图、独立核对、联合与故障注入另有路径。当前不能签为最终版本全规模正控通过。〔[C11] 56–63、76、101，[C12]–[C16]〕

### 6.1　先按合同分清三个编号

- [R3 第 62 行 E8](../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L62) 管三颗主账、回读、三颗状态、通过颗和联合范围。没有事先登记的回退时，先取得三份完整主账和验收回读。通过颗先逐场景平均再重抽，完整三颗路径完成前不把两颗临时报表写成正式数字。E5–E7 与 E8 配读。既有汇交记录见 #9375 第 26–67 行，S5 内的三颗核对不能替代正式收货、训练和访问许可。〔[C11][C27]〕
- [R3 第 76 行 K6](../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L76) 管每个模型的最终读取器、适配器和配置，符合许可的无标签输入及合成结果，分项故障、植入关系、独立参照、打断、主视图、两策略、嵌套拟合、门、逐颗和联合。该条没有把七个附加字段列作充分条件。〔[C11][C12]〕
- R3 第 63 行 E9 定义真值残差安慰剂。程序的合成作用域名 E9 与合同这一行分属两套编号。正控中不存在真实结果的 E9 证明。〔[C11][C14][C19] 275–297〕

### 6.2　七项逐一对应

以下以 [retained107](../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/) 为短文件名根目录。P 是 [policies.py](../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py)。所有七项在 scoring5.py:79–92 生成、检查键并装入 controls，engine.py:120–123 放入 retained，s5_buckets_pc.py:44–66 合并。两个候选树的 P 摘要一致。〔[C12][C14][C21][C22][C38][C43]〕

| 附加字段 | 实际取值处 | 作用及与正控主判关系 |
|---|---|---|
| S0 | s5_controls_pc.py:16 | 原生对自身的零改善，单列零动作数 〔[C14]〕 |
| R_swap | s5_controls_pc.py:9、17，P:92–142 | 合法替换均值和覆盖，提供随机动作参照 〔[C14][C21]〕 |
| H_cv_zero | s5_controls_pc.py:18–24 | 以零阈值应用 H_cv，再计改善、选择及分量 〔[C14]〕 |
| H_cv | s5_controls_pc.py:18–23、25–28 | 重新嵌套选参，报折外表现和拟合数 〔[C14]〕 |
| K1 | s5_controls_pc.py:11，P:165–181 | 从已算的主视图汇出各臂、出手与选择核对 〔[C14][C21]〕 |
| K2 | s5_controls_pc.py:12，P:183–210、218 | 边界与顺序扰动等控制量，不能由同名推定合同 K2 的所有读数 〔[C14][C21]〕 |
| K7 | s5_controls_pc.py:12，P:199–218 | 事后与 S 所选替换的配对分量 〔[C14][C21]〕 |

省去的 G_direct、P_del、G_rank 和共享的 G_direct_forced 位于 P:143–163。对 S5 的三个指定锚点没有读数依赖，不能称这些学习策略已受正控检验。报告键相同也不代表略去计算后所有后续随机状态都相同。正式候选 main.py:209–225、345–359 仍走完整预算。〔[C11][C12][C14][C19][C21][C26]〕

### 6.3　逐项找主判实际依赖

下表 T 表示 cl1330_ndp_s5/conditional_a02/code/s5_timing.py，B 表示 cl1330_ndp_s5/parent_pc_r2，M 表示 cl1330_ndp/tree 下的 cl1257_main。短文件名仍指 retained107。按清单逐字节核过 17 个 retained107 文件和 5 个父端候选文件。下表给的是本机源路径及行号，状态按静态覆盖、缩规模见证、全规模实测分列理解。〔[C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25][C36][C37][C38]〕

| 合同及验收问题 | 对应文件与行 | 核到的范围与余项 |
|---|---|---|
| E8 账、三颗、键序、隔离 | binding5.py:6–28、42–63，B/bridge.py:22–45、49–95，M/adapter_r3.py:13–36 | 预定三颗各 5,858 窗，3,247 可替换，3,299,254 动作，历史来源、折、检查点、物理序与域内边界。真实隔离、历史证据处置和训练状态仍要以原件落定 〔[C11][C14][C15][C20][C27]〕 |
| 合成关系与输入独算 | plants.py:11–67、70–125，k6_method18.py:10–11、26–47，independent5.py:21–48 | P0 同底，P1 横向，P2 选实际替换向量按四档比例缩放。独立重建目标，逐数组核对，记录有效动作与剂量 〔[C14]〕 |
| 主视图、伴随视图、嵌套重拟、动作与放弃 | scoring5.py:16–76，capture.py:19–65，engine.py:21–55，independent5.py:49–172、248–265 | F0-29 与 F0-36-weight6 均走 N6、S。逐折核选参、门、实际动作、物理位置及 C、W4、W2、W1。不在这里认证 W3 〔[C14][C38]〕 |
| E2–E4 的三个锚点 | scoring5.py:69–76，k6_pairs18.py:8，schedule.py:20–36 | W4=N6−C 用 P1 第 2、4 档，W2=S−N6 用 P2 第 4 档，W1=S−C 同场景核算。这里的减法对改善量进行，正式 W3 另需训练表 〔[C11][C14]〕 |
| 同抽 P0，固定策略与合成目标交叉评分 | reference5.py:74–92，engine.py:57–62、64–99，k6_method18.py:50–83 | 以同一 j 的 P0 作 W0。两份策略各自冻结后交叉对两个合成目标评分得到四格。19 个零档绝对极值 B，判 U>B、I=U−W0>0、V=g11−g10>max(0,g01−g00)，并查三抽与更高剂量 〔[C14][C38]〕 |
| 信号打断与稳定性 | schedule.py:10–36，k6_pairs18.py:25–88，k6_method18.py:64 至末尾，engine.py:125–146 | 19 零档＋24 植入＋57 打断＋7 验收。检查整向量重派是否有效、配对衰减、残差、反向、独立验收、强锚增大及 P2 实际选换。j=4…19 没有对应的非零未打断组，不给它们声称逐组成对衰减。极值只作筛查，不证明归零等效 〔[C14][C38]〕 |
| E5、E6 资格和共同重抽 | scoring5.py:41–55，independent5.py:173–182、195–220，T:97–155，coverage5.py:133–149 | 逐颗比较 CV、失败路径、完整 20,000 行共用抽样及通过列表。定向夹具有联合与单颗分支，不强令自然过门 〔[C11][C14][C16][C36]〕 |
| E7、E8 联合 | engine.py:106–146，T:109–155，M/main.py:239–262、275–296 | 逐颗及共同通过集合，先场景内跨颗均值再重抽，独核 W1/W2/W4 点值与 A95。E7 的 Δ 和判级在正式主代码中，不能把核过点值与带扩大为独核全部判句。共同资格不齐不得拼成全程联合 〔[C11][C16][C19][C38]〕 |
| 逐故障证据 | engine.py:100–110、141–146，coverage5.py:5–6、19–35、37–88、90–149 | 指定 j=0 的 P2 第 4 档未打断组。逐颗七类为物理位 81–84、折 54–68、视图 69–71、符号 76–77、双臂 85–86、原生替基线 87、重抽 44–50。联合三类为错误汇报 115、纳入失败颗 117、错误合并 122–129。完整性在 144–149 查。不得把十类错误和七个结果字段混用 〔[C36][C38]〕 |
| 受理和归约 | B/admission.py:44–60、B/parent.py:42–68、110–160，B/lane.py:11–26、46–110，first_bucket.py:71–137，s5_buckets_pc.py:8–66 | j1 同号先算 P0，按时间与资源决定是否继续。20 个逻辑桶，j0 完成有故障见证的归约，保留原序。当前是父端候选 〔[C15][C22][C25]〕 |
| 正式报表边界 | T:109–155，M/main.py:345–359、371–414，M/tables29.py:58–67 | S5 调用联合计算并做核对。正式 T1 还要经过 paper1309.build、主表接收和补表。同次接收的独立合成测试不等于最终版本已全链验证。〔[C35][C41]〕 |

**有两处需要实际处置。**

1. 我比过两棵树。拟供合成的 main.py:56–68 把逐行历史坐标和掩码先转为数组；正式候选 main.py:56 先成列表，70–84 再逐条检查。两文件逐行差异集中于此。两棵树的 policies.py、adapter_r3.py 字节相同。full107 与 retained107 的共享植入、独算、打断和故障核对模块相同，scoring5.py:82–88 改附加结果，engine.py:17、121 变更字段清单与留存。这支持保留现有工作，仍要让最终绑定明确涵盖主算、读入、联合、主表传递及接口差异。不能把补表缺值改成主表失败条件。〔[C14][C16]–[C21][C35][C38][C41]–[C44]〕
2. binding5.py:10–11 把历史构建和实际精度列为未知；M/adapter_r3.py:22–31 对正式读取要求逐颗生产记录、环境已解决、构建和精度有效。固定三账作条件研究对象这项裁定，并不能产生历史证据。已告知科研（10）在同一份材料里列明处理方式，并保持原分支和未知状态。任何限定例外要写清适用的三账、实际差异和结论边界。〔[C11][C14][C19][C20][C27][C44]〕

### 6.4　并行与随机流

- 逻辑单元是 (j, 植入轴, 档, 是否打断) 及颗、视图。计划的 j=1、2、3 各 12 组，j=4…19 各 4 组，j=0 有 7 组，共 107。每桶按原序先取自己的 P0，其他干预重新拟合，不得把一个干预的选参带入另一个。〔[C12]–[C15][C22][C25]〕
- plants.py:50–61、70–84、119–124 显式按 125705、j、颗索引和词典序窗口或预定分层派生，j=0 另有固定规则。进程编号、启动顺序不入键。重抽另用 PCG64(20261115)，independent5.py:195–201 和 T:121–122 验 2,000 行后延续同一流。检查到这些流的代码，不能外推至省去的学习器或任意库的全局状态。〔[C11] 60，[C14][C16][C22][C42]〕
- 独算对离散选择用精确相等，连续量分别走独算事先限定的 eps 或固定绝对误差。fixed19.py:9–11 是有限值、同形状、相对容差 0、绝对容差 0.000001。它不自动授权把任何串并差异放宽到这个数。〔[C14][C16][C37][C38]〕
- s5_serial_fixture.py:5–7、15–26、37–65 和 check_s5_buckets_pc.py:8–33、47–76 比对代码、组序、附加结果、逐组量、诊断、资格、总归约与见证。摘要对规范化值计算，数组经过 tolist，不保留全部原始 dtype 和内存布局。摘要相同意味着所列规范化输出匹配，不意味着任意中间张量原始字节均经逐位检查。〔[C23][C24]〕

**14:39 独立复核完成。** 同批 25 窗合成样例，串行 107 组与双进程 20 桶的最终 JSON 行逐字节相同。两份日志含不同进度和耗时，比较时剔除这些行。107 组顺序、保留结果、逐组记录、诊断、资格、归约摘要及见证标志均匹配，漏桶、重复、桶内乱序和输入描述变化被拒收。串行日志第 8 行为 3,913.67 秒，并行最晚一桶记录 2,102.36 秒，二者起算与排程不同，不据此估算真实全规模加速。release=false，training=pending_control。见 [独立比较记录](COMPARE.txt)。〔[C14][C15][C23][C24][C40][C48][C49][C50]〕

**版本范围。** 先前 25 个合成窗、三颗、七个验收组的额外策略小样本核对，保留结果相同，但被省去的学习器在那里使用了缩小的步数。并行版的 107 组试验比较的是精简版的串行与并行，不能把二者合成“原全版与精简版全规模逐位相同”。主线已同意按限定三账方案推进本机候选，保留历史构建与精度未知，不在执行时自动切换。科研（10）将合同区分、正式报表核对方案与三颗证据并入 [START_S5.md](../cl1330_keyan10/ndp/START_S5.md#L87) “固定历史输出的适用范围与正式首读差异”一节。原报表草案 k6_projection_pc.py 之后，k6_projection_r2.py:30–99 已在本机用人工输入走过 0/1/2/3 颗通过的主表 0/8/24/32 行、补表 0/1/3/4 行和补表缺失时保主表。该表算术小测未计入本次 107 组串并比较。fixed_history_pc.py:18–63 仍保留两条历史证明为假，正式适用和运行授权均未由小测授予。另有定向样例拒绝了末列 W2 的错误和 38 个历史元数据变体。其接入差异仍在候选层。〔[C12][C13][C23][C24][C26][C40][C45][C47][C51][C52][C53][C54][C55][C56][C57][C58][C59]〕

## 7　主线状态与复现

- DenseTNT 仍排第一。12 月 21 日台北 13:10:55 的 78 组至 13:55:57 的 80 组，进程 3654495 仍在，未见交还。27 个剩余标记若按两个快照之间的局部速度推算，约 12 月 22 日 00:04 完成标记。这里用两次快照相差 2,702 秒除以 2，再乘 27。估算受两次采样在各组内的位置影响。107 组、共同资格、外层实退和交接才是条件核验依据。r4 的 12–16 小时只估训练，另需扫描、交接、评分、收货。22 日下午至夜间是顺利情况下的工作预期。〔[C28][C33][C34][C46]〕
- MTR 08 C 所核 139 机时 13:24 已到 1,941/5,858 窗。没有据此解除 07、08 的科学限制。NDPNet a02 在所核 13:20 快照仍在 06 策略段，本次静态审核不把它抵作 107 组。没有取得新模型正式 W2。〔[C12][C29][C30][C59]〕
- 本轮没有新开服务器任务，没有重读留出、真值或逐窗表。使用本机 Python 3.9.13 标准库，未抽随机数。在本目录运行 python -B check.py 复算 [CHECKS.txt](CHECKS.txt)，前五行是五项既有汇总的实测摘要，逐项核过同批清单。python -B compare.py 核对同轮串并摘要。统计界按全精度计算，点值通常取三位，范围向外取整。以下声明块用于核对文件身份，推导由正文和脚本给出。〔[C01][C02][C03][C48][C49][C50]〕

```claims
C01 | sha | T5\cl_mainline_quota_gate_20261221\check.py | 5e8b6b802924d9b9f1376fda14a6015e53678b8307454e3d0a5875258660a66b
C02 | sha | T5\cl_mainline_quota_gate_20261221\CHECKS.txt | 07293579e6c7bfe24c71417aab04b53f3b757cd954e85d6cb1907b83289206a4
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 4b18235731854a3737c3ea0c01ac4cb2e9809c50a9df46b38e140f5f4ef5e823
C09 | sha | T5\cl_mainline_rate_20261221\REPORT_r2.md | bc9679dadce4d4a8130a4bb397f94def0fa90b8b1031f55664e9d1e77bbb0df7
C10 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C12 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_BUCKETS.txt | aecc2ac223bb9b79d415d4c3bc8816e74ed4be34f62f2e084c37023103a8cc89
C13 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_PARENT.txt | 67e0e11e9117eca7726e8152124cad5674c7f828219fb454c86124c83d574426
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\retained107\FILES.sha256 | 0c08d5689addaa664eb55fe2caf3221a310cc503c295ce13b0b4dd361fa409d2
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\parent_pc_r2\FILES.sha256 | 2ec8fac1da314b448fc5b2146d0ee0ba90adc2e4363fb9e60ce14e85afa8e50c
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\conditional_a02\code\s5_timing.py | 48391def6d444b82780bb97d19258d6054470f823625132e11b748a9708d1fbb
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\conditional_a02\code\host5.py | cefe3759450d4d2f89b7f0b32f1bde01e64a37941ecc89ec8fa5030f11168143
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\conditional_a02\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | a2a58e588c43d1174d7375e600195c895a3cdd9b7857185553b2747800ab86e7
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C22 | sha | T5\cl1330_keyan10\ndp\s5_buckets_pc.py | 3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe
C23 | sha | T5\cl1330_keyan10\ndp\s5_serial_fixture.py | e3df2983c7537c4d7a564ac7b9f9771051b21ac0e910ca010364487632225c64
C24 | sha | T5\cl1330_keyan10\ndp\check_s5_buckets_pc.py | e759fbc2a07652f78538b259afaf2c423c48547586a536baca30a977a9fb8388
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\advance_pc\first_bucket.py | ce49d7c872fca11c44f000dcaa4d7d74fc809bf3ea7843eb8e24ac7f6f434ffb
C26 | sha | T5\cl1330_keyan10\records\s5_controls_pc.txt | fb08681e4e2b9c5c718b71024299928ff0c3c0c7a93a6d1e28e2ed7182eadde8
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10334_10.4.42.241\stdout.txt | 9b5e412e90a1cc89640e0c29a154c8a51945a3a5f0294386b51621c8cd981cdb
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10331_10.4.42.241\stdout.txt | df3f7a4fba7945755d81b89c38f0c31309a4975b1c1576a4e9b0a915bf90e932
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1327.out | db7f2f18da4c83c24938161bc5db3cf23456110d70c9283ccbd53e68ae00db5a
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\ITEM13.md | 9ce23debb2905ec6a2c88591487327901cd88521903f9b92c7bf34a401eb8bf7
C32 | sha | T5\cl1330_keyan10\wf\paired_candidate.py | ae234bcbeae004b7d621152a12a70ef6837b8a82fc13e99d088cf5a8b0f9344c
C33 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10330_10.4.42.241\stdout.txt | e0b0526c594d3884a3e15ebb09feb7881094ea51a031f8fef87d1c4be213fa2e
C35 | sha | T5\cl1330_keyan10\records\ndp_join30.txt | ddb040eabb8927d8fee32b1c1ea62d3e863e54ec4e3ca48d2efa66708322bcdd
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\retained107\coverage5.py | bb2417120087b1deb6423a9b57c9bf6bfa8737d88568325de9afdd8aa6048da8
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\retained107\fixed19.py | d0cf2aff6e82a827a641b013cdde448e725245063a5c3b1ebbfa689f2a580162
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\retained107\engine.py | b900766d7b91b756ea4b37508c40f5b8c58b506ebc4113014e300c0601318b82
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C40 | sha | T5\cl1330_keyan10\records\s5_parallel_01.txt | 8817769d6ec8df53986c99ed83e2bc49d6fab8da779ef916307a62b8322f1a94
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\full107\FILES.sha256 | d93067cb0e47521294d6c5d26c5702063a643b013daa384617a93e0d42b9f30f
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\conditional_a02\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C44 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\conditional_a02\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58
C45 | sha | T5\cl1330_keyan10\ndp\k6_projection_pc.py | fda3bf73f0e49e2aae8d4d1fac16f117def72589bf2e3c6c516cf36e09e8d269
C46 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C47 | sha | T5\cl1330_keyan10\ndp\check_fixed_and_directed_pc.py | 0f2db38fcabf0aaacb629726034a0a7879e61954e56841da8dccc8148217b972
C48 | sha | T5\cl_mainline_quota_gate_20261221\compare.py | 53cf9a5dde113dc49bdec236e4e52b3ecd2e525606bae629fdfb602769df6d14
C49 | sha | T5\cl1330_keyan10\records\s5_serial_01.txt | 98af7519df897098baf49da812e65c2e6d6af709bfc1d95dadf6e87afcf4495d
C50 | sha | T5\cl_mainline_quota_gate_20261221\COMPARE.txt | 6ff1051dd6bd6ee2641b79832fe2cec52c4aec3d4ed717c9eae5761e53602d61
C51 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_BINDING.txt | 2ea9d07972ea69f6fc727c489a6b3b3ce2bc63f7bf51df392cfbfdd6ba2320c6
C52 | sha | T5\cl1330_keyan10\ndp\k6_projection_r2.py | bdc6890033deef2069d94533f7322e2b367f40026344325fb24736deac418cbe
C53 | sha | T5\cl1330_keyan10\ndp\check_projection_r2.py | 676fbcbfca115862030aa1b3af81d553eaddac49a3a5bfffabeb5604745c5fac
C54 | sha | T5\cl1330_keyan10\records\k6_tables_pc_01.txt | 433a9f333cc1166b6ca1049a5905312692d8c5332569640c74dd409aac5319f1
C55 | sha | T5\cl1330_keyan10\ndp\fixed_history_pc.py | adf02613a5d4978954faad2c37bd0f91e1a6ac6dab2664c215f813dab8cce183
C56 | sha | T5\cl1330_keyan10\records\k6_directed_pc_01.txt | 5d719eecb53f63308ba04acaaf805742a9ce246da1a0faa2b751e4c0e227a457
C57 | sha | T5\cl1330_keyan10\ndp\s5_projection.diff | 4ff3f99c915ebda004e727f08c424bb060c2af5c48c12f9f9a76b47397dee2bc
C58 | sha | T5\cl1330_keyan10\ndp\fixed_history_review.diff | 74cf9bc7d6065e86dee179bd10b6b07a2f7fb3d527fd66a8cb83d95d29d3d4a5
C59 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_PC.txt | 14540580eb3085a9bfb8441d63a6933a43ea12aff002374b24849fb134f875da
```
