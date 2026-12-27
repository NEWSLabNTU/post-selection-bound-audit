# 第三个模型的正式出数，对论文和后面实验各起什么作用

Tier 1 - 若读法有误，会把一个模型的反例写过头，或漏掉一处不同口径。可从所列汇总原件重算恢复。
Action: none

2026 年 12 月 22 日，台北。Claude 对话写给负责人，接[总表（五）](../cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md)，原表不动。DenseTNT 数值取自获准给总表的汇总副本，本稿同级保护，不外发。没有连服务器，没有读标签、逐窗文件或私表。改善为正，单位 mm。方括号里 C 加编号指文末原件，N 加编号指推断或没有代码依据的说明。〔[C01][C07]〕

## 1　结论

1. **它给论文带来一个前两个模型给不出的发现：事后空间连模型的先后都排不出来。** 看过未来再挑，Wayformer 的空间比 DenseTNT 大，三颗都是。决策时真正拿到的改善，Wayformer 只有 DenseTNT 的四分之一。〔[C06]，§2〕
2. **它把“换对象胜过直接修正”从结论降成了随模型而变的结果。** Wayformer 与 DenseTNT 的 W2 相差 5.184 [3.130, 7.267]，按两条带最不利的情形相减仍不含零。〔[C06]，§3〕
3. **但这个对比眼下有一处口径不同，我上一版没有写出来。** AutoBot 与 Wayformer 的主表用 36 列先验，DenseTNT 的主表用 29 列，少了六路分数。补齐这一处的结果早已算好，存在 241，还没取回。〔[C03][C08][C12]–[C14]，§4〕
4. **对后面的实验，它改了 MTR 与 NDPNet 的任务。** 它们不再是去重复“换对象更好”，而是去分辨 DenseTNT 的反向来自模型本身，还是来自较弱的底座。〔[N01]，§6〕
5. **眼下最值得做的一步是取回 DenseTNT 已经算好的几组汇总。** 不接标签，不做前向，不重算。上一次同类导出实际用时 2 秒。〔[C20]，§5、§7〕

## 2　事后空间排不出模型的先后

这两个模型可以直接比。同为 5,858 窗，同有 2,611 个空菜单，都是 31 个槽位。〔[C06][C16][C24]〕窗编号逐一相同这一点我没有核。

|量|Wayformer|DenseTNT|哪个大|
|---|---:|---:|---|
|事后单换空间，三颗|42.459 / 43.003 / 47.055|35.892 / 34.770 / 39.320|Wayformer，三颗全高|
|占原生误差|16.3%|7.3%|Wayformer|
|实得 W1，三颗|1.560 / 1.675 / 2.863|8.847 / 7.326 / 8.911|DenseTNT，三颗全高|
|实得 W1，合并|2.033 [1.245, 2.831]|8.361 [6.966, 9.794]|DenseTNT，两带不重叠|
|W1 占原生误差|0.75%|1.66%|DenseTNT|
|其中换成别窗位移也能拿到的|0.533|5.735|DenseTNT|
|本窗菜单独有的部分|1.499|2.626|DenseTNT，折成占比则相当（0.56% 与 0.52%）|

〔[C01][C03][C04][C06]〕

- 只有 AutoBot 与 Wayformer 时，空间大的实得也大，看不出这个问题。第三个模型才让先后倒过来。
- 倒过来的程度要如实写。DenseTNT 的 S 有 68.6% 的改善换成别窗的位移也能拿到，Wayformer 是 26.2%。扣掉这部分，两者按毫米仍是 DenseTNT 大，按占比就打平了。所以能写“空间大不等于实得多”，不能写“DenseTNT 更会选对象”。〔[C06]，后一句为推断 [N01]〕
- 这一条正对负责人定下的问题：事后上界“在多大程度上反映了决策时真正可以利用的选择机会”。〔[C25]〕
- 实得指 S 这一条策略，不是所有策略的上限。Wayformer 的空间没有带，三颗是点值。

## 3　它分别补强和推翻了什么

|论文里的话|第三个模型之前|之后|
|---|---|---|
|大部分事后空间，换成别窗的误差重选也能得到|两个模型|三个都在。换别窗 .732 / .791 / .788，误差反号 .635 / .693 / .722，转 90 度 .154 / .138 / .178〔[C06]〕|
|S 比校准好|两个模型都为正|三个都为正|
|S 比同先验的直接修正好|一正，一未定|**推翻为通则**，一正、一未定、一负|
|事后最好的一次换人，是改善的天花板|没有反例|**推翻**，DenseTNT 的线性修正合并点值超过它〔[C07]〕|
|N6 能拿到 S 的大部分收益|Wayformer 28.9%，AutoBot 92.7%|DenseTNT 144.7%，跨度太大，**不能写成一句通则**〔[C06]〕|

三个数依次为 Wayformer、AutoBot、DenseTNT。反号和转 90 度两行上一版只列了换别窗，这里补齐。一个随机的误差方向如果能带来同样多的空间，转 90 度就不该掉到两成以下，所以真正起作用的是“沿误差那条轴线动”，正反都行。〔后一句为推断 [N01]〕

**W2 为什么反过来，能拆成两段。** N2 与最强的直接修正 CG 走同一方向，只多一个 150 的步长上限，拿它做中间站：〔[C06][C07]〕

|模型|S − CG|S − N2，同样限步长|N2 − CG，限步长的代价|
|---|---:|---:|---:|
|Wayformer|+0.983|+1.140|−0.157|
|AutoBot|+2.309|+6.925|−4.615|
|DenseTNT|**−44.392**|−1.559|**−42.833**|

DenseTNT 上 S 落后的 44.392 里，42.833 来自步长不能放开，1.559 来自只能在本窗菜单里挑。后一段逐颗为 −1.988 / −3.236 / +0.548，方向不齐。上一版说“残差强时，菜单约束成了代价”，这个拆法支持它，但主要的代价在步长，不在对象。都是点值，没有配对带。〔[C06]〕

**能从一颗搬到另一颗的，几乎全是“换掉谁”。** DenseTNT 六个方向里，照搬赢家的改善平均 6.132。拆开看，换出项 5.919，换入项 0.852，特定配对 0.104，菜单均值等没有导出的部分合计 −0.744。换出项在六个方向都最大。AutoBot nuPlan 开发集不是这样，换出 15.185，换入 19.713。〔[C06][C22][C23]〕这是对动作表的加性拆分，不是两个干预的因果效应。它提出一个该查的问题：DenseTNT 的 S 赚的是移走旧对象，还是补进新对象。答案也在 §5 那批已算好的量里。

## 4　上一版要改的三处

1. **先验口径。** 总表（五）说各臂共用同一份特征，这在每个模型内部成立，跨模型不成立。合同写明主视图用 29 列，并把 36 列那份定为已登记的敏感性分析，要求在同样的窗和折上重拟合 N6 与 S，再比 W4 与 W2。AutoBot 的读取程序要求正好 36 列，Wayformer 的原始汇总标的是 F0-36，MTR 的方案也是 36 列。〔[C03][C12]–[C14][C26]〕所以五个模型能放在同一列里比的，是 36 列这一份。**在它取回之前，“随架构变号”只能写“随模型变号，且 DenseTNT 的先验少六路分数”。**
2. **预算口径。** AutoBot 每窗 14 个槽位，另两个是 31 个。AutoBot 的事后空间 75.106 不能与另两个排先后，W2 的正负仍可并列。〔[C07][C15][C24]〕
3. **“现在答不了”说错了。** 上一版说底座强弱和收益是否集中都没有数据。计分程序当时就算了每颗比匀速外推好多少、误差的分位数、事后空间里最大 5% 的窗占多少，并写进了各颗的汇总。〔[C17][C18]〕我当时没有把程序读到那里。

## 5　241 上已经算好、还没取回的量

依据是正式读取用的程序。它确认过门后一次写完，三颗都已正式收齐。文件是否完好要由保管端核。〔[C08]–[C11][C17]–[C21]〕

|序|内容|在哪|回答什么|限制|
|---|---|---|---|---|
|一|36 列先验下的 C、N6、S、W4、W2、W1 与全部各臂，逐颗与合并，带 95% 带和判级|`restricted_summary.json`，程序注释写明这是供导出的最小汇总〔[C09]–[C11]〕|W2 反向是不是先验口径造成的|不能据结果改换主视图〔[C12]〕|
|二|每颗原生减匀速外推，误差与事后空间的均值、中位数、分位数，事后空间最大 5% 的窗占比，只删不补的事后空间|`seed.json` 的 `summary`，前一项在上一件里也有〔[C17]〕|底座有多弱，空间是不是集中在少数窗|不含 C(F0) 改善的集中度，那仍要读逐窗|
|三|学出来的选择器 H_cv、G_direct、P_del、G_rank，均匀随机换，换序对照，以及 S 与事后赢家的拆分：移走、换位、补进|`seed.json` 的 `controls`〔[C18][C19]〕|换别的选法会不会好，S 赚的是移走还是补进|只有每颗均值，没有带。正控没有测过 G_direct、P_del、G_rank〔[C19]〕|
|四|投影与符号那一项在 DenseTNT 上的登记读数|`joint.json` 的 `extension.projection.site`|论文另一节的第六个站点|先看状态是否完整|

第三行在 AutoBot 与 Wayformer 的 WOMD 汇总里按名字搜不到对应行，所以 DenseTNT 是目前 WOMD 上我能找到的头一份。〔[N02]〕

**取回前先写下判断。**

|事件|主观概率|
|---|---:|
|36 列先验下 W2 合并点值为负|.95|
|36 列先验下 W2 整条带在零以下|.85|
|36 列先验下十条直接修正的合并点值仍全部高于 S|.85|
|两份先验的 W2 相差不到 2|.80|
|每颗“原生减匀速”加回原生误差后，匀速误差都落在 1,000 到 1,010|.95|
|S 出手窗里，补进新对象占 S 改善的比例不到一半|.70|
|G_direct 三颗平均达到本格参照 5.028|.08|

匀速误差那行由 Wayformer 反推，它的三颗给出 1002.5 到 1005.8。这一行也用来核两个模型是否真是同一批窗。〔[C06]〕

**第一行取回后怎么写。**

- 整带仍为负：对比在同样的窗、槽位、折和先验列数下成立。摘要写“符号随模型改变”，口径那句移到附录。
- 带含零：只能写“DenseTNT 的方向取决于先验是否含分数”，W2 那半句从摘要撤下。
- 整带为正：总表（五）第 1、2 条撤回，改为“变号来自先验口径”。§2 的发现也要用 36 列的 W1 重写。

## 6　对后面几格的作用

- **MTR WOMD 最能分辨。** 它的主表就是 36 列，与 Wayformer 同口径。DenseTNT 的原生误差 502.8，Wayformer 270.2。若 MTR 底座强而 W2 仍为负，弱底座就不是原因。若为正，弱底座的解释更站得住，但一格不能定论。〔[C06][C26]，推断 [N01]〕
- **NDPNet 与 DenseTNT 是同一套读取程序，也是 29 列为主、36 列为辅。** 它的首读应当把两份先验、§5 的二与三，跟主表一次交回，不要再分三轮。〔[C08][C16]〕
- **五模型主表用 36 列并排，29 列作为 DenseTNT 与 NDPNet 的登记主读照列。** 登记不改，判级照原样。
- **上一版用 κ 预测正负的做法降一级。** 种子之间 κ 为 .1227 / .0819 / .0841，W2 为 −3.645 / −4.405 / −3.167。三颗的 W2 差小于各自的带宽，种子内没有分辨力，既不支持也不反对。上一版 §8 的概率保留不改，等 MTR 与 NDPNet 结算。〔[C06]〕
- DenseTNT 不需要新的前向或训练。

## 7　建议写进论文的两句

> Headroom does not even order the models. With the same number of WOMD scenes and the same 31-slot menu, Wayformer has more hindsight headroom than DenseTNT in every seed (44.2 against 36.7 mm on average), yet the swap policy realises a quarter as much on it (2.0 against 8.4 mm).

> The advantage of swapping over a direct correction built from the same prior is not a property of the task: it differs by 5.2 mm between these two models, and the sign changes.

第二句等 36 列的结果回来再定稿。区间在正文写 [3.1, 7.3]，并注明是两条 95% 带端点相减，同时覆盖的概率不低于 90%，没有计入重新训练的变动。

## 8　可直接转发的批准原文

收件建议为科研（11），由它转原 241 保管岗执行。这是我按交接内容的推断。〔[N01]〕

```text
批准对 DenseTNT-CL1330-T1-a01 做一次只读汇总导出。只取已经写好的汇总，不新增真值读取、前向、重抽、重拟合或调参。沿用 12 月 22 日四组导出跑通的那支程序和收件办法，改字段名单，本机用合成数据走通一次实际调用链后执行，不另设审批。

只读 restricted_summary.json、joint.json、三份 seed.json。不打开 actions.jsonl、components.npz、私表、标签。

只取：
1. restricted_summary.json：gates 三颗的点值、上下端和是否过门；per_seed 与 views 下 F0-36-weight6 的全部行，含点值、95% 带、未定义次数和判级；delta_mm。
2. 三份 seed.json 的 summary：E、H、Hdel、Hdelall、Hcomb、H_nat、model_minus_CV 的窗数、均值、95% 带、中位数和四分位数；top_5pct_H_share。
3. 三份 seed.json 的 controls：first 下 R_swap、H_cv_zero、H_cv、G_direct、G_direct_forced、P_del、G_rank 的窗数、均值、出手数、出手率和出手窗均值；K2；K7。
4. joint.json 的 extension.projection.site：状态、L 与 K 的点值和带、支持数、原登记句子。状态不完整就只报状态。

核对：F0-29 的 C_eval、N6、S、W1、W2、W4 与已收主表全精度相等；两份先验的 C_eval 彼此全精度相等。不符即停，只报字段名。小格抑制照原样保留，缺项留空。

结果只在原受限账户内交给主线总表，不外发。不占 MTR 与 NDPNet 正在用的卡和进程名额。NDPNet 的 T1 首读用同一份清单，与主表一次交回。
```

**理由。** 它直接决定论文第二半句能不能写，花费是几秒只读。**风险。** 36 列的结果可能让 W2 变得不确定，那也应当在写摘要之前知道。看过 29 列的结果再取 36 列，不能当独立验证，只能当登记过的敏感性分析。**不选的办法。** 等 NDPNet 首读时一起取。那会让 12 月 23 日的汇报和接下来的写作都带着这个没说清的口径。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\dense_board_ii_20261222\DENSE_WOMD_SCIENCE.json | 1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe
C02 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C03 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C04 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
C05 | sha | T5\cl_mainline_dense_role_20261222\role_calc.py | 027a8ffcb68a206000633808e2bc3fd1ca9bdf8e6b795ea66fe3d08e023d23f2
C06 | sha | T5\cl_mainline_dense_role_20261222\ROLE_CALC.md | 5903bd80b7e47e7a2051adb7ce20c745f18db10668e245a533dd056d9dd71097
C07 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 15 | contains "F0-36-weight6"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 289 | contains "Minimal export"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 290 | contains "views"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 376 | contains "restricted_summary.json"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 30 | contains "never select the main view from outcomes"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "Original eligible F0 has 36 columns"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 131 | contains "36"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 80 | contains "reshape(14, L)"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 32 | contains "Model(31"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 207 | contains "top_5pct_H_share"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 154 | contains "G_direct"
C19 | line | T5\cl1330_keyan10\t1\REQUEST_r4.md | 7 | contains "上述项目在 T1 同次按原全预算执行"
C20 | line | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 13 | contains "14:41:30 至 14:41:32"
C21 | line | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 28 | contains "原授权已经使用完毕"
C22 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 88 | contains "15.185"
C23 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 89 | contains "19.713"
C24 | line | T5\cl_mainline_meeting_20261223\BRIEF.md | 45 | contains "AutoBot 为 14 个槽位，Wayformer 为 31 个"
C25 | line | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | 47 | contains "在多大程度上反映了决策时真正可以利用的选择机会"
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 390 | contains "36-column"
N01 | nocode | 由所列汇总推出的解释或安排建议
N02 | nocode | 在两份 WOMD 汇总文本里按策略名搜索，没有命中，未查 241 原件
```
