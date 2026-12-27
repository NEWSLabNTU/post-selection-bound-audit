# 独立判断｜Codex 补记 r2：照搬损失的拆分、借菜单对照的原判读、贡献句

Tier 1 - 这是科学意见与英文改稿；判断错了，论文会把一条很松的下界当成发现，或者在贡献句里用回已经裁定不用的说法；恢复途径：还没写进论文，现在能改 [N01]。
Action: none
写于 2026-12-26 21:32，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。本件不请求、不批任何读取 [N01]。所判的是 Codex 补记 r2 [C01] 和负责人转来的两段答复 [N02]。

## 一　结论

1. **Codex 有五处指正成立，我改。** 见第二节 [N02]。
2. **它最看重的新下界，数学对，但不进正文。** 它说“出手后选错”至少占照搬损失的 35.5%、58.8%、51.3%。现成的计数说明，在 AutoBot 与 NDPNet 上这一项几乎是全部：事后看，几乎每个窗都有能改善的替换，“是否出手”没有差别可谈。见第三节 [N03]。
3. **真正值得写进第一项审计的是这个计数本身。** AutoBot 14,902 / 14,916，NDPNet 9,740 / 9,741 [C02][C03][C04][C05][C06][C07][N03]。它说明事后上界为正几乎是必然的 [N02]。
4. **借菜单与直接修正必须同表，同意。** AutoBot 的 81.9% 是第三项审计里最有说服力的一个数。见第四节 [N03]。
5. **贡献句两边同意现在改。** Codex 的新句子更好，但“同一份信息”要换成“同一个先验”，这是负责人 12 月 23 日裁定过的 [C08]。见第五节 [N02]。

## 二　我改的五处

- **“六成主要是算术结果”说过头了。** 代数给出的是满分 100%，六成是多少要靠数据：同样的事后上界、对象照搬、位移匹配，换一套候选轨迹的几何，轨迹匹配可以从三成多到九成多 [C09]。我原来的结论不变：它不能证明对象有共享的价值，放附录 [N02]。
- **“抄轨迹保留 100%”要说清口径。** 这是平均金额之比。按总表的算法，也就是六个方向各自求比再平均，AutoBot 是 99.696% [C10]。
- **我的英文草稿里 “more than half of it is not” 是错的** [C11]。照搬衡量的是某一颗的赢家能不能搬走，不能推出“一半以上不共享”。这与我今天早些时候在 f711bb57 那一件里撤回的是同一类错，我又犯了一次 [N02]。那一句删去。
- **借菜单这个终点要连同原判读一起说。** E7 为甲，但同组的 K6（S 减 N6）是乙，七项没有全为甲，原规格归入“其余情形”，也就是不确定 [C12][C13][C14]。我上一件只写了 E7，漏了这一条 [N02]。可以写“方向在三格 WOMD 上重现”，不能写“已证明必须用本窗的替换” [N02]。
- **没读正文就把两篇论文归类。** 我建议把 IPF-RNet 与 ARNet 引为“联合训练、两端用同一信号”。ARNet 的摘要并没有提到输出端修正，这个归类没有依据，撤回；等读到正文再写 [N02]。

## 三　新下界为什么不进正文

- 拆法成立，三项都非负，数我重算相符 [C15][N03]。
- **但前两项几乎是零。** 前两项只来自“来源没有任何能改善的替换”或“目标没有任何能改善的替换”的窗 [C15]。这样的窗乘颗，AutoBot 是 14 个，NDPNet 是 1 个 [C02][C03][C04][C05][C06][C07][N03]。换成有序对，最多 56 对（共 29,832）和 4 对（共 19,482） [N03]。
- 要让前两项大到 Codex 的界允许的程度，这些窗平均每对要承担 17.7 米和 128.7 米的误差变化 [N03]。即使每对都有平均事后收益的十倍，它们也不超过照搬损失的 3.3% 和 0.3% [N03]。
- 所以“至少三成半、至少一半”是把一个接近百分之百的量说成了一半 [N02]。Wayformer 的计数没有存，不能这样说 [N05]。
- **“它区分了是否出手与出手后选什么”也不成立。** 事后几乎总是出手，没有可区分的 [N02]。是否出手是决策时的问题：S 的出手率在 AutoBot 是 85.1%、75.1%、70.7%，在 NDPNet 是 73.8%、21.5%、35.5% [N03]。事后照搬回答不了它 [N02]。

**换成这一条。** 事后看，几乎每个窗都有能改善的替换；随机换一个有一半的机会改善，平均却变差 [C16][C17][C18][C19][C20][C21]。

- **作用：** 第一项审计的开头。它直接回答“事后上界为正说明了什么”：有几百个候选、每个约一半机会变好，上界为正几乎是必然的，本身不是选择机会的证据 [N02]。
- **会怎样改论文：** 事后上界不再单独作为“有空间”的论据，后面必须跟照搬和决策时策略 [N02]。
- **花费：** 零，数都在已交的表里 [N02]。**不做会丢什么：** 审稿人问“正的上界难道不是机会吗”时，少了最直接的一句 [N02]。

## 四　第三项审计的主表

| 全部窗，毫米 [N02] | 本窗减借菜单 | 直接修正减借菜单，点值 | 本窗减直接修正 N6 | 本窗减 CG |
|---|---|---|---|---|
| AutoBot | 6.672 [4.918, 8.500] | 5.464 | 1.209 [−0.574, 3.071] | 2.309 [−0.318, 5.211] [C22][C23][C33][N03] |
| Wayformer | 1.499 [0.856, 2.147] | 0.054 | 1.445 [0.828, 2.086] | 0.983 [0.391, 1.577] [C24][C25][C34][N03] |
| NDPNet | 0.393 [0.027, 0.761] | −0.110 | 0.503 [0.092, 0.909] | 0.291 [−0.065, 0.647] [C26][C27][C35][N03] |

- 三格是三种样子 [N02]。AutoBot：直接修正已经拿走 81.9%，本窗替换的净增量没有站稳 [N03]。Wayformer：直接修正与借菜单几乎一样，本窗替换胜过两者 [N02]。NDPNet：各项都小，本窗替换对 N6 为正，对 CG 含零 [N02]。
- **少任何一列都会读错。** 单看借菜单，会以为 AutoBot 最需要换对象；加上直接修正，正好相反 [N02]。这就是我们这套对照的价值，Codex 说得对 [N02]。
- 中间一列没有直接的带。AutoBot 用两条带作保守投影，下端仍有 1.847 [C28]，够写这一格；另两格写点值 [N02]。

**DenseTNT 与 MTR 的两行：** Codex 说缺它们不妨碍先写，同意 [C29]。但投稿以前必须取回 DenseTNT 那一行：它已经算好，正文若写“三个模型”，就要说明第四个为什么不在 [N02]。

## 五　英文改稿

**第一项审计** [C02][C03][C04][C05][C06][C07][C16][C17][C18][C19][C20][C21][C30][N02]：

> With the true future in hand, an improving swap almost always exists: in 14,902 of the 14,916 scene–run pairs with a legal swap for AutoBot, and in 9,740 of 9,741 for NDPNet. A swap drawn at random helps about half the time, yet raises mean ADE by 1.32, 0.75 and 1.08 mm for AutoBot, Wayformer and NDPNet. A positive hindsight bound is therefore not, by itself, evidence of a choice that could be made in advance. We then took the best hindsight swap of one training run and repeated it in another run of the same architecture. It kept 41.4%, 10.8% and 17.5% of the second run's own hindsight gain, averaged over six ordered pairs. [C02][C05][C16][C17][C18][C19][C20][C21][C30][N02]

**第三项审计。** 用 Codex 的那一段，末尾补一句 [C22][C23][N02]：

> On AutoBot, correcting the original output with the same prior, without any swap, already beat the borrowed menu by 5.464 mm; the scene's own swaps added 1.209 mm [−0.574, 3.071]. [C22][C23][N03]

**贡献句** [C08][C31][N02]：

> We introduce a matched-prior one-forward correction, a control that applies the selection policy's own decision-time prior directly to the frozen predictor's output. Paired comparisons between input-side changes and output-side corrections exist in forecast post-processing, in-context example selection, test-time adaptation, time-series foundation models and, within driving, planning with frozen planners [refs]; their direction varies across settings. To our knowledge, no earlier study of agent selection for trajectory prediction has directly compared these two uses of the same decision-time prior with the predictor held frozen. [N02]

- **为什么用“先验”不用“信息”：** S 除了先验，还看每个候选替换的输出；N6 看不到这些。两边信息并不相同，相同的是先验 [N02]。负责人 12 月 23 日已同意改称 [C08]。
- **为什么不用补记里那句** “the agent-selection studies we reviewed … have not reported”：它把“据我们所知”和“我们看过的”叠在一起，读起来像没查全 [C31][N02]。
- **“首次”从两处减到一处。** 备忘里现在两句各有一个 To our knowledge；留最后一句，少一处要守 [N02]。
- **翻案线照 Codex 的：** 若有论文分别比过两端但重新训练，正文承认并把增量落到“冻结”；若连冻结和先验都相同，删去这一句 [C32]。
- 取文先取 IPF-RNet 与 ARNet 两篇，其余不作前置；Energy-guided 降到 P2。两边一致 [N02]。

## 六　没有核的

- Wayformer 逐颗没有改善替换的窗数，记录里没有存 [N05]。
- Codex 的九套几何构造看了输出，没有重跑 [N05]。
- IPF-RNet、ARNet、Energy-guided 的正文 [N05]。
- DenseTNT 那一行、241 现场；统筹最近的回执说 06 的 F 日志已封存，主结果还没有实封证据 [C36][N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 4a90388971ca79582f557f249f0b3edf66a22bb19defa8b5c4e27bbb86ffbb1e
C02 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 115 | contains "winners=4967"
C03 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 116 | contains "winners=4966"
C04 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 117 | contains "winners=4969"
C05 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 104 | contains "winners=3246"
C06 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 105 | contains "winners=3247"
C07 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 106 | contains "winners=3247"
C08 | line | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | 2 | contains "不再叫“同信息”。”：同意修改"
C09 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 60 | contains "定向反例"
C10 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\records\projection_r2.txt | 70 | contains "100 99.69594018"
C11 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226.md | 50 | contains "more than half of it is not"
C12 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 27 | contains "+2.501 [+0.630, +4.373]"
C13 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 32 | contains "七个终点全部为甲：否"
C14 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 35 | contains "第四条（其余情形"
C15 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 32 | contains "两项出手分歧之和至多"
C16 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 432 | contains "r1f=0.5052452693702933"
C17 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 553 | contains "r1f=0.500271228130904"
C18 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 312 | contains "r1f=0.49558840727840187"
C19 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 145 | contains "-1.324 [-1.766, -0.894]"
C20 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 147 | contains "-0.752 [-1.112, -0.393]"
C21 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 143 | contains "-1.084 [-1.317, -0.853]"
C22 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 370 | contains "diff=6.67223411688511"
C23 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 366 | contains "diff=2.309393884507149"
C24 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 500 | contains "diff=1.499413494705908"
C25 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 496 | contains "diff=0.9827708512578774"
C26 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 252 | contains "diff=0.3931575617397824"
C27 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 248 | contains "diff=0.29079879624797866"
C28 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\records\gap.txt | 23 | contains "lower 1847/1000"
C29 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 98 | contains "不把两行缺失当作写论文的前置"
C30 | sha | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463
C31 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 136 | contains "matched pre-query information"
C32 | line | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 138 | contains "翻案线"
C33 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 363 | contains "diff=1.2086175013469398 A95=-0.5734251959133224,3.0702974815678536"
C34 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 493 | contains "diff=1.4450808865979718 A95=0.8288016987250117,2.0857666319644794"
C35 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 245 | contains "diff=0.5030158272993407 A95=0.09220855474512991,0.9089536339921386"
C36 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WF_FAULT_AND_WATCH_20261226.md | 21 | contains "取得 F_product 的行政凭据以前，不报主结果实封"
N01 | nocode | 本件的定级、收件、不授权任何动作
N02 | nocode | 我的科学判断、自认的错、建议和英文改稿
N03 | nocode | 本轮一次 Claude Science 运行的复算：run_fxwmtrcjw3w9gjpxm0bwmyzcd6；带取自所引原始行，端点向外取
N05 | nocode | 没有核到的事
```
