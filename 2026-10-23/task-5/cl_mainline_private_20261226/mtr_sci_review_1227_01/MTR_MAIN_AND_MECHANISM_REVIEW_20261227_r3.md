# MTR WOMD 主表入表意见与机制补充 02 第六版审阅

Tier 1 - 内部科学意见。把重拟合的增量当成替换调用的必要性，会改变论文结论。可用下列对照和原始配对差纠正。〔[C01] 9–23，[C02] 45–64，[C03] 9–38，[N02]〕
Action: none

**仅供负责人在本机原账户核阅。** 本件是总表（六）§1.1、§1.2、§7 的读后补页和签前意见。旧总表、定稿、首读和台账均未修改。无签署、转发、调度或新增读取。〔[C03] 5，[C08] 22–52、349–352、375，[C42] 22，[N01]〕

## 一　两件事的判断

**MTR 先补与其他格同口径的对照，速度接口排在它后面。** 最先改变结论的是正式分支全窗的 S−CG(F0) 配对差和十条固定修正的同时带。没有必要为此等原生上界、校准菜单或速度分层。速度接口的纸面准备可以并行。补表应把“取回已有汇总”和“在原地用已有记录另算配对差”拆清。〔[C01] 9–41，[C08] 106–116、352，[C12] 3–7，[C17] 271–299，[N02]〕

**机制设计建议采用第六版的范围，保留三组权重敏感性。签前改读法，无须新增拟合。** 以两组为主。甲问直接修正之上再加入 S，乙问已有学生再加入 S，丁问把查本窗的方案换成学生方案。若把乙解释成丁，即便数字一个都没错，也可能把“省掉查询后更准”写成“省掉查询就有损失”。〔[C02] 19–32、47–70，[C53] 11–37，[N02]〕

## 二　总表现在可以怎样改

### 2.1　正式分支 F，按原登记的全部场景

前 30 帧 Top-1 ADE，正值表示误差降低，单位 mm。三颗在同一场景先平均，5,858 个场景等权，沿原 20,000 次场景配对重抽。点值就近取三位，原 95% 带下端向下、上端向上。同一带的不同显示精度不改变原判。下面为原表八列，不补造逐颗等级。〔[C04] 1–5，[C14] 7–14、35–52，[C20] 13–26，[C33] 49–50，[C51] 53–141，[C56][C57]〕

| 相对改善 | 06 | 07 | 08 | 合并及原带 | 等级 |
|---|---:|---:|---:|---:|:---:|
| W4　N6 对折外校准 | 0.256 | 0.403 | 0.282 | 0.314 [0.005, 0.613] | C |
| **W2　S 对 N6** | **0.535** | **0.645** | **0.594** | **0.591 [0.225, 0.962]** | **C** |
| W1　S 对折外校准 | 0.791 | 1.049 | 0.876 | 0.905 [0.451, 1.367] | C |
| B　折外校准对原生 | 0.417 | 1.518 | 4.101 | 2.012 [1.542, 2.488] | — |
| W3　训练表校准对原生 | 0.707 | 1.595 | 4.346 | 2.216 [1.655, 2.782] | B |
| B−W3　两校准之差 | −0.290 | −0.077 | −0.245 | −0.204 [−0.521, 0.109] | — |
| N6 对原生 | 0.673 | 1.921 | 4.383 | 2.326 [1.777, 2.886] | — |
| S 对原生 | 1.208 | 2.567 | 4.977 | 2.917 [2.264, 3.581] | — |

本格 Δ 为 2.530 mm。按其定义反推原生均值约 253.026 mm。W2 点值占 0.234%，原带上端按同一分母折算为 0.380%。这是比例尺换算，未估计随机比值的区间。W2 逐颗原带为 [0.030, 1.035]、[0.244, 1.046]、[−0.210, 1.396]。可以写“三次拟合点值同向，极差 0.111 mm”。08 单颗未分出，区间也没有涵盖重新训练的变异。〔[C04] 2–5，[C20] 26，[C51] 123–139〕

W4 三条单颗带均含零。换成训练表校准，合并 N6、S 的点差分别为 +0.110、+0.701，06 的 N6 为 −0.034。两项用各自对原生的改善减 W3 得到，缺直接配对带。正文保留 W4 的合并小正差，同时注明基线。原表中 B 是校准量，后文的加权底另记为 D。〔[C04] 2–5，[C08] 41–50，[C51] 70、114、134–141〕

保留项是 profile/12b/C 与 profile/12b/F 两个去重后的字段和原因组合。各分支有窗数不超过 4 的小格，不能从名单推断恰好两个单元格，无须扣减主表分母。主表八列均有数。来稿转述的 W4 点值小于 2、W2 上端低于 Δ、W2 点值为正三件事都发生。这里仅核命题与结果的对应，没有打开原预测封存件或复验其时间。〔[C03] 32，[C05] 1–3，[C20] 28–35，[C51] 53–55、123–141〕

### 2.2　五模型八格的主句

**可入稿。** 在 WOMD 共同的 5,858 个场景上，五个冻结预测器各自的 S−N6 配对区间上端均低于本格参照。Wayformer、NDPNet、MTR 的区间在零以上，AutoBot 的区间包含零，DenseTNT 的区间在零以下，后者保留 K6 正控例外。此处比较两条从共同校准起点出发的策略。〔[C08] 22–39，[C20] 7–26，[C51] 127–146，[N02]〕

这些是逐格的原带，同一批场景不能当成五次独立复现。差为负也能满足“上端低于参照”，故不能概括成等效。AutoBot nuPlan 留出的 W2 为 3.794，两种带均在零以上并含本格 Δ。Wayformer、MTR 的 nuPlan 留出本件没有新增数。原结论不能推广到两个数据集。〔[C08] 26–39，[C03] 28–30，[N02]〕

**暂不写“直接修正越弱，换对象越有用”。** AutoBot 的 W2 点值 1.209 高于 MTR 和 NDPNet，但带宽约 3.645，后两者约 0.736、0.817。用是否跨零分组，会把估计精度和效应大小混在一起。再以 W4 解释 W2，还会带入 W2 = W1 − W4 的共同减项。可以保留为读后假设。〔[C03] 21–30，[C08] 26–29，[C51] 109–113、129、142–146，[N02]〕

**两条明确的翻案条件。** 以全窗、同权重、同折外校准为准。CG 若改善超过 0.905301 mm，S−CG 点差就转负。若低于此线，仍需直接配对带。旧总表 4.8% 方向规则使用无门 C(F0)，本格分界约 12.145263 mm。W2 已知为正，故无门 C(F0) 的改善若低于界才与预测方向相符，高于界则相反，恰等单列。两个量均未由主表给出。〔[C08] 349–352，[C43] 145，[C51] 130–131，[N02]〕

## 三　对同口径表便条的修订意见

### 3.1　先拿哪一行

第一优先是全场景 S 对 CG 的直接配对差，同时保留 S 对 N6 作原表锚点。十臂按旧表锁定为 N1 到 N6、N6-1se、C(F0)、CG(F0)、M1。另两条 M2、借菜单分别列。全场景与本格可替换窗各用自己的分母、普通带和十臂同时带。在每次场景重抽中，可替换窗分母取该抽实有质量。两种支持不混，不能沿用全窗 Δ 给子集判级。〔[C01] 16–41，[C18] 71–73、748–765、823–831，[C17] 221–222，[C33] 46–53，[C08] 35–39、106–116〕

| 全窗读数 | 容许的结论 |
|---|---|
| CG 同时带下端大于零，其余有含零项 | MTR 的 S 胜过 CG。可与 Wayformer 并列，不能写胜过全部十条。 |
| CG 普通带全正，同时带含零 | 两带同报，按共同口径不计入同时带胜出数。 |
| CG 带含零或全负 | 分别写未分出或 CG 胜出。W2 原判保留。 |
| 十条同时带下端全正 | S 胜过这十条固定修正，限该格、该支持与这批拟合。 |

以上采用既有的保守读法。Wayformer 是此前三格有同口径十臂同时带中唯一十条全正的一格。若十臂缺项，可另报实有子集并标明缺项，对完整十臂的判断留空。两个模型都超过 CG 与两个模型都超过十臂是两句不同的话。〔[C01] 23、37–41、46，[C08] 106–116，[N02]〕

### 3.2　便条第 15 行不能据登记直接断定一次取回即齐〔[C01]〕

| 已核到的程序位置 | 可支持的最小判断 |
|---|---|
| 主入口 28–72、paper29 1–20 | 八列主表外的补表是 W2 与出手损益分解。不能把它当作十臂配对表。〔[C22][C23][C30][C34][C35][C58]〕 |
| fields31 72–86、staged 184–204 | 第 12a 项与原生首选有单列汇总。F_statistics 保存相对原生的总改善和折外校准列，F_acted 保存出手决定。出手但改善为零仍算出手。〔[C15][C24][C25] 526–540，[C60]〕 |
| post27 183–213、289–299、315–328 | 速度程序有全窗 S−CG 点值及分段逻辑，借菜单有自己的计算路径。全窗点值不能代替所需的 CG 配对带。〔[C17]〕 |
| 原登记补充 145–159 | 对列明的臂和 12a 以正式账为准，不能声称证书账也有同义比较。〔[C13]〕 |

最小做法是先核已有汇总的字段、支持和可交付范围。缺的比较才由原保管端在获准范围内从已存列同窗求差，始终只交汇总。登记给出了估计对象，代码给出了保存路径，两者均不能证明每份文件的实际完整性。此处没有确认补表已取回，也没有把同意排期等同于授权。〔[C01] 13–23，[C10] 31–35，[C42] 22、41–42，[N01][N02]〕

**逐位验收要走原算序。** 单颗单窗先用 S 与 N6 对原生的总改善相减，再在同窗平均三颗，沿原场景顺序、抽号和分位求带。另以相对校准的增量交叉核对。先平均再相减、先各自减校准再相减，数学等价但浮点末位可能不同。若要求逐位复现，锚点应沿首读原路径，不能把末位不同直接归因为拿错窗，也不必放宽原验收。〔[C01] 29–31，[C14] 7–10、48–50，[C27] 61–74，[C29] 148，[C17] 208–212，[C18] 748–765，[C53] 42，[C56][C57]〕

**两个菜单保留两套分子。** 原生 H 的全窗均值在正式统计头有校核路径。原生同菜单兑现取 S 原选择放回原生后相对原生的收益，已有字段为 S0_ADE30_mm 减 S_native_ADE30_mm。主表的 2.917 mm 含校准，除以原生 H 只能作为量级比较。校准菜单若 F_gain 完整且获准使用，逐颗逐窗对全部合法替换与不动共同取最大，再平均得到 H_C。对应的分子为同支持的 W1。两项均取均值之比，分母为零留空。CG、N6 不受该菜单约束，比值可大于一。〔[C08] 63–66，[C11] 55–58，[C15] 190–199，[C16] 58–71，[C25] 464–485，[C26] 65–82，[C42] 42，[C59]〕

## 四　合并稿第 49、52、58、62、70 行建议怎样写

用 D 表示按速度组拟合的直接修正组合，X 为 D 加本窗 S 的位移，T 为 D 加学生，J 为 D 加学生和本窗。R 表示同一可替换支持上的折外平均误差。每一组合按各自规定重学权重。上一轮我列了丙、乙，却漏了把甲列为第一问。赞成补回直接配对带，这一行可以从已有组合取出。〔[C02] 17–32、45–63，[C03] 51，[C09] 53–62，[N02]〕

| 原位置 | 建议替换的实质表述 |
|---|---|
| 49–50、58 | 甲 = R_D − R_X，乙 = R_T − R_J。两条带均全正时，加入本窗 S 位移并重学权重，在两套指定起点上均降低误差。若只在乙上分出，限于已有学生时的增量。均不证明非查不可。〔[C02][C53][N02]〕 |
| 52、57、77 | 丁 = R_T − R_X。由 X 改用 T 时，损失点估计为丁，报该差的配对带及上端。由 J 改用 T 时损失是乙。带上端属于这项区间估计，不是绝对最坏损失。 |
| 62–63 | 双方共用先验设计和训练支持。S 在预测时查询候选，学生只在训练时用其示范。若底输给 CG，同时给出 X 对 CG 的直接配对差，防止把补救弱底写成超越主对照。 |
| 70 | 两组为主，三组为敏感性。分别列点值、区间和变动方向。只有一条带跨零时，写“区间结论不同”，不据此认定效应随分组改变。 |

不动丙、戊、己、庚的对照对象。戊为 R_D − R_T，故 **丁 = 甲 − 戊** 在同一窗、同一权重汇总及每次共同重抽均成立。可核对列与符号，仍应从原配对差求区间。合用再比 X 的点差为乙减丁，不能从乙单独判断。庚只和指定的 CG、单用 S 比较。〔[C02] 47–65、85–88，[C53] 12–15、23–26、34–37，[N02]〕

### 4.1　为什么“这个学生拿不全”必须写清参照

**合成反例，任意单位。** 30 帧沿一轴重复，ADE 化为绝对距离。先验相同、底的执行位移为零。在比例 p 的窗上，应移动 t = 12/p，S 恰好移动 t。在其余窗上应移动 b = 4/p，S 不动。只见相同输入的理想平方损失学生输出 12。令训练和评价的比例一致，下面是组合在非负权重下的最优误差。这里考察读法，不模拟随机特征训练器。〔[C02] 17–41，[C52][C53] 4–37，[N02]〕

X 取 S 的系数 1。因 p 小于一半，单用学生位移做组合的最优常位移为中位数 b，误差为 p(t−b) = 8。J 取学生系数 b/12、S 系数 2/3，两个位置都恰好命中。〔[C52][C53] 5–37，[N02]〕

| p | R_D | R_X = R_S | R_T | R_J | 甲 | 乙 | 丙 | 丁 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/4 | 24 | 12 | 8 | 0 | 12 | 8 | 12 | −4 |
| 1/3 | 20 | 8 | 8 | 0 | 12 | 8 | 12 | 0 |
| 2/5 | 18 | 6 | 8 | 0 | 12 | 8 | 12 | +2 |

第一行中，学生替换查询后平均少错 4，但在该学生之上再查仍能改善 8。第三行中，学生替换查询反而多错 2。甲、乙、丙甚至三个点值都相同。这三项无法确定 X 换 T 的代价，原表已有丁即可回答，无须借此增加分析。〔[C53] 11、22、33，[N02]〕

### 4.2　三组权重有价值，判读要对准差值

我调整了上轮只保留分段描述的建议。第六版把主分析固定为两组，三组复用学生预测，只重学组合权重，回答了单靠分段报均值答不了的问题。速度 v0–v2、v3–v6、v7–v9 分开时，直接修正是否比含 S 的方案受益更多。它不需要增加学生训练，实际耗时未测。三组只报甲乙丙时，逻辑上只用到 D、X、T、J 的新权重及不变的单用 S。〔[C02] 27–32、69–78，[C03] 52–54，[C09] 26–37、62，[N02]〕

设 g_Z 为方案 Z 从两组改成三组减少的折外误差。沿用相同场景、拟合外折和学生，三组值减两组值的恒等式如下。〔[C02] 49–51、69–70，[C53] 38–41，[N02]〕

| 读数 | 变化 | 负值表示 |
|---|---|---|
| 甲 | g_X − g_D | 直接修正从细分中获益更多，查本窗的增量缩小 |
| 乙 | g_J − g_T | 学生方案从细分中获益更多，在其上查本窗的增量缩小 |
| 丙 | −g_D | 直接修正更准，单用 S 的相对优势下降 |

若 D 和 X 都改善 2，丙会下降 2，甲丝毫不变。组数改变后，列出变化的方向和大小即可。若要对变化本身作统计判断，需在同一场景同一抽号上对差的变化直接配对。不作该判断时无需新增输出。区间条件于既有拟合与分组，不含选分组和重训的变异。〔[C02] 61、64、69–72，[C11] 67–68，[C53] 38–41，[N02]〕

旧 65.1% 是每段事后只选一条的差额占比，不能估计多条加权的折外改善。合成量级同样不能预测实际效果。旧 +0.126 与 −14.698 只在假设多个端点同时覆盖时有条件意义，保留在审计记录，正文用 NDPNet 既有分层直接带。速度分析也没有检验台账 H11 中按复杂度比较 S 和 N6 的问题。〔[C03] 52–54、58–60，[C09] 26–45、62，[C36] 39–49、90–92，[C37] 411〕

**签前边界。** 保留独立手例和抹去评价折候选后的不变性测试。并列继承写回“训练降幅不超过 1e−6 mm 则继承”，避免等号歧义。学生的随机特征规格、种子和合成通过线按原稿在看到评价结果之前确定。模仿位移表现与实际 ADE 误差分别读。即使甲乙均分出，也只说明指定学习规则从候选查询中获益，不能据此证明先验之外存在不可替代的信息。〔[C02] 29–41、60–64、85–88，[C38] 17–20，[N02]〕

范围上，第六版只接替补充 02 第五版和两张改错页，主体第五版与补充 01 仍并行有效。主体第 25、153 行的四格不自动扩展到 MTR。若将来另准第五格，须分开注明原先已写定的部分和本次看过 MTR 主表才补的部分。不能把整份合并稿追认为首读前写定。本次审阅不构成第二次用标签的放行。〔[C02] 5、90–91，[C11] 25、153，[C38]–[C42]，[C08] 375，[N01]〕

## 五　依据与可复核范围

**第零步。** 来件三份的对应回执末行、文稿摘要，以及私有主表、去重名单和接收证明的摘要与本机接收记录一致。主表复核含四行各五项关系、八项三颗均值、32 个区间的次序和有限性、四个等级及显示取整。重核了报告中的读法，未从逐场景原件重算区间或原生均值，未接站、查封存预测、取得 CG 或新增速度读数。〔[C01]–[C07][C14][C20][C49] 7–37，[C50][C51] 53–149，[N01]〕

**辅助脚本的一次更正。** 我把前一轮负责人原话记录的 64 位摘要只抄入前 54 位。原记录与上轮核验、上轮正文第 95 行完全相符。仅补全抄漏的尾部，所有项目与原判据保留。第一次输出、原因、完整脚本差异及同范围复核依次见 [首次记录](records/intake.txt)、[诊断与差异](records/copy_origin.txt)、[复核](records/intake_r2.txt)。〔[C09] 95，[C12][C44]–[C49]〕

**前提与工具。** 来件、获准汇总、总表、有效设计、负责人原话和原程序是数值及定义依据。上轮意见、旧版设计与台账为沿革。项目技能按 research-core、research-analysis 顺序使用。实际文件与工具摘要列于下方。[主表复算](records/main_table.txt) 和 [独立合成例](records/examples.txt) 分开保存。未对真实样本训练学生，未复现来稿的权重模拟。〔[C01]–[C43][C50]–[C53][N01]〕

[本线程工具输入扫描](records/scan.txt) 覆盖第 13948–14282 行，共 47 次调用，所列破坏性命令词未命中。未覆盖嵌套实现和截点后调用。手工补列为同一批本机原文核行、摘要编排、创建本件与运行文证工具，原件未改。〔[C54][C55][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍管原四格。〔[C11]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 与主体并用。〔[C41]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 仅说明合并沿革。〔[C39]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 仅核原并列口径。〔[C38]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md 仅核合并前读法。〔[C40]〕

SUPERSEDED-OK intake.py 仅追溯首次自检脚本，实际核对以 intake_r2.py 为准。〔[C44][C47][C48]〕
SUPERSEDED-OK intake.txt 仅追溯首次自检的原始输出，实际核对以 intake_r2.txt 为准。〔[C45][C47][C49]〕
```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227.md | 1fc648936793075863d942373b8b787b73132c29adf77d195dac03417ec750a6
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md | 7f35a79d8884a232ca1487323528b6bec21e67bab3f2084e5cdc51f3de1664a3
C03 | sha | T5\cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.md | 7e5b2799d9b439439a65051784fecbbb15d2ca70be4f047c31d8e2f2cffb0bf1
C04 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\MTR_F_MAIN_PRIVATE.tsv | c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b
C05 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\HELD.tsv | 3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb
C06 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\proof.json | f60f115cb83bd4f6c0374fe104759a3d288b03ff2ddc6f61de1908e8dac06c2f
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\receipt_restore241.txt | 0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe
C08 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C09 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 250d582a9e43a3b77b90b86ace4cd1caced4107562e1b504e005982e8f01b293
C10 | sha | T5\cl_mainline_mtr_sign_20261226\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md | ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd
C11 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C12 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C13 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C18 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C19 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C20 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\MTR_WOMD_MAIN_AND_HELD_20261227.md | f0dc98a134a27c654424396b61a6b067588840b8677aff01bc220fca7c52795b
C21 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\REVIEW_BASE_S_20261227.md | ae4b125f489530de041905503e0e90ade23b84ead3719cb66eb9e37c3f2471c9
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\main.py | 24590e6f85e782bc565773afa6779db4c28625420f0e5db04554a4ce28e6f4c5
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\fitted24.py | a5d22349b62871b0d085281a4fcff4ee5de6f77c84988df2afc53640fece50a8
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\three_r3.py | 2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C33 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C36 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\comparisons.txt | 79050170da5c0c38aba9f382f6d4275bbaab337ed17dcf3ad407a77d53d432cb
C37 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C38 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C39 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C40 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md | 9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a
C41 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C42 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C43 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_EIGHT_RECHECK_20261226.md | c5bed9f5744df776d1138cdca0df4857e7170bc4cc2cb892fc34360c72b9e1af
C44 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\intake.py | 979de34d98576a8832371325ea80aa7b1a0e6009e1b2aa5ff80427d6324c7da2
C45 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\intake.txt | a4c335bb7f9739a91178a9cea9053a8d40ebef690200192fdb4b4367d16a50de
C46 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\copy_origin.py | d39a2c4e3c5153b7d6683e71d4355fd5af9838740545e307319dc4f398d0e9c6
C47 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\copy_origin.txt | bc7967ab383f3d07094ce5e336ab6969a3cdf695b5fe5332040956210b03db03
C48 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\intake_r2.py | 1b7e47047cbd1f5c6bd00dee8a8db3ddefb5250b44643e830f171e21a1156920
C49 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\intake_r2.txt | 3e82a225e385d771b557a551b26d8b4aba025c46ecef790437bd7e4bea587189
C50 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\main_table.py | b8782bb7927e9a32fbb8dfce42beffeae3850ba765c82e008f76c7caf404ca1a
C51 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\main_table.txt | 4cbac5f9aaf25fa2b9045bf8211be7d8f50af06d069fa4db1e369535241e530f
C52 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\examples.py | f40a8465acfccf6222951686496120f648b531888b25a8314ec8bce667f96ca7
C53 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\examples.txt | 4bcd6244fb8dfa3b5b125a07a423d4b93995d020f0d2a600f5bcbea6b465112a
C54 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\scan.py | aadce1be773f9108d70cdddad5fa2bba531cc2f94e3c0ffeb1f8b5e4285db86d
C55 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\scan.txt | 358fbab2e4e85fad11dc0c939f98bf1443dea93d678f8f6862a54113e30b9754
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 148 | contains "W2=t['S\|F0']-t['N6\|F0']"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 50 | contains "joint=band(np.mean(list(v.values()),axis=0),M)"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | 72 | contains "return paper29.mtr_f(points, internal['gain24'])"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\main.py | 78 | contains "S_native_ADE30_mm"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 83 | contains "native_top1=plain(i.get('native27'))"
N01 | nocode | 本次科学复核的范围及未做事项
N02 | nocode | 独立推导、反例、判读及排期建议
```
