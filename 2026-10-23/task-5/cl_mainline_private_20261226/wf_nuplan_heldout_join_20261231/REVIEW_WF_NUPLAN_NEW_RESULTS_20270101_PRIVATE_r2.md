# Wayformer nuPlan 留出如何改变三项审计
Tier 3 - 用错误起点解释留出差会误写决策收益和跨模型结论。仅供负责人和主线总表在原账户内使用，禁止外发 [C1][C2]。
Action: none

## 先给判断

**S 在选定的窗上能选到更好的替换，但它相对强直接修正的优势在本次留出上仍未分出。** 第一个问题固定出手窗后比较动作，第二个问题比较两套各自选参的策略。论文用这两句串起审计。71.91% 放在审计一开头，紧接 2.03% 与相对原生的净改善。若把前者写成可归因的比例，把后者写成部署增益，都会答错问题 [C3][C4][C5][C6][C7][N01]。

基于原账户已收的三份**汇总**重新计算，未接站、未开标签、未看逐窗值，未替代 Claude Code 的独立复算与读后补带。第七版 §1、§4.3、§6 及 12 月 26 日八格复核给出历史对照。假设与推理台账第 1523154 起的段落已明确原生上界与校准收益混用的问题。下文把以往主张、此次实测和读后算术分开 [C3][C4][C5][C2][C8][C9][C10][C11][N01]。

## 一　同一起点下，换掉什么还剩多少

Wayformer 留出有 4,817 个有效窗、243 个录制、243 个车日。全窗按录制内窗、日内录制、日和三颗依次等权。两套带依次是车日和双向聚类的名义 98.75% 描述带。误差为三秒最高分轨迹 ADE，正数为前者减小的误差 [C1][C12][C3]。

| 同一个校准起点 | 改善 mm | 占校准菜单上界 | 车日带 | 双向聚类带 |
|---|---:|---:|---:|---:|
| 对真实未来事后择优 | 54.138 | 分母 | — | — |
| 对供体伪目标各自重新择优 | 38.930 | 71.91% | 69.84% 至 73.98% | 69.03% 至 74.79% |
| 冻结策略 S 对真实未来 | 1.097 | 2.03% | 0.61% 至 3.45% | 0.14% 至 3.92% |

表中带对应比值。真实与伪目标支持相同。原生预测 P、实际目标 y、校准输出 C、供体 d。供体按异车日、速度层和原生误差名次匹配，用其整段原生残差 P_d − y_d 除以自身 ADE，再乘本窗校准 ADE，最后从 C 减去。每窗每个伪目标重新选最优，含不动，20 次结果等权。因此整段残差的帧间相对幅度也被换入，本窗菜单、误差尺度和匹配条件还在。该构造仍用到了真实未来。不能把保留比解释成纯几何份额、无关场景份额或可部署收益 [C13][C6][C4][C5]。

**必须同时给对比的另一面。** H_C − H′_C 为 15.207 mm，车日带 [13.249, 17.165]，聚类带 [10.008, 20.406]。事后上界在换方向后仍大，且对换方向有清晰响应。后一句也只限这项构造，不把差值称为可学习信息。WOMD 的 Wayformer 0.732 和 AutoBot 0.791 用原生菜单。本次 0.7191 用校准菜单。三者作方向上参照，暂不作同口径复制或差异检验。对齐时还要看供体支持、匹配、种子先求比再平均还是合并后求比、场景与车日权重 [C2][C8][C5][C6][N01]。

**关门与强制替换。** 关门窗贡献的事后机会 24.099817 mm，开门窗强制替换代价 0.000227 mm，实选落后同窗事后最佳替换 28.940706 mm。合计 53.040750 mm。中间量只作记账。令 M 为该窗强制换一次的最好改善，中间量等于开门指示乘 max(0, −M) 的均值。即便有很多候选，它们也可全都等差于不动，候选数量本身没有小代价的保证。这三项不分解可学习空间 [C4][C6][N01]。

## 二　选参和起点会改变哪句话

| 全窗，mm | 相对原生 | 相对 C-med | S 相对该臂 |
|---|---:|---:|---:|
| C-med | −0.871 | 0 | +1.097 |
| N6 | −0.419 | +0.453 | +0.644 |
| 独立选参 CG(F0) | −0.131 | +0.740 | +0.357 |
| 同参 CG_S | −3.033 | −2.162 | +3.259 |
| S | +0.225 | +1.097 | 0 |

对照之间的差按同一组窗与权重计算。全精度 N6 为 −0.418503488663 mm，所以三位小数用 −0.419。C-med 的损失幅度相当于 S 相对校准改善的 79.44%，这是点值相消的比例，没有识别同一批窗上的补偿机制。相对原生的四条带待独立补算，未用边际带拼凑。CG(F0) 与 CG_S 的点差为 2.902 mm，反映两套配置的合差。独立选参对照才回答主比较 [C3][C1][C10][C14]。

**范围收窄。** 上表点值只对全窗成立。限可换的 3,292 窗、236 个车日，CG(F0)、N6 相对原生分别为 +0.396、+0.211 mm，S 为 +0.931 mm。换分母后直接修正的符号变了。不能写成“不换对象在这格都没用”。三成事前预测按可换窗 G/H = 0.52523% 触发，用全窗 S − CG = +0.35662 mm 判方向符合。既有统计带含零，且触发值远离三成，不验证这个切点，也不把未触发解释成反号 [C3][C10][C15]。

## 三　能选动作，能否超越强对照

| 比较 | 点值 mm | 车日带 | 聚类带 |
|---|---:|---:|---:|
| N6 − C-med，原主终点 | +0.453 | [−0.300, 1.206] | [−0.179, 1.085] |
| S − N6，关键次要 | +0.644 | [0.106, 1.182] | [0.061, 1.227] |
| S − A-S，固定 S 的实际门 | +1.070 | [0.230, 1.910] | [0.268, 1.873] |
| S − CG(F0)，论文主对照 | +0.357 | [−0.176, 0.889] | [−0.324, 1.038] |
| S − CG_S，仅同参诊断 | +3.259 | [2.427, 4.091] | [1.985, 4.532] [C3][C14] |

A-S 在 S 开门时取合法替换的等权平均误差，关门窗补零。1.070 是全窗贡献，不能写成每次出手多赚 1.070。A-S 自身相对校准只有 +0.026 mm。AutoBot 留出同窗比较为 +7.076 mm。两个留出格共用录制。相对难度门的两套比较在 Wayformer 上均含零。WOMD 与 nuPlan 的 Wayformer 对 N6 均见正向证据，CG 在 nuPlan 未分出。没有直接检验两个数据集的差。Δ_WF 约 2.488 mm 是开发参照，主终点与关键次要的两种带上端均在其下 [C3][C2][C12][C1][C14][N01]。

## 四　检验假设之前先换一个分母

假设乙把模型强弱、校准和 N6 特有的修正混在了一起。令 B 为 C 相对原生的改善。两种点值比的差为 **B × W2 / [(B + W1) × W1]**，可由 W2 = W1 − W4 直接相减得到。共同校准 B 为正且 S 领先时，总收益比会向 1 靠近。即使 N6 没有额外收益，B 也能把第一列抬高。首列适合回答整套输出修正得到多少，次列适合问共同校准后还有多少。两列都不能作因果占比 [C2][C10][N01]。

| 全窗，读后点值 | N6 与 S 相对原生之比 (B+W4)/(B+W1) | 相对共同校准之比 W4/W1 |
|---|---:|---:|
| AutoBot WOMD | 94.8% | 92.7% |
| Wayformer WOMD | 64.9% | 28.9% |
| MTR WOMD | 79.7% | 34.7% |
| NDPNet WOMD | 5.3% | 15.7% |
| DenseTNT WOMD，沿用 K6 例外与原保护 | 131.8% | 144.7% |
| AutoBot nuPlan 留出 | 81.6% | 40.0% |
| Wayformer nuPlan 留出 | 分子负，分母仅 +0.225 mm，不作份额解释 | 41.3% [C3][C10] |

除 Wayformer 留出用未舍入汇总，其他格从第七版展示值换算，均为近似描述。AutoBot 留出 14.264 + 2.530 + 3.794 = 20.588 mm 三笔依次为校准、N6 超过校准、S 超过 N6。仅第一笔即占 69.3%。两格 nuPlan 的 40.0% 与 41.3% 很接近，而原生起点的读法完全不同。不能从两个点数宣称相同；Wayformer 的 W4 带还含零。主表建议并列 B、W4、W2 与相对原生净值，两个比值放读后分析，分母很小或过零时回到毫米。尚无独立的强弱定义与跨模型直接对比，暂不写“弱模型的改善主要是可修正偏差” [C3][C2][C9][C10][N01]。

假设甲也保留为探索。14 位与 31 位同时改变模型、超预算条件和候选数。分档可描述同一模型中 S 对不同对手的变化，不能隔离改变预算本身的效应。先看共用录制上各格原定分档，区分 S 自身变好和对手变差。没有直接端点差带时不按两档各自显著性比较 [C2][C7][C11][N01]。

## 五　论文段落与工作次序

> On the held-out nuPlan recordings, the mean hindsight gain for Wayformer was 54.14 mm relative to the calibrated prediction. Substituting speed- and error-rank-matched residuals from other vehicle-days, rescaling them to each window’s calibrated error magnitude and reselecting a swap in hindsight preserved 71.91% of this gain. The mean ceiling still fell by 15.21 mm. The frozen selector S realized 2.03% of the original calibrated ceiling. Calibration increased error by 0.871 mm relative to the native prediction, so the 1.097 mm gain over calibration translated to a net gain of 0.225 mm. Both direct corrections, N6 and CG(F0), had negative point gains relative to the native prediction across all windows. With its intervention windows held fixed, S improved on uniform replacement by 1.070 mm. Its gain over N6 was 0.644 mm. Its gain over the independently tuned CG(F0) was 0.357 mm, with both nominal 98.75% intervals spanning zero. [C3][C4][C5][C13][C6][C10]

主表保留两种带和登记次序，伪目标与校准菜单标明为补充分析，CG(F0) 是看该格评分前追加的描述对照。供体比仅限制对上界的解读，不能跟兑现率相减推断信息价值 [C1][C6][C14][N01]。

MTR 四条已按批准原文逐条登记，原三成规则不变。第四条按两比较各有车日与双向聚类上端、共四个上端理解。第二条按三颗共同有供体的可换窗计，不能把本次 Wayformer 全窗的比值直接当作其分母。补充 04 的直接修正输出超出菜单，预先封存优先于继续解释现有点值；到时若其他留出条件齐而它未验收，依签页记未做。开发标签的条件授权不含 MTR 留出 [C16][C17][C18][C19][C20][C21][N01]。

[可复算程序](point_contrasts_20270101.py) · [汇总运算记录](point_contrasts_20270101.txt) · [首份详细分析及图](WAYFORMER_NUPLAN_CG30_AND_AUDITS_20270101_PRIVATE.md)。仅复核既有输出，首次数表解析因 MTR 标签加粗而中断，改为去掉 Markdown 加粗记号后按原值全部重算。没有新训练、模拟或重抽 [C9][C10][C1][N01]。

```claims
C1 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\WAYFORMER_NUPLAN_CG30_AND_AUDITS_20270101_PRIVATE.md | 02d32d12290b0c1ad001a62a9427b8f660d83564ab81b7bd571aa540a4f870de
C2 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C3 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0016_10.4.42.241\stdout.txt | 16b2f00eb7d6065d5336187bb9d13becf9c6e7689a380175a9fd1fa46a74265c
C4 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0018_10.4.42.241\stdout.txt | 89f19aeb94a3680c6c97c13d9f060a9f0adea0fd8ff11fde8c4214eacf3411e2
C5 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0019_10.4.42.241\stdout.txt | 764c8bc3b692c71fc9a70216c031b28ea2ddced5751075ace144c318f125b134
C6 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C7 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\READING_WF_NUPLAN_HELDOUT_20270101.md | 3fe2f450e5a8e8f7a121b32c0841544bfb1857948007741842d46cdea9b92268
C8 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_EIGHT_RECHECK_20261226.md | c5bed9f5744df776d1138cdca0df4857e7170bc4cc2cb892fc34360c72b9e1af
C9 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\point_contrasts_20270101.py | 1cff64730a4eadac2769e5c7bc3d4e93f5fbcef6ac286741a38bdd2a64fd51e6
C10 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\point_contrasts_20270101.txt | ad5f9bb10701b9101ba8cf39b3b3c901bd81f1f1dcc0455ecf02b3707fb17653
C11 | sha | T5\cl_mainline_private_20261226\mtr_nuplan_heldout_20270101\DISPATCH_CC_WF_READBACK_MTR_PREFLIGHT_20270101.md | 909d237580c96e231fffb719aa00cb9dec5d9ded3a88bb418e8febb6335336b6
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C13 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C14 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C15 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\REGISTRATION_NUPLAN_CG30_20261231.md | a7730a1d830e91bdcb62ddfeea3a757148ee47251c1ead6299c09cf03acad8de
C16 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\MTR_NUPLAN_FOUR_PREDICTIONS_ORIGINAL_20270101.txt | 51bec5265eb9017c629151dc7368d4f30556b7aa73ffc98000458441087dcf6e
C17 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\REGISTRATION_MTR_NUPLAN_FOUR_PREDICTIONS_20270101_r2.md | 3fca8cb5891d1457a07282af65668bb0fcf8fb91eef934e49062b52a87c5aa67
C18 | sha | T5\cl_mainline_private_20261226\mtr_nuplan_heldout_20270101\PUSH_MTR_REGISTRATION_20270101.txt | c317a170a852b99be8a0aed22500086dcf1f55a1c6403d1c97ccb0d8312dcd03
C19 | sha | T5\cl_mainline_private_20261226\mtr_nuplan_heldout_20270101\APPROVAL_THREE_ITEMS_20270101.md | 477ef3cdccaa011a588b7bb6fcfc6b59388a9f4dcc8117bdb125c9a435f5e015
C20 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C21 | sha | T5\cl_supp04_paired_futures_20261229\mtr_nuplan_s5\s5.py | ace72d4270447c20bc7b318678b2e59d7743c6e4f1e2410a1b5a93b5c607e5d8
N01 | nocode | 原账户内部判读、代数恒等式、论文建议及口径限制。未访问新评价资料。
```
