# 低速时保留校准，还是查询候选
## 补充 02 第五版与改错页 01 复核，附总表 §4.4 替换段落

Tier 1 - 内部科学意见。参照和分母选错会把相对少亏解释为净收益。可由本页及原速度表核回。〔[C01]–[C04][N01]〕
Action: none

**建议第五版与改错页 01 合读，五种组合到此收口。** 改错页解决了含零读法和并列规则。我的上一稿突出 M1 的方向对照，正文却没把 S 自己相对校准的盈亏放在第一句。来稿指出这一点有道理。保留 CG 为主对照，以原生 P 和校准 C 说明成绩的来源。〔[C01] 14–34，[C02] 20–35、46–62，[C03] 7–20，[C04] 9–34、52–56，[C07] 74、270–281，[C08] 3–7，[N02]〕

**可写到的最强一句。** 在当前 WOMD 样本中，AutoBot 最低三个速度层都以保留校准的平均点值最好，NDPNet 最低三层则都以 S 最好。比较限于该表列出的校准、四种直接修正和 S。两格的速度边界不同，现有证据没有确立一条通用低速规则。〔[C09] 99–149，[C11] 640–659，[C29] 9–15、72–78，[N02]〕

## 1　总表 §4.4 建议采用的文字

> 在 AutoBot 的最低三个历史速度层内，CG 与 S 相对校准每窗分别增加 9.407 和 1.113 mm 的 3 秒 ADE。因此 S 相对 CG 的 8.293 mm 优势来自少亏。NDPNet 在本格最低三层内，S 相对校准每窗改善 1.112 mm，相对原生改善 2.237 mm。两格中 S 对 CG 的低速差额方向相同，S 自身的净收益方向相反。〔[C09] 99–149，[C29] 48、111〕
>
> AutoBot 其余七层的 S−CG 合计接近零。分开看，中间四层每窗为 −6.133 mm，最高三层为 +7.458 mm。NDPNet 相应为 +0.040、−0.014 mm。分段据已读结果提出，分段合计只有点值。〔[C23] 10–25，[C29] 51–64、114–127〕

**保留这张小表即可。** 正数表示左侧输出相对右侧降低误差，均为分段内每窗 mm。P 是原生首选，C 是折外校准。CG 是带门整段修正。S 和 CG 都从 C 起步。各差由原精度单独求得。〔[C05] 25–30，[C09] 74–77，[C10] 897–905、993–1004，[C29] 47–64、110–127〕

| 模型 | 速度层 | 窗数 | C 对 P | CG 对 C | S 对 C | S 对 P | S−CG |
|---|---|---:|---:|---:|---:|---:|---:|
| AutoBot | v0–v2 | 1,626 | +0.476 | −9.407 | −1.113 | −0.637 | +8.293 |
| AutoBot | v3–v6 | 2,319 | +2.949 | +21.070 | +14.937 | +17.886 | −6.133 |
| AutoBot | v7–v9 | 1,913 | +16.035 | +26.259 | +33.717 | +49.751 | +7.458 |
| NDPNet | v0–v2 | 1,492 | +1.125 | +0.009 | +1.112 | +2.237 | +1.102 |
| NDPNet | v3–v6 | 2,260 | +0.054 | +0.440 | +0.479 | +0.533 | +0.040 |
| NDPNet | v7–v9 | 2,106 | −1.037 | +0.372 | +0.357 | −0.680 | −0.014 |

**为什么保留双基线。** AutoBot 低段校准本身有益。NDPNet 高段 S 收回了校准造成的部分损失，最终仍落后原生 0.680 mm。全体 5,858 窗上，NDPNet 的 S 对原生改善 0.531 mm，其中低段贡献 +0.570，中段 +0.206，高段 −0.244。逐项用原精度相加。不能把“相对校准改善”的每一段都写成“从原生起有净收益”。〔[C11] 281、640–659，[C29] 48–49、100–125，[N02]〕

**出手与误差要分开。** AutoBot 低段 N6 与 M1 的平均增量为 −0.075 与 −0.072 mm。NDPNet 为 +0.015 与 +0.014 mm。只说明平均净误差改变小。三角不等式给出绝对误差变化不超过输出位移，反向不成立。小净差还可能来自正负相抵。不能写成“几乎没出手”或“几乎没移动”。CG 每次平均净亏的旧下界为 12.526757…，用“至少”向下取 12.526，用“约”可写 12.527，建议仅留附录。〔[C01] 12、23–26，[C04] 36–50，[C20] 47–53，[C29] 48、111，[N02]〕

**区间。** 两格低段六个 S−CG 原逐层 A95 都在零以上。AutoBot 的 S 对 C 三层点值都负，仅 v0 的原带全负。NDPNet 的 S 对 C 三层原带全正。这些是逐层原带，不提供新的分段带、同时覆盖或格间交互检验。NDPNet 可以明确写出 S 这条策略相对 C 的实测改善。不能由此断言必须查本窗，或改善只能来自所换对象。〔[C09] 75、125–127、140–142，[C11] 640–642、650–652，[C29] 9–15、72–78，[N02]〕

## 2　两项会改变论文读法的复算

**第一，低段和高段谁的优势大，取决于问题。** AutoBot 使用全部窗作分母时 S−CG 低段为 +8.293，高段为 +7.458。两臂在不可替换窗都保留 C，差额为零。在可替换窗内，低段是 1,626 窗的总额除以 1,496，高段是 1,913 窗的总额除以 1,486，分别为 **+9.014 和 +9.601 mm**。前者回答对整段交通样本的平均影响，后者回答有机会选择时的差额。中段和高段对全体均值贡献 −2.428 和 +2.435 mm，后者还大于低段的 +2.302 mm。不要说净优势只发生在低速。〔[C05] 67–68，[C09] 99–117，[C11] 253、425、482，[C15] 153–157、205–232、274–299，[C29] 48–62，[N02]〕

**第二，换一个更强的纸面对照，低速和高速还剩多少。** 用已有分层均值，在每个原始速度层内，允许看完结果再从保留 C、无门 C(F0)、CG、N6、M1 中选平均改善最大的一条。每层所有窗与三颗共用一个选择。用层窗数加权，计算 S 超过它的差额。只比较已收五列，不新拟合。〔[C09] 119–149，[C10] 993–1004，[C28][C29] 6–134，[N02]〕

| 同一速度层只准选一条 | 三层各自点值最强者 | S 逐层多改善，mm | 合计每窗 |
|---|---|---|---:|
| AutoBot v0–v2 | C、C、C | −1.264、−1.488、−0.589 | −1.113 |
| AutoBot v7–v9 | C(F0)、M1、CG | +0.420、+1.699、+2.684 | **+1.696** |
| NDPNet v0–v2 | N6、CG、M1 | +0.960、+0.624、+1.496 | **+1.022** |

给任意一层，只按层号以固定概率在这五条中抽一条，样本平均改善的期望至多为该层五个均值的最大值。故 AutoBot 高三层和 NDPNet 低三层的正差，不依赖只拿 CG 比。但这种上界只限上述选择方式。允许按窗选、给轨迹加权、重新定幅或多用一条修正都超出此界。这里无配对带，也不覆盖总表中十臂全家族。**两处正差是最值得解释的样本现象，尚不能写成跨模型的稳定机制。**〔[C07] 106–116，[C29] 9–36、48–56、72–78、111–113，[N02]〕

## 3　第五版与改错页如何合读

- **同意第 59 行的新读法。** 配对带含零时给点值和两端。固定拟合权重的场景重抽未覆盖重新训练与事后分组的波动。第 53、67 行的“最大”“最多”在论文里宜直接写“该配对带的上端”。这根上端不能用作等效保证。〔[C02] 46–67，[C03] 7–13，[N02]〕
- **同意继承规则。** 底的最优解并列时选离零最近者。多一列的组合用小组合的实际解加零作参照，按外折以外全部可替换窗的平均 ADE 判断。改善不超过 1e−6 mm 则逐项继承。超过时在最优解中取离参照最近者。相同预测重复进来，不会因为多一列改变旧权重。数值容差与可接受的性能损失分开。〔[C02] 30–35、76，[C03] 15–20，[C04] 66–77，[C21][C22] 9–20〕
- **保留两份权重。** 中、高段分开描述有用，不能据这次相抵把五组合再改为三份权重。第一问比较的是给定学生以后、整套组合重新拟合时，再查本窗值多少。全体带含零仍可能掩盖局部利弊。真实学生的模仿率、配对差和耗时没有由来件给出。〔[C01] 47–51，[C02] 22–44、52–62，[C03] 7–13，[N02]〕
- **跨格分工。** Wayformer 在已有十臂同时带的三格里最能改变第三问的结论。DenseTNT 保留原正控与披露边界。MTR 是否扩入五组合由负责人另决。三个 nuPlan 格不由这两格补数。H11 所指是按复杂度比较 S 和 N6，仍未用这张速度表检验。〔[C04] 106–110，[C05] 25、153，[C07] 106–116、270–289，[C12] 410–412，[C13] 3–8，[N02]〕

## 4　核对范围和暂缓的一处认定

**第 0 步。** 本轮三件原文与所给摘要、相邻通过回执逐一匹配。改错页用匹配本次摘要的第二份回执。既有第五版与改错页仍需负责人决定。此件按研究规范第 07 版作内部审阅，未修改原件、总表、台账或任何权限。〔[C02] 5，[C03] 5，[C24][C25] 5–12，[N01]〕

**仅暂缓 MTR 时序。** 复盘第 38 行引用的科学稿确实已列出 v3–v6、v7–v9，且第 12 行明示对两旧格是在看过符号后选择的分界。另一个引用 C12 指向的行政稿，原回执第 28–29 行记录手填时刻而未通过。首次查核在该回执处停止，未读该行政正文或改走其他路径。不能据这组引用认定“早于 MTR 首开约六小时”，也不能据回执问题否定原事件。科学稿出现过分界与正式事先规定分界是两件事。本页不据此判断 MTR 进程。〔[C01] 38、66–67，[C23] 10–23，[C26][C27] 4–8，[C32][C33][N01]〕

**前提与工具。** 论文问题与现行口径见 [C01]–[C08]、[C12][C13][C23]。原表及来源为 [C09]–[C11]、[C15]–[C18]。此前计数及手例在同摘要下沿用 [C19]–[C22]，既有补位安排 [C14] 只作背景。独立复算用本机标准库，按原表先三颗等权再按层窗数加权，核 20 层逐层差、两格各五臂对原生与校准的全窗数及原 S−CG。未重抽。没有读取来稿随机模拟的原程序，未把其误差量级当成本项目真实概率。〔[C01] 10、72，[C24][C25][C28][C29]〕

[来件与技能核对](records/inputs.txt) · [时序依据首次输出](records/scope_speed.txt) · [分层复算程序](layer_choice.py) · [分层复算记录](records/layer_choice.txt) · [本轮会话扫描](records/turn.txt)。扫描限本线程第 13496–13632 行，19 次工具调用，无所列破坏性命令词命中。嵌套实现与截点后操作不在扫描内，后续为本机核行、撰稿和文证检查。未接站、接标签、取私表、联系其他会话或外发。〔[C24]–[C31][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体第五版管辖原四项。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 原补页仍与主体并用。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 与改错页 01 合读，涉及两处以改错页为准。〔[C02][C03]〕
SUPERSEDED-OK CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226.txt 仅记录来稿指定行政稿未通过的原因，未用作时序或批准证据。〔[C27][C32][C33]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_FINAL_REVIEW_20261227.md | 237119aa0fcd1c76972cf17dd361aca229113f6916e31517c0626f4af0b9ec8e
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C04 | sha | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 938998446356284119602cbd7e885273614a2354f2a752d996e140d995ef45c5
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C07 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C08 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C09 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C10 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C11 | sha | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b
C12 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C13 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C15 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C16 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C17 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C18 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C19 | sha | T5\cl_mainline_private_20261226\student_review_20261227\speed.py | 1bbe45cf9d5e19d5c8d871d8ac81bd8f9c85e32461468fd29130bad50ee1ea74
C20 | sha | T5\cl_mainline_private_20261226\student_review_20261227\records\speed.txt | 4766332f480b7e14963e529647be7f77103273a07f0b81b964b829ba457936f3
C21 | sha | T5\cl_mainline_private_20261226\student_review_20261227\cases.py | d75490e69afec520f1f932881e20edac733d50f99edc941c6630a97f3742c934
C22 | sha | T5\cl_mainline_private_20261226\student_review_20261227\records\cases.txt | 036949e726147c69c25cffd0e0d2e8ecfdc6cb48ae8cf884f2939300b63174bb
C23 | sha | T5\cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md | 9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c
C24 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\paper_inputs.py | 7f4d38ffa4239d6777e6893c74e9df59d7bd786d137e099e6ea91d4d958e8520
C25 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\inputs.txt | 91b639f8ce02be204c6a37c464b6d17fb962706b36b1b1eecfdc3ac6a7ed181c
C26 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\scope_speed.py | 7bfdce3fa7fc55e6f8917b8d984698a90d50e4075554910c6680e2a4250be26d
C27 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\scope_speed.txt | a6fad534a27f000ffc11954bd742a707f51da4adcc0a29bbe6db9aa9030f3bdf
C28 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\layer_choice.py | f9303e1bcef56a685695406a5761957f3b457b3098d60f220b34d894d78d68ff
C29 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | f1653698b00553fe900aa62ce64d7b800d20dff1862ebe3e3cc405435cb3ef3b
C30 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\turn.py | e930b29cb332ba891fd39002e7cffe2edc05aafe1ccddf5dbb76e5dd1a517089
C31 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\turn.txt | 0e00ccca52aae5311aeaa21084a5e89ed19894e64ac506f3aa25cd02e85c7a4b
C32 | line | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226.txt | 28 | contains "line 9: typed time"
C33 | line | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226.txt | 29 | contains "RESULT: REFUSE"
N01 | nocode | 内部复核的范围、未做事项与未采信的时序判断。
N02 | nocode | 独立科学判断、代数推论和文本建议，均不授权实际运行。
```
