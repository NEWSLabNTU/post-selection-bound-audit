# 补充 04 第五版审阅　两条路径值得算到哪一步

Tier 1 - 若遗漏固定中心的对照，会把更换残差分布引起的动作变化算给中心。内部方法审阅，未写入登记，未放行读取。〔[C01][C14][C18][C20][C25][C26][N01]〕
Action: none

**建议负责人签署所给第五版，仅确定方法和读法，不把交互列为签署条件。** 第五版主动放弃单独归因给中心。两项合计恰好回答承诺的两问。交互回答另一问，即“局部残差相对共用残差的优势，在另一种中心上能否保持”。其价值不足以要求新增真实读取项目。下文保留反例与两条路径的推导，供审稿时界定证据。〔[C01][C05][C06][C25][C26][C27][C28][C31][C38][N02]〕

咨询前我倾向补一对交叉排序，目的是防止第四版把混合项当作中心收益。查到第五版的第 139 行明确撤回这项主张，理由随之改变。决定权仍在负责人。本件不代签，不发统筹或执行方，不改变原四格与 MTR 的授权，未读取真实标签或逐窗结果。〔[C14][C26][C27][C28][C31][C39][C84][N01]〕

### 签前核对

第五版对应回执为同名的第三份，摘要与负责人给出的原文一致。逐处对照第四版，第五版保留 F1、F2、F3、F4 与 I 的定义、独立选参与两种供窗数的分歧处理。用同一批外折评价，三颗先在场景内平均，场景配对重抽。P12 虽用真实菜单，模拟真值不产生真实效果证据。〔[C02][C03][C26][C27][C28][C30][C31][C85][C86][C87][C88]〕

| 第五版要回答什么 | 实际比较 | 允许的表述 |
|---|---|---|
| 同一个中心，看误差分布能否改善排序 | 固定局部选择臂的参数、菜单、中心与出手，用局部经验分布选的动作，减去离中心最近的动作 | 局部中心上，两种排序的平均改善之差。在最近动作本来过不了门的窗上，仍可能只是少亏。〔[C26][C89][C90]〕 |
| 按车速借误差与原始全池谁好 | 同一参数、同一数值门槛，各自开门，比较实际执行结果 | 比较两条具体规则，包含中心、分布、供窗份数和开门的不同。不能说纯粹是车速信息的价值，也不能说胜过单独调参的全池策略。〔[C26][C84][C91][C92]〕 |
| 谁赢得主比较 | 从合法菜单选择与几何中位数修正按同一规矩各自调参，得到 F1 | 以实际 F1 和供窗数核对为准。I = F2 − F3 描述相对位置变动，F2、F3 还需各看。〔[C26][C85][C86][C87][C93]〕 |

**上限和零点。** 逐窗记出手标记为 A 与 A池。实际执行的两位移是 A d_Q、A池 d_池，故第二个总差的绝对值不超过它们的平均轨迹距离。我对四种开关组合分别核了 4,096 个五帧合成例，逐窗两式及上界均吻合。轨迹相同也可因门不同而产生收益差。〔[C26][C29][C37][C38][C94]〕

在精确几何中位数处，重合帧要用长度不超过 1 的向量补足合方向。101 份在零、100 份在 2、动作取 1 时，给每个重合点补 −100/101，实际余项平均与代价都为 1/201。若都取零，余项平均是 101/201。有重合点的 4,096 组合成轨迹也通过。这里只校验恒等式。总表原 D ≤ g 可以沿用零向量，数值近似解仍按性质 42、47 保留容差与求解缺口。〔[C03][C26][C37][C38][C78][C95][C96]〕

**把两问和主读接上，现成的动作就够。** 用 V 表示选择臂参数下、按它的门 A 执行、在全部可换窗上的平均评价改善。Q 为局部选择，M 为离局部中心最近的合法动作，m₁ 为选择臂自身的局部几何中位数，R° 的值即 V(m₁)。把独立调参的修正臂实际改善记作 U。〔[C26][C45][C89][C93][C97][N02]〕

> F1 = [V(Q) − V(M)] + [V(M) − V(m₁)] + [V(m₁) − U]。〔[C26][C45][C46][C53][C54][C97][N02]〕

第一项就是第一问。第二项量从连续中心改拿最近合法动作的实际变化，第三项含独立拟合与开门。三项都可以为负。第五版模拟未来上的 c 与 c+b 非负，不能替换本式的真实评价差。若将过门前的 c 写进逐窗同参差，两个相消位置都应乘 A 记账。不必新增读数或另报一套带。〔[C26][C45][C97][C98][N02]〕

同一手例还能说明为什么不能拿第一问替代 F1。对 (3,0)、(4,0)、(5,0) 各给 67 份，中心 (4,0)，两候选 (5,0)、(4,0.8)。把同一分布用于合成评价时，重新排序比最近动作多 0.120417，最近动作相对中心少 0.453750，合计仍输 1/3。预测和菜单不动，若改在 (5,0) 上评价，合计反为 +1。这是同参固定门的手例。两臂各自拟合时还要加上最后一项。〔[C53][C54][N02]〕

**比交互更能影响主张的量是 F1 减第一问合计。** 它恰是 V(M) − U，描述沿用选择臂的中心与开门、只把动作换为最近候选后，是否仍领先独立修正。只有原差可靠为正、替代差可靠为负，才可写这次替换使领先反转。替代差含零只能写未分出。若只拿到两条带就不判断这个差的精度，不能把端点相减当新带。此处是解释恒等式，不建议增设判据。〔[C26][C46][C53][C54][C55][C56][N02]〕

**第五版的“换动作”和“出手”也有顺序。** 原式先用局部动作的门 A 比两个动作，再对全池动作换门。若反过来归账，例中一笔为 +3、另一笔为 −2 会变成 0 与 +1，合计同为 +1。这不损害第二问，只需遵守第五版在附录交代的顺序，不说哪一笔是唯一来源。〔[C26][C45][C46][C55][C56][C91][C99][N02]〕

## 一　先分清上一轮究竟固定了什么

用第四版的选择臂、同一外折、同一先验、菜单、动作顺序、参数和门槛。m₀ 是先验加全池误差的逐帧几何中位数乘 κ，m₁ 用局部供窗。每行固定中心，每列固定一份残差轨迹的经验分布。〔[C01][C60][C61][N02]〕

| 中心 | R　全池只减一次全池中位数 | E　每个供窗先减自己的近邻中位数，再合池居中 | L　局部供窗减该局部中位数 |
|---|---|---|---|
| 全池 m₀ | P，第四版的原样全池 | N₀，仅本轮推演 | Q₀，仅本轮推演〔[C01][C24][C25]〕 |
| 局部 m₁ | O，前版反例所用 | N，第四版的共用残差 | Q，第四版的选择臂 |

上表每个残差都乘同一 κ，按中心加残差对同一合法菜单逐帧求平均距离，择优取整条轨迹。全池多解取规定中点。Q₀ 和 Q 复用同一份近邻名单、残差与顺序，不能另按移动后的预测重选近邻。N₀ 和 N 复用同一份逐供窗居中的残差。第五版的最近动作 M 对应 m₁ 上的单点排序。〔[C01][C08][C24][C60][C61][N02]〕

设 V 为选择臂原出手标记 A 乘所选动作的评价改善，在全部可换窗上平均，关门记零。下标 0、1 指中心。E、L 只在本表指分布，距离函数下文写作 ℓ。〔[C01][C24][N02]〕

- 固定共用残差移动中心，C_E = V(N) − V(N₀)。固定局部残差移动中心，C_L = V(Q) − V(Q₀)。〔[C24][N02]〕
- 固定全池中心换残差，H₀ = V(Q₀) − V(N₀)。固定局部中心换残差，H₁ = V(Q) − V(N)。后者正是第四版的“形状”。〔[C01][C24][N02]〕
- **交互 Γ = C_L − C_E = H₁ − H₀**。先移中心再换残差得 C_E + H₁，先换残差再移中心得 H₀ + C_L。二者同为 V(Q) − V(N₀)。两条路径的总数之差恒为零。〔[C18][C20][C24][C25][N02]〕

全池原样与局部策略的总差还需要两项。令 B = V(N₀) − V(P)，只在全池中心改造共用残差。令 J = 平均[(A − A池) G(P)]，按原全池动作计出手差。于是〔[C01][C24][N02]〕

> **局部策略减原样全池 = B + C_E + H₀ + Γ + J = B + C_E + H₁ + J。**〔[C24][C25][N02]〕

B 与 C_E 加起来恰为第四版第 120 行的混合项。两种路径各走一遍若再取均值，中心和形状各分到半个交互，之后不可再加 Γ。保留两条简单效应比只留平均更有用。看分布相对看单点仍是 V(Q) − V(M)。这些都不拆 F1 或 F2，独立调参、出手规则和对手各有不同。〔[C01][C14][C24][C62][C63][N02]〕

## 二　上次的反号究竟是什么

三个速度组各 201 份，误差各自恒定为 (−1,0)、(0,0)、(1,0)，先验 (4,0)，目标恰为 m₁。菜单是 m₁ 加 (1,0) 或 (0,0.8)，两边都出手。独立枚举 201 份及同组的 101 份得到同一结果。〔[C10][C11][C17][C18]〕

| 比较 | 保持前一种分布移动中心 | 保持后一种分布移动中心 | 交互 |
|---|---:|---:|---:|
| 原始全池 R 到共用残差 E | −1/15 | +1/15 | +2/15 |
| 共用残差 E 到局部残差 L | +1/15 | +1/15 | 0 |
| 原始全池 R 到局部残差 L | −1/15 | +1/15 | +2/15 |

**反号没有消失，发生在重造共用分布这一步。** 每个速度组的残差扣掉本组中心以后全为零，所以 E 和 L 完全一样。沿用原始全池比较，两条路径的中心效应平均是零，恰好隐藏了反号。R 到 L 的交互等于 R 到 E 的交互加 E 到 L 的交互，这只是中间项相消。〔[C17][C18][C24][C25][N02]〕

## 三　两个世界各八批重算

重新拟合合成先验、构造供窗、算距离和出手，保留上次生成函数、批号和排折。每批 1,500 个窗、6 帧、12 个候选、五折，固定 κ=1，内折对 201 个近邻按原造数每三份取一份，外折用全部 201 份。重算了旧的 20 个均值，与原输出逐一相合。下表单位都是造数单位，括号是 8 个批次配对差的均值标准误，不是五模型置信区间。〔[C08][C09][C12][C13][C24][C25][C71][C72][C73]〕

| 量 | 中心随速度跳变，噪声同律 | 偏斜随速度变化 |
|---|---:|---:|
| 固定 R 移中心 | +0.107438 | +0.005892 |
| 固定 E 移中心 C_E | +0.134948 | +0.005346 |
| 固定 L 移中心 C_L | +0.135336 | +0.008216 |
| 全池中心换残差 H₀ | −0.007391 | −0.002235 |
| 局部中心换残差 H₁ | −0.007002 | +0.000636 |
| **交互 Γ_EL** | **+0.000389 (0.000869)** | **+0.002871 (0.000347)** |
| 交互 Γ_RE | +0.027509 | −0.000546 |
| 交互 Γ_RL | +0.027898 | +0.002324 |
| 全池中心重造共用分布 B | −0.009693 | −0.000015 |
| 出手差 J | +0.009654 | +0.000784 |
| 按各自出手，局部减全池 | +0.127906 | +0.006751 |

**中心跳变。** 移动中心在三种固定分布下的收益都为正。换成局部残差的 H₀、H₁ 在八批里均为负，两者之差五正三负。若直接比较原始全池与局部残差，交互看似很大，但其中 +0.027509 来自全池分布的构造变化。即使真实噪声同律，跨过跳变点的近邻也可能混入不同中心。〔[C08][C09][C24][C25][C74][C75][N02]〕

**偏斜变化。** 两个中心下的换残差收益均值异号。全池中心上八批全负，局部中心上六正两负，配对的交互八批全正。将中心改为局部估计后，局部残差相对共用残差的表现转好。这种“相对转好”在局部中心的绝对优势很小时也会发生。不能把 +0.002871 整笔写成局部打分多赚，更不能把它除以总差写成贡献份额。〔[C24][C25][C76][C77][N02]〕

两组的逐窗绝对交互均值为 0.015094、0.016303，两者的净交互分别是 +0.000389 和 +0.002871，逐窗正负抵消明显。换成强制出手，两组的有符号交互为 +0.000444、+0.002968。改用原样全池的门则为 −0.000035、+0.002706。本次用这些数核读法，不增加真实数据的门控检验。〔[C24][C25][N02]〕

## 四　把候选菜单换一下，交互能从正变负

我构造了一个比随机失误更强的限制。供窗未来随速度分段确定，每个速度内没有随机性。三群各有 201 个供窗，目标窗速度在分界。供窗各自的近邻完全同组，故 E 为零。评价窗最近的 201 个供窗却跨过分界，101 份误差为 1，100 份为 0。m₀=4，m₁=5，评价目标为 5。所有候选按一维坐标嵌入二维，多帧重复，门槛为零，四格都出手。〔[C19][C20]〕

![同一未来的两种候选菜单](interaction.png)

| 菜单 | 固定全池中心换残差 H₀ | 固定局部中心换残差 H₁ | 交互 H₁−H₀ |
|---|---:|---:|---:|
| 3.25、4.10 | −0.85 | 0 | +0.85 |
| 4.25、5.10 | 0 | −0.65 | −0.65 |

第一份菜单中，共用残差在两个中心都选 4.10。局部残差在全池中心选 3.25，移到局部中心才改选 4.10。正交互只把落后变成持平。在第二份菜单上，评价目标、供窗和两个中心全部相同，换菜单一项就改变交互方向。此例隔离打分环节，不表示五折调参必选 κ=1。〔[C19][C20][C21][C22][C23]〕

把两份菜单按 13 比 17 混合，有符号交互平均为零，逐窗绝对值平均仍达 221/300。只取速度排序的奇数位置后，这个例子的 101 份恰好全在同侧，两个交互都归零。第四版的 101 份核对原本用于 F1，F1 过了也不为交互的稳定性背书。〔[C01][C19][C20][N02]〕

## 五　对论文真正有用的连接

固定 A 和中心 mᵢ，记 Uᵢ 为直接输出该中心的评价改善，Jᵢⱼ 为按 j 排序选出的位移比该中心多出的评价距离，两者都乘 A、全可换窗平均。由定义有 Vᵢⱼ=Uᵢ−Jᵢⱼ。因此〔[C01][C03][C18][C64][N02]〕

> Γ = −[(J₁L−J₀L)−(J₁E−J₀E)]。〔[C17][C18][N02]〕

中心本身直接输出的那一笔完全抵消。固定门和中心时，原样输出几何中位数对居中分布的切换没有响应。限制到有限菜单后，分布才可能通过候选排序改变输出。这里指的是同参、固定出手的中位数对照。第四版的修正臂自行调参和开门，仍要看 F1。〔[C01][C18][C20][C64][C65][N02]〕

对应 §4.5，**在每格自身的模拟未来上**，精确几何中位数的最优性让一阶投影平均为零，菜单相对它多出的风险等于非负余项的平均。**在共同的评价未来上**，Jᵢⱼ 可以为负。把这两个量混用，就会把“模拟分布下偏离中心的代价小”误读为“在真实未来上收益大”。交互既非模拟菜单代价，也不说明本窗菜单含新信息。〔[C01][C03][C17][C18][C64][N02]〕

逐窗还可由反三角不等式界定交互。令 dᵢⱼ 是相应赢家，γ 为本窗交互。对两条路径分别用一次三角界，再取小有〔[C24][C25][N02]〕

> abs(γ) ≤ A min{ℓ(d₁L−d₀L)+ℓ(d₁E−d₀E)，ℓ(d₁L−d₁E)+ℓ(d₀L−d₀E)}。〔[C24][C25][N02]〕

任一个因素在另一因素的两个水平下都不改变输出，交互必为零。反过来不能由平均交互接近零推断动作不变。该界适合计算核对，无须增加论文主表。〔[C20][C24][C25][N02]〕

## 六　五格的判断顺序

下列均来自第七版唯一总表，单位 mm。各格是旧策略的结果，不能当作补充 04 的读数。〔[C03][C66][C67][C68][C69][C70]〕

| 模型 | 先看哪条已知证据 | 新比较能改变哪句话 |
|---|---|---|
| Wayformer | 可换窗 S−CG 为 +1.773 [0.707, 2.841] | 先看 F1 是否保持领先，再看 I 判相对位置有无改善。Γ 只影响能否把排序优势写成不依赖中心。〔[C03][C66][C65]〕 |
| MTR | 可换窗 S−借菜单为 +1.065 [0.396, 1.746]，S−CG 为 +0.220 [−0.377, 0.815] | 换掉候选集合与换掉用于打分的误差样本是两个干预。可以胜过借菜单，同时未分出胜过直接修正。先看 F1、F4，再区分 H₁ 和 Γ。仍另行办理。〔[C01][C03][C66][C67][C68]〕 |
| NDPNet | 可换窗 S−CG 为 +0.525 [−0.117, 1.165]。旧 S−CG 全窗净差主要在最低三层 | 看局部排序有无改善以及出手差是否抵消。既有速度分层不能给交互定方向。〔[C03][C66][C69]〕 |
| AutoBot | 各自可换窗 S−CG 为 +2.721 [−0.375, 6.147]。旧全窗低、中、高段贡献为正、负、正 | 要防止把平均抵消读成逐窗无响应。自己 4,972 窗与共同 3,247 窗分开。〔[C03][C66][C69]〕 |
| DenseTNT | 旧直接修正平均改善已超过原生单换上界，保留登记的 K6 限定 | 先核原生和校准菜单的区别。局部排序有效也不突破原生菜单的限制，更不能把这条旧界搬到校准菜单。本格只留内部。〔[C03][C70]〕 |

不把五格当独立重复，不用某格过零、另一格未过来声称模型差异。控制出手后仍然是局部选择臂自己挑中的出手窗，不是所有窗强制执行的结论。〔[C01][C03][C25][N02]〕

## 七　两份咨询如何影响判断

发送材料是第五版来信之前的英文科学问题。只有抽象方法、合成例和问题，没有实际研究读数、原件或内部路径。两家都未审阅第五版原文。独立意见先留存，随后每家各调用一次。两份实发请求的同题摘要、模型、推理 max、输出上限 128000、完成状态和响应正文摘要已从落盘回执逐一核对。GPT-6.3-Astra 记录为 response.completed，Claude Fable 5.2 记录为 end_turn，均未截断。〔[C39][C40][C41][C42][C43][C44][C47][C48][C49][C50][C51][C52][N01]〕

- **共同建议中，我采纳同门最近动作对照与 F1 的算术连接。** 它能说明何时可归于重新排序，何时仍与独立选参或连续中心的优势相容。算式在四种门组合各 2,048 个合成例上核过。〔[C45][C46][C53][C54][N02]〕
- **OpenAI** 认为要分开中心和局部残差才需 E 与 L 交叉，另提议先逐供窗去中心再取局部残差。后者能进一步拆解“改造法”和“改范围”。第五版第 139、142、221 行已经把话限在具体的两种规则内，这些加项不影响两项合计。〔[C26][C46][C84][C91][N02]〕
- **Claude** 更重视将单点与局部残差在两个中心上交叉。这个交互在跳变与偏斜两世界中分别为 −0.002042 和 +0.004768，与前述 E、L 交互不同。它查的是第一问的答案能否换中心推广。第五版第 219 行只写在所用中心上成立。关于偏斜世界的预判也不应替代本次合成计算。〔[C25][C26][C45][N02]〕
- **一个改变判断的反向例。** 我按 OpenAI 提供的偏斜例独立枚举。三组中第一组误差 134 份为 0、67 份为 2，其他组将 2 改为 −2。评价第一组，先验 4，菜单 3 或 6。只把另外两组整体加 2，全池中心从 4 变 6，局部中心、局部和共用居中分布、目标群及其候选完全不变。局部中心上换残差始终多得 1/3，交互却从 0 变成 1/3。和前面的 +0.85 一例合起来，交互既不能作为排序有用的必要条件，也不能作为充分条件。〔[C19][C20][C46][C55][C56][N02]〕

**何时才值得重开。** 只有论文明确要检验“换个中心也保持局部残差优势”或“中心的作用在换分布之后仍成立”，才值得另议 N₀、Q₀ 两次排序。每个有效窗多一次全池和一次局部菜单评分，不重拟合。若要直接复现上轮原始 R 分布下的反号，还需 O。上述时间在真实规模上未测。现有问题用第五版即可，建议收口。〔[C24][C25][C26][C46][C84][N02]〕

## 八　核对范围与复现

- **第零步。** 依摘要识别第四、五版各自匹配的回执，核稿和前轮文稿，核真实首读引用采用的唯一总表。第五版撤回第四版单独中心归因，替代关系明确。台账只用本机补记与负责人原话，本轮没有查取在线台账新增记录。〔[C01][C02][C03][C04][C05][C06][C07][C15][C16][C26][C27][C28][C30][C31][N01]〕
- **前提与实验。** 本轮独立重算两种指定的合成世界。第五版另六种只核引用与印出的原记录。未运行五模型真实账本、P12、正式全部参数网格或生产求解验收。按原生成函数和随机种子 [41229201,批号]，批号 0 至 7。每个脚本都从任务目录以 python -B -u 和脚本相对路径运行，计算库设单线程，输出见相邻 records 目录。申请新参数与更改正式判据均不在范围内。〔[C08][C09][C12][C13][C24][C25][C26][C29][C37][C38][N01]〕
- **工程记录。** 咨询说明前两次在第 6 行的引证位置被拒，第二次引证跟在句号后，按句切分时不属于原句。随后只把引证移到句号前，保留原件和回执，英文请求未变。另一次本机读表遇到排印负号 U+2212，先输出字符码，再另存一行解析修订，未改原始数、规则、容差或输入。〔[C32][C33][C34][C35][C36][C37][C38][C40][C43][C44][C52][N01]〕
- **扫描。** 本会话原始工具输入扫描覆盖记录第 37481 至 38352 行、129 次工具调用。实际对外为上述两次授权方法咨询，另外使用公开模型说明。扫描结束后的补记为整理本地报告、读回已生成的输出、核验本件与摘要。词法命中见原始扫描，不代表额外发送。没有访问项目服务器、代签或派单。〔[C47][C48][C49][C50][C52][C57][C58][N01]〕

<details>
<summary>逐项依据与用途，旧件仅供历史核对〔[C01][C14][C26][C31]〕</summary>

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md 历史方法，仅查原中心定义。〔[C01]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES_3.txt 历史回执，用于确认前一版。〔[C02]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提，唯一总表与第五节。〔[C03]〕

SUPERSEDED-OK OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt 背景，原选择器问题。〔[C04]〕

SUPERSEDED-OK OWNER_REOPEN_SELECTOR_0017_20261229.txt 前提，重开理由。〔[C05]〕

SUPERSEDED-OK OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt 前提，共用误差问题。〔[C06]〕

SUPERSEDED-OK LEDGER_ENTRY_20261225_2126.md 背景，台账补记。〔[C07]〕

SUPERSEDED-OK supp04_r4_sim_20261229.py 前提，两种造数生成与近邻。〔[C08]〕

SUPERSEDED-OK supp04_r4_check_20261229.txt 前提，原模拟结果。〔[C09]〕

SUPERSEDED-OK paths.py 历史手例，用于复核。〔[C10]〕

SUPERSEDED-OK paths.txt 历史手例结果。〔[C11]〕

SUPERSEDED-OK pilot.py 前轮合成程序，供对照。〔[C12]〕

SUPERSEDED-OK pilot.txt 前轮结果，用于对齐批次。〔[C13]〕

SUPERSEDED-OK R4_CENTER_REVIEW_r2.md 历史审阅，仅追溯反号。〔[C14]〕

SUPERSEDED-OK sources.py 工具，核文及回执。〔[C15]〕

SUPERSEDED-OK sources.txt 前提，来源检查结果。〔[C16]〕

SUPERSEDED-OK finite.py 工具，有限枚举。〔[C17]〕

SUPERSEDED-OK finite.txt 前提，有限枚举结果。〔[C18]〕

SUPERSEDED-OK deterministic.py 工具，确定性反例。〔[C19]〕

SUPERSEDED-OK deterministic.txt 前提，确定性反例结果。〔[C20]〕

SUPERSEDED-OK diagram.py 工具，绘图。〔[C21]〕

SUPERSEDED-OK diagram.txt 工具，绘图回执。〔[C22]〕

SUPERSEDED-OK interaction.png 本件插图。〔[C23]〕

SUPERSEDED-OK crossed.py 工具，交叉重算。〔[C24]〕

SUPERSEDED-OK crossed.txt 前提，交叉与两组合计。〔[C25]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md 本轮实审第五版。〔[C26]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt 对应第五版回执。〔[C27]〕

SUPERSEDED-OK OWNER_SYNTHETIC_ROLE_0955_20261229.txt 负责人本轮证据界限。〔[C28]〕

SUPERSEDED-OK supp04_r5_check_20261229.txt 第五版原核对记录。〔[C29]〕

SUPERSEDED-OK version.py 工具，两版逐段差异。〔[C30]〕

SUPERSEDED-OK version.txt 前提，版本核对结果。〔[C31]〕

SUPERSEDED-OK owner5.py 旧解析器，只存首次错误。〔[C32]〕

SUPERSEDED-OK owner5.txt 旧输出，只存解析错误。〔[C33]〕

SUPERSEDED-OK format.py 工具，字符码诊断。〔[C34]〕

SUPERSEDED-OK format.txt 工具，诊断输出。〔[C35]〕

SUPERSEDED-OK format_reason.diff 工具，格式差异。〔[C36]〕

SUPERSEDED-OK owner5_r2.py 工具，解析修订与独立核验。〔[C37]〕

SUPERSEDED-OK owner5_r2.txt 前提，修订后结果。〔[C38]〕

SUPERSEDED-OK before.txt 背景，独立意见原存。〔[C39]〕

SUPERSEDED-OK question_en.txt 背景，英文方法问题。〔[C40]〕

SUPERSEDED-OK english_only.py 工具，请求与响应解析。〔[C41]〕

SUPERSEDED-OK english_only.txt 工具，离线验算。〔[C42]〕

SUPERSEDED-OK CONSULT_SCOPE_r3.md 工具，咨询范围说明。〔[C43]〕

SUPERSEDED-OK gate_consult_r3.txt 工具，说明回执。〔[C44]〕

SUPERSEDED-OK claude_answer.md 背景，Claude 原答。〔[C45]〕

SUPERSEDED-OK openai_answer.md 背景，OpenAI 原答。〔[C46]〕

SUPERSEDED-OK openai_wire.json 工具，OpenAI 参数。〔[C47]〕

SUPERSEDED-OK openai_usage.json 工具，OpenAI 状态。〔[C48]〕

SUPERSEDED-OK claude_wire.json 工具，Claude 参数。〔[C49]〕

SUPERSEDED-OK claude_usage.json 工具，Claude 状态。〔[C50]〕

SUPERSEDED-OK api_receipts.py 工具，双路回执比对。〔[C51]〕

SUPERSEDED-OK api_receipts.txt 工具，双路回执及引证修订记录。〔[C52]〕

SUPERSEDED-OK bridge.py 工具，核 F1 连接。〔[C53]〕

SUPERSEDED-OK bridge.txt 前提，F1 连接结果。〔[C54]〕

SUPERSEDED-OK reference.py 工具，偏斜例及门控顺序。〔[C55]〕

SUPERSEDED-OK reference.txt 前提，偏斜例及门控结果。〔[C56]〕

SUPERSEDED-OK trace.py 工具，本轮扫描。〔[C57]〕

SUPERSEDED-OK trace.txt 工具，扫描输出。〔[C58]〕

</details>

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 66ace6ee7889ae70313824b01a0886d7913ce893c63ed02a06f94ec553149fcd
C02 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES_3.txt | 421109e778a4460f71fb15c7fb415b4b41115f2a1ba6e2e5e3ffe6fd0fba2b92
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C04 | sha | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa
C05 | sha | T5\cl_mainline_owner_20261227\OWNER_REOPEN_SELECTOR_0017_20261229.txt | 7e53b55c3c9e480c5056d5b5525796576ad341bf936c91d979950dd1151bdb69
C06 | sha | T5\cl_mainline_owner_20261227\OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt | e11f47618ae5b27795fbba6d6692b0db69e1a55e85fec5bb2e9ba8afa8729207
C07 | sha | T5\cl_mainline_ledger_overflow_20261225\LEDGER_ENTRY_20261225_2126.md | b25d2368d93cba83d3cb149f285b9cd0ad0916eee6746c9941eb1cc728a71836
C08 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 4d8cce658b4d5db4a4eba56de104453c451d43626cac0180aa3793aaa915d8fd
C09 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_check_20261229.txt | 7a8650830ea62cdbb5a057787f53d4138f6cacdead8728beaa1ecea5dcdcfb84
C10 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\paths.py | 5f4e8bb169a6a41c66cc1c24a116b78762dce7b96a9c0ef14ff05ae57838d068
C11 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\paths.txt | 701b5832f8fd5800752dcbf9ae67e4ea285c7755af560f8a984ba7845984a941
C12 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\pilot.py | 2c2017411baff5244648f6823da4eb35c883fc69dba6930e1cfac2242565884c
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\pilot.txt | b502e379c48f01626f82d654bc434bb3faae1bdeb22df8de6454490b37641c47
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\R4_CENTER_REVIEW_r2.md | 4645e88828e730602d98e2213c518cfab9f57a9180b2bdd70f6a6cedc71c3af8
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\sources.py | 9ac2dc5b00f3ccc9c80888f2e33374d5fe4c0b6f90dab4d04c02ec6c37436cc7
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\sources.txt | 1c900627a631d3d147e6bda9e63a4b63b2f81293d77d8f353dd641ac50ac2911
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\finite.py | b72a83a1be793aeb30d448ae06fca0b2ba6ba269b88722022ceeea391ec01f0c
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\finite.txt | 83770afa89d5cd4380c5a0a0cfdfdff97b62ce64e06d700b1cc2a8ea4aaa9be2
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\deterministic.py | 2d40e0b813eac4b3e16fd6244f893840a461f45c390fdc659b98c8c60d17f70c
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\deterministic.txt | 390ffc10740c0f652aff9a457a3333384306efa8e3300197e3f88650b7ca0d39
C21 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\diagram.py | c5d24b741b2a24bfbf2591725a643978ab857ccb36a586b10bcedc9b9a2e0a2f
C22 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\diagram.txt | 87d24e980108827dbb145800ab27f0ebb060779902fae7a667f41a22897568b9
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\interaction.png | 7be8037194e22f460df0925ad7e615609656a0245c9c8864b6751e6eeca1aa6b
C24 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\crossed.py | e7f827bacbbc56cabfb5278d5fe58c372ede0924f96b4fa3f458a2f6e59609e5
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\crossed.txt | cbf00b2aea7dc988b600bfad15d8ed58937a1f982980cf50e197df31e539a534
C26 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C27 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt | 741197ef000c82d973465190a104a09b3f5efbc13e6736aae7231a732192f214
C28 | sha | T5\cl_mainline_owner_20261227\OWNER_SYNTHETIC_ROLE_0955_20261229.txt | 860a0f146a27f78661c29c76fe7a60b8e4a238c68b868039ab0f9822e1f46a5e
C29 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r5_check_20261229.txt | ee190680380d728589edfce84cfab20262111e4e5a2d31ccfc0f9948dd4c4262
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\version.py | 59cab9ef51b12f6e1f3442e990c3df1da7d32dbad6ce044be3c83e04cbda1ae0
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\version.txt | a70a75bbcb2ad58d0154f25cf337786b5ef0bd9c6138e50342668bbe0535d274
C32 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\owner5.py | e2404c17c9539ffa587dcaec6853d8fb488b26e729544e990a594440b9f32891
C33 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\owner5.txt | 2387999736660625e6ec69c372a770bbbead81125ab870e7c512bb5a5b4c5f71
C34 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\format.py | 0a603d5aa3f53cdfd861b2c2c1a0b179f5b858d6eab480e21e6fea36c6a2ae92
C35 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\format.txt | 30420de52b45facfa199e3c504f2f7daef1e2b61558f841e19fa772a127619bd
C36 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\format_reason.diff | 14214f14f39a570b121eb72b6be42232285b5548673e921e6d313794ebdfe93b
C37 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\owner5_r2.py | 3348f4ec5b47be0c08b277aec4e048f7305895a9ac8a25d17a99d1d77abedf32
C38 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\owner5_r2.txt | dbf6d4ba881876feb77b3d3827e2f11c16846d6594ac272e85008039494fd50c
C39 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\before.txt | b88315ed3b3f653e37d2e06a1747ece79fe44f00a93e09724529397caee505f5
C40 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\question_en.txt | dcbd0d00c2b9b8bccba156ff387fa8196cde065f76b81f1a57dc476e45e80e33
C41 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\english_only.py | 3f46133eb1087bcd67ce243a6448ed5c0ada9f85f01767c1f0dbf9390ab2f5cc
C42 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\english_only.txt | 5cd0d8ef9978867559cf78fa58cde88c2cc39f20c1281d9e1b79dc08c57370ef
C43 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\CONSULT_SCOPE_r3.md | 6c398ae2a1c887c657a78993fc3ab661967792cc209c4c4b3a99c24c410bcfb4
C44 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\gate_consult_r3.txt | 0c4d2dc021a431a63bcc987d5b187c69493348d1ed9194864a741d96842a9020
C45 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\claude_answer.md | 691b88ddcb94d2c14952f1deb09434883f0a4517823e6be30c0b9c8eabe9c9fa
C46 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\openai_answer.md | 41c88a6aec094f93262cace1e731902c5c8ad6598f4dc780016c0560f735c01e
C47 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\openai_wire.json | a63ec4080c281769570342e1cb94dffa2f44bb1a61e440c26ac88b58134ff527
C48 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\openai_usage.json | a3650cc0c16823169fdd42b55ae65bddf051456298a251d71130b31fc4138e92
C49 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\claude_wire.json | 9ee6c6b43612d2774b9a34132d9fc99d0bb8670202d907057c2cbd28c36d11f7
C50 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\claude_usage.json | a5afdae250f497e56db8a830373494a1e2dd08a249be9427a5d228f79300fc97
C51 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\api_receipts.py | c7ef543b1b4b981479708265c7be3dbca8d2760eb4f11933eae0177005a05f0e
C52 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\api_receipts.txt | 7a8856c30e60e3d46bf30cbcc79584073942cf4df5bbdba92a55d2900baec1a8
C53 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\bridge.py | b465bb86933d433e1afd26bef563a391bfe2848305b624c4be44e8e4062ef40a
C54 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\bridge.txt | eb6a9a221da5d895515d280d121e126984c3ea73d2f0bb0f6e321af1df58ec64
C55 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\reference.py | 2e8b96491994cf980c02360b4871e506800f65aa1eeda40e05bbc3bb3236323f
C56 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\reference.txt | 0ee43d5432254144f1629d6ad4a63d3bf702cc17652f43dc78452c123993405c
C57 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\trace.py | d8f14a0742ce47a0ab04a7b849d6c09cf13d87edca00cf6d4b744bc6821476a9
C58 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\trace.txt | 833477e9c42f1cbc8e02a7394d6bcb39272ee12cb72fd760db8f67f0db98ad0f
C60 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 110 | contains "先减去它自己车速最近 201 个供窗"
C61 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 112 | contains "全池误差原样，不居中"
C62 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 120 | contains "按车速挑供窗，把中心挪得对不对"
C63 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 216 | contains "用同一份误差打分"
C64 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 90 | contains "与 m 重合的份，用长度不超过 1 的向量补足"
C65 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 65 | contains "选择臂 − 修正臂"
C66 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 123 | contains "0.525 [−0.117, 1.165]"
C67 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 163 | contains "1.065 [0.396, 1.746]"
C68 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 61 | contains "MTR 照第五版另批"
C69 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 363 | contains "中间四层抵消"
C70 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 129 | contains "不约束校准菜单"
C71 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 95 | contains "[near(v[te],v[idx],J)[:,::3]]"
C72 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\crossed.py | 107 | contains "q0score,Q0=qscore(val,m0,loc-b[:,None])"
C73 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\crossed.py | 153 | contains "abs(z['gamma_RL']-z['gamma_RE']-z['gamma_EL'])"
C74 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\crossed.txt | 34 | contains "gamma_RE 0.027509463"
C75 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\crossed.txt | 44 | contains "gamma_EL 0.000388802"
C76 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\crossed.txt | 119 | contains "law0_EL -0.002234646"
C77 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_09\records\crossed.txt | 121 | contains "gamma_EL 0.002870527"
C78 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 414 | contains "残差为零的帧取零"
C79 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 69 | contains "en=eps-loc_center(vd,eps,J)"
C80 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 75 | contains "'中心新':f(A*(g['N']-g['P']))"
C81 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 241 | contains "三组误差各为常数"
C82 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 114 | contains "分母是全部可替换窗"
C83 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 126 | contains "两边各用自己的分数出手"
C84 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 139 | contains "不写是中心的功劳还是散布的功劳"
C85 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 77 | contains "选择臂 − 修正臂"
C86 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 83 | contains "F1 =（S − CG(F0)）+ I"
C87 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 183 | contains "两次落在不同的档"
C88 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 29 | contains "P12 演练用真实的菜单"
C89 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 130 | contains "G(d_Q) − G(d_近)"
C90 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 146 | contains "第一问的合计可能只是少亏"
C91 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 133 | contains "两边各用自己的分数出手"
C92 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 140 | contains "同一套参数下"
C93 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 64 | contains "参数各选各的"
C94 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 144 | contains "不能只用"
C95 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 102 | contains "重合的份若照"
C96 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 242 | contains "只留 10⁻⁶ 毫米"
C97 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 89 | contains "记 R°"
C98 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 150 | contains "真实未来上谁胜"
C99 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 135 | contains "正文报两个合计"
N01 | nocode | 负责人指定范围与本次工作边界。独立复核，不代签或派发。
N02 | nocode | 本人推导、论文表述、可解释范围与取舍建议。
```