# WOMD 机制读取验收计划补页 02 · 科学侧复核

Tier 1 - 若把计算必然成立的符号当机制，或把错位的出手位当成真位，会颠倒论文结论。现阶段可在同一份性质下明确验法。〔[C03][C05][C07]〕
Action: none

**接收四条纸面判据。** 性质 2、3、4、15 的手例独立复算一致。原设计、五行主表、MTR 首读都不改。没有核实真实实现或批准读取。下文两点决定以后如何验收、如何解释，均在原四项范围内。〔[C01] 8–14，[C03] 20–41、55–96，[C05] 7–41，[C07] 88–123，[C16]〕

## 1　同样的逐窗增量和群计数，可以对应相反的共同窗贡献

**因此，验收要查最终用于分群的位是否仍与本窗原分数、门和键相符。** 补页 02 第 31、39、41、45 行合读已允许这样核。只有总数时仍然只能核总数。无原位且不能独立重建时，保留缺口，不用同一份增量自证门位。〔[C03][C11] 64–83，[C16] 26–27〕

构造同折两窗，前 30 帧相同且同轴，单位毫米。S 门为负无穷，CG 门为 2。两窗的 u 依次为 1、2，p_G 为 2、4，p_S 为 1、2。各只有一个合法替换，分别为 1、5。S 分数为 1、−1，均有限且过门。CG 分数为 2、4，严格过门的位为 (0,1)。两窗都满足 p_G=2u，假想整段修正都恰得 0。〔[C07] 27–44，[C03] 45–53，[C15][C16]〕

|按两窗分母，群外补 0|原门位 (0,1)|只交换最后用的 CG 两位 (1,0)|
|---|---:|---:|
|逐窗 S 增益|+1、−1|+1、−1|
|逐窗 CG 增益|0、0|0、0|
|单 S、双开窗数|1、1|1、1|
|S 减 CG 的平均净增量|0|0|
|单 S 贡献|+1/2|−1/2|
|双开贡献|−1/2|+1/2|
|CG 起点原选叠加的双开贡献|−5/2|−1/2|

这里没有模拟真实频率。反例只说明即使旧增量、表的总差和群计数都完全相同，分项仍能变号。最小处理是在原性质 4 的独立手例中采用一次门位错排，验收以逐键归属失败为准。已有检查能拒绝该错时直接复用，无须增加性质。〔[C03] 31–45，[C09] 22–27，[C15][C16]〕

## 2　最短距离的三类都有必然的负号

令 z=q_min，r=q−z。两者非负。从已定义的误差取反三角不等式，δ=e−L(u−d*) ≤ 2e−q = 2e−z−r。故有下表。〔[C07] 30–36、59–64，[C05] 26–37，[C03] 57–67〕

|命中条件|必然成立|应读的实证量|
|---|---|---|
|A，z>2e|δ<−r≤0|多少窗上全部合法替换都不及完整修正 [C03][C05][C07][C15][C16]|
|B，r>2e|δ<−z≤0|多少窗上能保证另一个合法替换优于当前赢家 [C03][C05][C07][C15][C16]|
|A 与 B 同时成立|δ<−2e≤0|有更好的替换，仍不能追上完整修正的频率 [C03][C05][C07][C15][C16]|

**任一非空类的未取整 δ 均值为负，来自分类定义。** 可报频率、重叠、差多少，不可据负号另算一条验证。三类没有覆盖所有 δ 为负的窗。取 u=2、p_G=1、唯一合法位移 0 的替换，e=1、q=z=1，δ=−1，两条件均不触发。也可取位移 −1，此时 q=z=2，恰卡等号，δ=−2。整段修正关门时比较假想量。两类同时成立不代表这个窗能在决策时被识别。〔[C03] 57–83，[C07] 59–64，[C15][C16] 28–30，[N01]〕

**分位点。** 先查原约定。若无明文，科学侧建议在首次运行前统一用线性插值，即按从 1 编号的有序样本位置 1+(N−1)p 对相邻次序统计量插值。空集照补页，单窗五点相同。该建议未替代原合同。四窗例升序为 1、2、3、3，按此法 P75 和 P90 都是 3，两个不同的列名调换也可能同值。落实补页第 59 行已有的不等样本核对时，可取 1、21，五点依次为 3、6、11、16、19。〔[C03] 59–67、78–83，[C05] 28–30，[C16] 24–25，[N01]〕

## 第 0 步

先核统筹核收与补页 02，再核设计补充 01、第五版定稿、原计划、第 1 步。共六组原件和相邻回执，回执末行、填时后摘要和对应原件相符。原计划的分位点待定按设计补充更新。统筹列明的手例、可核边界、缺项与所交文字相符。未从文稿通过推定程序通过。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]〕

## 验收计划与纸面复算

下列为审阅侧的合成复算。执行方 p02、p03、p04、p15 实现未交，不能以本件替代。共同复算脚本 [paper_math.py](../paper_math.py) SHA-256 f89898e5757623340b3764d222cc14a3199300c89183f2fec133326ec8afc1a7 [C15]。脚本先取摘要，再执行并在末行复核，结果见 [math.txt](../records/math.txt) [C16]。

|原性质|依据|通过例|单处错误|判断|
|---|---|---|---|---|
|2|补页 24、36|CG 门从 1 到 2，实际增益从 2 到 0，门前仍 2|只清掉开门位|与旧非零增量冲突 [C03][C16]|
|3|补页 25、35、37|S 与门齐平关，N6 开、关分别为 2、0|单改 S 位或单改 N6 位|两次各自抓到 [C03][C16]|
|4|补页 39–53|两臂各九个分数与门组合均符|把严格比较写成含等号|误开。第 1 节另有错排示例 [C03][C16]|
|15|补页 57–83|四窗最短距离 3、3、1、2。B 类在双开和全部可换分别为 −4 和 −3|甲窗只取赢家|两条界仍过，独立穷举能拒 [C03][C16]|

## 前提文件节与扫描

- 前提为统筹核收 [C01][C02]、纸面补页 [C03][C04]、设计补充及定稿 [C05][C06][C07][C08]、原验收计划及证据目录 [C09][C10][C11][C12]。头两节的数学判断只用定义与合成例。脚本 [C13][C15]、[输入核对原输出](../records/inputs.txt) [C14] 和 [C16] 为本机复算证据。缺失的原位与列序按补页 91–96 行保留。未查任何研究输入、受限件、封存或站点。
- 背景为同一线程前次对原计划的复核。工具为本机 research-core、research-analysis、PowerShell、Python 和 v6 文证程序。自有会话 [扫描脚本](../scope_scan.py) 与 [原输出](../records/scope.txt) [C17][C18] 覆盖 5519–5582 行。5576 命中的是脚本自身的扫描词表。嵌套调用为本线程的脚本写出、摘要、执行、原记录摘取及本机文稿生成。截点后另写此页、核验及回报，未发执行指令。没有站点记录或外部数据。〔[C13][C14][C15][C16][C17][C18][N01]〕

首次本机文证核验在数学表 A 行报告缺少同行出处。原稿和 [首次回执](../CLAIMS_SCIENCE_REVIEW_SUPP02_20261226.txt) 保留。此版在三行分别标注定义与复算件，顺改相对链接，不改输入、预期、公式、判据或任何执行程序。自动命中行的原值和差异留本机。〔[C03][C05][C07][C15][C16][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 与设计补充 01 合读。[C05][C07]
SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 原计划与两页补充合读，保持十五条。[C03][C09]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP02_20261226.md | 24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP02_20261226.txt | 4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383
C03 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C04 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C06 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C08 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226.txt | 796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_STEP1_WOMD_R5_20261226.txt | 783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b
C13 | sha | T5\cl_mainline_private_20261226\review_supp02\paper_inputs.py | b81f2c63f3b2b6ad69e445e529541359b1b5683f27f019f6ae49b58e669408b0
C14 | sha | T5\cl_mainline_private_20261226\review_supp02\records\inputs.txt | 8a14dff3488caccd905cd72af6d4823f90172037ae69dc262da7e810c501e342
C15 | sha | T5\cl_mainline_private_20261226\review_supp02\paper_math.py | f89898e5757623340b3764d222cc14a3199300c89183f2fec133326ec8afc1a7
C16 | sha | T5\cl_mainline_private_20261226\review_supp02\records\math.txt | b5b7d509dbf136290d18a43fb67cbb476735ee5bd395192ee679d9de3b5d9d04
C17 | sha | T5\cl_mainline_private_20261226\review_supp02\scope_scan.py | 243544702d18e0669ce43a23bc49a57fe4de9ad64282488c58dbb1f3f9fe5cc4
C18 | sha | T5\cl_mainline_private_20261226\review_supp02\records\scope.txt | bf9a720475d3d6c2f7be87fada26c00a7ceb17bb99f26a84fb89ed745867e168
N01 | nocode | 科学侧数学推导、合成反例、建议和本机工具范围，未执行研究计划
```
