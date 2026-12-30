# MTR nuPlan 留出读取：口径页（定稿，待签）

Tier 3 - 若有错，MTR nuPlan 留出那一次接标签会按错的范围去读，读过不能重来；恢复途径：签字前改本稿，签字后另出更正件 [N01]。
Action: none
写于 2026-12-29 12:59，主线总表（二）（Claude 对话）。收件：负责人；签后由他转统筹 [N01]。**接替 12 月 25 日的候选稿 01** [C01][N01]。本页只定读什么、怎么算、留什么；不放行构建、前向或接标签 [N01]。

## 一　不用重新登记的

终点和读法 12 月 3 日已经签过，照用，一字不改 [C02][C03][N02]：

- 主终点是 N6 减 C-med，关键次要终点是 S 减 N6，S 减 C-med 作描述 [C02]。
- 三个策略在 MTR 自己的开发集上拟合，读留出输入之前冻结 [C04]。
- Δ_MTR 用三颗开发集原生误差算，在看到任何策略收益之前锁定 [C05]。
- 留出总体是那 243 段录制，失败的不拿别的替补 [C06]。

候选稿欠读的几份我补读了：留出登记第 2 到 11 节、MTR 复现登记正文、装批修订全文。没有找到与本页冲突的条款 [N02]。

## 二　负责人已经定过的，这里只汇总

| 项 | 定了什么 | 出处 |
|---|---|---|
| 证书账 | 三颗全量做 | [C07] |
| 私有记录 | 逐窗逐动作四种误差、各臂误差、出手与所选动作、三个决策量、F0 与难度分数 | [C08] |
| 多算两组描述量 | 两个终点在另三个指标下的值与带；跨种子照搬六个方向 | [C09] |
| 输入来源 | 241 上 AutoBot 留出线已转好的场景，附五个条件 | [C10] |
| 多留两样 | 每个替换在校准起点上的误差；供体重选时赢家的动作键 | [C11] |
| 再多一个起点 | N6 修正后的输出上，各替换的增益 | [C12] |
| 条件第 2 条的新写法 | 同一份单窗程序和绑定包；留出版外壳先在开发集 2,915 窗上重建 | [C13] |

## 三　第三版接标签程序留下的四问，本页定死

程序交接列了四处要定口径 [C14]。都有现成条文可依，不需要新规矩 [N02]：

1. **速度从哪来。** 用 F0 第 21 列那个锚点自车速度 [C15]。留出登记写明速度取缓存的锚点自车速度，与 P3、P10 同源 [C16]。不用轨迹流另算一份 [N02]。
2. **证书账上各臂怎么算。** 选择、门槛、支持全用正式账冻结的，不重新拟合 [C17]。每条臂在正式账上的位移照搬到证书账自己的预测上 [C18]。N6 起点那一项照走查：起点与原生首选都取正式账的 [C19]。
3. **供体重选的抽法与分母。** 抽法用与 Wayformer nuPlan 留出同一套：同颗、异日、同速度三档、误差名次最近的 20 个里抽 20 次，同一个随机流 [C20][C21]。两处抽样写法我对了 2,000 次，逐次相同；取池那一步请程序岗拿同一份输入再对一遍 [N02]。**比值的分子分母取同一批窗**：三颗都有供体的可替换窗 [N02]。缺供体的窗报个数，不填零 [N02]。没有合法替换的窗，全窗口径记零 [C22]；原生事后上界另在全体合格窗上报一份 [N02]。
4. **留什么。** 见第四节 [N02]。

另外写清三件 [N02]：

- 运算次序沿用 V −（P − 起点），与 Wayformer 的写法只差舍入 [C23]。
- 严格数值界只管原来的动作误差，不外推到平移以后的策略臂 [C24]。
- 接标签的真值文件点名为 AutoBot 留出 H5，摘要 `41f9583d…` [C25]；MTR 的键与无标签资格键清单 `a81ef6cd…` 做双向比对 [C26]。

## 四　留存清单

只留标量与键，放在 241 的受限目录，不出主机 [N02]：

- 每窗每个动作，两种装批各一份：首选、保留六条里最小、按概率加权三种平均误差，三秒终点误差；换了赢家时原生赢家的误差；严格数值界 [N02]。
- 每窗每个替换：校准起点上的误差；N6 起点上的增益 [N02]。
- 每窗每条臂：上面四种误差、出手标志、所选动作的键 [N02]。
- 每窗：S0 平方误差和、三个决策量、F0、难度分数、供体编号与每抽赢家的键、AM 与 AM′ [N02]。
- **不留**未来坐标、逐帧误差、64 条各自的误差 [N02]。

主件先写盘、封存，补项排在后面；补项坏了只记缺，不再开标签 [N02]。

## 五　一项可选，请负责人定：同次多冻一对臂

补充 04 的那一对——多份未来下的选择臂与修正臂 [C27]——也在 MTR 留出上算一次 [N02]。

- **作用：** 审稿人会问选择器是不是太弱。补充 04 在 WOMD 上回答，但那四格的结果我们已经看过。MTR 留出没有人看过，规矩先冻结再读，这个回答硬得多 [N02]。
- **会改什么：** 多一行描述量 F1（选择臂减修正臂）和 F2、F3。主终点、关键次要终点都不变 [N02]。
- **为什么要现在定。** 选择臂的误差事后可以从留存的标量里查出来；**修正臂的输出不在菜单里，标签合上以后补不回** [N02]。
- **花费：** 用开发集已有的标签拟合，不多读留出。供窗取全部开发集可替换窗，按车速取最近 201 个；每个供窗的误差用折外的先验算 [N02]。两条臂的动作在接标签前封存。不训练、不占卡 [N02]。
- **不做会丢什么：** 论文里“更强的选择器也胜不过直接修正”，或者相反，只能靠已经看过结果的格来说 [N02]。
- **不许它拖后腿。** 接标签的其他前件齐了，它还没有验收，就不等它，这一项记“未做” [N02]。

我建议做 [N02]。Wayformer nuPlan 留出离读取更近，这一项不加进去，免得拖慢它 [N02]。

## 六　开标签之前必须齐的

- 三颗开发集评分、Δ_MTR 锁定、三个策略终拟合并冻结 [C04][C05]。
- 留出输入建好，键双向比对零差 [C26]。
- 六套账齐，本机缓存与原账逐位相同 [N02]。
- 用真实留出账、造的标签，由正式启动器从头到尾跑一遍全量 [C28]。
- 实跑走查与易逝证据清单两件，由我写；构建、前向、接标签各由负责人另批 [N02]。

## 七　签字时请确认已知的结果

填“已知”不影响 12 月 3 日的登记，只决定新增描述量怎么标 [N02]。我按台账预填，请改正 [N02]：

| 结果 | 预填 |
|---|---|
| AutoBot nuPlan 留出 | 已知 [N02] |
| 五个模型的 WOMD 首读 | 已知 [N02] |
| Wayformer nuPlan 开发集 | 已知 [N02] |
| Wayformer nuPlan 留出 | 未知 [N02] |
| MTR nuPlan 开发集的任何评分 | 未知 [N02] |

**请签的一句** [N01]：

> 同意 MTR nuPlan 留出口径页 12 月 29 日定稿第一至四节与第六节；第五节多冻一对臂：〔做／不做〕。第七节预填〔无误／更正为……〕。本签字不放行留出构建、前向或接标签。

SUPERSEDED-OK SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md 由本件接替 [N01]

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md | c9d52c6e4bd1d0f533581b6ad0700332d98e97928072e220c4d05e63f0a1681b
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 199 | contains "Keep primary N6 minus C-med, key secondary S minus N6, and descriptive S minus C-med."
C03 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "calculate and lock that scale before computing or seeing any formal or certificate policy gain"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "整份重建哈希选中的 243 段录制"
C07 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 5 | contains "做"
C08 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 8 | contains "同意"
C09 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 11 | contains "同意"
C10 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 5 | contains "同意"
C11 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 11 | contains "同意"
C12 | line | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | 10 | contains "留"
C13 | output | T5\cl1345_ndp_t1_cl176_coordinator_20261225\OWNER_MTR_NUPLAN_FOUR_ITEMS_20261225.txt | regex 我同意照新写法 | exactly 1
C14 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3_r2.md | 20 | contains "Scope decisions still required"
C15 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 62 | contains "21=cached anchor speed"
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 228 | contains "速度用缓存的锚点自车速度"
C17 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 61 | contains "with every fitted policy's choices and thresholds, every support and membership"
C18 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 186 | contains "moved = t[row].astype(np.float64) - shift"
C19 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 112 | contains "原生首选也取正式账的"
C20 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 229 | contains "SeedSequence([20261208,7"
C21 | line | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 16 | contains "SeedSequence([20261208,7"
C22 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 110 | contains "没有合法替换的窗记零"
C23 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 89 | contains "两者只差舍入"
C24 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3_r2.md | 18 | contains "They do not establish a bound for the translated policy arms"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 58 | contains "41f9583d"
C26 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 57 | contains "a81ef6cd"
C27 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C28 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 130 | contains "由正式启动器跑一遍全量"
N01 | nocode | 本件的定级、收件、性质与请签的句子
N02 | nocode | 我的判断、补读记录、口径选择与建议
```
