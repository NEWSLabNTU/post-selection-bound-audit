# 把关记录：NDPNet WOMD T1 补做合并交付、响应表、做深咨询答复

Tier 1 - 若这里判错，影响我对一次交付和一次咨询的判读，可回原件纠正；本件留在 T5，不发执行方和统筹，含不进台账的数 [N01]。
Action: none
写于 2026-12-25 14:10，主线总表（二）（Claude 对话）。技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 一　结论

- NDPNet 补做合并的交付可以收 [C01]。CL176 照登记口径两对记未出，一对给出 [C03][C04]。
- 登记主表（F0-29 视图）各行不在导出件里，带和状态我读不到；导出件带的是 F0-36-weight6 视图 [C05][C06][C07]。已另写一件请统筹安排补导出 [N02]。
- 咨询答复读完全文，1,424 行 [C20]。它的十节里有四处指出我材料包 A 部分不精确，我核了其中三处，都属实（第七节）[N02]。
- 对甲乙丙丁：甲扩大，丙降为描述，丁改用固定族的同时带，乙排到最后；另有三项新的值得做（第六节）[N02]。

## 二　NDPNet 交付核对表

- 摘要：交付件、主导出件、事后对照导出件，本机重算与交付所列相同 [C01][C02][C08]。
- 主表那段计算未变：执行方报造数根上 634 个叶 0 个差、负对照报 1 个差。我读了差异件的写法（逐块隔离，原三行计算未动），没有重跑；这一条算执行方自述加我读过差异 [C09][N03]。
- CL176：20261006–20261007、20261006–20261008 两对未出，原因是正向并列各 1 窗，都在 20261006 [C03]；20261007–20261008 给出 73 行 [C04]。
- 三种取法（事后，非登记）：06–08 一对三种全同 [C10]；06–07 一对 402 栏里 6 栏随取法变 [C11]，取账本次序最后一个时对账不过 [C12]。这 6 栏不作读法 [N03]。
- 三颗都过可用性门槛，合并状态 joint [C02]。
- 20261008 的 N6_threshold 有 609 个非有限值 [C13]。是哪一种、落在哪几折，未核，已请补 [N03]。
- 导出件只带 F0-36-weight6 视图：导出程序第 51 行 [C06]，写出处在 ndpx4 第 186 行 [C07]；主表只用来核对 [C05]。登记主视图是 F0-29 [C14]。

## 三　读到的数（毫米；出自主导出件，由我的脚本读出）[C02]

- 原生误差三颗 246.949、243.051、249.481；Δ 为 2.465 [C02]。
- 事后上界 H 三颗 36.627、35.364、37.330，均值 36.44，占原生误差 14.8%（复算）[C02]。只删上界 Hdel 三颗 29.191、28.749、29.954，占 H 约八成（复算）[C02]。原生六路上界 H_nat 三颗 146.986、142.612、148.525 [C02]。前 5% 的窗占 H 的 0.475、0.488、0.470 [C02]。
- F0-36-weight6 视图合并行：C 对原生 −0.065 [−0.298, 0.168]；N6 对原生 0.192 [−0.208, 0.602]；S 对原生 1.047 [0.399, 1.686] [C02]。
- 同一视图：W4 为 0.257 [−0.084, 0.595]，状态 D；W2 为 0.855 [0.363, 1.331]，状态 C；W1 为 1.113 [0.501, 1.708]，状态 C；W3 待定 [C02]。状态定义见合同第 61 行 [C15]。
- 同一视图各臂对 C：CG(F0) 0.528、C(F0) 0.296、M1 0.265、N5 0.273、N2 0.232、N1 0.204、N4 0.194、N3 0.192、N6-1se 0.104、S-donor 0.313、M2 −0.595 [C02]。S 高于十条直接修正，其中最大的是 CG(F0) [C02]。
- 主视图（F0-29）我手里有 W2 的点值：补充表三颗 0.296、0.724、0.489，均值 0.503 [C02]；补充表与 K7 的 S 出手数同为 2397、698、1154，所以补充表属于主视图（推断）[C02][N04]。主视图的带、状态、W4、W1 都没有 [N04]。
- K7（合同第 77 行，原始输出上的分解）[C16]：事后选择器下 J0−JR 即 H；JD−JR 三颗 11.179、10.587、12.221，占 30.5%、29.9%、32.7%（复算）[C02]。S 实际选中的那个物理动作在原始输出上的收益三颗 0.381、0.901、0.577，均值 0.620；同一批动作里只删不换对原生的收益是 −0.304、0.246、0.072（由 JD−JO 取反）[C02]。
- K3b：T 三颗 0.176、0.176、0.174；六个定向比在 0.154–0.195 [C02]。K3a（06–07 一对）：可替换窗上 H_w 的秩相关 0.605；窗内各动作收益的秩相关均值 0.135；两颗选中同一动作的窗 160 个；只删上界的照搬比 0.197、0.194 [C02]。
- 投影（不进台账、不给统筹）：L 为 0.8795 [0.8762, 0.8826]，K 为 0.9032 [0.9005, 0.9059] [C02]。
- 终点误差合并：三颗都过；W2_FDE 1.812 [0.435, 3.086]，W4_FDE 0.185 [−0.650, 1.031]，H_FDE 125.893 [C02]。
- 第一轮对照：随机替换在全部窗上的均值三颗 −1.199、−1.041、−1.011 [C02]。

## 四　响应表（无标签）

- NDPNet：逐位相同的替换动作极少，Top-1 与同出槽只删不换相同的占替换动作 0.006%–0.024% [C17]；位移小于 1 毫米的替换占 26.9%–32.7% [C17]；每窗最大位移均值 200.4–204.6 [C17]。
- AutoBot、Wayformer：逐位相同为 0；位移小于 1 毫米的替换，AutoBot 占 31.95%–32.49%，Wayformer 占 13.99%–17.29%；每窗最大位移均值 186.6–224.7 与 191.5–210.8 [C01]。
- DenseTNT 的表在受限文件夹，我已读，数值不抄在这里 [C18][N05]。
- 一个观察：已读到的几张表里每窗最大位移的均值都在两百毫米上下，而 H 的均值相差一倍；位移幅度本身排不出 H 的高低（复算与推断）[N05]。

## 五　与封存判断对照

- NDPNet 主读数那一件 [C19]：第 1 条（三颗都过）发生；第 8、9 条（照搬比均值小于 0.5、小于 0.3）发生；第 10 条（L 不低于 0.80）发生；第 12 条（换入项不到三成）没有发生，是 31%；第 13 条（只删占七成以上）发生 [C02]。第 2–7、14 条要等主表 [N06]。我已经看到 F0-36-weight6 整行和主视图 W2 的点值，这几条从现在起算半盲，记在这里 [N06]。
- 响应表那一件 [C21]：第 1 条（NDPNet 退化占比不低于 5%）没有发生；第 3、4 条发生；第 5 条没有发生；第 9 条在已读的四张表上成立；其余等 MTR [C17][C01][C18]。
- 咨询那一件 [C22]，逐条结算（我现在的判断与理由在第六节）：第 1、3、4、5、6、8、9、11、14、17 条发生；第 2、10、13、15、16、18 条没有发生；第 7 条（乙）它给的是有条件保留，算发生；第 12 条它把单一指标放在第三条异议里带过，算半条 [C20][N06]。

## 六　咨询答复：我的独立判断

- 它的第一优先（原始上界到校准策略的桥）[C23]：成立，而且 NDPNet、DenseTNT 已经有一半——K7 的 S 一栏就是它要的“S 选中的物理动作在原始输出上的收益” [C16]。NDPNet 上这个数是 0.620，对 H 的 36.44（复算）[C02]。我原先没有把 K7 当这个用 [N07]。
- 校准菜单上界 H^C [C24]：它给的界我验算过，成立——逐窗 H^C 落在 H−b 加减校准位移 m 之间 [N07]。DenseTNT 的结论就卡在 m 这一个无标签的量上，值得先要 [N07]。精确值要逐动作“校准起点上的误差”，读过的两格补不出，没读的格可以在接标签时多留一栏 [C25][N07]。
- 可替换窗占比 [C26]：成立，算术我复过。按可替换窗折算，几格 H 的差距缩小很多；主表应加一列占比 [N07]。合同第 43 行写明 C 用到全部窗、含不可替换窗 [C27]，所以合同 R3 三格里不可替换窗对 W4、W2 的贡献是零；AutoBot、Wayformer 两格是否如此未核 [N07]。
- 甲：保留并扩大。它的覆盖半径界 0 ≤ H(M) − H(B) ≤ r 我验算过（三角不等式），无标签可算 [C28][N07]。第四节的观察也支持不停在最大位移上 [N07]。
- 丙：它判为描述而非机制检验，理由是分数同时决定出手、W2 里含 N6 的负号 [C29]。我同意降级 [N07]。
- 丁：它指出用现有折外分数再去选臂会把评估折的标签漏回来 [C30]。这一条我原来的写法没有防住，接受；改用十条直接修正的同时带（它的 4.2 B）[C31][N07]。
- 乙：有条件保留，排在同架构的“共同最优”和“位移搬运”之后 [C32][C33]。同意 [N07]。
- 它最想要的比较（把锁定的直接修正投到菜单上）[C34]：P(q) 那一支只要留了逐动作校准起点误差就不必再读标签；L(q) 那一支是新轨迹，要新的评分 [N07]。
- 候选预算曲线的策略一半 [C35]：要 S 对每个候选的决策分数，属无标签可重算，工程量中等，放第二批 [N07]。
- 不采纳或暂缓：新的排序器、分布式先验、非自车目标、加大对象预算重训——都要新训练或大量新评分，与它自己的排序一致 [N07]。

## 七　我这边的错

- 材料包 A 部分第 34 行写各臂共用同一份预测残差 [C36]。合同写的是同样的先验列、各自调参，拟合出的先验、尺度和门可以不同 [C37][C38]。我沿用了总表的说法，没有回合同核 [N08]。
- A 部分第 50 行写各模型同一批 5,858 个场景 [C39]。个数相同我核过，场景清单逐个相同没有核 [N08]。
- A 部分把 F0 写成各模型都是 36 列；合同的主视图是 F0-29 [C14]。今天读 NDPNet 导出件时才对上 [N08]。
- 答复 10.4 指出总表里“2.1% 和 11.8%”与 DenseTNT 那句用的基线不同 [C40]。算术我复过，属实；总表（五）下次改版时改 [N08]。
- 本轮中途我曾把 K7 的 S 一栏当成主表的 S 对原生，据此推了主视图的 W4、W1；回合同第 77 行核对后撤回，没有外传 [C16][N08]。

## 八　已读与未读

- 全文读：交付件正文第 1–142 行 [C01]、差异件前 90 行 [C09]、导出程序 ndpx3 的说明与 weight6 和 primary 两段 [C05]、ndpx4 的说明与 project 一段 [C07]、主导出件（脚本逐组读）[C02]、NDPNet 响应表第 1–75 行 [C17]、DenseTNT 受限表全文 [C18]、咨询答复全文 [C20]、咨询交付说明 [N09]。
- 未读：交付件第 143–422 行的 AutoBot 与 Wayformer 逐行表（要点取自正文）、事后对照导出件的逐栏值、第 11 项各键、F0 对齐与 R2 各栏的定义、答复 10.3 所指的留出速度分档表的加权口径 [C41][N09]。
- 未核：答复对 B8 各行的引述我没有逐条回台账快照对 [N09]。

```claims
C01 | sha | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 6ca23974fd16c318d0469b1db24627548414f1c1eb244e3a75afc596713565ae
C02 | sha | T5\cl1329_keyan11\ndp_t1\r6\delivery\NDPX4_OUT_NDPNet-CL1330-T1-a01-rejoin.txt | 0958dcc60357c174939f210b9316641ef41a437cb1029f5c6b449dc386cbc924
C03 | line | T5\cl1329_keyan11\ndp_t1\r6\delivery\report_facts_01_run01.txt | 4 | contains "PAIR 20261006-20261007 cl168_rows 45"
C04 | line | T5\cl1329_keyan11\ndp_t1\r6\delivery\report_facts_01_run01.txt | 6 | contains "PAIR 20261007-20261008 cl168_rows 45"
C05 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 12 | contains "W2, W4 of restricted_summary.json and joint.json at full precision (paper1309.COLUMNS);"
C06 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 51 | contains "VIEW = 'F0-36-weight6'"
C07 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx4.py | 186 | contains "weight6=w_rs), summary=stats, controls=ctl, projection=X.projection(j),"
C08 | sha | T5\cl1329_keyan11\ndp_t1\r6\delivery\NDPXP2_OUT_NDPNet-CL1330-T1-a01-rejoin.txt | 65023a5b58d7374c0b9b87e74d1fffc06370774456116bd1246a4a8ae953ed28
C09 | sha | T5\cl1329_keyan11\ndp_t1\r6\delivery\DIFF_EXTENSION_ISOLATION_NDP_T1_20261225.diff | 58dd89584bbd00e9d42f01f1a7f4ddaee1df3aae2964da3f6eed0712d80d147f
C10 | line | T5\cl1329_keyan11\ndp_t1\r6\delivery\report_facts_01_run01.txt | 14 | contains "POSTHOC 20261006-20261008 independent_of_choice_all True rows 73 fields 402 fields_differ 0"
C11 | line | T5\cl1329_keyan11\ndp_t1\r6\delivery\report_facts_01_run01.txt | 10 | contains "POSTHOC 20261006-20261007 independent_of_choice_all False rows 73 fields 402 fields_differ 6"
C12 | line | T5\cl1329_keyan11\ndp_t1\r6\delivery\report_facts_01_run01.txt | 11 | contains ""ledger_last": {"positive_ties": 1, "recon_ok": false}"
C13 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 25 | contains "20261008 的 N6_threshold 有 609 个值不是有限数"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "**F0-29** on eligible windows"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 61 | contains "C l>0,u<Delta; D l<=0,u<Delta"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 77 | contains "K7 A descriptive"
C17 | sha | T5\cl1329_keyan11\resp\ndp_delivery\MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md | 114684903fe9400ad79be9c161256f434ba921ce8e4a46a53fa77dd3a41d1027
C18 | sha | T5\cl1329_keyan11\resp\dt_custody\DenseTNT-resp-tables-r1\TABLES_DENSETNT_20261225.md | 153b04b0afd51c52946330890b2c99f09932f9e09803a648a8471036d6f4a8c6
C19 | sha | T5\cl_mainline_sj_20261225\SJ_NDP_T1_MAIN_READING_20261225.md | ab909fad3348baa624dc10122b65f8388b7fdd69c29f4afd3a5bafc31de187fd
C20 | sha | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | d58916644aefd3def9740f91d52464bfd569bf9fd56fe3f0c0a1e750dc636c55
C21 | sha | T5\cl_mainline_sj_20261225\SJ_RESPONSE_TABLE_FIVE_MODELS_20261225.md | fc359616f7df99c0abb85d460881514654efd90ee0478d517e820e41a2f5e36f
C22 | sha | T5\cl_mainline_sj_20261225\SJ_CONSULT_DEEPEN_20261225.md | f8ed9da14a2067be44ac687699a6413da551948aa6171277c69a93a237bb9e25
C23 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 702 | contains "## Priority 1. Build the missing bridge from the raw oracle to the calibrated policy"
C24 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 355 | contains "## 3.2 The most important missing quantity: the calibrated-menu oracle"
C25 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1206 | contains "If only one additional outcome scalar were possible"
C26 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 976 | contains "## 6.1 The most important cross-model control is intervention eligibility"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 43 | contains "apply to all final windows, including ineligible ones"
C28 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 811 | contains "## Priority 3. Characterise effective menu size in prediction space"
C29 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1118 | contains "**C. W2 stratified by N6 score or residual norm**"
C30 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1119 | contains "**D. Nested family envelopes**"
C31 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 561 | contains "### B. Add paired uncertainty for the finite comparator family"
C32 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1117 | contains "**B. Cross-architecture transfer**"
C33 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 865 | contains "## Priority 4. Diagnose cross-seed transfer through common optimality and response transport"
C34 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 585 | contains "## 4.3 The comparator I most want: projection of a locked direct correction"
C35 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 756 | contains "## Priority 2. Put decision-time value and hindsight value on the same candidate-budget curve"
C36 | line | T5\cl_mainline_consult_deepen_20261225\PART_A_BRIEF_20261225.md | 34 | contains "Within each model all arms share the same features, the same predicted residual and the same folds."
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 46 | contains "Same prior columns/source as N6 but own tuning"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 57 | contains "Their fitted priors, scales and gates may differ"
C39 | line | T5\cl_mainline_consult_deepen_20261225\PART_A_BRIEF_20261225.md | 50 | contains "WOMD cells use the same scenes and the same fold rule for every model (5,858 scenes)."
C40 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1305 | contains "## 10.4 There is a baseline mismatch in B2's comparison of correction to oracle"
C41 | line | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | 1282 | contains "## 10.3 There is an aggregation issue in the held-out speed table that should be checked"
N01 | nocode | 本件的定级、去向与所用技能版本
N02 | nocode | 主线总表（二）的把关结论
N03 | nocode | 核对表里属于我自己读或未核的部分
N04 | nocode | 对主视图现有数的说明，含一处推断
N05 | nocode | 响应表的读法与受限数值的处置
N06 | nocode | 封存判断的结算与半盲说明
N07 | nocode | 主线总表（二）对咨询各项建议的独立判断与验算
N08 | nocode | 主线总表（二）自己的错误与处置
N09 | nocode | 已读、未读与未核清单
```
