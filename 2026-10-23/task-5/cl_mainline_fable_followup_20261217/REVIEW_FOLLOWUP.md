# 换对象多改善了多少，少受了多少损害？
Tier 1 - 分组净值容易被误解为逐窗机制。依原权重复算，标明可识别范围。
Action: none

**结论。** AutoBot 的 nuPlan 留出集上，S 相对 N6 的 +3.794 mm 中，+3.465 来自 S 实际换对象的窗口，+0.329 来自 S 保留校准输出的窗口。能确定收益落在哪里。至于多获得的改善和少承受的损害各占多少，现存汇总缺少逐窗损失相对校准的正负分量。**撤回把 22% 解释为 S 避免 N6 错误的比例。** [C23] 1–37，[C26] 5–16，[C21] 2–4

2026-12-17 台北时间 21:42–21:46，我把上次漏掉的 +7.076 mm、原对照定义和全部主要拆项补给了 Fable 5.2。一次官方 API 请求，返回模型与请求相符，正常结束。以下区分外部意见、独立复算及建议写法。[补充材料](QUESTION_FOLLOWUP.md) · [回答原文](ANSWER_FOLLOWUP.md) · [API 回执](RECEIPT_FOLLOWUP.json) [C01] 5–45，[C24] 2–10、27–30，[C30] 1–3

## 1　先区分两个对照

记 C 为冻结校准，N6 为不换对象的一次前向修正，S 为查询合法替换菜单后择优、决定是否出手的策略。两者各有出手规则。P−Q 表示 Q 的三秒首选轨迹 ADE 减去 P 的 ADE，正值为改善。以下均为 mm，按原 4,817 个窗口、243 日的分层权重算全体贡献，先在各训练种子内分组，再等权合并。组内没有重新归一。[C04] 58–66，[C05] 29–42，[C07] 22–25

| 问题 | 已有答案 | 推断边界 |
|---|---|---|
| S 已决定出手时，选哪个动作有差别吗？ | S 比 U 好 **7.076**。U 在相同窗口对全部合法替换逐个评分，取等概率精确均值，其他窗回 C。 | 看过开发数据后设计的次要描述。日级、双向聚类名义带向外取整为 [4.776,9.376]、[3.918,10.234]。[C04] 145–147，[C06] 33–34，[C08] 10–13 |
| 和较强的 N6 比，S 好多少？ | **3.794**。两条名义带 [1.981,5.608]、[1.755,5.834] 都在零以上，均含 Δ=3.185。 | 原关键次要比较。两种带均为名义 98.75%，无新增总体保证。[C10] 25–28，[C07] 23–25 |

U 相对 C 为 −0.752。固定 S 的出手窗口 A，7.076 = 3.611（N6 对 U）+ 3.465（S 对 N6）。全体 3.794 = 3.465 + 0.329（S 不出手的窗口 Z）。两个等式使用不同参照及窗口集合。7.076 可以回应“只是挑对了窗口吗”，不能当成超过 N6 的数值，也无法区分避开有害替换、选对步长与识别语义上重要的对象。[C11] 4–10，[C15] 第 1 行 tables，[C26] 5–9，[C23] 16–22

## 2　Fable 的建议与我核过的分解

取每个种子、每个窗口的 X=S−C，Y=N6−C，D=X−Y。令 t⁺=max(t,0)，t⁻=max(−t,0)。共同弃权基线取 C。逐窗恒等式为 [C23] 5–14，[C25] 14–27

> D = (X⁺ − Y⁺) + (Y⁻ − X⁻) = a + b。

- **a 表示多取得的改善**。两臂均好于 C 时，差值全部在这里。两臂都差于 C 时为零。[C23] 7–9
- **b 表示少受的损害**。两臂均差于 C 时，谁更接近 C 谁占优。若 S 比 C 好 2、N6 比 C 差 3，则 S 的 5 可分为额外改善 2 和少损失 3。反过来取负号。[C23] 7–9，[C25] 14–27

由于 a、b 同号或有一项为零，S 胜出窗的毛增益为 E[a⁺]+E[b⁺]，反向代价为 E[a⁻]+E[b⁻]。二者之差才是 3.794。定义 h_S=E[X⁻]、h_N=E[Y⁻]。净少损害为 h_N−h_S，净多改善为 3.794−(h_N−h_S)。例如 Z 上 X=0，0.329 是 N6 损害扣除 N6 改善后的余额。即使 S 在 A 里换了对象，也仍可能只是比 N6 少犯错。[C23] 7–22、35–37，[C26] 5–9

**一个可手算的反例。** 用 R 表示 A 内去掉大位移组的窗口。在 R 内已知 X=+1.560、Y=−0.518、D=+2.078。下列每一对是两类窗口各自对全体的加权贡献 (X,Y)，可以逐列相加。[C25] 87–110，[C26] 14、32–37

| 构造 | 第一类 | 第二类 | 同样的 2.078 来自哪里 |
|---|---|---|---|
| 甲 | (+2.128,+0.050) | (−0.568,−0.568) | 第一类两臂都好，全部来自额外改善。[C26] 33 |
| 乙 | (−0.050,−2.128) | (+1.610,+1.610) | 第一类两臂都差，全部来自少受损害。[C26] 35 |

两例连每类的 D 都相同。把同一构造用于各颗的两个出手组，也能保持所列分组净值及 U 相关总量。例子仅证明这些算术汇总不足以唯一确定解释，未拟合所有位移、原始场景、统计带或其他分组。[C25] 87–110，[C26] 32–37

## 3　已有实验还能多回答一个问题

**如果允许事后知道各组均值，逐组决定保留 N6 还是退回 C，能追回多少差距？** 我用公开汇总直接枚举，未调用预测器。G 为各颗 S 出手窗内，S 与 C 的输出距离严格高于本颗 80% 分点的组，R 是其余出手窗，Z 是 S 弃权窗。分组依据为位移，未按实际收益排序。[C05] 31–42，[C09] 10–21，[C27] 1–38

| 留出组别 | S−C | N6−C | S−N6 | 事后只允许整组二选一 |
|---|---:|---:|---:|---|
| G 大位移 | 4.764 | 3.377 | 1.387 | 保留 N6 [C26] 14 |
| R 其余出手 | 1.560 | −0.518 | 2.078 | 退回 C [C26] 14 |
| Z 弃权 | 0 | −0.329 | 0.329 | 退回 C [C26] 9 |

**三组共 8 种组合。** 最佳组合追回 0.847，S 仍领先 2.947。进一步让每颗种子分别选择，共 9 格、512 种组合，最佳组合追回 **0.852**，S 仍领先 **2.942**。08 在 R 的 N6−C 贡献约 +0.0155，单独保留它解释了两次的微小差别。[C26] 10–16，[C28] 2–4

这是一个**事后描述性比较**。0.852 是限定九格整组切换时最多可追回的净差，同时也是逐窗 N6 相对 C 的毛损害 h_N 的下界，因为每格先抵消正负值只会少算损害。分组继续细化可能追回更多。2.942 不能当作 S 纯粹多取得的改善下界。组别依赖 S 输出，取舍看过留出结果，不主张可以单次前向部署。WOMD 的 R 组 S−N6 为 −0.609，不能把留出上的格局推广到其他域或架构。[C23] 24–39、53–68，[C12] 10–16，[C27][C28]

## 4　哪些界能保留

- **有把握的最低量。** Z 上 S 恒等于 C，故全部 S 胜出窗中，相对 N6 少受的损害 E[b⁺] 至少为 0.329 mm。0.329/3.794=8.67% 和 3.465/3.794=91.33% 是净差在两部分窗口的分布。两项都不能直接当机制比例。[C23] 26–37，[C26] 5–16
- **反向代价确实存在。** 我另外核了已公开的模态分组。08 中，首选模态编号改变、所选轨迹最近的原生模态也偏离原先首选的组有 193 窗、126 日，S−N6 对全体贡献为 −0.241334。仅这一格就推出逐种子逐窗 E[D⁻]≥0.08044，E[D⁺]≥3.87460。没有反推被抑制格，也不把不同分组的界相加。[C05] 71–81，[C16] 第 1 行 systems 下 08 的 cells.11，[C31] 93–106、131–163，[C32] 688–713，[C33] 53，[C26] 26–31
- **修正 Fable 的一个表述。** 若说“净差恰好全部是额外改善”，需 h_S=h_N。h_S>h_N 时，额外改善还抵消了 S 多承受的损害。现有汇总可得 h_N≥0.852，无法确定 h_N−h_S 的符号。[C23] 13、26–29、51，[C26] 10–18
- **补充界限，仅供方法核对。** Fable 提议检查输出距离。原脚本中每毫米收益等于组贡献除以加权距离。逐颗还原后，A 上 S 对 C、S 对 N6 的距离总贡献分别为 45.896、43.750。由反三角不等式并计入原容差，h_S≤19.787。A 内胜出收益 E[1_A D⁺]≤(43.750273+3.465039+0.000001)/2。Z 内的胜出收益全部属于少受损害，且至少 0.329124。因此 E[b⁺]/E[D⁺] 至少约 **1.37%**，界很宽，不建议放进主表。以上针对固定样本，均无新统计带。[C23] 29、39，[C05] 33–35，[C31] 10–13、65–80、113–141，[C29][C30] 4–11

## 5　建议论文保留的句子

> 对 AutoBot 的 nuPlan 留出集，固定选择策略的出手窗口后，所选动作相对合法替换的等概率平均使总体 ADE 降低 7.076 mm。相对一次前向修正，选择策略的总体净改善为 3.794 mm，其中 3.465 mm 位于实际替换的窗口，另 0.329 mm 位于保留校准输出的窗口。分组结果表明，一次前向修正在部分窗口集合中平均劣于校准。现有汇总无法确定两策略的净差中有多少来自更大的改善，有多少来自较少的损害。[C04] 145–147，[C06] 33–34、55，[C26] 5–16

**对执行安排没有影响。** 不重开留出，不追加实验或审批。若未来某次已获准汇总本就提供相应字段，净拆分只需每颗一个差 h_N−h_S，分别保留两项更便于核验。完整毛拆分再需要 E[a⁺]、E[b⁺]。各正负部先逐窗取，再依原权重汇总。估计带还要保留原配对和聚类结构。[C23] 84–89，[C25] 14–27

复算在 T5 用 Python 3.9.13 标准库按各脚本首行调用，无随机抽样。输入为正式汇总及其原始计算定义。[逐项复算](VERIFY_GAIN.txt) · [整组选择枚举](GROUP_CHOICES.txt) · [几何界](GEOMETRY.txt) [C15][C16][C17][C25][C26][C27][C28][C29][C30]

---

```claims
C01 | sha | T5\cl_mainline_fable_followup_20261217\QUESTION_FOLLOWUP.md | e33f3a8fa9effd2471f0d5937e5d7e1eb8a18b97ba0e87aaab8daff92f343dab
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C06 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C07 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C08 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C09 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C10 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C11 | sha | T5\cl_mainline_fable_after1318_20261217\WITHIN_GATE.txt | 3edce01a2eddb794377d311a91a84174c123325a256e5124209abab8cb4be190
C12 | sha | T5\cl_mainline_fable_after1318_20261217\CHECK_FABLE.txt | 7600df712eca3879a2a53c2b9690587489312904d37f8993eac0695ebd98002b
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C21 | sha | T5\cl1303_keyan10_mainlines\paper\DISTRIBUTION.tsv | 998ddf193878b3025d1f2d363715ea3295a25a706fc25baacb3b7e27f9dd3a0e
C23 | sha | T5\cl_mainline_fable_followup_20261217\ANSWER_FOLLOWUP.md | 94ebf4399b4f3aa19f7b3d7a47ca1db403fe732d027803c9ef315089e2cc068f
C24 | sha | T5\cl_mainline_fable_followup_20261217\RECEIPT_FOLLOWUP.json | e91bc95400d24924b1f54d15158a6acf4fcad197218ac28b209ea7fa07dea565
C25 | sha | T5\cl_mainline_fable_followup_20261217\verify_gain.py | 6de6b11e633b3a2e483a048aed1b413b8a933c6f89c3a898bbe2db61bf709364
C26 | sha | T5\cl_mainline_fable_followup_20261217\VERIFY_GAIN.txt | ed648a78c414fa8f116294733a50b04a38d59417e7cdd13614ce1420847e030c
C27 | sha | T5\cl_mainline_fable_followup_20261217\group_choices.py | 75ee47fa1240284b84b14a5c565f7832fa7cebfd97d6ec8f252abc9da130ec38
C28 | sha | T5\cl_mainline_fable_followup_20261217\GROUP_CHOICES.txt | bdc1da3a8f4feeff7f7e7c93b3728772e810f2379548433f8e64d3888e94f612
C29 | sha | T5\cl_mainline_fable_followup_20261217\geometry.py | 431116f4c52af20ffd8a8b63c45d92f6b3c0d15caeda020ce59d4b4b34d7ce51
C30 | sha | T5\cl_mainline_fable_followup_20261217\GEOMETRY.txt | f84bf0e321c514b890c46715d335099064f783318411590f2399dc5297fe373d
C31 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C33 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_entry.py | a7ada609a47539c7a81753bad55889052fc9669e280a27dad9a9e3542e33fbf3
```
