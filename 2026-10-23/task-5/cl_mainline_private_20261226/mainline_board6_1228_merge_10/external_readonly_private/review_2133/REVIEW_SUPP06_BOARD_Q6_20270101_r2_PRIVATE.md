# 方法切换、未命中代价与多对象扩展的审阅意见
Tier 1 - 若把事后上限当成可兑现成绩或把描述行当作触发条件，会误写论文。可用旧汇总和下列定义更正。
Action: none

第二稿接替本次审阅第一稿，限负责人和主线总表（二）私阅。本文供讨论，未改唯一总表、登记或已签规则，未下发、未打开目标或逐窗评分。来件据 Drive 请求件、私件及会话粘贴的补充 06。前两份摘要已核，粘贴版只核文字。以下把总表原读数、留出汇总复算和研究建议分开。〔[C01][C04][C05][N01]〕

## 一　三个建议

- 主目录请求值得做。先把已交付的结果、出处、限制和相关工作接起来。第四节和第五节末两行涉及新统计，按下面修订口径后只补缺格。主件的补充 04 是配对未来策略，CC 留出复算的补充 04 是命中拆分，二者须分列。〔[C01][C06][C12][N01]〕
- 补充 06 不建议重传原版。保留甲的逐窗择优、分组择优和固定规则。去掉“随机打乱可校正偏差”的读法。乙只在现成位移覆盖时做描述，不能用含零区间认定原因。〔[C04][C05][C09][C10][C11][N02]〕
- 多对象按 CL1225 记录为已触发、扩展待排。保留原判，论文主结论限定单换。主线收尾时再定是否有时间做下一格。若省略，应明确记为触发后因资源延期，并保留已签规则和实际偏离。〔[C18][C19][C20][C21][C22][N02]〕

## 二　总表应先接上哪几条

**原回退表。** 这里 R 是 N6 出手就用 N6，关门才用 S。WOMD 按可替换窗，R−S 估计的是这条具体规则相对 S 的改变。不能把任一行直接改名为“相对最强固定方法”。要主张胜过两条单用，就把 R−S 和 R−N6 配对结果同时列出。分层表另用全窗分母，不能交叉抄数。〔[C01] 280–293 [C02] 935–967 [C03] 67–75 [C06] 38–49〕

| 已有读数，mm | R−S 与原配对带 | 能支持的判断 |
|---|---:|---|
| AutoBot WOMD | +1.661 [−0.382, 3.636] | 对 S 未分出。N6 的非零增量和出手总数等势，在相同支持及弃权必为零下重建 |
| NDPNet WOMD | −0.179 [−0.662, 0.314] | 有原门位，对 S 未分出 |
| Wayformer WOMD | −2.310 [−3.392, −1.258] | 两门使用收益非零代理，只解释这张事后表 |

〔[C01] 285–293 [C02] 935–967〕

AutoBot 内折修正优先再回退一行对 S 为 +2.612 [0.482, 4.640]。内折选修正与决定本窗是否回退是两步。后者用了修正增量非零，缺少与原门位一致的独证，保留代理标记。将这行与已确认的决策规则混报会误判可部署性。〔[C01] 291–293 [C02] 954–967〕

**留出的旧数复算。** Wayformer nuPlan 全窗按原车日和三颗权重，仍以首选轨迹距离为准。S−CG(F0) 的同开、仅 S、仅 CG 三项分别约为 +0.102、+0.083、+0.172。只有一边开的贡献约 +0.255，占显示总额 +0.357 的约 71%。另约 29% 来自都开的窗。门位受动作和打分共同决定，这张表说明收益落在哪些窗，不能把 +0.172 之外全部算成动作效果。原总差两带均含零，比例只为核对点值，不建议进摘要。〔[C04] 9–12、42–45 [C05] 196–205 [N02]〕

以 S 为参照，S 优先回退 CG、CG 优先回退 S约为 −0.172、−0.274。换 N6 时依次为 −0.03482、−0.39135。四行均为汇总点差，无新带。共同出手的 S−N6 为 +0.356530，全窗 S−CG 为 +0.356624，只在四舍五入到三位时同显。〔[C04] 42–45 [C05] 196–205 [N02]〕

**更正历史联系。** 假设台账 H2 和 H10 [private link omitted] 中 CL248 的 +0.38 和 +0.33 拆的是共用参数下的 CGc−Cc 与 Sc−CGc。CL253 修正选参后，S−CG(F0) 为 +5.92，CG(F0)−C(F0) 为 +1.37。H2 已并入 H10。CL259 复现的三条臂对 C-med 分别为 +0.334、+1.703、+7.620。两次均属 AutoBot nuPlan 开发集，当前四块表是 Wayformer nuPlan 留出。可以跨模型追问同一问题，不能当成换了数据集后“各占一半”的重复验证。〔[C07] 41–43 [C05] 196–205 [N03]〕

**已有拆分。** 原生菜单中允许事后挑一侧、另一侧均匀，并保留不动，记 X。固定 S 出手的支持，AutoBot WOMD 的 g*/X 为 0.311 [0.278, 0.344]，NDPNet WOMD 为 0.035864 [0.011268, 0.060023]。这两个数在旧件里，不能把分母换成必须行动的单侧极值。三格同对命中需注明分母。AutoBot 约 29.5%，NDPNet 约 11.0%，Wayformer nuPlan 原生为不加权 8.8%，校准为 9.2%。这三格可对照，不能从中排出五模型的一般难易。〔[C13] 488–489、521 [C14] 63–67 [C12] 260–284〕

**文献式规则已有结果。** AutoBot nuPlan 留出原表 policies.H_cv.average.1_U 为 +2.085，原车日带 [−0.123, 4.294]，4_F_excess 为 +1.959 [0.407, 3.511]，按最近千分位显示。前者是原策略表总量，后者是分量，不拿后者充作整体改善。DenseTNT 的已有补表也有 H_cv 与无门版，沿原保护范围，不作为五格同口径。其他格本次未做穷尽盘点。〔[C08] 68 [C15][C16] 196–217 [C17] 56–57〕

## 三　补充 06 甲部怎样避免判错

令每条观测 i 为系统与窗口，w 是登记的全体权重、和为一。g 相对 C-med，弃权为零。某组方法 A 的三个量取同一支持与同一权重。〔[C08] 19–23 [C06] 13–19 [N02]〕

\[
F_A=\max_{a\in A}\sum_i w_i g_{ia},\qquad
V_A(b)=\sum_c\max_{a\in A}\sum_{i:b_i=c}w_i g_{ia},\qquad
H_A=\sum_i w_i\max_{a\in A}g_{ia}.
\]

同一张分组决策表先受“每档只能用一种方法”限制，去掉此限制才能到 H。故 U=V−F、T=H−F 满足 0≤U≤T。它限制的是这批样本、指定信息与规则集合。泄漏能把实际选择推向任一方向，不影响这条逐样本代数关系。它给不出未来表现的上界。〔[C06] 13–19 [N02]〕

**最需要修正的验收。** 对 S 和 CG，三颗合并的四个门位格里，S−CG 都非负，故只允许一张共用表时 U=0。第 07 颗全窗 S−CG 却为 −0.096455079。若容许每颗各定一条常数规则，06 和 08 用 S，07 用 CG，较合并固定 S 高 0.096455079÷3＝0.032151693 mm。这个例子刻意使用看过结果的分配，证明共用表约束不了逐颗决策。并未检验开发集会选什么。〔[C04] 9–12 [C05] 196–205 [C06] 51 [N02]〕

建议甲部先逐颗按该颗 F、V、H 结算，再平均各颗的差。若还要给三颗共用一张表，另起一行，所有候选都共用映射。按显示值第 07 颗只在仅 CG 开的格中改用 S 还能回收约 0.045，其余两颗约零。相对各颗最佳固定臂的追加约 0.015，和相对合并最佳常数的约 0.047 是两个量。校验时只比较规则能用同一信息时的组内总贡献。〔[C04] 9–12 [C05] 196–205 [N02]〕

**选择机会对称。** 与旧分析对齐，除了原四组，再从相同列取 D={C-med, N6, CG(F0)}，A=D∪{S}。问允许 S 能多拿什么，报 H_A−H_D 及 V_A−V_D，并单列 F_A−F_D。直接拿两套 U 之差会再扣一次固定优势，Wayformer 本批这项为 0.356624 mm。比较有无菜单时，两边只用共同可得的分组信息。把 S 的门给直接修正也要查询菜单，这一行只能解释已查询后的选择。〔[C04] 12 [C06] 25–32、84 [N02]〕

**权重和可用信息。** L、速度与预测难度按清晰的输入定义列出。L=0 窗放回全体，未定义的档显式标记。不得用真实原生误差 J 分档冒充决策信息。旧表分档后又在各格内重算等权，不能直接用已印均值乘窗数复原 V。开发集若已有逐窗评分、输入、门位和兼容的折外定义，切点、并列和空格回退均在开发端确定。沿用留出批分位数时标为依赖整批输入的描述。开发输出若为训练内，须标明。已读留出上的新规则仅作探索。〔[C05] 113–127 [C08] 21、43 [C09] 16–58、142–168 [N02]〕

**验收要改的三处。** 键错位后依然能满足 0≤U≤T，改用等权也能满足两臂恒等式。两者应分别由独立的键序与权重对账捕获。逐窗单格只在单元能区分所有合法决策单位时恢复对应 H。固定切换分别和每个单臂做原配对比较，两条都胜才写胜过两者。事后选择最大值的上下限先列点值。若做重抽需在同次配对中重新选赢家并标描述，不能当作登记区间。〔[C04][C08] 19–23 [N02]〕

建议删除甲 4 的随机打乱校正。出手门和零增量有结构关系，打乱破坏这种关系，也拆散同车日与同窗三颗。就算两组各只有一个样本，打乱组名仍恒有 U=T，无法识别过拟合量。若保留只叫打乱参照，不扣除，不作显著性门槛。〔[N02]〕

索引先按五个模型分别查缺。AutoBot 和 NDPNet 的部分十层结果在旧审阅内，Wayformer 缺首读门位的地方不代填，DenseTNT 留在原保护范围，MTR 不能从门位边际次数恢复两门分组净额。nuPlan 的 AutoBot 留出缺独立 CG，Wayformer 的读后表保留探索性质，MTR 另守原登记。〔[C01] 291–293、921 [C06] 25–32、78–82〕

WOMD 的旧外折成绩可回看固定规则。跨外折训练切换器时，别折的基础策略可能用过被评折。不能据此宣称无泄漏。在不复用被评组标签的前提下，同一外折内部再留完整场景是一种较小样本的另案，详见旧审阅。本件不增加该项，也不把训练内选定的连续组合错当成有限臂切换。〔[C06] 55–72、84〕

## 四　补充 06 乙部能区分什么

Wayformer 留出的四类原留存数组给动作误差、校准替换误差、原生误差平方和及各臂四种误差。这里没有每个动作相对 C-med 的轨迹平均位移，ADE 之差也不能恢复这种位移。只在获准清单中另有逐动作位移时做。已有补充 05 给出校准菜单下“都不同”一类，构成 −0.524、类内选择 −1.248，合计 −1.772 mm。未找到位移也仍可保留这条同类比较。〔[C10] 13–17、87–115 [C05] 169–179 [C11] 26–41〕

**等长也分不出方向与余项。** 两帧的起点误差分别是 (1,0)、(4,0)，一种动作只在首帧沿 y 走 1，另一种只在末帧走 1。两者平均长度都是 0.5，一阶投影都为零。距离误差却各增加 (√2−1)/2≈0.2071 与 (√17−4)/2≈0.0616。仅凭平均位移和总收益，匹配后的残差也能完全来自曲率。这个手例只检验能否识别原因。〔[C01] §4.5 [N02]〕

匹配若可做，以原来的同类均值 M 为基准，记筛后均值为 M′。保留原成员定义，逐窗核 g*−M=(g*−M′)+(M′−M)。想让无限宽时回到 M，就不能在 M′ 一边偷偷排除 S 自己。应报除自己以外有候选的权重，零位移只与零相配。没有可比其他动作的窗保留记账，不作有效匹配证据。补充 05 已有 3 个“只槽位相同”类集合仅含一对，凑不齐五个。范围外补入者须分开说明，不能和严格近邻混作“同样大”。〔[C11] 97–107 [N02]〕

两带含零不足以认定差额消失。如果论文关心哪项亏损较大，比较这两项的有符号配对差，并报告能匹配到的范围。读法限于“限制在相近位移后，平均差额缩小、仍为负或未分出”。即使两项分出大小，也不能直接归因为方向或二阶损失。各类使用事后最优来定义，不能用作决策依据。〔[C11][C12] 286–294 [N02]〕

## 五　多对象的两种问题

CL1225 沿用 Sₖ−N6 的触发规则。对某个 k，点值达到 Δ 且两带下端大于零即触发。Sₖ−S 的用途是描述预算放宽后的边际成绩。它无权否决前一项。〔[C18] 52–58 [C19] 6–9 [C20] 34–44〕

| k | nuPlan 留出 Sₖ−N6，mm | 点值超 Δ，mm | Sₖ−S，mm |
|---:|---:|---:|---:|
| 2 | +3.436533 | +0.251308 | −0.357630 |
| 3 | +3.188270 | +0.003045 | −0.605893 |
| 5 | +2.671195 | −0.514030 | −1.122968 |

〔[C21] 1、6–8、18 [C22] 16–26 [N02]〕

前两档触发。即便忽略装批敏感的 k=3，k=2 的点值包络下端 3.433243 仍在 Δ=3.185225 上方。已有配对带不随这次计算更新。三行的第一列收益各减去最后一列，都回到单换相对 N6 的 +3.794163。原判据对 N6 的版本敏感。原留出复核已列明若改为 N6-1se，三档点值都低于 Δ，不重判。〔[C21] 6–8、18 [C22] 40–41 [N02]〕

AutoBot 开发、WOMD、留出三种评估下，三档 Sₖ−S 的九个区间都跨零。开发集及 WOMD 的 Hₖ 是用真误差引导贪心组合、再真实前向的成绩，只给穷举最优的下界。建议写“放宽预算后，已测的事后贪心策略取得更大收益，决策时同套规则相对单换的额外改善仍未分出”。不将开发和 WOMD 的事后增长套给未核的留出列。〔[C18] 19–29 [C22] 26–36 [C23] 21–24、69–81 [C24] 43–46〕

查询了 假设台账 [private link omitted] 与 台账（二） [private link omitted] 留出交付之后的相关记录以及总表 Q6，未找到撤销触发的负责人裁定。建议主线后优先考虑 Wayformer nuPlan，先明确能否补出同窗 Sₖ−S、对既有修正的比较及配对带。若预算只足再报一次 Sₖ−N6，边际价值小。暂不让扩展占据主线资源。〔[C01] 885 [C19][C22][N03]〕

## 六　相关工作如何接上

现有清单可以作为第一遍索引。需要补入 研究日志 [private link omitted] 的十月复核、十月定向查新、十月下旬云端更新和 Jerry 最早的高效穷举查阅。独立复核、同轮补搜、旧文复读和新增检索应分列。文献检索原档 [private link omitted] 第七节明列第三轮，不能凭目录数量推定独立轮数。下表供定位，不声称已经逐篇重读。〔[C31][C32][C33][C34][C41][C42][N03]〕

| 论文要回答的问题 | 最贴近的先例与已有对照 | 适合写出的区别 |
|---|---|---|
| 事后有没有更好的删法 | [Urano 等，表一和表二](https://arxiv.org/pdf/2506.18291#page=4) 分报全员、学到的选择与事后逐人遮蔽。Super Agents 与 Beyond Accuracy 也纳入删减审计 | 交代候选和评价对象的差异。把本项目的真值排序、随机排序、供体排序多删除放在一起。〔[C18][C23][C24][C29][C36][N03]〕 |
| 用随机对象补位是否已有先例 | [Makansi 等，附录 B](https://openreview.net/pdf?id=POxF-LEqnF) 已用其他比赛的随机对象替换邻居后取平均 | 我们限定同一场景、同一槽位和合法截断外候选，区分补位本身和补谁。〔[C12][C13][C14][N03]〕 |
| 选择和直接修正有没有公平竞争 | 历次查新已有冻结选择、RECTOR 固定模态重排、预测后处理、Liang 等冻结主干的输入与输出对照 | 明确共同信息、可执行策略和查询成本，避免以跨论文成绩排名替代同题比较 |
| 事后与可兑现之间相差多大 | CL270、CL473、CL638、CL651 与专项查新分属不同问题 | 增量证据在同批菜单、匹配供体、决策基线和可复核的实际比较。只对查阅范围陈述 |

〔[C18] 22 [C23][C24][C29] 172–176 [C30][C33][C34][C35][C36][C37][C39][C40][C41][N03]〕

[旧 Zenodo 记录](https://zenodo.org/records/23137015) 返回 410，页面写明由所有者撤下。[现有记录](https://zenodo.org/records/23266553) 可读摘要，页面元数据列文件禁运至 2027 年 10 月 9 日。论文以现有记录定位，不能称已排除全文重合。Crossref 旧清单中 W0648、W0552、W0378 均列为优先待取全文，本文未把旧状态冒充新取文结果。〔[C38] 6–13 [C39] 15–16 [C40][N03]〕

## 七　AutoBot 补丁第五版

AutoBot 第六项的首个模拟世界有 15 折，每折 2 种分组、5 条臂。原核未过的 24 项，新缺口上端最大约 6.30×10⁻¹⁰ mm。原已过的 126 项最大约 0.00099241 mm。候选权重、拟合权重和预测均逐字节一致，耗时约 3,593 秒，含整个世界的流程。这个时长不能直接当成新路径的额外开销。此处只报首个世界的模拟证据。〔[C27] 75–103、174–199 [C28] 1–9〕

本机基础版 entry.py 以补丁中的三个差异块按行核匹配，在内存应用后与补丁中 formal_evo_entry.py 指定的完整摘要相同。未向仓库传文件。补丁中普通候选不可用可保留原证据，方向不可行或上下界矛盾须保留原缺口、失败阶段和原因并停在未验过状态。不能把证明器异常解释成权重有错，也不能将原核未通过改记为通过。入口诊断与其他部署的摘要合并仍由 Claude Code 单独复核。〔[C25] 68–130、195–245 [C26][N02]〕

**本件边界。** 新统计、原岗派工、共享写入、真实目标读取均不在本次审阅内。未取得的逐动作位移、开发集逐窗表和真实门位继续列作待核。未将四种模拟世界的验收写成机制结果。〔[N01][C10][C27]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270101_r7_11.md | 8156682cb39dbef832c1ddcbd565bbad9b866a6e97299cf91b390f8e531d295b
C02 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C03 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C04 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\verify_weighting_20270101.txt | f7ffb36c1cd0a4881c9402f4134c71beabac740ca42b404322e0a3d99304e523
C05 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\CC_WF_READBACK_AND_MTR_PREFLIGHT_20270101_PRIVATE.txt | e710d2dba0f8bd74df065ecd3b2974ae4490c5b409b0fd92cff334d15de16627
C06 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\OOF_SWITCH_AUDIT_20270101_r4_PRIVATE.md | 847129b3f6d07c3c930ad2677a9f7e39c7f6c4048b8bfdb8248c1778f2e2d2a5
C07 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\strata.py | dc4f2a5856365b10cac0a0cced846f6d879905c2d81b8dfbc36edbb3bf9035a2
C10 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\retain_r2.py | e8a5d8579900649a059c847a32b35d6cb93682d0ed9b454dcedc249ff0046d50
C11 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP05_20270101_PRIVATE.md | 7682019c67dd0b779fefb74f4b4a366ff9be522210c957164b64c4d7555edab3
C12 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md | fda84f9dc6076765afe8905904c1c71f414f487a1a2e0fe8f7627c0830ad7bde
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md | ab2e3230a1c1d4d2f3c28ef6d2b8a05d944ca93f169578c387f612286f847eb6
C14 | sha | WITHHELD_INPUTS/record_040 | c4a1ed029c27d6aa72a70f6ae139f66517ea1bdcb9e7285aa44943c875dd2d4f
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\policy.json | 3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C17 | sha | T5\cl_mainline_dense_role_20261222\SUMX_READ.md | 68824b3ada908fce867b2cfdebb3f7837f3cb95c50b8d2484a0386c3b8c31637
C18 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C19 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C20 | sha | T5\cl1330_hp_origin\site30\paper30.py | 0da43aa9dd1620be45e3ab64c00f38f16ecb59efd53b9b9c5a80e1ad9e0a0191
C21 | sha | T5\cl_mainline_q6_seed_review_20261220\VERIFIED.txt | 6d56c1e7ae197f60e5477c21c5028411dd6da59e21bd838554d858b6a0812cb1
C22 | sha | T5\cl_mainline_q6_seed_review_20261220\REVIEW_r2.md | d262f99e7c6405d8b1a03294e5fc547f9f8de8869b38e7de09f9e1d18d9bda00
C23 | sha | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 1f5297c60e7d39cdf4070401078d9e9e4eba056d5900b48c8004e98d0b0dfaa5
C24 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_TRAINING_PROOF_r5.patch | f2c39c06f7c957d74cd48da53370186fb61d9abf37b83f2469c5ea81c0f23e2e
C26 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\entry.py | 9dfe1c24055a4ac5f49b266b3c82546b221348302a924031b9bad824739b1edf
C27 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\check_ji.py | 2276a8b9287c9b1dc1c69b7e2fa0cb074cb89b41fbb49eaed4759aab7ae434e7
C28 | sha | WITHHELD_INPUTS/record_048 | 57b6ea1ac5076f440d91bd5996698c4f79c45bfb6ec7509536bf88cc8303cf95
C29 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f
C30 | sha | T5\cl638_feasibility_survey\READING_CL638_SURVEY_ANSWERS.md | bec96ef81cb5f3ba13644132f65b2e9e50f8a64a4e834110bdefe723e7091b90
C31 | sha | T5\cl112_lit_review\GAPS_AND_ENTRY_POINTS.md | df943390f279a1cdbf698df0eab120030b119bf4bd1bc46463bbedd3fc8d5641
C32 | sha | T5\cl113_lit_crosscheck\CROSSCHECK_REPORT.md | c79214adf2c7bfe9d8d4b449319aea06023a62c7f46c4f153612818647097a99
C33 | sha | T5\cl188a_lit_round3_codex\REPORT_CL188A.md | cb5489d23cef92cf20087ca93417c3bbe921bce0fa0fedf84efcb60b3a89ce01
C34 | sha | T5\cl188b_lit_round3_claudecode\REPORT_CL188B.md | b94443d11ff3158375ef0bd052b24b3882e6111e687b3043aafdd5fab54542c2
C35 | sha | T5\cl270_lit_search_mechanism\REPORT_CL270.md | e0dad5de25f6f5e09e335dbae69b5934f71ba9478b5877b226a00f051acd97a9
C36 | sha | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | e2c8ab67a04f5730520a3089479066f6a8185b6a64583604afb3a177a07197ac
C37 | sha | T5\cl651_reading_lit_and_handoff\READING_RECORD_LIT_RERANKING_AND_HANDOFF_STATUS.md | 97fca4fc8e1c32b3b9b8f56996ba31cf538a63d10853d2342893b17e0298069b
C38 | sha | T5\novelty_crossref_20261226\INDEX_CROSSREF_20261226.md | 558fcaa7298a63c85466a0970ac960a9f8f25b1d3ec44376c7b3ffec39fc577e
C39 | sha | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
C40 | sha | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | f9ac23918d17384c8970e1518095f51d26d8b0fd09c25d57337958943d01ad46
C41 | sha | T5\hq_literature_review_notes\INDEPENDENT_SYNTHESIS_20261125.md | 3fa2e375ac6406941208c7dd2aab3899a902866306e2ad91cf020dd9516251e5
C42 | sha | T5\lit_jerry_v2_cc\REPORT_LIT_JERRY_V2.md | b85c0fd8b16111ce9d7f750fe5606b81c0edf9d99d35f9bb22defc0477385c32
N01 | nocode | 本件为对负责人两份来文及会话补充文字的私下审阅。范围与授权以会话为准。
N02 | nocode | 文内算术从所引同分母汇总直接得到。公式、限制、反例和可选改法属推演，未用逐窗数据新算。
N03 | nocode | 文中以直接链接标出在线台账、日志、文献和记录页。原文的查找范围及未读项在相应段落列明。
```
