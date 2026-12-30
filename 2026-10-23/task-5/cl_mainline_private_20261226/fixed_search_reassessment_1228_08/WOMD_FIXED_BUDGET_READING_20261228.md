# 对象数与搜索预算　WOMD 四表读法更正

Tier 1 - 若把截取造成的方向写成独立发现，审计一的机制解释就过强。用本批汇总及原定义可复核。〔[C01][C02][C04][C15][N01]〕
Action: none

本页修正上一份审阅稿对研究贡献和菜单长度的表述，原数和原判读保留。建议总表第 2.3 节只加下面一段和一图，决策对照列入附录。三模型共用场景，这一组证据限于 WOMD 的 AutoBot、NDPNet 与 Wayformer。〔[C02][C04][C09][C26][C52][N02]〕

## 建议入稿

Among WOMD windows where all three predictors allowed a swap, we compared windows with 32–44 and at least 65 surrounding agents. With exhaustive search, hindsight gains as a share of mean native error were higher in the latter group by 5.85 percentage points for NDPNet and 6.28 for Wayformer. When we sampled 15 swaps uniformly without replacement and retained the best option in hindsight, including no change, the corresponding differences were −0.22 and +0.23 points. For AutoBot, the fixed-budget share fell by 2.78 points. These contrasts are descriptive and leave open how the distribution of candidate gains changes with scene composition. 〔[C15][C29][C32][C40][C41][C42][N02]〕

![各自原生误差为分母，分组原报区间](WOMD_budget_by_group.png)

图示三模型共同可换的 3,247 窗中的两端，低档 1,133 窗，高档 1,043 窗，图中省略中档 1,071 窗。每个点先对候选均匀无放回抽样的事后最优收益取期望，再以本档均值除以同档平均原生误差。完整菜单穷举全部合法单换，两类都允许不动。横线只表示各档原报的名义 95% 区间。〔[C05][C15][C16][C17][C18][C19][C29][C32][C33]〕

## 更正的理由

**先对照旧问题。** 交接指定的主线总表（六）第五版原已分列随机换一次的净收益、抽一次后可不换的收益，以及抽 3、7、15 条后的保留率。贡献栏列的是审计框架和同先验设计下的修正对照。台账在本批出数前已提出固定预算和误差归一化的问题。这次补齐共同场景的分组证据。取消把保留率逐档下降单列为发现的建议。〔[C03][C04][C09][C22][C23][C24][C26][C27][N02]〕

**条数增长能产生这种形状，但不强制它出现。** 若同一误差尺度下各候选独立同分布，正部收益的分布函数为 F，抽 k 个看答案后择优的期望为 ∫₀^∞[1−F(t)ᵏ]dt。固定 k 后该期望与总数无关，完整择优的期望随总数非减。这说明旧现象有简单解释。真实候选共用场景和输入，收益相关。仅凭合法动作的条数，推不出保留率必降。〔[C05][C29][C30][C35][N02]〕

**两模型共享对象数，也要并看外推。** 你给出的三种长度设定下，Wayformer 与 NDPNet 的上界增幅相差 3.06、5.31、1.40 个百分点，实测点差为 0.44。各自落入最小值和最大值之间，仅说明量级相容。设定范围没有覆盖率含义，点差也不足以排除长度解释。这里只按外推原输出重新配对，没有重拟合曲线。〔[C01][C08][C21][C47][N02]〕

**逐窗等长的方向来自截取。** 设周边对象数为 n，两个槽位数为 31 与 14，合法单换数之差为 17(n−45)。所以低档只缩短 AutoBot，高档只缩短另一个模型。令 D 为“对方份额减 AutoBot 份额”从低档到高档的有符号变化。则 D完整 − D等长 = 低档 AutoBot 截去的份额 + 高档对方截去的份额，必为非负。这个结论管有符号变化，比例由实际收益决定。〔[C07][C15][C31][C35][C43][C44][C48][C49][N02]〕

相对完整菜单，逐窗取短边时两组增幅缩小 60.0%、59.1%，固定抽 15 条时缩小 32.7%、29.0%。前者只统一同一窗里两模型的预算，后者也统一不同窗的预算。两个值都不作为菜单长度的归因比例。〔[C15][C31][C43][C44][C53][C54][N02]〕

**绝对收益和误差份额分开。** 高档的原生误差均值更大。要让抽 15 条的份额与低档相同，高档的毫米收益需比低档增加 R低 × (E高/E低 − 1)。AutoBot、NDPNet、Wayformer 分别需要多 5.91、4.71、5.63 mm，实际变化为 −4.22、+4.17、+6.26 mm。后两格的点值与原生误差增幅接近，尚未分出份额升高，也未做等效检验。〔[C15][C32][C39][C40][C41][C42][N02]〕

**AutoBot 的单抽读法。** 抽一次后允许放弃，量到的是 E[max(0, G)]，G 为随机换一次的带符号收益。其份额高减低为 −0.61 个百分点。从抽一次增加到十五次所带来的额外改善份额，高减低为 −2.17 个百分点。两笔合成 −2.78。由此不宜把整个差额归因于随便换一次更差。〔[C04][C15][C22][C23][C30][C40][C50][N02]〕

**区间限度。** 将各档名义区间半宽按独立近似作平方和开方，保留档内模型配对，27 个粗算结果均与判断件所附输出一致。正式图不画跨档近似带。以 AutoBot 为例，高档抽 15 条的 97.5% 分位为 14.752%，低档的 2.5% 分位为 14.983%。同一套 20,000 抽里，至多两端各 500 抽例外，故至少 19,000 抽的高减低不超过 −0.23 个百分点。抽 1、3、7 条逐项也能判负。这个逐项经验界不要求档间独立，也不等于联合区间。Wayformer 抽一次时粗算下端约 +0.01，此条也不支持把十五次的读法推广到所有固定预算。〔[C08][C14][C15][C21][C33][C34][C38][C40][C51][N02]〕

**审计三。** 十层标准化后，拥挤组相对低对象组的 S 减带门整段修正 CG(F0) 优势增加 2.70 mm，原配对带 [−0.16, 5.61]，没有分出是否增大。对 N6 为 2.74 mm [0.30, 5.15]，保留原事后描述判据通过。两项分列，不把带含零写成没有作用。〔[C06][C15][C25][C28][C36][C37][C45][C46][N02]〕

## 第零步、依据与扫描

第 07 版研究技能。四个当前引用文本的原摘要与回执一致。另追溯旧 B2 交付时发现相邻拒件对应另一摘要，原输出留存。仅核拒因及总表回执记录的版本，未用拒件证明旧表通过，未改、未重验旧件。历史依据只用于确定总表当时的说法。复算使用已交的三份 28G 本机汇总，未开历史 B2 正文、逐窗、真值或站端材料。没有新重抽。仅供本人与主线总表（二），不改共享总表、台账或既定任务。〔[C01][C02][C03][C04][C09][C10][C11][C12][C13][C14][C15][C21][N01]〕

本机于任务目录以 python -B -u 运行所列脚本。会话扫描覆盖第 31770 至 31989 行共 29 次调用，无破坏性词法命中。技能目录另有旧阅读卡路径未命中，已核本次指定的两项技能。截点后为本岗既存文本回读、编写与本机文证检查。无外发。〔[C17][C20][C21][N01]〕

<details>
<summary>核对范围与依据</summary>

SUPERSEDED-OK JUDGEMENT_CODEX_28G_REVIEW_20261228.md 前提，负责人给出的判断件。〔[C01]〕

SUPERSEDED-OK REVIEW_28G_20261228.md 前提，上轮审阅稿。本文更正其推论，沿用原数。〔[C02]〕

SUPERSEDED-OK HANDOVER_TO_CODEX_MAINLINE2_20261226.md 背景，定位台账与主线总表。〔[C03]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r5.md 前提，核对当时已列的量与贡献边界。〔[C04]〕

SUPERSEDED-OK table2.py 前提，随机择优、逐窗等量和区间。〔[C05]〕

SUPERSEDED-OK extensions.py 前提，标准化与两项判读。〔[C06]〕

SUPERSEDED-OK cells_g.py 前提，三格取数和旧口径核对。〔[C07]〕

SUPERSEDED-OK menu_length_check_28g.txt 前提，作者的近似区间与长度外推输出。〔[C08]〕

SUPERSEDED-OK prior_excerpt.txt 前提，台账两册与日志，限定相关段落。〔[C09]〕

SUPERSEDED-OK basis.py 工具，四份文本及相邻回执。〔[C10]〕

SUPERSEDED-OK basis.txt 前提，正文与回执核对。〔[C11]〕

SUPERSEDED-OK sources.py 工具，旧件来源单独追查，已停，拒件未作科学依据。〔[C12]〕

SUPERSEDED-OK sources.txt 背景，历史异版回执，依原状保留，未作通过依据。〔[C13]〕

SUPERSEDED-OK audit.py 工具，直接用本次已交汇总重建对比。〔[C14]〕

SUPERSEDED-OK audit.txt 前提，独立算术与方差近似结果。〔[C15]〕

SUPERSEDED-OK figure.py 工具，固定预算与完整菜单插图。〔[C16]〕

SUPERSEDED-OK figure.txt 前提，出图与环境。〔[C17]〕

SUPERSEDED-OK WOMD_budget_by_group.png 插图，内部审阅。〔[C18]〕

SUPERSEDED-OK WOMD_budget_by_group.pdf 插图，同图矢量版。〔[C19]〕

SUPERSEDED-OK trace.py 工具，区间、情景及扫描。〔[C20]〕

SUPERSEDED-OK trace.txt 前提，核算及旧件版本追查范围。〔[C21]〕

</details>

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_28G_REVIEW_20261228.md | 8a2773f0c787398559d34da663159973cdfa24f0144571ba0e331a48c2de2286
C02 | sha | T5\cl_mainline_private_20261226\four_tables_28g_review_1228_07\REVIEW_28G_20261228.md | 8a9045db92122343c70c06f13348333a6a0b00de1292ba6021c38517b1df59aa
C03 | sha | T5\cl_mainline_handover_codex_20261226\HANDOVER_TO_CODEX_MAINLINE2_20261226.md | ca5d0fa37fe619b57411058719e4c759458e58f3bf3640d4c5f255b3a3fee352
C04 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C05 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C06 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C07 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C08 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 9565005b8d15e401cdecf74af158c6daa00f7a6a43cfeca7ff2d23b6cd61d337
C09 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | e13bb743c96dbfb141970fef62204b89a7350744076ba900a62604b9e3779b8b
C10 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\basis.py | 69127914e0408cb0718133b49740439ef448f2443d4ebafe47088c87b32cee48
C11 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\basis.txt | 3b0b18c90204555097e4442ad51acbc7bbdc4bc3c93dd056fd57c4508d51245c
C12 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\sources.py | a39e483deecfb6d83af7d687d950f11e58d3dcf74040d1caa01d88aafb790298
C13 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\sources.txt | 6244f2f1b56f2d0aeb0fc1b57b077968034620f7b5b8f7cb8a8e43a272d7144d
C14 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\audit.py | 410d1ea16f7ca8ef1cfd6001fa81f985a6f5680969cbb52cc4b73fdaf179e626
C15 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0
C16 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\figure.py | 8043f9785c74b6a5dfea41bffa67c208c66a3ddbe617cfc992bff835cb22d2fb
C17 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\figure.txt | de8a096bd48d2ae6ef962b95cfd249caf9d06b099bf873ef332c431eb36b4522
C18 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_budget_by_group.png | 8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e
C19 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_budget_by_group.pdf | 159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de
C20 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\trace.py | 451b7e8125289e1497400843caccf7154217402095f7566869f0e2485e52ab6c
C21 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\trace.txt | 4df4d5169ec07522fa48223f77cb456bf2befe5846d0e2f18668bda027cb2067
C22 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 147 | contains "随机取一个替换，增益均值"
C23 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 149 | contains "事后留好的"
C24 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 152 | contains "随机取 15 个"
C25 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 166 | contains "带门的整段修正"
C26 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 344 | contains "贡献的写法"
C27 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | 7 | contains "等共同窗的数"
C28 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | 14 | contains "三档合并点值为正"
C29 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 99 | contains "over a uniformly random m-subset"
C30 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 119 | contains "np.maximum(0.,g).mean()"
C31 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 196 | contains "b=min(int(lens[m][i]),int(lens[other][i]))"
C32 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 163 | contains "np.divide(v,v[:,0:1]"
C33 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 158 | contains "np.quantile(x[1:]"
C34 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 133 | contains "len(M)==20000"
C35 | line | T5\cl1329_keyan11\four_tables_28g\cells_g.py | 92 | contains "for i in ids[1:] for j in other"
C36 | line | T5\cl1329_keyan11\four_tables_28f\extensions.py | 175 | contains "t.means(M,x,hi)-t.means(M,x,lo)"
C37 | line | T5\cl1329_keyan11\four_tables_28f\extensions.py | 190 | contains "band[0]>0 and point>0"
C38 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\audit.py | 53 | contains "math.hypot"
C39 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\audit.py | 64 | contains "need=r*"
C40 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 32 | contains "SINGLE AutoBot rm15"
C41 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 39 | contains "SINGLE NDPNet rm15"
C42 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 46 | contains "SINGLE Wayformer rm15"
C43 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 56 | contains "SIGNED NDPNet"
C44 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 63 | contains "SIGNED Wayformer"
C45 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 69 | contains "T4 S-CG(F0)"
C46 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 70 | contains "T4 S-N6"
C47 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\trace.txt | 71 | contains "Observed point target"
C48 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 221 | contains "left_short_equal_long"
C49 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 224 | contains "right=summarize"
C50 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 34 | contains "RANDOM1_vs_15 AutoBot"
C51 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 43 | contains "SINGLE Wayformer rm1"
C52 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | 18 | contains "不再加表"
C53 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 60 | contains "PAIRS Wayformer rm15"
C54 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 53 | contains "PAIRS NDPNet rm15"
N01 | nocode | 内部审阅的工作边界与记录，原批示和执行权限不变。
N02 | nocode | 数学推导、推断限度和内容建议，不新增任务。
```
